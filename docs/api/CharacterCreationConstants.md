# CharacterCreationConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CharacterCreationConstants
- **Source file(s):** `CharacterCreationConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CharCreateAnimTurnType

Lua: `Enum.CharCreateAnimTurnType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Normal` | 0 |
| `Torso` | 1 |

### CharSectionCondition

Lua: `Enum.CharSectionCondition`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AlliedRace` | 0 |
| `HeritageArmor` | 1 |
| `ConditionalAppeareance` | 2 |
| `RaceClassCombo` | 3 |

### RestrictionType

Lua: `Enum.RestrictionType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `ServerExpansion` | 1 |
| `AccountExpansion` | 2 |
| `Achievement` | 3 |
| `Entitlement` | 4 |
