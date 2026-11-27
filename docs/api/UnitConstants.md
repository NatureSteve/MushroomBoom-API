# UnitConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UnitConstants
- **Source file(s):** `UnitConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AddPrivateAuraAnchorArgs

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |
| `auraIndex` | `number` |  |
| `parent` | `SimpleFrame` |  |
| `showCooldownFrame` | `bool` | default `False` |
| `showCooldownEdge` | `bool` | default `False` |
| `showCountdownNumbers` | `bool` | default `False` |
| `showDispelIcon` | `bool` | default `False` |
| `isContainer` | `bool` | default `False` |
| `iconInfo` | [`PrivateAuraIconInfo?`](#privateauraiconinfo) |  |
| `durationAnchor` | [`AnchorBinding?`](UIShared.md#anchorbinding) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `cstring` |  |
| `auraIndex` | `number` |  |
| `parent` | `SimpleFrame` |  |
| `showCountdownFrame` | `bool` |  |
| `showCountdownNumbers` | `bool` |  |
| `isContainer` | `bool` |  |
| `iconInfo` | [`PrivateAuraIconInfo?`](#privateauraiconinfo) |  |
| `durationAnchor` | [`AnchorBinding?`](UIShared.md#anchorbinding) |  |

### GroupBuffVisualAlertInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `visualValue` | [`VisualAlertType`](VisualAlertConstants.md#visualalerttype) |  |

### PrivateAuraIconInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconAnchor` | [`AnchorBinding`](UIShared.md#anchorbinding) |  |
| `iconWidth` | `uiUnit` |  |
| `iconHeight` | `uiUnit` |  |
| `borderScale` | `uiUnit?` |  |

### UnitAuraSoundInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `spellID` | `number` |  |
| `soundFileName` | `string?` | Sound file to play. Playback stops after five seconds. |
| `soundFileID` | `number?` | Sound file to play. Playback stops after five seconds. |
| `outputChannel` | `string?` |  |
| `throttleSeconds` | `number?` | Minimum time in seconds between plays. Must be between 0 and 5 seconds, inclusive. Invalid values reject registration. |

### UnitAuraUpdateInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isFullUpdate` | `bool` | default `False` |
| `removedAuraInstanceIDs` | `number[]?` |  |
| `addedAuras` | `AuraData[]?` |  |
| `updatedAuraInstanceIDs` | `number[]?` |  |

### UnitPrivateAuraAnchorInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `anchorID` | `number` |  |
| `unitToken` | `string` |  |
| `auraIndex` | `number` |  |
| `showCooldownFrame` | `bool` | default `False` |
| `showCooldownEdge` | `bool` | default `False` |
| `showCountdownNumbers` | `bool` | default `False` |
| `showDispelIcon` | `bool` | default `False` |
| `iconWidth` | `uiUnit?` |  |
| `iconHeight` | `uiUnit?` |  |
| `borderScale` | `uiUnit?` |  |
| `isContainer` | `bool?` |  |
| `parent` | `SimpleFrame` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `anchorID` | `number` |  |
| `unitToken` | `string` |  |
| `auraIndex` | `number` |  |
| `showCountdownFrame` | `bool` |  |
| `showCountdownNumbers` | `bool` |  |
| `iconWidth` | `uiUnit?` |  |
| `iconHeight` | `uiUnit?` |  |
| `borderScale` | `uiUnit?` |  |
| `isContainer` | `bool?` |  |
| `parent` | `SimpleFrame` |  |

### UnitPrivateAuraAppliedSoundInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `spellID` | `number` |  |
| `soundFileName` | `string?` |  |
| `soundFileID` | `number?` |  |
| `outputChannel` | `string?` |  |
