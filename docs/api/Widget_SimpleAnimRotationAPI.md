# SimpleAnimRotationAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimRotationAPI
- **Source file(s):** `SimpleAnimRotationAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetDegrees](#objgetdegrees) | ✓ | ✓ | ✓ | ✓ |
| [GetOrigin](#objgetorigin) | ✓ | ✓ | ✓ | ✓ |
| [GetRadians](#objgetradians) | ✓ | ✓ | ✓ | ✓ |
| [SetDegrees](#objsetdegrees) | ✓ | ✓ | ✓ | ✓ |
| [SetOrigin](#objsetorigin) | ✓ | ✓ | ✓ | ✓ |
| [SetRadians](#objsetradians) | ✓ | ✓ | ✓ | ✓ |

### GetDegrees

**Versions:** all flavors `[RETM]`

```lua
angle = obj:GetDegrees()
```

| Return | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### GetOrigin

**Versions:** all flavors `[RETM]`

```lua
point, originX, originY = obj:GetOrigin()
```

| Return | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

### GetRadians

**Versions:** all flavors `[RETM]`

```lua
angle = obj:GetRadians()
```

| Return | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

### SetDegrees

**Versions:** all flavors `[RETM]`

```lua
obj:SetDegrees(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetOrigin

**Versions:** all flavors `[RETM]`

```lua
obj:SetOrigin(point, originX, originY)
```

| Argument | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `originX` | `number` |  |
| `originY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRadians

**Versions:** all flavors `[RETM]`

```lua
obj:SetRadians(angle)
```

| Argument | Type | Notes |
|---|---|---|
| `angle` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
