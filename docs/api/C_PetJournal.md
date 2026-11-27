# C_PetJournal

- **Present in:** all flavors
- **Namespace:** `C_PetJournal` (functions are called as `C_PetJournal.Name(...)`)
- **Blizzard system name(s):** PetJournalInfo
- **Source file(s):** `PetJournalInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearHoveredBattlePet](#c_petjournalclearhoveredbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearSearchFilter](#c_petjournalclearsearchfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DismissSummonedPet](#c_petjournaldismisssummonedpet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayIDByIndex](#c_petjournalgetdisplayidbyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayProbabilityByIndex](#c_petjournalgetdisplayprobabilitybyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNonBattlePetLinkByIndex](#c_petjournalgetnonbattlepetlinkbyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDisplays](#c_petjournalgetnumdisplays) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumPetsInJournal](#c_petjournalgetnumpetsinjournal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOwnedPetIDs](#c_petjournalgetownedpetids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetAbilityInfo](#c_petjournalgetpetabilityinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetAbilityListTable](#c_petjournalgetpetabilitylisttable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetInfoTableByPetID](#c_petjournalgetpetinfotablebypetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetInfoTableBySpeciesID](#c_petjournalgetpetinfotablebyspeciesid) | ✓ | ✓ | · | · | · |
| [GetPetLoadOutInfo](#c_petjournalgetpetloadoutinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPetSummonInfo](#c_petjournalgetpetsummoninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSearchFilter](#c_petjournalgetsearchfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasFavoritePets](#c_petjournalhasfavoritepets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCurrentlySummoned](#c_petjournaliscurrentlysummoned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingDefaultFilters](#c_petjournalisusingdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PetIsSummonable](#c_petjournalpetissummonable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PetUsesRandomDisplay](#c_petjournalpetusesrandomdisplay) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultFilters](#c_petjournalsetdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHoveredBattlePet](#c_petjournalsethoveredbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearchFilter](#c_petjournalsetsearchfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SpellTargetBattlePet](#c_petjournalspelltargetbattlepet) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_PetJournal.ClearHoveredBattlePet

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.ClearHoveredBattlePet()
```

### C_PetJournal.ClearSearchFilter

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.ClearSearchFilter()
```

### C_PetJournal.DismissSummonedPet

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.DismissSummonedPet(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetDisplayIDByIndex

**Versions:** all flavors `[FRETM]`

```lua
displayID = C_PetJournal.GetDisplayIDByIndex(speciesID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `displayID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetDisplayProbabilityByIndex

**Versions:** all flavors `[FRETM]`

```lua
displayProbability = C_PetJournal.GetDisplayProbabilityByIndex(speciesID, index)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `displayProbability` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNonBattlePetLinkByIndex

**Versions:** all flavors `[FRETM]`

```lua
link = C_PetJournal.GetNonBattlePetLinkByIndex(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNumDisplays

**Versions:** all flavors `[FRETM]`

```lua
numDisplays = C_PetJournal.GetNumDisplays(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `numDisplays` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetNumPetsInJournal

**Versions:** all flavors `[FRETM]`

```lua
maxAllowed, numPets = C_PetJournal.GetNumPetsInJournal(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `maxAllowed` | `number` |  |
| `numPets` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetOwnedPetIDs

**Versions:** all flavors `[FRETM]`

```lua
ownedPetIDs = C_PetJournal.GetOwnedPetIDs()
```

| Return | Type | Notes |
|---|---|---|
| `ownedPetIDs` | `WOWGUID[]` |  |

### C_PetJournal.GetPetAbilityInfo

**Versions:** all flavors `[FRETM]`

```lua
name, icon, petType = C_PetJournal.GetPetAbilityInfo(abilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `abilityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `petType` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetAbilityListTable

**Versions:** all flavors `[FRETM]`

```lua
info = C_PetJournal.GetPetAbilityListTable(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PetAbilityLevelInfo[]`](#petabilitylevelinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetInfoTableByPetID

**Versions:** all flavors `[FRETM]`

```lua
info = C_PetJournal.GetPetInfoTableByPetID(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PetJournalPetInfo`](#petjournalpetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetInfoTableBySpeciesID

**Versions:** Forever, Retail `[FR---]`

```lua
petInfo = C_PetJournal.GetPetInfoTableBySpeciesID(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `petInfo` | [`PetJournalPetInfo`](#petjournalpetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetLoadOutInfo

**Versions:** all flavors `[FRETM]`

```lua
petID, ability1ID, ability2ID, ability3ID, locked = C_PetJournal.GetPetLoadOutInfo(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID?` |  |
| `ability1ID` | `number` |  |
| `ability2ID` | `number` |  |
| `ability3ID` | `number` |  |
| `locked` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetPetSummonInfo

**Versions:** all flavors `[FRETM]`

```lua
isSummonable, error, errorText = C_PetJournal.GetPetSummonInfo(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isSummonable` | `bool` |  |
| `error` | [`PetJournalError`](#petjournalerror) |  |
| `errorText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.GetSearchFilter

**Versions:** all flavors `[FRETM]`

```lua
filterText = C_PetJournal.GetSearchFilter()
```

| Return | Type | Notes |
|---|---|---|
| `filterText` | `cstring` |  |

### C_PetJournal.HasFavoritePets

**Versions:** all flavors `[FRETM]`

```lua
hasFavorites = C_PetJournal.HasFavoritePets()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_PetJournal.IsCurrentlySummoned

**Versions:** all flavors `[FRETM]`

```lua
isSummoned = C_PetJournal.IsCurrentlySummoned(petID)
```

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isSummoned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.IsUsingDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
isUsingDefaultFilters = C_PetJournal.IsUsingDefaultFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_PetJournal.PetIsSummonable

**Versions:** all flavors `[FRETM]`

```lua
isSummonable = C_PetJournal.PetIsSummonable(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isSummonable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.PetUsesRandomDisplay

**Versions:** all flavors `[FRETM]`

```lua
usesRandomDisplay = C_PetJournal.PetUsesRandomDisplay(speciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `usesRandomDisplay` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SetDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.SetDefaultFilters()
```

### C_PetJournal.SetHoveredBattlePet

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.SetHoveredBattlePet(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SetSearchFilter

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.SetSearchFilter(filterText)
```

| Argument | Type | Notes |
|---|---|---|
| `filterText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PetJournal.SpellTargetBattlePet

**Versions:** all flavors `[FRETM]`

```lua
C_PetJournal.SpellTargetBattlePet(battlePetGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BATTLEPET_FORCE_NAME_DECLENSION](#battlepet_force_name_declension) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMPANION_LEARNED](#companion_learned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMPANION_UNLEARNED](#companion_unlearned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMPANION_UPDATE](#companion_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEW_PET_ADDED](#new_pet_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_AUTO_SLOTTED_PET](#pet_journal_auto_slotted_pet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_CAGE_FAILED](#pet_journal_cage_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_LIST_UPDATE](#pet_journal_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_NEW_BATTLE_SLOT](#pet_journal_new_battle_slot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_PETS_HEALED](#pet_journal_pets_healed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_PET_DELETED](#pet_journal_pet_deleted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_PET_RESTORED](#pet_journal_pet_restored) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_PET_REVOKED](#pet_journal_pet_revoked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_JOURNAL_TRAP_LEVEL_SET](#pet_journal_trap_level_set) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_SUMMONPETS_ACTION](#update_summonpets_action) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BATTLEPET_FORCE_NAME_DECLENSION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### COMPANION_LEARNED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMPANION_UNLEARNED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMPANION_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `companionType` | `cstring?` |  |

Flags: `SynchronousEvent`

### NEW_PET_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PET_JOURNAL_AUTO_SLOTTED_PET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slotIndex` | `number` |  |
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PET_JOURNAL_CAGE_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_JOURNAL_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### PET_JOURNAL_NEW_BATTLE_SLOT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_JOURNAL_PETS_HEALED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_JOURNAL_PET_DELETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PET_JOURNAL_PET_RESTORED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PET_JOURNAL_PET_REVOKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battlePetGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### PET_JOURNAL_TRAP_LEVEL_SET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `trapLevel` | `number` |  |

Flags: `SynchronousEvent`

### UPDATE_SUMMONPETS_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PetAbilityLevelInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `abilityID` | `number` |  |
| `level` | `number` |  |

### PetJournalError

Lua: `Enum.PetJournalError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PetIsDead` | 1 |
| `JournalIsLocked` | 2 |
| `InvalidFaction` | 3 |
| `NoFavoritesToSummon` | 4 |
| `NoValidRandomSummon` | 5 |

### PetJournalPetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `customName` | `cstring?` |  |
| `petLevel` | `number?` |  |
| `xp` | `number?` |  |
| `maxXP` | `number?` |  |
| `displayID` | `number?` |  |
| `isFavorite` | `bool?` |  |
| `icon` | `fileID` |  |
| `petType` | `luaIndex` |  |
| `creatureID` | `number` |  |
| `name` | `cstring?` |  |
| `sourceText` | `cstring` |  |
| `description` | `cstring` |  |
| `isWild` | `bool?` |  |
| `canBattle` | `bool` |  |
| `tradable` | `bool` |  |
| `unique` | `bool` |  |
| `obtainable` | `bool` |  |
| `canAttachToDecor` | `bool` |  |
| `creatureModelScale` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `speciesID` | `number` |  |
| `customName` | `string?` |  |
| `petLevel` | `number` |  |
| `xp` | `number` |  |
| `maxXP` | `number` |  |
| `displayID` | `number` |  |
| `isFavorite` | `bool` |  |
| `icon` | `fileID` |  |
| `petType` | `number` |  |
| `creatureID` | `number` |  |
| `name` | `string?` |  |
| `sourceText` | `string` |  |
| `description` | `string` |  |
| `isWild` | `bool` |  |
| `canBattle` | `bool` |  |
| `tradable` | `bool` |  |
| `unique` | `bool` |  |
| `obtainable` | `bool` |  |
