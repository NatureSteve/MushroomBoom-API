# math

- **Present in:** Forever, Retail
- **Namespace:** `math` (functions are called as `math.Name(...)`)
- **Blizzard system name(s):** LuaMathExtensions
- **Source file(s):** `LuaMathExtensionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [clamp](#mathclamp) | ✓ | ✓ | · | · | · |
| [isfinite](#mathisfinite) | ✓ | ✓ | · | · | · |
| [isinf](#mathisinf) | ✓ | ✓ | · | · | · |
| [isnan](#mathisnan) | ✓ | ✓ | · | · | · |
| [lerp](#mathlerp) | ✓ | ✓ | · | · | · |
| [normalize](#mathnormalize) | ✓ | ✓ | · | · | · |
| [remap](#mathremap) | ✓ | ✓ | · | · | · |
| [round](#mathround) | ✓ | ✓ | · | · | · |
| [saturate](#mathsaturate) | ✓ | ✓ | · | · | · |
| [sign](#mathsign) | ✓ | ✓ | · | · | · |
| [wrap](#mathwrap) | ✓ | ✓ | · | · | · |

### math.clamp

**Versions:** Forever, Retail `[FR---]`

```lua
clampedValue = math.clamp(value, minimum, maximum)
```

> Clamps a value to the inclusive range defined by the minimum and maximum values.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to clamp. |
| `minimum` | `number` | The inclusive lower bound. |
| `maximum` | `number` | The inclusive upper bound. |

| Return | Type | Notes |
|---|---|---|
| `clampedValue` | `number` | The clamped value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.isfinite

**Versions:** Forever, Retail `[FR---]`

```lua
finite = math.isfinite(value)
```

> Returns whether a value is finite.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Return | Type | Notes |
|---|---|---|
| `finite` | `bool` | True if the value is neither infinite nor NaN; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.isinf

**Versions:** Forever, Retail `[FR---]`

```lua
infinite = math.isinf(value)
```

> Returns whether a value is positive or negative infinity.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Return | Type | Notes |
|---|---|---|
| `infinite` | `bool` | True if the value is positive or negative infinity; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.isnan

**Versions:** Forever, Retail `[FR---]`

```lua
nan = math.isnan(value)
```

> Returns whether a value is NaN.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to inspect. |

| Return | Type | Notes |
|---|---|---|
| `nan` | `bool` | True if the value is NaN; otherwise false. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.lerp

**Versions:** Forever, Retail `[FR---]`

```lua
interpolatedValue = math.lerp(startValue, endValue, amount)
```

> Linearly interpolates between two values.

| Argument | Type | Notes |
|---|---|---|
| `startValue` | `number` | The value returned when the interpolation amount is 0. |
| `endValue` | `number` | The value returned when the interpolation amount is 1. |
| `amount` | `number` | The interpolation amount. Values outside [0, 1] extrapolate beyond the two values. |

| Return | Type | Notes |
|---|---|---|
| `interpolatedValue` | `number` | The interpolated value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.normalize

**Versions:** Forever, Retail `[FR---]`

```lua
normalizedValue = math.normalize(value, minimum, maximum)
```

> Returns the relative position of a value within a range, where the minimum maps to 0 and the maximum maps to 1.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to normalize. |
| `minimum` | `number` | The value that maps to 0. |
| `maximum` | `number` | The value that maps to 1. |

| Return | Type | Notes |
|---|---|---|
| `normalizedValue` | `number` | The normalized value. Values outside the input range produce results outside [0, 1]. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.remap

**Versions:** Forever, Retail `[FR---]`

```lua
remappedValue = math.remap(value, sourceMinimum, sourceMaximum, destinationMinimum, destinationMaximum)
```

> Maps a value from one range to the corresponding position in another range.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to map. |
| `sourceMinimum` | `number` | The lower endpoint of the source range. |
| `sourceMaximum` | `number` | The upper endpoint of the source range. |
| `destinationMinimum` | `number` | The lower endpoint of the destination range. |
| `destinationMaximum` | `number` | The upper endpoint of the destination range. |

| Return | Type | Notes |
|---|---|---|
| `remappedValue` | `number` | The mapped value. Values outside the source range are extrapolated beyond the destination range. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.round

**Versions:** Forever, Retail `[FR---]`

```lua
roundedValue = math.round(value, decimalPlaces)
```

> Rounds a value to the specified number of decimal places, with halfway values rounded away from zero.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to round. |
| `decimalPlaces` | `number` | default `0`; The number of decimal places to preserve. Negative values round to positions left of the decimal point. |

| Return | Type | Notes |
|---|---|---|
| `roundedValue` | `number` | The rounded value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.saturate

**Versions:** Forever, Retail `[FR---]`

```lua
saturatedValue = math.saturate(value)
```

> Clamps a value to the inclusive range [0, 1].

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to clamp. |

| Return | Type | Notes |
|---|---|---|
| `saturatedValue` | `number` | The value clamped to the inclusive range [0, 1]. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.sign

**Versions:** Forever, Retail `[FR---]`

```lua
sign = math.sign(value)
```

> Returns -1 for negative values, 0 for zero, and 1 for positive values.

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value whose sign will be returned. |

| Return | Type | Notes |
|---|---|---|
| `sign` | `number` | The sign of the value. |

Flags: `SecretArguments=AllowedWhenUntainted`

### math.wrap

**Versions:** Forever, Retail `[FR---]`

```lua
wrapped = math.wrap(value, minimum, maximum)
```

> Wraps a value into the half-open range [minimum, maximum).

| Argument | Type | Notes |
|---|---|---|
| `value` | `number` | The value to wrap. |
| `minimum` | `number` | The inclusive lower bound of the range. |
| `maximum` | `number` | The exclusive upper bound of the range. |

| Return | Type | Notes |
|---|---|---|
| `wrapped` | `number` | The wrapped value, greater than or equal to minimum and less than maximum. If minimum equals maximum, returns minimum. |

Flags: `SecretArguments=AllowedWhenUntainted`
