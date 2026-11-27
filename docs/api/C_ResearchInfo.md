# C_ResearchInfo

- **Present in:** all flavors
- **Namespace:** `C_ResearchInfo` (functions are called as `C_ResearchInfo.Name(...)`)
- **Blizzard system name(s):** ResearchInfo
- **Source file(s):** `ResearchInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetDigSitesForMap](#c_researchinfogetdigsitesformap) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ResearchInfo.GetDigSitesForMap

**Versions:** all flavors `[FRETM]`

```lua
digSites = C_ResearchInfo.GetDigSitesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `digSites` | [`DigSiteMapInfo[]`](#digsitemapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ARCHAEOLOGY_CLOSED](#archaeology_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARCHAEOLOGY_FIND_COMPLETE](#archaeology_find_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARCHAEOLOGY_SURVEY_CAST](#archaeology_survey_cast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARCHAEOLOGY_TOGGLE](#archaeology_toggle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ARTIFACT_DIGSITE_COMPLETE](#artifact_digsite_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RESEARCH_ARTIFACT_COMPLETE](#research_artifact_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RESEARCH_ARTIFACT_DIG_SITE_UPDATED](#research_artifact_dig_site_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RESEARCH_ARTIFACT_UPDATE](#research_artifact_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ARCHAEOLOGY_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARCHAEOLOGY_FIND_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `numFindsCompleted` | `number` |  |
| `totalFinds` | `number` |  |
| `researchBranchID` | `number` |  |

Flags: `SynchronousEvent`

### ARCHAEOLOGY_SURVEY_CAST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `numFindsCompleted` | `number` |  |
| `totalFinds` | `number` |  |
| `researchBranchID` | `number` |  |
| `successfulFind` | `number` |  |

Flags: `SynchronousEvent`

### ARCHAEOLOGY_TOGGLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ARTIFACT_DIGSITE_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `researchBranchID` | `number` |  |

Flags: `SynchronousEvent`

### RESEARCH_ARTIFACT_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### RESEARCH_ARTIFACT_DIG_SITE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### RESEARCH_ARTIFACT_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### DigSiteMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `researchSiteID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `poiBlobID` | `number` |  |
| `textureIndex` | `number` |  |
