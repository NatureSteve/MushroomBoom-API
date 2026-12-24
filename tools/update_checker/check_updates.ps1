<#
.SYNOPSIS
Checks whether any World of Warcraft version has a newer build or addon API than the MushroomBoom API docs cover.

.DESCRIPTION
Compares data/update-baseline.json (the builds the docs were made from) with two public GitHub repositories:
Gethe/wow-ui-source (Blizzard's UI code and API export) and Ketho/BlizzardInterfaceResources (client dumps).
For each covered version that moved, it lists the functions, events and types that were added, removed or changed.
It only reads from GitHub. It never contacts Blizzard and never touches a game client.

Exit code: 0 = docs are up to date, 1 = there is something to update, 2 = the check failed or is incomplete.

Works in Windows PowerShell 5.1 (part of Windows) and PowerShell 7.
#>
param(
    # Baseline file. By default: the newest one from the repo's main branch, else the local copy.
    [string]$Baseline,
    # Where to write the full report.
    [string]$Report,
    [string]$GitHubApi = 'https://api.github.com'
)

$ErrorActionPreference = 'Stop'
$DocsFolder = 'Interface/AddOns/Blizzard_APIDocumentationGenerated'
$Here = $PSScriptRoot
if (-not $Report) { $Report = Join-Path $Here 'latest-report.md' }
if ([Net.ServicePointManager]::SecurityProtocol -ne 0) {
    # Older Windows setups don't offer TLS 1.2 by default, and GitHub requires it.
    [Net.ServicePointManager]::SecurityProtocol =
        [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
}

function Get-Text([string]$Url) {
    for ($try = 1; ; $try++) {
        $client = New-Object System.Net.WebClient
        $client.Encoding = [Text.Encoding]::UTF8
        $client.Headers.Add('User-Agent', 'wow-api-update-checker')
        try { return $client.DownloadString($Url) }
        catch {
            $e = $_.Exception
            while ($e.InnerException) { if ($e -is [Net.WebException]) { break }; $e = $e.InnerException }
            $status = 0
            if ($e -is [Net.WebException] -and $e.Response) { $status = [int]$e.Response.StatusCode }
            if ($status -eq 403 -or $status -eq 429) {
                throw "GitHub refused the request, probably its limit of 60 lookups an hour. Try again in an hour. ($Url)"
            }
            if ($status -eq 404 -or $try -ge 3) { throw "$($e.Message) ($Url)" }
            Start-Sleep -Seconds (2 * $try)
        }
        finally { $client.Dispose() }
    }
}

function New-Map { New-Object 'System.Collections.Generic.Dictionary[string,string]' ([StringComparer]::Ordinal) }

# Branch name -> commit, read the way "git ls-remote" does. This doesn't count toward GitHub's hourly limit.
function Get-Heads([string]$Repo) {
    $map = New-Map
    $text = Get-Text "https://github.com/$Repo.git/info/refs?service=git-upload-pack"
    foreach ($m in [regex]::Matches($text, '(?m)^[0-9a-f]{4}([0-9a-f]{40}) refs/heads/(\S+)')) {
        $map[$m.Groups[2].Value] = $m.Groups[1].Value
    }
    if ($map.Count -eq 0) { throw "Could not read the branches of $Repo." }
    return , $map
}

function Get-Build([string]$Repo, [string]$Commit) {
    $v = (Get-Text "https://raw.githubusercontent.com/$Repo/$Commit/version.txt").Trim()
    if ($v -match '^(\d+\.\d+\.\d+)\.(\d+)$') { return "$($Matches[1]) ($($Matches[2]))" }
    return $v
}

# File name -> content hash for every file of Blizzard's API export at one commit.
function Get-DocFiles([string]$Repo, [string]$Commit) {
    $map = New-Map
    $items = ConvertFrom-Json (Get-Text "$GitHubApi/repos/$Repo/contents/${DocsFolder}?ref=$Commit")
    foreach ($i in $items) { if ($i.name -clike '*.lua') { $map[$i.name] = $i.sha } }
    if ($map.Count -eq 0) { throw "Found no API export at $Commit." }
    # GitHub cuts a folder listing off at 1,000 files, which would show up as false changes.
    if (@($items).Count -ge 1000) { throw 'The API export has grown past what GitHub lists in one answer.' }
    return , $map
}

# Adds "kind|name" -> definition text for each function, event and type in one export file.
# The files are machine-written, so an entry is always a block indented by exactly two tabs.
function Add-Definitions($Map, [string]$Lua) {
    $Lua = $Lua -replace "`r", ''
    $system = [regex]::Match($Lua, '(?m)^\tName = "([^"]+)"').Groups[1].Value
    $prefix = ''
    if ($Lua -cmatch '(?m)^\tNamespace = "([^"]+)"') { $prefix = $Matches[1] + '.' }
    elseif ($Lua -cmatch '(?m)^\tType = "ScriptObject"') { $prefix = $system + ':' }
    foreach ($section in [regex]::Matches($Lua, '(?ms)^\t(Functions|Events|Tables) =\n\t\{\n(.*?)^\t\},?$')) {
        $kind = $section.Groups[1].Value
        foreach ($block in [regex]::Matches($section.Groups[2].Value, '(?ms)^\t\t\{\n(.*?)^\t\t\},?$')) {
            # Text for humans is not an API change.
            $body = [regex]::Replace($block.Groups[1].Value, '(?m),?[ \t]*Documentation = \{[^\n]*?"[ ]*\}', '')
            $body = [regex]::Replace($body, '(?m)^[ \t,]*\n', '')
            $name = [regex]::Match($body, '(?m)^\t\t\tName = "([^"]+)"').Groups[1].Value
            if ($kind -ceq 'Functions') { $name = $prefix + $name }
            elseif ($body -cmatch '(?m)^\t\t\tLiteralName = "([^"]+)"') { $name = $Matches[1] }
            $Map["$kind|$name"] = $body
        }
    }
}

function Compare-Maps($Old, $New) {
    $r = @{ Added = @(); Removed = @(); Changed = @() }
    foreach ($k in $New.Keys) {
        if (-not $Old.ContainsKey($k)) { $r.Added += $k } elseif ($Old[$k] -cne $New[$k]) { $r.Changed += $k }
    }
    foreach ($k in $Old.Keys) { if (-not $New.ContainsKey($k)) { $r.Removed += $k } }
    foreach ($k in @($r.Keys)) { $r[$k] = @($r[$k] | Sort-Object) }
    return $r
}

function Compare-Export([string]$Repo, [string]$OldCommit, [string]$NewCommit, [string]$Label) {
    $oldFiles = Get-DocFiles $Repo $OldCommit
    $newFiles = Get-DocFiles $Repo $NewCommit
    $d = Compare-Maps $oldFiles $newFiles
    $old = New-Map; $new = New-Map
    $jobs = @($d.Removed + $d.Changed | ForEach-Object { , @($old, $OldCommit, $_) }) +
            @($d.Added + $d.Changed | ForEach-Object { , @($new, $NewCommit, $_) })
    $n = 0
    foreach ($j in $jobs) {
        $n++
        Write-Progress -Activity "Comparing $Label" -Status "file $n of $($jobs.Count)" -PercentComplete (100 * $n / $jobs.Count)
        Add-Definitions $j[0] (Get-Text "https://raw.githubusercontent.com/$Repo/$($j[1])/$DocsFolder/$($j[2])")
    }
    Write-Progress -Activity "Comparing $Label" -Completed
    return Compare-Maps $old $new
}

function Compare-Dump([string]$Repo, [string]$OldCommit, [string]$NewCommit) {
    $maps = foreach ($c in $OldCommit, $NewCommit) {
        $map = New-Map
        $lua = Get-Text "https://raw.githubusercontent.com/$Repo/$c/Resources/GlobalAPI.lua"
        foreach ($m in [regex]::Matches($lua, '(?m)^\t"([^"]+)"')) { $map["Global functions|$($m.Groups[1].Value)"] = '' }
        , $map
    }
    return Compare-Maps $maps[0] $maps[1]
}

function Read-Baseline {
    if ($Baseline) { return @{ Data = (ConvertFrom-Json ([IO.File]::ReadAllText((Resolve-Path $Baseline)))); From = $Baseline } }
    $repo = Join-Path (Join-Path $Here '..') '..'
    if ((Test-Path (Join-Path $repo '.git')) -and (Get-Command git -ErrorAction SilentlyContinue)) {
        # Ask GitHub for the newest baseline, so an old clone doesn't report updates the docs already have.
        $env:GIT_TERMINAL_PROMPT = '0'; $env:GCM_INTERACTIVE = 'never'
        $ErrorActionPreference = 'Continue'
        git -C $repo fetch --quiet origin main 2>$null
        $fetched = $LASTEXITCODE -eq 0
        $text = $null
        if ($fetched) { $text = git -C $repo show 'FETCH_HEAD:data/update-baseline.json' 2>$null }
        $ErrorActionPreference = 'Stop'
        if ($fetched -and $text) {
            return @{ Data = (ConvertFrom-Json ($text -join "`n")); From = 'the docs on GitHub' }
        }
    }
    foreach ($p in (Join-Path $repo 'data/update-baseline.json'), (Join-Path $Here 'update-baseline.json')) {
        if (Test-Path $p) {
            return @{ Data = (ConvertFrom-Json ([IO.File]::ReadAllText((Resolve-Path $p)))); From = 'the local copy, which may be older than the docs on GitHub' }
        }
    }
    throw 'Could not find update-baseline.json. Keep this script inside the docs repo, or put the file beside it.'
}

function Get-Counts($Diff) {
    return "$($Diff.Added.Count) added, $($Diff.Removed.Count) removed, $($Diff.Changed.Count) changed"
}

function Add-DiffLines($Lines, $Diff) {
    foreach ($what in 'Added', 'Removed', 'Changed') {
        foreach ($group in ($Diff[$what] | Group-Object { $_.Split('|')[0] })) {
            $Lines.Add("**$what $($group.Name.ToLower())** ($($group.Count))"); $Lines.Add('')
            foreach ($k in $group.Group) { $Lines.Add('- `' + $k.Substring($k.IndexOf('|') + 1) + '`') }
            $Lines.Add('')
        }
    }
}

function Write-Row([string]$Name, [string]$Text, [string]$Color) {
    Write-Host ('  {0,-32}' -f $Name) -NoNewline
    Write-Host $Text -ForegroundColor $Color
}

function Invoke-Check {
    Write-Host ''
    Write-Host 'WoW API update check' -ForegroundColor Cyan
    $base = Read-Baseline
    Write-Host "Comparing GitHub with $($base.From)."
    Write-Host ''
    $uiRepo = $base.Data.ui_repo; $dumpRepo = $base.Data.dump_repo
    $ui = Get-Heads $uiRepo
    $dumps = Get-Heads $dumpRepo
    $updates = @(); $failed = $false
    $details = New-Object 'System.Collections.Generic.List[string]'
    $others = New-Object 'System.Collections.Generic.List[string]'

    foreach ($b in $base.Data.branches) {
        if (-not $ui.ContainsKey($b.branch)) {
            if ($b.covered) { $others.Add("$($b.name): its branch '$($b.branch)' is gone from $uiRepo.") }
            continue
        }
        $head = $ui[$b.branch]
        if (-not $b.covered) {
            if ($head -cne $b.commit) { $others.Add("$($b.name): now $(Get-Build $uiRepo $head), was $($b.build).") }
            continue
        }
        $dumpHead = $null
        if ($dumps.ContainsKey($b.branch)) { $dumpHead = $dumps[$b.branch] }
        $newExport = $head -cne $b.commit
        $newDump = $dumpHead -and $dumpHead -cne $b.dump_commit
        if (-not $newExport -and -not $newDump) { Write-Row $b.name "$($b.build)  up to date" 'Green'; continue }

        $updates += $b.name
        if ($newExport) {
            $build = Get-Build $uiRepo $head
            Write-Row $b.name "$($b.build) -> $build" 'Yellow'
            $details.Add("## $($b.name): $($b.build) to $build"); $details.Add('')
            try {
                $diff = Compare-Export $uiRepo $b.commit $head $b.name
                if ($diff.Added.Count + $diff.Removed.Count + $diff.Changed.Count) {
                    $summary = "API export: $(Get-Counts $diff)"
                } else { $summary = 'API export: no changes. Only the build is newer.' }
                Write-Row '' $summary 'Gray'
                $details.Add($summary); $details.Add('')
                Add-DiffLines $details $diff
            } catch {
                $failed = $true
                Write-Row '' "Could not list the changes: $($_.Exception.Message)" 'Red'
                $details.Add("Could not list the changes: $($_.Exception.Message)"); $details.Add('')
            }
        } else {
            Write-Row $b.name "$($b.build)  same build, newer client dump" 'Yellow'
            $details.Add("## $($b.name): newer client dump"); $details.Add('')
        }
        if ($newDump) {
            try {
                $diff = Compare-Dump $dumpRepo $b.dump_commit $dumpHead
                $summary = "Client dump: $($diff.Added.Count) global functions added, $($diff.Removed.Count) removed"
                Write-Row '' $summary 'Gray'
                $details.Add($summary); $details.Add('')
                Add-DiffLines $details $diff
            } catch {
                $failed = $true
                Write-Row '' "Could not compare the client dump: $($_.Exception.Message)" 'Red'
                $details.Add("Could not compare the client dump: $($_.Exception.Message)"); $details.Add('')
            }
        }
    }
    $known = @($base.Data.branches | ForEach-Object { $_.branch }) + @($base.Data.ignored)
    foreach ($k in $ui.Keys) {
        if ($known -cnotcontains $k) { $others.Add("New version '$k': $(Get-Build $uiRepo $ui[$k]).") }
    }

    if ($others.Count) {
        Write-Host ''
        Write-Host 'Versions the docs do not cover that have moved:' -ForegroundColor Cyan
        foreach ($o in $others) { Write-Host "  $o" }
    }
    Write-Host ''
    if ($updates.Count) { $result = "The docs need an update for: $($updates -join ', ')." }
    else { $result = 'The docs are up to date. Nothing to do.' }
    if ($failed) { $result += ' Some details could not be read.' }
    Write-Host $result

    $lines = New-Object 'System.Collections.Generic.List[string]'
    $lines.Add('# WoW API update report'); $lines.Add('')
    $lines.Add("Checked $(Get-Date -Format 'yyyy-MM-dd HH:mm') against $($base.From)."); $lines.Add('')
    $lines.Add($result); $lines.Add('')
    if ($others.Count) {
        $lines.Add('## Versions the docs do not cover that have moved'); $lines.Add('')
        foreach ($o in $others) { $lines.Add("- $o") }
        $lines.Add('')
    }
    $lines.AddRange($details)
    [IO.File]::WriteAllText($Report, ($lines -join "`n").TrimEnd() + "`n")
    if ($updates.Count -or $others.Count) { Write-Host "Full list: $Report" }
    if ($updates.Count) { Write-Host 'To update the docs, tell Claude: "Update the WoW API docs to the latest builds."' }
    if ($failed) { return 2 }
    if ($updates.Count) { return 1 }
    return 0
}

try { $code = Invoke-Check }
catch {
    Write-Host ''
    Write-Host "The check failed: $($_.Exception.Message)" -ForegroundColor Red
    $code = 2
}
exit $code
