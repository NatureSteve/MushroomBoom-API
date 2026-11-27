# C_Engraving

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_Engraving` (functions are called as `C_Engraving.Name(...)`)
- **Blizzard system name(s):** EngravingInfo
- **Source file(s):** `EngravingInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddCategoryFilter](#c_engravingaddcategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [AddExclusiveCategoryFilter](#c_engravingaddexclusivecategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [CastRune](#c_engravingcastrune) | · | · | ✓ | ✓ | ✓ |
| [ClearAllCategoryFilters](#c_engravingclearallcategoryfilters) | · | · | ✓ | ✓ | ✓ |
| [ClearCategoryFilter](#c_engravingclearcategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [ClearExclusiveCategoryFilter](#c_engravingclearexclusivecategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [EnableEquippedFilter](#c_engravingenableequippedfilter) | · | · | ✓ | ✓ | ✓ |
| [GetCurrentRuneCast](#c_engravinggetcurrentrunecast) | · | · | ✓ | ✓ | ✓ |
| [GetEngravingModeEnabled](#c_engravinggetengravingmodeenabled) | · | · | ✓ | ✓ | ✓ |
| [GetExclusiveCategoryFilter](#c_engravinggetexclusivecategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [GetNumRunesKnown](#c_engravinggetnumrunesknown) | · | · | ✓ | ✓ | ✓ |
| [GetRuneCategories](#c_engravinggetrunecategories) | · | · | ✓ | ✓ | ✓ |
| [GetRuneForEquipmentSlot](#c_engravinggetruneforequipmentslot) | · | · | ✓ | ✓ | ✓ |
| [GetRuneForInventorySlot](#c_engravinggetruneforinventoryslot) | · | · | ✓ | ✓ | ✓ |
| [GetRunesForCategory](#c_engravinggetrunesforcategory) | · | · | ✓ | ✓ | ✓ |
| [HasCategoryFilter](#c_engravinghascategoryfilter) | · | · | ✓ | ✓ | ✓ |
| [IsEngravingEnabled](#c_engravingisengravingenabled) | · | · | ✓ | ✓ | ✓ |
| [IsEquipmentSlotEngravable](#c_engravingisequipmentslotengravable) | · | · | ✓ | ✓ | ✓ |
| [IsEquippedFilterEnabled](#c_engravingisequippedfilterenabled) | · | · | ✓ | ✓ | ✓ |
| [IsInventorySlotEngravable](#c_engravingisinventoryslotengravable) | · | · | ✓ | ✓ | ✓ |
| [IsInventorySlotEngravableByCurrentRuneCast](#c_engravingisinventoryslotengravablebycurrentrunecast) | · | · | ✓ | ✓ | ✓ |
| [IsKnownRuneSpell](#c_engravingisknownrunespell) | · | · | ✓ | ✓ | ✓ |
| [IsRuneEquipped](#c_engravingisruneequipped) | · | · | ✓ | ✓ | ✓ |
| [RefreshRunesList](#c_engravingrefreshruneslist) | · | · | ✓ | ✓ | ✓ |
| [SetEngravingModeEnabled](#c_engravingsetengravingmodeenabled) | · | · | ✓ | ✓ | ✓ |
| [SetSearchFilter](#c_engravingsetsearchfilter) | · | · | ✓ | ✓ | ✓ |

### C_Engraving.AddCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.AddCategoryFilter(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

### C_Engraving.AddExclusiveCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.AddExclusiveCategoryFilter(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

### C_Engraving.CastRune

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.CastRune(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

### C_Engraving.ClearAllCategoryFilters

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.ClearAllCategoryFilters()
```

### C_Engraving.ClearCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.ClearCategoryFilter(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

### C_Engraving.ClearExclusiveCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.ClearExclusiveCategoryFilter()
```

### C_Engraving.EnableEquippedFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.EnableEquippedFilter(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Engraving.GetCurrentRuneCast

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
engravingInfo = C_Engraving.GetCurrentRuneCast()
```

| Return | Type | Notes |
|---|---|---|
| `engravingInfo` | [`EngravingData?`](#engravingdata) |  |

### C_Engraving.GetEngravingModeEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
enabled = C_Engraving.GetEngravingModeEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Engraving.GetExclusiveCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
category = C_Engraving.GetExclusiveCategoryFilter()
```

| Return | Type | Notes |
|---|---|---|
| `category` | [`InventoryType?`](ItemConstants.md#inventorytype) |  |

### C_Engraving.GetNumRunesKnown

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
known, max = C_Engraving.GetNumRunesKnown(equipmentSlot?)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSlot` | [`InventoryType?`](ItemConstants.md#inventorytype) |  |

| Return | Type | Notes |
|---|---|---|
| `known` | `number` |  |
| `max` | `number` |  |

### C_Engraving.GetRuneCategories

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
categories = C_Engraving.GetRuneCategories(shouldFilter, ownedOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `shouldFilter` | `bool` |  |
| `ownedOnly` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `categories` | [`InventoryType[]`](ItemConstants.md#inventorytype) |  |

### C_Engraving.GetRuneForEquipmentSlot

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
engravingInfo = C_Engraving.GetRuneForEquipmentSlot(equipmentSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `engravingInfo` | [`EngravingData?`](#engravingdata) |  |

### C_Engraving.GetRuneForInventorySlot

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
engravingInfo = C_Engraving.GetRuneForInventorySlot(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `engravingInfo` | [`EngravingData?`](#engravingdata) |  |

### C_Engraving.GetRunesForCategory

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
engravingInfo = C_Engraving.GetRunesForCategory(category, ownedOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`InventoryType`](ItemConstants.md#inventorytype) |  |
| `ownedOnly` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `engravingInfo` | [`EngravingData[]`](#engravingdata) |  |

### C_Engraving.HasCategoryFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.HasCategoryFilter(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.IsEngravingEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
value = C_Engraving.IsEngravingEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

### C_Engraving.IsEquipmentSlotEngravable

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.IsEquipmentSlotEngravable(equipmentSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `equipmentSlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.IsEquippedFilterEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
enabled = C_Engraving.IsEquippedFilterEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Engraving.IsInventorySlotEngravable

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.IsInventorySlotEngravable(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.IsInventorySlotEngravableByCurrentRuneCast

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.IsInventorySlotEngravableByCurrentRuneCast(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.IsKnownRuneSpell

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.IsKnownRuneSpell(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.IsRuneEquipped

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Engraving.IsRuneEquipped(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Engraving.RefreshRunesList

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.RefreshRunesList()
```

### C_Engraving.SetEngravingModeEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.SetEngravingModeEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_Engraving.SetSearchFilter

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Engraving.SetSearchFilter(filter)
```

| Argument | Type | Notes |
|---|---|---|
| `filter` | `cstring` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENGRAVING_MODE_CHANGED](#engraving_mode_changed) | · | · | ✓ | ✓ | ✓ |
| [ENGRAVING_TARGETING_MODE_CHANGED](#engraving_targeting_mode_changed) | · | · | ✓ | ✓ | ✓ |
| [RUNE_UPDATED](#rune_updated) | · | · | ✓ | ✓ | ✓ |

### ENGRAVING_MODE_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### ENGRAVING_TARGETING_MODE_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### RUNE_UPDATED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `rune` | [`EngravingData?`](#engravingdata) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EngravingData

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `itemEnchantmentID` | `number` |  |
| `name` | `cstring` |  |
| `iconTexture` | `number` |  |
| `equipmentSlot` | [`InventoryType`](ItemConstants.md#inventorytype) |  |
| `level` | `number` |  |
| `learnedAbilitySpellIDs` | `number[]` |  |
