# C_AzeriteEmpoweredItem

- **Present in:** all flavors
- **Namespace:** `C_AzeriteEmpoweredItem` (functions are called as `C_AzeriteEmpoweredItem.Name(...)`)
- **Blizzard system name(s):** AzeriteEmpoweredItem
- **Source file(s):** `AzeriteEmpoweredItemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanSelectPower](#c_azeriteempowereditemcanselectpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmAzeriteEmpoweredItemRespec](#c_azeriteempowereditemconfirmazeriteempowereditemrespec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllTierInfo](#c_azeriteempowereditemgetalltierinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllTierInfoByItemID](#c_azeriteempowereditemgetalltierinfobyitemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAzeriteEmpoweredItemRespecCost](#c_azeriteempowereditemgetazeriteempowereditemrespeccost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerInfo](#c_azeriteempowereditemgetpowerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerText](#c_azeriteempowereditemgetpowertext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecsForPower](#c_azeriteempowereditemgetspecsforpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnyUnselectedPowers](#c_azeriteempowereditemhasanyunselectedpowers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasBeenViewed](#c_azeriteempowereditemhasbeenviewed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteEmpoweredItem](#c_azeriteempowereditemisazeriteempowereditem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteEmpoweredItemByID](#c_azeriteempowereditemisazeriteempowereditembyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeritePreviewSourceDisplayable](#c_azeriteempowereditemisazeritepreviewsourcedisplayable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHeartOfAzerothEquipped](#c_azeriteempowereditemisheartofazerothequipped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPowerAvailableForSpec](#c_azeriteempowereditemispoweravailableforspec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPowerSelected](#c_azeriteempowereditemispowerselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectPower](#c_azeriteempowereditemselectpower) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHasBeenViewed](#c_azeriteempowereditemsethasbeenviewed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AzeriteEmpoweredItem.CanSelectPower

**Versions:** all flavors `[FRETM]`

```lua
canSelect = C_AzeriteEmpoweredItem.CanSelectPower(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canSelect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEmpoweredItem.ConfirmAzeriteEmpoweredItemRespec(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAllTierInfo

**Versions:** all flavors `[FRETM]`

```lua
tierInfo = C_AzeriteEmpoweredItem.GetAllTierInfo(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `tierInfo` | [`AzeriteEmpoweredItemTierInfo[]`](#azeriteempowereditemtierinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAllTierInfoByItemID

**Versions:** all flavors `[FRETM]`

```lua
tierInfo = C_AzeriteEmpoweredItem.GetAllTierInfoByItemID(itemInfo, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number?` | Specify a class ID to get tier information about that class, otherwise uses the player's class if left nil |

| Return | Type | Notes |
|---|---|---|
| `tierInfo` | [`AzeriteEmpoweredItemTierInfo[]`](#azeriteempowereditemtierinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost

**Versions:** all flavors `[FRETM]`

```lua
cost = C_AzeriteEmpoweredItem.GetAzeriteEmpoweredItemRespecCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_AzeriteEmpoweredItem.GetPowerInfo

**Versions:** all flavors `[FRETM]`

```lua
powerInfo = C_AzeriteEmpoweredItem.GetPowerInfo(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `powerInfo` | [`AzeriteEmpoweredItemPowerInfo`](#azeriteempowereditempowerinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetPowerText

**Versions:** all flavors `[FRETM]`

```lua
powerText = C_AzeriteEmpoweredItem.GetPowerText(azeriteEmpoweredItemLocation, powerID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |
| `powerID` | `number` |  |
| `level` | [`AzeritePowerLevel`](#azeritepowerlevel) |  |

| Return | Type | Notes |
|---|---|---|
| `powerText` | [`AzeriteEmpoweredItemPowerText`](#azeriteempowereditempowertext) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.GetSpecsForPower

**Versions:** all flavors `[FRETM]`

```lua
specInfo = C_AzeriteEmpoweredItem.GetSpecsForPower(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specInfo` | [`AzeriteSpecInfo[]`](#azeritespecinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.HasAnyUnselectedPowers

**Versions:** all flavors `[FRETM]`

```lua
hasAnyUnselectedPowers = C_AzeriteEmpoweredItem.HasAnyUnselectedPowers(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `hasAnyUnselectedPowers` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.HasBeenViewed

**Versions:** all flavors `[FRETM]`

```lua
hasBeenViewed = C_AzeriteEmpoweredItem.HasBeenViewed(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `hasBeenViewed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem

**Versions:** all flavors `[FRETM]`

```lua
isAzeriteEmpoweredItem = C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isAzeriteEmpoweredItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID

**Versions:** all flavors `[FRETM]`

```lua
isAzeriteEmpoweredItem = C_AzeriteEmpoweredItem.IsAzeriteEmpoweredItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isAzeriteEmpoweredItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable

**Versions:** all flavors `[FRETM]`

```lua
isAzeritePreviewSourceDisplayable = C_AzeriteEmpoweredItem.IsAzeritePreviewSourceDisplayable(itemInfo, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number?` | Specify a class ID to determine if its displayable for that class, otherwise uses the player's class if left nil |

| Return | Type | Notes |
|---|---|---|
| `isAzeritePreviewSourceDisplayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped

**Versions:** all flavors `[FRETM]`

```lua
isHeartOfAzerothEquipped = C_AzeriteEmpoweredItem.IsHeartOfAzerothEquipped()
```

| Return | Type | Notes |
|---|---|---|
| `isHeartOfAzerothEquipped` | `bool` |  |

### C_AzeriteEmpoweredItem.IsPowerAvailableForSpec

**Versions:** all flavors `[FRETM]`

```lua
isPowerAvailableForSpec = C_AzeriteEmpoweredItem.IsPowerAvailableForSpec(powerID, specID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |
| `specID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPowerAvailableForSpec` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.IsPowerSelected

**Versions:** all flavors `[FRETM]`

```lua
isSelected = C_AzeriteEmpoweredItem.IsPowerSelected(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isSelected` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.SelectPower

**Versions:** all flavors `[FRETM]`

```lua
success = C_AzeriteEmpoweredItem.SelectPower(azeriteEmpoweredItemLocation, powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteEmpoweredItem.SetHasBeenViewed

**Versions:** all flavors `[FRETM]`

```lua
C_AzeriteEmpoweredItem.SetHasBeenViewed(azeriteEmpoweredItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED](#azerite_empowered_item_equipped_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED](#azerite_empowered_item_selection_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isHeartEquipped` | `bool` |  |

Flags: `SynchronousEvent`

### AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `azeriteEmpoweredItemLocation` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AzeriteEmpoweredItemPowerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `azeritePowerID` | `number` |  |
| `spellID` | `number` |  |

### AzeriteEmpoweredItemPowerText

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |

### AzeriteEmpoweredItemTierInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `azeritePowerIDs` | `number[]` |  |
| `unlockLevel` | `number` |  |

### AzeritePowerLevel

Lua: `Enum.AzeritePowerLevel`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Base` | 0 |
| `Upgraded` | 1 |
| `Downgraded` | 2 |

### AzeriteSpecInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `specID` | `number` |  |
