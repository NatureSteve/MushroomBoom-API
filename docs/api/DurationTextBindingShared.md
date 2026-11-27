# DurationTextBindingShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DurationTextBindingShared
- **Source file(s):** `DurationTextBindingSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DurationTextBindingColorOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |
| `property` | [`DurationTextBindingProperty`](#durationtextbindingproperty) |  |

### DurationTextBindingFormatComponent

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `property` | [`DurationTextBindingProperty`](#durationtextbindingproperty) | The duration property sampled for this format component. |
| `formatter` | `NumericFormatter` | The numeric formatter used to convert the sampled duration property into text. |

### DurationTextBindingFormatOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `formatString` | `stringView` |  |
| `components` | [`DurationTextBindingFormatComponent[]`](#durationtextbindingformatcomponent) |  |

### DurationTextBindingProperty

Lua: `Enum.DurationTextBindingProperty`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `RemainingDuration` | 0 |
| `RemainingPercent` | 1 |
| `ElapsedDuration` | 2 |
| `ElapsedPercent` | 3 |
| `TotalDuration` | 4 |
| `StartTime` | 5 |
| `EndTime` | 6 |
