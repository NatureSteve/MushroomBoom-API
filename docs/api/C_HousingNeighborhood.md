# C_HousingNeighborhood

- **Present in:** all flavors
- **Namespace:** `C_HousingNeighborhood` (functions are called as `C_HousingNeighborhood.Name(...)`)
- **Blizzard system name(s):** HousingNeighborhoodUI
- **Source file(s):** `HousingNeighborhoodUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanReturnAfterVisitingHouse](#c_housingneighborhoodcanreturnaftervisitinghouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelInviteToNeighborhood](#c_housingneighborhoodcancelinvitetoneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DemoteToResident](#c_housingneighborhooddemotetoresident) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCornerstoneHouseInfo](#c_housingneighborhoodgetcornerstonehouseinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCornerstoneNeighborhoodInfo](#c_housingneighborhoodgetcornerstoneneighborhoodinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCornerstonePurchaseMode](#c_housingneighborhoodgetcornerstonepurchasemode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentNeighborhoodTextureSuffix](#c_housingneighborhoodgetcurrentneighborhoodtexturesuffix) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDiscountedMovePrice](#c_housingneighborhoodgetdiscountedmoveprice) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMoveCooldownTime](#c_housingneighborhoodgetmovecooldowntime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNeighborhoodMapData](#c_housingneighborhoodgetneighborhoodmapdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNeighborhoodName](#c_housingneighborhoodgetneighborhoodname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNeighborhoodPlotName](#c_housingneighborhoodgetneighborhoodplotname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPreviousHouseIdentifier](#c_housingneighborhoodgetprevioushouseidentifier) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPermissionToPurchase](#c_housingneighborhoodhaspermissiontopurchase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InvitePlayerToNeighborhood](#c_housingneighborhoodinviteplayertoneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNeighborhoodManager](#c_housingneighborhoodisneighborhoodmanager) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNeighborhoodOwner](#c_housingneighborhoodisneighborhoodowner) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerInOtherPlayersPlot](#c_housingneighborhoodisplayerinotherplayersplot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlotAvailableForPurchase](#c_housingneighborhoodisplotavailableforpurchase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlotOwnedByPlayer](#c_housingneighborhoodisplotownedbyplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnBulletinBoardClosed](#c_housingneighborhoodonbulletinboardclosed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnCornerstoneClosed](#c_housingneighborhoodoncornerstoneclosed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PromoteToManager](#c_housingneighborhoodpromotetomanager) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestNeighborhoodInfo](#c_housingneighborhoodrequestneighborhoodinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestNeighborhoodRoster](#c_housingneighborhoodrequestneighborhoodroster) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPendingNeighborhoodInvites](#c_housingneighborhoodrequestpendingneighborhoodinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TransferNeighborhoodOwnership](#c_housingneighborhoodtransferneighborhoodownership) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryEvictPlayer](#c_housingneighborhoodtryevictplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryMoveHouse](#c_housingneighborhoodtrymovehouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryPurchasePlot](#c_housingneighborhoodtrypurchaseplot) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingNeighborhood.CanReturnAfterVisitingHouse

**Versions:** all flavors `[FRETM]`

```lua
canReturn = C_HousingNeighborhood.CanReturnAfterVisitingHouse()
```

| Return | Type | Notes |
|---|---|---|
| `canReturn` | `bool` |  |

### C_HousingNeighborhood.CancelInviteToNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.CancelInviteToNeighborhood(playerName)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.DemoteToResident

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.DemoteToResident(playerGUID)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.GetCornerstoneHouseInfo

**Versions:** all flavors `[FRETM]`

```lua
houseInfo = C_HousingNeighborhood.GetCornerstoneHouseInfo()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `houseInfo` | [`HouseInfo`](HousingUIShared.md#houseinfo) |  |

### C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodInfo = C_HousingNeighborhood.GetCornerstoneNeighborhoodInfo()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](HousingUIShared.md#neighborhoodinfo) |  |

### C_HousingNeighborhood.GetCornerstonePurchaseMode

**Versions:** all flavors `[FRETM]`

```lua
purchaseMode = C_HousingNeighborhood.GetCornerstonePurchaseMode()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `purchaseMode` | [`CornerstonePurchaseMode`](#cornerstonepurchasemode) |  |

### C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodTextureSuffix = C_HousingNeighborhood.GetCurrentNeighborhoodTextureSuffix()
```

| Return | Type | Notes |
|---|---|---|
| `neighborhoodTextureSuffix` | `cstring` |  |

### C_HousingNeighborhood.GetDiscountedMovePrice

**Versions:** all flavors `[FRETM]`

```lua
movePrice = C_HousingNeighborhood.GetDiscountedMovePrice()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `movePrice` | `number` | Can be negative if the refund from moving is more than the cost of the new house |

### C_HousingNeighborhood.GetMoveCooldownTime

**Versions:** all flavors `[FRETM]`

```lua
movecooldownTime = C_HousingNeighborhood.GetMoveCooldownTime()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `movecooldownTime` | `number` |  |

### C_HousingNeighborhood.GetNeighborhoodMapData

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodPlots = C_HousingNeighborhood.GetNeighborhoodMapData()
```

| Return | Type | Notes |
|---|---|---|
| `neighborhoodPlots` | [`NeighborhoodPlotMapInfo[]`](HousingUIShared.md#neighborhoodplotmapinfo) |  |

### C_HousingNeighborhood.GetNeighborhoodName

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodName = C_HousingNeighborhood.GetNeighborhoodName()
```

| Return | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |

### C_HousingNeighborhood.GetNeighborhoodPlotName

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodName = C_HousingNeighborhood.GetNeighborhoodPlotName(plotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `plotIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `neighborhoodName` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.GetPreviousHouseIdentifier

**Versions:** all flavors `[FRETM]`

```lua
previousHouseIdentifier = C_HousingNeighborhood.GetPreviousHouseIdentifier()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `previousHouseIdentifier` | `string` |  |

### C_HousingNeighborhood.HasPermissionToPurchase

**Versions:** all flavors `[FRETM]`

```lua
cantPurchaseReason = C_HousingNeighborhood.HasPermissionToPurchase()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `cantPurchaseReason` | `PurchaseHouseDisabledReason` |  |

### C_HousingNeighborhood.InvitePlayerToNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.InvitePlayerToNeighborhood(playerName)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.IsNeighborhoodManager

**Versions:** all flavors `[FRETM]`

```lua
isManager = C_HousingNeighborhood.IsNeighborhoodManager()
```

| Return | Type | Notes |
|---|---|---|
| `isManager` | `bool` |  |

### C_HousingNeighborhood.IsNeighborhoodOwner

**Versions:** all flavors `[FRETM]`

```lua
isOwner = C_HousingNeighborhood.IsNeighborhoodOwner()
```

| Return | Type | Notes |
|---|---|---|
| `isOwner` | `bool` |  |

### C_HousingNeighborhood.IsPlayerInOtherPlayersPlot

**Versions:** all flavors `[FRETM]`

```lua
isInUnownedPlot = C_HousingNeighborhood.IsPlayerInOtherPlayersPlot()
```

> This returns true if the player is in a plot that is owned by another player

| Return | Type | Notes |
|---|---|---|
| `isInUnownedPlot` | `bool` |  |

### C_HousingNeighborhood.IsPlotAvailableForPurchase

**Versions:** all flavors `[FRETM]`

```lua
isAvailable = C_HousingNeighborhood.IsPlotAvailableForPurchase()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_HousingNeighborhood.IsPlotOwnedByPlayer

**Versions:** all flavors `[FRETM]`

```lua
isPlayerOwned = C_HousingNeighborhood.IsPlotOwnedByPlayer()
```

> Only available when interacting with a cornerstone game object

| Return | Type | Notes |
|---|---|---|
| `isPlayerOwned` | `bool` |  |

### C_HousingNeighborhood.OnBulletinBoardClosed

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.OnBulletinBoardClosed()
```

### C_HousingNeighborhood.OnCornerstoneClosed

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.OnCornerstoneClosed()
```

### C_HousingNeighborhood.PromoteToManager

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.PromoteToManager(playerGUID)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.RequestNeighborhoodInfo

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.RequestNeighborhoodInfo()
```

### C_HousingNeighborhood.RequestNeighborhoodRoster

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.RequestNeighborhoodRoster()
```

> Only available when interacting with a bulletin board game object

### C_HousingNeighborhood.RequestPendingNeighborhoodInvites

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.RequestPendingNeighborhoodInvites()
```

> Only available when interacting with a bulletin board game object

### C_HousingNeighborhood.TransferNeighborhoodOwnership

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.TransferNeighborhoodOwnership(playerGUID)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.TryEvictPlayer

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.TryEvictPlayer(plotID)
```

> Only available when interacting with a bulletin board game object

| Argument | Type | Notes |
|---|---|---|
| `plotID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingNeighborhood.TryMoveHouse

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.TryMoveHouse()
```

> Only available when interacting with a cornerstone game object

### C_HousingNeighborhood.TryPurchasePlot

**Versions:** all flavors `[FRETM]`

```lua
C_HousingNeighborhood.TryPurchasePlot()
```

> Only available when interacting with a cornerstone game object

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CANCEL_NEIGHBORHOOD_INVITE_RESPONSE](#cancel_neighborhood_invite_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLOSE_PLOT_CORNERSTONE](#close_plot_cornerstone) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_INFO_UPDATED](#neighborhood_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_INVITE_RESPONSE](#neighborhood_invite_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_MAP_DATA_UPDATED](#neighborhood_map_data_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_NAME_UPDATED](#neighborhood_name_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_PLOT_CORNERSTONE](#open_plot_cornerstone) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PENDING_NEIGHBORHOOD_INVITES_RECIEVED](#pending_neighborhood_invites_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PURCHASE_PLOT_RESULT](#purchase_plot_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_PLAYER_EVICTED_DIALOG](#show_player_evicted_dialog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BULLETIN_BOARD_MEMBER_TYPE](#update_bulletin_board_member_type) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BULLETIN_BOARD_ROSTER](#update_bulletin_board_roster) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_BULLETIN_BOARD_ROSTER_STATUSES](#update_bulletin_board_roster_statuses) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CANCEL_NEIGHBORHOOD_INVITE_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](PlayerHousingConstants.md#neighborhoodinviteresult) |  |
| `playerName` | `cstring?` |  |

Flags: `SynchronousEvent`

### CLOSE_PLOT_CORNERSTONE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### NEIGHBORHOOD_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](HousingUIShared.md#neighborhoodinfo) |  |

Flags: `SynchronousEvent`

### NEIGHBORHOOD_INVITE_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](PlayerHousingConstants.md#neighborhoodinviteresult) |  |

Flags: `SynchronousEvent`

### NEIGHBORHOOD_MAP_DATA_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### NEIGHBORHOOD_NAME_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodGuid` | `WOWGUID` |  |
| `neighborhoodName` | `cstring` |  |

Flags: `UniqueEvent`

### OPEN_PLOT_CORNERSTONE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PENDING_NEIGHBORHOOD_INVITES_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`NeighborhoodInviteResult`](PlayerHousingConstants.md#neighborhoodinviteresult) |  |
| `pendingInviteList` | `string[]?` |  |

Flags: `SynchronousEvent`

### PURCHASE_PLOT_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### SHOW_PLAYER_EVICTED_DIALOG

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_BULLETIN_BOARD_MEMBER_TYPE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `player` | `WOWGUID` |  |
| `residentType` | `ResidentType` |  |

Flags: `SynchronousEvent`

### UPDATE_BULLETIN_BOARD_ROSTER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `neighborhoodInfo` | [`NeighborhoodInfo`](HousingUIShared.md#neighborhoodinfo) |  |
| `rosterMemberList` | [`NeighborhoodRosterMemberInfo[]`](HousingUIShared.md#neighborhoodrostermemberinfo) |  |

Flags: `SynchronousEvent`

### UPDATE_BULLETIN_BOARD_ROSTER_STATUSES

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `rosterMemberList` | [`NeighborhoodRosterMemberUpdateInfo[]`](HousingUIShared.md#neighborhoodrostermemberupdateinfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CornerstonePurchaseMode

Lua: `Enum.CornerstonePurchaseMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Basic` | 0 |
| `Import` | 1 |
| `Move` | 2 |
