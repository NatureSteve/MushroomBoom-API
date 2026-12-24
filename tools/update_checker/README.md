# WoW API update checker

Tells you whether any World of Warcraft version has a newer build or addon API than these docs cover. It runs on
Windows with nothing to install.

**To run it:** double-click `Check WoW API updates.cmd`. It takes a few seconds, or up to a minute when a big patch
has landed. If Windows warns about a downloaded file, choose *More info*, then *Run anyway*.

- Green lines are up to date. Yellow lines have something new, with a count of what was added, removed and changed.
- The full list of names goes to `latest-report.md` in this folder. Each run replaces it.
- When something is yellow, tell Claude: "Update the WoW API docs to the latest builds."

## What it checks

It compares [data/update-baseline.json](../../data/update-baseline.json), the builds these docs were made from, with:

- [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source): Blizzard's UI code and API export for each version.
- [Ketho/BlizzardInterfaceResources](https://github.com/Ketho/BlizzardInterfaceResources): lists of what each client
  really contains.

It only reads from GitHub. It never contacts Blizzard and never touches a game client. Those two projects are updated by
other people, so a new build appears here once they have published it, not the moment Blizzard ships it.

It does not check the Battle.net web API pages, or hotfixes that change what a function returns without a new build.

"Changed" counts can be higher than in `docs/changes`, because the checker reports any difference in a definition,
including the per-value `SecretCaps` details that `compare_builds.py` leaves out. Changes to description text are ignored
by both.

## Keeping the baseline current

In a git clone of this repo with git installed, the checker reads the newest baseline from GitHub by itself. Without
that it uses the local copy and says so. If you copied this folder out of the repo, keep `update-baseline.json` beside
the script and replace it after the docs are updated.

After regenerating the docs, record what they cover, naming every folder of sources they were made from:

```sh
python3 -I tools/record_baseline.py . /tmp/wow-sources /tmp/wow-ptr
```

For scripts: `check_updates.ps1` exits with 0 when up to date, 1 when there is something to update, and 2 when the check
failed or is incomplete. GitHub allows 60 lookups an hour without signing in. A run uses none when nothing changed, and
two per version whose API export moved.
