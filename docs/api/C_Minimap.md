# C_Minimap

- **Present in:** all flavors
- **Namespace:** `C_Minimap` (functions are called as `C_Minimap.Name(...)`)
- **Blizzard system name(s):** Minimap
- **Source file(s):** `MinimapDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanTrackBattlePets](#c_minimapcantrackbattlepets) | ✓ | ✓ | · | · | · |
| [ClearAllTracking](#c_minimapclearalltracking) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearMinimapInsetInfo](#c_minimapclearminimapinsetinfo) | ✓ | ✓ | · | · | · |
| [GetDefaultTrackingValue](#c_minimapgetdefaulttrackingvalue) | ✓ | ✓ | · | · | · |
| [GetDrawGroundTextures](#c_minimapgetdrawgroundtextures) | ✓ | ✓ | · | · | · |
| [GetNumQuestPOIWorldEffects](#c_minimapgetnumquestpoiworldeffects) | ✓ | ✓ | · | · | · |
| [GetNumTrackingTypes](#c_minimapgetnumtrackingtypes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPOITextureCoords](#c_minimapgetpoitexturecoords) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackingFilter](#c_minimapgettrackingfilter) | ✓ | ✓ | · | · | · |
| [GetTrackingInfo](#c_minimapgettrackinginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUiMapID](#c_minimapgetuimapid) | ✓ | ✓ | · | · | · |
| [GetViewRadius](#c_minimapgetviewradius) | ✓ | ✓ | · | · | · |
| [IsFilteredOut](#c_minimapisfilteredout) | ✓ | ✓ | · | · | · |
| [IsInsideQuestBlob](#c_minimapisinsidequestblob) | ✓ | ✓ | · | · | · |
| [IsRotateMinimapIgnored](#c_minimapisrotateminimapignored) | ✓ | ✓ | · | · | · |
| [IsTrackingAccountCompletedQuests](#c_minimapistrackingaccountcompletedquests) | ✓ | ✓ | · | · | · |
| [IsTrackingBattlePets](#c_minimapistrackingbattlepets) | ✓ | ✓ | · | · | · |
| [IsTrackingHiddenQuests](#c_minimapistrackinghiddenquests) | ✓ | ✓ | · | · | · |
| [SetDrawGroundTextures](#c_minimapsetdrawgroundtextures) | ✓ | ✓ | · | · | · |
| [SetIgnoreRotateMinimap](#c_minimapsetignorerotateminimap) | ✓ | ✓ | · | · | · |
| [SetMinimapInsetInfo](#c_minimapsetminimapinsetinfo) | ✓ | ✓ | · | · | · |
| [SetTracking](#c_minimapsettracking) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUseHybridMinimap](#c_minimapshouldusehybridminimap) | ✓ | ✓ | · | · | · |

### C_Minimap.CanTrackBattlePets

**Versions:** Forever, Retail `[FR---]`

```lua
CanTrackBattlePets = C_Minimap.CanTrackBattlePets()
```

| Return | Type | Notes |
|---|---|---|
| `CanTrackBattlePets` | `bool` |  |

### C_Minimap.ClearAllTracking

**Versions:** all flavors `[FRETM]`

```lua
C_Minimap.ClearAllTracking()
```

### C_Minimap.ClearMinimapInsetInfo

**Versions:** Forever, Retail `[FR---]`

**Signature in Forever:**

```lua
C_Minimap.ClearMinimapInsetInfo()
```

**Signature in Retail:**

```lua
C_Minimap.ClearMinimapInsetInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetDefaultTrackingValue

**Versions:** Forever, Retail `[FR---]`

```lua
defaultValue = C_Minimap.GetDefaultTrackingValue(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`MinimapTrackingFilter`](MinimapConstants.md#minimaptrackingfilter) |  |

| Return | Type | Notes |
|---|---|---|
| `defaultValue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetDrawGroundTextures

**Versions:** Forever, Retail `[FR---]`

```lua
draw = C_Minimap.GetDrawGroundTextures()
```

| Return | Type | Notes |
|---|---|---|
| `draw` | `bool` |  |

### C_Minimap.GetNumQuestPOIWorldEffects

**Versions:** Forever, Retail `[FR---]`

```lua
worldEffectCount = C_Minimap.GetNumQuestPOIWorldEffects()
```

| Return | Type | Notes |
|---|---|---|
| `worldEffectCount` | `number` |  |

### C_Minimap.GetNumTrackingTypes

**Versions:** all flavors `[FRETM]`

```lua
numTrackingTypes = C_Minimap.GetNumTrackingTypes()
```

| Return | Type | Notes |
|---|---|---|
| `numTrackingTypes` | `number` |  |

### C_Minimap.GetPOITextureCoords

**Versions:** all flavors `[FRETM]`

```lua
textureCoordsX, textureCoordsY, textureCoordsZ, textureCoordsW = C_Minimap.GetPOITextureCoords(index?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `textureCoordsX` | `number` |  |
| `textureCoordsY` | `number` |  |
| `textureCoordsZ` | `number` |  |
| `textureCoordsW` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetTrackingFilter

**Versions:** Forever, Retail `[FR---]`

```lua
trackingType = C_Minimap.GetTrackingFilter(spellIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `trackingType` | [`MinimapScriptTrackingFilter`](#minimapscripttrackingfilter) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetTrackingInfo

**Versions:** all flavors `[FRETM]`

```lua
trackingInfo = C_Minimap.GetTrackingInfo(spellIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `spellIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `trackingInfo` | [`MinimapScriptTrackingInfo?`](#minimapscripttrackinginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.GetUiMapID

**Versions:** Forever, Retail `[FR---]`

```lua
uiMapID = C_Minimap.GetUiMapID()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

### C_Minimap.GetViewRadius

**Versions:** Forever, Retail `[FR---]`

```lua
yards = C_Minimap.GetViewRadius()
```

| Return | Type | Notes |
|---|---|---|
| `yards` | `number` |  |

### C_Minimap.IsFilteredOut

**Versions:** Forever, Retail `[FR---]`

```lua
isFiltered = C_Minimap.IsFilteredOut(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`MinimapTrackingFilter`](MinimapConstants.md#minimaptrackingfilter) |  |

| Return | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.IsInsideQuestBlob

**Versions:** Forever, Retail `[FR---]`

```lua
isInside = C_Minimap.IsInsideQuestBlob(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.IsRotateMinimapIgnored

**Versions:** Forever, Retail `[FR---]`

```lua
isIgnored = C_Minimap.IsRotateMinimapIgnored()
```

| Return | Type | Notes |
|---|---|---|
| `isIgnored` | `bool` |  |

### C_Minimap.IsTrackingAccountCompletedQuests

**Versions:** Forever, Retail `[FR---]`

```lua
IsTrackingAccountCompletedQuests = C_Minimap.IsTrackingAccountCompletedQuests()
```

| Return | Type | Notes |
|---|---|---|
| `IsTrackingAccountCompletedQuests` | `bool` |  |

### C_Minimap.IsTrackingBattlePets

**Versions:** Forever, Retail `[FR---]`

```lua
isTrackingBattlePets = C_Minimap.IsTrackingBattlePets()
```

| Return | Type | Notes |
|---|---|---|
| `isTrackingBattlePets` | `bool` |  |

### C_Minimap.IsTrackingHiddenQuests

**Versions:** Forever, Retail `[FR---]`

```lua
isTrackingHiddenQuests = C_Minimap.IsTrackingHiddenQuests()
```

| Return | Type | Notes |
|---|---|---|
| `isTrackingHiddenQuests` | `bool` |  |

### C_Minimap.SetDrawGroundTextures

**Versions:** Forever, Retail `[FR---]`

```lua
C_Minimap.SetDrawGroundTextures(draw)
```

| Argument | Type | Notes |
|---|---|---|
| `draw` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetIgnoreRotateMinimap

**Versions:** Forever, Retail `[FR---]`

```lua
C_Minimap.SetIgnoreRotateMinimap(ignore)
```

| Argument | Type | Notes |
|---|---|---|
| `ignore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetMinimapInsetInfo

**Versions:** Forever, Retail `[FR---]`

**Signature in Forever:**

```lua
C_Minimap.SetMinimapInsetInfo(minAngle, maxAngle, scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `minAngle` | `number` |  |
| `maxAngle` | `number` |  |
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail:**

```lua
C_Minimap.SetMinimapInsetInfo(id, minAngle, maxAngle, scalar, isCircular)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `cstring` |  |
| `minAngle` | `number` |  |
| `maxAngle` | `number` |  |
| `scalar` | `number` |  |
| `isCircular` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.SetTracking

**Versions:** all flavors `[FRETM]`

```lua
C_Minimap.SetTracking(index, on)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `on` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Minimap.ShouldUseHybridMinimap

**Versions:** Forever, Retail `[FR---]`

```lua
shouldUse = C_Minimap.ShouldUseHybridMinimap()
```

| Return | Type | Notes |
|---|---|---|
| `shouldUse` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MINIMAP_PING](#minimap_ping) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MINIMAP_UPDATE_TRACKING](#minimap_update_tracking) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MINIMAP_UPDATE_ZOOM](#minimap_update_zoom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED](#player_inside_quest_blob_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### MINIMAP_PING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `unitTarget` | `UnitTokenVariant` |  |
| `y` | `number` |  |
| `x` | `number` |  |

Flags: `SecretPayloads`, `HasRestrictions`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` is refused.**

### MINIMAP_UPDATE_TRACKING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### MINIMAP_UPDATE_ZOOM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `isInside` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MinimapScriptTrackingFilter

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |
| `filterID` | [`MinimapTrackingFilter?`](MinimapConstants.md#minimaptrackingfilter) |  |

### MinimapScriptTrackingInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `texture` | `fileID` |  |
| `active` | `bool` |  |
| `type` | `cstring` |  |
| `subType` | `number` |  |
| `spellID` | `number?` |  |
