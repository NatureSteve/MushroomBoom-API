# C_VignetteInfo

- **Present in:** all flavors
- **Namespace:** `C_VignetteInfo` (functions are called as `C_VignetteInfo.Name(...)`)
- **Blizzard system name(s):** Vignette
- **Source file(s):** `VignetteInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FindBestUniqueVignette](#c_vignetteinfofindbestuniquevignette) | ✓ | ✓ | · | · | · |
| [GetHealthPercent](#c_vignetteinfogethealthpercent) | ✓ | ✓ | · | · | · |
| [GetRecommendedGroupSize](#c_vignetteinfogetrecommendedgroupsize) | ✓ | ✓ | · | · | · |
| [GetVignetteInfo](#c_vignetteinfogetvignetteinfo) | ✓ | ✓ | · | · | · |
| [GetVignettePosition](#c_vignetteinfogetvignetteposition) | ✓ | ✓ | · | · | · |
| [GetVignettes](#c_vignetteinfogetvignettes) | ✓ | ✓ | · | · | · |

### C_VignetteInfo.FindBestUniqueVignette

**Versions:** Forever, Retail `[FR---]`

```lua
bestUniqueVignetteIndex = C_VignetteInfo.FindBestUniqueVignette(vignetteGUIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUIDs` | `WOWGUID[]` |  |

| Return | Type | Notes |
|---|---|---|
| `bestUniqueVignetteIndex` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetHealthPercent

**Versions:** Forever, Retail `[FR---]`

```lua
healthPct = C_VignetteInfo.GetHealthPercent(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `healthPct` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetRecommendedGroupSize

**Versions:** Forever, Retail `[FR---]`

```lua
minGroupSize, maxGroupSize = C_VignetteInfo.GetRecommendedGroupSize(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `minGroupSize` | `number` |  |
| `maxGroupSize` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignetteInfo

**Versions:** Forever, Retail `[FR---]`

```lua
vignetteInfo = C_VignetteInfo.GetVignetteInfo(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `vignetteInfo` | [`VignetteInfo?`](#vignetteinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignettePosition

**Versions:** Forever, Retail `[FR---]`

```lua
vignettePosition, vignetteFacing = C_VignetteInfo.GetVignettePosition(vignetteGUID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `vignettePosition` | `vector2 (Vector2DMixin)` |  |
| `vignetteFacing` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_VignetteInfo.GetVignettes

**Versions:** Forever, Retail `[FR---]`

```lua
vignetteGUIDs = C_VignetteInfo.GetVignettes()
```

| Return | Type | Notes |
|---|---|---|
| `vignetteGUIDs` | `WOWGUID[]` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [VIGNETTES_UPDATED](#vignettes_updated) | ✓ | ✓ | · | · | · |
| [VIGNETTE_MINIMAP_UPDATED](#vignette_minimap_updated) | ✓ | ✓ | · | · | · |

### VIGNETTES_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### VIGNETTE_MINIMAP_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `onMinimap` | `bool` |  |

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### VignetteInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `objectGUID` | `WOWGUID` |  |
| `name` | `cstring` |  |
| `isDead` | `bool` |  |
| `onWorldMap` | `bool` |  |
| `zoneInfiniteAOI` | `bool` |  |
| `onMinimap` | `bool` |  |
| `isUnique` | `bool` |  |
| `inFogOfWar` | `bool` |  |
| `atlasName` | `textureAtlas` |  |
| `hasTooltip` | `bool` |  |
| `vignetteID` | `number` |  |
| `type` | [`VignetteType`](VignetteConstants.md#vignettetype) |  |
| `rewardQuestID` | `number` |  |
| `tooltipWidgetSet` | `number?` |  |
| `iconWidgetSet` | `number?` |  |
| `addPaddingAboveTooltipWidgets` | `bool?` |  |
| `mapPin` | [`UIMapPinInfo?`](UIMapPinShared.md#uimappininfo) |  |
| `objectiveType` | [`VignetteObjectiveType?`](VignetteConstants.md#vignetteobjectivetype) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |
| `objectGUID` | `WOWGUID` |  |
| `name` | `cstring` |  |
| `isDead` | `bool` |  |
| `onWorldMap` | `bool` |  |
| `onMinimap` | `bool` |  |
| `isUnique` | `bool` |  |
| `inFogOfWar` | `bool` |  |
| `atlasName` | `textureAtlas` |  |
| `hasTooltip` | `bool` |  |
| `vignetteID` | `number` |  |
| `type` | [`VignetteType`](VignetteConstants.md#vignettetype) |  |
| `rewardQuestID` | `number` |  |
