# C_EncounterTimeline

- **Present in:** all flavors
- **Namespace:** `C_EncounterTimeline` (functions are called as `C_EncounterTimeline.Name(...)`)
- **Blizzard system name(s):** EncounterTimeline
- **Source file(s):** `EncounterTimelineDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddEditModeEvents](#c_encountertimelineaddeditmodeevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddScriptEvent](#c_encountertimelineaddscriptevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelAllScriptEvents](#c_encountertimelinecancelallscriptevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelEditModeEvents](#c_encountertimelinecanceleditmodeevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelScriptEvent](#c_encountertimelinecancelscriptevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FinishScriptEvent](#c_encountertimelinefinishscriptevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentTime](#c_encountertimelinegetcurrenttime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventColor](#c_encountertimelinegeteventcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventCountBySource](#c_encountertimelinegeteventcountbysource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventHighlightTime](#c_encountertimelinegeteventhighlighttime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventInfo](#c_encountertimelinegeteventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventList](#c_encountertimelinegeteventlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventState](#c_encountertimelinegeteventstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventTimeElapsed](#c_encountertimelinegeteventtimeelapsed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventTimeRemaining](#c_encountertimelinegeteventtimeremaining) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventTimer](#c_encountertimelinegeteventtimer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventTrack](#c_encountertimelinegeteventtrack) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSortedEventList](#c_encountertimelinegetsortedeventlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackInfo](#c_encountertimelinegettrackinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackList](#c_encountertimelinegettracklist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackMaxEventDuration](#c_encountertimelinegettrackmaxeventduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTrackType](#c_encountertimelinegettracktype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetViewType](#c_encountertimelinegetviewtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasActiveEvents](#c_encountertimelinehasactiveevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnyEvents](#c_encountertimelinehasanyevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasPausedEvents](#c_encountertimelinehaspausedevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasVisibleEvents](#c_encountertimelinehasvisibleevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEventBlocked](#c_encountertimelineiseventblocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFeatureAvailable](#c_encountertimelineisfeatureavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFeatureEnabled](#c_encountertimelineisfeatureenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PauseScriptEvent](#c_encountertimelinepausescriptevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResumeScriptEvent](#c_encountertimelineresumescriptevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEventIconTextures](#c_encountertimelineseteventicontextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetViewType](#c_encountertimelinesetviewtype) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EncounterTimeline.AddEditModeEvents

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
loopTimerDuration = C_EncounterTimeline.AddEditModeEvents()
```

> Adds a predefined set of events to the timeline for display in Edit Mode.

| Return | Type | Notes |
|---|---|---|
| `loopTimerDuration` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
loopTimerDuration = C_EncounterTimeline.AddEditModeEvents()
```

> Adds a predefined set of events to the timeline for display in Edit Mode.

| Return | Type | Notes |
|---|---|---|
| `loopTimerDuration` | `DurationSeconds` |  |

### C_EncounterTimeline.AddScriptEvent

**Versions:** all flavors `[FRETM]`

```lua
eventID = C_EncounterTimeline.AddScriptEvent(eventInfo)
```

> Adds a custom event to the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventInfo` | [`EncounterTimelineScriptEventRequest`](#encountertimelinescripteventrequest) |  |

| Return | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.CancelAllScriptEvents

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.CancelAllScriptEvents()
```

> Cancels all custom timeline events, removing them from the timeline.

### C_EncounterTimeline.CancelEditModeEvents

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.CancelEditModeEvents()
```

> Removes all Edit Mode events from the timeline.

### C_EncounterTimeline.CancelScriptEvent

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.CancelScriptEvent(eventID)
```

> Cancels a custom timeline event, removing it from the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.FinishScriptEvent

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.FinishScriptEvent(eventID)
```

> Finishes a custom timeline event, removing it from the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetCurrentTime

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
currentTime = C_EncounterTimeline.GetCurrentTime()
```

> Returns the current timestamp used for rendering the timeline display.

| Return | Type | Notes |
|---|---|---|
| `currentTime` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
currentTime = C_EncounterTimeline.GetCurrentTime()
```

> Returns the current timestamp used for rendering the timeline display.

| Return | Type | Notes |
|---|---|---|
| `currentTime` | `DurationSeconds` |  |

### C_EncounterTimeline.GetEventColor

**Versions:** all flavors `[FRETM]`

```lua
color = C_EncounterTimeline.GetEventColor(eventID, overrideTrigger?)
```

> Returns the current color used to render timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |
| `overrideTrigger` | [`EncounterEventColorTrigger?`](EncounterEventsShared.md#encountereventcolortrigger) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `RequiresValidTimelineEvent`, `SecretWhenEncounterEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventCountBySource

**Versions:** all flavors `[FRETM]`

```lua
count = C_EncounterTimeline.GetEventCountBySource(source)
```

> Returns the number of present events in the timeline by their source type.

| Argument | Type | Notes |
|---|---|---|
| `source` | [`EncounterTimelineEventSource`](EncounterTimelineConstants.md#encountertimelineeventsource) |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterTimeline.GetEventHighlightTime

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
highlightTime = C_EncounterTimeline.GetEventHighlightTime()
```

> Returns the duration at which timeline events will be highlighted for imminency.

| Return | Type | Notes |
|---|---|---|
| `highlightTime` | `Seconds` |  |

**Signature in Era, TBC, MoP:**

```lua
highlightTime = C_EncounterTimeline.GetEventHighlightTime()
```

> Returns the duration at which timeline events will be highlighted for imminency.

| Return | Type | Notes |
|---|---|---|
| `highlightTime` | `DurationSeconds` |  |

### C_EncounterTimeline.GetEventInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_EncounterTimeline.GetEventInfo(eventID)
```

> Returns information about a timeline event. This data is generally expected to be static for the lifetime of an event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`EncounterTimelineEventInfo`](#encountertimelineeventinfo) |  |

Flags: `RequiresValidTimelineEvent`, `SecretWhenEncounterEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventList

**Versions:** all flavors `[FRETM]`

```lua
events = C_EncounterTimeline.GetEventList()
```

> Returns an unsorted list of event IDs present in the timeline.

| Return | Type | Notes |
|---|---|---|
| `events` | `EncounterTimelineEventID[]` |  |

### C_EncounterTimeline.GetEventState

**Versions:** all flavors `[FRETM]`

```lua
state = C_EncounterTimeline.GetEventState(eventID)
```

> Returns the current state of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`EncounterTimelineEventState`](EncounterTimelineConstants.md#encountertimelineeventstate) |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTimeElapsed

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
timeElapsed = C_EncounterTimeline.GetEventTimeElapsed(eventID)
```

> Returns the elapsed duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `timeElapsed` | `Seconds` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
timeElapsed = C_EncounterTimeline.GetEventTimeElapsed(eventID)
```

> Returns the elapsed duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `timeElapsed` | `DurationSeconds` |  |

Flags: `RequiresValidTimelineEvent`

### C_EncounterTimeline.GetEventTimeRemaining

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
timeRemaining = C_EncounterTimeline.GetEventTimeRemaining(eventID)
```

> Returns the remaining duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `timeRemaining` | `Seconds` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
timeRemaining = C_EncounterTimeline.GetEventTimeRemaining(eventID)
```

> Returns the remaining duration of a timeline event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `timeRemaining` | `DurationSeconds` |  |

Flags: `RequiresValidTimelineEvent`

### C_EncounterTimeline.GetEventTimer

**Versions:** all flavors `[FRETM]`

```lua
duration = C_EncounterTimeline.GetEventTimer(eventID)
```

> Returns a Duration object that tracks the elapsed duration of a timeline event. This object tracks the range [0, duration] of the event and automatically pauses its progression based on event state.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject?` |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetEventTrack

**Versions:** all flavors `[FRETM]`

```lua
track, trackSortIndex = C_EncounterTimeline.GetEventTrack(eventID)
```

> Returns information about the position of an event on the timeline.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |
| `trackSortIndex` | `luaIndex?` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetSortedEventList

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
events = C_EncounterTimeline.GetSortedEventList(maxEventCount?, maxEventDuration?, excludeTerminalStates, excludeHiddenEvents)
```

> Returns a sorted list of event IDs present in the timeline from shortest to longest remaining durations, meeting the requirements of the specified filters.

| Argument | Type | Notes |
|---|---|---|
| `maxEventCount` | `number?` | Maximum number of sorted events to return. |
| `maxEventDuration` | `Seconds?` | Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `True`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `True`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

| Return | Type | Notes |
|---|---|---|
| `events` | `EncounterTimelineEventID[]` |  |

Flags: `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
events = C_EncounterTimeline.GetSortedEventList(maxEventCount?, maxEventDuration?, excludeTerminalStates, excludeHiddenEvents)
```

> Returns a sorted list of event IDs present in the timeline from shortest to longest remaining durations, meeting the requirements of the specified filters.

| Argument | Type | Notes |
|---|---|---|
| `maxEventCount` | `number?` | Maximum number of sorted events to return. |
| `maxEventDuration` | `DurationSeconds?` | Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `True`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `True`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

| Return | Type | Notes |
|---|---|---|
| `events` | `EncounterTimelineEventID[]` |  |

### C_EncounterTimeline.GetTrackInfo

**Versions:** all flavors `[FRETM]`

```lua
trackInfo = C_EncounterTimeline.GetTrackInfo(track)
```

> Returns information for a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |

| Return | Type | Notes |
|---|---|---|
| `trackInfo` | [`EncounterTimelineTrackInfo`](#encountertimelinetrackinfo) |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetTrackList

**Versions:** all flavors `[FRETM]`

```lua
tracks = C_EncounterTimeline.GetTrackList()
```

> Returns information about all timeline tracks.

| Return | Type | Notes |
|---|---|---|
| `tracks` | [`EncounterTimelineTrackInfo[]`](#encountertimelinetrackinfo) |  |

### C_EncounterTimeline.GetTrackMaxEventDuration

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
maxEventDuration = C_EncounterTimeline.GetTrackMaxEventDuration(track)
```

> Returns the maximum permitted event duration on a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |

| Return | Type | Notes |
|---|---|---|
| `maxEventDuration` | `Seconds` |  |

Flags: `SecretArguments=NotAllowed`

**Signature in Era, TBC, MoP:**

```lua
maxEventDuration = C_EncounterTimeline.GetTrackMaxEventDuration(track)
```

> Returns the maximum permitted event duration on a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |

| Return | Type | Notes |
|---|---|---|
| `maxEventDuration` | `DurationSeconds` |  |

### C_EncounterTimeline.GetTrackType

**Versions:** all flavors `[FRETM]`

```lua
trackType = C_EncounterTimeline.GetTrackType(track)
```

> Returns the type of a single timeline track.

| Argument | Type | Notes |
|---|---|---|
| `track` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |

| Return | Type | Notes |
|---|---|---|
| `trackType` | [`EncounterTimelineTrackType`](EncounterTimelineConstants.md#encountertimelinetracktype) |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterTimeline.GetViewType

**Versions:** all flavors `[FRETM]`

```lua
viewType = C_EncounterTimeline.GetViewType()
```

> Returns the current view type of the timeline.

| Return | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](EncounterTimelineConstants.md#encountertimelineviewtype) |  |

### C_EncounterTimeline.HasActiveEvents

**Versions:** all flavors `[FRETM]`

```lua
hasActiveEvents = C_EncounterTimeline.HasActiveEvents()
```

> Returns true if the timeline contains any events in the active state.

| Return | Type | Notes |
|---|---|---|
| `hasActiveEvents` | `bool` |  |

### C_EncounterTimeline.HasAnyEvents

**Versions:** all flavors `[FRETM]`

```lua
hasAnyEvents = C_EncounterTimeline.HasAnyEvents()
```

> Returns true if the timeline contains any events in any state.

| Return | Type | Notes |
|---|---|---|
| `hasAnyEvents` | `bool` |  |

### C_EncounterTimeline.HasPausedEvents

**Versions:** all flavors `[FRETM]`

```lua
hasPausedEvents = C_EncounterTimeline.HasPausedEvents()
```

> Returns true if the timeline contains any events in the paused state.

| Return | Type | Notes |
|---|---|---|
| `hasPausedEvents` | `bool` |  |

### C_EncounterTimeline.HasVisibleEvents

**Versions:** all flavors `[FRETM]`

```lua
hasVisibleEvents = C_EncounterTimeline.HasVisibleEvents()
```

> Returns true if the timeline contains any events that are on visible tracks.

| Return | Type | Notes |
|---|---|---|
| `hasVisibleEvents` | `bool` |  |

### C_EncounterTimeline.IsEventBlocked

**Versions:** all flavors `[FRETM]`

```lua
blocked = C_EncounterTimeline.IsEventBlocked(eventID)
```

> Returns true if the event is in a 'blocked' state, where the cast for this event may not occur due to encounter conditions not being met.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

| Return | Type | Notes |
|---|---|---|
| `blocked` | `bool` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.IsFeatureAvailable

**Versions:** all flavors `[FRETM]`

```lua
isAvailable = C_EncounterTimeline.IsFeatureAvailable()
```

> Returns true if the encounter timeline feature is available on this client.

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_EncounterTimeline.IsFeatureEnabled

**Versions:** all flavors `[FRETM]`

```lua
isAvailableAndEnabled = C_EncounterTimeline.IsFeatureEnabled()
```

> Returns true if the encounter timeline feature has been enabled by the player. This function will always return false if the feature is not available.

| Return | Type | Notes |
|---|---|---|
| `isAvailableAndEnabled` | `bool` |  |

### C_EncounterTimeline.PauseScriptEvent

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.PauseScriptEvent(eventID)
```

> Pauses a custom timeline event, hiding it from the timeline. A paused event can later be resumed to show it again, or canceled.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.ResumeScriptEvent

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.ResumeScriptEvent(eventID)
```

> Resumes a custom timeline event, showing it on the timeline again if it is currently paused.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=NotAllowed`

### C_EncounterTimeline.SetEventIconTextures

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.SetEventIconTextures(eventID, includeIcons, textures)
```

> Updates a given vector of texture objects to reference art assets for icons associated with an event.

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |
| `includeIcons` | [`EncounterEventIconmask`](DungeonEncounterConstants.md#encountereventiconmask) | Mask to apply to candidate icons. Any icon bits not present in this set will not be assigned to textures. |
| `textures` | `SimpleTexture[]` | Array of texture objects to update. This will change the assigned atlases and alpha values of the region, applying secret aspects to protect the data. |

Flags: `RequiresValidTimelineEvent`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterTimeline.SetViewType

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterTimeline.SetViewType(viewType)
```

> Changes the view type for the timeline. This adjusts track layouts to be more appropriate for a specific mode and optimizes event processing.

| Argument | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](EncounterTimelineConstants.md#encountertimelineviewtype) |  |

Flags: `SecretArguments=NotAllowed`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENCOUNTER_TIMELINE_EVENT_ADDED](#encounter_timeline_event_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED](#encounter_timeline_event_block_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED](#encounter_timeline_event_color_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT](#encounter_timeline_event_highlight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_REMOVED](#encounter_timeline_event_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED](#encounter_timeline_event_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED](#encounter_timeline_event_track_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_LAYOUT_UPDATED](#encounter_timeline_layout_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_STATE_UPDATED](#encounter_timeline_state_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_VIEW_ACTIVATED](#encounter_timeline_view_activated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_TIMELINE_VIEW_DEACTIVATED](#encounter_timeline_view_deactivated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ENCOUNTER_TIMELINE_EVENT_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventInfo` | [`EncounterTimelineEventInfo`](#encountertimelineeventinfo) |  |

> Fired when an event has been added to the timeline.
Flags: `SynchronousEvent`, `SecretWhenEncounterEvent`

### ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has transitioned into or out of a 'blocked' status.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has met a condition that should trigger a color change.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has met a condition that should trigger its highlight glow animation.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_EVENT_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has been removed from the timeline. This is guaranteed to fire after an event has transitioned to a 'final' state such as Canceled or Finished, and will be delayed at least one game tick to allow for API queries to still access event data in OnUpdate scripts. This is fired post-removal of the event, and so queries using the supplied event ID will return nil.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has changed state.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventID` | `EncounterTimelineEventID` |  |

> Fired when an event has changed track, or has been re-ordered within its existing track.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_LAYOUT_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

> Fired when the layout of tracks on the timeline has been updated. This can include changes to the minimum or maximum durations of tracks.
Flags: `SynchronousEvent`

### ENCOUNTER_TIMELINE_STATE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

> Signaled when conditions controlling the visibility of the encounter timeline are updated.
Flags: `UniqueEvent`

### ENCOUNTER_TIMELINE_VIEW_ACTIVATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](EncounterTimelineConstants.md#encountertimelineviewtype) |  |

> Fired when a new timeline view is being activated. This is fired after a full layout and timeline data update, allowing the UI to immediately query the API and get usable results.
Flags: `SynchronousEvent`

### ENCOUNTER_TIMELINE_VIEW_DEACTIVATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `viewType` | [`EncounterTimelineViewType`](EncounterTimelineConstants.md#encountertimelineviewtype) |  |

> Fired when the current timeline view is being deactivated. The UI should clear all stored timeline event data and release all frames back to pools during this event.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EncounterTimelineEventFilter

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `maxEventCount` | `number?` | Maximum number of sorted events to return. |
| `maxEventDuration` | `Seconds?` | Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `True`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `True`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `maxEventCount` | `number?` | Maximum number of sorted events to return. |
| `maxEventDuration` | `DurationSeconds?` | Maximum duration of sorted events to return. |
| `excludeTerminalStates` | `bool` | default `True`; If false, include events that are terminal states such as Canceled or Finished. |
| `excludeHiddenEvents` | `bool` | default `True`; If false, include events that should be hidden by user configuration, such as events on long tracks when the user has opted to not show long countdowns. |

### EncounterTimelineEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `id` | `EncounterTimelineEventID` | Instance ID for this event.; NeverSecret |
| `source` | [`EncounterTimelineEventSource`](EncounterTimelineConstants.md#encountertimelineeventsource) | Source that this event came from.; NeverSecret |
| `spellName` | `string` | Spell name associated with this event. For script events, this may instead be the contents of the 'overrideName' field if it wasn't empty. |
| `spellID` | `number` | Spell ID associated with this event. |
| `iconFileID` | `fileID` | Icon file ID associated with this event. |
| `duration` | `Seconds` | Base duration of this event at the point that it was queued onto the timeline.; NeverSecret |
| `maxQueueDuration` | `Seconds` | Hold duration for this event after it reaches the end of the timeline. During this period, the event will sit in the queued track of the timeline until manually finished or this added duration expires.; NeverSecret |
| `icons` | [`EncounterEventIconmask`](DungeonEncounterConstants.md#encountereventiconmask) | Bitmask of active icon states for this event. |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) | Severity of this event. |
| `isApproximate` | `bool` | If true, this event is an approximation and may not occur exactly when the timeline suggests it will. |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `id` | `EncounterTimelineEventID` | Instance ID for this event. |
| `source` | [`EncounterTimelineEventSource`](EncounterTimelineConstants.md#encountertimelineeventsource) | Source that this event came from. |
| `spellName` | `string` | Spell name associated with this event. For script events, this may instead be the contents of the 'overrideName' field if it wasn't empty. |
| `spellID` | `number` | Spell ID associated with this event. |
| `iconFileID` | `fileID` | Icon file ID associated with this event. |
| `duration` | `DurationSeconds` | Base duration of this event at the point that it was queued onto the timeline. |
| `maxQueueDuration` | `DurationSeconds` | Hold duration for this event after it reaches the end of the timeline. During this period, the event will sit in the queued track of the timeline until manually finished or this added duration expires. |
| `icons` | [`EncounterEventIconmask`](DungeonEncounterConstants.md#encountereventiconmask) | Bitmask of active icon states for this event. |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) | Severity of this event. |
| `isApproximate` | `bool` | If true, this event is an approximation and may not occur exactly when the timeline suggests it will. |

### EncounterTimelineScriptEventRequest

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `iconFileID` | `fileID` |  |
| `duration` | `Seconds` |  |
| `maxQueueDuration` | `Seconds` | default `0` |
| `overrideName` | `stringView` | default `` |
| `icons` | [`EncounterEventIconmask?`](DungeonEncounterConstants.md#encountereventiconmask) |  |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) | default `Medium` |
| `paused` | `bool` | default `False` |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `iconFileID` | `fileID` |  |
| `duration` | `DurationSeconds` |  |
| `maxQueueDuration` | `DurationSeconds` | default `0` |
| `overrideName` | `stringView` | default `` |
| `icons` | [`EncounterEventIconmask?`](DungeonEncounterConstants.md#encountereventiconmask) |  |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) | default `Medium` |
| `paused` | `bool` | default `False` |

### EncounterTimelineTrackInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `id` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |
| `type` | [`EncounterTimelineTrackType`](EncounterTimelineConstants.md#encountertimelinetracktype) |  |
| `minimumDuration` | `Seconds?` | The exclusive lower bound of durations for events on this track. If zero, this should be treated as an inclusive lower bound. This bound is ignored by the timeline sequence in circumstances where an adjacent Sorted track would exceed its maximum event count, requiring events be pushed 'to the left' by one track. |
| `maximumDuration` | `Seconds?` | The inclusive upper bound of durations for events on this track. |
| `minimumEventIntroDuration` | `Seconds?` | Lower duration bound for events that want to transition onto this track from an Indeterminate position. Events below this duration are artificially kept in the indeterminate track state until they can transition into a later track in the timeline sequence. |
| `minimumEventGapDuration` | `Seconds?` | Minimum duration gap that must exist between two sequential candidate events for this track. If two event durations have a distance under this figure, the later of the two events will be artifically kept in the indeterminate track state until it can transition into a later track in the timeline sequence. |
| `maximumEventCount` | `number?` | The maximum number of events permitted within this track. This only applies to Sorted tracks. |
| `sortDirection` | [`EncounterTimelineEventSortDirection?`](EncounterTimelineConstants.md#encountertimelineeventsortdirection) | Sort ordering for events within this track. This only applies to Sorted tracks. |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `id` | [`EncounterTimelineTrack`](EncounterTimelineConstants.md#encountertimelinetrack) |  |
| `type` | [`EncounterTimelineTrackType`](EncounterTimelineConstants.md#encountertimelinetracktype) |  |
| `minimumDuration` | `DurationSeconds?` | The exclusive lower bound of durations for events on this track. If zero, this should be treated as an inclusive lower bound. This bound is ignored by the timeline sequence in circumstances where an adjacent Sorted track would exceed its maximum event count, requiring events be pushed 'to the left' by one track. |
| `maximumDuration` | `DurationSeconds?` | The inclusive upper bound of durations for events on this track. |
| `minimumEventIntroDuration` | `DurationSeconds?` | Lower duration bound for events that want to transition onto this track from an Indeterminate position. Events below this duration are artificially kept in the indeterminate track state until they can transition into a later track in the timeline sequence. |
| `minimumEventGapDuration` | `DurationSeconds?` | Minimum duration gap that must exist between two sequential candidate events for this track. If two event durations have a distance under this figure, the later of the two events will be artifically kept in the indeterminate track state until it can transition into a later track in the timeline sequence. |
| `maximumEventCount` | `number?` | The maximum number of events permitted within this track. This only applies to Sorted tracks. |
| `sortDirection` | [`EncounterTimelineEventSortDirection?`](EncounterTimelineConstants.md#encountertimelineeventsortdirection) | Sort ordering for events within this track. This only applies to Sorted tracks. |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresValidTimelineEvent` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SecretWhenEncounterEvent` | Secret |  | ✓ | ✓ | · | · | · |
