# MirrorTimer

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** MirrorTimer
- **Source file(s):** `MirrorTimerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetMirrorTimerInfo](#getmirrortimerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMirrorTimerProgress](#getmirrortimerprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetMirrorTimerInfo

**Versions:** all flavors `[FRETM]`

```lua
name, startValue, maxValue, scale, paused, label, spellID = GetMirrorTimerInfo(timerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `timerIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `startValue` | `number` |  |
| `maxValue` | `number` |  |
| `scale` | `number` |  |
| `paused` | `number` |  |
| `label` | `cstring` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetMirrorTimerProgress

**Versions:** all flavors `[FRETM]`

```lua
progress = GetMirrorTimerProgress(timerName)
```

| Argument | Type | Notes |
|---|---|---|
| `timerName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `progress` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### MirrorTimerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `startValue` | `number` |  |
| `maxValue` | `number` |  |
| `scale` | `number` |  |
| `paused` | `number` |  |
| `label` | `cstring` |  |
| `spellID` | `number` |  |
