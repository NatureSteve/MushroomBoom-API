# C_AzeriteItem

- **Present in:** all flavors
- **Namespace:** `C_AzeriteItem` (functions are called as `C_AzeriteItem.Name(...)`)
- **Blizzard system name(s):** AzeriteItem
- **Source file(s):** `AzeriteItemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FindActiveAzeriteItem](#c_azeriteitemfindactiveazeriteitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAzeriteItemXPInfo](#c_azeriteitemgetazeriteitemxpinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerLevel](#c_azeriteitemgetpowerlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnlimitedPowerLevel](#c_azeriteitemgetunlimitedpowerlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasActiveAzeriteItem](#c_azeriteitemhasactiveazeriteitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteItem](#c_azeriteitemisazeriteitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteItemAtMaxLevel](#c_azeriteitemisazeriteitematmaxlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteItemByID](#c_azeriteitemisazeriteitembyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAzeriteItemEnabled](#c_azeriteitemisazeriteitemenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUnlimitedLevelingUnlocked](#c_azeriteitemisunlimitedlevelingunlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AzeriteItem.FindActiveAzeriteItem

**Versions:** all flavors `[FRETM]`

```lua
activeAzeriteItemLocation = C_AzeriteItem.FindActiveAzeriteItem()
```

| Return | Type | Notes |
|---|---|---|
| `activeAzeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |

Flags: `MayReturnNothing`

### C_AzeriteItem.GetAzeriteItemXPInfo

**Versions:** all flavors `[FRETM]`

```lua
xp, totalLevelXP = C_AzeriteItem.GetAzeriteItemXPInfo(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `xp` | `number` |  |
| `totalLevelXP` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.GetPowerLevel

**Versions:** all flavors `[FRETM]`

```lua
powerLevel = C_AzeriteItem.GetPowerLevel(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.GetUnlimitedPowerLevel

**Versions:** all flavors `[FRETM]`

```lua
powerLevel = C_AzeriteItem.GetUnlimitedPowerLevel(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.HasActiveAzeriteItem

**Versions:** all flavors `[FRETM]`

```lua
hasActiveAzeriteItem = C_AzeriteItem.HasActiveAzeriteItem()
```

| Return | Type | Notes |
|---|---|---|
| `hasActiveAzeriteItem` | `bool` |  |

### C_AzeriteItem.IsAzeriteItem

**Versions:** all flavors `[FRETM]`

```lua
isAzeriteItem = C_AzeriteItem.IsAzeriteItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isAzeriteItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsAzeriteItemAtMaxLevel

**Versions:** all flavors `[FRETM]`

```lua
isAtMax = C_AzeriteItem.IsAzeriteItemAtMaxLevel()
```

| Return | Type | Notes |
|---|---|---|
| `isAtMax` | `bool` |  |

### C_AzeriteItem.IsAzeriteItemByID

**Versions:** all flavors `[FRETM]`

```lua
isAzeriteItem = C_AzeriteItem.IsAzeriteItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isAzeriteItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsAzeriteItemEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_AzeriteItem.IsAzeriteItemEnabled(azeriteItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AzeriteItem.IsUnlimitedLevelingUnlocked

**Versions:** all flavors `[FRETM]`

```lua
isUnlimitedLevelingUnlocked = C_AzeriteItem.IsUnlimitedLevelingUnlocked()
```

| Return | Type | Notes |
|---|---|---|
| `isUnlimitedLevelingUnlocked` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AZERITE_ITEM_ENABLED_STATE_CHANGED](#azerite_item_enabled_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ITEM_EXPERIENCE_CHANGED](#azerite_item_experience_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AZERITE_ITEM_POWER_LEVEL_CHANGED](#azerite_item_power_level_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AZERITE_ITEM_ENABLED_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### AZERITE_ITEM_EXPERIENCE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |
| `oldExperienceAmount` | `number` |  |
| `newExperienceAmount` | `number` |  |

Flags: `SynchronousEvent`

### AZERITE_ITEM_POWER_LEVEL_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `azeriteItemLocation` | `AzeriteItemLocation (ItemLocationMixin)` |  |
| `oldPowerLevel` | `number` |  |
| `newPowerLevel` | `number` |  |
| `unlockedEmpoweredItemsInfo` | [`UnlockedAzeriteEmpoweredItems[]`](#unlockedazeriteempowereditems) |  |
| `azeriteItemID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### UnlockedAzeriteEmpoweredItems

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `unlockedItem` | `AzeriteEmpoweredItemLocation (ItemLocationMixin)` |  |
| `tierIndex` | `luaIndex` |  |
