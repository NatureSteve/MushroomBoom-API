# C_QuestSession

- **Present in:** all flavors
- **Namespace:** `C_QuestSession` (functions are called as `C_QuestSession.Name(...)`)
- **Blizzard system name(s):** QuestSession
- **Source file(s):** `QuestSessionDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanStart](#c_questsessioncanstart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanStop](#c_questsessioncanstop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Exists](#c_questsessionexists) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableSessionCommand](#c_questsessiongetavailablesessioncommand) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPendingCommand](#c_questsessiongetpendingcommand) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProposedMaxLevelForSession](#c_questsessiongetproposedmaxlevelforsession) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSessionBeginDetails](#c_questsessiongetsessionbegindetails) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSuperTrackedQuest](#c_questsessiongetsupertrackedquest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasJoined](#c_questsessionhasjoined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPendingCommand](#c_questsessionhaspendingcommand) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestSessionStart](#c_questsessionrequestsessionstart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestSessionStop](#c_questsessionrequestsessionstop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendSessionBeginResponse](#c_questsessionsendsessionbeginresponse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetQuestIsSuperTracked](#c_questsessionsetquestissupertracked) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_QuestSession.CanStart

**Versions:** all flavors `[FRETM]`

```lua
allowed = C_QuestSession.CanStart()
```

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### C_QuestSession.CanStop

**Versions:** all flavors `[FRETM]`

```lua
allowed = C_QuestSession.CanStop()
```

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### C_QuestSession.Exists

**Versions:** all flavors `[FRETM]`

```lua
exists = C_QuestSession.Exists()
```

| Return | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

### C_QuestSession.GetAvailableSessionCommand

**Versions:** all flavors `[FRETM]`

```lua
command = C_QuestSession.GetAvailableSessionCommand()
```

| Return | Type | Notes |
|---|---|---|
| `command` | [`QuestSessionCommand`](QuestSessionConstants.md#questsessioncommand) |  |

### C_QuestSession.GetPendingCommand

**Versions:** all flavors `[FRETM]`

```lua
command = C_QuestSession.GetPendingCommand()
```

| Return | Type | Notes |
|---|---|---|
| `command` | [`QuestSessionCommand`](QuestSessionConstants.md#questsessioncommand) |  |

### C_QuestSession.GetProposedMaxLevelForSession

**Versions:** all flavors `[FRETM]`

```lua
proposedMaxLevel = C_QuestSession.GetProposedMaxLevelForSession()
```

| Return | Type | Notes |
|---|---|---|
| `proposedMaxLevel` | `number` |  |

### C_QuestSession.GetSessionBeginDetails

**Versions:** all flavors `[FRETM]`

```lua
details = C_QuestSession.GetSessionBeginDetails()
```

| Return | Type | Notes |
|---|---|---|
| `details` | [`QuestSessionPlayerDetails?`](#questsessionplayerdetails) |  |

### C_QuestSession.GetSuperTrackedQuest

**Versions:** all flavors `[FRETM]`

```lua
questID = C_QuestSession.GetSuperTrackedQuest()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

### C_QuestSession.HasJoined

**Versions:** all flavors `[FRETM]`

```lua
hasJoined = C_QuestSession.HasJoined()
```

| Return | Type | Notes |
|---|---|---|
| `hasJoined` | `bool` |  |

### C_QuestSession.HasPendingCommand

**Versions:** all flavors `[FRETM]`

```lua
hasPendingCommand = C_QuestSession.HasPendingCommand()
```

| Return | Type | Notes |
|---|---|---|
| `hasPendingCommand` | `bool` |  |

### C_QuestSession.RequestSessionStart

**Versions:** all flavors `[FRETM]`

```lua
C_QuestSession.RequestSessionStart()
```

### C_QuestSession.RequestSessionStop

**Versions:** all flavors `[FRETM]`

```lua
C_QuestSession.RequestSessionStop()
```

### C_QuestSession.SendSessionBeginResponse

**Versions:** all flavors `[FRETM]`

```lua
C_QuestSession.SendSessionBeginResponse(beginSession)
```

| Argument | Type | Notes |
|---|---|---|
| `beginSession` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestSession.SetQuestIsSuperTracked

**Versions:** all flavors `[FRETM]`

```lua
C_QuestSession.SetQuestIsSuperTracked(questID, superTrack)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `superTrack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [QUEST_SESSION_CREATED](#quest_session_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_DESTROYED](#quest_session_destroyed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_ENABLED_STATE_CHANGED](#quest_session_enabled_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_JOINED](#quest_session_joined) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_LEFT](#quest_session_left) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_MEMBER_CONFIRM](#quest_session_member_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_MEMBER_START_RESPONSE](#quest_session_member_start_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_SESSION_NOTIFICATION](#quest_session_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |

### QUEST_SESSION_CREATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_SESSION_DESTROYED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_SESSION_ENABLED_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SynchronousEvent`

### QUEST_SESSION_JOINED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_SESSION_LEFT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_SESSION_MEMBER_CONFIRM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_SESSION_MEMBER_START_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `response` | `bool` |  |

Flags: `SynchronousEvent`

### QUEST_SESSION_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`QuestSessionResult`](QuestSessionConstants.md#questsessionresult) |  |
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### QuestSessionPlayerDetails

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `guid` | `WOWGUID` |  |
