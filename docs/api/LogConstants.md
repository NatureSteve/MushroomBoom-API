# LogConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LogConstants
- **Source file(s):** `LogConstantsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### LogPriority

Lua: `Enum.LogPriority`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Fatal` | 1 |
| `Error` | 2 |
| `Warning` | 3 |
| `Normal` | 10 |
| `Debug` | 30 |
| `Spam` | 40 |
