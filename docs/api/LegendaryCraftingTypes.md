# LegendaryCraftingTypes

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LegendaryCraftingTypes
- **Source file(s):** `LegendaryCraftingTypesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CurrencyCost

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number` |  |

### RuneforgeItemPreviewInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `itemLevel` | `number` |  |
| `itemName` | `string` |  |

### RuneforgeLegendaryComponentInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |
| `modifiers` | `number[]` |  |

### RuneforgeLegendaryCraftDescription

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |
| `runeforgePowerID` | `number` |  |
| `modifiers` | `number[]` |  |

### RuneforgePower

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `runeforgePowerID` | `number` |  |
| `state` | [`RuneforgePowerState`](#runeforgepowerstate) |  |
| `name` | `cstring` |  |
| `descriptionSpellID` | `number` |  |
| `description` | `string` |  |
| `source` | `cstring?` |  |
| `iconFileID` | `fileID` |  |
| `specName` | `cstring?` |  |
| `matchesSpec` | `bool` |  |
| `matchesCovenant` | `bool` |  |
| `covenantID` | `number?` |  |
| `slots` | `cstring[]` |  |

### RuneforgePowerFilter

Lua: `Enum.RuneforgePowerFilter`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `All` | 0 |
| `Relevant` | 1 |
| `Available` | 2 |
| `Unavailable` | 3 |

### RuneforgePowerState

Lua: `Enum.RuneforgePowerState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Available` | 0 |
| `Unavailable` | 1 |
| `Invalid` | 2 |
