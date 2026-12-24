# Build

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Build
- **Source file(s):** `BuildDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetBuildInfo](#getbuildinfo) | ✓ | ✓ | · | · | · |
| [GetBuildOption](#getbuildoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameFamily](#getgamefamily) | · | ✓ | · | · | · |
| [GetGameType](#getgametype) | · | ✓ | · | · | · |
| [Is64BitClient](#is64bitclient) | ✓ | ✓ | · | · | · |
| [IsBetaBuild](#isbetabuild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDebugBuild](#isdebugbuild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLinuxClient](#islinuxclient) | ✓ | ✓ | · | · | · |
| [IsMacClient](#ismacclient) | ✓ | ✓ | · | · | · |
| [IsPublicBuild](#ispublicbuild) | ✓ | ✓ | · | · | · |
| [IsPublicTestClient](#ispublictestclient) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTestBuild](#istestbuild) | ✓ | ✓ | · | · | · |
| [IsWindowsClient](#iswindowsclient) | ✓ | ✓ | · | · | · |
| [SupportsClipCursor](#supportsclipcursor) | ✓ | ✓ | · | · | · |

### GetBuildInfo

**Versions:** Forever, Retail `[FR---]`

```lua
buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo = GetBuildInfo()
```

| Return | Type | Notes |
|---|---|---|
| `buildVersion` | `cstring` |  |
| `buildNumber` | `cstring` |  |
| `buildDate` | `cstring` |  |
| `interfaceVersion` | `number` |  |
| `localizedVersion` | `cstring` |  |
| `buildInfo` | `string` |  |

### GetBuildOption

**Versions:** all flavors `[FRETM]`

```lua
isSet = GetBuildOption(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isSet` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetGameFamily

**Versions:** Retail `[-R---]`

```lua
gameFamily = GetGameFamily()
```

> Returns the game family as used by the AllowLoadGameType/ExcludeLoadGameType TOC directives, e.g. mainline or classic

| Return | Type | Notes |
|---|---|---|
| `gameFamily` | `cstring` |  |

### GetGameType

**Versions:** Retail `[-R---]`

```lua
gameType = GetGameType()
```

> Returns the game type as used by the AllowLoadGameType/ExcludeLoadGameType TOC directives

| Return | Type | Notes |
|---|---|---|
| `gameType` | `cstring` |  |

### Is64BitClient

**Versions:** Forever, Retail `[FR---]`

```lua
is64Bit = Is64BitClient()
```

| Return | Type | Notes |
|---|---|---|
| `is64Bit` | `bool` |  |

### IsBetaBuild

**Versions:** all flavors `[FRETM]`

```lua
isBetaBuild = IsBetaBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isBetaBuild` | `bool` |  |

### IsDebugBuild

**Versions:** all flavors `[FRETM]`

```lua
isDebugBuild = IsDebugBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isDebugBuild` | `bool` |  |

### IsLinuxClient

**Versions:** Forever, Retail `[FR---]`

```lua
isLinux = IsLinuxClient()
```

| Return | Type | Notes |
|---|---|---|
| `isLinux` | `bool` |  |

### IsMacClient

**Versions:** Forever, Retail `[FR---]`

```lua
isMac = IsMacClient()
```

| Return | Type | Notes |
|---|---|---|
| `isMac` | `bool` |  |

### IsPublicBuild

**Versions:** Forever, Retail `[FR---]`

```lua
isPublicBuild = IsPublicBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isPublicBuild` | `bool` |  |

### IsPublicTestClient

**Versions:** all flavors `[FRETM]`

```lua
isPublicTestClient = IsPublicTestClient()
```

> Reflects the state of the OnlyBetaAndPTR TOC directive

| Return | Type | Notes |
|---|---|---|
| `isPublicTestClient` | `bool` |  |

### IsTestBuild

**Versions:** Forever, Retail `[FR---]`

```lua
isTestBuild = IsTestBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isTestBuild` | `bool` |  |

### IsWindowsClient

**Versions:** Forever, Retail `[FR---]`

```lua
isWindows = IsWindowsClient()
```

| Return | Type | Notes |
|---|---|---|
| `isWindows` | `bool` |  |

### SupportsClipCursor

**Versions:** Forever, Retail `[FR---]`

```lua
supportsClipCursor = SupportsClipCursor()
```

| Return | Type | Notes |
|---|---|---|
| `supportsClipCursor` | `bool` |  |
