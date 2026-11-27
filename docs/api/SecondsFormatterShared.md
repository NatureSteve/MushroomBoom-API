# SecondsFormatterShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SecondsFormatterShared
- **Source file(s):** `SecondsFormatterSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### SecondsFormatterAbbreviation

Lua: `Enum.SecondsFormatterAbbreviation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Truncate` | 1 |
| `OneLetter` | 2 |

### SecondsFormatterInterval

Lua: `Enum.SecondsFormatterInterval`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Seconds` | 0 |
| `Minutes` | 1 |
| `Hours` | 2 |
| `Days` | 3 |

### SecondsFormatterIntervalWhitespace

Lua: `Enum.SecondsFormatterIntervalWhitespace`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Preserve` | 0 |
| `Strip` | 1 |
| `StripIgnoreLocale` | 2 |

### SecondsFormatterRounding

Lua: `Enum.SecondsFormatterRounding`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `RoundUp` | 0 |
| `Truncate` | 1 |
