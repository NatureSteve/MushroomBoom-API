# C_ArtifactUI

- **Present in:** Retail
- **Namespace:** `C_ArtifactUI` (functions are called as `C_ArtifactUI.Name(...)`)
- **Blizzard system name(s):** ArtifactUI
- **Source file(s):** `ArtifactUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AddPower](#c_artifactuiaddpower) | ✓ | · | · | · |
| [ApplyCursorRelicToSlot](#c_artifactuiapplycursorrelictoslot) | ✓ | · | · | · |
| [CanApplyArtifactRelic](#c_artifactuicanapplyartifactrelic) | ✓ | · | · | · |
| [CanApplyCursorRelicToSlot](#c_artifactuicanapplycursorrelictoslot) | ✓ | · | · | · |
| [CanApplyRelicItemIDToEquippedArtifactSlot](#c_artifactuicanapplyrelicitemidtoequippedartifactslot) | ✓ | · | · | · |
| [CanApplyRelicItemIDToSlot](#c_artifactuicanapplyrelicitemidtoslot) | ✓ | · | · | · |
| [CheckRespecNPC](#c_artifactuicheckrespecnpc) | ✓ | · | · | · |
| [Clear](#c_artifactuiclear) | ✓ | · | · | · |
| [ClearForgeCamera](#c_artifactuiclearforgecamera) | ✓ | · | · | · |
| [ConfirmRespec](#c_artifactuiconfirmrespec) | ✓ | · | · | · |
| [DoesEquippedArtifactHaveAnyRelicsSlotted](#c_artifactuidoesequippedartifacthaveanyrelicsslotted) | ✓ | · | · | · |
| [GetAppearanceInfo](#c_artifactuigetappearanceinfo) | ✓ | · | · | · |
| [GetAppearanceInfoByID](#c_artifactuigetappearanceinfobyid) | ✓ | · | · | · |
| [GetAppearanceSetInfo](#c_artifactuigetappearancesetinfo) | ✓ | · | · | · |
| [GetArtifactArtInfo](#c_artifactuigetartifactartinfo) | ✓ | · | · | · |
| [GetArtifactInfo](#c_artifactuigetartifactinfo) | ✓ | · | · | · |
| [GetArtifactItemID](#c_artifactuigetartifactitemid) | ✓ | · | · | · |
| [GetArtifactTier](#c_artifactuigetartifacttier) | ✓ | · | · | · |
| [GetArtifactXPRewardTargetInfo](#c_artifactuigetartifactxprewardtargetinfo) | ✓ | · | · | · |
| [GetCostForPointAtRank](#c_artifactuigetcostforpointatrank) | ✓ | · | · | · |
| [GetEquippedArtifactArtInfo](#c_artifactuigetequippedartifactartinfo) | ✓ | · | · | · |
| [GetEquippedArtifactInfo](#c_artifactuigetequippedartifactinfo) | ✓ | · | · | · |
| [GetEquippedArtifactItemID](#c_artifactuigetequippedartifactitemid) | ✓ | · | · | · |
| [GetEquippedArtifactNumRelicSlots](#c_artifactuigetequippedartifactnumrelicslots) | ✓ | · | · | · |
| [GetEquippedArtifactRelicInfo](#c_artifactuigetequippedartifactrelicinfo) | ✓ | · | · | · |
| [GetEquippedRelicLockedReason](#c_artifactuigetequippedreliclockedreason) | ✓ | · | · | · |
| [GetForgeRotation](#c_artifactuigetforgerotation) | ✓ | · | · | · |
| [GetItemLevelIncreaseProvidedByRelic](#c_artifactuigetitemlevelincreaseprovidedbyrelic) | ✓ | · | · | · |
| [GetMetaPowerInfo](#c_artifactuigetmetapowerinfo) | ✓ | · | · | · |
| [GetNumAppearanceSets](#c_artifactuigetnumappearancesets) | ✓ | · | · | · |
| [GetNumObtainedArtifacts](#c_artifactuigetnumobtainedartifacts) | ✓ | · | · | · |
| [GetNumRelicSlots](#c_artifactuigetnumrelicslots) | ✓ | · | · | · |
| [GetPointsRemaining](#c_artifactuigetpointsremaining) | ✓ | · | · | · |
| [GetPowerHyperlink](#c_artifactuigetpowerhyperlink) | ✓ | · | · | · |
| [GetPowerInfo](#c_artifactuigetpowerinfo) | ✓ | · | · | · |
| [GetPowerLinks](#c_artifactuigetpowerlinks) | ✓ | · | · | · |
| [GetPowers](#c_artifactuigetpowers) | ✓ | · | · | · |
| [GetPowersAffectedByRelic](#c_artifactuigetpowersaffectedbyrelic) | ✓ | · | · | · |
| [GetPowersAffectedByRelicItemLink](#c_artifactuigetpowersaffectedbyrelicitemlink) | ✓ | · | · | · |
| [GetPreviewAppearance](#c_artifactuigetpreviewappearance) | ✓ | · | · | · |
| [GetRelicInfo](#c_artifactuigetrelicinfo) | ✓ | · | · | · |
| [GetRelicInfoByItemID](#c_artifactuigetrelicinfobyitemid) | ✓ | · | · | · |
| [GetRelicLockedReason](#c_artifactuigetreliclockedreason) | ✓ | · | · | · |
| [GetRelicSlotType](#c_artifactuigetrelicslottype) | ✓ | · | · | · |
| [GetRespecArtifactArtInfo](#c_artifactuigetrespecartifactartinfo) | ✓ | · | · | · |
| [GetRespecArtifactInfo](#c_artifactuigetrespecartifactinfo) | ✓ | · | · | · |
| [GetRespecCost](#c_artifactuigetrespeccost) | ✓ | · | · | · |
| [GetTotalPowerCost](#c_artifactuigettotalpowercost) | ✓ | · | · | · |
| [GetTotalPurchasedRanks](#c_artifactuigettotalpurchasedranks) | ✓ | · | · | · |
| [IsArtifactDisabled](#c_artifactuiisartifactdisabled) | ✓ | · | · | · |
| [IsArtifactItem](#c_artifactuiisartifactitem) | ✓ | · | · | · |
| [IsAtForge](#c_artifactuiisatforge) | ✓ | · | · | · |
| [IsEquippedArtifactDisabled](#c_artifactuiisequippedartifactdisabled) | ✓ | · | · | · |
| [IsEquippedArtifactMaxed](#c_artifactuiisequippedartifactmaxed) | ✓ | · | · | · |
| [IsMaxedByRulesOrEffect](#c_artifactuiismaxedbyrulesoreffect) | ✓ | · | · | · |
| [IsPowerKnown](#c_artifactuiispowerknown) | ✓ | · | · | · |
| [IsViewedArtifactEquipped](#c_artifactuiisviewedartifactequipped) | ✓ | · | · | · |
| [SetAppearance](#c_artifactuisetappearance) | ✓ | · | · | · |
| [SetForgeCamera](#c_artifactuisetforgecamera) | ✓ | · | · | · |
| [SetForgeRotation](#c_artifactuisetforgerotation) | ✓ | · | · | · |
| [SetPreviewAppearance](#c_artifactuisetpreviewappearance) | ✓ | · | · | · |
| [ShouldSuppressForgeRotation](#c_artifactuishouldsuppressforgerotation) | ✓ | · | · | · |

### C_ArtifactUI.AddPower

**Versions:** Retail `[R---]`

```lua
success = C_ArtifactUI.AddPower(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.ApplyCursorRelicToSlot

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.ApplyCursorRelicToSlot(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyArtifactRelic

**Versions:** Retail `[R---]`

```lua
canApply = C_ArtifactUI.CanApplyArtifactRelic(relicItemID, onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `onlyUnlocked` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyCursorRelicToSlot

**Versions:** Retail `[R---]`

```lua
canApply = C_ArtifactUI.CanApplyCursorRelicToSlot(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot

**Versions:** Retail `[R---]`

```lua
canApply = C_ArtifactUI.CanApplyRelicItemIDToEquippedArtifactSlot(relicItemID, relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyRelicItemIDToSlot

**Versions:** Retail `[R---]`

```lua
canApply = C_ArtifactUI.CanApplyRelicItemIDToSlot(relicItemID, relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemID` | `number` |  |
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canApply` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CheckRespecNPC

**Versions:** Retail `[R---]`

```lua
canRespec = C_ArtifactUI.CheckRespecNPC()
```

| Return | Type | Notes |
|---|---|---|
| `canRespec` | `bool` |  |

### C_ArtifactUI.Clear

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.Clear()
```

### C_ArtifactUI.ClearForgeCamera

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.ClearForgeCamera()
```

### C_ArtifactUI.ConfirmRespec

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.ConfirmRespec()
```

### C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted

**Versions:** Retail `[R---]`

```lua
hasAnyRelicsSlotted = C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted()
```

| Return | Type | Notes |
|---|---|---|
| `hasAnyRelicsSlotted` | `bool` |  |

### C_ArtifactUI.GetAppearanceInfo

**Versions:** Retail `[R---]`

```lua
artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription, uiCameraID, altHandCameraID, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable = C_ArtifactUI.GetAppearanceInfo(appearanceSetIndex, appearanceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceSetIndex` | `number` |  |
| `appearanceIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string?` |  |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number?` |  |
| `swatchColorR` | `number` |  |
| `swatchColorG` | `number` |  |
| `swatchColorB` | `number` |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetAppearanceInfoByID

**Versions:** Retail `[R---]`

```lua
artifactAppearanceSetID, artifactAppearanceID, appearanceName, displayIndex, unlocked, failureDescription, uiCameraID, altHandCameraID, swatchColorR, swatchColorG, swatchColorB, modelOpacity, modelSaturation, obtainable = C_ArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string?` |  |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number?` |  |
| `swatchColorR` | `number` |  |
| `swatchColorG` | `number` |  |
| `swatchColorB` | `number` |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetAppearanceSetInfo

**Versions:** Retail `[R---]`

```lua
artifactAppearanceSetID, appearanceSetName, appearanceSetDescription, numAppearances = C_ArtifactUI.GetAppearanceSetInfo(appearanceSetIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceSetIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `appearanceSetName` | `string` |  |
| `appearanceSetDescription` | `string` |  |
| `numAppearances` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetArtifactArtInfo

**Versions:** Retail `[R---]`

```lua
artifactArtInfo = C_ArtifactUI.GetArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactInfo

**Versions:** Retail `[R---]`

```lua
itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier = C_ArtifactUI.GetArtifactInfo()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactItemID

**Versions:** Retail `[R---]`

```lua
itemID = C_ArtifactUI.GetArtifactItemID()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactTier

**Versions:** Retail `[R---]`

```lua
tier = C_ArtifactUI.GetArtifactTier()
```

| Return | Type | Notes |
|---|---|---|
| `tier` | `ArtifactTiers?` |  |

### C_ArtifactUI.GetArtifactXPRewardTargetInfo

**Versions:** Retail `[R---]`

```lua
name, icon = C_ArtifactUI.GetArtifactXPRewardTargetInfo(artifactCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactCategoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetCostForPointAtRank

**Versions:** Retail `[R---]`

```lua
cost = C_ArtifactUI.GetCostForPointAtRank(rank, tier)
```

| Argument | Type | Notes |
|---|---|---|
| `rank` | `number` |  |
| `tier` | `ArtifactTiers` |  |

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedArtifactArtInfo

**Versions:** Retail `[R---]`

```lua
artifactArtInfo = C_ArtifactUI.GetEquippedArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactInfo

**Versions:** Retail `[R---]`

```lua
itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier = C_ArtifactUI.GetEquippedArtifactInfo()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactItemID

**Versions:** Retail `[R---]`

```lua
itemID = C_ArtifactUI.GetEquippedArtifactItemID()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactNumRelicSlots

**Versions:** Retail `[R---]`

```lua
numRelicSlots = C_ArtifactUI.GetEquippedArtifactNumRelicSlots(onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `onlyUnlocked` | `bool` | default `False`; If true then only the relic slots that are unlocked will be considered. |

| Return | Type | Notes |
|---|---|---|
| `numRelicSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedArtifactRelicInfo

**Versions:** Retail `[R---]`

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetEquippedArtifactRelicInfo(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetEquippedRelicLockedReason

**Versions:** Retail `[R---]`

```lua
lockedReason = C_ArtifactUI.GetEquippedRelicLockedReason(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `lockedReason` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetForgeRotation

**Versions:** Retail `[R---]`

```lua
forgeRotationX, forgeRotationY, forgeRotationZ = C_ArtifactUI.GetForgeRotation()
```

| Return | Type | Notes |
|---|---|---|
| `forgeRotationX` | `number` |  |
| `forgeRotationY` | `number` |  |
| `forgeRotationZ` | `number` |  |

### C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic

**Versions:** Retail `[R---]`

```lua
itemIevelIncrease = C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic(itemLinkOrID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrID` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemIevelIncrease` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetMetaPowerInfo

**Versions:** Retail `[R---]`

```lua
spellID, powerCost, currentRank = C_ArtifactUI.GetMetaPowerInfo()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` | stride 1 |
| `powerCost` | `number` | stride 2 |
| `currentRank` | `number` | stride 3 |

### C_ArtifactUI.GetNumAppearanceSets

**Versions:** Retail `[R---]`

```lua
numAppearanceSets = C_ArtifactUI.GetNumAppearanceSets()
```

| Return | Type | Notes |
|---|---|---|
| `numAppearanceSets` | `number` |  |

### C_ArtifactUI.GetNumObtainedArtifacts

**Versions:** Retail `[R---]`

```lua
numObtainedArtifacts = C_ArtifactUI.GetNumObtainedArtifacts()
```

| Return | Type | Notes |
|---|---|---|
| `numObtainedArtifacts` | `number` |  |

### C_ArtifactUI.GetNumRelicSlots

**Versions:** Retail `[R---]`

```lua
numRelicSlots = C_ArtifactUI.GetNumRelicSlots(onlyUnlocked)
```

| Argument | Type | Notes |
|---|---|---|
| `onlyUnlocked` | `bool` | default `False`; If true then only the relic slots that are unlocked will be considered. |

| Return | Type | Notes |
|---|---|---|
| `numRelicSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPointsRemaining

**Versions:** Retail `[R---]`

```lua
pointsRemaining = C_ArtifactUI.GetPointsRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `pointsRemaining` | `number` |  |

### C_ArtifactUI.GetPowerHyperlink

**Versions:** Retail `[R---]`

```lua
link = C_ArtifactUI.GetPowerHyperlink(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowerInfo

**Versions:** Retail `[R---]`

```lua
powerInfo = C_ArtifactUI.GetPowerInfo(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `powerInfo` | [`ArtifactPowerInfo`](#artifactpowerinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowerLinks

**Versions:** Retail `[R---]`

```lua
linkingPowerID = C_ArtifactUI.GetPowerLinks(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `linkingPowerID` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowers

**Versions:** Retail `[R---]`

```lua
powerID = C_ArtifactUI.GetPowers()
```

| Return | Type | Notes |
|---|---|---|
| `powerID` | `number[]` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetPowersAffectedByRelic

**Versions:** Retail `[R---]`

```lua
powerIDs = C_ArtifactUI.GetPowersAffectedByRelic(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowersAffectedByRelicItemLink

**Versions:** Retail `[R---]`

```lua
powerIDs = C_ArtifactUI.GetPowersAffectedByRelicItemLink(relicItemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPreviewAppearance

**Versions:** Retail `[R---]`

```lua
artifactAppearanceID = C_ArtifactUI.GetPreviewAppearance()
```

| Return | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number?` |  |

### C_ArtifactUI.GetRelicInfo

**Versions:** Retail `[R---]`

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetRelicInfo(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicInfoByItemID

**Versions:** Retail `[R---]`

```lua
name, icon, slotTypeName, link = C_ArtifactUI.GetRelicInfoByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicLockedReason

**Versions:** Retail `[R---]`

```lua
lockedReason = C_ArtifactUI.GetRelicLockedReason(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `lockedReason` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRelicSlotType

**Versions:** Retail `[R---]`

```lua
slotTypeName = C_ArtifactUI.GetRelicSlotType(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `slotTypeName` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetRespecArtifactArtInfo

**Versions:** Retail `[R---]`

```lua
artifactArtInfo = C_ArtifactUI.GetRespecArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetRespecArtifactInfo

**Versions:** Retail `[R---]`

```lua
itemID, altItemID, name, icon, xp, pointsSpent, quality, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop, tier = C_ArtifactUI.GetRespecArtifactInfo()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetRespecCost

**Versions:** Retail `[R---]`

```lua
cost = C_ArtifactUI.GetRespecCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_ArtifactUI.GetTotalPowerCost

**Versions:** Retail `[R---]`

```lua
totalArtifactPowerCost = C_ArtifactUI.GetTotalPowerCost(startingTrait, numTraits, artifactTier)
```

| Argument | Type | Notes |
|---|---|---|
| `startingTrait` | `luaIndex` |  |
| `numTraits` | `number` |  |
| `artifactTier` | `ArtifactTiers` |  |

| Return | Type | Notes |
|---|---|---|
| `totalArtifactPowerCost` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetTotalPurchasedRanks

**Versions:** Retail `[R---]`

```lua
totalPurchasedRanks = C_ArtifactUI.GetTotalPurchasedRanks()
```

| Return | Type | Notes |
|---|---|---|
| `totalPurchasedRanks` | `number` |  |

### C_ArtifactUI.IsArtifactDisabled

**Versions:** Retail `[R---]`

```lua
artifactDisabled = C_ArtifactUI.IsArtifactDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsArtifactItem

**Versions:** Retail `[R---]`

```lua
isArtifact = C_ArtifactUI.IsArtifactItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isArtifact` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.IsAtForge

**Versions:** Retail `[R---]`

```lua
isAtForge = C_ArtifactUI.IsAtForge()
```

| Return | Type | Notes |
|---|---|---|
| `isAtForge` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactDisabled

**Versions:** Retail `[R---]`

```lua
artifactDisabled = C_ArtifactUI.IsEquippedArtifactDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactMaxed

**Versions:** Retail `[R---]`

```lua
artifactMaxed = C_ArtifactUI.IsEquippedArtifactMaxed()
```

| Return | Type | Notes |
|---|---|---|
| `artifactMaxed` | `bool` |  |

### C_ArtifactUI.IsMaxedByRulesOrEffect

**Versions:** Retail `[R---]`

```lua
isEffectivelyMaxed = C_ArtifactUI.IsMaxedByRulesOrEffect()
```

| Return | Type | Notes |
|---|---|---|
| `isEffectivelyMaxed` | `bool` |  |

### C_ArtifactUI.IsPowerKnown

**Versions:** Retail `[R---]`

```lua
known = C_ArtifactUI.IsPowerKnown(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `known` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.IsViewedArtifactEquipped

**Versions:** Retail `[R---]`

```lua
isViewedArtifactEquipped = C_ArtifactUI.IsViewedArtifactEquipped()
```

| Return | Type | Notes |
|---|---|---|
| `isViewedArtifactEquipped` | `bool` |  |

### C_ArtifactUI.SetAppearance

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.SetAppearance(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.SetForgeCamera

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.SetForgeCamera()
```

### C_ArtifactUI.SetForgeRotation

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.SetForgeRotation(forgeRotationX, forgeRotationY, forgeRotationZ)
```

| Argument | Type | Notes |
|---|---|---|
| `forgeRotationX` | `number` |  |
| `forgeRotationY` | `number` |  |
| `forgeRotationZ` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.SetPreviewAppearance

**Versions:** Retail `[R---]`

```lua
C_ArtifactUI.SetPreviewAppearance(artifactAppearanceID)
```

> Call without an argument to clear the preview.

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.ShouldSuppressForgeRotation

**Versions:** Retail `[R---]`

```lua
shouldSuppressForgeRotation = C_ArtifactUI.ShouldSuppressForgeRotation()
```

| Return | Type | Notes |
|---|---|---|
| `shouldSuppressForgeRotation` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ARTIFACT_CLOSE](#artifact_close) | ✓ | · | · | · |
| [ARTIFACT_ENDGAME_REFUND](#artifact_endgame_refund) | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_CLOSE](#artifact_relic_forge_close) | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED](#artifact_relic_forge_preview_relic_changed) | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_UPDATE](#artifact_relic_forge_update) | ✓ | · | · | · |
| [ARTIFACT_RELIC_INFO_RECEIVED](#artifact_relic_info_received) | ✓ | · | · | · |
| [ARTIFACT_RESPEC_PROMPT](#artifact_respec_prompt) | ✓ | · | · | · |
| [ARTIFACT_TIER_CHANGED](#artifact_tier_changed) | ✓ | · | · | · |
| [ARTIFACT_UPDATE](#artifact_update) | ✓ | · | · | · |
| [ARTIFACT_XP_UPDATE](#artifact_xp_update) | ✓ | · | · | · |

### ARTIFACT_CLOSE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_ENDGAME_REFUND

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `numRefundedPowers` | `number` |  |
| `refundedTier` | `ArtifactTiers` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_CLOSE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_INFO_RECEIVED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RESPEC_PROMPT

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_TIER_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `newTier` | `luaIndex` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ARTIFACT_UPDATE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `newItem` | `bool` |  |

Flags: `SynchronousEvent`

### ARTIFACT_XP_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ArtifactAppearanceInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |
| `appearanceName` | `string` |  |
| `displayIndex` | `number` |  |
| `unlocked` | `bool` |  |
| `failureDescription` | `string?` |  |
| `uiCameraID` | `number` |  |
| `altHandCameraID` | `number?` |  |
| `swatchColor` | `colorRGB (ColorMixin)` |  |
| `modelOpacity` | `number` |  |
| `modelSaturation` | `number` |  |
| `obtainable` | `bool` |  |

### ArtifactAppearanceSetInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `appearanceSetName` | `string` |  |
| `appearanceSetDescription` | `string` |  |
| `numAppearances` | `number` |  |

### ArtifactArtInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `titleName` | `string` |  |
| `titleColor` | `colorRGB (ColorMixin)` |  |
| `barConnectedColor` | `colorRGB (ColorMixin)` |  |
| `barDisconnectedColor` | `colorRGB (ColorMixin)` |  |
| `uiModelSceneID` | `number` |  |
| `spellVisualKitID` | `number` |  |

### ArtifactInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `xp` | `number` |  |
| `pointsSpent` | `number` |  |
| `quality` | `number` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |
| `tier` | `ArtifactTiers` |  |

### ArtifactMetaPowerInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `powerCost` | `number` |  |
| `currentRank` | `number` |  |

### ArtifactPowerInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `cost` | `number` |  |
| `currentRank` | `number` |  |
| `maxRank` | `number` |  |
| `bonusRanks` | `number` |  |
| `numMaxRankBonusFromTier` | `number` |  |
| `prereqsMet` | `bool` |  |
| `isStart` | `bool` |  |
| `isGoldMedal` | `bool` |  |
| `isFinal` | `bool` |  |
| `tier` | `luaIndex` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `offset` | `vector2 (Vector2DMixin)?` |  |
| `linearIndex` | `luaIndex?` |  |

### ArtifactRelicInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |
