# C_StableInfo

- **Present in:** all flavors
- **Namespace:** `C_StableInfo` (functions are called as `C_StableInfo.Name(...)`)
- **Blizzard system name(s):** StableInfo
- **Source file(s):** `StableInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BuyStableSlot](#c_stableinfobuystableslot) | ✓ | · | · | · | · |
| [ClosePetStables](#c_stableinfoclosepetstables) | ✓ | ✓ | · | · | · |
| [GetActivePetList](#c_stableinfogetactivepetlist) | ✓ | ✓ | · | · | · |
| [GetAvailablePetSpecInfos](#c_stableinfogetavailablepetspecinfos) | ✓ | ✓ | · | · | · |
| [GetNextStableSlotCost](#c_stableinfogetnextstableslotcost) | ✓ | · | · | · | · |
| [GetNumActivePets](#c_stableinfogetnumactivepets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumStablePets](#c_stableinfogetnumstablepets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumStableSlots](#c_stableinfogetnumstableslots) | ✓ | · | · | · | · |
| [GetStablePetFoodTypes](#c_stableinfogetstablepetfoodtypes) | ✓ | ✓ | · | · | · |
| [GetStablePetInfo](#c_stableinfogetstablepetinfo) | ✓ | ✓ | · | · | · |
| [GetStabledPetList](#c_stableinfogetstabledpetlist) | ✓ | ✓ | · | · | · |
| [IsAtStableMaster](#c_stableinfoisatstablemaster) | ✓ | ✓ | · | · | · |
| [IsBonusPetSlotAvailable](#c_stableinfoisbonuspetslotavailable) | ✓ | ✓ | · | · | · |
| [IsPetFavorite](#c_stableinfoispetfavorite) | ✓ | ✓ | · | · | · |
| [PickupStablePet](#c_stableinfopickupstablepet) | ✓ | ✓ | · | · | · |
| [SetPetFavorite](#c_stableinfosetpetfavorite) | ✓ | ✓ | · | · | · |
| [SetPetSlot](#c_stableinfosetpetslot) | ✓ | ✓ | · | · | · |

### C_StableInfo.BuyStableSlot

**Versions:** Forever `[F----]`

```lua
C_StableInfo.BuyStableSlot()
```

### C_StableInfo.ClosePetStables

**Versions:** Forever, Retail `[FR---]`

```lua
C_StableInfo.ClosePetStables()
```

### C_StableInfo.GetActivePetList

**Versions:** Forever, Retail `[FR---]`

```lua
activePets = C_StableInfo.GetActivePetList()
```

| Return | Type | Notes |
|---|---|---|
| `activePets` | [`PetInfo[]`](#petinfo) |  |

### C_StableInfo.GetAvailablePetSpecInfos

**Versions:** Forever, Retail `[FR---]`

```lua
petSpecInfos = C_StableInfo.GetAvailablePetSpecInfos()
```

| Return | Type | Notes |
|---|---|---|
| `petSpecInfos` | [`PetSpecInfo[]`](#petspecinfo) |  |

### C_StableInfo.GetNextStableSlotCost

**Versions:** Forever `[F----]`

```lua
cost = C_StableInfo.GetNextStableSlotCost()
```

| Return | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

### C_StableInfo.GetNumActivePets

**Versions:** all flavors `[FRETM]`

```lua
numActivePets = C_StableInfo.GetNumActivePets()
```

| Return | Type | Notes |
|---|---|---|
| `numActivePets` | `number` |  |

### C_StableInfo.GetNumStablePets

**Versions:** all flavors `[FRETM]`

```lua
numStablePets = C_StableInfo.GetNumStablePets()
```

| Return | Type | Notes |
|---|---|---|
| `numStablePets` | `number` |  |

### C_StableInfo.GetNumStableSlots

**Versions:** Forever `[F----]`

```lua
numSlots = C_StableInfo.GetNumStableSlots()
```

| Return | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

### C_StableInfo.GetStablePetFoodTypes

**Versions:** Forever, Retail `[FR---]`

```lua
foodTypes = C_StableInfo.GetStablePetFoodTypes(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `foodTypes` | `string[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.GetStablePetInfo

**Versions:** Forever, Retail `[FR---]`

```lua
petInfo = C_StableInfo.GetStablePetInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `petInfo` | [`PetInfo?`](#petinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.GetStabledPetList

**Versions:** Forever, Retail `[FR---]`

```lua
stabledPets = C_StableInfo.GetStabledPetList()
```

| Return | Type | Notes |
|---|---|---|
| `stabledPets` | [`PetInfo[]`](#petinfo) |  |

### C_StableInfo.IsAtStableMaster

**Versions:** Forever, Retail `[FR---]`

```lua
isAtStableMaster = C_StableInfo.IsAtStableMaster()
```

| Return | Type | Notes |
|---|---|---|
| `isAtStableMaster` | `bool` |  |

### C_StableInfo.IsBonusPetSlotAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
isAvailable = C_StableInfo.IsBonusPetSlotAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_StableInfo.IsPetFavorite

**Versions:** Forever, Retail `[FR---]`

```lua
isFavorite = C_StableInfo.IsPetFavorite(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.PickupStablePet

**Versions:** Forever, Retail `[FR---]`

```lua
C_StableInfo.PickupStablePet(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.SetPetFavorite

**Versions:** Forever, Retail `[FR---]`

```lua
C_StableInfo.SetPetFavorite(slot, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_StableInfo.SetPetSlot

**Versions:** Forever, Retail `[FR---]`

```lua
C_StableInfo.SetPetSlot(index, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PET_INFO_UPDATE](#pet_info_update) | ✓ | ✓ | · | · | · |
| [PET_STABLE_CLOSED](#pet_stable_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_STABLE_FAVORITES_UPDATED](#pet_stable_favorites_updated) | ✓ | ✓ | · | · | · |
| [PET_STABLE_SHOW](#pet_stable_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_STABLE_UPDATE](#pet_stable_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_STABLE_UPDATE_PAPERDOLL](#pet_stable_update_paperdoll) | · | · | ✓ | ✓ | ✓ |

### PET_INFO_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### PET_STABLE_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_STABLE_FAVORITES_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PET_STABLE_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_STABLE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_STABLE_UPDATE_PAPERDOLL

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PetInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `slotID` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `string` |  |
| `level` | `number` |  |
| `familyName` | `string` |  |
| `specialization` | `string` |  |
| `type` | `string` |  |
| `petAbilities` | `number[]` |  |
| `specAbilities` | `number[]` |  |
| `displayID` | `number` |  |
| `isFavorite` | `bool` |  |
| `isExotic` | `bool` |  |
| `uiModelSceneID` | `number` | default `718` |
| `petNumber` | `number` |  |
| `creatureID` | `number` |  |
| `specID` | `number` |  |
| `loyaltyLevel` | `number` |  |
| `loyaltyName` | `string` |  |
| `happinessLevel` | `number` |  |
| `experience` | `number` |  |
| `experienceNeeded` | `number` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `slotID` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `string` |  |
| `level` | `number` |  |
| `familyName` | `string` |  |
| `specialization` | `string` |  |
| `type` | `string` |  |
| `petAbilities` | `number[]` |  |
| `specAbilities` | `number[]` |  |
| `displayID` | `number` |  |
| `isFavorite` | `bool` |  |
| `isExotic` | `bool` |  |
| `uiModelSceneID` | `number` | default `718` |
| `petNumber` | `number` |  |
| `creatureID` | `number` |  |
| `specID` | `number` |  |

### PetSpecInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `specIndex` | `luaIndex` |  |
| `specializationName` | `string` |  |
