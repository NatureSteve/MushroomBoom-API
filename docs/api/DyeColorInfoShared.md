# DyeColorInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DyeColorInfoShared
- **Source file(s):** `DyeColorInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DyeColorCategoryDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |

### DyeColorDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `dyeColorCategoryID` | `number` |  |
| `name` | `cstring` |  |
| `sortOrder` | `number` |  |
| `swatchColorStart` | `colorRGB (ColorMixin)` |  |
| `swatchColorEnd` | `colorRGB (ColorMixin)` |  |
| `itemID` | `number?` | The consumable item used to apply this Dye Color; May be nil if dye color does not have an associated item |
| `numOwned` | `number` | The number of this dye's consumable item owned by the player; Includes both held and banked items; Will be 0 if dye has no associated item |
