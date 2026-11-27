# Title

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Title
- **Source file(s):** `TitleDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCurrentTitle](#getcurrenttitle) | ✓ | ✓ | ✓ | ✓ |
| [GetNumTitles](#getnumtitles) | ✓ | ✓ | ✓ | ✓ |
| [GetTitleName](#gettitlename) | ✓ | ✓ | ✓ | ✓ |
| [IsTitleKnown](#istitleknown) | ✓ | ✓ | ✓ | ✓ |
| [SetCurrentTitle](#setcurrenttitle) | ✓ | ✓ | ✓ | ✓ |

### GetCurrentTitle

**Versions:** all flavors `[RETM]`

```lua
result = GetCurrentTitle()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetNumTitles

**Versions:** all flavors `[RETM]`

```lua
result = GetNumTitles()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetTitleName

**Versions:** all flavors `[RETM]`

```lua
titleString, playerTitle = GetTitleName(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `titleString` | `string` |  |
| `playerTitle` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsTitleKnown

**Versions:** all flavors `[RETM]`

```lua
result = IsTitleKnown(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCurrentTitle

**Versions:** all flavors `[RETM]`

```lua
SetCurrentTitle(titleMaskID)
```

| Argument | Type | Notes |
|---|---|---|
| `titleMaskID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
