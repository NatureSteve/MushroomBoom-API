# C_Seasons

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_Seasons` (functions are called as `C_Seasons.Name(...)`)
- **Blizzard system name(s):** SeasonsScripts
- **Source file(s):** `SeasonsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActiveSeason](#c_seasonsgetactiveseason) | · | · | ✓ | ✓ | ✓ |
| [HasActiveSeason](#c_seasonshasactiveseason) | · | · | ✓ | ✓ | ✓ |

### C_Seasons.GetActiveSeason

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
seasonID = C_Seasons.GetActiveSeason()
```

| Return | Type | Notes |
|---|---|---|
| `seasonID` | `number?` |  |

### C_Seasons.HasActiveSeason

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
value = C_Seasons.HasActiveSeason()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `bool` |  |
