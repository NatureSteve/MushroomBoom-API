# Cinematic

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Cinematic
- **Source file(s):** `CinematicDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CinematicFinished](#cinematicfinished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CinematicStarted](#cinematicstarted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentCinematicSummary](#getcurrentcinematicsummary) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InCinematic](#incinematic) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MouseOverrideCinematicDisable](#mouseoverridecinematicdisable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpeningCinematic](#openingcinematic) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopCinematic](#stopcinematic) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CinematicFinished

**Versions:** all flavors `[FRETM]`

```lua
CinematicFinished(movieType, userCanceled, didError)
```

| Argument | Type | Notes |
|---|---|---|
| `movieType` | [`CinematicType`](CinematicConstants.md#cinematictype) |  |
| `userCanceled` | `bool` | default `False` |
| `didError` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### CinematicStarted

**Versions:** all flavors `[FRETM]`

```lua
CinematicStarted(movieType, movieID, canCancel)
```

| Argument | Type | Notes |
|---|---|---|
| `movieType` | [`CinematicType`](CinematicConstants.md#cinematictype) |  |
| `movieID` | `number` |  |
| `canCancel` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCurrentCinematicSummary

**Versions:** all flavors `[FRETM]`

```lua
summary = GetCurrentCinematicSummary()
```

| Return | Type | Notes |
|---|---|---|
| `summary` | `cstring` |  |

### InCinematic

**Versions:** all flavors `[FRETM]`

```lua
inCinematic = InCinematic()
```

| Return | Type | Notes |
|---|---|---|
| `inCinematic` | `bool` |  |

### MouseOverrideCinematicDisable

**Versions:** all flavors `[FRETM]`

```lua
MouseOverrideCinematicDisable(doOverride)
```

| Argument | Type | Notes |
|---|---|---|
| `doOverride` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### OpeningCinematic

**Versions:** all flavors `[FRETM]`

```lua
OpeningCinematic()
```

### StopCinematic

**Versions:** all flavors `[FRETM]`

```lua
StopCinematic()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CINEMATIC_START](#cinematic_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CINEMATIC_STOP](#cinematic_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HIDE_SUBTITLE](#hide_subtitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAY_MOVIE](#play_movie) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_SUBTITLE](#show_subtitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [STOP_MOVIE](#stop_movie) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CINEMATIC_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `canBeCancelled` | `bool` |  |
| `forcedAspectRatio` | [`CameraModeAspectRatio`](CameraConstants.md#cameramodeaspectratio) |  |

Flags: `SynchronousEvent`

### CINEMATIC_STOP

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HIDE_SUBTITLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAY_MOVIE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `movieID` | `number` |  |

Flags: `SynchronousEvent`

### SHOW_SUBTITLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `subtitle` | `cstring` |  |
| `sender` | `cstring?` |  |

Flags: `SynchronousEvent`

### STOP_MOVIE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
