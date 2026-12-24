# C_GameModeExpBar

- **Present in:** Retail
- **Namespace:** `C_GameModeExpBar` (functions are called as `C_GameModeExpBar.Name(...)`)
- **Blizzard system name(s):** GameModeExpBarUI
- **Source file(s):** `GameModeExpBarUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentLevel](#c_gamemodeexpbargetcurrentlevel) | · | ✓ | · | · | · |
| [GetCurrentXP](#c_gamemodeexpbargetcurrentxp) | · | ✓ | · | · | · |
| [GetMaxXPForLevel](#c_gamemodeexpbargetmaxxpforlevel) | · | ✓ | · | · | · |

### C_GameModeExpBar.GetCurrentLevel

**Versions:** Retail `[-R---]`

```lua
level = C_GameModeExpBar.GetCurrentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_GameModeExpBar.GetCurrentXP

**Versions:** Retail `[-R---]`

```lua
xp = C_GameModeExpBar.GetCurrentXP()
```

| Return | Type | Notes |
|---|---|---|
| `xp` | `number` |  |

### C_GameModeExpBar.GetMaxXPForLevel

**Versions:** Retail `[-R---]`

```lua
maxXP = C_GameModeExpBar.GetMaxXPForLevel()
```

| Return | Type | Notes |
|---|---|---|
| `maxXP` | `number` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GAME_MODE_EXP_BAR_DATA_UPDATED](#game_mode_exp_bar_data_updated) | · | ✓ | · | · | · |

### GAME_MODE_EXP_BAR_DATA_UPDATED

**Versions:** Retail `[-R---]`

No payload.

Flags: `SynchronousEvent`
