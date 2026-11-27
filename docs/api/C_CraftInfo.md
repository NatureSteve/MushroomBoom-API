# C_CraftInfo

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_CraftInfo` (functions are called as `C_CraftInfo.Name(...)`)
- **Blizzard system name(s):** CraftInfo
- **Source file(s):** `CraftInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CRAFT_CLOSE](#craft_close) | · | · | ✓ | ✓ | ✓ |
| [CRAFT_SHOW](#craft_show) | · | · | ✓ | ✓ | ✓ |
| [CRAFT_UPDATE](#craft_update) | · | · | ✓ | ✓ | ✓ |

### CRAFT_CLOSE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `UniqueEvent`

### CRAFT_SHOW

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `UniqueEvent`

### CRAFT_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `UniqueEvent`
