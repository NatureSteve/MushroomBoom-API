# EncounterEventsShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** EncounterEventsShared
- **Source file(s):** `EncounterEventsSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### EncounterEventColorTrigger

Lua: `Enum.EncounterEventColorTrigger`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TextWarning` | 0 |
| `TimelineEvent` | 1 |
| `TimelineEventHighlight` | 2 |

### EncounterEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `encounterEventID` | `number` | ID of the encounter event record. |
| `enabled` | `bool` | If true, this event should be displayed on boss ability HUD elements. |
| `spellID` | `number` | Spell ID that triggers this event. A single spell may be used by multiple encounter events. |
| `iconFileID` | `number` | Icon file ID for the event. Typically the same as the spell icon, but may be overridden. |
| `severity` | [`EncounterEventSeverity`](DungeonEncounterConstants.md#encountereventseverity) | Severity level of this event. |
| `icons` | [`EncounterEventIconmask`](DungeonEncounterConstants.md#encountereventiconmask) | Bitmask of spell support icons to show for this event. |

### EncounterEventSoundInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `file` | `FileAsset` | Sound file to be played when triggered. |
| `channel` | `UISoundSubType` | default `g_defaultSI3UISoundSubTypeForLua`; Sound channel to play this file on. |
| `volume` | `number` | default `1`; Volume scalar for the sound file. |

### EncounterEventSoundTrigger

Lua: `Enum.EncounterEventSoundTrigger`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `OnTextWarningShown` | 0 |
| `OnTimelineEventFinished` | 1 |
| `OnTimelineEventHighlight` | 2 |
