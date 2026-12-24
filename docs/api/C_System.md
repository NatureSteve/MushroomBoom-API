# C_System

- **Present in:** all flavors
- **Namespace:** `C_System` (functions are called as `C_System.Name(...)`)
- **Blizzard system name(s):** SystemInfo
- **Source file(s):** `SystemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFrameStack](#c_systemgetframestack) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_System.GetFrameStack

**Versions:** all flavors `[FRETM]`

```lua
objects = C_System.GetFrameStack()
```

| Return | Type | Notes |
|---|---|---|
| `objects` | `ScriptRegion[]` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CAPTUREFRAMES_FAILED](#captureframes_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CAPTUREFRAMES_SUCCEEDED](#captureframes_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISABLE_TAXI_BENCHMARK](#disable_taxi_benchmark) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENABLE_TAXI_BENCHMARK](#enable_taxi_benchmark) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FIRST_FRAME_RENDERED](#first_frame_rendered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GENERIC_ERROR](#generic_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLOBAL_MOUSE_DOWN](#global_mouse_down) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLOBAL_MOUSE_UP](#global_mouse_up) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLOBAL_REGION_MOUSE_DOWN](#global_region_mouse_down) | ✓ | ✓ | · | · | · |
| [GLOBAL_REGION_MOUSE_UP](#global_region_mouse_up) | ✓ | ✓ | · | · | · |
| [INITIAL_HOTFIXES_APPLIED](#initial_hotfixes_applied) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOC_RESULT](#loc_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOGOUT_CANCEL](#logout_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_CAMPING](#player_camping) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_ENTERING_WORLD](#player_entering_world) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LEAVING_WORLD](#player_leaving_world) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LOGIN](#player_login) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LOGOUT](#player_logout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_QUITING](#player_quiting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SEARCH_DB_LOADED](#search_db_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHARD_TRANSFER](#shard_transfer) | ✓ | ✓ | · | · | · |
| [SHARD_TRANSFER_CANCELLED](#shard_transfer_cancelled) | ✓ | ✓ | · | · | · |
| [SHARD_TRANSFER_IMMINENT](#shard_transfer_imminent) | ✓ | ✓ | · | · | · |
| [STREAMING_ICON](#streaming_icon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SYSMSG](#sysmsg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TIME_PLAYED_MSG](#time_played_msg) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UI_ERROR_MESSAGE](#ui_error_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UI_ERROR_POPUP](#ui_error_popup) | ✓ | ✓ | · | · | · |
| [UI_INFO_MESSAGE](#ui_info_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [VARIABLES_LOADED](#variables_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WOW_MOUSE_NOT_FOUND](#wow_mouse_not_found) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CAPTUREFRAMES_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CAPTUREFRAMES_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DISABLE_TAXI_BENCHMARK

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ENABLE_TAXI_BENCHMARK

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### FIRST_FRAME_RENDERED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### GENERIC_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `errorMessage` | `cstring` |  |

Flags: `SynchronousEvent`

### GLOBAL_MOUSE_DOWN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |

Flags: `SynchronousEvent`

### GLOBAL_MOUSE_UP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `button` | `cstring` |  |

Flags: `SynchronousEvent`

### GLOBAL_REGION_MOUSE_DOWN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `button` | `cstring` |  |

Flags: `SynchronousEvent`

### GLOBAL_REGION_MOUSE_UP

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `region` | `ScriptRegion` |  |
| `button` | `cstring` |  |

Flags: `SynchronousEvent`

### INITIAL_HOTFIXES_APPLIED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LOC_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SynchronousEvent`

### LOGOUT_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_CAMPING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_ENTERING_WORLD

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isInitialLogin` | `bool` |  |
| `isReloadingUi` | `bool` |  |

Flags: `SynchronousEvent`

### PLAYER_LEAVING_WORLD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_LOGIN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_LOGOUT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_QUITING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SEARCH_DB_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SHARD_TRANSFER

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SHARD_TRANSFER_CANCELLED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SHARD_TRANSFER_IMMINENT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### STREAMING_ICON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `streamingStatus` | `number` |  |

Flags: `SynchronousEvent`

### SYSMSG

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `string` | `cstring` |  |
| `r` | `number` |  |
| `g` | `number` |  |
| `b` | `number` |  |

Flags: `SynchronousEvent`

### TIME_PLAYED_MSG

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `totalTimePlayed` | `number` |  |
| `timePlayedThisLevel` | `number` |  |

Flags: `SynchronousEvent`

### UI_ERROR_MESSAGE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `cstring` |  |

Flags: `SynchronousEvent`

### UI_ERROR_POPUP

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent`

### UI_INFO_MESSAGE

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `string` |  |

Flags: `UniqueEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `errorType` | `luaIndex` |  |
| `message` | `cstring` |  |

Flags: `SynchronousEvent`

### VARIABLES_LOADED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WOW_MOUSE_NOT_FOUND

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
