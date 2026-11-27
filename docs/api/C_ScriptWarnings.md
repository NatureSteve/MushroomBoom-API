# C_ScriptWarnings

- **Present in:** all flavors
- **Namespace:** `C_ScriptWarnings` (functions are called as `C_ScriptWarnings.Name(...)`)
- **Blizzard system name(s):** ScriptWarnings
- **Source file(s):** `ScriptWarningsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LUA_WARNING](#lua_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |

### LUA_WARNING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `warningText` | `cstring` |  |

Flags: `SynchronousEvent`
