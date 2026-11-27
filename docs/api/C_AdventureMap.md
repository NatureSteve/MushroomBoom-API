# C_AdventureMap

- **Present in:** all flavors
- **Namespace:** `C_AdventureMap` (functions are called as `C_AdventureMap.Name(...)`)
- **Blizzard system name(s):** AdventureMap
- **Source file(s):** `AdventureMapDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAdventureMapTextureKit](#c_adventuremapgetadventuremaptexturekit) | ✓ | ✓ | · | · | · |
| [GetNumMapInsets](#c_adventuremapgetnummapinsets) | ✓ | ✓ | · | · | · |
| [GetNumQuestOffers](#c_adventuremapgetnumquestoffers) | ✓ | ✓ | · | · | · |
| [GetNumZoneChoices](#c_adventuremapgetnumzonechoices) | ✓ | ✓ | · | · | · |
| [GetQuestPortraitInfo](#c_adventuremapgetquestportraitinfo) | ✓ | ✓ | · | · | · |

### C_AdventureMap.GetAdventureMapTextureKit

**Versions:** Forever, Retail `[FR---]`

```lua
adventureMapTextureKit = C_AdventureMap.GetAdventureMapTextureKit()
```

| Return | Type | Notes |
|---|---|---|
| `adventureMapTextureKit` | `textureKit` |  |

### C_AdventureMap.GetNumMapInsets

**Versions:** Forever, Retail `[FR---]`

```lua
numMapInsets = C_AdventureMap.GetNumMapInsets()
```

| Return | Type | Notes |
|---|---|---|
| `numMapInsets` | `number` |  |

### C_AdventureMap.GetNumQuestOffers

**Versions:** Forever, Retail `[FR---]`

```lua
numQuestOffers = C_AdventureMap.GetNumQuestOffers()
```

| Return | Type | Notes |
|---|---|---|
| `numQuestOffers` | `number` |  |

### C_AdventureMap.GetNumZoneChoices

**Versions:** Forever, Retail `[FR---]`

```lua
numZoneChoices = C_AdventureMap.GetNumZoneChoices()
```

| Return | Type | Notes |
|---|---|---|
| `numZoneChoices` | `number` |  |

### C_AdventureMap.GetQuestPortraitInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_AdventureMap.GetQuestPortraitInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AdventureMapQuestPortraitInfo`](#adventuremapquestportraitinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ADVENTURE_MAP_CLOSE](#adventure_map_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADVENTURE_MAP_OPEN](#adventure_map_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADVENTURE_MAP_QUEST_UPDATE](#adventure_map_quest_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADVENTURE_MAP_UPDATE_INSETS](#adventure_map_update_insets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ADVENTURE_MAP_UPDATE_POIS](#adventure_map_update_pois) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ADVENTURE_MAP_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ADVENTURE_MAP_OPEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### ADVENTURE_MAP_QUEST_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent`

### ADVENTURE_MAP_UPDATE_INSETS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### ADVENTURE_MAP_UPDATE_POIS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### AdventureMapQuestPortraitInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `portraitDisplayID` | `number` |  |
| `mountPortraitDisplayID` | `number` |  |
| `name` | `string` |  |
| `text` | `string` |  |
| `modelSceneID` | `number?` |  |
