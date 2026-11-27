# C_NeighborhoodInitiative

- **Present in:** all flavors
- **Namespace:** `C_NeighborhoodInitiative` (functions are called as `C_NeighborhoodInitiative.Name(...)`)
- **Blizzard system name(s):** NeighborhoodInitiative
- **Source file(s):** `NeighborhoodInitiativeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddTrackedInitiativeTask](#c_neighborhoodinitiativeaddtrackedinitiativetask) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveNeighborhood](#c_neighborhoodinitiativegetactiveneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableHouseXP](#c_neighborhoodinitiativegetavailablehousexp) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInitiativeActivityLogInfo](#c_neighborhoodinitiativegetinitiativeactivityloginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInitiativeTaskChatLink](#c_neighborhoodinitiativegetinitiativetaskchatlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInitiativeTaskInfo](#c_neighborhoodinitiativegetinitiativetaskinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInitiativeTaskRewardScaling](#c_neighborhoodinitiativegetinitiativetaskrewardscaling) | ✓ | ✓ | · | · | · |
| [GetNeighborhoodInitiativeInfo](#c_neighborhoodinitiativegetneighborhoodinitiativeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRequiredLevel](#c_neighborhoodinitiativegetrequiredlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackedInitiativeTasks](#c_neighborhoodinitiativegettrackedinitiativetasks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInitiativeEnabled](#c_neighborhoodinitiativeisinitiativeenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerInNeighborhoodGroup](#c_neighborhoodinitiativeisplayerinneighborhoodgroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsViewingActiveNeighborhood](#c_neighborhoodinitiativeisviewingactiveneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerHasInitiativeAccess](#c_neighborhoodinitiativeplayerhasinitiativeaccess) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerMeetsRequiredLevel](#c_neighborhoodinitiativeplayermeetsrequiredlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveTrackedInitiativeTask](#c_neighborhoodinitiativeremovetrackedinitiativetask) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestInitiativeActivityLog](#c_neighborhoodinitiativerequestinitiativeactivitylog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestNeighborhoodInitiativeInfo](#c_neighborhoodinitiativerequestneighborhoodinitiativeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetActiveNeighborhood](#c_neighborhoodinitiativesetactiveneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewingNeighborhood](#c_neighborhoodinitiativesetviewingneighborhood) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_NeighborhoodInitiative.AddTrackedInitiativeTask

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.AddTrackedInitiativeTask(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetActiveNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
neighborhoodGUID = C_NeighborhoodInitiative.GetActiveNeighborhood()
```

| Return | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

### C_NeighborhoodInitiative.GetAvailableHouseXP

**Versions:** all flavors `[FRETM]`

```lua
availabeXP = C_NeighborhoodInitiative.GetAvailableHouseXP()
```

| Return | Type | Notes |
|---|---|---|
| `availabeXP` | `number` |  |

### C_NeighborhoodInitiative.GetInitiativeActivityLogInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_NeighborhoodInitiative.GetInitiativeActivityLogInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`InitiativeActivityLogInfo?`](#initiativeactivityloginfo) |  |

### C_NeighborhoodInitiative.GetInitiativeTaskChatLink

**Versions:** all flavors `[FRETM]`

```lua
link = C_NeighborhoodInitiative.GetInitiativeTaskChatLink(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetInitiativeTaskInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_NeighborhoodInitiative.GetInitiativeTaskInfo(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`InitiativeTaskInfo?`](#initiativetaskinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling

**Versions:** Forever, Retail `[FR---]`

```lua
scaledAmount = C_NeighborhoodInitiative.GetInitiativeTaskRewardScaling(taskID, numItems)
```

| Argument | Type | Notes |
|---|---|---|
| `taskID` | `number` |  |
| `numItems` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scaledAmount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_NeighborhoodInitiative.GetNeighborhoodInitiativeInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`NeighborhoodInitiativeInfo?`](#neighborhoodinitiativeinfo) |  |

### C_NeighborhoodInitiative.GetRequiredLevel

**Versions:** all flavors `[FRETM]`

```lua
reqLevel = C_NeighborhoodInitiative.GetRequiredLevel()
```

| Return | Type | Notes |
|---|---|---|
| `reqLevel` | `number` |  |

### C_NeighborhoodInitiative.GetTrackedInitiativeTasks

**Versions:** all flavors `[FRETM]`

```lua
trackedInitiativeTasks = C_NeighborhoodInitiative.GetTrackedInitiativeTasks()
```

| Return | Type | Notes |
|---|---|---|
| `trackedInitiativeTasks` | [`InitiativeTasksTracked`](#initiativetaskstracked) |  |

### C_NeighborhoodInitiative.IsInitiativeEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_NeighborhoodInitiative.IsInitiativeEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup

**Versions:** all flavors `[FRETM]`

```lua
inValidGroup = C_NeighborhoodInitiative.IsPlayerInNeighborhoodGroup()
```

| Return | Type | Notes |
|---|---|---|
| `inValidGroup` | `bool` |  |

### C_NeighborhoodInitiative.IsViewingActiveNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
isViewingActiveNeighborhood = C_NeighborhoodInitiative.IsViewingActiveNeighborhood()
```

| Return | Type | Notes |
|---|---|---|
| `isViewingActiveNeighborhood` | `bool` |  |

### C_NeighborhoodInitiative.PlayerHasInitiativeAccess

**Versions:** all flavors `[FRETM]`

```lua
success = C_NeighborhoodInitiative.PlayerHasInitiativeAccess()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_NeighborhoodInitiative.PlayerMeetsRequiredLevel

**Versions:** all flavors `[FRETM]`

```lua
success = C_NeighborhoodInitiative.PlayerMeetsRequiredLevel()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### C_NeighborhoodInitiative.RemoveTrackedInitiativeTask

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.RemoveTrackedInitiativeTask(initiativeTaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.RequestInitiativeActivityLog

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.RequestInitiativeActivityLog()
```

### C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.RequestNeighborhoodInitiativeInfo()
```

### C_NeighborhoodInitiative.SetActiveNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.SetActiveNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NeighborhoodInitiative.SetViewingNeighborhood

**Versions:** all flavors `[FRETM]`

```lua
C_NeighborhoodInitiative.SetViewingNeighborhood(neighborhoodGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `neighborhoodGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [INITIATIVE_ACTIVITY_LOG_UPDATED](#initiative_activity_log_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INITIATIVE_COMPLETED](#initiative_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INITIATIVE_TASKS_TRACKED_LIST_CHANGED](#initiative_tasks_tracked_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INITIATIVE_TASKS_TRACKED_UPDATED](#initiative_tasks_tracked_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INITIATIVE_TASK_COMPLETED](#initiative_task_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEIGHBORHOOD_INITIATIVE_UPDATED](#neighborhood_initiative_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### INITIATIVE_ACTIVITY_LOG_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INITIATIVE_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `initiativeTitle` | `string` |  |

Flags: `SynchronousEvent`

### INITIATIVE_TASKS_TRACKED_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `initiativeTaskID` | `number` |  |
| `added` | `bool` |  |

Flags: `SynchronousEvent`

### INITIATIVE_TASKS_TRACKED_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### INITIATIVE_TASK_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `taskName` | `string` |  |

Flags: `SynchronousEvent`

### NEIGHBORHOOD_INITIATIVE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### InitiativeActivityLogEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `taskID` | `number` |  |
| `playerName` | `string` |  |
| `taskName` | `cstring` |  |
| `completionTime` | `time_t` |  |
| `amount` | `number` |  |

### InitiativeActivityLogInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |
| `neighborhoodGUID` | `WOWGUID` |  |
| `nextUpdateTime` | `time_t` |  |
| `taskActivity` | [`InitiativeActivityLogEntry[]`](#initiativeactivitylogentry) |  |

### InitiativeMilestoneInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `milestoneOrderIndex` | `number` |  |
| `requiredContributionAmount` | `number` |  |
| `rewards` | [`InitiativeMilestoneRewardInfo[]`](#initiativemilestonerewardinfo) |  |

### InitiativeMilestoneRewardInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `decorID` | `number` |  |
| `decorQuantity` | `number` |  |
| `favor` | `number` |  |
| `money` | `WOWMONEY` |  |
| `rewardQuestID` | `number` |  |

### InitiativeTaskInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `taskName` | `cstring` |  |
| `description` | `string` |  |
| `progressContributionAmount` | `number` |  |
| `tracked` | `bool` |  |
| `supersedes` | `number` |  |
| `timesCompleted` | `number` |  |
| `completed` | `bool` |  |
| `inProgress` | `bool` |  |
| `taskType` | [`NeighborhoodInitiativeTaskType`](NeighborhoodInitiativesConstants.md#neighborhoodinitiativetasktype) |  |
| `sortOrder` | `number` |  |
| `rewardQuestID` | `number` |  |
| `requirementsList` | [`CriteriaRequirement[]`](PerksVendorConstants.md#criteriarequirement) |  |
| `criteriaList` | [`CriteriaRequiredValue[]`](PerksVendorConstants.md#criteriarequiredvalue) |  |

### InitiativeTasksTracked

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | `number[]` |  |

### NeighborhoodInitiativeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isLoaded` | `bool` |  |
| `neighborhoodGUID` | `WOWGUID` |  |
| `initiativeID` | `number` |  |
| `currentCycleID` | `number` |  |
| `progressRequired` | `number` |  |
| `currentProgress` | `number` |  |
| `playerTotalContribution` | `number` |  |
| `duration` | `time_t` |  |
| `tasks` | [`InitiativeTaskInfo[]`](#initiativetaskinfo) |  |
| `milestones` | [`InitiativeMilestoneInfo[]`](#initiativemilestoneinfo) |  |
| `title` | `string` |  |
| `description` | `string` |  |
