# GuildInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GuildInfoShared
- **Source file(s):** `GuildInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### GuildTabardInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `backgroundColor` | `colorRGB (ColorMixin)` |  |
| `borderColor` | `colorRGB (ColorMixin)` |  |
| `emblemColor` | `colorRGB (ColorMixin)` |  |
| `emblemFileID` | `number` |  |
| `emblemStyle` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `backgroundColor` | `colorRGB (ColorMixin)` |  |
| `borderColor` | `colorRGB (ColorMixin)` |  |
| `emblemColor` | `colorRGB (ColorMixin)` |  |
| `emblemFilename` | `cstring` |  |
| `emblemFileID` | `number` |  |
| `emblemStyle` | `number` |  |
