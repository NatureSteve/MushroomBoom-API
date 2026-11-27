# MapConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** MapConstants
- **Source file(s):** `MapConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### MapCanvasPosition

Lua: `Enum.MapCanvasPosition`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `BottomLeft` | 1 |
| `BottomRight` | 2 |
| `TopLeft` | 3 |
| `TopRight` | 4 |

### MapobjEventTypes

Lua: `Enum.MapobjEventTypes`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `PlayAnim` | 0 |
| `SetAnimSpeed` | 1 |

### UIMapFlag

Lua: `Enum.UIMapFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NoHighlight` | 1 |
| `ShowOverlays` | 2 |
| `ShowTaxiNodes` | 4 |
| `GarrisonMap` | 8 |
| `FallbackToParentMap` | 16 |
| `NoHighlightTexture` | 32 |
| `ShowTaskObjectives` | 64 |
| `NoWorldPositions` | 128 |
| `HideArchaeologyDigs` | 256 |
| `DoNotTranslateBranches` | 512 |
| `HideIcons` | 1024 |
| `HideVignettes` | 2048 |
| `ForceAllOverlayExplored` | 4096 |
| `FlightMapShowZoomOut` | 8192 |
| `FlightMapAutoZoom` | 16384 |
| `ForceOnNavbar` | 32768 |
| `AlwaysAllowUserWaypoints` | 65536 |
| `AlwaysAllowTaxiPathing` | 131072 |
| `ForceAllowMapLinks` | 262144 |
| `DoNotShowOnNavbar` | 524288 |
| `IsCityMap` | 1048576 |
| `IgnoreInTranslationsToParent` | 2097152 |

### UIMapGroupFlag

Lua: `Enum.UIMapGroupFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ShowIconsAcrossFloors` | 1 |

### UIMapSystem

Lua: `Enum.UIMapSystem`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `World` | 0 |
| `Taxi` | 1 |
| `Adventure` | 2 |
| `Minimap` | 3 |

### UIMapType

Lua: `Enum.UIMapType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Cosmic` | 0 |
| `World` | 1 |
| `Continent` | 2 |
| `Zone` | 3 |
| `Dungeon` | 4 |
| `Micro` | 5 |
| `Orphan` | 6 |
