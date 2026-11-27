# SimpleLineAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleLineAPI
- **Source file(s):** `SimpleLineAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearAllPoints](#objclearallpoints) | ✓ | ✓ | ✓ | ✓ |
| [GetEndPoint](#objgetendpoint) | ✓ | ✓ | ✓ | ✓ |
| [GetHitRectThickness](#objgethitrectthickness) | ✓ | ✓ | ✓ | ✓ |
| [GetStartPoint](#objgetstartpoint) | ✓ | ✓ | ✓ | ✓ |
| [GetThickness](#objgetthickness) | ✓ | ✓ | ✓ | ✓ |
| [SetEndPoint](#objsetendpoint) | ✓ | ✓ | ✓ | ✓ |
| [SetHitRectThickness](#objsethitrectthickness) | ✓ | ✓ | ✓ | ✓ |
| [SetStartPoint](#objsetstartpoint) | ✓ | ✓ | ✓ | ✓ |
| [SetThickness](#objsetthickness) | ✓ | ✓ | ✓ | ✓ |

### ClearAllPoints

**Versions:** all flavors `[RETM]`

```lua
obj:ClearAllPoints()
```

Flags: `IsProtectedFunction`

### GetEndPoint

**Versions:** all flavors `[RETM]`

```lua
relativePoint, relativeTo, offsetX, offsetY = obj:GetEndPoint()
```

| Return | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### GetHitRectThickness

**Versions:** all flavors `[RETM]`

```lua
thickness = obj:GetHitRectThickness()
```

| Return | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

### GetStartPoint

**Versions:** all flavors `[RETM]`

```lua
relativePoint, relativeTo, offsetX, offsetY = obj:GetStartPoint()
```

| Return | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### GetThickness

**Versions:** all flavors `[RETM]`

```lua
thickness = obj:GetThickness()
```

| Return | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

### SetEndPoint

**Versions:** all flavors `[RETM]`

```lua
obj:SetEndPoint(relativePoint, relativeTo, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` | default `0` |
| `offsetY` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHitRectThickness

**Versions:** all flavors `[RETM]`

```lua
obj:SetHitRectThickness(thickness)
```

| Argument | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStartPoint

**Versions:** all flavors `[RETM]`

```lua
obj:SetStartPoint(relativePoint, relativeTo, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `relativePoint` | `FramePoint` |  |
| `relativeTo` | `ScriptRegion` |  |
| `offsetX` | `uiUnit` | default `0` |
| `offsetY` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetThickness

**Versions:** all flavors `[RETM]`

```lua
obj:SetThickness(thickness)
```

| Argument | Type | Notes |
|---|---|---|
| `thickness` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
