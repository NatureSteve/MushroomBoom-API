# C_LegacySystem

- **Present in:** Retail
- **Namespace:** `C_LegacySystem` (functions are called as `C_LegacySystem.Name(...)`)
- **Blizzard system name(s):** LegacySystemUI
- **Source file(s):** `LegacySystemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentLegacyPoints](#c_legacysystemgetcurrentlegacypoints) | · | ✓ | · | · | · |
| [GetLegacyRewardTrackData](#c_legacysystemgetlegacyrewardtrackdata) | · | ✓ | · | · | · |
| [GetLegacyRewardTrackLevels](#c_legacysystemgetlegacyrewardtracklevels) | · | ✓ | · | · | · |
| [GetLegacyRewardTrackRewardsForLevel](#c_legacysystemgetlegacyrewardtrackrewardsforlevel) | · | ✓ | · | · | · |

### C_LegacySystem.GetCurrentLegacyPoints

**Versions:** Retail `[-R---]`

```lua
level = C_LegacySystem.GetCurrentLegacyPoints()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_LegacySystem.GetLegacyRewardTrackData

**Versions:** Retail `[-R---]`

```lua
data = C_LegacySystem.GetLegacyRewardTrackData()
```

| Return | Type | Notes |
|---|---|---|
| `data` | [`LegacyRewardTrackData`](#legacyrewardtrackdata) |  |

### C_LegacySystem.GetLegacyRewardTrackLevels

**Versions:** Retail `[-R---]`

```lua
levels = C_LegacySystem.GetLegacyRewardTrackLevels()
```

| Return | Type | Notes |
|---|---|---|
| `levels` | [`LegacyRewardTrackLevelInfo[]`](#legacyrewardtracklevelinfo) |  |

### C_LegacySystem.GetLegacyRewardTrackRewardsForLevel

**Versions:** Retail `[-R---]`

```lua
rewards = C_LegacySystem.GetLegacyRewardTrackRewardsForLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rewards` | [`LegacyRewardTrackRewardInfo[]`](#legacyrewardtrackrewardinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### LegacyRewardTrackData

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `renownLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `textureKit` | `textureKit` |  |
| `factionFontColor` | [`DBColorExport?`](UIColorShared.md#dbcolorexport) |  |

### LegacyRewardTrackLevelInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### LegacyRewardTrackRewardInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `icon` | `fileID?` |  |
| `name` | `cstring?` |  |
| `description` | `cstring?` |  |
| `rewardType` | `number?` |  |
