# C_LoadingScreen

- **Present in:** all flavors
- **Namespace:** `C_LoadingScreen` (functions are called as `C_LoadingScreen.Name(...)`)
- **Blizzard system name(s):** LoadingScreen
- **Source file(s):** `LoadingScreenDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LOADING_SCREEN_DISABLED](#loading_screen_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOADING_SCREEN_ENABLED](#loading_screen_enabled) | ✓ | ✓ | ✓ | ✓ | ✓ |

### LOADING_SCREEN_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LOADING_SCREEN_ENABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
