# C_SocialQueue

- **Present in:** all flavors
- **Namespace:** `C_SocialQueue` (functions are called as `C_SocialQueue.Name(...)`)
- **Blizzard system name(s):** SocialQueue, SocialQueueSystemStatus
- **Source file(s):** `SocialQueueDocumentation.lua`, `SocialQueueSystemStatusDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllGroups](#c_socialqueuegetallgroups) | ✓ | ✓ | · | · | · |
| [GetConfig](#c_socialqueuegetconfig) | ✓ | ✓ | · | · | · |
| [GetGroupForPlayer](#c_socialqueuegetgroupforplayer) | ✓ | ✓ | · | · | · |
| [GetGroupInfo](#c_socialqueuegetgroupinfo) | ✓ | ✓ | · | · | · |
| [GetGroupMembers](#c_socialqueuegetgroupmembers) | ✓ | ✓ | · | · | · |
| [GetGroupQueues](#c_socialqueuegetgroupqueues) | ✓ | ✓ | · | · | · |
| [IsSystemEnabled](#c_socialqueueissystemenabled) | ✓ | ✓ | · | · | · |
| [IsSystemSupported](#c_socialqueueissystemsupported) | ✓ | ✓ | · | · | · |
| [RequestToJoin](#c_socialqueuerequesttojoin) | ✓ | ✓ | · | · | · |
| [SignalToastDisplayed](#c_socialqueuesignaltoastdisplayed) | ✓ | ✓ | · | · | · |

### C_SocialQueue.GetAllGroups

**Versions:** Forever, Retail `[FR---]`

```lua
groupGUIDs = C_SocialQueue.GetAllGroups(allowNonJoinable, allowNonQueuedGroups)
```

| Argument | Type | Notes |
|---|---|---|
| `allowNonJoinable` | `bool` | default `False` |
| `allowNonQueuedGroups` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `groupGUIDs` | `WOWGUID[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetConfig

**Versions:** Forever, Retail `[FR---]`

```lua
config = C_SocialQueue.GetConfig()
```

| Return | Type | Notes |
|---|---|---|
| `config` | [`SocialQueueConfig`](#socialqueueconfig) |  |

Flags: `MayReturnNothing`

### C_SocialQueue.GetGroupForPlayer

**Versions:** Forever, Retail `[FR---]`

```lua
groupGUID, isSoloQueueParty = C_SocialQueue.GetGroupForPlayer(playerGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `isSoloQueueParty` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupInfo

**Versions:** Forever, Retail `[FR---]`

```lua
canJoin, numQueues, needTank, needHealer, needDamage, isSoloQueueParty, questSessionActive, leaderGUID = C_SocialQueue.GetGroupInfo(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `canJoin` | `bool` |  |
| `numQueues` | `number` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isSoloQueueParty` | `bool` |  |
| `questSessionActive` | `bool` |  |
| `leaderGUID` | `WOWGUID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupMembers

**Versions:** Forever, Retail `[FR---]`

```lua
groupMembers = C_SocialQueue.GetGroupMembers(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `groupMembers` | [`SocialQueuePlayerInfo[]`](#socialqueueplayerinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.GetGroupQueues

**Versions:** Forever, Retail `[FR---]`

```lua
queues = C_SocialQueue.GetGroupQueues(groupGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `queues` | [`SocialQueueGroupQueueInfo[]`](#socialqueuegroupqueueinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.IsSystemEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isSystemEnabled = C_SocialQueue.IsSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isSystemEnabled` | `bool` |  |

### C_SocialQueue.IsSystemSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isSystemSupported = C_SocialQueue.IsSystemSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSystemSupported` | `bool` |  |

### C_SocialQueue.RequestToJoin

**Versions:** Forever, Retail `[FR---]`

```lua
requestSuccessful = C_SocialQueue.RequestToJoin(groupGUID, applyAsTank, applyAsHealer, applyAsDamage)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `applyAsTank` | `bool` | default `False` |
| `applyAsHealer` | `bool` | default `False` |
| `applyAsDamage` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `requestSuccessful` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SocialQueue.SignalToastDisplayed

**Versions:** Forever, Retail `[FR---]`

```lua
C_SocialQueue.SignalToastDisplayed(groupGUID, priority)
```

| Argument | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `priority` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SOCIAL_QUEUE_CONFIG_UPDATED](#social_queue_config_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCIAL_QUEUE_UPDATE](#social_queue_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED](#social_ui_social_queue_system_status_updated) | ✓ | ✓ | · | · | · |

### SOCIAL_QUEUE_CONFIG_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCIAL_QUEUE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `groupGUID` | `WOWGUID` |  |
| `numAddedItems` | `number?` |  |

Flags: `SynchronousEvent`

### SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### SocialQueueConfig

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `TOASTS_DISABLED` | `bool` |  |
| `TOAST_DURATION` | `number` |  |
| `DELAY_DURATION` | `number` |  |
| `QUEUE_MULTIPLIER` | `number` |  |
| `PLAYER_MULTIPLIER` | `number` |  |
| `PLAYER_FRIEND_VALUE` | `number` |  |
| `PLAYER_GUILD_VALUE` | `number` |  |
| `THROTTLE_INITIAL_THRESHOLD` | `number` |  |
| `THROTTLE_DECAY_TIME` | `number` |  |
| `THROTTLE_PRIORITY_SPIKE` | `number` |  |
| `THROTTLE_MIN_THRESHOLD` | `number` |  |
| `THROTTLE_PVP_PRIORITY_NORMAL` | `number` |  |
| `THROTTLE_PVP_PRIORITY_LOW` | `number` |  |
| `THROTTLE_PVP_HONOR_THRESHOLD` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_DEFAULT` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_ABOVE` | `number` |  |
| `THROTTLE_LFGLIST_PRIORITY_BELOW` | `number` |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_ABOVE` | `number` |  |
| `THROTTLE_LFGLIST_ILVL_SCALING_BELOW` | `number` |  |
| `THROTTLE_RF_PRIORITY_ABOVE` | `number` |  |
| `THROTTLE_RF_ILVL_SCALING_ABOVE` | `number` |  |
| `THROTTLE_DF_MAX_ITEM_LEVEL` | `number` |  |
| `THROTTLE_DF_BEST_PRIORITY` | `number` |  |

### SocialQueueGroupInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `canJoin` | `bool` |  |
| `numQueues` | `number` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isSoloQueueParty` | `bool` |  |
| `questSessionActive` | `bool` |  |
| `leaderGUID` | `WOWGUID` |  |

### SocialQueueGroupQueueInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `clientID` | `number` |  |
| `eligible` | `bool` |  |
| `needTank` | `bool` |  |
| `needHealer` | `bool` |  |
| `needDamage` | `bool` |  |
| `isAutoAccept` | `bool` |  |
| `queueData` | [`QueueSpecificInfo`](QueueSpecific.md#queuespecificinfo) |  |

### SocialQueuePlayerInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `clubId` | `ClubId?` |  |
