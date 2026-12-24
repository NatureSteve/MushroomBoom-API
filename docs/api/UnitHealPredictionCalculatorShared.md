# UnitHealPredictionCalculatorShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UnitHealPredictionCalculatorShared
- **Source file(s):** `UnitHealPredictionCalculatorSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### UnitDamageAbsorbClampMode

Lua: `Enum.UnitDamageAbsorbClampMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `MissingHealth` | 0 |
| `MissingHealthWithoutIncomingHeals` | 1 |
| `MaximumHealth` | 2 |

### UnitDamageAbsorbInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied damage absorb affects with potential reductions from clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitHealAbsorbClampMode

Lua: `Enum.UnitHealAbsorbClampMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CurrentHealth` | 0 |
| `MaximumHealth` | 1 |

### UnitHealAbsorbInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of applied heal absorb affects with potential reductions from incoming heals and clamping included. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitHealAbsorbMode

Lua: `Enum.UnitHealAbsorbMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ReducedByIncomingHeals` | 0 |
| `Total` | 1 |

### UnitHealPredictionValues

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `health` | `number` | default `0` |
| `healthMax` | `number` | default `0` |
| `totalIncomingHeals` | `number` | default `0` |
| `totalIncomingHealsFromHealer` | `number` | default `0` |
| `totalDamageAbsorbs` | `number` | default `0` |
| `totalHealAbsorbs` | `number` | default `0` |

### UnitIncomingHealClampMode

Lua: `Enum.UnitIncomingHealClampMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `MissingHealth` | 0 |
| `MaximumHealth` | 1 |

### UnitIncomingHealInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` | Amount of incoming heals across all units with potential reductions from heal absorb effects included. |
| `amountFromHealer` | `number` | Amount of incoming heals from the healer unit. Will never exceed the all-units value. |
| `amountFromOthers` | `number` | Amount of incoming heals from units other than theh healer. Calculated as the difference between amount and amount-from-healer. |
| `clamped` | `bool` | If true, the value is in excess of the clamp boundary. |

### UnitMaximumHealthMode

Lua: `Enum.UnitMaximumHealthMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Default` | 0 |
| `WithAbsorbs` | 1 |

**In Retail:**

| Name | Value |
|---|---|
| `Default` | 0 |
| `WithAbsorbs` | 1 |
| `ExpandToFitAbsorbs` | 2 |
