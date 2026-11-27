# C_ScenarioInfo

- **Present in:** all flavors
- **Namespace:** `C_ScenarioInfo` (functions are called as `C_ScenarioInfo.Name(...)`)
- **Blizzard system name(s):** ScenarioInfo
- **Source file(s):** `ScenarioInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCriteriaInfo](#c_scenarioinfogetcriteriainfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCriteriaInfoByStep](#c_scenarioinfogetcriteriainfobystep) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayInfo](#c_scenarioinfogetdisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJailersTowerTypeString](#c_scenarioinfogetjailerstowertypestring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioIconInfo](#c_scenarioinfogetscenarioiconinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioInfo](#c_scenarioinfogetscenarioinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioStepInfo](#c_scenarioinfogetscenariostepinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTieredEntranceActiveSpells](#c_scenarioinfogettieredentranceactivespells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitCriteriaProgressValues](#c_scenarioinfogetunitcriteriaprogressvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsTieredEntranceScenario](#c_scenarioinfoistieredentrancescenario) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ScenarioInfo.GetCriteriaInfo

**Versions:** all flavors `[FRETM]`

```lua
scenarioCriteriaInfo = C_ScenarioInfo.GetCriteriaInfo(criteriaIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `criteriaIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scenarioCriteriaInfo` | [`ScenarioCriteriaInfo`](#scenariocriteriainfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetCriteriaInfoByStep

**Versions:** all flavors `[FRETM]`

```lua
scenarioCriteriaInfo = C_ScenarioInfo.GetCriteriaInfoByStep(stepID, criteriaIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `stepID` | `number` |  |
| `criteriaIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scenarioCriteriaInfo` | [`ScenarioCriteriaInfo`](#scenariocriteriainfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_ScenarioInfo.GetDisplayInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ScenarioDisplayInfo`](#scenariodisplayinfo) |  |

Flags: `MayReturnNothing`

### C_ScenarioInfo.GetJailersTowerTypeString

**Versions:** all flavors `[FRETM]`

```lua
typeString = C_ScenarioInfo.GetJailersTowerTypeString(runType)
```

| Argument | Type | Notes |
|---|---|---|
| `runType` | [`JailersTowerType`](#jailerstowertype) |  |

| Return | Type | Notes |
|---|---|---|
| `typeString` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetScenarioIconInfo

**Versions:** all flavors `[FRETM]`

```lua
scenarioInfos = C_ScenarioInfo.GetScenarioIconInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scenarioInfos` | [`ScenarioIconInfo[]`](#scenarioiconinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetScenarioInfo

**Versions:** all flavors `[FRETM]`

```lua
scenarioInfo = C_ScenarioInfo.GetScenarioInfo()
```

| Return | Type | Notes |
|---|---|---|
| `scenarioInfo` | [`ScenarioInformation`](#scenarioinformation) |  |

Flags: `MayReturnNothing`

### C_ScenarioInfo.GetScenarioStepInfo

**Versions:** all flavors `[FRETM]`

```lua
scenarioStepInfo = C_ScenarioInfo.GetScenarioStepInfo(scenarioStepID?)
```

| Argument | Type | Notes |
|---|---|---|
| `scenarioStepID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `scenarioStepInfo` | [`ScenarioStepInfo`](#scenariostepinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.GetTieredEntranceActiveSpells

**Versions:** all flavors `[FRETM]`

```lua
spellIDs = C_ScenarioInfo.GetTieredEntranceActiveSpells()
```

> Returns list of active challenge spells if inside a tiered entrance scenario

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]?` |  |

### C_ScenarioInfo.GetUnitCriteriaProgressValues

**Versions:** all flavors `[FRETM]`

```lua
actualValue, percentValue, percentValueString = C_ScenarioInfo.GetUnitCriteriaProgressValues(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `actualValue` | `number` |  |
| `percentValue` | `number` |  |
| `percentValueString` | `string` |  |

Flags: `MayReturnNothing`, `SecretWhenUnitIdentityRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_ScenarioInfo.IsTieredEntranceScenario

**Versions:** all flavors `[FRETM]`

```lua
isTieredEntrance = C_ScenarioInfo.IsTieredEntranceScenario()
```

| Return | Type | Notes |
|---|---|---|
| `isTieredEntrance` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [JAILERS_TOWER_LEVEL_UPDATE](#jailers_tower_level_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_BONUS_OBJECTIVE_COMPLETE](#scenario_bonus_objective_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_BONUS_VISIBILITY_UPDATE](#scenario_bonus_visibility_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_COMPLETED](#scenario_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_CRITERIA_SHOW_STATE_UPDATE](#scenario_criteria_show_state_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_CRITERIA_UPDATE](#scenario_criteria_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_POI_UPDATE](#scenario_poi_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_SPELL_UPDATE](#scenario_spell_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCENARIO_UPDATE](#scenario_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### JAILERS_TOWER_LEVEL_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `type` | [`JailersTowerType`](#jailerstowertype) |  |

Flags: `SynchronousEvent`

### SCENARIO_BONUS_OBJECTIVE_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bonusObjectiveID` | `number` |  |

Flags: `SynchronousEvent`

### SCENARIO_BONUS_VISIBILITY_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCENARIO_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `xp` | `number?` |  |
| `money` | `number?` |  |

Flags: `SynchronousEvent`

### SCENARIO_CRITERIA_SHOW_STATE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `show` | `bool` |  |

Flags: `SynchronousEvent`

### SCENARIO_CRITERIA_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |

Flags: `SynchronousEvent`

### SCENARIO_POI_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCENARIO_SPELL_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCENARIO_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newStep` | `bool?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### JailersTowerType

Lua: `Enum.JailersTowerType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TwistingCorridors` | 0 |
| `SkoldusHalls` | 1 |
| `FractureChambers` | 2 |
| `Soulforges` | 3 |
| `Coldheart` | 4 |
| `Mortregar` | 5 |
| `UpperReaches` | 6 |
| `ArkobanHall` | 7 |
| `TormentChamberJaina` | 8 |
| `TormentChamberThrall` | 9 |
| `TormentChamberAnduin` | 10 |
| `AdamantVaults` | 11 |
| `ForgottenCatacombs` | 12 |
| `Ossuary` | 13 |
| `BossRush` | 14 |

### ScenarioCriteriaInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `description` | `string` |  |
| `criteriaType` | `number` | default `0` |
| `completed` | `bool` | default `False` |
| `quantity` | `number` | default `0` |
| `totalQuantity` | `number` | default `0` |
| `flags` | `number` | default `0` |
| `assetID` | `number` | default `0` |
| `criteriaID` | `number` |  |
| `duration` | `number` | default `0` |
| `elapsed` | `number` | default `0` |
| `failed` | `bool` | default `False` |
| `isWeightedProgress` | `bool` | default `False` |
| `isFormatted` | `bool` | default `False` |
| `quantityString` | `string` |  |

### ScenarioDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `themeColor` | `colorRGB (ColorMixin)?` |  |
| `startSoundKitID` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `themeColor` | `colorRGB (ColorMixin)` |  |

### ScenarioIconInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `atlas` | `textureAtlas` |  |
| `description` | `cstring` |  |

### ScenarioInformation

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `currentStage` | `number` |  |
| `numStages` | `number` |  |
| `flags` | `number` |  |
| `isComplete` | `bool` |  |
| `xp` | `number` |  |
| `money` | `number` |  |
| `type` | `number` |  |
| `area` | `string` |  |
| `uiTextureKit` | `textureKit` |  |
| `scenarioID` | `number` |  |

### ScenarioStepInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `numCriteria` | `number` |  |
| `stepFailed` | `bool` |  |
| `isBonusStep` | `bool` |  |
| `isForCurrentStepOnly` | `bool` |  |
| `shouldShowBonusObjective` | `bool` |  |
| `spells` | [`ScenarioStepSpellInfo[]`](#scenariostepspellinfo) |  |
| `weightedProgress` | `number?` |  |
| `rewardQuestID` | `number` |  |
| `widgetSetID` | `number?` |  |
| `stepID` | `number` |  |

### ScenarioStepSpellInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
