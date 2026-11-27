# C_CurveUtil

- **Present in:** all flavors
- **Namespace:** `C_CurveUtil` (functions are called as `C_CurveUtil.Name(...)`)
- **Blizzard system name(s):** CurveUtil
- **Source file(s):** `CurveUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateColorCurve](#c_curveutilcreatecolorcurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateCurve](#c_curveutilcreatecurve) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateColorFromBoolean](#c_curveutilevaluatecolorfromboolean) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateColorValueFromBoolean](#c_curveutilevaluatecolorvaluefromboolean) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EvaluateGameCurve](#c_curveutilevaluategamecurve) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_CurveUtil.CreateColorCurve

**Versions:** all flavors `[FRETM]`

```lua
curve = C_CurveUtil.CreateColorCurve()
```

> Returns a new color curve object with no assigned points.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaColorCurveObject` |  |

### C_CurveUtil.CreateCurve

**Versions:** all flavors `[FRETM]`

```lua
curve = C_CurveUtil.CreateCurve()
```

> Returns a new curve object with no assigned points.

| Return | Type | Notes |
|---|---|---|
| `curve` | `LuaCurveObject` |  |

### C_CurveUtil.EvaluateColorFromBoolean

**Versions:** all flavors `[FRETM]`

```lua
value = C_CurveUtil.EvaluateColorFromBoolean(boolean, valueIfTrue, valueIfFalse)
```

> Evaluates a potentially-secret boolean value and returns a color.

| Argument | Type | Notes |
|---|---|---|
| `boolean` | `bool` |  |
| `valueIfTrue` | `colorRGBA (ColorMixin)` |  |
| `valueIfFalse` | `colorRGBA (ColorMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_CurveUtil.EvaluateColorValueFromBoolean

**Versions:** all flavors `[FRETM]`

```lua
value = C_CurveUtil.EvaluateColorValueFromBoolean(boolean, valueIfTrue, valueIfFalse)
```

> Evaluates a potentially-secret boolean value and returns a single color component (eg. alpha).

| Argument | Type | Notes |
|---|---|---|
| `boolean` | `bool` |  |
| `valueIfTrue` | `SingleColorValue` |  |
| `valueIfFalse` | `SingleColorValue` |  |

| Return | Type | Notes |
|---|---|---|
| `value` | `SingleColorValue` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_CurveUtil.EvaluateGameCurve

**Versions:** all flavors `[FRETM]`

```lua
y = C_CurveUtil.EvaluateGameCurve(curveID, x)
```

| Argument | Type | Notes |
|---|---|---|
| `curveID` | `number` |  |
| `x` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `y` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
