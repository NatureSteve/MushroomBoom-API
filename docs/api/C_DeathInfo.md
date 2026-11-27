# C_DeathInfo

- **Present in:** all flavors
- **Namespace:** `C_DeathInfo` (functions are called as `C_DeathInfo.Name(...)`)
- **Blizzard system name(s):** DeathInfo
- **Source file(s):** `DeathInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCorpseMapPosition](#c_deathinfogetcorpsemapposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDeathReleasePosition](#c_deathinfogetdeathreleaseposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGraveyardsForMap](#c_deathinfogetgraveyardsformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelfResurrectOptions](#c_deathinfogetselfresurrectoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseSelfResurrectOption](#c_deathinfouseselfresurrectoption) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_DeathInfo.GetCorpseMapPosition

**Versions:** all flavors `[FRETM]`

```lua
position = C_DeathInfo.GetCorpseMapPosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `position` | `vector2 (Vector2DMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetDeathReleasePosition

**Versions:** all flavors `[FRETM]`

```lua
position = C_DeathInfo.GetDeathReleasePosition(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `position` | `vector2 (Vector2DMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetGraveyardsForMap

**Versions:** all flavors `[FRETM]`

```lua
graveyards = C_DeathInfo.GetGraveyardsForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `graveyards` | [`GraveyardMapInfo[]`](#graveyardmapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathInfo.GetSelfResurrectOptions

**Versions:** all flavors `[FRETM]`

```lua
options = C_DeathInfo.GetSelfResurrectOptions()
```

| Return | Type | Notes |
|---|---|---|
| `options` | [`SelfResurrectOption[]`](#selfresurrectoption) |  |

Flags: `MayReturnNothing`

### C_DeathInfo.UseSelfResurrectOption

**Versions:** all flavors `[FRETM]`

```lua
C_DeathInfo.UseSelfResurrectOption(optionType, id)
```

| Argument | Type | Notes |
|---|---|---|
| `optionType` | [`SelfResurrectOptionType`](#selfresurrectoptiontype) |  |
| `id` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AREA_SPIRIT_HEALER_IN_RANGE](#area_spirit_healer_in_range) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AREA_SPIRIT_HEALER_OUT_OF_RANGE](#area_spirit_healer_out_of_range) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CEMETERY_PREFERENCE_UPDATED](#cemetery_preference_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_XP_LOSS](#confirm_xp_loss) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CORPSE_IN_INSTANCE](#corpse_in_instance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CORPSE_IN_RANGE](#corpse_in_range) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CORPSE_OUT_OF_RANGE](#corpse_out_of_range) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CORPSE_POSITION_UPDATE](#corpse_position_update) | · | · | ✓ | ✓ | ✓ |
| [PLAYER_ALIVE](#player_alive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_DEAD](#player_dead) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_SKINNED](#player_skinned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_UNGHOST](#player_unghost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REQUEST_CEMETERY_LIST_RESPONSE](#request_cemetery_list_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RESURRECT_REQUEST](#resurrect_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SELF_RES_SPELL_CHANGED](#self_res_spell_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AREA_SPIRIT_HEALER_IN_RANGE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AREA_SPIRIT_HEALER_OUT_OF_RANGE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CEMETERY_PREFERENCE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CONFIRM_XP_LOSS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CORPSE_IN_INSTANCE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CORPSE_IN_RANGE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CORPSE_OUT_OF_RANGE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CORPSE_POSITION_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_ALIVE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_DEAD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_SKINNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasFreeRepop` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_UNGHOST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### REQUEST_CEMETERY_LIST_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isGossipTriggered` | `bool` |  |

Flags: `SynchronousEvent`

### RESURRECT_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `inviter` | `cstring` |  |

Flags: `SynchronousEvent`

### SELF_RES_SPELL_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GraveyardMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `textureIndex` | `number` |  |
| `graveyardID` | `number` |  |
| `isGraveyardSelectable` | `bool` |  |

### SelfResurrectOption

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `optionType` | [`SelfResurrectOptionType`](#selfresurrectoptiontype) |  |
| `id` | `number` |  |
| `canUse` | `bool` |  |
| `isLimited` | `bool` |  |
| `priority` | `number` |  |

### SelfResurrectOptionType

Lua: `Enum.SelfResurrectOptionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Spell` | 0 |
| `Item` | 1 |
