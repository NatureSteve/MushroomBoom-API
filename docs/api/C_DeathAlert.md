# C_DeathAlert

- **Present in:** all flavors
- **Namespace:** `C_DeathAlert` (functions are called as `C_DeathAlert.Name(...)`)
- **Blizzard system name(s):** DeathAlert
- **Source file(s):** `DeathAlertDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [HARDCORE_DEATHS](#hardcore_deaths) | ✓ | ✓ | ✓ | ✓ |

### HARDCORE_DEATHS

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `memberName` | `cstring` |  |

Flags: `SynchronousEvent`
