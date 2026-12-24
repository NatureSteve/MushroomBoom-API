# TransmogOutfitConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TransmogOutfitConstants
- **Source file(s):** `TransmogOutfitConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### TransmogOutfitCostModifiersApplied

Lua: `Enum.TransmogOutfitCostModifiersApplied`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DebugOnlyFreeDiscountApplied` | 1 |
| `VoidRacialDiscountApplied` | 2 |
| `OutfitCostModifierApplied` | 4 |
| `AuraDiscountApplied` | 8 |

### TransmogOutfitDataConsts

*Constants* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Type | Value |
|---|---|---|
| `EQUIP_TRANSMOG_OUTFIT_MANUAL_SPELL_ID` | `number` | `1247613` |
| `CLEAR_TRANSMOG_OUTFIT_MANUAL_SPELL_ID` | `number` | `1247917` |
| `TRANSMOG_OUTFIT_SLOT_NONE` | `TransmogOutfitSlot` | `-1` |

**In Era, TBC, MoP:**

| Name | Type | Value |
|---|---|---|
| `EQUIP_TRANSMOG_OUTFIT_MANUAL_SPELL_ID` | `number` | `1247613` |
| `TRANSMOG_OUTFIT_SLOT_NONE` | `TransmogOutfitSlot` | `-1` |

### TransmogOutfitDataFlags

Lua: `Enum.TransmogOutfitDataFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IsCachedLocally` | 1 |

### TransmogOutfitDisplayType

Lua: `Enum.TransmogOutfitDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Unassigned` | 0 |
| `Assigned` | 1 |
| `Equipped` | 2 |
| `Hidden` | 3 |
| `Disabled` | 4 |

### TransmogOutfitEntryFlags

Lua: `Enum.TransmogOutfitEntryFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AutomaticallyAwardedOnLogin` | 1 |
| `UseOverrideName` | 2 |
| `OnlyAvailableDuringEvent` | 4 |
| `SortedToTopOfList` | 8 |
| `UseOverrideCostModifier` | 16 |
| `IsDefaultEquipped` | 32 |

### TransmogOutfitEntrySource

Lua: `Enum.TransmogOutfitEntrySource`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `StampedSource` | 0 |
| `AutomaticallyAwarded` | 1 |
| `PlayerPurchased` | 2 |

### TransmogOutfitEquipAction

Lua: `Enum.TransmogOutfitEquipAction`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Equip` | 0 |
| `EquipAndLock` | 1 |
| `Remove` | 2 |
| `RemoveAndLock` | 3 |
| `Unlock` | 4 |
| `Lock` | 5 |

### TransmogOutfitSetType

Lua: `Enum.TransmogOutfitSetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Equipped` | 0 |
| `Outfit` | 1 |
| `CustomSet` | 2 |

### TransmogOutfitSlot

Lua: `Enum.TransmogOutfitSlot`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Head` | 0 |
| `ShoulderRight` | 1 |
| `ShoulderLeft` | 2 |
| `Back` | 3 |
| `Chest` | 4 |
| `Tabard` | 5 |
| `Body` | 6 |
| `Wrist` | 7 |
| `Hand` | 8 |
| `Waist` | 9 |
| `Legs` | 10 |
| `Feet` | 11 |
| `WeaponMainHand` | 12 |
| `WeaponOffHand` | 13 |
| `WeaponRanged` | 14 |

### TransmogOutfitSlotError

Lua: `Enum.TransmogOutfitSlotError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Ok` | 0 |
| `NoItem` | 1 |
| `NotSoulbound` | 2 |
| `Legendary` | 3 |
| `InvalidItemType` | 4 |
| `InvalidDestination` | 5 |
| `Mismatch` | 6 |
| `SameItem` | 7 |
| `InvalidSource` | 8 |
| `InvalidSourceQuality` | 9 |
| `CannotUseItem` | 10 |
| `InvalidSlotForRace` | 11 |
| `NoIllusion` | 12 |
| `InvalidSlotForForm` | 13 |
| `IncompatibleWithMainHand` | 14 |

### TransmogOutfitSlotFlags

Lua: `Enum.TransmogOutfitSlotFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CannotBeHidden` | 1 |
| `CanHaveIllusions` | 2 |
| `IsSecondarySlot` | 4 |

### TransmogOutfitSlotOption

Lua: `Enum.TransmogOutfitSlotOption`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `OneHandedWeapon` | 1 |
| `TwoHandedWeapon` | 2 |
| `RangedWeapon` | 3 |
| `OffHand` | 4 |
| `Shield` | 5 |
| `DeprecatedReuseMe` | 6 |
| `FuryTwoHandedWeapon` | 7 |
| `ArtifactSpecOne` | 8 |
| `ArtifactSpecTwo` | 9 |
| `ArtifactSpecThree` | 10 |
| `ArtifactSpecFour` | 11 |
| `ArmorCloth` | 12 |
| `ArmorLeather` | 13 |
| `ArmorMail` | 14 |
| `ArmorPlate` | 15 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `OneHandedWeapon` | 1 |
| `TwoHandedWeapon` | 2 |
| `RangedWeapon` | 3 |
| `OffHand` | 4 |
| `Shield` | 5 |
| `DeprecatedReuseMe` | 6 |
| `FuryTwoHandedWeapon` | 7 |
| `ArtifactSpecOne` | 8 |
| `ArtifactSpecTwo` | 9 |
| `ArtifactSpecThree` | 10 |
| `ArtifactSpecFour` | 11 |

### TransmogOutfitSlotOptionFlags

Lua: `Enum.TransmogOutfitSlotOptionFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IllusionNotAllowed` | 1 |
| `DynamicOptionName` | 2 |
| `DisablesOffhandSlot` | 4 |

### TransmogOutfitSlotOptionSheatheCategory

Lua: `Enum.TransmogOutfitSlotOptionSheatheCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Back` | 1 |
| `Side` | 2 |
| `Hide` | 3 |

### TransmogOutfitSlotPosition

Lua: `Enum.TransmogOutfitSlotPosition`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Right` | 1 |
| `Bottom` | 2 |

### TransmogOutfitSlotSaveFlags

Lua: `Enum.TransmogOutfitSlotSaveFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `AppearanceIsNotValid` | 1 |

**In Retail:**

| Name | Value |
|---|---|
| `AppearanceIsNotValid` | 1 |
| `AppearanceIsOverridden` | 2 |

### TransmogOutfitSlotWarning

Lua: `Enum.TransmogOutfitSlotWarning`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Ok` | 0 |
| `InvalidEquippedDestinationItem` | 1 |
| `WrongWeaponCategoryEquipped` | 2 |
| `WrongArmorTypeEquipped` | 3 |
| `EquippedItemLowLevel` | 4 |
| `PendingWeaponChanges` | 5 |
| `WeaponDoesNotSupportIllusions` | 6 |
| `NothingEquipped` | 7 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Ok` | 0 |
| `InvalidEquippedDestinationItem` | 1 |
| `WrongWeaponCategoryEquipped` | 2 |
| `PendingWeaponChanges` | 3 |
| `WeaponDoesNotSupportIllusions` | 4 |
| `NothingEquipped` | 5 |

### TransmogOutfitTransactionFlags

Lua: `Enum.TransmogOutfitTransactionFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `UpdateMetadata` | 1 |
| `UpdateOutfitInfo` | 2 |
| `CreateOutfitInfo` | 4 |
| `UpdateSlots` | 8 |
| `UpdateSituations` | 16 |
| `AddNewOutfitMask` | 20 |
| `UpdateSituationsMask` | 18 |
| `AddOutfitAndUpdateSlots` | 28 |
| `FullOutfitUpdateMask` | 27 |
| `CreateAndUpdateOutfitInfoMask` | 6 |

### TransmogOutfitTransactionType

Lua: `Enum.TransmogOutfitTransactionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `UpdateMetadata` | 0 |
| `UpdateOutfitInfo` | 1 |
| `CreateOutfitInfo` | 2 |
| `UpdateSlots` | 3 |
| `UpdateSituations` | 4 |

### TransmogSettingsUpdateType

Lua: `Enum.TransmogSettingsUpdateType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `OptOut` | 1 |

### TransmogSituation

Lua: `Enum.TransmogSituation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AllSpecs` | 0 |
| `Spec` | 1 |
| `AllLocations` | 2 |
| `LocationRested` | 3 |
| `LocationHouse` | 4 |
| `LocationCharacterSelect` | 5 |
| `LocationWorld` | 6 |
| `LocationDelves` | 7 |
| `LocationDungeons` | 8 |
| `LocationRaids` | 9 |
| `LocationArenas` | 10 |
| `LocationBattlegrounds` | 11 |
| `AllMovement` | 12 |
| `MovementUnmounted` | 13 |
| `MovementSwimming` | 14 |
| `MovementGroundMount` | 15 |
| `MovementFlyingMount` | 16 |
| `AllEquipmentSets` | 17 |
| `EquipmentSets` | 18 |
| `AllRacialForms` | 19 |
| `FormNative` | 20 |
| `FormNonNative` | 21 |
| `AllWeather` | 22 |
| `WeatherClear` | 23 |
| `WeatherRain` | 24 |
| `WeatherSnow` | 25 |
| `WeatherSand` | 26 |
| `AllTime` | 27 |
| `TimeMorning` | 28 |
| `TimeDay` | 29 |
| `TimeEvening` | 30 |
| `TimeNight` | 31 |

### TransmogSituationFlags

Lua: `Enum.TransmogSituationFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IsPlayerFacing` | 1 |
| `SpecUseTalentLoadout` | 2 |
| `AllSituation` | 4 |
| `DefaultsToOn` | 8 |
| `DynamicallyNamed` | 16 |
| `NoneSituation` | 32 |
| `DisabledSituation` | 64 |

### TransmogSituationGroupFlags

Lua: `Enum.TransmogSituationGroupFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DynamicallyCreatesGroups` | 1 |

### TransmogSituationTrigger

Lua: `Enum.TransmogSituationTrigger`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Manual` | 1 |
| `TransmogUpdate` | 2 |
| `Location` | 3 |
| `Movement` | 4 |
| `Specialization` | 5 |
| `EquipmentSet` | 6 |
| `Forms` | 7 |
| `EventOutfit` | 8 |
| `Weather` | 9 |
| `TimeOfDay` | 10 |
| `SettingsUpdate` | 11 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Manual` | 1 |
| `TransmogUpdate` | 2 |
| `Location` | 3 |
| `Movement` | 4 |
| `Specialization` | 5 |
| `EquipmentSet` | 6 |
| `Forms` | 7 |
| `EventOutfit` | 8 |
| `Weather` | 9 |
| `TimeOfDay` | 10 |

### TransmogSituationTriggerFlags

Lua: `Enum.TransmogSituationTriggerFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CanLockOutfit` | 1 |
| `CanChangeLockedOutfit` | 2 |
| `IsPlayerFacing` | 4 |
| `SituationsAreExclusive` | 8 |
| `DisabledTrigger` | 16 |

### TransmogSituationTriggerType

Lua: `Enum.TransmogSituationTriggerType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Manual` | 1 |
| `Automatic` | 2 |
| `TransmogUpdate` | 3 |

### TransmogTimeOfDayCategory

Lua: `Enum.TransmogTimeOfDayCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Morning` | 0 |
| `Midday` | 1 |
| `Evening` | 2 |
| `Night` | 3 |
