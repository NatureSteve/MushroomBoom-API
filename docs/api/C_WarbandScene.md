# C_WarbandScene

- **Present in:** Forever, Retail
- **Namespace:** `C_WarbandScene` (functions are called as `C_WarbandScene.Name(...)`)
- **Blizzard system name(s):** WarbandSceneInfo
- **Source file(s):** `WarbandSceneInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetRandomEntryID](#c_warbandscenegetrandomentryid) | ✓ | ✓ | · | · | · |
| [GetWarbandSceneEntry](#c_warbandscenegetwarbandsceneentry) | ✓ | ✓ | · | · | · |
| [HasWarbandScene](#c_warbandscenehaswarbandscene) | ✓ | ✓ | · | · | · |
| [IsFavorite](#c_warbandsceneisfavorite) | ✓ | ✓ | · | · | · |
| [SearchWarbandSceneEntries](#c_warbandscenesearchwarbandsceneentries) | ✓ | ✓ | · | · | · |
| [SetFavorite](#c_warbandscenesetfavorite) | ✓ | ✓ | · | · | · |
| [WarbandScenesAvailable](#c_warbandscenewarbandscenesavailable) | ✓ | ✓ | · | · | · |

### C_WarbandScene.GetRandomEntryID

**Versions:** Forever, Retail `[FR---]`

```lua
warbandSceneID = C_WarbandScene.GetRandomEntryID()
```

| Return | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

### C_WarbandScene.GetWarbandSceneEntry

**Versions:** Forever, Retail `[FR---]`

```lua
warbandSceneEntry = C_WarbandScene.GetWarbandSceneEntry(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `warbandSceneEntry` | [`WarbandSceneEntry`](#warbandsceneentry) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.HasWarbandScene

**Versions:** Forever, Retail `[FR---]`

```lua
owned = C_WarbandScene.HasWarbandScene(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `owned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.IsFavorite

**Versions:** Forever, Retail `[FR---]`

```lua
favorite = C_WarbandScene.IsFavorite(warbandSceneID)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `favorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.SearchWarbandSceneEntries

**Versions:** Forever, Retail `[FR---]`

```lua
matchingEntryIDs = C_WarbandScene.SearchWarbandSceneEntries(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`WarbandSceneSearchInfo`](#warbandscenesearchinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `matchingEntryIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.SetFavorite

**Versions:** Forever, Retail `[FR---]`

```lua
C_WarbandScene.SetFavorite(warbandSceneID, favorite)
```

| Argument | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` |  |
| `favorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WarbandScene.WarbandScenesAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
areWarbandScenesAvailable = C_WarbandScene.WarbandScenesAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `areWarbandScenesAvailable` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [NEW_WARBAND_SCENE_ADDED](#new_warband_scene_added) | ✓ | ✓ | · | · | · |
| [WARBAND_SCENE_FAVORITES_UPDATED](#warband_scene_favorites_updated) | ✓ | ✓ | · | · | · |

### NEW_WARBAND_SCENE_ADDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `warbandScenID` | `number` |  |

Flags: `SynchronousEvent`

### WARBAND_SCENE_FAVORITES_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### WarbandSceneEntry

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `warbandSceneID` | `number` | default `0` |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `quality` | `number` |  |
| `textureKit` | `textureKit` |  |
| `isFavorite` | `bool` | default `False` |
| `hasFanfare` | `bool` | default `False` |
| `sourceType` | `number` | default `0` |

### WarbandSceneSearchInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ownedOnly` | `bool` | default `False` |
| `favoritesOnly` | `bool` | default `False` |
