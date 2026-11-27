# LogicConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LogicConstants
- **Source file(s):** `LogicConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### LogicLogicop

Lua: `Enum.LogicLogicop`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `And` | 1 |
| `Or` | 2 |
| `Xor` | 3 |

### LogicMathop

Lua: `Enum.LogicMathop`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Plus` | 1 |
| `Minus` | 2 |
| `Times` | 3 |
| `Div` | 4 |
| `Mod` | 5 |

### LogicRelop

Lua: `Enum.LogicRelop`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Equal` | 1 |
| `Notequal` | 2 |
| `Lt` | 3 |
| `Lteq` | 4 |
| `Gt` | 5 |
| `Gteq` | 6 |
