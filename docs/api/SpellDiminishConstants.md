# SpellDiminishConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SpellDiminishConstants
- **Source file(s):** `SpellDiminishConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### SpellDiminishCategory

Lua: `Enum.SpellDiminishCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Root` | 0 |
| `Taunt` | 1 |
| `Stun` | 2 |
| `AoEKnockback` | 3 |
| `Incapacitate` | 4 |
| `Disorient` | 5 |
| `Silence` | 6 |
| `Disarm` | 7 |

### SpellDiminishRuleset

Lua: `Enum.SpellDiminishRuleset`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PvE` | 1 |
| `PvP` | 2 |
