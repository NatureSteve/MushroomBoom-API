# PlayerInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerInfoShared
- **Source file(s):** `PlayerInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CharacterAlternateFormData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `name` | `cstring` |  |
| `fileName` | `cstring` |  |
| `createScreenIconAtlas` | `textureAtlas` |  |

### PlayerInfoCharacterData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `fileName` | `cstring` |  |
| `alternateFormRaceData` | [`CharacterAlternateFormData?`](#characteralternateformdata) |  |
| `createScreenIconAtlas` | `textureAtlas` |  |
| `sex` | [`UnitSex`](UnitSexConstants.md#unitsex) |  |
