# SimpleAnimScaleAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimScaleAPI
- **Source file(s):** `SimpleAnimScaleAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetOrigin](#objgetorigin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScale](#objgetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScaleFrom](#objgetscalefrom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScaleTo](#objgetscaleto) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOrigin](#objsetorigin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScale](#objsetscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScaleFrom](#objsetscalefrom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScaleTo](#objsetscaleto) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetOrigin

**Versions:** all flavors `[FRETM]`

```lua
point, originX, originY = obj:GetOrigin()
```

| Return | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

### GetScale

**Versions:** all flavors `[FRETM]`

```lua
scaleX, scaleY = obj:GetScale()
```

| Return | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### GetScaleFrom

**Versions:** all flavors `[FRETM]`

```lua
scaleX, scaleY = obj:GetScaleFrom()
```

| Return | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### GetScaleTo

**Versions:** all flavors `[FRETM]`

```lua
scaleX, scaleY = obj:GetScaleTo()
```

| Return | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

### SetOrigin

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOrigin(point, originX, originY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScale(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScaleFrom

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScaleFrom(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScaleTo

**Versions:** all flavors `[FRETM]`

```lua
obj:SetScaleTo(scaleX, scaleY)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleX` | `number` |  |
| `scaleY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
