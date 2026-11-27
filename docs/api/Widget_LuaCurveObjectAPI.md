# LuaCurveObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaCurveObjectAPI
- **Source file(s):** `LuaCurveObjectAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddPoint](#objaddpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearPoints](#objclearpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Copy](#objcopy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Evaluate](#objevaluate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPoint](#objgetpoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPointCount](#objgetpointcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPoints](#objgetpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemovePoint](#objremovepoint) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPoints](#objsetpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetToDefaults](#objsettodefaults) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddPoint

**Versions:** all flavors `[FRETM]`

```lua
obj:AddPoint(pointX, pointY)
```

> Adds a single point to the curve.

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ClearPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearPoints()
```

> Removes all points from the curve. Evaluating an empty curve always yields a zero value.

### Copy

**Versions:** all flavors `[FRETM]`

```lua
curve = obj:Copy()
```

> Returns a new copy of this curve.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

Flags: `ReturnsNeverSecret`

### Evaluate

**Versions:** all flavors `[FRETM]`

```lua
y = obj:Evaluate(x)
```

> Returns a calculated 'y' value from the configured curve points.

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `y` | `number` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetPoint

**Versions:** all flavors `[FRETM]`

```lua
point = obj:GetPoint(index)
```

> Returns the vector for an individual point index on the curve.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `point` | `vector2 (Vector2DMixin)?` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetPointCount

**Versions:** all flavors `[FRETM]`

```lua
count = obj:GetPointCount()
```

> Returns the total number of points on the curve.

| Return | Type | Notes |
|---|---|---|
| `count` | `size` |  |

### GetPoints

**Versions:** all flavors `[FRETM]`

```lua
point = obj:GetPoints()
```

> Returns the vectors for all points on the curve.

| Return | Type | Notes |
|---|---|---|
| `point` | `vector2[]` |  |

### RemovePoint

**Versions:** all flavors `[FRETM]`

```lua
obj:RemovePoint(index)
```

> Removes a single point from the curve. Raises an error if the supplied point index is out of range.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPoints(point)
```

> Replaces all points on the curve.

| Argument | Type | Notes |
|---|---|---|
| `point` | `vector2[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToDefaults

**Versions:** all flavors `[FRETM]`

```lua
obj:SetToDefaults()
```

> Resets all state on the curve, and clears the secret values flag.
