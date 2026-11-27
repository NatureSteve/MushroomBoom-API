# EncounterTimelineConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** EncounterTimelineConstants
- **Source file(s):** `EncounterTimelineConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### EncounterTimelineEventConstants

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `ENCOUNTER_TIMELINE_INVALID_EVENT` | `number` | `0` |
| `ENCOUNTER_TIMELINE_RESERVED_EVENT_COUNT` | `number` | `40` |

### EncounterTimelineEventSortDirection

Lua: `Enum.EncounterTimelineEventSortDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Descending` | 0 |
| `Ascending` | 1 |

### EncounterTimelineEventSource

Lua: `Enum.EncounterTimelineEventSource`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Encounter` | 0 |
| `Script` | 1 |
| `EditMode` | 2 |

> Enumeration of all encounter timeline event sources.
### EncounterTimelineEventState

Lua: `Enum.EncounterTimelineEventState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Active` | 0 |
| `Paused` | 1 |
| `Finished` | 2 |
| `Canceled` | 3 |

> Enumeration of all encounter timeline event states.
### EncounterTimelineIconMasks

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `EncounterTimelineTankAlertIcons` | `EncounterEventIconmask` | `TankRole` |
| `EncounterTimelineHealerAlertIcons` | `EncounterEventIconmask` | `HealerRole` |
| `EncounterTimelineDamageAlertIcons` | `EncounterEventIconmask` | `DpsRole` |
| `EncounterTimelineDeadlyIcons` | `EncounterEventIconmask` | `DeadlyEffect` |
| `EncounterTimelineDispelIcons` | `EncounterEventIconmask` | `124` |
| `EncounterTimelineEnrageIcons` | `EncounterEventIconmask` | `EnrageEffect` |
| `EncounterTimelineAllIcons` | `EncounterEventIconmask` | `1023` |
| `EncounterTimelineRoleIcons` | `EncounterEventIconmask` | `896` |
| `EncounterTimelineOtherIcons` | `EncounterEventIconmask` | `127` |
| `EncounterTimelineNoIcons` | `EncounterEventIconmask` | `0` |

### EncounterTimelineIconSet

Lua: `Enum.EncounterTimelineIconSet`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TankAlert` | 1 |
| `HealerAlert` | 2 |
| `DamageAlert` | 3 |
| `Deadly` | 4 |
| `Dispel` | 5 |
| `Enrage` | 6 |

### EncounterTimelineTrack

Lua: `Enum.EncounterTimelineTrack`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Queued` | 0 |
| `Short` | 1 |
| `Medium` | 2 |
| `Long` | 3 |
| `Indeterminate` | 4 |

> Enumeration of all encounter timeline tracks., Tracks are not permitted to overlap (but may have a zero duration span), and are contiguously ordered from shortest maximum duration to longest.
### EncounterTimelineTrackType

Lua: `Enum.EncounterTimelineTrackType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `Sorted` | 1 |
| `Linear` | 2 |

> Enumeration of all encounter timeline track types. Track types infer behavioral aspects of the track, for example whether or not we associate sort orders to events in the track.
### EncounterTimelineViewType

Lua: `Enum.EncounterTimelineViewType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Timeline` | 1 |
| `Bars` | 2 |

> Enumeration of view types for the timeline., View types control layout parameters for the timeline such as maximum track durations and event counts, and optimize event processing for expected display behaviors.
