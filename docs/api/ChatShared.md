# ChatShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ChatShared
- **Source file(s):** `ChatSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AddonMessageParams

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `prefix` | `cstring` |  |
| `message` | `cstring` |  |
| `chatType` | `cstring?` | ChatType, defaults to SLASH_CMD_PARTY. |
| `target` | `cstring?` | Only applies for targeted channels |
