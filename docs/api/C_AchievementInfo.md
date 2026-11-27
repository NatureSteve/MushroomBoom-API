# C_AchievementInfo

- **Present in:** all flavors
- **Namespace:** `C_AchievementInfo` (functions are called as `C_AchievementInfo.Name(...)`)
- **Blizzard system name(s):** AchievementInfo
- **Source file(s):** `AchievementInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreGuildAchievementsEnabled](#c_achievementinfoareguildachievementsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRewardItemID](#c_achievementinfogetrewarditemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSupercedingAchievements](#c_achievementinfogetsupercedingachievements) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGuildAchievement](#c_achievementinfoisguildachievement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidAchievement](#c_achievementinfoisvalidachievement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPortraitTexture](#c_achievementinfosetportraittexture) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AchievementInfo.AreGuildAchievementsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_AchievementInfo.AreGuildAchievementsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_AchievementInfo.GetRewardItemID

**Versions:** all flavors `[FRETM]`

```lua
rewardItemID = C_AchievementInfo.GetRewardItemID(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rewardItemID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.GetSupercedingAchievements

**Versions:** all flavors `[FRETM]`

```lua
supercedingAchievements = C_AchievementInfo.GetSupercedingAchievements(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `supercedingAchievements` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.IsGuildAchievement

**Versions:** all flavors `[FRETM]`

```lua
isGuild = C_AchievementInfo.IsGuildAchievement(achievementId)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isGuild` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.IsValidAchievement

**Versions:** all flavors `[FRETM]`

```lua
isValidAchievement = C_AchievementInfo.IsValidAchievement(achievementId)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isValidAchievement` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AchievementInfo.SetPortraitTexture

**Versions:** all flavors `[FRETM]`

```lua
C_AchievementInfo.SetPortraitTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACHIEVEMENT_EARNED](#achievement_earned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ACHIEVEMENT_PLAYER_NAME](#achievement_player_name) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ACHIEVEMENT_SEARCH_UPDATED](#achievement_search_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CRITERIA_COMPLETE](#criteria_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CRITERIA_EARNED](#criteria_earned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CRITERIA_UPDATE](#criteria_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSPECT_ACHIEVEMENT_READY](#inspect_achievement_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RECEIVED_ACHIEVEMENT_LIST](#received_achievement_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RECEIVED_ACHIEVEMENT_MEMBER_LIST](#received_achievement_member_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRACKED_ACHIEVEMENT_LIST_CHANGED](#tracked_achievement_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRACKED_ACHIEVEMENT_UPDATE](#tracked_achievement_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACHIEVEMENT_EARNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `alreadyEarned` | `bool?` |  |

Flags: `SynchronousEvent`

### ACHIEVEMENT_PLAYER_NAME

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent`

### ACHIEVEMENT_SEARCH_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CRITERIA_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `criteriaID` | `number` |  |

Flags: `SynchronousEvent`

### CRITERIA_EARNED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `description` | `cstring` |  |
| `achievementAlreadyEarnedOnAccount` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `description` | `cstring` |  |

Flags: `SynchronousEvent`

### CRITERIA_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSPECT_ACHIEVEMENT_READY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### RECEIVED_ACHIEVEMENT_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### RECEIVED_ACHIEVEMENT_MEMBER_LIST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

Flags: `SynchronousEvent`

### TRACKED_ACHIEVEMENT_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number?` |  |
| `added` | `bool?` |  |

Flags: `SynchronousEvent`

### TRACKED_ACHIEVEMENT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `criteriaID` | `number?` |  |
| `elapsed` | `time_t?` |  |
| `duration` | `number?` |  |

Flags: `SynchronousEvent`
