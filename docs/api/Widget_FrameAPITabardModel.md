# FrameAPITabardModel

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPITabardModel
- **Source file(s):** `FrameAPITabardModelDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetLowerBackgroundFileName](#objgetlowerbackgroundfilename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLowerBorderFile](#objgetlowerborderfile) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLowerEmblemFile](#objgetloweremblemfile) | ✓ | ✓ | · | · | · |
| [GetLowerEmblemFileName](#objgetloweremblemfilename) | · | · | ✓ | ✓ | ✓ |
| [GetUpperBackgroundFileName](#objgetupperbackgroundfilename) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUpperBorderFile](#objgetupperborderfile) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUpperEmblemFile](#objgetupperemblemfile) | ✓ | ✓ | · | · | · |
| [GetUpperEmblemFileName](#objgetupperemblemfilename) | · | · | ✓ | ✓ | ✓ |

### GetLowerBackgroundFileName

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
file = obj:GetLowerBackgroundFileName()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

**Signature in Era, TBC, MoP:**

```lua
path = obj:GetLowerBackgroundFileName()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### GetLowerBorderFile

**Versions:** all flavors `[FRETM]`

```lua
file = obj:GetLowerBorderFile()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetLowerEmblemFile

**Versions:** Forever, Retail `[FR---]`

```lua
file = obj:GetLowerEmblemFile()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetLowerEmblemFileName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
path = obj:GetLowerEmblemFileName()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### GetUpperBackgroundFileName

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
file = obj:GetUpperBackgroundFileName()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

**Signature in Era, TBC, MoP:**

```lua
path = obj:GetUpperBackgroundFileName()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |

### GetUpperBorderFile

**Versions:** all flavors `[FRETM]`

```lua
file = obj:GetUpperBorderFile()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetUpperEmblemFile

**Versions:** Forever, Retail `[FR---]`

```lua
file = obj:GetUpperEmblemFile()
```

| Return | Type | Notes |
|---|---|---|
| `file` | `fileID` |  |

### GetUpperEmblemFileName

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
path = obj:GetUpperEmblemFileName()
```

| Return | Type | Notes |
|---|---|---|
| `path` | `string` |  |
