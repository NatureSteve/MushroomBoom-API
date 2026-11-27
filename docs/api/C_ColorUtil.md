# C_ColorUtil

- **Present in:** all flavors
- **Namespace:** `C_ColorUtil` (functions are called as `C_ColorUtil.Name(...)`)
- **Blizzard system name(s):** ColorUtil
- **Source file(s):** `ColorUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ConvertHSLToHSV](#c_colorutilconverthsltohsv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConvertHSVToHSL](#c_colorutilconverthsvtohsl) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConvertHSVToRGB](#c_colorutilconverthsvtorgb) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConvertRGBToHSV](#c_colorutilconvertrgbtohsv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GenerateTextColorCode](#c_colorutilgeneratetextcolorcode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WrapTextInColor](#c_colorutilwraptextincolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WrapTextInColorCode](#c_colorutilwraptextincolorcode) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ColorUtil.ConvertHSLToHSV

**Versions:** all flavors `[FRETM]`

```lua
hsvH, hsvS, hsvV = C_ColorUtil.ConvertHSLToHSV(hslH, hslS, hslL)
```

> Converts an unpacked HSL color to HSV.

| Argument | Type | Notes |
|---|---|---|
| `hslH` | `number` |  |
| `hslS` | `number` |  |
| `hslL` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertHSVToHSL

**Versions:** all flavors `[FRETM]`

```lua
hslH, hslS, hslL = C_ColorUtil.ConvertHSVToHSL(hsvH, hsvS, hsvV)
```

> Converts an unpacked HSV color to HSL.

| Argument | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hslH` | `number` |  |
| `hslS` | `number` |  |
| `hslL` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertHSVToRGB

**Versions:** all flavors `[FRETM]`

```lua
rgbR, rgbG, rgbB = C_ColorUtil.ConvertHSVToRGB(hsvH, hsvS, hsvV)
```

> Converts an unpacked HSV color to RGB.

| Argument | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.ConvertRGBToHSV

**Versions:** all flavors `[FRETM]`

```lua
hsvH, hsvS, hsvV = C_ColorUtil.ConvertRGBToHSV(rgbR, rgbG, rgbB)
```

> Converts an unpacked RGB color to HSV. For achromatic inputs, the returned hue will be -1.

| Argument | Type | Notes |
|---|---|---|
| `rgbR` | `number` |  |
| `rgbG` | `number` |  |
| `rgbB` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hsvH` | `number` |  |
| `hsvS` | `number` |  |
| `hsvV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ColorUtil.GenerateTextColorCode

**Versions:** all flavors `[FRETM]`

```lua
textColorCode = C_ColorUtil.GenerateTextColorCode(color)
```

> Generates a hex color code suitable for use in text color code markup.

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` | Color to generate a hex color code from. |

| Return | Type | Notes |
|---|---|---|
| `textColorCode` | `string` | Hex representation of the color formatted as an 8-byte ARGB string, with alpha forced to 255. |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ColorUtil.WrapTextInColor

**Versions:** all flavors `[FRETM]`

```lua
coloredText = C_ColorUtil.WrapTextInColor(text, color)
```

> Wraps a given string with color code markup.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | Text to be wrapped in color markup. |
| `color` | `colorRGB (ColorMixin)` | Color to apply to the text. |

| Return | Type | Notes |
|---|---|---|
| `coloredText` | `string` | The input text wrapped in '/c' and '/r' quoted code sequences for the supplied color. |

Flags: `SecretArguments=AllowedWhenTainted`

### C_ColorUtil.WrapTextInColorCode

**Versions:** all flavors `[FRETM]`

```lua
coloredText = C_ColorUtil.WrapTextInColorCode(text, textColorCode)
```

> Wraps a given string with color code markup.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | Text to be wrapped in color markup. |
| `textColorCode` | `cstring` | Color to apply to the text, formatted as an 8-byte ARGB string as returned by GenerateTextColorCode. |

| Return | Type | Notes |
|---|---|---|
| `coloredText` | `string` | The input text wrapped in '/c' and '/r' quoted code sequences for the supplied color. |

Flags: `SecretArguments=AllowedWhenTainted`
