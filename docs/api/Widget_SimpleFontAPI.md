# SimpleFontAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleFontAPI
- **Source file(s):** `SimpleFontAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CopyFontObject](#objcopyfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAlpha](#objgetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFont](#objgetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontHeight](#objgetfontheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontObject](#objgetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontObjectForAlphabet](#objgetfontobjectforalphabet) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIndentedWordWrap](#objgetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyH](#objgetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyV](#objgetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowColor](#objgetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowOffset](#objgetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpacing](#objgetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextColor](#objgettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlpha](#objsetalpha) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFont](#objsetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontHeight](#objsetfontheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontObject](#objsetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIndentedWordWrap](#objsetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyH](#objsetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyV](#objsetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowColor](#objsetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowOffset](#objsetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpacing](#objsetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTextColor](#objsettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CopyFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:CopyFontObject(sourceFont)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceFont` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAlpha

**Versions:** all flavors `[FRETM]`

```lua
alpha = obj:GetAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

### GetFont

**Versions:** all flavors `[FRETM]`

```lua
fontFile, height, flags = obj:GetFont()
```

| Return | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### GetFontHeight

**Versions:** all flavors `[FRETM]`

```lua
height = obj:GetFontHeight()
```

> Return is either in uiUnits or internal height due to fixedHeight.

| Return | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### GetFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetFontObjectForAlphabet

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetFontObjectForAlphabet(alphabet)
```

| Argument | Type | Notes |
|---|---|---|
| `alphabet` | `FontAlphabet` |  |

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
wordWrap = obj:GetIndentedWordWrap()
```

| Return | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

### GetJustifyH

**Versions:** all flavors `[FRETM]`

```lua
justifyH = obj:GetJustifyH()
```

| Return | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### GetJustifyV

**Versions:** all flavors `[FRETM]`

```lua
justifyV = obj:GetJustifyV()
```

| Return | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### GetShadowColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetShadowColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### GetShadowOffset

**Versions:** all flavors `[FRETM]`

```lua
offsetX, offsetY = obj:GetShadowOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### GetSpacing

**Versions:** all flavors `[FRETM]`

```lua
spacing = obj:GetSpacing()
```

| Return | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### GetTextColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetTextColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### SetAlpha

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `SingleColorValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFont

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset`, `RequiresValidFontHeight`, `SecretArguments=AllowedWhenUntainted`

### SetFontHeight

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontHeight(height)
```

> Preserves all flags, does correct height conversion due to fixedHeight.

| Argument | Type | Notes |
|---|---|---|
| `height` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIndentedWordWrap(wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyH

**Versions:** all flavors `[FRETM]`

```lua
obj:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyV

**Versions:** all flavors `[FRETM]`

```lua
obj:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShadowColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpacing

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
