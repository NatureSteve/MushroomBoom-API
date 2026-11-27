# NeighborhoodInitiativesConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** NeighborhoodInitiativesConstants
- **Source file(s):** `NeighborhoodInitiativesConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### InitiativeMilestoneFlags

Lua: `Enum.InitiativeMilestoneFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FinalMilestone` | 1 |

### InitiativeRewardFlags

Lua: `Enum.InitiativeRewardFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `PermanentWorldState` | 1 |

### NeighborhoodInitiativeChestResult

Lua: `Enum.NeighborhoodInitiativeChestResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NiSuccess` | 0 |
| `NiUnspecifiedFailure` | 1 |
| `NiNoHouseFound` | 2 |
| `NiNoRewards` | 3 |
| `NiThrottled` | 4 |
| `NiServiceDisabled` | 5 |

### NeighborhoodInitiativeFlags

Lua: `Enum.NeighborhoodInitiativeFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Disabled` | 1 |
| `NoAbandon` | 2 |
| `NoRepeat` | 4 |

### NeighborhoodInitiativeNeighborhoodTypes

Lua: `Enum.NeighborhoodInitiativeNeighborhoodTypes`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NiNeighborhoodTypeSingleton` | 0 |
| `NiNeighborhoodTypePool` | 1 |

### NeighborhoodInitiativeTaskType

Lua: `Enum.NeighborhoodInitiativeTaskType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Single` | 0 |
| `RepeatableFinite` | 1 |
| `RepeatableInfinite` | 2 |

### NeighborhoodInitiativeUpdateStatus

Lua: `Enum.NeighborhoodInitiativeUpdateStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Started` | 0 |
| `MilestoneCompleted` | 1 |
| `Completed` | 2 |
| `Failed` | 3 |

### NeighborhoodInitiativesCompletionStates

Lua: `Enum.NeighborhoodInitiativesCompletionStates`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NiCompletionStateNotCompleted` | 0 |
| `NiCompletionStatePlayerCompleted` | 1 |
| `NiCompletionStateSystemAbandoned` | 2 |
