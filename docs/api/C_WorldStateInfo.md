# C_WorldStateInfo

- **Present in:** all flavors
- **Namespace:** `C_WorldStateInfo` (functions are called as `C_WorldStateInfo.Name(...)`)
- **Blizzard system name(s):** WorldStateInfo
- **Source file(s):** `WorldStateInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CANCEL_PLAYER_COUNTDOWN](#cancel_player_countdown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [START_PLAYER_COUNTDOWN](#start_player_countdown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [START_TIMER](#start_timer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [STOP_TIMER_OF_TYPE](#stop_timer_of_type) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WORLD_STATE_TIMER_START](#world_state_timer_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WORLD_STATE_TIMER_STOP](#world_state_timer_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CANCEL_PLAYER_COUNTDOWN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `initiatedBy` | `WOWGUID` |  |
| `informChat` | `bool` |  |
| `initiatedByName` | `string?` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### START_PLAYER_COUNTDOWN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `initiatedBy` | `WOWGUID` |  |
| `timeRemaining` | `time_t` |  |
| `totalTime` | `time_t` |  |
| `informChat` | `bool` |  |
| `initiatedByName` | `string?` |  |

Flags: `SynchronousEvent`, `SecretInChatMessagingLockdown`

### START_TIMER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerType` | [`StartTimerType`](TimerConstants.md#starttimertype) |  |
| `timeRemaining` | `time_t` |  |
| `totalTime` | `time_t` |  |

Flags: `SynchronousEvent`

### STOP_TIMER_OF_TYPE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerType` | [`StartTimerType`](TimerConstants.md#starttimertype) |  |

Flags: `SynchronousEvent`

### WORLD_STATE_TIMER_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerID` | `number` |  |

Flags: `SynchronousEvent`

### WORLD_STATE_TIMER_STOP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `timerID` | `number` |  |

Flags: `SynchronousEvent`
