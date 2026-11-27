# C_TaxiMap

- **Present in:** all flavors
- **Namespace:** `C_TaxiMap` (functions are called as `C_TaxiMap.Name(...)`)
- **Blizzard system name(s):** TaxiMap
- **Source file(s):** `TaxiMapDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAllTaxiNodes](#c_taximapgetalltaxinodes) | ✓ | ✓ | ✓ | ✓ |
| [GetTaxiNodesForMap](#c_taximapgettaxinodesformap) | ✓ | ✓ | ✓ | ✓ |
| [ShouldMapShowTaxiNodes](#c_taximapshouldmapshowtaxinodes) | ✓ | · | · | · |

### C_TaxiMap.GetAllTaxiNodes

**Versions:** all flavors `[RETM]`

```lua
taxiNodes = C_TaxiMap.GetAllTaxiNodes(uiMapID)
```

> Returns information on taxi nodes at the current flight master.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `taxiNodes` | [`TaxiNodeInfo[]`](#taxinodeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaxiMap.GetTaxiNodesForMap

**Versions:** all flavors `[RETM]`

```lua
mapTaxiNodes = C_TaxiMap.GetTaxiNodesForMap(uiMapID)
```

> Returns information on taxi nodes for a given map, without considering the current flight master.

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapTaxiNodes` | [`MapTaxiNodeInfo[]`](#maptaxinodeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaxiMap.ShouldMapShowTaxiNodes

**Versions:** Retail `[R---]`

```lua
shouldShowNodes = C_TaxiMap.ShouldMapShowTaxiNodes(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldShowNodes` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [TAXIMAP_CLOSED](#taximap_closed) | ✓ | ✓ | ✓ | ✓ |
| [TAXIMAP_OPENED](#taximap_opened) | ✓ | ✓ | ✓ | ✓ |
| [TAXI_NODE_STATUS_CHANGED](#taxi_node_status_changed) | ✓ | ✓ | ✓ | ✓ |

### TAXIMAP_CLOSED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TAXIMAP_OPENED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `system` | `number` |  |

Flags: `SynchronousEvent`

### TAXI_NODE_STATUS_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### FlightPathFaction

Lua: `Enum.FlightPathFaction`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Neutral` | 0 |
| `Horde` | 1 |
| `Alliance` | 2 |

### FlightPathState

Lua: `Enum.FlightPathState`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Current` | 0 |
| `Reachable` | 1 |
| `Unreachable` | 2 |

### MapTaxiNodeInfo

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `cstring` |  |
| `faction` | [`FlightPathFaction`](#flightpathfaction) |  |
| `textureKit` | `textureKit` |  |
| `isUndiscovered` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `cstring` |  |
| `faction` | [`FlightPathFaction`](#flightpathfaction) |  |
| `textureKitPrefix` | `string?` |  |
| `isUndiscovered` | `bool` |  |

### TaxiNodeInfo

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `state` | [`FlightPathState`](#flightpathstate) |  |
| `slotIndex` | `luaIndex` |  |
| `textureKit` | `textureKit` |  |
| `useSpecialIcon` | `bool` |  |
| `specialIconCostString` | `string?` |  |
| `isMapLayerTransition` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `state` | [`FlightPathState`](#flightpathstate) |  |
| `slotIndex` | `luaIndex` |  |
| `textureKitPrefix` | `string?` |  |
