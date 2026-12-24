# C_SeasonInfo

- **Present in:** Forever, Retail
- **Namespace:** `C_SeasonInfo` (functions are called as `C_SeasonInfo.Name(...)`)
- **Blizzard system name(s):** SeasonInfo
- **Source file(s):** `SeasonInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentDisplaySeasonExpansion](#c_seasoninfogetcurrentdisplayseasonexpansion) | ✓ | ✓ | · | · | · |
| [GetCurrentDisplaySeasonID](#c_seasoninfogetcurrentdisplayseasonid) | ✓ | ✓ | · | · | · |
| [GetTimeUntilCurrentPVPSeasonEnd](#c_seasoninfogettimeuntilcurrentpvpseasonend) | ✓ | ✓ | · | · | · |

### C_SeasonInfo.GetCurrentDisplaySeasonExpansion

**Versions:** Forever, Retail `[FR---]`

```lua
expansionID = C_SeasonInfo.GetCurrentDisplaySeasonExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `expansionID` | `number?` |  |

### C_SeasonInfo.GetCurrentDisplaySeasonID

**Versions:** Forever, Retail `[FR---]`

```lua
seasonID = C_SeasonInfo.GetCurrentDisplaySeasonID()
```

| Return | Type | Notes |
|---|---|---|
| `seasonID` | `number` |  |

### C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd

**Versions:** Forever, Retail `[FR---]`

```lua
timeInSeconds = C_SeasonInfo.GetTimeUntilCurrentPVPSeasonEnd()
```

| Return | Type | Notes |
|---|---|---|
| `timeInSeconds` | `number` |  |
