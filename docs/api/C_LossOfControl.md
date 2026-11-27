# C_LossOfControl

- **Present in:** all flavors
- **Namespace:** `C_LossOfControl` (functions are called as `C_LossOfControl.Name(...)`)
- **Blizzard system name(s):** LossOfControl
- **Source file(s):** `LossOfControlDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetActiveLossOfControlData](#c_lossofcontrolgetactivelossofcontroldata) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveLossOfControlDataByUnit](#c_lossofcontrolgetactivelossofcontroldatabyunit) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveLossOfControlDataCount](#c_lossofcontrolgetactivelossofcontroldatacount) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveLossOfControlDataCountByUnit](#c_lossofcontrolgetactivelossofcontroldatacountbyunit) | ✓ | ✓ | ✓ | ✓ |
| [GetActiveLossOfControlDuration](#c_lossofcontrolgetactivelossofcontrolduration) | ✓ | ✓ | ✓ | ✓ |

### C_LossOfControl.GetActiveLossOfControlData

**Versions:** all flavors `[RETM]`

```lua
event = C_LossOfControl.GetActiveLossOfControlData(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `event` | [`LossOfControlData?`](#lossofcontroldata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDataByUnit

**Versions:** all flavors `[RETM]`

```lua
event = C_LossOfControl.GetActiveLossOfControlDataByUnit(unitToken, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `event` | [`LossOfControlData?`](#lossofcontroldata) |  |

Flags: `SecretWhenLossOfControlInfoRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDataCount

**Versions:** all flavors `[RETM]`

```lua
count = C_LossOfControl.GetActiveLossOfControlDataCount()
```

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_LossOfControl.GetActiveLossOfControlDataCountByUnit

**Versions:** all flavors `[RETM]`

```lua
count = C_LossOfControl.GetActiveLossOfControlDataCountByUnit(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LossOfControl.GetActiveLossOfControlDuration

**Versions:** all flavors `[RETM]`

```lua
duration = C_LossOfControl.GetActiveLossOfControlDuration(unitToken, index)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LOSS_OF_CONTROL_ADDED](#loss_of_control_added) | ✓ | ✓ | ✓ | ✓ |
| [LOSS_OF_CONTROL_COMMENTATOR_ADDED](#loss_of_control_commentator_added) | ✓ | ✓ | ✓ | ✓ |
| [LOSS_OF_CONTROL_COMMENTATOR_UPDATE](#loss_of_control_commentator_update) | ✓ | ✓ | ✓ | ✓ |
| [LOSS_OF_CONTROL_UPDATE](#loss_of_control_update) | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_CONTROL_GAINED](#player_control_gained) | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_CONTROL_LOST](#player_control_lost) | ✓ | ✓ | ✓ | ✓ |

### LOSS_OF_CONTROL_ADDED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `effectIndex` | `luaIndex` |  |

Flags: `SynchronousEvent`

### LOSS_OF_CONTROL_COMMENTATOR_ADDED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `victim` | `WOWGUID` |  |
| `effectIndex` | `luaIndex` |  |

Flags: `SynchronousEvent`

### LOSS_OF_CONTROL_COMMENTATOR_UPDATE

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `victim` | `WOWGUID` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### LOSS_OF_CONTROL_UPDATE

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### PLAYER_CONTROL_GAINED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_CONTROL_LOST

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LossOfControlData

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `locType` | `cstring` |  |
| `spellID` | `number` |  |
| `displayText` | `cstring` |  |
| `iconTexture` | `number` |  |
| `startTime` | `number?` |  |
| `timeRemaining` | `number?` |  |
| `duration` | `number?` |  |
| `lockoutSchool` | `number` |  |
| `priority` | `number` | NeverSecret |
| `displayType` | `number` | NeverSecret |
| `auraInstanceID` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `locType` | `cstring` |  |
| `spellID` | `number` |  |
| `displayText` | `cstring` |  |
| `iconTexture` | `number` |  |
| `startTime` | `number?` |  |
| `timeRemaining` | `number?` |  |
| `duration` | `number?` |  |
| `lockoutSchool` | `number` |  |
| `priority` | `number` |  |
| `displayType` | `number` |  |
| `auraInstanceID` | `number?` |  |
