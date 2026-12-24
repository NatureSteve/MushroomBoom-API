# C_LFGInfo

- **Present in:** all flavors
- **Namespace:** `C_LFGInfo` (functions are called as `C_LFGInfo.Name(...)`)
- **Blizzard system name(s):** LFGInfo
- **Source file(s):** `LFGInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreCrossFactionGroupQueuesAllowed](#c_lfginfoarecrossfactiongroupqueuesallowed) | ✓ | ✓ | · | · | · |
| [CanPlayerUseGroupFinder](#c_lfginfocanplayerusegroupfinder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUseLFD](#c_lfginfocanplayeruselfd) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUseLFR](#c_lfginfocanplayeruselfr) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUsePVP](#c_lfginfocanplayerusepvp) | ✓ | ✓ | · | · | · |
| [CanPlayerUsePremadeGroup](#c_lfginfocanplayerusepremadegroup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPlayerUseScenarioFinder](#c_lfginfocanplayerusescenariofinder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmLfgExpandSearch](#c_lfginfoconfirmlfgexpandsearch) | ✓ | ✓ | · | · | · |
| [DoesActivePartyMeetPremadeLaunchCount](#c_lfginfodoesactivepartymeetpremadelaunchcount) | ✓ | ✓ | · | · | · |
| [DoesCrossFactionQueueRequireFullPremade](#c_lfginfodoescrossfactionqueuerequirefullpremade) | ✓ | ✓ | · | · | · |
| [GetActiveLFGDungeonName](#c_lfginfogetactivelfgdungeonname) | ✓ | ✓ | · | · | · |
| [GetAllEntriesForCategory](#c_lfginfogetallentriesforcategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDungeonInfo](#c_lfginfogetdungeoninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLFDLockStates](#c_lfginfogetlfdlockstates) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLevelUpInstances](#c_lfginfogetlevelupinstances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRoleCheckDifficultyDetails](#c_lfginfogetrolecheckdifficultydetails) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HideNameFromUI](#c_lfginfohidenamefromui) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGroupFinderEnabled](#c_lfginfoisgroupfinderenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInLFGFollowerDungeon](#c_lfginfoisinlfgfollowerdungeon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInMatchmadeRaidWithoutRoleRequirements](#c_lfginfoisinmatchmaderaidwithoutrolerequirements) | ✓ | ✓ | · | · | · |
| [IsLFDEnabled](#c_lfginfoislfdenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLFGFollowerDungeon](#c_lfginfoislfgfollowerdungeon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLFREnabled](#c_lfginfoislfrenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LeaveInstanceBySpell](#c_lfginfoleaveinstancebyspell) | · | ✓ | · | · | · |

### C_LFGInfo.AreCrossFactionGroupQueuesAllowed

**Versions:** Forever, Retail `[FR---]`

```lua
areCrossFactionGroupQueuesAllowed = C_LFGInfo.AreCrossFactionGroupQueuesAllowed(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `areCrossFactionGroupQueuesAllowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.CanPlayerUseGroupFinder

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseGroupFinder()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseLFD

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseLFD()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseLFR

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseLFR()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUsePVP

**Versions:** Forever, Retail `[FR---]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUsePVP()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUsePremadeGroup

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUsePremadeGroup()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.CanPlayerUseScenarioFinder

**Versions:** all flavors `[FRETM]`

```lua
canUse, failureReason = C_LFGInfo.CanPlayerUseScenarioFinder()
```

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |
| `failureReason` | `string` |  |

### C_LFGInfo.ConfirmLfgExpandSearch

**Versions:** Forever, Retail `[FR---]`

```lua
C_LFGInfo.ConfirmLfgExpandSearch()
```

### C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount

**Versions:** Forever, Retail `[FR---]`

```lua
doesActivePartyMeetPremadeLaunchCount = C_LFGInfo.DoesActivePartyMeetPremadeLaunchCount(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `doesActivePartyMeetPremadeLaunchCount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.DoesCrossFactionQueueRequireFullPremade

**Versions:** Forever, Retail `[FR---]`

```lua
doesCrossFactionQueueRequireFullPremade = C_LFGInfo.DoesCrossFactionQueueRequireFullPremade(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `doesCrossFactionQueueRequireFullPremade` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetActiveLFGDungeonName

**Versions:** Forever, Retail `[FR---]`

```lua
name = C_LFGInfo.GetActiveLFGDungeonName()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

### C_LFGInfo.GetAllEntriesForCategory

**Versions:** all flavors `[FRETM]`

```lua
lfgDungeonIDs = C_LFGInfo.GetAllEntriesForCategory(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `lfgDungeonIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetDungeonInfo

**Versions:** all flavors `[FRETM]`

```lua
dungeonInfo = C_LFGInfo.GetDungeonInfo(lfgDungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `dungeonInfo` | [`LFGDungeonInfo`](#lfgdungeoninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetLFDLockStates

**Versions:** all flavors `[FRETM]`

```lua
lockInfo = C_LFGInfo.GetLFDLockStates()
```

| Return | Type | Notes |
|---|---|---|
| `lockInfo` | [`LFGLockInfo[]`](#lfglockinfo) |  |

### C_LFGInfo.GetLevelUpInstances

**Versions:** all flavors `[FRETM]`

```lua
instances = C_LFGInfo.GetLevelUpInstances(currPlayerLevel, isRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `currPlayerLevel` | `number` |  |
| `isRaid` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `instances` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.GetRoleCheckDifficultyDetails

**Versions:** all flavors `[FRETM]`

```lua
maxLevel, isLevelReduced = C_LFGInfo.GetRoleCheckDifficultyDetails()
```

| Return | Type | Notes |
|---|---|---|
| `maxLevel` | `number?` |  |
| `isLevelReduced` | `bool` |  |

### C_LFGInfo.HideNameFromUI

**Versions:** all flavors `[FRETM]`

```lua
shouldHide = C_LFGInfo.HideNameFromUI(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldHide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.IsGroupFinderEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_LFGInfo.IsGroupFinderEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGInfo.IsInLFGFollowerDungeon

**Versions:** all flavors `[FRETM]`

```lua
result = C_LFGInfo.IsInLFGFollowerDungeon()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_LFGInfo.IsInMatchmadeRaidWithoutRoleRequirements()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_LFGInfo.IsLFDEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_LFGInfo.IsLFDEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGInfo.IsLFGFollowerDungeon

**Versions:** all flavors `[FRETM]`

```lua
result = C_LFGInfo.IsLFGFollowerDungeon(dungeonID)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LFGInfo.IsLFREnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_LFGInfo.IsLFREnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_LFGInfo.LeaveInstanceBySpell

**Versions:** Retail `[-R---]`

```lua
C_LFGInfo.LeaveInstanceBySpell()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ISLAND_COMPLETED](#island_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_BOOT_PROPOSAL_UPDATE](#lfg_boot_proposal_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_COMPLETION_REWARD](#lfg_completion_reward) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_COOLDOWNS_UPDATED](#lfg_cooldowns_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ENABLED_STATE_CHANGED](#lfg_enabled_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_INVALID_ERROR_MESSAGE](#lfg_invalid_error_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_LOCK_INFO_RECEIVED](#lfg_lock_info_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_OFFER_CONTINUE](#lfg_offer_continue) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_OPEN_FROM_GOSSIP](#lfg_open_from_gossip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_PROPOSAL_DONE](#lfg_proposal_done) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_PROPOSAL_FAILED](#lfg_proposal_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_PROPOSAL_SHOW](#lfg_proposal_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_PROPOSAL_SUCCEEDED](#lfg_proposal_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_PROPOSAL_UPDATE](#lfg_proposal_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_QUEUE_STATUS_UPDATE](#lfg_queue_status_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_READY_CHECK_DECLINED](#lfg_ready_check_declined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_READY_CHECK_HIDE](#lfg_ready_check_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_READY_CHECK_PLAYER_IS_READY](#lfg_ready_check_player_is_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_READY_CHECK_SHOW](#lfg_ready_check_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_READY_CHECK_UPDATE](#lfg_ready_check_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_CHECK_DECLINED](#lfg_role_check_declined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_CHECK_HIDE](#lfg_role_check_hide) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_CHECK_ROLE_CHOSEN](#lfg_role_check_role_chosen) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_CHECK_SHOW](#lfg_role_check_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_CHECK_UPDATE](#lfg_role_check_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_ROLE_UPDATE](#lfg_role_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_UPDATE](#lfg_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LFG_UPDATE_RANDOM_INFO](#lfg_update_random_info) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_LFG_EXPAND_SEARCH_PROMPT](#show_lfg_expand_search_prompt) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_LFG_LIST](#update_lfg_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WARFRONT_COMPLETED](#warfront_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ISLAND_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `winner` | `number` |  |

Flags: `SynchronousEvent`

### LFG_BOOT_PROPOSAL_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_COMPLETION_REWARD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_COOLDOWNS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_ENABLED_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_INVALID_ERROR_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `number` |  |
| `subReason1` | `number` |  |
| `subReason2` | `number` |  |

Flags: `SynchronousEvent`

### LFG_LOCK_INFO_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_OFFER_CONTINUE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `lfgDungeonsID` | `number` |  |
| `typeID` | `number` |  |

Flags: `SynchronousEvent`

### LFG_OPEN_FROM_GOSSIP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |

Flags: `SynchronousEvent`

### LFG_PROPOSAL_DONE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_PROPOSAL_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_PROPOSAL_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_PROPOSAL_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_PROPOSAL_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_QUEUE_STATUS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_READY_CHECK_DECLINED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### LFG_READY_CHECK_HIDE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_READY_CHECK_PLAYER_IS_READY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### LFG_READY_CHECK_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isRequeue` | `bool` |  |

Flags: `SynchronousEvent`

### LFG_READY_CHECK_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_ROLE_CHECK_DECLINED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_ROLE_CHECK_HIDE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_ROLE_CHECK_ROLE_CHOSEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isTank` | `bool` |  |
| `isHealer` | `bool` |  |
| `isDamage` | `bool` |  |

Flags: `SynchronousEvent`

### LFG_ROLE_CHECK_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isRequeue` | `bool` |  |

Flags: `SynchronousEvent`

### LFG_ROLE_CHECK_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_ROLE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LFG_UPDATE_RANDOM_INFO

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SHOW_LFG_EXPAND_SEARCH_PROMPT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_LFG_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WARFRONT_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `winner` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LFGDungeonInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `iconID` | `fileID` |  |
| `link` | `string?` |  |

### LFGLockInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `lfgID` | `number` |  |
| `reason` | `number` |  |
| `hideEntry` | `bool` |  |
