# C_TransmogOutfitInfo

- **Present in:** all flavors
- **Namespace:** `C_TransmogOutfitInfo` (functions are called as `C_TransmogOutfitInfo.Name(...)`)
- **Blizzard system name(s):** TransmogOutfitInfo
- **Source file(s):** `TransmogOutfitInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddNewOutfit](#c_transmogoutfitinfoaddnewoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerTransmogSlot](#c_transmogoutfitinfocanplayertransmogslot) | ✓ | ✓ | · | · | · |
| [ChangeDisplayedOutfit](#c_transmogoutfitinfochangedisplayedoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ChangeToOutfit](#c_transmogoutfitinfochangetooutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ChangeViewedOutfit](#c_transmogoutfitinfochangeviewedoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAllPendingSituations](#c_transmogoutfitinfoclearallpendingsituations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAllPendingTransmogs](#c_transmogoutfitinfoclearallpendingtransmogs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearDisplayedOutfit](#c_transmogoutfitinfocleardisplayedoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearOutfit](#c_transmogoutfitinfoclearoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitAndApplyAllPending](#c_transmogoutfitinfocommitandapplyallpending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitOutfitInfo](#c_transmogoutfitinfocommitoutfitinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitPendingSituations](#c_transmogoutfitinfocommitpendingsituations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveOutfitID](#c_transmogoutfitinfogetactiveoutfitid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllSlotLocationInfo](#c_transmogoutfitinfogetallslotlocationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllTransmogOutfitOptionSheatheCategoryInfo](#c_transmogoutfitinfogetalltransmogoutfitoptionsheathecategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCollectionInfoForSlotAndOption](#c_transmogoutfitinfogetcollectioninfoforslotandoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentlyViewedOutfitID](#c_transmogoutfitinfogetcurrentlyviewedoutfitid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEquippedSlotOptionFromTransmogSlot](#c_transmogoutfitinfogetequippedslotoptionfromtransmogslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIllusionDefaultIMAIDForCollectionType](#c_transmogoutfitinfogetillusiondefaultimaidforcollectiontype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemModifiedAppearanceEffectiveCategory](#c_transmogoutfitinfogetitemmodifiedappearanceeffectivecategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLinkedSlotInfo](#c_transmogoutfitinfogetlinkedslotinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumberOfTotalOutfitsForSource](#c_transmogoutfitinfogetmaxnumberoftotaloutfitsforsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumberOfUsableOutfits](#c_transmogoutfitinfogetmaxnumberofusableoutfits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextOutfitCost](#c_transmogoutfitinfogetnextoutfitcost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumberOfOutfitsUnlockedForSource](#c_transmogoutfitinfogetnumberofoutfitsunlockedforsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOptionsForSlot](#c_transmogoutfitinfogetoptionsforslot) | ✓ | ✓ | · | · | · |
| [GetOutfitInfo](#c_transmogoutfitinfogetoutfitinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutfitInfoByName](#c_transmogoutfitinfogetoutfitinfobyname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutfitInfoByPlayerFacingIndex](#c_transmogoutfitinfogetoutfitinfobyplayerfacingindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutfitSituation](#c_transmogoutfitinfogetoutfitsituation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutfitSituationsEnabled](#c_transmogoutfitinfogetoutfitsituationsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOutfitsInfo](#c_transmogoutfitinfogetoutfitsinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPendingTransmogCost](#c_transmogoutfitinfogetpendingtransmogcost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSecondarySlotState](#c_transmogoutfitinfogetsecondaryslotstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetSourcesForSlot](#c_transmogoutfitinfogetsetsourcesforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSlotGroupInfo](#c_transmogoutfitinfogetslotgroupinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceIDsForSlot](#c_transmogoutfitinfogetsourceidsforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTransmogOutfitSlotForInventoryType](#c_transmogoutfitinfogettransmogoutfitslotforinventorytype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTransmogOutfitSlotFromInventorySlot](#c_transmogoutfitinfogettransmogoutfitslotfrominventoryslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUISituationCategoriesAndOptions](#c_transmogoutfitinfogetuisituationcategoriesandoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnassignedAtlasForSlot](#c_transmogoutfitinfogetunassignedatlasforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnassignedDisplayAtlasForSlot](#c_transmogoutfitinfogetunassigneddisplayatlasforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetViewedOutfitSlotInfo](#c_transmogoutfitinfogetviewedoutfitslotinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWeaponOptionsForSlot](#c_transmogoutfitinfogetweaponoptionsforslot) | · | · | ✓ | ✓ | ✓ |
| [HasPendingOutfitSituations](#c_transmogoutfitinfohaspendingoutfitsituations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPendingOutfitTransmogs](#c_transmogoutfitinfohaspendingoutfittransmogs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InTransmogEvent](#c_transmogoutfitinfointransmogevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedGearOutfitDisplayed](#c_transmogoutfitinfoisequippedgearoutfitdisplayed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedGearOutfitLocked](#c_transmogoutfitinfoisequippedgearoutfitlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLockedOutfit](#c_transmogoutfitinfoislockedoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSlotWeaponSlot](#c_transmogoutfitinfoisslotweaponslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTransmogEnabled](#c_transmogoutfitinfoistransmogenabled) | ✓ | ✓ | · | · | ✓ |
| [IsUsableDiscountAvailable](#c_transmogoutfitinfoisusablediscountavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidTransmogOutfitName](#c_transmogoutfitinfoisvalidtransmogoutfitname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupOutfit](#c_transmogoutfitinfopickupoutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetOutfitSituations](#c_transmogoutfitinforesetoutfitsituations) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RevertPendingTransmog](#c_transmogoutfitinforevertpendingtransmog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutfitSituationsEnabled](#c_transmogoutfitinfosetoutfitsituationsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutfitToCustomSet](#c_transmogoutfitinfosetoutfittocustomset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutfitToOutfit](#c_transmogoutfitinfosetoutfittooutfit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOutfitToSet](#c_transmogoutfitinfosetoutfittoset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPendingTransmog](#c_transmogoutfitinfosetpendingtransmog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPendingTransmogSheatheCategory](#c_transmogoutfitinfosetpendingtransmogsheathecategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSecondarySlotState](#c_transmogoutfitinfosetsecondaryslotstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewedOptionForSlot](#c_transmogoutfitinfosetviewedoptionforslot) | ✓ | ✓ | · | · | · |
| [SetViewedWeaponOptionForSlot](#c_transmogoutfitinfosetviewedweaponoptionforslot) | · | · | ✓ | ✓ | ✓ |
| [SlotHasSecondary](#c_transmogoutfitinfoslothassecondary) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TransmogEventActive](#c_transmogoutfitinfotransmogeventactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdatePendingSituation](#c_transmogoutfitinfoupdatependingsituation) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TransmogOutfitInfo.AddNewOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.AddNewOutfit(name, icon)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_TransmogOutfitInfo.CanPlayerTransmogSlot

**Versions:** Forever, Retail `[FR---]`

```lua
valid = C_TransmogOutfitInfo.CanPlayerTransmogSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeDisplayedOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ChangeDisplayedOutfit(outfitID, trigger, toggleLock, allowRemoveOutfit)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `trigger` | [`TransmogSituationTrigger`](TransmogOutfitConstants.md#transmogsituationtrigger) |  |
| `toggleLock` | `bool` |  |
| `allowRemoveOutfit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeToOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ChangeToOutfit(playerFacingOutfitIndex, allowRemoveOutfit)
```

| Argument | Type | Notes |
|---|---|---|
| `playerFacingOutfitIndex` | `number` |  |
| `allowRemoveOutfit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ChangeViewedOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ChangeViewedOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ClearAllPendingSituations

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ClearAllPendingSituations()
```

### C_TransmogOutfitInfo.ClearAllPendingTransmogs

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ClearAllPendingTransmogs()
```

### C_TransmogOutfitInfo.ClearDisplayedOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ClearDisplayedOutfit(trigger, toggleLock)
```

| Argument | Type | Notes |
|---|---|---|
| `trigger` | [`TransmogSituationTrigger`](TransmogOutfitConstants.md#transmogsituationtrigger) |  |
| `toggleLock` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ClearOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ClearOutfit()
```

### C_TransmogOutfitInfo.CommitAndApplyAllPending

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.CommitAndApplyAllPending(useAvailableDiscount)
```

| Argument | Type | Notes |
|---|---|---|
| `useAvailableDiscount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.CommitOutfitInfo

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.CommitOutfitInfo(outfitID, name, icon)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.CommitPendingSituations

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.CommitPendingSituations()
```

### C_TransmogOutfitInfo.GetActiveOutfitID

**Versions:** all flavors `[FRETM]`

```lua
outfitID = C_TransmogOutfitInfo.GetActiveOutfitID()
```

| Return | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

### C_TransmogOutfitInfo.GetAllSlotLocationInfo

**Versions:** all flavors `[FRETM]`

```lua
appearanceSlotInfo, illusionSlotInfo = C_TransmogOutfitInfo.GetAllSlotLocationInfo()
```

| Return | Type | Notes |
|---|---|---|
| `appearanceSlotInfo` | [`TransmogOutfitSlotInfo[]`](#transmogoutfitslotinfo) |  |
| `illusionSlotInfo` | [`TransmogOutfitSlotInfo[]`](#transmogoutfitslotinfo) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
categoryInfo = C_TransmogOutfitInfo.GetAllTransmogOutfitOptionSheatheCategoryInfo(imaID)
```

| Argument | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryInfo` | [`TransmogOutfitOptionSheatheCategoryInfo[]`](#transmogoutfitoptionsheathecategoryinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
collectionInfo = C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption(slot, option, collectionType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `collectionType` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `collectionInfo` | [`TransmogOutfitCollectionInfo`](#transmogoutfitcollectioninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
collectionInfo = C_TransmogOutfitInfo.GetCollectionInfoForSlotAndOption(slot, weaponOption, collectionType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `weaponOption` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `collectionType` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `collectionInfo` | [`TransmogOutfitWeaponCollectionInfo`](#transmogoutfitweaponcollectioninfo) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID

**Versions:** all flavors `[FRETM]`

```lua
outfitID = C_TransmogOutfitInfo.GetCurrentlyViewedOutfitID()
```

| Return | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

### C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
option = C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
weaponOption = C_TransmogOutfitInfo.GetEquippedSlotOptionFromTransmogSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `weaponOption` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType

**Versions:** all flavors `[FRETM]`

```lua
imaID = C_TransmogOutfitInfo.GetIllusionDefaultIMAIDForCollectionType(collectionType)
```

| Argument | Type | Notes |
|---|---|---|
| `collectionType` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory

**Versions:** all flavors `[FRETM]`

```lua
categoryID = C_TransmogOutfitInfo.GetItemModifiedAppearanceEffectiveCategory(imaID)
```

| Argument | Type | Notes |
|---|---|---|
| `imaID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryID` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetLinkedSlotInfo

**Versions:** all flavors `[FRETM]`

```lua
linkedSlotInfo = C_TransmogOutfitInfo.GetLinkedSlotInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `linkedSlotInfo` | [`TransmogOutfitLinkedSlotInfo`](#transmogoutfitlinkedslotinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource

**Versions:** all flavors `[FRETM]`

```lua
maxOutfitCount = C_TransmogOutfitInfo.GetMaxNumberOfTotalOutfitsForSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogOutfitEntrySource`](TransmogOutfitConstants.md#transmogoutfitentrysource) |  |

| Return | Type | Notes |
|---|---|---|
| `maxOutfitCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits

**Versions:** all flavors `[FRETM]`

```lua
maxOutfitCount = C_TransmogOutfitInfo.GetMaxNumberOfUsableOutfits()
```

| Return | Type | Notes |
|---|---|---|
| `maxOutfitCount` | `number` |  |

### C_TransmogOutfitInfo.GetNextOutfitCost

**Versions:** all flavors `[FRETM]`

```lua
outfitCost = C_TransmogOutfitInfo.GetNextOutfitCost()
```

| Return | Type | Notes |
|---|---|---|
| `outfitCost` | `BigUInteger` |  |

### C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource

**Versions:** all flavors `[FRETM]`

```lua
unlockedOutfitCount = C_TransmogOutfitInfo.GetNumberOfOutfitsUnlockedForSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogOutfitEntrySource`](TransmogOutfitConstants.md#transmogoutfitentrysource) |  |

| Return | Type | Notes |
|---|---|---|
| `unlockedOutfitCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOptionsForSlot

**Versions:** Forever, Retail `[FR---]`

```lua
options, artifactOptions = C_TransmogOutfitInfo.GetOptionsForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `options` | [`TransmogOutfitOptionInfo[]`](#transmogoutfitoptioninfo) |  |
| `artifactOptions` | [`TransmogOutfitOptionInfo[]?`](#transmogoutfitoptioninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfo

**Versions:** all flavors `[FRETM]`

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfo(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfoByName

**Versions:** all flavors `[FRETM]`

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfoByName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` | Case-insensitive outfit name to search for. If multiple exist with the same name, it is unspecified which outfit will be returned. |

| Return | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex

**Versions:** all flavors `[FRETM]`

```lua
outfitInfo = C_TransmogOutfitInfo.GetOutfitInfoByPlayerFacingIndex(playerFacingOutfitIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `playerFacingOutfitIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `outfitInfo` | [`TransmogOutfitEntryInfo`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitSituation

**Versions:** all flavors `[FRETM]`

```lua
value = C_TransmogOutfitInfo.GetOutfitSituation(option)
```

| Argument | Type | Notes |
|---|---|---|
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetOutfitSituationsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_TransmogOutfitInfo.GetOutfitSituationsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TransmogOutfitInfo.GetOutfitsInfo

**Versions:** all flavors `[FRETM]`

```lua
outfitsInfo = C_TransmogOutfitInfo.GetOutfitsInfo()
```

| Return | Type | Notes |
|---|---|---|
| `outfitsInfo` | [`TransmogOutfitEntryInfo[]`](#transmogoutfitentryinfo) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetPendingTransmogCost

**Versions:** all flavors `[FRETM]`

```lua
cost, modifierFlags = C_TransmogOutfitInfo.GetPendingTransmogCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `BigUInteger` |  |
| `modifierFlags` | `number` |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetSecondarySlotState

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
state = C_TransmogOutfitInfo.GetSecondarySlotState(slot, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

| Return | Type | Notes |
|---|---|---|
| `state` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
state = C_TransmogOutfitInfo.GetSecondarySlotState(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `state` | `bool` |  |

### C_TransmogOutfitInfo.GetSetSourcesForSlot

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogOutfitInfo.GetSetSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | [`AppearanceSourceInfo[]`](AppearanceSource.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetSlotGroupInfo

**Versions:** all flavors `[FRETM]`

```lua
slotGroups = C_TransmogOutfitInfo.GetSlotGroupInfo()
```

| Return | Type | Notes |
|---|---|---|
| `slotGroups` | [`TransmogOutfitSlotGroup[]`](#transmogoutfitslotgroup) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetSourceIDsForSlot

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogOutfitInfo.GetSourceIDsForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType

**Versions:** all flavors `[FRETM]`

```lua
slot = C_TransmogOutfitInfo.GetTransmogOutfitSlotForInventoryType(inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `inventoryType` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot

**Versions:** all flavors `[FRETM]`

```lua
slot = C_TransmogOutfitInfo.GetTransmogOutfitSlotFromInventorySlot(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `InventorySlots` |  |

| Return | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions

**Versions:** all flavors `[FRETM]`

```lua
categoryData = C_TransmogOutfitInfo.GetUISituationCategoriesAndOptions()
```

| Return | Type | Notes |
|---|---|---|
| `categoryData` | [`TransmogSituationCategory[]`](#transmogsituationcategory) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.GetUnassignedAtlasForSlot

**Versions:** all flavors `[FRETM]`

```lua
atlas = C_TransmogOutfitInfo.GetUnassignedAtlasForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot

**Versions:** all flavors `[FRETM]`

```lua
atlas = C_TransmogOutfitInfo.GetUnassignedDisplayAtlasForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetViewedOutfitSlotInfo

**Versions:** all flavors `[FRETM]`

```lua
slotInfo = C_TransmogOutfitInfo.GetViewedOutfitSlotInfo(slot, type, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `type` | [`TransmogType`](TransmogShared.md#transmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

| Return | Type | Notes |
|---|---|---|
| `slotInfo` | [`ViewedTransmogOutfitSlotInfo`](#viewedtransmogoutfitslotinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.GetWeaponOptionsForSlot

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
weaponOptions, artifactOptions = C_TransmogOutfitInfo.GetWeaponOptionsForSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `weaponOptions` | [`TransmogOutfitWeaponOptionInfo[]`](#transmogoutfitweaponoptioninfo) |  |
| `artifactOptions` | [`TransmogOutfitWeaponOptionInfo[]?`](#transmogoutfitweaponoptioninfo) |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.HasPendingOutfitSituations

**Versions:** all flavors `[FRETM]`

```lua
hasPending = C_TransmogOutfitInfo.HasPendingOutfitSituations()
```

| Return | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

### C_TransmogOutfitInfo.HasPendingOutfitTransmogs

**Versions:** all flavors `[FRETM]`

```lua
hasPending = C_TransmogOutfitInfo.HasPendingOutfitTransmogs()
```

| Return | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

### C_TransmogOutfitInfo.InTransmogEvent

**Versions:** all flavors `[FRETM]`

```lua
inTransmogEvent = C_TransmogOutfitInfo.InTransmogEvent()
```

| Return | Type | Notes |
|---|---|---|
| `inTransmogEvent` | `bool` |  |

### C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed

**Versions:** all flavors `[FRETM]`

```lua
isDisplayed = C_TransmogOutfitInfo.IsEquippedGearOutfitDisplayed()
```

| Return | Type | Notes |
|---|---|---|
| `isDisplayed` | `bool` |  |

### C_TransmogOutfitInfo.IsEquippedGearOutfitLocked

**Versions:** all flavors `[FRETM]`

```lua
isLocked = C_TransmogOutfitInfo.IsEquippedGearOutfitLocked()
```

| Return | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

### C_TransmogOutfitInfo.IsLockedOutfit

**Versions:** all flavors `[FRETM]`

```lua
isLocked = C_TransmogOutfitInfo.IsLockedOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.IsSlotWeaponSlot

**Versions:** all flavors `[FRETM]`

```lua
isWeaponSlot = C_TransmogOutfitInfo.IsSlotWeaponSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `isWeaponSlot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.IsTransmogEnabled

**Versions:** Forever, Retail, MoP `[FR--M]`

```lua
enabled = C_TransmogOutfitInfo.IsTransmogEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TransmogOutfitInfo.IsUsableDiscountAvailable

**Versions:** all flavors `[FRETM]`

```lua
isAvailable = C_TransmogOutfitInfo.IsUsableDiscountAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_TransmogOutfitInfo.IsValidTransmogOutfitName

**Versions:** all flavors `[FRETM]`

```lua
isApproved = C_TransmogOutfitInfo.IsValidTransmogOutfitName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.PickupOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.PickupOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.ResetOutfitSituations

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.ResetOutfitSituations()
```

### C_TransmogOutfitInfo.RevertPendingTransmog

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.RevertPendingTransmog(slot, type, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `type` | [`TransmogType`](TransmogShared.md#transmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitSituationsEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetOutfitSituationsEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToCustomSet

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetOutfitToCustomSet(transmogCustomSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogCustomSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToOutfit

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetOutfitToOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetOutfitToSet

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetOutfitToSet(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetPendingTransmog

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetPendingTransmog(slot, type, option, transmogID, displayType)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `type` | [`TransmogType`](TransmogShared.md#transmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `transmogID` | `number` |  |
| `displayType` | [`TransmogOutfitDisplayType`](TransmogOutfitConstants.md#transmogoutfitdisplaytype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.SetPendingTransmogSheatheCategory(slot, option, category)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `category` | [`TransmogOutfitSlotOptionSheatheCategory`](TransmogOutfitConstants.md#transmogoutfitslotoptionsheathecategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetSecondarySlotState

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
C_TransmogOutfitInfo.SetSecondarySlotState(slot, option, state)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `state` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
C_TransmogOutfitInfo.SetSecondarySlotState(slot, state)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `state` | `bool` |  |

Flags: `MayReturnNothing`

### C_TransmogOutfitInfo.SetViewedOptionForSlot

**Versions:** Forever, Retail `[FR---]`

```lua
C_TransmogOutfitInfo.SetViewedOptionForSlot(slot, option)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.SetViewedWeaponOptionForSlot

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_TransmogOutfitInfo.SetViewedWeaponOptionForSlot(slot, weaponOption)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `weaponOption` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

### C_TransmogOutfitInfo.SlotHasSecondary

**Versions:** all flavors `[FRETM]`

```lua
hasSecondary = C_TransmogOutfitInfo.SlotHasSecondary(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |

| Return | Type | Notes |
|---|---|---|
| `hasSecondary` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogOutfitInfo.TransmogEventActive

**Versions:** all flavors `[FRETM]`

```lua
transmogEventActive = C_TransmogOutfitInfo.TransmogEventActive()
```

| Return | Type | Notes |
|---|---|---|
| `transmogEventActive` | `bool` |  |

### C_TransmogOutfitInfo.UpdatePendingSituation

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogOutfitInfo.UpdatePendingSituation(option, value)
```

| Argument | Type | Notes |
|---|---|---|
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |
| `value` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [TRANSMOG_DISPLAYED_OUTFIT_CHANGED](#transmog_displayed_outfit_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_OUTFITS_CHANGED](#transmog_outfits_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_CHANGED](#viewed_transmog_outfit_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED](#viewed_transmog_outfit_secondary_slots_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED](#viewed_transmog_outfit_situations_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED](#viewed_transmog_outfit_slot_option_changed) | ✓ | ✓ | · | · | · |
| [VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH](#viewed_transmog_outfit_slot_refresh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS](#viewed_transmog_outfit_slot_save_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEWED_TRANSMOG_OUTFIT_SLOT_WEAPON_OPTION_CHANGED](#viewed_transmog_outfit_slot_weapon_option_changed) | · | · | ✓ | ✓ | ✓ |

### TRANSMOG_DISPLAYED_OUTFIT_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOG_OUTFITS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newOutfitID` | `number?` |  |

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_SECONDARY_SLOTS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_SITUATIONS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_SLOT_OPTION_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_SLOT_REFRESH

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### VIEWED_TRANSMOG_OUTFIT_SLOT_SAVE_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `type` | [`TransmogType`](TransmogShared.md#transmogtype) |  |
| `option` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `SynchronousEvent`

### VIEWED_TRANSMOG_OUTFIT_SLOT_WEAPON_OPTION_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `weaponOption` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### TransmogOutfitCollectionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` |  |
| `canHaveIllusions` | `bool` |  |

### TransmogOutfitEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |
| `name` | `string` |  |
| `situationCategories` | `cstring[]` |  |
| `icon` | `fileID` |  |
| `isEventOutfit` | `bool` |  |
| `isDisabled` | `bool` |  |
| `playerFacingOutfitIndex` | `number` |  |

### TransmogOutfitLinkedSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `primarySlotInfo` | [`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo) |  |
| `secondarySlotInfo` | [`TransmogOutfitSlotInfo`](#transmogoutfitslotinfo) |  |

### TransmogOutfitOptionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `name` | `cstring` |  |
| `enabled` | `bool` |  |

### TransmogOutfitOptionSheatheCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `sheatheCategory` | [`TransmogOutfitSlotOptionSheatheCategory`](TransmogOutfitConstants.md#transmogoutfitslotoptionsheathecategory) |  |
| `categoryName` | `cstring` |  |

### TransmogOutfitSlotGroup

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `position` | [`TransmogOutfitSlotPosition`](TransmogOutfitConstants.md#transmogoutfitslotposition) |  |
| `appearanceSlotInfo` | [`TransmogOutfitSlotInfo[]`](#transmogoutfitslotinfo) |  |
| `illusionSlotInfo` | [`TransmogOutfitSlotInfo[]`](#transmogoutfitslotinfo) |  |

### TransmogOutfitSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `slot` | [`TransmogOutfitSlot`](TransmogOutfitConstants.md#transmogoutfitslot) |  |
| `type` | [`TransmogType`](TransmogShared.md#transmogtype) |  |
| `collectionType` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |
| `slotName` | `cstring` |  |
| `isSecondary` | `bool` |  |

### TransmogOutfitWeaponCollectionInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` |  |
| `canHaveIllusions` | `bool` |  |

### TransmogOutfitWeaponOptionInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `weaponOption` | [`TransmogOutfitSlotOption`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |
| `name` | `cstring` |  |
| `enabled` | `bool` |  |

### TransmogSituationCategory

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `triggerID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `isRadioButton` | `bool` |  |
| `groupData` | [`TransmogSituationGroup[]`](#transmogsituationgroup) |  |

### TransmogSituationGroup

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `secondaryID` | `number` |  |
| `optionData` | [`TransmogSituationOptionData[]`](#transmogsituationoptiondata) |  |

### TransmogSituationOption

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `situationID` | `number` |  |
| `specID` | `number` |  |
| `loadoutID` | `number` |  |
| `equipmentSetID` | `number` |  |

### TransmogSituationOptionData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `value` | `bool` |  |
| `option` | [`TransmogSituationOption`](#transmogsituationoption) |  |

### ViewedTransmogOutfitSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `transmogID` | `number` |  |
| `displayType` | [`TransmogOutfitDisplayType`](TransmogOutfitConstants.md#transmogoutfitdisplaytype) |  |
| `isTransmogrified` | `bool` |  |
| `hasPending` | `bool` |  |
| `isPendingCollected` | `bool` |  |
| `canTransmogrify` | `bool` |  |
| `warning` | [`TransmogOutfitSlotWarning`](TransmogOutfitConstants.md#transmogoutfitslotwarning) |  |
| `warningText` | `cstring` |  |
| `error` | [`TransmogOutfitSlotError`](TransmogOutfitConstants.md#transmogoutfitsloterror) |  |
| `errorText` | `cstring` |  |
| `texture` | `fileID?` |  |
| `sheatheCategory` | [`TransmogOutfitSlotOptionSheatheCategory`](TransmogOutfitConstants.md#transmogoutfitslotoptionsheathecategory) |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `transmogID` | `number` |  |
| `displayType` | [`TransmogOutfitDisplayType`](TransmogOutfitConstants.md#transmogoutfitdisplaytype) |  |
| `isAppearanceOverridden` | `bool` |  |
| `isTransmogrified` | `bool` |  |
| `hasPending` | `bool` |  |
| `isPendingCollected` | `bool` |  |
| `canTransmogrify` | `bool` |  |
| `warning` | [`TransmogOutfitSlotWarning`](TransmogOutfitConstants.md#transmogoutfitslotwarning) |  |
| `warningText` | `cstring` |  |
| `error` | [`TransmogOutfitSlotError`](TransmogOutfitConstants.md#transmogoutfitsloterror) |  |
| `errorText` | `cstring` |  |
| `texture` | `fileID?` |  |
| `sheatheCategory` | [`TransmogOutfitSlotOptionSheatheCategory`](TransmogOutfitConstants.md#transmogoutfitslotoptionsheathecategory) |  |
