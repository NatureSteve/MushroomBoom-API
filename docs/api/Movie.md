# Movie

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Movie
- **Source file(s):** `MovieDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelPreloadingMovie](#cancelpreloadingmovie) | ✓ | ✓ | · | · | · |
| [GetMovieDownloadProgress](#getmoviedownloadprogress) | ✓ | ✓ | · | · | · |
| [IsMovieLocal](#ismovielocal) | ✓ | ✓ | · | · | · |
| [IsMoviePlayable](#ismovieplayable) | ✓ | ✓ | · | · | · |
| [IsMovieReadable](#ismoviereadable) | ✓ | ✓ | · | · | · |
| [PreloadMovie](#preloadmovie) | ✓ | ✓ | · | · | · |

### CancelPreloadingMovie

**Versions:** Forever, Retail `[FR---]`

```lua
CancelPreloadingMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMovieDownloadProgress

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
PreloadMovie(movieId)
```

| Argument | Type | Notes |
|---|---|---|
| `movieId` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
