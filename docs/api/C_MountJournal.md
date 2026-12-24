# C_MountJournal

- **Present in:** all flavors
- **Namespace:** `C_MountJournal` (functions are called as `C_MountJournal.Name(...)`)
- **Blizzard system name(s):** MountJournal
- **Source file(s):** `MountJournalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplyMountEquipment](#c_mountjournalapplymountequipment) | ✓ | ✓ | · | · | · |
| [AreMountEquipmentEffectsSuppressed](#c_mountjournalaremountequipmenteffectssuppressed) | ✓ | ✓ | · | · | · |
| [ClearFanfare](#c_mountjournalclearfanfare) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearRecentFanfares](#c_mountjournalclearrecentfanfares) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Dismiss](#c_mountjournaldismiss) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllCreatureDisplayIDsForMountID](#c_mountjournalgetallcreaturedisplayidsformountid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppliedMountEquipmentID](#c_mountjournalgetappliedmountequipmentid) | ✓ | ✓ | · | · | · |
| [GetCollectedDragonridingMounts](#c_mountjournalgetcollecteddragonridingmounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCollectedFilterSetting](#c_mountjournalgetcollectedfiltersetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedMountAllCreatureDisplayInfo](#c_mountjournalgetdisplayedmountallcreaturedisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedMountID](#c_mountjournalgetdisplayedmountid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedMountInfo](#c_mountjournalgetdisplayedmountinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayedMountInfoExtra](#c_mountjournalgetdisplayedmountinfoextra) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDynamicFlightModeSpellID](#c_mountjournalgetdynamicflightmodespellid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIsFavorite](#c_mountjournalgetisfavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountAllCreatureDisplayInfoByID](#c_mountjournalgetmountallcreaturedisplayinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountEquipmentUnlockLevel](#c_mountjournalgetmountequipmentunlocklevel) | ✓ | ✓ | · | · | · |
| [GetMountFromItem](#c_mountjournalgetmountfromitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountFromSpell](#c_mountjournalgetmountfromspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountIDs](#c_mountjournalgetmountids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountInfoByID](#c_mountjournalgetmountinfobyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountInfoExtraByID](#c_mountjournalgetmountinfoextrabyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountLink](#c_mountjournalgetmountlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMountUsabilityByID](#c_mountjournalgetmountusabilitybyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDisplayedMounts](#c_mountjournalgetnumdisplayedmounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumMounts](#c_mountjournalgetnummounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumMountsNeedingFanfare](#c_mountjournalgetnummountsneedingfanfare) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasDisplayableMount](#c_mountjournalhasdisplayablemount) | ✓ | ✓ | · | · | · |
| [IsDragonridingUnlocked](#c_mountjournalisdragonridingunlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemMountEquipment](#c_mountjournalisitemmountequipment) | ✓ | ✓ | · | · | · |
| [IsMountEquipmentApplied](#c_mountjournalismountequipmentapplied) | ✓ | ✓ | · | · | · |
| [IsSourceChecked](#c_mountjournalissourcechecked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTypeChecked](#c_mountjournalistypechecked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingDefaultFilters](#c_mountjournalisusingdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidSourceFilter](#c_mountjournalisvalidsourcefilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidTypeFilter](#c_mountjournalisvalidtypefilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MountEquipmentAvailable](#c_mountjournalmountequipmentavailable) | ✓ | ✓ | · | · | · |
| [NeedsFanfare](#c_mountjournalneedsfanfare) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Pickup](#c_mountjournalpickup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupDynamicFlightMode](#c_mountjournalpickupdynamicflightmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllSourceFilters](#c_mountjournalsetallsourcefilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllTypeFilters](#c_mountjournalsetalltypefilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCollectedFilterSetting](#c_mountjournalsetcollectedfiltersetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultFilters](#c_mountjournalsetdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIsFavorite](#c_mountjournalsetisfavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearch](#c_mountjournalsetsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSourceFilter](#c_mountjournalsetsourcefilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTypeFilter](#c_mountjournalsettypefilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SummonByID](#c_mountjournalsummonbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SwapDynamicFlightMode](#c_mountjournalswapdynamicflightmode) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_MountJournal.ApplyMountEquipment

**Versions:** Forever, Retail `[FR---]`

```lua
canContinue = C_MountJournal.ApplyMountEquipment(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canContinue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.AreMountEquipmentEffectsSuppressed

**Versions:** Forever, Retail `[FR---]`

```lua
areEffectsSuppressed = C_MountJournal.AreMountEquipmentEffectsSuppressed()
```

| Return | Type | Notes |
|---|---|---|
| `areEffectsSuppressed` | `bool` |  |

### C_MountJournal.ClearFanfare

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.ClearFanfare(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.ClearRecentFanfares

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.ClearRecentFanfares()
```

### C_MountJournal.Dismiss

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.Dismiss()
```

### C_MountJournal.GetAllCreatureDisplayIDsForMountID

**Versions:** all flavors `[FRETM]`

```lua
creatureDisplayIDs = C_MountJournal.GetAllCreatureDisplayIDsForMountID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureDisplayIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetAppliedMountEquipmentID

**Versions:** Forever, Retail `[FR---]`

```lua
itemID = C_MountJournal.GetAppliedMountEquipmentID()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

### C_MountJournal.GetCollectedDragonridingMounts

**Versions:** all flavors `[FRETM]`

```lua
mountIDs = C_MountJournal.GetCollectedDragonridingMounts()
```

| Return | Type | Notes |
|---|---|---|
| `mountIDs` | `number[]` |  |

### C_MountJournal.GetCollectedFilterSetting

**Versions:** all flavors `[FRETM]`

```lua
isChecked = C_MountJournal.GetCollectedFilterSetting(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
allDisplayInfo = C_MountJournal.GetDisplayedMountAllCreatureDisplayInfo(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `allDisplayInfo` | [`MountCreatureDisplayInfo[]`](#mountcreaturedisplayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountID

**Versions:** all flavors `[FRETM]`

```lua
mountID = C_MountJournal.GetDisplayedMountID(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountInfo

**Versions:** all flavors `[FRETM]`

```lua
name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction, shouldHideOnChar, isCollected, mountID, isSteadyFlight = C_MountJournal.GetDisplayedMountInfo(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction?`](PvPFactionConstants.md#pvpfaction) |  |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDisplayedMountInfoExtra

**Versions:** all flavors `[FRETM]`

```lua
creatureDisplayInfoID, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview = C_MountJournal.GetDisplayedMountInfoExtra(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number?` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetDynamicFlightModeSpellID

**Versions:** all flavors `[FRETM]`

```lua
spellID = C_MountJournal.GetDynamicFlightModeSpellID()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

### C_MountJournal.GetIsFavorite

**Versions:** all flavors `[FRETM]`

```lua
isFavorite, canSetFavorite = C_MountJournal.GetIsFavorite(mountIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `canSetFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountAllCreatureDisplayInfoByID

**Versions:** all flavors `[FRETM]`

```lua
allDisplayInfo = C_MountJournal.GetMountAllCreatureDisplayInfoByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `allDisplayInfo` | [`MountCreatureDisplayInfo[]`](#mountcreaturedisplayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountEquipmentUnlockLevel

**Versions:** Forever, Retail `[FR---]`

```lua
level = C_MountJournal.GetMountEquipmentUnlockLevel()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_MountJournal.GetMountFromItem

**Versions:** all flavors `[FRETM]`

```lua
mountID = C_MountJournal.GetMountFromItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mountID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountFromSpell

**Versions:** all flavors `[FRETM]`

```lua
mountID = C_MountJournal.GetMountFromSpell(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `mountID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_MountJournal.GetMountIDs

**Versions:** all flavors `[FRETM]`

```lua
mountIDs = C_MountJournal.GetMountIDs()
```

| Return | Type | Notes |
|---|---|---|
| `mountIDs` | `number[]` |  |

### C_MountJournal.GetMountInfoByID

**Versions:** all flavors `[FRETM]`

```lua
name, spellID, icon, isActive, isUsable, sourceType, isFavorite, isFactionSpecific, faction, shouldHideOnChar, isCollected, mountID, isSteadyFlight = C_MountJournal.GetMountInfoByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction?`](PvPFactionConstants.md#pvpfaction) |  |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountInfoExtraByID

**Versions:** all flavors `[FRETM]`

```lua
creatureDisplayInfoID, description, source, isSelfMount, mountTypeID, uiModelSceneID, animID, spellVisualKitID, disablePlayerMountPreview = C_MountJournal.GetMountInfoExtraByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number?` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountLink

**Versions:** all flavors `[FRETM]`

```lua
mountCreatureDisplayInfoLink = C_MountJournal.GetMountLink(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mountCreatureDisplayInfoLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetMountUsabilityByID

**Versions:** all flavors `[FRETM]`

```lua
isUsable, useError = C_MountJournal.GetMountUsabilityByID(mountID, checkIndoors)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |
| `checkIndoors` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `isUsable` | `bool` |  |
| `useError` | `cstring?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.GetNumDisplayedMounts

**Versions:** all flavors `[FRETM]`

```lua
numMounts = C_MountJournal.GetNumDisplayedMounts()
```

| Return | Type | Notes |
|---|---|---|
| `numMounts` | `number` |  |

### C_MountJournal.GetNumMounts

**Versions:** all flavors `[FRETM]`

```lua
numMounts = C_MountJournal.GetNumMounts()
```

| Return | Type | Notes |
|---|---|---|
| `numMounts` | `number` |  |

### C_MountJournal.GetNumMountsNeedingFanfare

**Versions:** all flavors `[FRETM]`

```lua
numMountsNeedingFanfare = C_MountJournal.GetNumMountsNeedingFanfare()
```

| Return | Type | Notes |
|---|---|---|
| `numMountsNeedingFanfare` | `number` |  |

### C_MountJournal.HasDisplayableMount

**Versions:** Forever, Retail `[FR---]`

```lua
hasMount = C_MountJournal.HasDisplayableMount()
```

| Return | Type | Notes |
|---|---|---|
| `hasMount` | `bool` |  |

### C_MountJournal.IsDragonridingUnlocked

**Versions:** all flavors `[FRETM]`

```lua
isUnlocked = C_MountJournal.IsDragonridingUnlocked()
```

> Returns whether the player has unlocked the ability to switch between Skyriding and steady flight styles for flying mounts .

| Return | Type | Notes |
|---|---|---|
| `isUnlocked` | `bool` |  |

### C_MountJournal.IsItemMountEquipment

**Versions:** Forever, Retail `[FR---]`

```lua
isMountEquipment = C_MountJournal.IsItemMountEquipment(itemLocation)
```

> Determines if the item is mount equipment based on its class and subclass.

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isMountEquipment` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsMountEquipmentApplied

**Versions:** Forever, Retail `[FR---]`

```lua
isApplied = C_MountJournal.IsMountEquipmentApplied()
```

| Return | Type | Notes |
|---|---|---|
| `isApplied` | `bool` |  |

### C_MountJournal.IsSourceChecked

**Versions:** all flavors `[FRETM]`

```lua
isChecked = C_MountJournal.IsSourceChecked(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsTypeChecked

**Versions:** all flavors `[FRETM]`

```lua
isChecked = C_MountJournal.IsTypeChecked(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsUsingDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
isUsingDefaultFilters = C_MountJournal.IsUsingDefaultFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_MountJournal.IsValidSourceFilter

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_MountJournal.IsValidSourceFilter(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.IsValidTypeFilter

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_MountJournal.IsValidTypeFilter(filterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.MountEquipmentAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
isMountEquipmentAvailable = C_MountJournal.MountEquipmentAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isMountEquipmentAvailable` | `bool` |  |

### C_MountJournal.NeedsFanfare

**Versions:** all flavors `[FRETM]`

```lua
needsFanfare = C_MountJournal.NeedsFanfare(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `needsFanfare` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.Pickup

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.Pickup(displayIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `displayIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.PickupDynamicFlightMode

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.PickupDynamicFlightMode()
```

### C_MountJournal.SetAllSourceFilters

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetAllSourceFilters(isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetAllTypeFilters

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetAllTypeFilters(isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetCollectedFilterSetting

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetCollectedFilterSetting(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetDefaultFilters()
```

### C_MountJournal.SetIsFavorite

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetIsFavorite(mountIndex, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `mountIndex` | `luaIndex` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetSearch

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetSearch(searchValue)
```

| Argument | Type | Notes |
|---|---|---|
| `searchValue` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetSourceFilter

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetSourceFilter(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SetTypeFilter

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SetTypeFilter(filterIndex, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `filterIndex` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SummonByID

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SummonByID(mountID)
```

| Argument | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MountJournal.SwapDynamicFlightMode

**Versions:** all flavors `[FRETM]`

```lua
C_MountJournal.SwapDynamicFlightMode()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MOUNT_EQUIPMENT_APPLY_RESULT](#mount_equipment_apply_result) | ✓ | ✓ | · | · | · |
| [MOUNT_JOURNAL_SEARCH_UPDATED](#mount_journal_search_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MOUNT_JOURNAL_USABILITY_CHANGED](#mount_journal_usability_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEW_MOUNT_ADDED](#new_mount_added) | ✓ | ✓ | ✓ | ✓ | ✓ |

### MOUNT_EQUIPMENT_APPLY_RESULT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### MOUNT_JOURNAL_SEARCH_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MOUNT_JOURNAL_USABILITY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### NEW_MOUNT_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mountID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MountCreatureDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayID` | `number` |  |
| `isVisible` | `bool` |  |

### MountInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `spellID` | `number` |  |
| `icon` | `fileID` |  |
| `isActive` | `bool` |  |
| `isUsable` | `bool` |  |
| `sourceType` | `number` |  |
| `isFavorite` | `bool` |  |
| `isFactionSpecific` | `bool` |  |
| `faction` | [`PvPFaction?`](PvPFactionConstants.md#pvpfaction) |  |
| `shouldHideOnChar` | `bool` |  |
| `isCollected` | `bool` |  |
| `mountID` | `number` |  |
| `isSteadyFlight` | `bool` |  |

### MountInfoExtra

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number?` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
| `disablePlayerMountPreview` | `bool` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number?` |  |
| `description` | `cstring` |  |
| `source` | `cstring` |  |
| `isSelfMount` | `bool` |  |
| `mountTypeID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `animID` | `number` |  |
| `spellVisualKitID` | `number` |  |
