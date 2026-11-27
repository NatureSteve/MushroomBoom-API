# SpellBookConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SpellBookConstants
- **Source file(s):** `SpellBookConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### SpellBookItemType

Lua: `Enum.SpellBookItemType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Spell` | 1 |
| `FutureSpell` | 2 |
| `PetAction` | 3 |
| `Flyout` | 4 |

### SpellBookSkillLineIndex

Lua: `Enum.SpellBookSkillLineIndex`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `General` | 1 |
| `Class` | 2 |
| `MainSpec` | 3 |
| `OffSpecStart` | 4 |

### SpellBookSpellBank

Lua: `Enum.SpellBookSpellBank`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Player` | 0 |
| `Pet` | 1 |
