# C_InvasionInfo

- **Present in:** Forever, Retail
- **Namespace:** `C_InvasionInfo` (functions are called as `C_InvasionInfo.Name(...)`)
- **Blizzard system name(s):** InvasionInfo
- **Source file(s):** `InvasionInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreInvasionsAvailable](#c_invasioninfoareinvasionsavailable) | ✓ | ✓ | · | · | · |
| [GetInvasionForUiMapID](#c_invasioninfogetinvasionforuimapid) | ✓ | ✓ | · | · | · |
| [GetInvasionInfo](#c_invasioninfogetinvasioninfo) | ✓ | ✓ | · | · | · |
| [GetInvasionTimeLeft](#c_invasioninfogetinvasiontimeleft) | ✓ | ✓ | · | · | · |

### C_InvasionInfo.AreInvasionsAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
areInvasionsAvailable = C_InvasionInfo.AreInvasionsAvailable()
```

> Returns true if invasions are active in the same physical area as the player.

| Return | Type | Notes |
|---|---|---|
| `areInvasionsAvailable` | `bool` |  |

### C_InvasionInfo.GetInvasionForUiMapID

**Versions:** Forever, Retail `[FR---]`

```lua
invasionID = C_InvasionInfo.GetInvasionForUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `invasionID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_InvasionInfo.GetInvasionInfo

**Versions:** Forever, Retail `[FR---]`

```lua
invasionInfo = C_InvasionInfo.GetInvasionInfo(invasionID)
```

| Argument | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `invasionInfo` | [`InvasionMapInfo`](#invasionmapinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_InvasionInfo.GetInvasionTimeLeft

**Versions:** Forever, Retail `[FR---]`

```lua
timeLeftMinutes = C_InvasionInfo.GetInvasionTimeLeft(invasionID)
```

| Argument | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `timeLeftMinutes` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### InvasionMapInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `invasionID` | `number` |  |
| `name` | `string` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `atlasName` | `textureAtlas` |  |
| `rewardQuestID` | `number?` |  |
