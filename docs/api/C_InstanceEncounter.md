# C_InstanceEncounter

- **Present in:** all flavors
- **Namespace:** `C_InstanceEncounter` (functions are called as `C_InstanceEncounter.Name(...)`)
- **Blizzard system name(s):** InstanceEncounter
- **Source file(s):** `InstanceEncounterDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsEncounterInProgress](#c_instanceencounterisencounterinprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEncounterLimitingResurrections](#c_instanceencounterisencounterlimitingresurrections) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEncounterSuppressingRelease](#c_instanceencounterisencountersuppressingrelease) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldShowTimelineForEncounter](#c_instanceencountershouldshowtimelineforencounter) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_InstanceEncounter.IsEncounterInProgress

**Versions:** all flavors `[FRETM]`

```lua
isInProgress = C_InstanceEncounter.IsEncounterInProgress()
```

| Return | Type | Notes |
|---|---|---|
| `isInProgress` | `bool` |  |

### C_InstanceEncounter.IsEncounterLimitingResurrections

**Versions:** all flavors `[FRETM]`

```lua
isLimitingResurrections = C_InstanceEncounter.IsEncounterLimitingResurrections()
```

| Return | Type | Notes |
|---|---|---|
| `isLimitingResurrections` | `bool` |  |

### C_InstanceEncounter.IsEncounterSuppressingRelease

**Versions:** all flavors `[FRETM]`

```lua
isSuppressingRelease = C_InstanceEncounter.IsEncounterSuppressingRelease()
```

| Return | Type | Notes |
|---|---|---|
| `isSuppressingRelease` | `bool` |  |

### C_InstanceEncounter.ShouldShowTimelineForEncounter

**Versions:** all flavors `[FRETM]`

```lua
shouldShow = C_InstanceEncounter.ShouldShowTimelineForEncounter()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENCOUNTER_STATE_CHANGED](#encounter_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ENCOUNTER_ADD_TIMER](#instance_encounter_add_timer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ENCOUNTER_ENGAGE_UNIT](#instance_encounter_engage_unit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE](#instance_encounter_objective_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ENCOUNTER_OBJECTIVE_START](#instance_encounter_objective_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE](#instance_encounter_objective_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ENCOUNTER_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isInProgress` | `bool` |  |

> Signaled when the in-progress state of an encounter changes.
Flags: `SynchronousEvent`, `CallbackEvent`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` works, `RegisterEventCallback` works.**

### INSTANCE_ENCOUNTER_ADD_TIMER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timeRemaining` | `number` |  |

Flags: `SynchronousEvent`

### INSTANCE_ENCOUNTER_ENGAGE_UNIT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |

Flags: `SynchronousEvent`

### INSTANCE_ENCOUNTER_OBJECTIVE_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |
| `objectiveProgress` | `number` |  |

Flags: `SynchronousEvent`

### INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `objectiveID` | `number` |  |
| `objectiveProgress` | `number` |  |

Flags: `SynchronousEvent`
