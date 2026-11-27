# C_AlliedRaces

- **Present in:** Forever, Retail
- **Namespace:** `C_AlliedRaces` (functions are called as `C_AlliedRaces.Name(...)`)
- **Blizzard system name(s):** AlliedRaces
- **Source file(s):** `AlliedRacesFrameDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllRacialAbilitiesFromID](#c_alliedracesgetallracialabilitiesfromid) | ✓ | ✓ | · | · | · |
| [GetRaceInfoByID](#c_alliedracesgetraceinfobyid) | ✓ | ✓ | · | · | · |

### C_AlliedRaces.GetAllRacialAbilitiesFromID

**Versions:** Forever, Retail `[FR---]`

```lua
allDisplayInfo = C_AlliedRaces.GetAllRacialAbilitiesFromID(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `allDisplayInfo` | [`AlliedRaceRacialAbility[]`](#alliedraceracialability) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AlliedRaces.GetRaceInfoByID

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_AlliedRaces.GetRaceInfoByID(raceID)
```

| Argument | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AlliedRaceInfo`](#alliedraceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ALLIED_RACE_CLOSE](#allied_race_close) | ✓ | ✓ | · | · | · |
| [ALLIED_RACE_OPEN](#allied_race_open) | ✓ | ✓ | · | · | · |

### ALLIED_RACE_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ALLIED_RACE_OPEN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AlliedRaceInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `maleModelID` | `number` |  |
| `femaleModelID` | `number` |  |
| `achievementIds` | `number[]` |  |
| `maleName` | `cstring` |  |
| `femaleName` | `cstring` |  |
| `description` | `cstring` |  |
| `raceFileString` | `cstring` |  |
| `crestAtlas` | `textureAtlas` |  |
| `modelBackgroundAtlas` | `textureAtlas` |  |
| `bannerColor` | `colorRGB (ColorMixin)` |  |

### AlliedRaceRacialAbility

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
