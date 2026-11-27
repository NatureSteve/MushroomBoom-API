# C_ColorOverrides

- **Present in:** all flavors
- **Namespace:** `C_ColorOverrides` (functions are called as `C_ColorOverrides.Name(...)`)
- **Blizzard system name(s):** ColorOverrides
- **Source file(s):** `ColorOverridesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearColorOverrides](#c_coloroverridesclearcoloroverrides) | ✓ | ✓ | · | · | · |
| [GetColorForQuality](#c_coloroverridesgetcolorforquality) | ✓ | ✓ | · | · | · |
| [GetColorOverrideInfo](#c_coloroverridesgetcoloroverrideinfo) | ✓ | ✓ | · | · | · |
| [GetDefaultColorForQuality](#c_coloroverridesgetdefaultcolorforquality) | ✓ | ✓ | · | · | · |
| [RemoveColorOverride](#c_coloroverridesremovecoloroverride) | ✓ | ✓ | · | · | · |
| [SetColorOverride](#c_coloroverridessetcoloroverride) | ✓ | ✓ | · | · | · |

### C_ColorOverrides.ClearColorOverrides

**Versions:** Forever, Retail `[FR---]`

```lua
C_ColorOverrides.ClearColorOverrides()
```

### C_ColorOverrides.GetColorForQuality

**Versions:** Forever, Retail `[FR---]`

```lua
color = C_ColorOverrides.GetColorForQuality(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.GetColorOverrideInfo

**Versions:** Forever, Retail `[FR---]`

```lua
overrideInfo = C_ColorOverrides.GetColorOverrideInfo(overrideType)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](ColorOverrideConstants.md#coloroverride) |  |

| Return | Type | Notes |
|---|---|---|
| `overrideInfo` | [`ColorOverrideInfo?`](#coloroverrideinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.GetDefaultColorForQuality

**Versions:** Forever, Retail `[FR---]`

```lua
color = C_ColorOverrides.GetDefaultColorForQuality(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.RemoveColorOverride

**Versions:** Forever, Retail `[FR---]`

```lua
C_ColorOverrides.RemoveColorOverride(overrideType)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](ColorOverrideConstants.md#coloroverride) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorOverrides.SetColorOverride

**Versions:** Forever, Retail `[FR---]`

```lua
C_ColorOverrides.SetColorOverride(overrideType, color)
```

| Argument | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](ColorOverrideConstants.md#coloroverride) |  |
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COLOR_OVERRIDES_RESET](#color_overrides_reset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COLOR_OVERRIDE_UPDATED](#color_override_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### COLOR_OVERRIDES_RESET

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COLOR_OVERRIDE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](ColorOverrideConstants.md#coloroverride) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ColorOverrideInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `overrideType` | [`ColorOverride`](ColorOverrideConstants.md#coloroverride) |  |
| `overrideColor` | `colorRGB (ColorMixin)` |  |
| `overrideColorString` | `string` |  |
