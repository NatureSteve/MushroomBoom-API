# C_LobbyMatchmakerInfo

- **Present in:** all flavors
- **Namespace:** `C_LobbyMatchmakerInfo` (functions are called as `C_LobbyMatchmakerInfo.Name(...)`)
- **Blizzard system name(s):** LobbyMatchmakerInfo
- **Source file(s):** `LobbyMatchmakerInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AbandonQueue](#c_lobbymatchmakerinfoabandonqueue) | ✓ | · | · | · |
| [EnterQueue](#c_lobbymatchmakerinfoenterqueue) | ✓ | · | · | · |
| [GetCurrQueuePlaylistEntry](#c_lobbymatchmakerinfogetcurrqueueplaylistentry) | ✓ | · | · | · |
| [GetCurrQueueState](#c_lobbymatchmakerinfogetcurrqueuestate) | ✓ | · | · | · |
| [GetQueueFromMainlineEnabled](#c_lobbymatchmakerinfogetqueuefrommainlineenabled) | ✓ | · | · | · |
| [GetQueueStartTime](#c_lobbymatchmakerinfogetqueuestarttime) | ✓ | · | · | · |
| [IsInQueue](#c_lobbymatchmakerinfoisinqueue) | ✓ | ✓ | ✓ | ✓ |
| [RespondToQueuePop](#c_lobbymatchmakerinforespondtoqueuepop) | ✓ | · | · | · |

### C_LobbyMatchmakerInfo.AbandonQueue

**Versions:** Retail `[R---]`

```lua
C_LobbyMatchmakerInfo.AbandonQueue()
```

### C_LobbyMatchmakerInfo.EnterQueue

**Versions:** Retail `[R---]`

```lua
C_LobbyMatchmakerInfo.EnterQueue(playlistEntry)
```

| Argument | Type | Notes |
|---|---|---|
| `playlistEntry` | `PartyPlaylistEntry` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry

**Versions:** Retail `[R---]`

```lua
playlistEntry = C_LobbyMatchmakerInfo.GetCurrQueuePlaylistEntry()
```

| Return | Type | Notes |
|---|---|---|
| `playlistEntry` | `PartyPlaylistEntry` |  |

### C_LobbyMatchmakerInfo.GetCurrQueueState

**Versions:** Retail `[R---]`

```lua
queueState = C_LobbyMatchmakerInfo.GetCurrQueueState()
```

| Return | Type | Notes |
|---|---|---|
| `queueState` | [`PlunderstormQueueState`](#plunderstormqueuestate) |  |

### C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled

**Versions:** Retail `[R---]`

```lua
queueFromMainlineEnabled = C_LobbyMatchmakerInfo.GetQueueFromMainlineEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `queueFromMainlineEnabled` | `bool` |  |

### C_LobbyMatchmakerInfo.GetQueueStartTime

**Versions:** Retail `[R---]`

```lua
queueStartTime = C_LobbyMatchmakerInfo.GetQueueStartTime()
```

| Return | Type | Notes |
|---|---|---|
| `queueStartTime` | `number` |  |

### C_LobbyMatchmakerInfo.IsInQueue

**Versions:** all flavors `[RETM]`

```lua
isInQueue = C_LobbyMatchmakerInfo.IsInQueue()
```

| Return | Type | Notes |
|---|---|---|
| `isInQueue` | `bool` |  |

### C_LobbyMatchmakerInfo.RespondToQueuePop

**Versions:** Retail `[R---]`

```lua
C_LobbyMatchmakerInfo.RespondToQueuePop(acceptQueue)
```

| Argument | Type | Notes |
|---|---|---|
| `acceptQueue` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LOBBY_MATCHMAKER_QUEUE_ABANDONED](#lobby_matchmaker_queue_abandoned) | ✓ | ✓ | ✓ | ✓ |
| [LOBBY_MATCHMAKER_QUEUE_ERROR](#lobby_matchmaker_queue_error) | ✓ | ✓ | ✓ | ✓ |
| [LOBBY_MATCHMAKER_QUEUE_EXPIRED](#lobby_matchmaker_queue_expired) | ✓ | ✓ | ✓ | ✓ |
| [LOBBY_MATCHMAKER_QUEUE_POPPED](#lobby_matchmaker_queue_popped) | ✓ | ✓ | ✓ | ✓ |
| [LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE](#lobby_matchmaker_queue_status_update) | ✓ | ✓ | ✓ | ✓ |

### LOBBY_MATCHMAKER_QUEUE_ABANDONED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### LOBBY_MATCHMAKER_QUEUE_ERROR

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### LOBBY_MATCHMAKER_QUEUE_EXPIRED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### LOBBY_MATCHMAKER_QUEUE_POPPED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### LobbyMatchmakerQueueInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `isQueueActive` | `bool` | default `False` |
| `playlistEntryID` | `PartyPlaylistEntry` |  |
| `queueState` | [`PlunderstormQueueState`](#plunderstormqueuestate) |  |
| `queueStartTime` | `number` |  |

### PlunderstormQueueState

Lua: `Enum.PlunderstormQueueState`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Queued` | 1 |
| `Proposed` | 2 |
| `Suspended` | 3 |
