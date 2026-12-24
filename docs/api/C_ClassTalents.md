# C_ClassTalents

- **Present in:** Forever, Retail
- **Namespace:** `C_ClassTalents` (functions are called as `C_ClassTalents.Name(...)`)
- **Blizzard system name(s):** ClassTalents
- **Source file(s):** `ClassTalentsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanChangeTalents](#c_classtalentscanchangetalents) | ✓ | ✓ | · | · | · |
| [CanCreateNewConfig](#c_classtalentscancreatenewconfig) | ✓ | ✓ | · | · | · |
| [CanEditTalents](#c_classtalentscanedittalents) | ✓ | ✓ | · | · | · |
| [CommitConfig](#c_classtalentscommitconfig) | ✓ | ✓ | · | · | · |
| [DeleteConfig](#c_classtalentsdeleteconfig) | ✓ | ✓ | · | · | · |
| [GetActiveConfigID](#c_classtalentsgetactiveconfigid) | ✓ | ✓ | · | · | · |
| [GetActiveHeroTalentSpec](#c_classtalentsgetactiveherotalentspec) | ✓ | ✓ | · | · | · |
| [GetConfigIDsBySpecID](#c_classtalentsgetconfigidsbyspecid) | ✓ | ✓ | · | · | · |
| [GetHasStarterBuild](#c_classtalentsgethasstarterbuild) | ✓ | ✓ | · | · | · |
| [GetHeroTalentSpecsForClassSpec](#c_classtalentsgetherotalentspecsforclassspec) | ✓ | ✓ | · | · | · |
| [GetLastSelectedSavedConfigID](#c_classtalentsgetlastselectedsavedconfigid) | ✓ | ✓ | · | · | · |
| [GetNextStarterBuildPurchase](#c_classtalentsgetnextstarterbuildpurchase) | ✓ | ✓ | · | · | · |
| [GetStarterBuildActive](#c_classtalentsgetstarterbuildactive) | ✓ | ✓ | · | · | · |
| [GetTraitTreeForSpec](#c_classtalentsgettraittreeforspec) | ✓ | ✓ | · | · | · |
| [HasUnspentHeroTalentPoints](#c_classtalentshasunspentherotalentpoints) | ✓ | ✓ | · | · | · |
| [HasUnspentTalentPoints](#c_classtalentshasunspenttalentpoints) | ✓ | ✓ | · | · | · |
| [ImportLoadout](#c_classtalentsimportloadout) | ✓ | ✓ | · | · | · |
| [InitializeViewLoadout](#c_classtalentsinitializeviewloadout) | ✓ | ✓ | · | · | · |
| [IsConfigPopulated](#c_classtalentsisconfigpopulated) | ✓ | ✓ | · | · | · |
| [LoadConfig](#c_classtalentsloadconfig) | ✓ | ✓ | · | · | · |
| [RenameConfig](#c_classtalentsrenameconfig) | ✓ | ✓ | · | · | · |
| [RequestNewConfig](#c_classtalentsrequestnewconfig) | ✓ | ✓ | · | · | · |
| [SaveConfig](#c_classtalentssaveconfig) | ✓ | ✓ | · | · | · |
| [SetStarterBuildActive](#c_classtalentssetstarterbuildactive) | ✓ | ✓ | · | · | · |
| [SetUsesSharedActionBars](#c_classtalentssetusessharedactionbars) | ✓ | ✓ | · | · | · |
| [SwitchToLoadoutByIndex](#c_classtalentsswitchtoloadoutbyindex) | ✓ | ✓ | · | · | · |
| [SwitchToLoadoutByName](#c_classtalentsswitchtoloadoutbyname) | ✓ | ✓ | · | · | · |
| [SwitchToSpecializationByIndex](#c_classtalentsswitchtospecializationbyindex) | ✓ | ✓ | · | · | · |
| [SwitchToSpecializationByName](#c_classtalentsswitchtospecializationbyname) | ✓ | ✓ | · | · | · |
| [UpdateLastSelectedSavedConfigID](#c_classtalentsupdatelastselectedsavedconfigid) | ✓ | ✓ | · | · | · |
| [ViewLoadout](#c_classtalentsviewloadout) | ✓ | ✓ | · | · | · |

### C_ClassTalents.CanChangeTalents

**Versions:** Forever, Retail `[FR---]`

```lua
canChange, canAdd, changeError = C_ClassTalents.CanChangeTalents()
```

> Returns true only if the player has staged changes and can commit their talents in their current state.

| Return | Type | Notes |
|---|---|---|
| `canChange` | `bool` |  |
| `canAdd` | `bool` |  |
| `changeError` | `string?` |  |

### C_ClassTalents.CanCreateNewConfig

**Versions:** Forever, Retail `[FR---]`

```lua
canCreate = C_ClassTalents.CanCreateNewConfig()
```

| Return | Type | Notes |
|---|---|---|
| `canCreate` | `bool` |  |

### C_ClassTalents.CanEditTalents

**Versions:** Forever, Retail `[FR---]`

```lua
canEdit, changeError = C_ClassTalents.CanEditTalents()
```

> Returns true if the player could switch talents if they staged a proper loadout.

| Return | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |
| `changeError` | `cstring` |  |

### C_ClassTalents.CommitConfig

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.CommitConfig(savedConfigID?)
```

| Argument | Type | Notes |
|---|---|---|
| `savedConfigID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.DeleteConfig

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.DeleteConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetActiveConfigID

**Versions:** Forever, Retail `[FR---]`

```lua
activeConfigID = C_ClassTalents.GetActiveConfigID()
```

| Return | Type | Notes |
|---|---|---|
| `activeConfigID` | `number?` |  |

### C_ClassTalents.GetActiveHeroTalentSpec

**Versions:** Forever, Retail `[FR---]`

```lua
heroSpecID = C_ClassTalents.GetActiveHeroTalentSpec()
```

> Returns the SubTreeID of the player's active Hero Talent Specialization SubTree.

| Return | Type | Notes |
|---|---|---|
| `heroSpecID` | `number?` | SubTreeID of the player's active Hero Talent Specialization or nil if no Specialization is active. |

### C_ClassTalents.GetConfigIDsBySpecID

**Versions:** Forever, Retail `[FR---]`

```lua
configIDs = C_ClassTalents.GetConfigIDsBySpecID(specID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `configIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetHasStarterBuild

**Versions:** Forever, Retail `[FR---]`

```lua
hasStarterBuild = C_ClassTalents.GetHasStarterBuild()
```

| Return | Type | Notes |
|---|---|---|
| `hasStarterBuild` | `bool` |  |

### C_ClassTalents.GetHeroTalentSpecsForClassSpec

**Versions:** Forever, Retail `[FR---]`

```lua
subTreeIDs, requiredPlayerLevel = C_ClassTalents.GetHeroTalentSpecsForClassSpec(configID?, classSpecID?)
```

> Returns the SubTreeIDs of the Hero Talent Specializations available to a Class Specialization and config; Returns nothing if none available

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number?` | If not supplied, defaults to the player's active config |
| `classSpecID` | `number?` | If not supplied, defaults to the player's active spec |

| Return | Type | Notes |
|---|---|---|
| `subTreeIDs` | `number[]?` | SubTreeIDs of each Hero Talent Specialization |
| `requiredPlayerLevel` | `number?` | The player level at which one of the Hero Talent Specializations can be activated |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetLastSelectedSavedConfigID

**Versions:** Forever, Retail `[FR---]`

```lua
configID = C_ClassTalents.GetLastSelectedSavedConfigID(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.GetNextStarterBuildPurchase

**Versions:** Forever, Retail `[FR---]`

```lua
nodeID, entryID = C_ClassTalents.GetNextStarterBuildPurchase()
```

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number?` |  |
| `entryID` | `number?` |  |

### C_ClassTalents.GetStarterBuildActive

**Versions:** Forever, Retail `[FR---]`

```lua
isActive = C_ClassTalents.GetStarterBuildActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### C_ClassTalents.GetTraitTreeForSpec

**Versions:** Forever, Retail `[FR---]`

```lua
treeID = C_ClassTalents.GetTraitTreeForSpec(specID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `treeID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.HasUnspentHeroTalentPoints

**Versions:** Forever, Retail `[FR---]`

```lua
hasUnspentPoints, numHeroPoints = C_ClassTalents.HasUnspentHeroTalentPoints()
```

> Returns whether the player has any unspent talent points in their active hero talent tree. If hasUnspentPoints is true, numHeroPoints will be greater than zero.

| Return | Type | Notes |
|---|---|---|
| `hasUnspentPoints` | `bool` |  |
| `numHeroPoints` | `number` |  |

### C_ClassTalents.HasUnspentTalentPoints

**Versions:** Forever, Retail `[FR---]`

```lua
hasUnspentPoints, numClassPoints, numSpecPoints = C_ClassTalents.HasUnspentTalentPoints()
```

> Returns whether the player has any unspent talent points in their class or spec talent trees. If hasUnspentPoints is true, the number of unspent points for at least one of the trees will be greater than zero. Hero talent points are not included by this function.

| Return | Type | Notes |
|---|---|---|
| `hasUnspentPoints` | `bool` |  |
| `numClassPoints` | `number` |  |
| `numSpecPoints` | `number` |  |

### C_ClassTalents.ImportLoadout

**Versions:** Forever, Retail `[FR---]`

```lua
success, importError = C_ClassTalents.ImportLoadout(configID, entries, name, importString?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `entries` | [`ImportLoadoutEntryInfo[]`](#importloadoutentryinfo) |  |
| `name` | `string` |  |
| `importString` | `string?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `importError` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.InitializeViewLoadout

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.InitializeViewLoadout(specID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.IsConfigPopulated

**Versions:** Forever, Retail `[FR---]`

```lua
isPopulated = C_ClassTalents.IsConfigPopulated(configID)
```

> New configs may or may not be populated and ready to load immediately after creation. Avoid calling for configs intentionally created empty.

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPopulated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.LoadConfig

**Versions:** Forever, Retail `[FR---]`

```lua
result, changeError, newLearnedNodeIDs = C_ClassTalents.LoadConfig(configID, autoApply)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `autoApply` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`LoadConfigResult`](#loadconfigresult) |  |
| `changeError` | `string?` |  |
| `newLearnedNodeIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.RenameConfig

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.RenameConfig(configID, name)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `name` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.RequestNewConfig

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.RequestNewConfig(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SaveConfig

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.SaveConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SetStarterBuildActive

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_ClassTalents.SetStarterBuildActive(active)
```

| Argument | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`LoadConfigResult`](#loadconfigresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SetUsesSharedActionBars

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.SetUsesSharedActionBars(configID, usesShared)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `usesShared` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToLoadoutByIndex

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.SwitchToLoadoutByIndex(loadoutIndex)
```

> Loads loadout for the current specialization by dropdown index. Indices start at 1.

| Argument | Type | Notes |
|---|---|---|
| `loadoutIndex` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToLoadoutByName

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.SwitchToLoadoutByName(loadoutName)
```

> Loads loadout for the current specialization by name. Loads the first one found in the case of duplicate names.

| Argument | Type | Notes |
|---|---|---|
| `loadoutName` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToSpecializationByIndex

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.SwitchToSpecializationByIndex(specIndex)
```

> Activates specialization for the current class by index in the order within the Specializations tab. Indices start at 1.

| Argument | Type | Notes |
|---|---|---|
| `specIndex` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.SwitchToSpecializationByName

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.SwitchToSpecializationByName(specName)
```

> Activates specialization for the current class by spec name.

| Argument | Type | Notes |
|---|---|---|
| `specName` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.UpdateLastSelectedSavedConfigID

**Versions:** Forever, Retail `[FR---]`

```lua
C_ClassTalents.UpdateLastSelectedSavedConfigID(specID, configID?)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `configID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ClassTalents.ViewLoadout

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ClassTalents.ViewLoadout(entries, importString?)
```

| Argument | Type | Notes |
|---|---|---|
| `entries` | [`ImportLoadoutEntryInfo[]`](#importloadoutentryinfo) |  |
| `importString` | `string?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVE_COMBAT_CONFIG_CHANGED](#active_combat_config_changed) | ✓ | ✓ | · | · | · |
| [CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX](#class_talents_switch_to_loadout_by_index) | ✓ | ✓ | · | · | · |
| [CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME](#class_talents_switch_to_loadout_by_name) | ✓ | ✓ | · | · | · |
| [CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX](#class_talents_switch_to_specialization_by_index) | ✓ | ✓ | · | · | · |
| [CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME](#class_talents_switch_to_specialization_by_name) | ✓ | ✓ | · | · | · |
| [SELECTED_LOADOUT_CHANGED](#selected_loadout_changed) | ✓ | ✓ | · | · | · |
| [SPECIALIZATION_CHANGE_CAST_FAILED](#specialization_change_cast_failed) | ✓ | ✓ | · | · | · |
| [STARTER_BUILD_ACTIVATION_FAILED](#starter_build_activation_failed) | ✓ | ✓ | · | · | · |

### ACTIVE_COMBAT_CONFIG_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent`

### CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_INDEX

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `loadoutIndex` | `number` |  |

Flags: `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` works.**

### CLASS_TALENTS_SWITCH_TO_LOADOUT_BY_NAME

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `loadoutName` | `cstring` |  |

Flags: `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` works.**

### CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_INDEX

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `specIndex` | `number` |  |

Flags: `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` works.**

### CLASS_TALENTS_SWITCH_TO_SPECIALIZATION_BY_NAME

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `specName` | `cstring` |  |

Flags: `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` fails with "unknown event", `RegisterEventCallback` works.**

### SELECTED_LOADOUT_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SPECIALIZATION_CHANGE_CAST_FAILED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### STARTER_BUILD_ACTIVATION_FAILED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ImportLoadoutEntryInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `ranksGranted` | `number` |  |
| `ranksPurchased` | `number` |  |
| `selectionEntryID` | `number` |  |

### LoadConfigResult

Lua: `Enum.LoadConfigResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Error` | 0 |
| `NoChangesNecessary` | 1 |
| `LoadInProgress` | 2 |
| `Ready` | 3 |
