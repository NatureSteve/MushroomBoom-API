# C_Map

- **Present in:** all flavors
- **Namespace:** `C_Map` (functions are called as `C_Map.Name(...)`)
- **Blizzard system name(s):** MapUI
- **Source file(s):** `MapDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanSetUserWaypointOnMap](#c_mapcansetuserwaypointonmap) | ✓ | ✓ | · | · | · |
| [ClearUserWaypoint](#c_mapclearuserwaypoint) | ✓ | ✓ | · | · | · |
| [CloseWorldMapInteraction](#c_mapcloseworldmapinteraction) | ✓ | ✓ | · | · | · |
| [GetAreaInfo](#c_mapgetareainfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBestMapForUnit](#c_mapgetbestmapforunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBountySetIDForMap](#c_mapgetbountysetidformap) | · | · | ✓ | ✓ | ✓ |
| [GetBountySetMaps](#c_mapgetbountysetmaps) | ✓ | ✓ | · | · | · |
| [GetFallbackWorldMapID](#c_mapgetfallbackworldmapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtBackgroundAtlas](#c_mapgetmapartbackgroundatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtHelpTextPosition](#c_mapgetmaparthelptextposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtID](#c_mapgetmapartid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtLayerTextures](#c_mapgetmapartlayertextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtLayers](#c_mapgetmapartlayers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapArtZoneTextPosition](#c_mapgetmapartzonetextposition) | ✓ | ✓ | · | · | · |
| [GetMapBannersForMap](#c_mapgetmapbannersformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapChildrenInfo](#c_mapgetmapchildreninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapDisplayInfo](#c_mapgetmapdisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapGroupID](#c_mapgetmapgroupid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapGroupMembersInfo](#c_mapgetmapgroupmembersinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapHighlightInfoAtPosition](#c_mapgetmaphighlightinfoatposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapHighlightPulseInfo](#c_mapgetmaphighlightpulseinfo) | ✓ | ✓ | · | · | · |
| [GetMapInfo](#c_mapgetmapinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapInfoAtPosition](#c_mapgetmapinfoatposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapLevels](#c_mapgetmaplevels) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapLinksForMap](#c_mapgetmaplinksformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapPosFromWorldPos](#c_mapgetmapposfromworldpos) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapRectOnMap](#c_mapgetmaprectonmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapWorldSize](#c_mapgetmapworldsize) | ✓ | ✓ | · | · | · |
| [GetPlayerMapPosition](#c_mapgetplayermapposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUserWaypoint](#c_mapgetuserwaypoint) | ✓ | ✓ | · | · | · |
| [GetUserWaypointFromHyperlink](#c_mapgetuserwaypointfromhyperlink) | ✓ | ✓ | · | · | · |
| [GetUserWaypointHyperlink](#c_mapgetuserwaypointhyperlink) | ✓ | ✓ | · | · | · |
| [GetUserWaypointPositionForMap](#c_mapgetuserwaypointpositionformap) | ✓ | ✓ | · | · | · |
| [GetWorldPosFromMapPos](#c_mapgetworldposfrommappos) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasUserWaypoint](#c_maphasuserwaypoint) | ✓ | ✓ | · | · | · |
| [IsCityMap](#c_mapiscitymap) | ✓ | ✓ | · | · | · |
| [IsMapValidForNavBarDropdown](#c_mapismapvalidfornavbardropdown) | ✓ | ✓ | · | · | · |
| [MapHasArt](#c_mapmaphasart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenWorldMap](#c_mapopenworldmap) | ✓ | ✓ | · | · | · |
| [RequestPreloadMap](#c_maprequestpreloadmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUserWaypoint](#c_mapsetuserwaypoint) | ✓ | ✓ | · | · | · |

### C_Map.CanSetUserWaypointOnMap

**Versions:** Forever, Retail `[FR---]`

```lua
canSet = C_Map.CanSetUserWaypointOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.ClearUserWaypoint

**Versions:** Forever, Retail `[FR---]`

```lua
C_Map.ClearUserWaypoint()
```

### C_Map.CloseWorldMapInteraction

**Versions:** Forever, Retail `[FR---]`

```lua
C_Map.CloseWorldMapInteraction()
```

### C_Map.GetAreaInfo

**Versions:** all flavors `[FRETM]`

```lua
name = C_Map.GetAreaInfo(areaID)
```

| Argument | Type | Notes |
|---|---|---|
| `areaID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetBestMapForUnit

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = C_Map.GetBestMapForUnit(unitToken)
```

> Only works for the player and party members.

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetBountySetIDForMap

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
bountySetID = C_Map.GetBountySetIDForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bountySetID` | `number` |  |

### C_Map.GetBountySetMaps

**Versions:** Forever, Retail `[FR---]`

```lua
mapIDs = C_Map.GetBountySetMaps(bountySetID)
```

| Argument | Type | Notes |
|---|---|---|
| `bountySetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetFallbackWorldMapID

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = C_Map.GetFallbackWorldMapID()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### C_Map.GetMapArtBackgroundAtlas

**Versions:** all flavors `[FRETM]`

```lua
atlasName = C_Map.GetMapArtBackgroundAtlas(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `atlasName` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtHelpTextPosition

**Versions:** all flavors `[FRETM]`

```lua
position = C_Map.GetMapArtHelpTextPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `position` | [`MapCanvasPosition`](MapConstants.md#mapcanvasposition) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtID

**Versions:** all flavors `[FRETM]`

```lua
uiMapArtID = C_Map.GetMapArtID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapArtID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtLayerTextures

**Versions:** all flavors `[FRETM]`

```lua
textures = C_Map.GetMapArtLayerTextures(uiMapID, layerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `layerIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `textures` | `fileID[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtLayers

**Versions:** all flavors `[FRETM]`

```lua
layerInfo = C_Map.GetMapArtLayers(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `layerInfo` | [`UiMapLayerInfo[]`](#uimaplayerinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapArtZoneTextPosition

**Versions:** Forever, Retail `[FR---]`

```lua
position = C_Map.GetMapArtZoneTextPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `position` | [`MapCanvasPosition`](MapConstants.md#mapcanvasposition) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapBannersForMap

**Versions:** all flavors `[FRETM]`

```lua
mapBanners = C_Map.GetMapBannersForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapBanners` | [`MapBannerInfo[]`](#mapbannerinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapChildrenInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Map.GetMapChildrenInfo(uiMapID, mapType?, allDescendants?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapType` | [`UIMapType?`](MapConstants.md#uimaptype) |  |
| `allDescendants` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UiMapDetails[]`](#uimapdetails) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
hideIcons = C_Map.GetMapDisplayInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hideIcons` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapGroupID

**Versions:** all flavors `[FRETM]`

```lua
uiMapGroupID = C_Map.GetMapGroupID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapGroupID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapGroupMembersInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Map.GetMapGroupMembersInfo(uiMapGroupID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapGroupID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UiMapGroupMemberInfo[]`](#uimapgroupmemberinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapHighlightInfoAtPosition

**Versions:** all flavors `[FRETM]`

```lua
fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY = C_Map.GetMapHighlightInfoAtPosition(uiMapID, x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapHighlightPulseInfo

**Versions:** Forever, Retail `[FR---]`

```lua
fileDataID, atlasID, texturePercentageX, texturePercentageY, textureX, textureY, scrollChildX, scrollChildY = C_Map.GetMapHighlightPulseInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Map.GetMapInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UiMapDetails`](#uimapdetails) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapInfoAtPosition

**Versions:** all flavors `[FRETM]`

```lua
info = C_Map.GetMapInfoAtPosition(uiMapID, x, y, ignoreZoneMapPositionData?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `ignoreZoneMapPositionData` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`UiMapDetails`](#uimapdetails) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapLevels

**Versions:** all flavors `[FRETM]`

```lua
playerMinLevel, playerMaxLevel, petMinLevel, petMaxLevel = C_Map.GetMapLevels(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `playerMinLevel` | `number` |  |
| `playerMaxLevel` | `number` |  |
| `petMinLevel` | `number` | default `0` |
| `petMaxLevel` | `number` | default `0` |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapLinksForMap

**Versions:** all flavors `[FRETM]`

```lua
mapLinks = C_Map.GetMapLinksForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapLinks` | [`MapLinkInfo[]`](#maplinkinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapPosFromWorldPos

**Versions:** all flavors `[FRETM]`

```lua
uiMapID, mapPosition = C_Map.GetMapPosFromWorldPos(continentID, worldPosition, overrideUiMapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `continentID` | `number` |  |
| `worldPosition` | `vector2 (Vector2DMixin)` |  |
| `overrideUiMapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapPosition` | `vector2 (Vector2DMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapRectOnMap

**Versions:** all flavors `[FRETM]`

```lua
minX, maxX, minY, maxY = C_Map.GetMapRectOnMap(uiMapID, topUiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `topUiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `minX` | `number` |  |
| `maxX` | `number` |  |
| `minY` | `number` |  |
| `maxY` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetMapWorldSize

**Versions:** Forever, Retail `[FR---]`

```lua
width, height = C_Map.GetMapWorldSize(uiMapID)
```

> Returns the size in yards of the area represented by the map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `width` | `number` |  |
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetPlayerMapPosition

**Versions:** all flavors `[FRETM]`

```lua
position = C_Map.GetPlayerMapPosition(uiMapID, unitToken)
```

> Only works for the player and party members.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `position` | `vector2 (Vector2DMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.GetUserWaypoint

**Versions:** Forever, Retail `[FR---]`

```lua
point = C_Map.GetUserWaypoint()
```

| Return | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

Flags: `MayReturnNothing`

### C_Map.GetUserWaypointFromHyperlink

**Versions:** Forever, Retail `[FR---]`

```lua
point = C_Map.GetUserWaypointFromHyperlink(hyperlink)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetUserWaypointHyperlink

**Versions:** Forever, Retail `[FR---]`

```lua
hyperlink = C_Map.GetUserWaypointHyperlink()
```

| Return | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

Flags: `MayReturnNothing`

### C_Map.GetUserWaypointPositionForMap

**Versions:** Forever, Retail `[FR---]`

```lua
mapPosition = C_Map.GetUserWaypointPositionForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapPosition` | `vector2 (Vector2DMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.GetWorldPosFromMapPos

**Versions:** all flavors `[FRETM]`

```lua
continentID, worldPosition = C_Map.GetWorldPosFromMapPos(uiMapID, mapPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `mapPosition` | `vector2 (Vector2DMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `continentID` | `number` |  |
| `worldPosition` | `vector2 (Vector2DMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Map.HasUserWaypoint

**Versions:** Forever, Retail `[FR---]`

```lua
hasUserWaypoint = C_Map.HasUserWaypoint()
```

| Return | Type | Notes |
|---|---|---|
| `hasUserWaypoint` | `bool` |  |

### C_Map.IsCityMap

**Versions:** Forever, Retail `[FR---]`

```lua
isCityMap = C_Map.IsCityMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCityMap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.IsMapValidForNavBarDropdown

**Versions:** Forever, Retail `[FR---]`

```lua
isValid = C_Map.IsMapValidForNavBarDropdown(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.MapHasArt

**Versions:** all flavors `[FRETM]`

```lua
hasArt = C_Map.MapHasArt(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasArt` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.OpenWorldMap

**Versions:** Forever, Retail `[FR---]`

```lua
C_Map.OpenWorldMap(uiMapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Map.RequestPreloadMap

**Versions:** all flavors `[FRETM]`

```lua
C_Map.RequestPreloadMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Map.SetUserWaypoint

**Versions:** Forever, Retail `[FR---]`

```lua
wasSet = C_Map.SetUserWaypoint(point)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `UiMapPoint` |  |

| Return | Type | Notes |
|---|---|---|
| `wasSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [NEW_WMO_CHUNK](#new_wmo_chunk) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_MAP_CHANGED](#player_map_changed) | ✓ | ✓ | · | · | · |
| [USER_WAYPOINT_UPDATED](#user_waypoint_updated) | ✓ | ✓ | · | · | · |
| [WORLD_MAP_OPEN](#world_map_open) | ✓ | ✓ | · | · | · |
| [ZONE_CHANGED](#zone_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZONE_CHANGED_INDOORS](#zone_changed_indoors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ZONE_CHANGED_NEW_AREA](#zone_changed_new_area) | ✓ | ✓ | ✓ | ✓ | ✓ |

### NEW_WMO_CHUNK

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_MAP_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `oldMapID` | `number` |  |
| `newMapID` | `number` |  |

Flags: `SynchronousEvent`

### USER_WAYPOINT_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### WORLD_MAP_OPEN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

Flags: `SynchronousEvent`

### ZONE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ZONE_CHANGED_INDOORS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ZONE_CHANGED_NEW_AREA

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MapBannerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `uiTextureKit` | `textureKit?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |

### MapLinkInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `linkedUiMapID` | `number` |  |

### UiMapDetails

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `name` | `cstring` |  |
| `mapType` | [`UIMapType`](MapConstants.md#uimaptype) |  |
| `parentMapID` | `number` |  |
| `flags` | [`UIMapFlag`](MapConstants.md#uimapflag) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `name` | `cstring` |  |
| `mapType` | [`UIMapType`](MapConstants.md#uimaptype) |  |
| `parentMapID` | `number` |  |

### UiMapGroupMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `relativeHeightIndex` | `number` |  |
| `name` | `cstring` |  |

### UiMapHighlightInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `fileDataID` | `fileID` |  |
| `atlasID` | `textureAtlas` |  |
| `texturePercentageX` | `number` |  |
| `texturePercentageY` | `number` |  |
| `textureX` | `number` |  |
| `textureY` | `number` |  |
| `scrollChildX` | `number` |  |
| `scrollChildY` | `number` |  |

### UiMapLayerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `layerWidth` | `number` |  |
| `layerHeight` | `number` |  |
| `tileWidth` | `number` |  |
| `tileHeight` | `number` |  |
| `minScale` | `number` |  |
| `maxScale` | `number` |  |
| `additionalZoomSteps` | `number` |  |
