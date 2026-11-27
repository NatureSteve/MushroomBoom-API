# Movie

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Movie
- **Source file(s):** `MovieDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CancelPreloadingMovie](#cancelpreloadingmovie) | ✓ | · | · | · |
| [GetMovieDownloadProgress](#getmoviedownloadprogress) | ✓ | · | · | · |
| [IsMovieLocal](#ismovielocal) | ✓ | · | · | · |
| [IsMoviePlayable](#ismovieplayable) | ✓ | · | · | · |
| [IsMovieReadable](#ismoviereadable) | ✓ | · | · | · |
| [PreloadMovie](#preloadmovie) | ✓ | · | · | · |

### CancelPreloadingMovie

**Versions:** Retail `[R---]`

```lua
CancelPreloadingMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMovieDownloadProgress

**Versions:** Retail `[R---]`

```lua
inProgress, downloaded, total = GetMovieDownloadProgress(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `inProgress` | `bool` |  |
| `downloaded` | `BigUInteger` |  |
| `total` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsMovieLocal

**Versions:** Retail `[R---]`

```lua
isLocal = IsMovieLocal(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocal` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsMoviePlayable

**Versions:** Retail `[R---]`

```lua
isPlayable = IsMoviePlayable(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPlayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsMovieReadable

**Versions:** Retail `[R---]`

```lua
readable = IsMovieReadable(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `readable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### PreloadMovie

**Versions:** Retail `[R---]`

```lua
PreloadMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
