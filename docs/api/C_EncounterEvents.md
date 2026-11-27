# C_EncounterEvents

- **Present in:** all flavors
- **Namespace:** `C_EncounterEvents` (functions are called as `C_EncounterEvents.Name(...)`)
- **Blizzard system name(s):** EncounterEvents
- **Source file(s):** `EncounterEventsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetEventColor](#c_encountereventsgeteventcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventInfo](#c_encountereventsgeteventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventList](#c_encountereventsgeteventlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventSound](#c_encountereventsgeteventsound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasEventInfo](#c_encountereventshaseventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayEventSound](#c_encountereventsplayeventsound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEventColor](#c_encountereventsseteventcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEventSound](#c_encountereventsseteventsound) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EncounterEvents.GetEventColor

**Versions:** all flavors `[FRETM]`

```lua
color = C_EncounterEvents.GetEventColor(encounterEventID, trigger)
```

> Returns any custom color override applied for an encounter event.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventColorTrigger`](EncounterEventsShared.md#encountereventcolortrigger) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.GetEventInfo

**Versions:** all flavors `[FRETM]`

```lua
encounterEventInfo = C_EncounterEvents.GetEventInfo(encounterEventID)
```

> Returns information about an encounter event.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `encounterEventInfo` | [`EncounterEventInfo`](EncounterEventsShared.md#encountereventinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.GetEventList

**Versions:** all flavors `[FRETM]`

```lua
encounterEventIDs = C_EncounterEvents.GetEventList()
```

> Returns a list of all encounter event IDs.

| Return | Type | Notes |
|---|---|---|
| `encounterEventIDs` | `number[]` |  |

### C_EncounterEvents.GetEventSound

**Versions:** all flavors `[FRETM]`

```lua
sound = C_EncounterEvents.GetEventSound(encounterEventID, trigger)
```

> Returns information on a custom sound file to be played when an encounter event trigger occurs.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](EncounterEventsShared.md#encountereventsoundtrigger) |  |

| Return | Type | Notes |
|---|---|---|
| `sound` | [`EncounterEventSoundInfo`](EncounterEventsShared.md#encountereventsoundinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.HasEventInfo

**Versions:** all flavors `[FRETM]`

```lua
exists = C_EncounterEvents.HasEventInfo(encounterEventID)
```

> Returns true if an encounter event record with a specified ID exists.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.PlayEventSound

**Versions:** all flavors `[FRETM]`

```lua
handle = C_EncounterEvents.PlayEventSound(encounterEventID, trigger)
```

> Plays any registered custom sound file for a given encounter event trigger.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](EncounterEventsShared.md#encountereventsoundtrigger) |  |

| Return | Type | Notes |
|---|---|---|
| `handle` | `SoundHandle` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterEvents.SetEventColor

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterEvents.SetEventColor(encounterEventID, trigger, color?)
```

> Sets a custom color override for an encounter event. This can be used to colorize text or timer bars individually.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventColorTrigger`](EncounterEventsShared.md#encountereventcolortrigger) |  |
| `color` | `colorRGBA (ColorMixin)?` |  |

Flags: `SecretArguments=NotAllowed`

### C_EncounterEvents.SetEventSound

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterEvents.SetEventSound(encounterEventID, trigger, sound?)
```

> Sets a custom sound file to be played when an encounter event trigger occurs.

| Argument | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` |  |
| `trigger` | [`EncounterEventSoundTrigger`](EncounterEventsShared.md#encountereventsoundtrigger) |  |
| `sound` | [`EncounterEventSoundInfo?`](EncounterEventsShared.md#encountereventsoundinfo) |  |

Flags: `SecretArguments=NotAllowed`
