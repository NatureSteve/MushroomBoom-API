# C_EquipmentSet

- **Present in:** all flavors
- **Namespace:** `C_EquipmentSet` (functions are called as `C_EquipmentSet.Name(...)`)
- **Blizzard system name(s):** EquipmentSet
- **Source file(s):** `EquipmentManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AssignSpecToEquipmentSet](#c_equipmentsetassignspectoequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanUseEquipmentSets](#c_equipmentsetcanuseequipmentsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearIgnoredSlotsForSave](#c_equipmentsetclearignoredslotsforsave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateEquipmentSet](#c_equipmentsetcreateequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteEquipmentSet](#c_equipmentsetdeleteequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EquipmentSetContainsLockedItems](#c_equipmentsetequipmentsetcontainslockeditems) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquipmentSetAssignedSpec](#c_equipmentsetgetequipmentsetassignedspec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquipmentSetForSpec](#c_equipmentsetgetequipmentsetforspec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquipmentSetID](#c_equipmentsetgetequipmentsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquipmentSetIDs](#c_equipmentsetgetequipmentsetids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquipmentSetInfo](#c_equipmentsetgetequipmentsetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIgnoredSlots](#c_equipmentsetgetignoredslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemIDs](#c_equipmentsetgetitemids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemLocations](#c_equipmentsetgetitemlocations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumEquipmentSets](#c_equipmentsetgetnumequipmentsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IgnoreSlotForSave](#c_equipmentsetignoreslotforsave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSlotIgnoredForSave](#c_equipmentsetisslotignoredforsave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ModifyEquipmentSet](#c_equipmentsetmodifyequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupEquipmentSet](#c_equipmentsetpickupequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SaveEquipmentSet](#c_equipmentsetsaveequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnassignEquipmentSetSpec](#c_equipmentsetunassignequipmentsetspec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnignoreSlotForSave](#c_equipmentsetunignoreslotforsave) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseEquipmentSet](#c_equipmentsetuseequipmentset) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EquipmentSet.AssignSpecToEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.AssignSpecToEquipmentSet(equipmentSetID, specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `specIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.CanUseEquipmentSets

**Versions:** all flavors `[FRETM]`

```lua
canUseEquipmentSets = C_EquipmentSet.CanUseEquipmentSets()
```

| Return | Type | Notes |
|---|---|---|
| `canUseEquipmentSets` | `bool` |  |

### C_EquipmentSet.ClearIgnoredSlotsForSave

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.ClearIgnoredSlotsForSave()
```

### C_EquipmentSet.CreateEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.CreateEquipmentSet(equipmentSetName, icon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetName` | `cstring` |  |
| `icon` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.DeleteEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.DeleteEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.EquipmentSetContainsLockedItems

**Versions:** all flavors `[FRETM]`

```lua
hasLockedItems = C_EquipmentSet.EquipmentSetContainsLockedItems(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasLockedItems` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetAssignedSpec

**Versions:** all flavors `[FRETM]`

```lua
specIndex = C_EquipmentSet.GetEquipmentSetAssignedSpec(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetForSpec

**Versions:** all flavors `[FRETM]`

```lua
equipmentSetID = C_EquipmentSet.GetEquipmentSetForSpec(specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetID

**Versions:** all flavors `[FRETM]`

```lua
equipmentSetID = C_EquipmentSet.GetEquipmentSetID(equipmentSetName)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetEquipmentSetIDs

**Versions:** all flavors `[FRETM]`

```lua
equipmentSetIDs = C_EquipmentSet.GetEquipmentSetIDs()
```

| Return | Type | Notes |
|---|---|---|
| `equipmentSetIDs` | `number[]` |  |

### C_EquipmentSet.GetEquipmentSetInfo

**Versions:** all flavors `[FRETM]`

```lua
name, iconFileID, setID, isEquipped, numItems, numEquipped, numInInventory, numLost, numIgnored = C_EquipmentSet.GetEquipmentSetInfo(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconFileID` | `number` |  |
| `setID` | `number` |  |
| `isEquipped` | `bool` |  |
| `numItems` | `number` |  |
| `numEquipped` | `number` |  |
| `numInInventory` | `number` |  |
| `numLost` | `number` |  |
| `numIgnored` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetIgnoredSlots

**Versions:** all flavors `[FRETM]`

```lua
slotIgnored = C_EquipmentSet.GetIgnoredSlots(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slotIgnored` | `bool[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetItemIDs

**Versions:** all flavors `[FRETM]`

```lua
itemIDs = C_EquipmentSet.GetItemIDs(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetItemLocations

**Versions:** all flavors `[FRETM]`

```lua
locations = C_EquipmentSet.GetItemLocations(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `locations` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.GetNumEquipmentSets

**Versions:** all flavors `[FRETM]`

```lua
numEquipmentSets = C_EquipmentSet.GetNumEquipmentSets()
```

| Return | Type | Notes |
|---|---|---|
| `numEquipmentSets` | `number` |  |

### C_EquipmentSet.IgnoreSlotForSave

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.IgnoreSlotForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.IsSlotIgnoredForSave

**Versions:** all flavors `[FRETM]`

```lua
isSlotIgnored = C_EquipmentSet.IsSlotIgnoredForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isSlotIgnored` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.ModifyEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.ModifyEquipmentSet(equipmentSetID, newName, newIcon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `newName` | `cstring` |  |
| `newIcon` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.PickupEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.PickupEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.SaveEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.SaveEquipmentSet(equipmentSetID, icon?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |
| `icon` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UnassignEquipmentSetSpec

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.UnassignEquipmentSetSpec(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UnignoreSlotForSave

**Versions:** all flavors `[FRETM]`

```lua
C_EquipmentSet.UnignoreSlotForSave(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EquipmentSet.UseEquipmentSet

**Versions:** all flavors `[FRETM]`

```lua
setWasEquipped = C_EquipmentSet.UseEquipmentSet(equipmentSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `setWasEquipped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EQUIPMENT_SETS_CHANGED](#equipment_sets_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EQUIPMENT_SWAP_FINISHED](#equipment_swap_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EQUIPMENT_SWAP_PENDING](#equipment_swap_pending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_CUSTOM_SETS_CHANGED](#transmog_custom_sets_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EQUIPMENT_SETS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### EQUIPMENT_SWAP_FINISHED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `setID` | `number?` |  |

Flags: `SynchronousEvent`

### EQUIPMENT_SWAP_PENDING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOG_CUSTOM_SETS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
