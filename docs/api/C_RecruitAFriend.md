# C_RecruitAFriend

- **Present in:** all flavors
- **Namespace:** `C_RecruitAFriend` (functions are called as `C_RecruitAFriend.Name(...)`)
- **Blizzard system name(s):** RecruitAFriend
- **Source file(s):** `RecruitAFriendDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanSummonFriend](#c_recruitafriendcansummonfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClaimActivityReward](#c_recruitafriendclaimactivityreward) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClaimNextReward](#c_recruitafriendclaimnextreward) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GenerateRecruitmentLink](#c_recruitafriendgeneraterecruitmentlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRAFInfo](#c_recruitafriendgetrafinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRAFSystemInfo](#c_recruitafriendgetrafsysteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecruitActivityRequirementsText](#c_recruitafriendgetrecruitactivityrequirementstext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecruitInfo](#c_recruitafriendgetrecruitinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSummonFriendCooldown](#c_recruitafriendgetsummonfriendcooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_recruitafriendisenabled) | · | · | ✓ | ✓ | ✓ |
| [IsRecruitAFriendLinked](#c_recruitafriendisrecruitafriendlinked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRecruitingEnabled](#c_recruitafriendisrecruitingenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSystemEnabled](#c_recruitafriendissystemenabled) | ✓ | ✓ | · | · | · |
| [IsSystemSupported](#c_recruitafriendissystemsupported) | ✓ | ✓ | · | · | · |
| [RemoveRAFRecruit](#c_recruitafriendremoverafrecruit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestUpdatedRecruitmentInfo](#c_recruitafriendrequestupdatedrecruitmentinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SummonFriend](#c_recruitafriendsummonfriend) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_RecruitAFriend.CanSummonFriend

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
canSummon, reason = C_RecruitAFriend.CanSummonFriend(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `canSummon` | `bool` |  |
| `reason` | [`RecruitAFriendFailure`](RecruitAFriendShared.md#recruitafriendfailure) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
result = C_RecruitAFriend.CanSummonFriend(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_RecruitAFriend.ClaimActivityReward

**Versions:** all flavors `[FRETM]`

```lua
success = C_RecruitAFriend.ClaimActivityReward(activityID, acceptanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_RecruitAFriend.ClaimNextReward

**Versions:** all flavors `[FRETM]`

```lua
success = C_RecruitAFriend.ClaimNextReward(rafVersion?)
```

| Argument | Type | Notes |
|---|---|---|
| `rafVersion` | [`RecruitAFriendRewardsVersion?`](RecruitAFriendShared.md#recruitafriendrewardsversion) |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.GenerateRecruitmentLink

**Versions:** all flavors `[FRETM]`

```lua
success = C_RecruitAFriend.GenerateRecruitmentLink()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`

### C_RecruitAFriend.GetRAFInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_RecruitAFriend.GetRAFInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`RafInfo`](#rafinfo) |  |

### C_RecruitAFriend.GetRAFSystemInfo

**Versions:** all flavors `[FRETM]`

```lua
systemInfo = C_RecruitAFriend.GetRAFSystemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `systemInfo` | [`RafSystemInfo`](#rafsysteminfo) |  |

### C_RecruitAFriend.GetRecruitActivityRequirementsText

**Versions:** all flavors `[FRETM]`

```lua
requirementsText = C_RecruitAFriend.GetRecruitActivityRequirementsText(activityID, acceptanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |

| Return | Type | Notes |
|---|---|---|
| `requirementsText` | `string[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.GetRecruitInfo

**Versions:** all flavors `[FRETM]`

```lua
active, faction = C_RecruitAFriend.GetRecruitInfo()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |
| `faction` | `number` |  |

### C_RecruitAFriend.GetSummonFriendCooldown

**Versions:** all flavors `[FRETM]`

```lua
startTimeSeconds, durationSeconds, enableCooldownTimer = C_RecruitAFriend.GetSummonFriendCooldown()
```

| Return | Type | Notes |
|---|---|---|
| `startTimeSeconds` | `number` |  |
| `durationSeconds` | `number` |  |
| `enableCooldownTimer` | `bool` |  |

### C_RecruitAFriend.IsEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
enabled = C_RecruitAFriend.IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_RecruitAFriend.IsRecruitAFriendLinked

**Versions:** all flavors `[FRETM]`

```lua
result = C_RecruitAFriend.IsRecruitAFriendLinked(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_RecruitAFriend.IsRecruitingEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_RecruitAFriend.IsRecruitingEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_RecruitAFriend.IsSystemEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isSystemEnabled = C_RecruitAFriend.IsSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isSystemEnabled` | `bool` |  |

### C_RecruitAFriend.IsSystemSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isSystemSupported = C_RecruitAFriend.IsSystemSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_RecruitAFriend.RemoveRAFRecruit

**Versions:** all flavors `[FRETM]`

```lua
success = C_RecruitAFriend.RemoveRAFRecruit(wowAccountGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `wowAccountGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_RecruitAFriend.RequestUpdatedRecruitmentInfo

**Versions:** all flavors `[FRETM]`

```lua
success = C_RecruitAFriend.RequestUpdatedRecruitmentInfo()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `HasRestrictions`

### C_RecruitAFriend.SummonFriend

**Versions:** all flavors `[FRETM]`

```lua
C_RecruitAFriend.SummonFriend(target, name)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `WOWGUID` |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [RAF_INFO_UPDATED](#raf_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAF_RECRUITING_ENABLED_STATUS](#raf_recruiting_enabled_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAF_REWARD_CLAIM_FAILED](#raf_reward_claim_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAF_SYSTEM_ENABLED_STATUS](#raf_system_enabled_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAF_SYSTEM_INFO_UPDATED](#raf_system_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### RAF_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`RafInfo`](#rafinfo) |  |

Flags: `SynchronousEvent`

### RAF_RECRUITING_ENABLED_STATUS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### RAF_REWARD_CLAIM_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### RAF_SYSTEM_ENABLED_STATUS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### RAF_SYSTEM_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `systemInfo` | [`RafSystemInfo`](#rafsysteminfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### RafAppearanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

### RafAppearanceSetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `setName` | `string` |  |
| `appearanceIDs` | `number[]` |  |

### RafIllusionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellItemEnchantmentID` | `number` |  |

### RafInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `versions` | [`RafVersionInfo[]`](#rafversioninfo) |  |
| `recruitmentInfo` | [`RafRecruitmentinfo?`](#rafrecruitmentinfo) |  |
| `recruits` | [`RafRecruit[]`](#rafrecruit) |  |
| `claimInProgress` | `bool` |  |

### RafMonthCount

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `lifetimeMonths` | `number` |  |
| `spentMonths` | `number` |  |
| `availableMonths` | `number` |  |

### RafMountInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `mountID` | `number` |  |

### RafPetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `speciesID` | `number` |  |
| `displayID` | `number` |  |
| `speciesName` | `string` |  |
| `description` | `string` |  |

### RafRecruit

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `bnetAccountID` | `number` |  |
| `wowAccountGUID` | `WOWGUID` |  |
| `battleTag` | `string` |  |
| `monthsRemaining` | `number` |  |
| `subStatus` | [`RafRecruitSubStatus`](#rafrecruitsubstatus) |  |
| `acceptanceID` | `RecruitAcceptanceID` |  |
| `versionRecruited` | [`RecruitAFriendRewardsVersion`](RecruitAFriendShared.md#recruitafriendrewardsversion) |  |
| `activities` | [`RafRecruitActivity[]`](#rafrecruitactivity) |  |

### RafRecruitActivity

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `activityID` | `number` |  |
| `rewardQuestID` | `number` |  |
| `state` | [`RafRecruitActivityState`](#rafrecruitactivitystate) |  |

### RafRecruitActivityState

Lua: `Enum.RafRecruitActivityState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Incomplete` | 0 |
| `Complete` | 1 |
| `RewardClaimed` | 2 |

### RafRecruitSubStatus

Lua: `Enum.RafRecruitSubStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Trial` | 0 |
| `Active` | 1 |
| `Inactive` | 2 |

### RafRecruitmentinfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `recruitmentCode` | `string` |  |
| `recruitmentURL` | `string` |  |
| `expireTime` | `number` |  |
| `remainingTimeSeconds` | `number` |  |
| `totalUses` | `number` |  |
| `remainingUses` | `number` |  |
| `sourceRealm` | `string` |  |
| `sourceFaction` | `string` |  |

### RafReward

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rewardID` | `number` |  |
| `rafVersion` | [`RecruitAFriendRewardsVersion`](RecruitAFriendShared.md#recruitafriendrewardsversion) |  |
| `itemID` | `number` |  |
| `rewardType` | [`RafRewardType`](#rafrewardtype) |  |
| `petInfo` | [`RafPetInfo?`](#rafpetinfo) |  |
| `mountInfo` | [`RafMountInfo?`](#rafmountinfo) |  |
| `appearanceInfo` | [`RafAppearanceInfo?`](#rafappearanceinfo) |  |
| `titleInfo` | [`RafTitleInfo?`](#raftitleinfo) |  |
| `appearanceSetInfo` | [`RafAppearanceSetInfo?`](#rafappearancesetinfo) |  |
| `illusionInfo` | [`RafIllusionInfo?`](#rafillusioninfo) |  |
| `canClaim` | `bool` |  |
| `claimed` | `bool` |  |
| `canAfford` | `bool` |  |
| `repeatable` | `bool` |  |
| `repeatableClaimCount` | `number` |  |
| `monthsRequired` | `number` |  |
| `monthCost` | `number` |  |
| `availableInMonths` | `number` |  |
| `iconID` | `fileID` |  |

### RafRewardType

Lua: `Enum.RafRewardType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Pet` | 0 |
| `Mount` | 1 |
| `Appearance` | 2 |
| `Title` | 3 |
| `GameTime` | 4 |
| `AppearanceSet` | 5 |
| `Illusion` | 6 |
| `Invalid` | 7 |

### RafSystemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `maxRecruits` | `number` |  |
| `maxRecruitMonths` | `number` |  |
| `maxRecruitmentUses` | `number` |  |
| `daysInCycle` | `number` |  |

### RafTitleInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

### RafVersionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rafVersion` | [`RecruitAFriendRewardsVersion`](RecruitAFriendShared.md#recruitafriendrewardsversion) |  |
| `monthCount` | [`RafMonthCount`](#rafmonthcount) |  |
| `rewards` | [`RafReward[]`](#rafreward) |  |
| `nextReward` | [`RafReward?`](#rafreward) |  |
| `numAffordableRewards` | `number` |  |
| `numRecruits` | `number` |  |
