# AddOnConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** AddOnConstants
- **Source file(s):** `AddOnConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AddOnEnableState

Lua: `Enum.AddOnEnableState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Some` | 1 |
| `All` | 2 |

### AddOnSecurityStatus

Lua: `Enum.AddOnSecurityStatus`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Secure` | 0 |
| `Insecure` | 1 |
| `Banned` | 2 |
| `NotAvailable` | 3 |
