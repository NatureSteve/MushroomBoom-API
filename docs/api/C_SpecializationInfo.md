# C_SpecializationInfo

- **Present in:** all flavors
- **Namespace:** `C_SpecializationInfo` (functions are called as `C_SpecializationInfo.Name(...)`)
- **Blizzard system name(s):** SpecializationInfo
- **Source file(s):** `SpecializationInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanPlayerUsePVPTalentUI](#c_specializationinfocanplayerusepvptalentui) | ✓ | ✓ | · | · | · |
| [CanPlayerUseTalentSpecUI](#c_specializationinfocanplayerusetalentspecui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUseTalentUI](#c_specializationinfocanplayerusetalentui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveSpecGroup](#c_specializationinfogetactivespecgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllClassIDs](#c_specializationinfogetallclassids) | ✓ | ✓ | · | · | · |
| [GetAllSelectedPvpTalentIDs](#c_specializationinfogetallselectedpvptalentids) | ✓ | ✓ | · | · | · |
| [GetClassIDFromSpecID](#c_specializationinfogetclassidfromspecid) | ✓ | ✓ | · | · | · |
| [GetCombatConfigIDForSpecGroup](#c_specializationinfogetcombatconfigidforspecgroup) | ✓ | ✓ | · | · | · |
| [GetInspectSelectedPvpTalent](#c_specializationinfogetinspectselectedpvptalent) | ✓ | ✓ | · | · | · |
| [GetInspectSpecialization](#c_specializationinfogetinspectspecialization) | ✓ | ✓ | · | · | · |
| [GetNumSpecializationsForClassID](#c_specializationinfogetnumspecializationsforclassid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPvpTalentAlertStatus](#c_specializationinfogetpvptalentalertstatus) | ✓ | ✓ | · | · | · |
| [GetPvpTalentInfo](#c_specializationinfogetpvptalentinfo) | ✓ | ✓ | · | · | · |
| [GetPvpTalentSlotInfo](#c_specializationinfogetpvptalentslotinfo) | ✓ | ✓ | · | · | · |
| [GetPvpTalentSlotUnlockLevel](#c_specializationinfogetpvptalentslotunlocklevel) | ✓ | ✓ | · | · | · |
| [GetPvpTalentUnlockLevel](#c_specializationinfogetpvptalentunlocklevel) | ✓ | ✓ | · | · | · |
| [GetSpecIDs](#c_specializationinfogetspecids) | ✓ | ✓ | · | · | · |
| [GetSpecialization](#c_specializationinfogetspecialization) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecializationInfo](#c_specializationinfogetspecializationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecializationMasterySpells](#c_specializationinfogetspecializationmasteryspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellsDisplay](#c_specializationinfogetspellsdisplay) | ✓ | ✓ | · | · | · |
| [GetTalentInfo](#c_specializationinfogettalentinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPlayerEarnedATalentPoint](#c_specializationinfohasplayerearnedatalentpoint) | ✓ | ✓ | · | · | · |
| [IsInitialized](#c_specializationinfoisinitialized) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPvpTalentLocked](#c_specializationinfoispvptalentlocked) | ✓ | ✓ | · | · | · |
| [IsSpecSelectionEnabled](#c_specializationinfoisspecselectionenabled) | ✓ | ✓ | · | · | · |
| [MatchesCurrentSpecSet](#c_specializationinfomatchescurrentspecset) | ✓ | ✓ | · | · | · |
| [SetActiveSpecGroup](#c_specializationinfosetactivespecgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPetSpecialization](#c_specializationinfosetpetspecialization) | ✓ | ✓ | · | · | · |
| [SetPvpTalentLocked](#c_specializationinfosetpvptalentlocked) | ✓ | ✓ | · | · | · |
| [SetSpecialization](#c_specializationinfosetspecialization) | ✓ | ✓ | · | · | · |

### C_SpecializationInfo.CanPlayerUsePVPTalentUI

**Versions:** Forever, Retail `[FR---]`

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUsePVPTalentUI()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.CanPlayerUseTalentSpecUI

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUseTalentSpecUI()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.CanPlayerUseTalentUI

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_SpecializationInfo.CanPlayerUseTalentUI()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_SpecializationInfo.GetActiveSpecGroup

**Versions:** all flavors `[FRETM]`

```lua
groupIndex = C_SpecializationInfo.GetActiveSpecGroup(isInspect?, isPet?)
```

| Argument | Type | Notes |
|---|---|---|
| `isInspect` | `bool?` |  |
| `isPet` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetAllClassIDs

**Versions:** Forever, Retail `[FR---]`

```lua
allClassIDs = C_SpecializationInfo.GetAllClassIDs()
```

| Return | Type | Notes |
|---|---|---|
| `allClassIDs` | `number[]` |  |

### C_SpecializationInfo.GetAllSelectedPvpTalentIDs

**Versions:** Forever, Retail `[FR---]`

```lua
selectedPvpTalentIDs = C_SpecializationInfo.GetAllSelectedPvpTalentIDs()
```

| Return | Type | Notes |
|---|---|---|
| `selectedPvpTalentIDs` | `number[]` |  |

### C_SpecializationInfo.GetClassIDFromSpecID

**Versions:** Forever, Retail `[FR---]`

```lua
classID = C_SpecializationInfo.GetClassIDFromSpecID(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `classID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetCombatConfigIDForSpecGroup

**Versions:** Forever, Retail `[FR---]`

```lua
configID = C_SpecializationInfo.GetCombatConfigIDForSpecGroup(groupIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `configID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetInspectSelectedPvpTalent

**Versions:** Forever, Retail `[FR---]`

```lua
selectedTalentID = C_SpecializationInfo.GetInspectSelectedPvpTalent(inspectedUnit, talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inspectedUnit` | `UnitToken` |  |
| `talentIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `selectedTalentID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetInspectSpecialization

**Versions:** Forever, Retail `[FR---]`

```lua
specializationID = C_SpecializationInfo.GetInspectSpecialization(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

Flags: `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetNumSpecializationsForClassID

**Versions:** all flavors `[FRETM]`

```lua
specCount = C_SpecializationInfo.GetNumSpecializationsForClassID(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentAlertStatus

**Versions:** Forever, Retail `[FR---]`

```lua
hasUnspentSlot, hasNewTalent = C_SpecializationInfo.GetPvpTalentAlertStatus()
```

| Return | Type | Notes |
|---|---|---|
| `hasUnspentSlot` | `bool` |  |
| `hasNewTalent` | `bool` |  |

### C_SpecializationInfo.GetPvpTalentInfo

**Versions:** Forever, Retail `[FR---]`

```lua
talentInfo = C_SpecializationInfo.GetPvpTalentInfo(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `talentInfo` | [`PvpTalentInfo?`](#pvptalentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentSlotInfo

**Versions:** Forever, Retail `[FR---]`

```lua
slotInfo = C_SpecializationInfo.GetPvpTalentSlotInfo(talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `slotInfo` | [`PvpTalentSlotInfo?`](#pvptalentslotinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentSlotUnlockLevel

**Versions:** Forever, Retail `[FR---]`

```lua
requiredLevel = C_SpecializationInfo.GetPvpTalentSlotUnlockLevel(talentIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `talentIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `requiredLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetPvpTalentUnlockLevel

**Versions:** Forever, Retail `[FR---]`

```lua
requiredLevel = C_SpecializationInfo.GetPvpTalentUnlockLevel(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `requiredLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecIDs

**Versions:** Forever, Retail `[FR---]`

```lua
specIDs = C_SpecializationInfo.GetSpecIDs(specSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `specSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecialization

**Versions:** all flavors `[FRETM]`

```lua
specializationIndex = C_SpecializationInfo.GetSpecialization(isInspect?, isPet?, specGroupIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `isInspect` | `bool?` |  |
| `isPet` | `bool?` |  |
| `specGroupIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecializationInfo

**Versions:** all flavors `[FRETM]`

```lua
specId, name, description, icon, role, primaryStat, pointsSpent, background, previewPointsSpent, isUnlocked = C_SpecializationInfo.GetSpecializationInfo(specializationIndex, isInspect, isPet, inspectTarget?, sex?, groupIndex?, classID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool` | default `False` |
| `isPet` | `bool` | default `False` |
| `inspectTarget` | `string?` |  |
| `sex` | `number?` |  |
| `groupIndex` | `luaIndex?` |  |
| `classID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `specId` | `number` | default `0` |
| `name` | `string?` |  |
| `description` | `string?` |  |
| `icon` | `fileID?` |  |
| `role` | `string?` |  |
| `primaryStat` | `luaIndex?` |  |
| `pointsSpent` | `number` | default `0` |
| `background` | `string?` |  |
| `previewPointsSpent` | `number` | default `0` |
| `isUnlocked` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpecializationMasterySpells

**Versions:** all flavors `[FRETM]`

```lua
spellIDs = C_SpecializationInfo.GetSpecializationMasterySpells(specializationIndex, isInspect?, isPet?)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool?` |  |
| `isPet` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetSpellsDisplay

**Versions:** Forever, Retail `[FR---]`

```lua
spellID = C_SpecializationInfo.GetSpellsDisplay(specializationID)
```

| Argument | Type | Notes |
|---|---|---|
| `specializationID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.GetTalentInfo

**Versions:** all flavors `[FRETM]`

```lua
result = C_SpecializationInfo.GetTalentInfo(query)
```

| Argument | Type | Notes |
|---|---|---|
| `query` | [`TalentInfoQuery`](#talentinfoquery) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`TalentInfoResult?`](#talentinforesult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.HasPlayerEarnedATalentPoint

**Versions:** Forever, Retail `[FR---]`

```lua
hasEarned = C_SpecializationInfo.HasPlayerEarnedATalentPoint()
```

| Return | Type | Notes |
|---|---|---|
| `hasEarned` | `bool` |  |

### C_SpecializationInfo.IsInitialized

**Versions:** all flavors `[FRETM]`

```lua
isSpecializationDataInitialized = C_SpecializationInfo.IsInitialized()
```

| Return | Type | Notes |
|---|---|---|
| `isSpecializationDataInitialized` | `bool` |  |

### C_SpecializationInfo.IsPvpTalentLocked

**Versions:** Forever, Retail `[FR---]`

```lua
locked = C_SpecializationInfo.IsPvpTalentLocked(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.IsSpecSelectionEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
enabled = C_SpecializationInfo.IsSpecSelectionEnabled(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.MatchesCurrentSpecSet

**Versions:** Forever, Retail `[FR---]`

```lua
matches = C_SpecializationInfo.MatchesCurrentSpecSet(specSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `specSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetActiveSpecGroup

**Versions:** all flavors `[FRETM]`

```lua
C_SpecializationInfo.SetActiveSpecGroup(groupIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetPetSpecialization

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpecializationInfo.SetPetSpecialization(specIndex, petNumber?)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |
| `petNumber` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetPvpTalentLocked

**Versions:** Forever, Retail `[FR---]`

```lua
C_SpecializationInfo.SetPvpTalentLocked(talentID, locked)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `locked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SpecializationInfo.SetSpecialization

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_SpecializationInfo.SetSpecialization(specIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVE_TALENT_GROUP_CHANGED](#active_talent_group_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_PET_UNLEARN](#confirm_pet_unlearn) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_TALENT_WIPE](#confirm_talent_wipe) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_SPECIALIZATION_CHANGED](#pet_specialization_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEARN_PVP_TALENT_FAILED](#player_learn_pvp_talent_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEARN_TALENT_FAILED](#player_learn_talent_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_PVP_TALENT_UPDATE](#player_pvp_talent_update) | ✓ | ✓ | · | · | · |
| [PLAYER_TALENT_UPDATE](#player_talent_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SPEC_INVOLUNTARILY_CHANGED](#spec_involuntarily_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TALENTS_INVOLUNTARILY_RESET](#talents_involuntarily_reset) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACTIVE_TALENT_GROUP_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `curr` | `number` |  |
| `prev` | `number` |  |

Flags: `SynchronousEvent`

### CONFIRM_PET_UNLEARN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `cost` | `number` |  |

Flags: `SynchronousEvent`

### CONFIRM_TALENT_WIPE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `respecType` | `number` |  |

Flags: `SynchronousEvent`

### PET_SPECIALIZATION_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_LEARN_PVP_TALENT_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_LEARN_TALENT_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_PVP_TALENT_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_TALENT_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SPEC_INVOLUNTARILY_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isPet` | `bool` |  |

Flags: `SynchronousEvent`

### TALENTS_INVOLUNTARILY_RESET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isPetTalents` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PvpTalentInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
| `selected` | `bool` |  |
| `available` | `bool` |  |
| `spellID` | `number` |  |
| `unlocked` | `bool` |  |
| `known` | `bool` |  |
| `grantedByAura` | `bool` |  |
| `dependenciesUnmet` | `bool` |  |
| `dependenciesUnmetReason` | `string?` |  |

### PvpTalentSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `level` | `number` |  |
| `selectedTalentID` | `number?` |  |
| `availableTalentIDs` | `number[]` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |
| `selectedTalentID` | `number?` |  |
| `availableTalentIDs` | `number[]` |  |

### SpecializationInfoOutput

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `specId` | `number` | default `0` |
| `name` | `string?` |  |
| `description` | `string?` |  |
| `icon` | `fileID?` |  |
| `role` | `string?` |  |
| `primaryStat` | `luaIndex?` |  |
| `pointsSpent` | `number` | default `0` |
| `background` | `string?` |  |
| `previewPointsSpent` | `number` | default `0` |
| `isUnlocked` | `bool` | default `True` |

### SpecializationInfoQuery

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `specializationIndex` | `luaIndex` |  |
| `isInspect` | `bool` | default `False` |
| `isPet` | `bool` | default `False` |
| `inspectTarget` | `string?` |  |
| `sex` | `number?` |  |
| `groupIndex` | `luaIndex?` |  |
| `classID` | `number?` |  |

### TalentInfoQuery

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `groupIndex` | `luaIndex?` |  |
| `isInspect` | `bool` | default `False` |
| `tier` | `luaIndex?` |  |
| `column` | `luaIndex?` |  |
| `target` | `UnitToken?` |  |
| `specializationIndex` | `luaIndex?` |  |
| `talentIndex` | `luaIndex?` |  |
| `isPet` | `bool` | default `False` |

### TalentInfoResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` | default `0` |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `tier` | `luaIndex` |  |
| `column` | `luaIndex` |  |
| `selected` | `bool` | default `False` |
| `available` | `bool` | default `False` |
| `spellID` | `number` | default `0` |
| `isPVPTalentUnlocked` | `bool` | default `False` |
| `known` | `bool` | default `False` |
| `grantedByAura` | `bool` | default `False` |
| `rank` | `luaIndex` |  |
| `maxRank` | `luaIndex` |  |
| `meetsPrereq` | `bool` | default `False` |
| `previewRank` | `luaIndex` |  |
| `meetsPreviewPrereq` | `bool` | default `False` |
| `isExceptional` | `bool` | default `False` |
| `hasGoldBorder` | `bool` | default `False` |
