# BattlePetConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** BattlePetConstants
- **Source file(s):** `BattlePetConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### BattlePetAction

Lua: `Enum.BattlePetAction`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Ability` | 1 |
| `SwitchPet` | 2 |
| `Trap` | 3 |
| `Skip` | 4 |

### BattlePetBreedQuality

Lua: `Enum.BattlePetBreedQuality`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Poor` | 0 |
| `Common` | 1 |
| `Uncommon` | 2 |
| `Rare` | 3 |
| `Epic` | 4 |
| `Legendary` | 5 |

### BattlePetOwner

Lua: `Enum.BattlePetOwner`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Weather` | 0 |
| `Ally` | 1 |
| `Enemy` | 2 |

### BattlePetSources

Lua: `Enum.BattlePetSources`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Drop` | 0 |
| `Quest` | 1 |
| `Vendor` | 2 |
| `Profession` | 3 |
| `WildPet` | 4 |
| `Achievement` | 5 |
| `WorldEvent` | 6 |
| `Promotion` | 7 |
| `Tcg` | 8 |
| `PetStore` | 9 |
| `Discovery` | 10 |
| `TradingPost` | 11 |
