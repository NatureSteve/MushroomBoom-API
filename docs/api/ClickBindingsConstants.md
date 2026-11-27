# ClickBindingsConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ClickBindingsConstants
- **Source file(s):** `ClickBindingsConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ClickBindingInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`ClickBindingType`](#clickbindingtype) |  |
| `actionID` | `number` | Base spellID for spell, macro index for macro, ClickBindingInteraction for interaction, spellID for PetAction |
| `button` | `cstring` |  |
| `modifiers` | `number` |  |

### ClickBindingInteraction

Lua: `Enum.ClickBindingInteraction`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Target` | 1 |
| `OpenContextMenu` | 2 |

### ClickBindingType

Lua: `Enum.ClickBindingType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Spell` | 1 |
| `Macro` | 2 |
| `Interaction` | 3 |
| `PetAction` | 4 |
