# SimpleAnimFlipBookAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimFlipBookAPI
- **Source file(s):** `SimpleAnimFlipBookAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFlipBookColumns](#objgetflipbookcolumns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFlipBookFrameHeight](#objgetflipbookframeheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFlipBookFrameWidth](#objgetflipbookframewidth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFlipBookFrames](#objgetflipbookframes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFlipBookRows](#objgetflipbookrows) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlipBookColumns](#objsetflipbookcolumns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlipBookFrameHeight](#objsetflipbookframeheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlipBookFrameWidth](#objsetflipbookframewidth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlipBookFrames](#objsetflipbookframes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFlipBookRows](#objsetflipbookrows) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetFlipBookColumns

**Versions:** all flavors `[FRETM]`

```lua
columns = obj:GetFlipBookColumns()
```

| Return | Type | Notes |
|---|---|---|
| `columns` | `number` |  |

### GetFlipBookFrameHeight

**Versions:** all flavors `[FRETM]`

```lua
height = obj:GetFlipBookFrameHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### GetFlipBookFrameWidth

**Versions:** all flavors `[FRETM]`

```lua
width = obj:GetFlipBookFrameWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `number` |  |

### GetFlipBookFrames

**Versions:** all flavors `[FRETM]`

```lua
frames = obj:GetFlipBookFrames()
```

| Return | Type | Notes |
|---|---|---|
| `frames` | `number` |  |

### GetFlipBookRows

**Versions:** all flavors `[FRETM]`

```lua
rows = obj:GetFlipBookRows()
```

| Return | Type | Notes |
|---|---|---|
| `rows` | `number` |  |

### SetFlipBookColumns

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlipBookColumns(columns)
```

| Argument | Type | Notes |
|---|---|---|
| `columns` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFlipBookFrameHeight

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlipBookFrameHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFlipBookFrameWidth

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlipBookFrameWidth(width)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFlipBookFrames

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlipBookFrames(frames)
```

| Argument | Type | Notes |
|---|---|---|
| `frames` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFlipBookRows

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFlipBookRows(rows)
```

| Argument | Type | Notes |
|---|---|---|
| `rows` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
