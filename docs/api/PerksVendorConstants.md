# PerksVendorConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PerksVendorConstants
- **Source file(s):** `PerksVendorConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CriteriaRequiredValue

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |
| `requiredValue` | `number` |  |

### CriteriaRequirement

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |
| `requirementText` | `string` |  |

### PerksVendorCategoryType

Lua: `Enum.PerksVendorCategoryType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Transmog` | 1 |
| `Mount` | 2 |
| `Pet` | 3 |
| `Toy` | 5 |
| `Illusion` | 7 |
| `Transmogset` | 8 |
| `WarbandScene` | 9 |
| `Stipend` | 20 |
| `Activity` | 21 |
| `GmAdjustment` | 22 |
| `Achievement` | 23 |
| `RefundUnused` | 24 |
