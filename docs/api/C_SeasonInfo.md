# C_SeasonInfo

- **Present in:** Retail
- **Namespace:** `C_SeasonInfo` (functions are called as `C_SeasonInfo.Name(...)`)
- **Blizzard system name(s):** SeasonInfo
- **Source file(s):** `SeasonInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCurrentDisplaySeasonExpansion](#c_seasoninfogetcurrentdisplayseasonexpansion) | ✓ | · | · | · |
| [GetCurrentDisplaySeasonID](#c_seasoninfogetcurrentdisplayseasonid) | ✓ | · | · | · |

### C_SeasonInfo.GetCurrentDisplaySeasonExpansion

**Versions:** Retail `[R---]`

```lua
expansionID = C_SeasonInfo.GetCurrentDisplaySeasonExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `expansionID` | `number?` |  |

### C_SeasonInfo.GetCurrentDisplaySeasonID

**Versions:** Retail `[R---]`

```lua
seasonID = C_SeasonInfo.GetCurrentDisplaySeasonID()
```

| Return | Type | Notes |
|---|---|---|
| `seasonID` | `number` |  |
