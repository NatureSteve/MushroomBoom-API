# C_AreaPoiInfo

- **Present in:** all flavors
- **Namespace:** `C_AreaPoiInfo` (functions are called as `C_AreaPoiInfo.Name(...)`)
- **Blizzard system name(s):** AreaPoiInfo
- **Source file(s):** `AreaPoiInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAreaPOIForMap](#c_areapoiinfogetareapoiformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAreaPOIInfo](#c_areapoiinfogetareapoiinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAreaPOISecondsLeft](#c_areapoiinfogetareapoisecondsleft) | ✓ | ✓ | · | · | · |
| [GetAreaPOITimeLeft](#c_areapoiinfogetareapoitimeleft) | · | · | ✓ | ✓ | ✓ |
| [GetDelvesForMap](#c_areapoiinfogetdelvesformap) | ✓ | ✓ | · | · | · |
| [GetDragonridingRacesForMap](#c_areapoiinfogetdragonridingracesformap) | ✓ | ✓ | · | · | · |
| [GetEventsForMap](#c_areapoiinfogeteventsformap) | ✓ | ✓ | · | · | · |
| [GetQuestHubsForMap](#c_areapoiinfogetquesthubsformap) | ✓ | ✓ | · | · | · |
| [IsAreaPOITimed](#c_areapoiinfoisareapoitimed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MarkAreaPOISeen](#c_areapoiinfomarkareapoiseen) | · | ✓ | · | · | · |

### C_AreaPoiInfo.GetAreaPOIForMap

**Versions:** all flavors `[FRETM]`

```lua
areaPoiIDs = C_AreaPoiInfo.GetAreaPOIForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetAreaPOIInfo

**Versions:** all flavors `[FRETM]`

```lua
poiInfo = C_AreaPoiInfo.GetAreaPOIInfo(uiMapID?, areaPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `poiInfo` | [`AreaPOIInfo`](#areapoiinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetAreaPOISecondsLeft

**Versions:** Forever, Retail `[FR---]`

```lua
secondsLeft = C_AreaPoiInfo.GetAreaPOISecondsLeft(areaPoiID)
```

> Returns the number of seconds until the POI expires.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `secondsLeft` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetAreaPOITimeLeft

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
minutesLeft = C_AreaPoiInfo.GetAreaPOITimeLeft(areaPoiID)
```

> Returns the number of minutes until the POI expires.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `minutesLeft` | `number` |  |

Flags: `MayReturnNothing`

### C_AreaPoiInfo.GetDelvesForMap

**Versions:** Forever, Retail `[FR---]`

```lua
areaPoiIDs = C_AreaPoiInfo.GetDelvesForMap(uiMapID)
```

> Returns all area POIInfos flagged as delves for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetDragonridingRacesForMap

**Versions:** Forever, Retail `[FR---]`

```lua
areaPoiIDs = C_AreaPoiInfo.GetDragonridingRacesForMap(uiMapID)
```

> Returns all area POIInfos flagged as dragonriding races for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetEventsForMap

**Versions:** Forever, Retail `[FR---]`

```lua
areaPoiIDs = C_AreaPoiInfo.GetEventsForMap(uiMapID)
```

> Returns all area POIInfos flagged as events for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.GetQuestHubsForMap

**Versions:** Forever, Retail `[FR---]`

```lua
areaPoiIDs = C_AreaPoiInfo.GetQuestHubsForMap(uiMapID)
```

> Returns all area POIInfos flagged as quest hubs for the given map.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areaPoiIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AreaPoiInfo.IsAreaPOITimed

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
isTimed, hideTimerInTooltip = C_AreaPoiInfo.IsAreaPOITimed(areaPoiID)
```

> This statically determines if the POI is timed, GetAreaPOITimeLeft retrieves the value from the server and may return nothing for long intervals

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTimed` | `bool` |  |
| `hideTimerInTooltip` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
isTimed = C_AreaPoiInfo.IsAreaPOITimed(areaPoiID)
```

> This statically determines if the POI is timed, GetAreaPOITimeLeft retrieves the value from the server and may return nothing for long intervals

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTimed` | `bool` |  |

### C_AreaPoiInfo.MarkAreaPOISeen

**Versions:** Retail `[-R---]`

```lua
C_AreaPoiInfo.MarkAreaPOISeen(areaPoiID)
```

> Marks the POI's current state as seen, so its unseen icon is no longer shown.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AREA_POIS_UPDATED](#area_pois_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AREA_POIS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### AreaPOIInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `description` | `cstring?` |  |
| `linkedUiMapID` | `number?` |  |
| `textureIndex` | `number?` |  |
| `tooltipWidgetSet` | `number?` |  |
| `iconWidgetSet` | `number?` |  |
| `atlasName` | `string?` |  |
| `uiTextureKit` | `textureKit?` |  |
| `shouldGlow` | `bool` |  |
| `factionID` | `number?` |  |
| `isPrimaryMapForPOI` | `bool` |  |
| `isAlwaysOnFlightmap` | `bool` |  |
| `addPaddingAboveTooltipWidgets` | `bool?` |  |
| `highlightWorldQuestsOnHover` | `bool` |  |
| `highlightVignettesOnHover` | `bool` |  |
| `isCurrentEvent` | `bool` |  |
| `isSuppressible` | `bool` |  |
| `isLocked` | `bool` | default `False` |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `description` | `cstring?` |  |
| `linkedUiMapID` | `number?` |  |
| `textureIndex` | `number?` |  |
| `tooltipWidgetSet` | `number?` |  |
| `iconWidgetSet` | `number?` |  |
| `atlasName` | `string?` |  |
| `uiTextureKit` | `textureKit?` |  |
| `shouldGlow` | `bool` |  |
| `factionID` | `number?` |  |
| `isPrimaryMapForPOI` | `bool` |  |
| `isAlwaysOnFlightmap` | `bool` |  |
| `addPaddingAboveTooltipWidgets` | `bool?` |  |
| `highlightWorldQuestsOnHover` | `bool` |  |
| `highlightVignettesOnHover` | `bool` |  |
| `isCurrentEvent` | `bool` |  |
| `isSuppressible` | `bool` |  |
| `isLocked` | `bool` | default `False` |
| `hasUnseenGlow` | `bool` | default `False` |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `description` | `cstring?` |  |
| `linkedUiMapID` | `number?` |  |
| `textureIndex` | `number?` |  |
| `tooltipWidgetSet` | `number?` |  |
| `iconWidgetSet` | `number?` |  |
| `atlasName` | `string?` |  |
| `shouldGlow` | `bool` |  |
| `factionID` | `number?` |  |
| `isPrimaryMapForPOI` | `bool` |  |
| `isAlwaysOnFlightmap` | `bool` |  |
| `addPaddingAboveTooltipWidgets` | `bool?` |  |
| `highlightWorldQuestsOnHover` | `bool` |  |
| `highlightVignettesOnHover` | `bool` |  |
| `isCurrentEvent` | `bool` |  |
| `isSuppressible` | `bool` |  |
| `isLocked` | `bool` | default `False` |
