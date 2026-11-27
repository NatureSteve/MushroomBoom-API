# C_MapExplorationInfo

- **Present in:** all flavors
- **Namespace:** `C_MapExplorationInfo` (functions are called as `C_MapExplorationInfo.Name(...)`)
- **Blizzard system name(s):** MapExplorationInfo
- **Source file(s):** `MapExplorationDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetExploredAreaIDsAtPosition](#c_mapexplorationinfogetexploredareaidsatposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetExploredMapTextures](#c_mapexplorationinfogetexploredmaptextures) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_MapExplorationInfo.GetExploredAreaIDsAtPosition

**Versions:** all flavors `[FRETM]`

```lua
areaID = C_MapExplorationInfo.GetExploredAreaIDsAtPosition(uiMapID, normalizedPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `normalizedPosition` | `vector2 (Vector2DMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `areaID` | `number[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MapExplorationInfo.GetExploredMapTextures

**Versions:** all flavors `[FRETM]`

```lua
overlayInfo = C_MapExplorationInfo.GetExploredMapTextures(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `overlayInfo` | [`UiMapExplorationInfo[]`](#uimapexplorationinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MAP_EXPLORATION_UPDATED](#map_exploration_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### MAP_EXPLORATION_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### UiMapExplorationHitRect

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `top` | `number` |  |
| `bottom` | `number` |  |
| `left` | `number` |  |
| `right` | `number` |  |

### UiMapExplorationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `textureWidth` | `number` |  |
| `textureHeight` | `number` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |
| `isShownByMouseOver` | `bool` |  |
| `isDrawOnTopLayer` | `bool` |  |
| `fileDataIDs` | `number[]` |  |
| `hitRect` | [`UiMapExplorationHitRect`](#uimapexplorationhitrect) |  |
