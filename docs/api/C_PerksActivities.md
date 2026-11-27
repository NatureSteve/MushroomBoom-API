# C_PerksActivities

- **Present in:** Forever, Retail
- **Namespace:** `C_PerksActivities` (functions are called as `C_PerksActivities.Name(...)`)
- **Blizzard system name(s):** PerksActivities
- **Source file(s):** `PerksActivitiesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddTrackedPerksActivity](#c_perksactivitiesaddtrackedperksactivity) | ✓ | ✓ | · | · | · |
| [ClearPerksActivitiesPendingCompletion](#c_perksactivitiesclearperksactivitiespendingcompletion) | ✓ | ✓ | · | · | · |
| [GetAllPerksActivityTags](#c_perksactivitiesgetallperksactivitytags) | ✓ | ✓ | · | · | · |
| [GetPerksActivitiesInfo](#c_perksactivitiesgetperksactivitiesinfo) | ✓ | ✓ | · | · | · |
| [GetPerksActivitiesPendingCompletion](#c_perksactivitiesgetperksactivitiespendingcompletion) | ✓ | ✓ | · | · | · |
| [GetPerksActivityChatLink](#c_perksactivitiesgetperksactivitychatlink) | ✓ | ✓ | · | · | · |
| [GetPerksActivityInfo](#c_perksactivitiesgetperksactivityinfo) | ✓ | ✓ | · | · | · |
| [GetPerksUIThemePrefix](#c_perksactivitiesgetperksuithemeprefix) | ✓ | ✓ | · | · | · |
| [GetTrackedPerksActivities](#c_perksactivitiesgettrackedperksactivities) | ✓ | ✓ | · | · | · |
| [RemoveTrackedPerksActivity](#c_perksactivitiesremovetrackedperksactivity) | ✓ | ✓ | · | · | · |

### C_PerksActivities.AddTrackedPerksActivity

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksActivities.AddTrackedPerksActivity(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.ClearPerksActivitiesPendingCompletion

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksActivities.ClearPerksActivitiesPendingCompletion()
```

### C_PerksActivities.GetAllPerksActivityTags

**Versions:** Forever, Retail `[FR---]`

```lua
tags = C_PerksActivities.GetAllPerksActivityTags()
```

| Return | Type | Notes |
|---|---|---|
| `tags` | [`PerksActivityTags`](#perksactivitytags) |  |

### C_PerksActivities.GetPerksActivitiesInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PerksActivities.GetPerksActivitiesInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`PerksActivitiesInfo`](#perksactivitiesinfo) |  |

### C_PerksActivities.GetPerksActivitiesPendingCompletion

**Versions:** Forever, Retail `[FR---]`

```lua
pending = C_PerksActivities.GetPerksActivitiesPendingCompletion()
```

| Return | Type | Notes |
|---|---|---|
| `pending` | [`PerksActivitiesPending`](#perksactivitiespending) |  |

### C_PerksActivities.GetPerksActivityChatLink

**Versions:** Forever, Retail `[FR---]`

```lua
link = C_PerksActivities.GetPerksActivityChatLink(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.GetPerksActivityInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_PerksActivities.GetPerksActivityInfo(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PerksActivityInfo?`](#perksactivityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksActivities.GetPerksUIThemePrefix

**Versions:** Forever, Retail `[FR---]`

```lua
kitPrefix = C_PerksActivities.GetPerksUIThemePrefix()
```

| Return | Type | Notes |
|---|---|---|
| `kitPrefix` | `string` |  |

### C_PerksActivities.GetTrackedPerksActivities

**Versions:** Forever, Retail `[FR---]`

```lua
trackedPerksActivities = C_PerksActivities.GetTrackedPerksActivities()
```

| Return | Type | Notes |
|---|---|---|
| `trackedPerksActivities` | [`PerksActivitiesTracked`](#perksactivitiestracked) |  |

### C_PerksActivities.RemoveTrackedPerksActivity

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksActivities.RemoveTrackedPerksActivity(perksActivityID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PERKS_ACTIVITIES_TRACKED_LIST_CHANGED](#perks_activities_tracked_list_changed) | ✓ | ✓ | · | · | · |
| [PERKS_ACTIVITIES_TRACKED_UPDATED](#perks_activities_tracked_updated) | ✓ | ✓ | · | · | · |
| [PERKS_ACTIVITIES_UPDATED](#perks_activities_updated) | ✓ | ✓ | · | · | · |
| [PERKS_ACTIVITY_COMPLETED](#perks_activity_completed) | ✓ | ✓ | · | · | · |

### PERKS_ACTIVITIES_TRACKED_LIST_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |
| `added` | `bool` |  |

Flags: `SynchronousEvent`

### PERKS_ACTIVITIES_TRACKED_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### PERKS_ACTIVITIES_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### PERKS_ACTIVITY_COMPLETED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `perksActivityID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PerksActivitiesInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `activePerksMonth` | `number` |  |
| `displayMonthName` | `cstring` |  |
| `secondsRemaining` | `time_t` |  |
| `activities` | [`PerksActivityInfo[]`](#perksactivityinfo) |  |
| `thresholds` | [`PerksActivityThresholdInfo[]`](#perksactivitythresholdinfo) |  |

### PerksActivitiesPending

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `pendingIDs` | `number[]` |  |

### PerksActivitiesTracked

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `trackedIDs` | `number[]` |  |

### PerksActivityCondition

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `isMet` | `bool` |  |
| `text` | `cstring` |  |
| `uiPriority` | `number` |  |

### PerksActivityInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `activityName` | `cstring` |  |
| `description` | `string` |  |
| `thresholdContributionAmount` | `number` |  |
| `completed` | `bool` |  |
| `inProgress` | `bool` |  |
| `tracked` | `bool` |  |
| `supersedes` | `number` |  |
| `uiPriority` | `number` |  |
| `areAllConditionsMet` | `bool` |  |
| `conditions` | [`PerksActivityCondition[]`](#perksactivitycondition) |  |
| `eventName` | `cstring?` |  |
| `eventStartTime` | `time_t?` |  |
| `eventEndTime` | `time_t?` |  |
| `requirementsList` | [`CriteriaRequirement[]`](PerksVendorConstants.md#criteriarequirement) |  |
| `criteriaList` | [`CriteriaRequiredValue[]`](PerksVendorConstants.md#criteriarequiredvalue) |  |
| `tagNames` | `string[]` |  |

### PerksActivityTags

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `tagName` | `string[]` |  |

### PerksActivityThresholdInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `thresholdOrderIndex` | `number` |  |
| `currencyAwardAmount` | `number` |  |
| `requiredContributionAmount` | `number` |  |
| `pendingReward` | `bool` |  |
| `itemReward` | `number?` |  |
