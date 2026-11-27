# FrameAPIBlob

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIBlob
- **Source file(s):** `FrameAPIBlobDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DrawAll](#objdrawall) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DrawBlob](#objdrawblob) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DrawNone](#objdrawnone) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableMerging](#objenablemerging) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnableSmoothing](#objenablesmoothing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapID](#objgetmapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBorderAlpha](#objsetborderalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBorderScalar](#objsetborderscalar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBorderTexture](#objsetbordertexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFillAlpha](#objsetfillalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFillTexture](#objsetfilltexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMapID](#objsetmapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMergeThreshold](#objsetmergethreshold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNumSplinePoints](#objsetnumsplinepoints) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DrawAll

**Versions:** all flavors `[FRETM]`

```lua
obj:DrawAll()
```

### DrawBlob

**Versions:** all flavors `[FRETM]`

```lua
obj:DrawBlob(questID, draw)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `draw` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### DrawNone

**Versions:** all flavors `[FRETM]`

```lua
obj:DrawNone()
```

### EnableMerging

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableMerging(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### EnableSmoothing

**Versions:** all flavors `[FRETM]`

```lua
obj:EnableSmoothing(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMapID

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = obj:GetMapID()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### SetBorderAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBorderAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBorderScalar

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBorderScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBorderTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBorderTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFillAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFillAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFillTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFillTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMapID

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMergeThreshold

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMergeThreshold(threshold)
```

| Argument | Type | Notes |
|---|---|---|
| `threshold` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNumSplinePoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNumSplinePoints(numSplinePoints)
```

| Argument | Type | Notes |
|---|---|---|
| `numSplinePoints` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
