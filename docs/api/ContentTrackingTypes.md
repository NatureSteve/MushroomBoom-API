# ContentTrackingTypes

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ContentTrackingTypes
- **Source file(s):** `ContentTrackingTypesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ContentTrackingConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `MaxTrackedCollectableSources` | `number` | `15` |
| `MaxTrackedAchievements` | `number` | `10` |

### ContentTrackingError

Lua: `Enum.ContentTrackingError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Untrackable` | 0 |
| `MaxTracked` | 1 |
| `AlreadyTracked` | 2 |

### ContentTrackingMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |
| `trackableType` | [`ContentTrackingType`](#contenttrackingtype) |  |
| `trackableID` | `number` |  |
| `targetType` | [`ContentTrackingTargetType`](#contenttrackingtargettype) |  |
| `targetID` | `number` |  |
| `waypointText` | `string` |  |

### ContentTrackingResult

Lua: `Enum.ContentTrackingResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `DataPending` | 1 |
| `Failure` | 2 |

### ContentTrackingStopType

Lua: `Enum.ContentTrackingStopType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Invalidated` | 0 |
| `Collected` | 1 |
| `Manual` | 2 |

### ContentTrackingTargetType

Lua: `Enum.ContentTrackingTargetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `JournalEncounter` | 0 |
| `Vendor` | 1 |
| `Achievement` | 2 |
| `Profession` | 3 |
| `Quest` | 4 |

### ContentTrackingType

Lua: `Enum.ContentTrackingType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Appearance` | 0 |
| `Mount` | 1 |
| `Achievement` | 2 |
| `Decor` | 3 |

### EncounterTrackingInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `cstring` |  |
| `journalEncounterID` | `number?` |  |
| `journalInstanceID` | `number?` |  |
| `instanceName` | `cstring` |  |
| `subText` | `cstring?` |  |
| `difficultyID` | `number?` |  |
| `lfgDungeonID` | `number?` |  |
| `groupFinderActivityID` | `number?` |  |

### VendorTrackingInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `creatureName` | `cstring` |  |
| `zoneName` | `string?` |  |
| `currencyType` | `number?` |  |
| `cost` | `BigUInteger?` |  |
