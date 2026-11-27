# C_WorldLootObject

- **Present in:** all flavors
- **Namespace:** `C_WorldLootObject` (functions are called as `C_WorldLootObject.Name(...)`)
- **Blizzard system name(s):** WorldLootObject
- **Source file(s):** `WorldLootObjectDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [DoesSlotMatchInventoryType](#c_worldlootobjectdoesslotmatchinventorytype) | ✓ | · | · | · |
| [GetWorldLootObjectDistanceSquared](#c_worldlootobjectgetworldlootobjectdistancesquared) | ✓ | · | · | · |
| [GetWorldLootObjectInfo](#c_worldlootobjectgetworldlootobjectinfo) | ✓ | · | · | · |
| [GetWorldLootObjectInfoByGUID](#c_worldlootobjectgetworldlootobjectinfobyguid) | ✓ | · | · | · |
| [IsWorldLootObject](#c_worldlootobjectisworldlootobject) | ✓ | · | · | · |
| [IsWorldLootObjectByGUID](#c_worldlootobjectisworldlootobjectbyguid) | ✓ | · | · | · |
| [IsWorldLootObjectInRange](#c_worldlootobjectisworldlootobjectinrange) | ✓ | · | · | · |
| [OnWorldLootObjectClick](#c_worldlootobjectonworldlootobjectclick) | ✓ | · | · | · |

### C_WorldLootObject.DoesSlotMatchInventoryType

**Versions:** Retail `[R---]`

```lua
matches = C_WorldLootObject.DoesSlotMatchInventoryType(slot, inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `inventoryType` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

| Return | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectDistanceSquared

**Versions:** Retail `[R---]`

```lua
distanceSquared = C_WorldLootObject.GetWorldLootObjectDistanceSquared(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `distanceSquared` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectInfo

**Versions:** Retail `[R---]`

```lua
info = C_WorldLootObject.GetWorldLootObjectInfo(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`WorldLootObjectInfo`](#worldlootobjectinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.GetWorldLootObjectInfoByGUID

**Versions:** Retail `[R---]`

```lua
info = C_WorldLootObject.GetWorldLootObjectInfoByGUID(objectGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `objectGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`WorldLootObjectInfo`](#worldlootobjectinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObject

**Versions:** Retail `[R---]`

```lua
isWorldLootObject = C_WorldLootObject.IsWorldLootObject(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isWorldLootObject` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObjectByGUID

**Versions:** Retail `[R---]`

```lua
isWorldLootObject = C_WorldLootObject.IsWorldLootObjectByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isWorldLootObject` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.IsWorldLootObjectInRange

**Versions:** Retail `[R---]`

```lua
isWorldLootObjectInRange = C_WorldLootObject.IsWorldLootObjectInRange(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isWorldLootObjectInRange` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WorldLootObject.OnWorldLootObjectClick

**Versions:** Retail `[R---]`

```lua
C_WorldLootObject.OnWorldLootObjectClick(unitToken, isLeftClick)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |
| `isLeftClick` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [WORLD_LOOT_OBJECT_INFO_UPDATED](#world_loot_object_info_updated) | ✓ | · | · | · |

### WORLD_LOOT_OBJECT_INFO_UPDATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### WorldLootObjectInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType`](ItemConstants.md#inventorytype) |  |
| `atMaxQuality` | `bool` |  |
| `isUpgrade` | `bool` |  |
