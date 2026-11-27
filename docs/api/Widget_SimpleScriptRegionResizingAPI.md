# SimpleScriptRegionResizingAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleScriptRegionResizingAPI
- **Source file(s):** `SimpleScriptRegionResizingAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AdjustPointsOffset](#objadjustpointsoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAllPoints](#objclearallpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPoint](#objclearpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPointsOffset](#objclearpointsoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumPoints](#objgetnumpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPoint](#objgetpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPointByName](#objgetpointbyname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllPoints](#objsetallpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHeight](#objsetheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPoint](#objsetpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPointsOffset](#objsetpointsoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSize](#objsetsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetWidth](#objsetwidth) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AdjustPointsOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:AdjustPointsOffset(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### ClearAllPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearAllPoints()
```

> Clears all points and immediately invalidates the rect. (Prior to 11.2.0, this would only invalidate rect immediately for AnchoringRestricted regions.)

Flags: `IsProtectedFunction`

### ClearPoint

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearPoint(point)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### ClearPointsOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearPointsOffset()
```

Flags: `IsProtectedFunction`

### GetNumPoints

**Versions:** all flavors `[FRETM]`

```lua
numPoints = obj:GetNumPoints()
```

| Return | Type | Notes |
|---|---|---|
| `numPoints` | `number` |  |

### GetPoint

**Versions:** all flavors `[FRETM]`

```lua
point, relativeTo, relativePoint, offsetX, offsetY = obj:GetPoint(anchorIndex, resolveCollapsed)
```

| Argument | Type | Notes |
|---|---|---|
| `anchorIndex` | `luaIndex` | default `0` |
| `resolveCollapsed` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetPointByName

**Versions:** all flavors `[FRETM]`

```lua
point, relativeTo, relativePoint, offsetX, offsetY = obj:GetPointByName(point, resolveCollapsed)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `resolveCollapsed` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `MayReturnNothing`, `SecretWhenAnchoringSecret`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### SetAllPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAllPoints(relativeTo, doResize)
```

| Argument | Type | Notes |
|---|---|---|
| `relativeTo` | `ScriptRegion` |  |
| `doResize` | `bool` | default `True` |

Flags: `IsProtectedFunction`, `CheckAllowInheritForbiddenLayoutAspects`, `SecretArguments=AllowedWhenUntainted`

### SetHeight

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetPoint

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPoint(point, relativeTo, relativePoint, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `CheckAllowInheritForbiddenLayoutAspects`, `SecretArguments=AllowedWhenUntainted`

### SetPointsOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPointsOffset(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetSize

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSize(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### SetWidth

**Versions:** all flavors `[FRETM]`

```lua
obj:SetWidth(width)
```

| Argument | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`
