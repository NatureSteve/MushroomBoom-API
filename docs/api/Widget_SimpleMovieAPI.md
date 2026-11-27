# SimpleMovieAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleMovieAPI
- **Source file(s):** `SimpleMovieAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EnableSubtitles](#objenablesubtitles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartMovie](#objstartmovie) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartMovieByName](#objstartmoviebyname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopMovie](#objstopmovie) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EnableSubtitles

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableSubtitles(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### StartMovie

**Versions:** all flavors `[FRETM]`

```lua
success, returnCode = obj:StartMovie(movieID, looping)
```

| Argument | Type | Notes |
|---|---|---|
| `movieID` | `number` |  |
| `looping` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returnCode` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### StartMovieByName

**Versions:** all flavors `[FRETM]`

```lua
success, returnCode = obj:StartMovieByName(movieName, looping, resolution)
```

| Argument | Type | Notes |
|---|---|---|
| `movieName` | `cstring` |  |
| `looping` | `bool` | default `False` |
| `resolution` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `returnCode` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### StopMovie

**Versions:** all flavors `[FRETM]`

```lua
obj:StopMovie()
```
