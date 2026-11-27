# C_PaperDollInfo

- **Present in:** all flavors
- **Namespace:** `C_PaperDollInfo` (functions are called as `C_PaperDollInfo.Name(...)`)
- **Blizzard system name(s):** PaperDollInfo
- **Source file(s):** `PaperDollInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AmmoNeeded](#c_paperdollinfoammoneeded) | ✓ | · | · | · | · |
| [CanAutoEquipCursorItem](#c_paperdollinfocanautoequipcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanCursorCanGoInSlot](#c_paperdollinfocancursorcangoinslot) | · | ✓ | · | · | · |
| [CancelTemporaryEnchantment](#c_paperdollinfocanceltemporaryenchantment) | ✓ | ✓ | · | · | · |
| [CursorCanGoInSlot](#c_paperdollinfocursorcangoinslot) | ✓ | · | · | · | · |
| [GetArmorEffectiveness](#c_paperdollinfogetarmoreffectiveness) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArmorEffectivenessAgainstTarget](#c_paperdollinfogetarmoreffectivenessagainsttarget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInspectAzeriteItemEmpoweredChoices](#c_paperdollinfogetinspectazeriteitemempoweredchoices) | ✓ | ✓ | · | · | · |
| [GetInspectGuildInfo](#c_paperdollinfogetinspectguildinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInspectItemLevel](#c_paperdollinfogetinspectitemlevel) | ✓ | ✓ | · | · | · |
| [GetInspectRatedBGBlitzData](#c_paperdollinfogetinspectratedbgblitzdata) | ✓ | ✓ | · | · | · |
| [GetInspectRatedBGData](#c_paperdollinfogetinspectratedbgdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInspectRatedSoloShuffleData](#c_paperdollinfogetinspectratedsoloshuffledata) | ✓ | ✓ | · | · | · |
| [GetInventorySlotInfo](#c_paperdollinfogetinventoryslotinfo) | ✓ | ✓ | · | · | · |
| [GetInventorySlotInfoForInvSlot](#c_paperdollinfogetinventoryslotinfoforinvslot) | ✓ | ✓ | · | · | · |
| [GetMinItemLevel](#c_paperdollinfogetminitemlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStaggerPercentage](#c_paperdollinfogetstaggerpercentage) | ✓ | ✓ | · | · | · |
| [GetTemporaryEnchantmentInfo](#c_paperdollinfogettemporaryenchantmentinfo) | ✓ | ✓ | · | · | · |
| [IsInventorySlotEnabled](#c_paperdollinfoisinventoryslotenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRangedSlotShown](#c_paperdollinfoisrangedslotshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OffhandHasShield](#c_paperdollinfooffhandhasshield) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OffhandHasWeapon](#c_paperdollinfooffhandhasweapon) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_PaperDollInfo.AmmoNeeded

**Versions:** Forever `[F----]`

```lua
ammoNeeded = C_PaperDollInfo.AmmoNeeded()
```

| Return | Type | Notes |
|---|---|---|
| `ammoNeeded` | `bool` |  |

### C_PaperDollInfo.CanAutoEquipCursorItem

**Versions:** all flavors `[FRETM]`

```lua
canAutoEquip = C_PaperDollInfo.CanAutoEquipCursorItem()
```

| Return | Type | Notes |
|---|---|---|
| `canAutoEquip` | `bool` |  |

### C_PaperDollInfo.CanCursorCanGoInSlot

**Versions:** Retail `[-R---]`

```lua
canOccupySlot = C_PaperDollInfo.CanCursorCanGoInSlot(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canOccupySlot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.CancelTemporaryEnchantment

**Versions:** Forever, Retail `[FR---]`

```lua
C_PaperDollInfo.CancelTemporaryEnchantment(slot)
```

> Cancels active temporary enchantments on inventory slot items. Imbue enchants take priority over temporary enchants.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `LuaInventorySlot` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.CursorCanGoInSlot

**Versions:** Forever `[F----]`

```lua
canOccupySlot = C_PaperDollInfo.CursorCanGoInSlot(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canOccupySlot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetArmorEffectiveness

**Versions:** all flavors `[FRETM]`

```lua
effectiveness = C_PaperDollInfo.GetArmorEffectiveness(armor, attackerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `armor` | `number` |  |
| `attackerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `effectiveness` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetArmorEffectivenessAgainstTarget

**Versions:** all flavors `[FRETM]`

```lua
effectiveness = C_PaperDollInfo.GetArmorEffectivenessAgainstTarget(armor)
```

| Argument | Type | Notes |
|---|---|---|
| `armor` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `effectiveness` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices

**Versions:** Forever, Retail `[FR---]`

```lua
azeritePowerIDs = C_PaperDollInfo.GetInspectAzeriteItemEmpoweredChoices(unit, equipmentSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `equipmentSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `azeritePowerIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectGuildInfo

**Versions:** all flavors `[FRETM]`

```lua
achievementPoints, numMembers, guildName, realmName = C_PaperDollInfo.GetInspectGuildInfo(unitString)
```

| Argument | Type | Notes |
|---|---|---|
| `unitString` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `achievementPoints` | `number` |  |
| `numMembers` | `number` |  |
| `guildName` | `string` |  |
| `realmName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectItemLevel

**Versions:** Forever, Retail `[FR---]`

```lua
equippedItemLevel = C_PaperDollInfo.GetInspectItemLevel(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `equippedItemLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInspectRatedBGBlitzData

**Versions:** Forever, Retail `[FR---]`

```lua
ratedBGBlitzData = C_PaperDollInfo.GetInspectRatedBGBlitzData()
```

| Return | Type | Notes |
|---|---|---|
| `ratedBGBlitzData` | [`InspectPVPData`](#inspectpvpdata) |  |

### C_PaperDollInfo.GetInspectRatedBGData

**Versions:** all flavors `[FRETM]`

```lua
ratedBGData = C_PaperDollInfo.GetInspectRatedBGData()
```

| Return | Type | Notes |
|---|---|---|
| `ratedBGData` | [`InspectRatedBGData`](#inspectratedbgdata) |  |

### C_PaperDollInfo.GetInspectRatedSoloShuffleData

**Versions:** Forever, Retail `[FR---]`

```lua
ratedSoloShuffleData = C_PaperDollInfo.GetInspectRatedSoloShuffleData()
```

| Return | Type | Notes |
|---|---|---|
| `ratedSoloShuffleData` | [`InspectPVPData`](#inspectpvpdata) |  |

### C_PaperDollInfo.GetInventorySlotInfo

**Versions:** Forever, Retail `[FR---]`

```lua
invSlot, slotTexture, checkRelic = C_PaperDollInfo.GetInventorySlotInfo(slotName)
```

| Argument | Type | Notes |
|---|---|---|
| `slotName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `invSlot` | `number` |  |
| `slotTexture` | `fileID` |  |
| `checkRelic` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetInventorySlotInfoForInvSlot

**Versions:** Forever, Retail `[FR---]`

```lua
invSlot, slotTexture, checkRelic, slotName = C_PaperDollInfo.GetInventorySlotInfoForInvSlot(invSlotValue)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlotValue` | `number` | This is the Lua version of the INVSLOT enum, not a luaIndex |

| Return | Type | Notes |
|---|---|---|
| `invSlot` | `number` |  |
| `slotTexture` | `fileID` |  |
| `checkRelic` | `bool` |  |
| `slotName` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetMinItemLevel

**Versions:** all flavors `[FRETM]`

```lua
minItemLevel = C_PaperDollInfo.GetMinItemLevel()
```

| Return | Type | Notes |
|---|---|---|
| `minItemLevel` | `number?` |  |

### C_PaperDollInfo.GetStaggerPercentage

**Versions:** Forever, Retail `[FR---]`

```lua
stagger, staggerAgainstTarget = C_PaperDollInfo.GetStaggerPercentage(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `stagger` | `number` |  |
| `staggerAgainstTarget` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.GetTemporaryEnchantmentInfo

**Versions:** Forever, Retail `[FR---]`

```lua
enchantInfo = C_PaperDollInfo.GetTemporaryEnchantmentInfo(slot)
```

> Queries information about active temporary enchants on inventory slot items. Imbue enchants take priority over temporary enchants.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `LuaInventorySlot` | An appropriate INVSLOT_ constant. |

| Return | Type | Notes |
|---|---|---|
| `enchantInfo` | [`TemporaryItemEnchantInfo`](#temporaryitemenchantinfo) | Returns nothing if no temporary enchantment is active for this slot. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.IsInventorySlotEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_PaperDollInfo.IsInventorySlotEnabled(slotName)
```

| Argument | Type | Notes |
|---|---|---|
| `slotName` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PaperDollInfo.IsRangedSlotShown

**Versions:** all flavors `[FRETM]`

```lua
isShown = C_PaperDollInfo.IsRangedSlotShown()
```

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

### C_PaperDollInfo.OffhandHasShield

**Versions:** all flavors `[FRETM]`

```lua
offhandHasShield = C_PaperDollInfo.OffhandHasShield()
```

| Return | Type | Notes |
|---|---|---|
| `offhandHasShield` | `bool` |  |

### C_PaperDollInfo.OffhandHasWeapon

**Versions:** all flavors `[FRETM]`

```lua
offhandHasWeapon = C_PaperDollInfo.OffhandHasWeapon()
```

| Return | Type | Notes |
|---|---|---|
| `offhandHasWeapon` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AVOIDANCE_UPDATE](#avoidance_update) | ✓ | ✓ | · | · | · |
| [CHARACTER_POINTS_CHANGED](#character_points_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHARACTER_UPGRADE_SPELL_TIER_SET](#character_upgrade_spell_tier_set) | ✓ | ✓ | · | · | · |
| [COMBAT_RATING_UPDATE](#combat_rating_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISABLE_XP_GAIN](#disable_xp_gain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENABLE_XP_GAIN](#enable_xp_gain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EQUIP_BIND_CONFIRM](#equip_bind_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSPECT_HONOR_UPDATE](#inspect_honor_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSPECT_READY](#inspect_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LIFESTEAL_UPDATE](#lifesteal_update) | ✓ | ✓ | · | · | · |
| [MASTERY_UPDATE](#mastery_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_SPELL_POWER_UPDATE](#pet_spell_power_update) | · | ✓ | ✓ | ✓ | ✓ |
| [PET_STATS_UPDATE](#pet_stats_update) | ✓ | · | · | · | · |
| [PET_TALENT_UPDATE](#pet_talent_update) | · | · | ✓ | ✓ | ✓ |
| [PLAYER_AVG_ITEM_LEVEL_UPDATE](#player_avg_item_level_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_EQUIPMENT_CHANGED](#player_equipment_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PREVIEW_PET_TALENT_POINTS_CHANGED](#preview_pet_talent_points_changed) | · | · | ✓ | ✓ | ✓ |
| [PREVIEW_TALENT_POINTS_CHANGED](#preview_talent_points_changed) | · | · | ✓ | ✓ | ✓ |
| [PREVIEW_TALENT_PRIMARY_TREE_CHANGED](#preview_talent_primary_tree_changed) | · | · | ✓ | ✓ | ✓ |
| [PROFESSION_EQUIPMENT_CHANGED](#profession_equipment_changed) | ✓ | ✓ | · | · | · |
| [PVP_POWER_UPDATE](#pvp_power_update) | ✓ | ✓ | · | · | · |
| [SPEED_UPDATE](#speed_update) | ✓ | ✓ | · | · | · |
| [SPELL_POWER_CHANGED](#spell_power_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [STURDINESS_UPDATE](#sturdiness_update) | ✓ | ✓ | · | · | · |
| [TALENT_GROUP_ROLE_CHANGED](#talent_group_role_changed) | · | · | ✓ | ✓ | ✓ |
| [UPDATE_FACTION](#update_faction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_INVENTORY_ALERTS](#update_inventory_alerts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_INVENTORY_DURABILITY](#update_inventory_durability) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WEAPON_SLOT_CHANGED](#weapon_slot_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AVOIDANCE_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CHARACTER_POINTS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `change` | `number` |  |

Flags: `SynchronousEvent`

### CHARACTER_UPGRADE_SPELL_TIER_SET

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `tierIndex` | `number` |  |

Flags: `SynchronousEvent`

### COMBAT_RATING_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DISABLE_XP_GAIN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ENABLE_XP_GAIN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### EQUIP_BIND_CONFIRM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### INSPECT_HONOR_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSPECT_READY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `inspecteeGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### LIFESTEAL_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### MASTERY_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_SPELL_POWER_UPDATE

**Versions:** Retail, Era, TBC, MoP `[-RETM]`

No payload.

Flags: `SynchronousEvent`

### PET_STATS_UPDATE

**Versions:** Forever `[F----]`

No payload.

Flags: `SynchronousEvent`

### PET_TALENT_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_AVG_ITEM_LEVEL_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_EQUIPMENT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `equipmentSlot` | `number` |  |
| `hasCurrent` | `bool` |  |

Flags: `SynchronousEvent`

### PREVIEW_PET_TALENT_POINTS_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |
| `tabIndex` | `number` |  |
| `groupIndex` | `number` |  |
| `points` | `number` |  |

Flags: `SynchronousEvent`

### PREVIEW_TALENT_POINTS_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |
| `tabIndex` | `number` |  |
| `groupIndex` | `number` |  |
| `points` | `number` |  |

Flags: `SynchronousEvent`

### PREVIEW_TALENT_PRIMARY_TREE_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `newTabID` | `number` |  |

Flags: `SynchronousEvent`

### PROFESSION_EQUIPMENT_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |
| `isTool` | `bool` |  |

Flags: `SynchronousEvent`

### PVP_POWER_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SPEED_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SPELL_POWER_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### STURDINESS_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### TALENT_GROUP_ROLE_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `groupIndex` | `number` |  |
| `newRole` | `cstring` |  |

Flags: `SynchronousEvent`

### UPDATE_FACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_INVENTORY_ALERTS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_INVENTORY_DURABILITY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WEAPON_SLOT_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### InspectGuildInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `achievementPoints` | `number` |  |
| `numMembers` | `number` |  |
| `guildName` | `string` |  |
| `realmName` | `string` |  |

### InspectPVPData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rating` | `number` |  |
| `gamesWon` | `number` |  |
| `gamesPlayed` | `number` |  |
| `roundsWon` | `number` |  |
| `roundsPlayed` | `number` |  |

### InspectRatedBGData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rating` | `number` |  |
| `played` | `number` |  |
| `won` | `number` |  |

### TemporaryItemEnchantInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `enchantID` | `number` |  |
| `remainingTimeMs` | `number` |  |
| `chargesRemaining` | `number` |  |
| `hasExpirationTime` | `bool` |  |
