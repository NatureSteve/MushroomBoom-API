# SimpleAnimPathAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimPathAPI
- **Source file(s):** `SimpleAnimPathAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateControlPoint](#objcreatecontrolpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetControlPoints](#objgetcontrolpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurveType](#objgetcurvetype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxControlPointOrder](#objgetmaxcontrolpointorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCurveType](#objsetcurvetype) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CreateControlPoint

**Versions:** all flavors `[FRETM]`

```lua
point = obj:CreateControlPoint(name?, templateName?, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |
| `templateName` | `cstring?` |  |
| `order` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `point` | `SimpleControlPoint` |  |

Flags: `SecretArguments=NotAllowed`

### GetControlPoints

**Versions:** all flavors `[FRETM]`

```lua
points, ... = obj:GetControlPoints()
```

| Return | Type | Notes |
|---|---|---|
| `points` | `SimpleControlPoint` | stride 1 |

### GetCurveType

**Versions:** all flavors `[FRETM]`

```lua
curveType = obj:GetCurveType()
```

| Return | Type | Notes |
|---|---|---|
| `curveType` | `CurveType` |  |

### GetMaxControlPointOrder

**Versions:** all flavors `[FRETM]`

```lua
maxOrder = obj:GetMaxControlPointOrder()
```

| Return | Type | Notes |
|---|---|---|
| `maxOrder` | `number` |  |

### SetCurveType

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCurveType(curveType)
```

| Argument | Type | Notes |
|---|---|---|
| `curveType` | `CurveType` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
