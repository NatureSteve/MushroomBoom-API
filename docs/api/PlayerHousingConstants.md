# PlayerHousingConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerHousingConstants
- **Source file(s):** `PlayerHousingConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### HouseEditingContext

Lua: `Enum.HouseEditingContext`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Decor` | 1 |
| `Room` | 2 |
| `Fixture` | 3 |

### HouseEditorMode

Lua: `Enum.HouseEditorMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `BasicDecor` | 1 |
| `ExpertDecor` | 2 |
| `Layout` | 3 |
| `Customize` | 4 |
| `Cleanup` | 5 |
| `ExteriorCustomization` | 6 |

### HouseExteriorWMODataFlags

Lua: `Enum.HouseExteriorWMODataFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `UnlockedByDefault` | 1 |
| `AllowedInHordeNeighborhoods` | 2 |
| `AllowedInAllianceNeighborhoods` | 4 |
| `HiddenUnlessOwned` | 8 |

### HouseFinderSuggestionReason

Lua: `Enum.HouseFinderSuggestionReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Owner` | 1 |
| `CharterInvite` | 2 |
| `Guild` | 4 |
| `BNetFriends` | 8 |
| `PartySync` | 16 |
| `Random` | 32 |
| `HomeOwner` | 64 |
| `Relinquished` | 128 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `None` | 0 |
| `Owner` | 1 |
| `CharterInvite` | 2 |
| `Guild` | 4 |
| `BNetFriends` | 8 |
| `PartySync` | 16 |
| `Random` | 32 |
| `HomeOwner` | 64 |

### HouseOwnerError

Lua: `Enum.HouseOwnerError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Faction` | 1 |
| `Guild` | 2 |
| `GenericPermission` | 3 |

### HousingBlueprintFlag

Lua: `Enum.HousingBlueprintFlag`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AutomaticBackup` | 1 |

### HousingBlueprintType

Lua: `Enum.HousingBlueprintType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `House` | 1 |
| `Room` | 2 |
| `Interior` | 3 |
| `Exterior` | 4 |

### HousingBudgetType

Lua: `Enum.HousingBudgetType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `RoomPlacement` | 0 |
| `DecorPlacement` | 1 |
| `PetDecor` | 2 |

### HousingConsts

*Constants* · **Versions:** Forever, Retail `[FR---]`

| Name | Type | Value |
|---|---|---|
| `NeighborhoodNameMaxCharacters` | `number` | `0` |
| `NeighborhoodNameMinCharacters` | `number` | `0` |
| `BlueprintNameMaxCharacters` | `number` | `0` |
| `BlueprintNameMinCharacters` | `number` | `0` |
| `HOUSING_BLUEPRINTS_MAX_PER_BNET_ACCOUNT` | `number` | `50` |
| `HOUSING_BLUEPRINTS_MAX_BACKUPS_PER_BNET_ACCOUNT` | `number` | `10` |

### HousingDecorTheme

Lua: `Enum.HousingDecorTheme`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Folk` | 1 |
| `Rugged` | 2 |
| `Generic` | 3 |
| `NightElf` | 4 |
| `BloodElf` | 5 |

### HousingFixtureDecorAction

Lua: `Enum.HousingFixtureDecorAction`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Store` | 0 |
| `Detach` | 1 |

> Kinds of actions that can be taken to deal with decor attached to an Exterior Fixture that is being removed or swapped
### HousingFixtureFlags

Lua: `Enum.HousingFixtureFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `IsDefaultFixture` | 1 |
| `UnlockedByDefault` | 2 |

### HousingFixtureSize

Lua: `Enum.HousingFixtureSize`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Any` | 1 |
| `Small` | 2 |
| `Medium` | 3 |
| `Large` | 4 |

### HousingFixtureType

Lua: `Enum.HousingFixtureType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Base` | 9 |
| `Roof` | 10 |
| `Door` | 11 |
| `Window` | 12 |
| `RoofDetail` | 13 |
| `RoofWindow` | 14 |
| `Tower` | 15 |
| `Chimney` | 16 |

### HousingHouseScope

Lua: `Enum.HousingHouseScope`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Interior` | 1 |
| `Exterior` | 2 |

### HousingLayoutRestriction

Lua: `Enum.HousingLayoutRestriction`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `RoomNotFound` | 1 |
| `NotInsideHouse` | 2 |
| `NotHouseOwner` | 3 |
| `IsBaseRoom` | 4 |
| `RoomNotLeaf` | 5 |
| `StairwellConnection` | 6 |
| `LastRoom` | 7 |
| `UnreachableRoom` | 8 |
| `SingleDoor` | 9 |

### HousingPetBehaviorType

Lua: `Enum.HousingPetBehaviorType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Stationary` | 0 |
| `Wander` | 1 |

### HousingPlotOwnerType

Lua: `Enum.HousingPlotOwnerType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Stranger` | 1 |
| `Friend` | 2 |
| `Self` | 3 |

### HousingResult

Lua: `Enum.HousingResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Success` | 0 |
| `AccountBanned` | 1 |
| `ActionLockedByCombat` | 2 |
| `BlueprintCodeInvalid` | 3 |
| `BlueprintDyeFailed` | 4 |
| `BlueprintGenericExportError` | 5 |
| `BlueprintGenericImportError` | 6 |
| `BlueprintLocationInvalid` | 7 |
| `BlueprintNameInvalid` | 8 |
| `BlueprintNotFound` | 9 |
| `BlueprintRequirementsUnmet` | 10 |
| `BlueprintRoomPlacementRequired` | 11 |
| `BlueprintTypeInvalid` | 12 |
| `BlueprintTypeLocationInvalid` | 13 |
| `BlueprintStorageLimit` | 14 |
| `BlueprintVersionInvalid` | 15 |
| `BoundsFailureChildren` | 16 |
| `BoundsFailurePlot` | 17 |
| `BoundsFailureRoom` | 18 |
| `BoundToStartingArea` | 19 |
| `CannotAfford` | 20 |
| `CharterComplete` | 21 |
| `CollisionInvalid` | 22 |
| `DbError` | 23 |
| `DecorCannotBeRedeemed` | 24 |
| `DecorItemNotDestroyable` | 25 |
| `DecorNotFound` | 26 |
| `DecorNotFoundInStorage` | 27 |
| `DuplicateCharterSignature` | 28 |
| `FilterRejected` | 29 |
| `FixtureCantDeleteDoor` | 30 |
| `FixtureHookEmpty` | 31 |
| `FixtureHookOccupied` | 32 |
| `FixtureHouseTypeMismatch` | 33 |
| `FixtureNotFound` | 34 |
| `FixtureSizeMismatch` | 35 |
| `FixtureTypeMismatch` | 36 |
| `GenericFailure` | 37 |
| `GuildMoreAccountsNeeded` | 38 |
| `GuildMoreActivePlayersNeeded` | 39 |
| `GuildNotLoaded` | 40 |
| `HouseEditLockFailed` | 41 |
| `HouseExteriorAlreadyThatSize` | 42 |
| `HouseExteriorAlreadyThatType` | 43 |
| `HouseExteriorRootNotFound` | 44 |
| `HouseExteriorTypeNeighborhoodMismatch` | 45 |
| `HouseExteriorTypeNotFound` | 46 |
| `HouseExteriorTypeSizeMismatch` | 47 |
| `HouseExteriorSizeNotAvailable` | 48 |
| `HookNotChildOfFixture` | 49 |
| `HouseNotFound` | 50 |
| `IncorrectFaction` | 51 |
| `InvalidDecorItem` | 52 |
| `InvalidDistance` | 53 |
| `InvalidExteriorDocument` | 54 |
| `InvalidGuild` | 55 |
| `InvalidHouse` | 56 |
| `InvalidInstance` | 57 |
| `InvalidInteraction` | 58 |
| `InvalidInteriorDocument` | 59 |
| `InvalidLightOverlap` | 60 |
| `InvalidMap` | 61 |
| `InvalidNeighborhoodName` | 62 |
| `InvalidRoomLayout` | 63 |
| `InsufficientRoomBudget` | 64 |
| `LockedByOtherPlayer` | 65 |
| `LockOperationFailed` | 66 |
| `MaxPlacedDecorReached` | 67 |
| `MaxPetDecorReached` | 68 |
| `MaxPreviewDecorReached` | 69 |
| `MaxStorageDecorReached` | 70 |
| `MessageTooLong` | 71 |
| `MissingCoreFixture` | 72 |
| `MissingDye` | 73 |
| `MissingExpansionAccess` | 74 |
| `MissingFactionMap` | 75 |
| `MissingPrivateNeighborhoodInvite` | 76 |
| `MoreHouseSlotsNeeded` | 77 |
| `MoreSignaturesNeeded` | 78 |
| `NeighborhoodNotFound` | 79 |
| `NoNeighborhoodOwnershipRequests` | 80 |
| `NotInDecorEditMode` | 81 |
| `NotInFixtureEditMode` | 82 |
| `NotInLayoutEditMode` | 83 |
| `NotInsideHouse` | 84 |
| `NotOnOwnedPlot` | 85 |
| `OperationAborted` | 86 |
| `OwnerNotInGuild` | 87 |
| `PermissionDenied` | 88 |
| `PlacementTargetInvalid` | 89 |
| `PlayerNotFound` | 90 |
| `PlayerNotInInstance` | 91 |
| `PlotNotFound` | 92 |
| `PlotNotVacant` | 93 |
| `PlotReservationCooldown` | 94 |
| `PlotReserved` | 95 |
| `RoomNotFound` | 96 |
| `RoomPlacementOutOfBounds` | 97 |
| `RoomUpdateFailed` | 98 |
| `RpcFailure` | 99 |
| `ServiceNotAvailable` | 100 |
| `StaticDataNotFound` | 101 |
| `TimeoutLimit` | 102 |
| `TimerunningNotAllowed` | 103 |
| `TokenRequired` | 104 |
| `TooManyRequests` | 105 |
| `TransactionFailure` | 106 |
| `UncollectedExteriorFixture` | 107 |
| `UncollectedHouseType` | 108 |
| `UncollectedRoom` | 109 |
| `UncollectedRoomMaterial` | 110 |
| `UncollectedRoomTheme` | 111 |
| `UnlockOperationFailed` | 112 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Success` | 0 |
| `ActionLockedByCombat` | 1 |
| `BoundsFailureChildren` | 2 |
| `BoundsFailurePlot` | 3 |
| `BoundsFailureRoom` | 4 |
| `BoundToStartingArea` | 5 |
| `CannotAfford` | 6 |
| `CharterComplete` | 7 |
| `CollisionInvalid` | 8 |
| `DbError` | 9 |
| `DecorCannotBeRedeemed` | 10 |
| `DecorItemNotDestroyable` | 11 |
| `DecorNotFound` | 12 |
| `DecorNotFoundInStorage` | 13 |
| `DuplicateCharterSignature` | 14 |
| `FilterRejected` | 15 |
| `FixtureCantDeleteDoor` | 16 |
| `FixtureHookEmpty` | 17 |
| `FixtureHookOccupied` | 18 |
| `FixtureHouseTypeMismatch` | 19 |
| `FixtureNotFound` | 20 |
| `FixtureSizeMismatch` | 21 |
| `FixtureTypeMismatch` | 22 |
| `GenericFailure` | 23 |
| `GuildMoreAccountsNeeded` | 24 |
| `GuildMoreActivePlayersNeeded` | 25 |
| `GuildNotLoaded` | 26 |
| `HouseEditLockFailed` | 27 |
| `HouseExteriorAlreadyThatSize` | 28 |
| `HouseExteriorAlreadyThatType` | 29 |
| `HouseExteriorRootNotFound` | 30 |
| `HouseExteriorTypeNeighborhoodMismatch` | 31 |
| `HouseExteriorTypeNotFound` | 32 |
| `HouseExteriorTypeSizeMismatch` | 33 |
| `HouseExteriorSizeNotAvailable` | 34 |
| `HookNotChildOfFixture` | 35 |
| `HouseNotFound` | 36 |
| `IncorrectFaction` | 37 |
| `InvalidDecorItem` | 38 |
| `InvalidDistance` | 39 |
| `InvalidGuild` | 40 |
| `InvalidHouse` | 41 |
| `InvalidInstance` | 42 |
| `InvalidInteraction` | 43 |
| `InvalidLightOverlap` | 44 |
| `InvalidMap` | 45 |
| `InvalidNeighborhoodName` | 46 |
| `InvalidRoomLayout` | 47 |
| `LockedByOtherPlayer` | 48 |
| `LockOperationFailed` | 49 |
| `MaxDecorReached` | 50 |
| `MaxPreviewDecorReached` | 51 |
| `MissingCoreFixture` | 52 |
| `MissingDye` | 53 |
| `MissingExpansionAccess` | 54 |
| `MissingFactionMap` | 55 |
| `MissingPrivateNeighborhoodInvite` | 56 |
| `MoreHouseSlotsNeeded` | 57 |
| `MoreSignaturesNeeded` | 58 |
| `NeighborhoodNotFound` | 59 |
| `NoNeighborhoodOwnershipRequests` | 60 |
| `NotInDecorEditMode` | 61 |
| `NotInFixtureEditMode` | 62 |
| `NotInLayoutEditMode` | 63 |
| `NotInsideHouse` | 64 |
| `NotOnOwnedPlot` | 65 |
| `OperationAborted` | 66 |
| `OwnerNotInGuild` | 67 |
| `PermissionDenied` | 68 |
| `PlacementTargetInvalid` | 69 |
| `PlayerNotFound` | 70 |
| `PlayerNotInInstance` | 71 |
| `PlotNotFound` | 72 |
| `PlotNotVacant` | 73 |
| `PlotReservationCooldown` | 74 |
| `PlotReserved` | 75 |
| `RoomNotFound` | 76 |
| `RoomUpdateFailed` | 77 |
| `RpcFailure` | 78 |
| `ServiceNotAvailable` | 79 |
| `StaticDataNotFound` | 80 |
| `TimeoutLimit` | 81 |
| `TimerunningNotAllowed` | 82 |
| `TokenRequired` | 83 |
| `TooManyRequests` | 84 |
| `TransactionFailure` | 85 |
| `UncollectedExteriorFixture` | 86 |
| `UncollectedHouseType` | 87 |
| `UncollectedRoom` | 88 |
| `UncollectedRoomMaterial` | 89 |
| `UncollectedRoomTheme` | 90 |
| `UnlockOperationFailed` | 91 |

### HousingRoomComponentCeilingType

Lua: `Enum.HousingRoomComponentCeilingType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Flat` | 0 |
| `Vaulted` | 1 |

### HousingRoomComponentDoorType

Lua: `Enum.HousingRoomComponentDoorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Doorway` | 1 |
| `Threshold` | 2 |

### HousingRoomComponentFlags

Lua: `Enum.HousingRoomComponentFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `HiddenInLayoutMode` | 1 |

### HousingRoomComponentFloorType

Lua: `Enum.HousingRoomComponentFloorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Floor` | 0 |

### HousingRoomComponentOptionFlags

Lua: `Enum.HousingRoomComponentOptionFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `IsDefault` | 1 |

### HousingRoomComponentOptionType

Lua: `Enum.HousingRoomComponentOptionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Cosmetic` | 0 |
| `DoorwayWall` | 1 |
| `Doorway` | 2 |

### HousingRoomComponentStairType

Lua: `Enum.HousingRoomComponentStairType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `StartToEnd` | 1 |
| `StartToMiddle` | 2 |
| `MiddleToMiddle` | 3 |
| `MiddleToEnd` | 4 |

### HousingRoomComponentTextureFlags

Lua: `Enum.HousingRoomComponentTextureFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `UnlockedByDefault` | 1 |

### HousingRoomComponentType

Lua: `Enum.HousingRoomComponentType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Wall` | 1 |
| `Floor` | 2 |
| `Ceiling` | 3 |
| `Stairs` | 4 |
| `Pillar` | 5 |
| `DoorwayWall` | 6 |
| `Doorway` | 7 |

### HousingRoomFlags

Lua: `Enum.HousingRoomFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `BaseRoom` | 1 |
| `HasStairs` | 2 |
| `UnlockedByDefault` | 4 |
| `HasCustomGeometry` | 8 |

### HousingThemeFlags

Lua: `Enum.HousingThemeFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `UnlockedByDefault` | 1 |
| `ShowInStyleSelector` | 2 |

### HousingThrottleType

Lua: `Enum.HousingThrottleType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `General` | 0 |
| `Decoration` | 1 |

### NeighborhoodFlags

Lua: `Enum.NeighborhoodFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PoolParent` | 1 |
| `OpenToPublic` | 2 |

### NeighborhoodInviteResult

Lua: `Enum.NeighborhoodInviteResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `DbError` | 1 |
| `RpcFailure` | 2 |
| `GenericFailure` | 3 |
| `Permission` | 4 |
| `Faction` | 5 |
| `PendingInvitation` | 6 |
| `InviteLimit` | 7 |
| `NotEnoughPlots` | 8 |
| `NotFound` | 9 |
| `TooManyRequests` | 10 |
| `AlreadyInNeighborhood` | 11 |

### NeighborhoodMapFlags

Lua: `Enum.NeighborhoodMapFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AlliancePurchasable` | 1 |
| `HordePurchasable` | 2 |
| `CanSystemGenerate` | 4 |

### RetroactiveDecorRewardFlags

Lua: `Enum.RetroactiveDecorRewardFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AllCriteriaRequired` | 1 |

### RoomConnectionType

Lua: `Enum.RoomConnectionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `All` | 1 |
