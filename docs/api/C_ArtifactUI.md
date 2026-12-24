# C_ArtifactUI

- **Present in:** Forever, Retail
- **Namespace:** `C_ArtifactUI` (functions are called as `C_ArtifactUI.Name(...)`)
- **Blizzard system name(s):** ArtifactUI
- **Source file(s):** `ArtifactUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddPower](#c_artifactuiaddpower) | ✓ | ✓ | · | · | · |
| [ApplyCursorRelicToSlot](#c_artifactuiapplycursorrelictoslot) | ✓ | ✓ | · | · | · |
| [CanApplyArtifactRelic](#c_artifactuicanapplyartifactrelic) | ✓ | ✓ | · | · | · |
| [CanApplyCursorRelicToSlot](#c_artifactuicanapplycursorrelictoslot) | ✓ | ✓ | · | · | · |
| [CanApplyRelicItemIDToEquippedArtifactSlot](#c_artifactuicanapplyrelicitemidtoequippedartifactslot) | ✓ | ✓ | · | · | · |
| [CanApplyRelicItemIDToSlot](#c_artifactuicanapplyrelicitemidtoslot) | ✓ | ✓ | · | · | · |
| [CheckRespecNPC](#c_artifactuicheckrespecnpc) | ✓ | ✓ | · | · | · |
| [Clear](#c_artifactuiclear) | ✓ | ✓ | · | · | · |
| [ClearForgeCamera](#c_artifactuiclearforgecamera) | ✓ | ✓ | · | · | · |
| [ConfirmRespec](#c_artifactuiconfirmrespec) | ✓ | ✓ | · | · | · |
| [DoesEquippedArtifactHaveAnyRelicsSlotted](#c_artifactuidoesequippedartifacthaveanyrelicsslotted) | ✓ | ✓ | · | · | · |
| [GetAppearanceInfo](#c_artifactuigetappearanceinfo) | ✓ | ✓ | · | · | · |
| [GetAppearanceInfoByID](#c_artifactuigetappearanceinfobyid) | ✓ | ✓ | · | · | · |
| [GetAppearanceSetInfo](#c_artifactuigetappearancesetinfo) | ✓ | ✓ | · | · | · |
| [GetArtifactArtInfo](#c_artifactuigetartifactartinfo) | ✓ | ✓ | · | · | · |
| [GetArtifactInfo](#c_artifactuigetartifactinfo) | ✓ | ✓ | · | · | · |
| [GetArtifactItemID](#c_artifactuigetartifactitemid) | ✓ | ✓ | · | · | · |
| [GetArtifactTier](#c_artifactuigetartifacttier) | ✓ | ✓ | · | · | · |
| [GetArtifactXPRewardTargetInfo](#c_artifactuigetartifactxprewardtargetinfo) | ✓ | ✓ | · | · | · |
| [GetCostForPointAtRank](#c_artifactuigetcostforpointatrank) | ✓ | ✓ | · | · | · |
| [GetEquippedArtifactArtInfo](#c_artifactuigetequippedartifactartinfo) | ✓ | ✓ | · | · | · |
| [GetEquippedArtifactInfo](#c_artifactuigetequippedartifactinfo) | ✓ | ✓ | · | · | · |
| [GetEquippedArtifactItemID](#c_artifactuigetequippedartifactitemid) | ✓ | ✓ | · | · | · |
| [GetEquippedArtifactNumRelicSlots](#c_artifactuigetequippedartifactnumrelicslots) | ✓ | ✓ | · | · | · |
| [GetEquippedArtifactRelicInfo](#c_artifactuigetequippedartifactrelicinfo) | ✓ | ✓ | · | · | · |
| [GetEquippedRelicLockedReason](#c_artifactuigetequippedreliclockedreason) | ✓ | ✓ | · | · | · |
| [GetForgeRotation](#c_artifactuigetforgerotation) | ✓ | ✓ | · | · | · |
| [GetItemLevelIncreaseProvidedByRelic](#c_artifactuigetitemlevelincreaseprovidedbyrelic) | ✓ | ✓ | · | · | · |
| [GetMetaPowerInfo](#c_artifactuigetmetapowerinfo) | ✓ | ✓ | · | · | · |
| [GetNumAppearanceSets](#c_artifactuigetnumappearancesets) | ✓ | ✓ | · | · | · |
| [GetNumObtainedArtifacts](#c_artifactuigetnumobtainedartifacts) | ✓ | ✓ | · | · | · |
| [GetNumRelicSlots](#c_artifactuigetnumrelicslots) | ✓ | ✓ | · | · | · |
| [GetPointsRemaining](#c_artifactuigetpointsremaining) | ✓ | ✓ | · | · | · |
| [GetPowerHyperlink](#c_artifactuigetpowerhyperlink) | ✓ | ✓ | · | · | · |
| [GetPowerInfo](#c_artifactuigetpowerinfo) | ✓ | ✓ | · | · | · |
| [GetPowerLinks](#c_artifactuigetpowerlinks) | ✓ | ✓ | · | · | · |
| [GetPowers](#c_artifactuigetpowers) | ✓ | ✓ | · | · | · |
| [GetPowersAffectedByRelic](#c_artifactuigetpowersaffectedbyrelic) | ✓ | ✓ | · | · | · |
| [GetPowersAffectedByRelicItemLink](#c_artifactuigetpowersaffectedbyrelicitemlink) | ✓ | ✓ | · | · | · |
| [GetPreviewAppearance](#c_artifactuigetpreviewappearance) | ✓ | ✓ | · | · | · |
| [GetRelicInfo](#c_artifactuigetrelicinfo) | ✓ | ✓ | · | · | · |
| [GetRelicInfoByItemID](#c_artifactuigetrelicinfobyitemid) | ✓ | ✓ | · | · | · |
| [GetRelicLockedReason](#c_artifactuigetreliclockedreason) | ✓ | ✓ | · | · | · |
| [GetRelicSlotType](#c_artifactuigetrelicslottype) | ✓ | ✓ | · | · | · |
| [GetRespecArtifactArtInfo](#c_artifactuigetrespecartifactartinfo) | ✓ | ✓ | · | · | · |
| [GetRespecArtifactInfo](#c_artifactuigetrespecartifactinfo) | ✓ | ✓ | · | · | · |
| [GetRespecCost](#c_artifactuigetrespeccost) | ✓ | ✓ | · | · | · |
| [GetTotalPowerCost](#c_artifactuigettotalpowercost) | ✓ | ✓ | · | · | · |
| [GetTotalPurchasedRanks](#c_artifactuigettotalpurchasedranks) | ✓ | ✓ | · | · | · |
| [IsArtifactDisabled](#c_artifactuiisartifactdisabled) | ✓ | ✓ | · | · | · |
| [IsArtifactItem](#c_artifactuiisartifactitem) | ✓ | ✓ | · | · | · |
| [IsAtForge](#c_artifactuiisatforge) | ✓ | ✓ | · | · | · |
| [IsEquippedArtifactDisabled](#c_artifactuiisequippedartifactdisabled) | ✓ | ✓ | · | · | · |
| [IsEquippedArtifactMaxed](#c_artifactuiisequippedartifactmaxed) | ✓ | ✓ | · | · | · |
| [IsMaxedByRulesOrEffect](#c_artifactuiismaxedbyrulesoreffect) | ✓ | ✓ | · | · | · |
| [IsPowerKnown](#c_artifactuiispowerknown) | ✓ | ✓ | · | · | · |
| [IsViewedArtifactEquipped](#c_artifactuiisviewedartifactequipped) | ✓ | ✓ | · | · | · |
| [SetAppearance](#c_artifactuisetappearance) | ✓ | ✓ | · | · | · |
| [SetForgeCamera](#c_artifactuisetforgecamera) | ✓ | ✓ | · | · | · |
| [SetForgeRotation](#c_artifactuisetforgerotation) | ✓ | ✓ | · | · | · |
| [SetPreviewAppearance](#c_artifactuisetpreviewappearance) | ✓ | ✓ | · | · | · |
| [ShouldSuppressForgeRotation](#c_artifactuishouldsuppressforgerotation) | ✓ | ✓ | · | · | · |

### C_ArtifactUI.AddPower

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.ApplyCursorRelicToSlot(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.CanApplyArtifactRelic

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
canRespec = C_ArtifactUI.CheckRespecNPC()
```

| Return | Type | Notes |
|---|---|---|
| `canRespec` | `bool` |  |

### C_ArtifactUI.Clear

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.Clear()
```

### C_ArtifactUI.ClearForgeCamera

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.ClearForgeCamera()
```

### C_ArtifactUI.ConfirmRespec

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.ConfirmRespec()
```

### C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted

**Versions:** Forever, Retail `[FR---]`

```lua
hasAnyRelicsSlotted = C_ArtifactUI.DoesEquippedArtifactHaveAnyRelicsSlotted()
```

| Return | Type | Notes |
|---|---|---|
| `hasAnyRelicsSlotted` | `bool` |  |

### C_ArtifactUI.GetAppearanceInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
artifactArtInfo = C_ArtifactUI.GetArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
itemID = C_ArtifactUI.GetArtifactItemID()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetArtifactTier

**Versions:** Forever, Retail `[FR---]`

```lua
tier = C_ArtifactUI.GetArtifactTier()
```

| Return | Type | Notes |
|---|---|---|
| `tier` | `ArtifactTiers?` |  |

### C_ArtifactUI.GetArtifactXPRewardTargetInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
artifactArtInfo = C_ArtifactUI.GetEquippedArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
itemID = C_ArtifactUI.GetEquippedArtifactItemID()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetEquippedArtifactNumRelicSlots

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
forgeRotationX, forgeRotationY, forgeRotationZ = C_ArtifactUI.GetForgeRotation()
```

| Return | Type | Notes |
|---|---|---|
| `forgeRotationX` | `number` |  |
| `forgeRotationY` | `number` |  |
| `forgeRotationZ` | `number` |  |

### C_ArtifactUI.GetItemLevelIncreaseProvidedByRelic

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
spellID, powerCost, currentRank, ... = C_ArtifactUI.GetMetaPowerInfo()
```

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` | stride 1 |
| `powerCost` | `number` | stride 2 |
| `currentRank` | `number` | stride 3 |

### C_ArtifactUI.GetNumAppearanceSets

**Versions:** Forever, Retail `[FR---]`

```lua
numAppearanceSets = C_ArtifactUI.GetNumAppearanceSets()
```

| Return | Type | Notes |
|---|---|---|
| `numAppearanceSets` | `number` |  |

### C_ArtifactUI.GetNumObtainedArtifacts

**Versions:** Forever, Retail `[FR---]`

```lua
numObtainedArtifacts = C_ArtifactUI.GetNumObtainedArtifacts()
```

| Return | Type | Notes |
|---|---|---|
| `numObtainedArtifacts` | `number` |  |

### C_ArtifactUI.GetNumRelicSlots

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
pointsRemaining = C_ArtifactUI.GetPointsRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `pointsRemaining` | `number` |  |

### C_ArtifactUI.GetPowerHyperlink

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
powerID = C_ArtifactUI.GetPowers()
```

| Return | Type | Notes |
|---|---|---|
| `powerID` | `number[]` |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetPowersAffectedByRelic

**Versions:** Forever, Retail `[FR---]`

```lua
powerIDs, ... = C_ArtifactUI.GetPowersAffectedByRelic(relicSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `relicSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPowersAffectedByRelicItemLink

**Versions:** Forever, Retail `[FR---]`

```lua
powerIDs, ... = C_ArtifactUI.GetPowersAffectedByRelicItemLink(relicItemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `relicItemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `powerIDs` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.GetPreviewAppearance

**Versions:** Forever, Retail `[FR---]`

```lua
artifactAppearanceID = C_ArtifactUI.GetPreviewAppearance()
```

| Return | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number?` |  |

### C_ArtifactUI.GetRelicInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
artifactArtInfo = C_ArtifactUI.GetRespecArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`ArtifactArtInfo`](#artifactartinfo) |  |

Flags: `MayReturnNothing`

### C_ArtifactUI.GetRespecArtifactInfo

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
cost = C_ArtifactUI.GetRespecCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_ArtifactUI.GetTotalPowerCost

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
totalPurchasedRanks = C_ArtifactUI.GetTotalPurchasedRanks()
```

| Return | Type | Notes |
|---|---|---|
| `totalPurchasedRanks` | `number` |  |

### C_ArtifactUI.IsArtifactDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
artifactDisabled = C_ArtifactUI.IsArtifactDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsArtifactItem

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
isAtForge = C_ArtifactUI.IsAtForge()
```

| Return | Type | Notes |
|---|---|---|
| `isAtForge` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
artifactDisabled = C_ArtifactUI.IsEquippedArtifactDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `artifactDisabled` | `bool` |  |

### C_ArtifactUI.IsEquippedArtifactMaxed

**Versions:** Forever, Retail `[FR---]`

```lua
artifactMaxed = C_ArtifactUI.IsEquippedArtifactMaxed()
```

| Return | Type | Notes |
|---|---|---|
| `artifactMaxed` | `bool` |  |

### C_ArtifactUI.IsMaxedByRulesOrEffect

**Versions:** Forever, Retail `[FR---]`

```lua
isEffectivelyMaxed = C_ArtifactUI.IsMaxedByRulesOrEffect()
```

| Return | Type | Notes |
|---|---|---|
| `isEffectivelyMaxed` | `bool` |  |

### C_ArtifactUI.IsPowerKnown

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
isViewedArtifactEquipped = C_ArtifactUI.IsViewedArtifactEquipped()
```

| Return | Type | Notes |
|---|---|---|
| `isViewedArtifactEquipped` | `bool` |  |

### C_ArtifactUI.SetAppearance

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.SetAppearance(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.SetForgeCamera

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.SetForgeCamera()
```

### C_ArtifactUI.SetForgeRotation

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
C_ArtifactUI.SetPreviewAppearance(artifactAppearanceID)
```

> Call without an argument to clear the preview.

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ArtifactUI.ShouldSuppressForgeRotation

**Versions:** Forever, Retail `[FR---]`

```lua
shouldSuppressForgeRotation = C_ArtifactUI.ShouldSuppressForgeRotation()
```

| Return | Type | Notes |
|---|---|---|
| `shouldSuppressForgeRotation` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ARTIFACT_CLOSE](#artifact_close) | ✓ | ✓ | · | · | · |
| [ARTIFACT_ENDGAME_REFUND](#artifact_endgame_refund) | ✓ | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_CLOSE](#artifact_relic_forge_close) | ✓ | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED](#artifact_relic_forge_preview_relic_changed) | ✓ | ✓ | · | · | · |
| [ARTIFACT_RELIC_FORGE_UPDATE](#artifact_relic_forge_update) | ✓ | ✓ | · | · | · |
| [ARTIFACT_RELIC_INFO_RECEIVED](#artifact_relic_info_received) | ✓ | ✓ | · | · | · |
| [ARTIFACT_RESPEC_PROMPT](#artifact_respec_prompt) | ✓ | ✓ | · | · | · |
| [ARTIFACT_TIER_CHANGED](#artifact_tier_changed) | ✓ | ✓ | · | · | · |
| [ARTIFACT_UPDATE](#artifact_update) | ✓ | ✓ | · | · | · |
| [ARTIFACT_XP_UPDATE](#artifact_xp_update) | ✓ | ✓ | · | · | · |

### ARTIFACT_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_ENDGAME_REFUND

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `numRefundedPowers` | `number` |  |
| `refundedTier` | `ArtifactTiers` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_FORGE_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RELIC_INFO_RECEIVED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_RESPEC_PROMPT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_TIER_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newTier` | `luaIndex` |  |
| `bagOrSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ARTIFACT_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `newItem` | `bool` |  |

Flags: `SynchronousEvent`

### ARTIFACT_XP_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ArtifactAppearanceInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `artifactAppearanceSetID` | `number` |  |
| `appearanceSetName` | `string` |  |
| `appearanceSetDescription` | `string` |  |
| `numAppearances` | `number` |  |

### ArtifactArtInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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

*Structure* · **Versions:** Forever, Retail `[FR---]`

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

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `powerCost` | `number` |  |
| `currentRank` | `number` |  |

### ArtifactPowerInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `slotTypeName` | `cstring` | Matches the socket identifiers used in the socketing system. |
| `link` | `string` |  |
