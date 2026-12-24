# C_Housing

- **Present in:** all flavors
- **Namespace:** `C_Housing` (functions are called as `C_Housing.Name(...)`)
- **Blizzard system name(s):** HousingUI
- **Source file(s):** `HousingUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptNeighborhoodOwnership](#c_housingacceptneighborhoodownership) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanEditCharter](#c_housingcaneditcharter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanTakeReportScreenshot](#c_housingcantakereportscreenshot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateGuildNeighborhood](#c_housingcreateguildneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateNeighborhoodCharter](#c_housingcreateneighborhoodcharter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeclineNeighborhoodOwnership](#c_housingdeclineneighborhoodownership) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesFactionMatchNeighborhood](#c_housingdoesfactionmatchneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EditNeighborhoodCharter](#c_housingeditneighborhoodcharter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHouseInfo](#c_housinggetcurrenthouseinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHouseLevelFavor](#c_housinggetcurrenthouselevelfavor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentHouseRefundAmount](#c_housinggetcurrenthouserefundamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentNeighborhoodGUID](#c_housinggetcurrentneighborhoodguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseLevelFavorForLevel](#c_housinggethouselevelfavorforlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseLevelRewardsForLevel](#c_housinggethouselevelrewardsforlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHousingAccessFlags](#c_housinggethousingaccessflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxHouseLevel](#c_housinggetmaxhouselevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNeighborhoodTextureSuffix](#c_housinggetneighborhoodtexturesuffix) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOthersOwnedHouses](#c_housinggetothersownedhouses) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerOwnedHouses](#c_housinggetplayerownedhouses) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackedHouseGuid](#c_housinggettrackedhouseguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUIMapIDForNeighborhood](#c_housinggetuimapidforneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVisitCooldownInfo](#c_housinggetvisitcooldowninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasHousingExpansionAccess](#c_housinghashousingexpansionaccess) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HouseFinderDeclineNeighborhoodInvitation](#c_housinghousefinderdeclineneighborhoodinvitation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HouseFinderIgnoreNeighborhood](#c_housinghousefinderignoreneighborhood) | ✓ | ✓ | · | · | · |
| [HouseFinderRequestNeighborhoods](#c_housinghousefinderrequestneighborhoods) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HouseFinderRequestReservationAndPort](#c_housinghousefinderrequestreservationandport) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHousingMarketCartFullRemoveEnabled](#c_housingishousingmarketcartfullremoveenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHousingMarketEnabled](#c_housingishousingmarketenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHousingMarketShopEnabled](#c_housingishousingmarketshopenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHousingServiceEnabled](#c_housingishousingserviceenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInsideHouse](#c_housingisinsidehouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInsideHouseOrPlot](#c_housingisinsidehouseorplot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInsideOwnHouse](#c_housingisinsideownhouse) | · | · | ✓ | ✓ | ✓ |
| [IsInsideOwnedHouse](#c_housingisinsideownedhouse) | ✓ | ✓ | · | · | · |
| [IsInsideOwnedHouseOrPlot](#c_housingisinsideownedhouseorplot) | ✓ | ✓ | · | · | · |
| [IsInsideOwnedPlot](#c_housingisinsideownedplot) | ✓ | ✓ | · | · | · |
| [IsInsidePlot](#c_housingisinsideplot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsOnNeighborhoodMap](#c_housingisonneighborhoodmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LeaveHouse](#c_housingleavehouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnCharterConfirmationAccepted](#c_housingoncharterconfirmationaccepted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnCharterConfirmationClosed](#c_housingoncharterconfirmationclosed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnCreateCharterNeighborhoodClosed](#c_housingoncreatecharterneighborhoodclosed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnCreateGuildNeighborhoodClosed](#c_housingoncreateguildneighborhoodclosed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnHouseFinderClickPlot](#c_housingonhousefinderclickplot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnRequestSignatureClicked](#c_housingonrequestsignatureclicked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnSignCharterClicked](#c_housingonsigncharterclicked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RelinquishHouse](#c_housingrelinquishhouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestCurrentHouseInfo](#c_housingrequestcurrenthouseinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestHouseFinderNeighborhoodData](#c_housingrequesthousefinderneighborhooddata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPlayerCharacterList](#c_housingrequestplayercharacterlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetHouse](#c_housingresethouse) | ✓ | ✓ | · | · | · |
| [ReturnAfterVisitingHouse](#c_housingreturnaftervisitinghouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SaveHouseSettings](#c_housingsavehousesettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchBNetFriendNeighborhoods](#c_housingsearchbnetfriendneighborhoods) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchBNetFriendNeighborhoodsByID](#c_housingsearchbnetfriendneighborhoodsbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTrackedHouseGuid](#c_housingsettrackedhouseguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartTutorial](#c_housingstarttutorial) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TeleportHome](#c_housingteleporthome) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryRenameNeighborhood](#c_housingtryrenameneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateCreateGuildNeighborhoodSize](#c_housingvalidatecreateguildneighborhoodsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateNeighborhoodName](#c_housingvalidateneighborhoodname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VisitHouse](#c_housingvisithouse) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Housing.AcceptNeighborhoodOwnership

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.AcceptNeighborhoodOwnership()
```

### C_Housing.CanEditCharter

**Versions:** all flavors `[FRETM]`

```lua
canEditCharter = C_Housing.CanEditCharter()
```

| Return | Type | Notes |
|---|---|---|
| `canEditCharter` | `bool` |  |

### C_Housing.CanTakeReportScreenshot

**Versions:** all flavors `[FRETM]`

```lua
reason = C_Housing.CanTakeReportScreenshot(plotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `plotIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `reason` | `InvalidPlotScreenshotReason` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.CreateGuildNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.CreateGuildNeighborhood(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.CreateNeighborhoodCharter

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.CreateNeighborhoodCharter(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.DeclineNeighborhoodOwnership

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.DeclineNeighborhoodOwnership()
```

### C_Housing.DoesFactionMatchNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
factionMatches = C_Housing.DoesFactionMatchNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `factionMatches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.EditNeighborhoodCharter

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.EditNeighborhoodCharter(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetCurrentHouseInfo

**Versions:** all flavors `[FRETM]`

```lua
houseInfo = C_Housing.GetCurrentHouseInfo()
```

| Return | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo?`](HousingUIShared.md#houseinfo) |  |

### C_Housing.GetCurrentHouseLevelFavor

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.GetCurrentHouseLevelFavor(houseGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `houseGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetCurrentHouseRefundAmount

**Versions:** all flavors `[FRETM]`

```lua
refundAmount = C_Housing.GetCurrentHouseRefundAmount()
```

| Return | Type | Notes |
|---|---|---|
| `refundAmount` | `number` |  |

### C_Housing.GetCurrentNeighborhoodGUID

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodGUID = C_Housing.GetCurrentNeighborhoodGUID()
```

| Return | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID?` |  |

### C_Housing.GetHouseLevelFavorForLevel

**Versions:** all flavors `[FRETM]`

```lua
houseFavor = C_Housing.GetHouseLevelFavorForLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `houseFavor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetHouseLevelRewardsForLevel

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.GetHouseLevelRewardsForLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetHousingAccessFlags

**Versions:** all flavors `[FRETM]`

```lua
accessFlags = C_Housing.GetHousingAccessFlags()
```

| Return | Type | Notes |
|---|---|---|
| `accessFlags` | `HouseSettingFlags` |  |

### C_Housing.GetMaxHouseLevel

**Versions:** all flavors `[FRETM]`

```lua
level = C_Housing.GetMaxHouseLevel()
```

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

### C_Housing.GetNeighborhoodTextureSuffix

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodTextureSuffix = C_Housing.GetNeighborhoodTextureSuffix(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `neighborhoodTextureSuffix` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetOthersOwnedHouses

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.GetOthersOwnedHouses(playerGUID?, bnetID?, isInPlayersGuild)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID?` |  |
| `bnetID` | `number?` |  |
| `isInPlayersGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetPlayerOwnedHouses

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.GetPlayerOwnedHouses()
```

### C_Housing.GetTrackedHouseGuid

**Versions:** all flavors `[FRETM]`

```lua
trackedHouse = C_Housing.GetTrackedHouseGuid()
```

| Return | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID?` |  |

### C_Housing.GetUIMapIDForNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = C_Housing.GetUIMapIDForNeighborhood(neighborhoodGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.GetVisitCooldownInfo

**Versions:** all flavors `[FRETM]`

```lua
spellCooldownInfo = C_Housing.GetVisitCooldownInfo()
```

| Return | Type | Notes |
|---|---|---|
| `spellCooldownInfo` | [`SpellCooldownInfo`](SpellShared.md#spellcooldowninfo) |  |

Flags: `MayReturnNothing`

### C_Housing.HasHousingExpansionAccess

**Versions:** all flavors `[FRETM]`

```lua
hasAccess = C_Housing.HasHousingExpansionAccess()
```

| Return | Type | Notes |
|---|---|---|
| `hasAccess` | `bool` |  |

### C_Housing.HouseFinderDeclineNeighborhoodInvitation

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.HouseFinderDeclineNeighborhoodInvitation()
```

### C_Housing.HouseFinderIgnoreNeighborhood

**Versions:** Forever, Retail `[FR---]`

```lua
C_Housing.HouseFinderIgnoreNeighborhood(neighborhoodGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.HouseFinderRequestNeighborhoods

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.HouseFinderRequestNeighborhoods()
```

### C_Housing.HouseFinderRequestReservationAndPort

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.HouseFinderRequestReservationAndPort(neighborhoodGuid, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.IsHousingMarketCartFullRemoveEnabled

**Versions:** all flavors `[FRETM]`

```lua
isHousingMarketCartFullRemoveEnabled = C_Housing.IsHousingMarketCartFullRemoveEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isHousingMarketCartFullRemoveEnabled` | `bool` |  |

### C_Housing.IsHousingMarketEnabled

**Versions:** all flavors `[FRETM]`

```lua
isHousingMarketEnabled = C_Housing.IsHousingMarketEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isHousingMarketEnabled` | `bool` |  |

### C_Housing.IsHousingMarketShopEnabled

**Versions:** all flavors `[FRETM]`

```lua
isHousingMarketShopEnabled = C_Housing.IsHousingMarketShopEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isHousingMarketShopEnabled` | `bool` |  |

### C_Housing.IsHousingServiceEnabled

**Versions:** all flavors `[FRETM]`

```lua
isAvailable = C_Housing.IsHousingServiceEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_Housing.IsInsideHouse

**Versions:** all flavors `[FRETM]`

```lua
isInside = C_Housing.IsInsideHouse()
```

| Return | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsideHouseOrPlot

**Versions:** all flavors `[FRETM]`

```lua
isInside = C_Housing.IsInsideHouseOrPlot()
```

| Return | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsideOwnHouse

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isInsideOwnHouse = C_Housing.IsInsideOwnHouse()
```

| Return | Type | Notes |
|---|---|---|
| `isInsideOwnHouse` | `bool` |  |

### C_Housing.IsInsideOwnedHouse

**Versions:** Forever, Retail `[FR---]`

```lua
isInsideOwnedHouse = C_Housing.IsInsideOwnedHouse()
```

| Return | Type | Notes |
|---|---|---|
| `isInsideOwnedHouse` | `bool` |  |

### C_Housing.IsInsideOwnedHouseOrPlot

**Versions:** Forever, Retail `[FR---]`

```lua
isInsideOwnedHouseOrPlot = C_Housing.IsInsideOwnedHouseOrPlot()
```

| Return | Type | Notes |
|---|---|---|
| `isInsideOwnedHouseOrPlot` | `bool` |  |

### C_Housing.IsInsideOwnedPlot

**Versions:** Forever, Retail `[FR---]`

```lua
isInside = C_Housing.IsInsideOwnedPlot()
```

| Return | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsInsidePlot

**Versions:** all flavors `[FRETM]`

```lua
isInside = C_Housing.IsInsidePlot()
```

| Return | Type | Notes |
|---|---|---|
| `isInside` | `bool` |  |

### C_Housing.IsOnNeighborhoodMap

**Versions:** all flavors `[FRETM]`

```lua
isOnNeighborhoodMap = C_Housing.IsOnNeighborhoodMap()
```

| Return | Type | Notes |
|---|---|---|
| `isOnNeighborhoodMap` | `bool` |  |

### C_Housing.LeaveHouse

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.LeaveHouse()
```

### C_Housing.OnCharterConfirmationAccepted

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnCharterConfirmationAccepted()
```

### C_Housing.OnCharterConfirmationClosed

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnCharterConfirmationClosed()
```

### C_Housing.OnCreateCharterNeighborhoodClosed

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnCreateCharterNeighborhoodClosed()
```

### C_Housing.OnCreateGuildNeighborhoodClosed

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnCreateGuildNeighborhoodClosed()
```

### C_Housing.OnHouseFinderClickPlot

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnHouseFinderClickPlot(plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.OnRequestSignatureClicked

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnRequestSignatureClicked()
```

### C_Housing.OnSignCharterClicked

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.OnSignCharterClicked(charterOwnerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `charterOwnerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RelinquishHouse

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.RelinquishHouse(houseGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `houseGuid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RequestCurrentHouseInfo

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.RequestCurrentHouseInfo()
```

### C_Housing.RequestHouseFinderNeighborhoodData

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.RequestHouseFinderNeighborhoodData(neighborhoodGuid, neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.RequestPlayerCharacterList

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.RequestPlayerCharacterList()
```

### C_Housing.ResetHouse

**Versions:** Forever, Retail `[FR---]`

```lua
C_Housing.ResetHouse(resetScope)
```

> Resets all contents of the house, based on the provided scope; API restricted to ensure this can't be triggered without the player getting ample notice and confirmation

| Argument | Type | Notes |
|---|---|---|
| `resetScope` | [`HousingHouseScope`](PlayerHousingConstants.md#housinghousescope) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Housing.ReturnAfterVisitingHouse

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.ReturnAfterVisitingHouse()
```

Flags: `HasRestrictions`

### C_Housing.SaveHouseSettings

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.SaveHouseSettings(playerGUID, accessFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |
| `accessFlags` | `HouseSettingFlags` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SearchBNetFriendNeighborhoods

**Versions:** all flavors `[FRETM]`

```lua
isValidBnetFriend = C_Housing.SearchBNetFriendNeighborhoods(bnetName)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isValidBnetFriend` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SearchBNetFriendNeighborhoodsByID

**Versions:** all flavors `[FRETM]`

```lua
isValidBnetFriend = C_Housing.SearchBNetFriendNeighborhoodsByID(bnetID)
```

| Argument | Type | Notes |
|---|---|---|
| `bnetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isValidBnetFriend` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.SetTrackedHouseGuid

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.SetTrackedHouseGuid(trackedHouse?)
```

| Argument | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.StartTutorial

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.StartTutorial()
```

### C_Housing.TeleportHome

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.TeleportHome(neighborhoodGUID, houseGUID, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |
| `houseGUID` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Housing.TryRenameNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.TryRenameNeighborhood(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.ValidateCreateGuildNeighborhoodSize

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.ValidateCreateGuildNeighborhoodSize()
```

### C_Housing.ValidateNeighborhoodName

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.ValidateNeighborhoodName(neighborhoodName)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Housing.VisitHouse

**Versions:** all flavors `[FRETM]`

```lua
C_Housing.VisitHouse(neighborhoodGUID, houseGUID, plotID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |
| `houseGUID` | `WOWGUID` |  |
| `plotID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ADD_NEIGHBORHOOD_CHARTER_SIGNATURE](#add_neighborhood_charter_signature) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [B_NET_NEIGHBORHOOD_LIST_UPDATED](#b_net_neighborhood_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLOSE_CHARTER_CONFIRMATION_UI](#close_charter_confirmation_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI](#close_create_charter_neighborhood_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI](#close_create_guild_neighborhood_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CREATE_NEIGHBORHOOD_RESULT](#create_neighborhood_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CURRENT_HOUSE_INFO_RECIEVED](#current_house_info_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CURRENT_HOUSE_INFO_UPDATED](#current_house_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE](#decline_neighborhood_invitation_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FORCE_REFRESH_HOUSE_FINDER](#force_refresh_house_finder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED](#house_finder_neighborhood_data_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_INFO_UPDATED](#house_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_LEVEL_CHANGED](#house_level_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_LEVEL_FAVOR_UPDATED](#house_level_favor_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_PLOT_ENTERED](#house_plot_entered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_PLOT_EXITED](#house_plot_exited) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_RESERVATION_RESPONSE_RECIEVED](#house_reservation_response_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_RESET_COMPLETED](#house_reset_completed) | ✓ | ✓ | · | · | · |
| [HOUSE_RESET_FAILED](#house_reset_failed) | ✓ | ✓ | · | · | · |
| [HOUSING_MARKET_AVAILABILITY_UPDATED](#housing_market_availability_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_SERVICES_AVAILABILITY_UPDATED](#housing_services_availability_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IGNORE_NEIGHBORHOOD_RESPONSE](#ignore_neighborhood_response) | ✓ | ✓ | · | · | · |
| [MOVE_OUT_RESERVATION_UPDATED](#move_out_reservation_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_GUILD_SIZE_VALIDATED](#neighborhood_guild_size_validated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_LIST_UPDATED](#neighborhood_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_NAME_VALIDATED](#neighborhood_name_validated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEW_HOUSING_ITEM_ACQUIRED](#new_housing_item_acquired) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_CHARTER_CONFIRMATION_UI](#open_charter_confirmation_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI](#open_create_charter_neighborhood_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_CREATE_GUILD_NEIGHBORHOOD_UI](#open_create_guild_neighborhood_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_NEIGHBORHOOD_CHARTER](#open_neighborhood_charter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST](#open_neighborhood_charter_signature_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_CHARACTER_LIST_UPDATED](#player_character_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_HOUSE_LIST_UPDATED](#player_house_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RECEIVED_HOUSE_LEVEL_REWARDS](#received_house_level_rewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE](#remove_neighborhood_charter_signature) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG](#show_neighborhood_ownership_transfer_dialog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRACKED_HOUSE_CHANGED](#tracked_house_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VIEW_HOUSES_LIST_RECIEVED](#view_houses_list_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ADD_NEIGHBORHOOD_CHARTER_SIGNATURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `signature` | `cstring` |  |

Flags: `SynchronousEvent`

### B_NET_NEIGHBORHOOD_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |
| `neighborhoodInfos` | [`NeighborhoodInfo[]?`](HousingUIShared.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent`

### CLOSE_CHARTER_CONFIRMATION_UI

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CLOSE_CREATE_CHARTER_NEIGHBORHOOD_UI

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CLOSE_CREATE_GUILD_NEIGHBORHOOD_UI

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CREATE_NEIGHBORHOOD_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |
| `neighborhoodName` | `cstring?` |  |

Flags: `SynchronousEvent`

### CURRENT_HOUSE_INFO_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](HousingUIShared.md#houseinfo) |  |

Flags: `SynchronousEvent`

### CURRENT_HOUSE_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](HousingUIShared.md#houseinfo) |  |

Flags: `SynchronousEvent`

### DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### FORCE_REFRESH_HOUSE_FINDER

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodPlots` | [`NeighborhoodPlotMapInfo[]`](HousingUIShared.md#neighborhoodplotmapinfo) |  |

Flags: `SynchronousEvent`

### HOUSE_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_LEVEL_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newHouseLevelInfo` | [`HouseLevelInfo?`](HousingUIShared.md#houselevelinfo) |  |

Flags: `SynchronousEvent`

### HOUSE_LEVEL_FAVOR_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `houseLevelFavor` | [`HouseLevelFavor`](HousingUIShared.md#houselevelfavor) |  |

Flags: `SynchronousEvent`

### HOUSE_PLOT_ENTERED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_PLOT_EXITED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_RESERVATION_RESPONSE_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSE_RESET_COMPLETED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_RESET_FAILED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_MARKET_AVAILABILITY_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_SERVICES_AVAILABILITY_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### IGNORE_NEIGHBORHOOD_RESPONSE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `neighborhoodGuid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### MOVE_OUT_RESERVATION_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### NEIGHBORHOOD_GUILD_SIZE_VALIDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `approved` | `bool` |  |

Flags: `SynchronousEvent`

### NEIGHBORHOOD_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |
| `neighborhoodInfos` | [`NeighborhoodInfo[]?`](HousingUIShared.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent`

### NEIGHBORHOOD_NAME_VALIDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `approved` | `bool` |  |

Flags: `SynchronousEvent`

### NEW_HOUSING_ITEM_ACQUIRED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemType` | [`HousingItemToastType`](#housingitemtoasttype) |  |
| `itemName` | `cstring` |  |
| `icon` | `fileID?` |  |

Flags: `SynchronousEvent`

### OPEN_CHARTER_CONFIRMATION_UI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |
| `locationName` | `string` |  |

Flags: `SynchronousEvent`

### OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `locationName` | `cstring` |  |

Flags: `SynchronousEvent`

### OPEN_CREATE_GUILD_NEIGHBORHOOD_UI

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `locationName` | `cstring` |  |

Flags: `SynchronousEvent`

### OPEN_NEIGHBORHOOD_CHARTER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](HousingUIShared.md#neighborhoodinfo) |  |
| `signatures` | `string[]` |  |
| `requiredSignatures` | `number` |  |

Flags: `SynchronousEvent`

### OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](HousingUIShared.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent`

### PLAYER_CHARACTER_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `characterInfos` | [`HouseOwnerCharacterInfo[]`](HousingUIShared.md#houseownercharacterinfo) |  |
| `ownerListIndex` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_HOUSE_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `houseInfos` | [`HouseInfo[]`](HousingUIShared.md#houseinfo) |  |

Flags: `SynchronousEvent`

### RECEIVED_HOUSE_LEVEL_REWARDS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `rewards` | [`HouseLevelReward[]`](HousingUIShared.md#houselevelreward) |  |

Flags: `SynchronousEvent`

### REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `signature` | `cstring` |  |

Flags: `SynchronousEvent`

### SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodName` | `cstring` |  |
| `cosmeticOwnerName` | `cstring` |  |

Flags: `SynchronousEvent`

### TRACKED_HOUSE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `trackedHouse` | `WOWGUID?` |  |

Flags: `SynchronousEvent`

### VIEW_HOUSES_LIST_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `houseInfos` | [`HouseInfo[]`](HousingUIShared.md#houseinfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CreateNeighborhoodErrorType

Lua: `Enum.CreateNeighborhoodErrorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Profanity` | 1 |
| `UndersizedGuild` | 2 |
| `OversizedGuild` | 3 |

### HousingItemToastType

Lua: `Enum.HousingItemToastType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Room` | 0 |
| `Fixture` | 1 |
| `Customization` | 2 |
| `Decor` | 3 |
| `HouseType` | 4 |
