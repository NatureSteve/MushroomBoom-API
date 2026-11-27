# C_HousingInspectMode

- **Present in:** all flavors
- **Namespace:** `C_HousingInspectMode` (functions are called as `C_HousingInspectMode.Name(...)`)
- **Blizzard system name(s):** HousingInspectModeUI
- **Source file(s):** `HousingInspectModeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EnterInspectMode](#c_housinginspectmodeenterinspectmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ExitInspectMode](#c_housinginspectmodeexitinspectmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredDecorGUID](#c_housinginspectmodegethovereddecorguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housinginspectmodeishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInInspectMode](#c_housinginspectmodeisininspectmode) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingInspectMode.EnterInspectMode

**Versions:** all flavors `[FRETM]`

```lua
C_HousingInspectMode.EnterInspectMode()
```

> Enters inspect mode, enabling decor inspection

### C_HousingInspectMode.ExitInspectMode

**Versions:** all flavors `[FRETM]`

```lua
C_HousingInspectMode.ExitInspectMode()
```

> Exits inspect mode, disabling decor inspection

### C_HousingInspectMode.GetHoveredDecorGUID

**Versions:** all flavors `[FRETM]`

```lua
decorGUID = C_HousingInspectMode.GetHoveredDecorGUID()
```

> Returns the GUID of the decor instance currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

### C_HousingInspectMode.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingInspectMode.IsHoveringDecor()
```

> Returns true if a decor instance is currently being hovered in inspect mode

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingInspectMode.IsInInspectMode

**Versions:** all flavors `[FRETM]`

```lua
isInInspectMode = C_HousingInspectMode.IsInInspectMode()
```

> Returns true if the player is currently in inspect mode

| Return | Type | Notes |
|---|---|---|
| `isInInspectMode` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED](#housing_inspect_mode_decor_hovered_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_INSPECT_MODE_STATE_UPDATED](#housing_inspect_mode_state_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_INSPECT_MODE_STATE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
