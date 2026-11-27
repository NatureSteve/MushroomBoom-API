# C_EventScheduler

- **Present in:** all flavors
- **Namespace:** `C_EventScheduler` (functions are called as `C_EventScheduler.Name(...)`)
- **Blizzard system name(s):** EventSchedulerUI
- **Source file(s):** `EventSchedulerUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanShowEvents](#c_eventschedulercanshowevents) | ✓ | ✓ | · | · | · |
| [ClearReminder](#c_eventschedulerclearreminder) | ✓ | ✓ | · | · | · |
| [GetActiveContinentName](#c_eventschedulergetactivecontinentname) | ✓ | ✓ | · | · | · |
| [GetEventUiMapID](#c_eventschedulergeteventuimapid) | ✓ | ✓ | · | · | · |
| [GetEventZoneName](#c_eventschedulergeteventzonename) | ✓ | ✓ | · | · | · |
| [GetOngoingEvents](#c_eventschedulergetongoingevents) | ✓ | ✓ | · | · | · |
| [GetScheduledEvents](#c_eventschedulergetscheduledevents) | ✓ | ✓ | · | · | · |
| [HasData](#c_eventschedulerhasdata) | ✓ | ✓ | · | · | · |
| [HasSavedReminders](#c_eventschedulerhassavedreminders) | ✓ | ✓ | · | · | · |
| [RequestEvents](#c_eventschedulerrequestevents) | ✓ | ✓ | · | · | · |
| [SetReminder](#c_eventschedulersetreminder) | ✓ | ✓ | · | · | · |

### C_EventScheduler.CanShowEvents

**Versions:** Forever, Retail `[FR---]`

```lua
canShow = C_EventScheduler.CanShowEvents()
```

> Returns true if there are any events eligible to show for the player.

| Return | Type | Notes |
|---|---|---|
| `canShow` | `bool` |  |

### C_EventScheduler.ClearReminder

**Versions:** Forever, Retail `[FR---]`

```lua
C_EventScheduler.ClearReminder(eventKey)
```

> Clears reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.

| Argument | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetActiveContinentName

**Versions:** Forever, Retail `[FR---]`

```lua
name = C_EventScheduler.GetActiveContinentName()
```

> Returns the name of the continent with current events

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`

### C_EventScheduler.GetEventUiMapID

**Versions:** Forever, Retail `[FR---]`

```lua
uiMapID = C_EventScheduler.GetEventUiMapID(areaPoiID)
```

> Will try to figure out a UiMap for an areaPOI.

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetEventZoneName

**Versions:** Forever, Retail `[FR---]`

```lua
name = C_EventScheduler.GetEventZoneName(areaPoiID)
```

> Will try to figure out a map zone name for an areaPOI

| Argument | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EventScheduler.GetOngoingEvents

**Versions:** Forever, Retail `[FR---]`

```lua
events = C_EventScheduler.GetOngoingEvents()
```

> Will request data from the server on a throttle

| Return | Type | Notes |
|---|---|---|
| `events` | [`OngoingEventInfo[]`](#ongoingeventinfo) |  |

Flags: `MayReturnNothing`

### C_EventScheduler.GetScheduledEvents

**Versions:** Forever, Retail `[FR---]`

```lua
events = C_EventScheduler.GetScheduledEvents()
```

> Will request data from the server on a throttle

| Return | Type | Notes |
|---|---|---|
| `events` | [`ScheduledEventInfo[]`](#scheduledeventinfo) |  |

Flags: `MayReturnNothing`

### C_EventScheduler.HasData

**Versions:** Forever, Retail `[FR---]`

```lua
hasData = C_EventScheduler.HasData()
```

> True if the server sent a list, even if the list had 0 events.

| Return | Type | Notes |
|---|---|---|
| `hasData` | `bool` |  |

### C_EventScheduler.HasSavedReminders

**Versions:** Forever, Retail `[FR---]`

```lua
hasSavedReminders = C_EventScheduler.HasSavedReminders()
```

> Returns whether there are any event reminders saved. Can include reminders that have expired since set and haven't gotten removed yet. Has to be called after cvars are loaded.

| Return | Type | Notes |
|---|---|---|
| `hasSavedReminders` | `bool` |  |

### C_EventScheduler.RequestEvents

**Versions:** Forever, Retail `[FR---]`

```lua
C_EventScheduler.RequestEvents()
```

> Requests events from the server, subject to throttle

### C_EventScheduler.SetReminder

**Versions:** Forever, Retail `[FR---]`

```lua
C_EventScheduler.SetReminder(eventKey)
```

> Sets reminder on a scheduled event. Must use endTime to identify which specific instance in the case of repeating ones.

| Argument | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EVENT_SCHEDULER_UPDATE](#event_scheduler_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EVENT_SCHEDULER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EventDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `hideTimeLeft` | `bool` | default `False` |
| `hideDescription` | `bool` | default `False` |
| `overrideAtlas` | `textureAtlas?` |  |
| `overrideTooltipWidgetSetID` | `number?` |  |

### OngoingEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `rewardsClaimed` | `bool` | default `False` |
| `displayInfo` | [`EventDisplayInfo`](#eventdisplayinfo) |  |

### ScheduledEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `eventKey` | `string` |  |
| `eventID` | `number` |  |
| `areaPoiID` | `number` |  |
| `startTime` | `time_t` |  |
| `endTime` | `time_t` |  |
| `duration` | `time_t` |  |
| `hasReminder` | `bool` | default `False` |
| `rewardsClaimed` | `bool` | default `False` |
| `displayInfo` | [`EventDisplayInfo`](#eventdisplayinfo) |  |
