# C_SuperTrack

- **Present in:** Retail
- **Namespace:** `C_SuperTrack` (functions are called as `C_SuperTrack.Name(...)`)
- **Blizzard system name(s):** SuperTrackManager
- **Source file(s):** `SuperTrackManagerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearAllSuperTracked](#c_supertrackclearallsupertracked) | ✓ | · | · | · |
| [ClearSuperTrackedContent](#c_supertrackclearsupertrackedcontent) | ✓ | · | · | · |
| [ClearSuperTrackedMapPin](#c_supertrackclearsupertrackedmappin) | ✓ | · | · | · |
| [GetHighestPrioritySuperTrackingType](#c_supertrackgethighestprioritysupertrackingtype) | ✓ | · | · | · |
| [GetSuperTrackedContent](#c_supertrackgetsupertrackedcontent) | ✓ | · | · | · |
| [GetSuperTrackedItemName](#c_supertrackgetsupertrackeditemname) | ✓ | · | · | · |
| [GetSuperTrackedMapPin](#c_supertrackgetsupertrackedmappin) | ✓ | · | · | · |
| [GetSuperTrackedQuestID](#c_supertrackgetsupertrackedquestid) | ✓ | · | · | · |
| [GetSuperTrackedVignette](#c_supertrackgetsupertrackedvignette) | ✓ | · | · | · |
| [IsSuperTrackingAnything](#c_supertrackissupertrackinganything) | ✓ | · | · | · |
| [IsSuperTrackingContent](#c_supertrackissupertrackingcontent) | ✓ | · | · | · |
| [IsSuperTrackingCorpse](#c_supertrackissupertrackingcorpse) | ✓ | · | · | · |
| [IsSuperTrackingMapPin](#c_supertrackissupertrackingmappin) | ✓ | · | · | · |
| [IsSuperTrackingQuest](#c_supertrackissupertrackingquest) | ✓ | · | · | · |
| [IsSuperTrackingUserWaypoint](#c_supertrackissupertrackinguserwaypoint) | ✓ | · | · | · |
| [SetSuperTrackedContent](#c_supertracksetsupertrackedcontent) | ✓ | · | · | · |
| [SetSuperTrackedMapPin](#c_supertracksetsupertrackedmappin) | ✓ | · | · | · |
| [SetSuperTrackedQuestID](#c_supertracksetsupertrackedquestid) | ✓ | · | · | · |
| [SetSuperTrackedUserWaypoint](#c_supertracksetsupertrackeduserwaypoint) | ✓ | · | · | · |
| [SetSuperTrackedVignette](#c_supertracksetsupertrackedvignette) | ✓ | · | · | · |

### C_SuperTrack.ClearAllSuperTracked

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.ClearAllSuperTracked()
```

### C_SuperTrack.ClearSuperTrackedContent

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.ClearSuperTrackedContent()
```

### C_SuperTrack.ClearSuperTrackedMapPin

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.ClearSuperTrackedMapPin()
```

### C_SuperTrack.GetHighestPrioritySuperTrackingType

**Versions:** Retail `[R---]`

```lua
type = C_SuperTrack.GetHighestPrioritySuperTrackingType()
```

| Return | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingType?`](SuperTrackManagerShared.md#supertrackingtype) |  |

### C_SuperTrack.GetSuperTrackedContent

**Versions:** Retail `[R---]`

```lua
trackableType, trackableID = C_SuperTrack.GetSuperTrackedContent()
```

| Return | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedItemName

**Versions:** Retail `[R---]`

```lua
name, description = C_SuperTrack.GetSuperTrackedItemName()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedMapPin

**Versions:** Retail `[R---]`

```lua
type, typeID = C_SuperTrack.GetSuperTrackedMapPin()
```

| Return | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingMapPinType`](SuperTrackManagerShared.md#supertrackingmappintype) |  |
| `typeID` | `number` |  |

Flags: `MayReturnNothing`

### C_SuperTrack.GetSuperTrackedQuestID

**Versions:** Retail `[R---]`

```lua
questID = C_SuperTrack.GetSuperTrackedQuestID()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

### C_SuperTrack.GetSuperTrackedVignette

**Versions:** Retail `[R---]`

```lua
vignetteGUID = C_SuperTrack.GetSuperTrackedVignette()
```

| Return | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID?` |  |

### C_SuperTrack.IsSuperTrackingAnything

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingAnything()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingContent

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingContent()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingCorpse

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingCorpse()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingMapPin

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingMapPin()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingQuest

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingQuest()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.IsSuperTrackingUserWaypoint

**Versions:** Retail `[R---]`

```lua
isSuperTracking = C_SuperTrack.IsSuperTrackingUserWaypoint()
```

| Return | Type | Notes |
|---|---|---|
| `isSuperTracking` | `bool` |  |

### C_SuperTrack.SetSuperTrackedContent

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.SetSuperTrackedContent(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedMapPin

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.SetSuperTrackedMapPin(type, typeID)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`SuperTrackingMapPinType`](SuperTrackManagerShared.md#supertrackingmappintype) |  |
| `typeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedQuestID

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.SetSuperTrackedQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedUserWaypoint

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.SetSuperTrackedUserWaypoint(superTracked)
```

| Argument | Type | Notes |
|---|---|---|
| `superTracked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SuperTrack.SetSuperTrackedVignette

**Versions:** Retail `[R---]`

```lua
C_SuperTrack.SetSuperTrackedVignette(vignetteGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `vignetteGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [SUPER_TRACKING_CHANGED](#super_tracking_changed) | ✓ | · | · | · |
| [SUPER_TRACKING_PATH_UPDATED](#super_tracking_path_updated) | ✓ | · | · | · |

### SUPER_TRACKING_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `UniqueEvent`

### SUPER_TRACKING_PATH_UPDATED

**Versions:** Retail `[R---]`

No payload.

Flags: `UniqueEvent`
