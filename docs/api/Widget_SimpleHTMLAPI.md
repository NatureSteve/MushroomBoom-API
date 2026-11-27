# SimpleHTMLAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleHTMLAPI
- **Source file(s):** `SimpleHTMLAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetContentHeight](#objgetcontentheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFont](#objgetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontObject](#objgetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHyperlinkFormat](#objgethyperlinkformat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIndentedWordWrap](#objgetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyH](#objgetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyV](#objgetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowColor](#objgetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowOffset](#objgetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpacing](#objgetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextColor](#objgettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextData](#objgettextdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFont](#objsetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontObject](#objsetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHyperlinkFormat](#objsethyperlinkformat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIndentedWordWrap](#objsetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyH](#objsetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyV](#objsetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowColor](#objsetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowOffset](#objsetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpacing](#objsetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetText](#objsettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTextColor](#objsettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetContentHeight

**Versions:** all flavors `[FRETM]`

```lua
height = obj:GetContentHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

### GetFont

**Versions:** all flavors `[FRETM]`

```lua
fontFile, height, flags = obj:GetFont(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetFontObject(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetHyperlinkFormat

**Versions:** all flavors `[FRETM]`

```lua
format = obj:GetHyperlinkFormat()
```

| Return | Type | Notes |
|---|---|---|
| `format` | `cstring` |  |

### GetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
wordWrap = obj:GetIndentedWordWrap(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `wordWrap` | `bool` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetJustifyH

**Versions:** all flavors `[FRETM]`

```lua
justifyH = obj:GetJustifyH(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetJustifyV

**Versions:** all flavors `[FRETM]`

```lua
justifyV = obj:GetJustifyV(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetShadowColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetShadowColor(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetShadowOffset

**Versions:** all flavors `[FRETM]`

```lua
offsetX, offsetY = obj:GetShadowOffset(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetSpacing

**Versions:** all flavors `[FRETM]`

```lua
spacing = obj:GetSpacing(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetTextColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetTextColor(textType)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetTextData

**Versions:** all flavors `[FRETM]`

```lua
content = obj:GetTextData()
```

| Return | Type | Notes |
|---|---|---|
| `content` | [`HTMLContentNode[]`](SimpleHTMLShared.md#htmlcontentnode) |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

### SetFont

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFont(textType, fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

Flags: `RequiresValidFontAsset`, `RequiresValidFontHeight`, `SecretArguments=AllowedWhenUntainted`

### SetFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontObject(textType, font)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHyperlinkFormat

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHyperlinkFormat(format)
```

| Argument | Type | Notes |
|---|---|---|
| `format` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIndentedWordWrap(textType, wordWrap)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `wordWrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyH

**Versions:** all flavors `[FRETM]`

```lua
obj:SetJustifyH(textType, justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyV

**Versions:** all flavors `[FRETM]`

```lua
obj:SetJustifyV(textType, justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShadowColor(textType, colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetShadowOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetShadowOffset(textType, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpacing

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSpacing(textType, spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetText(text, ignoreMarkup)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
| `ignoreMarkup` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### SetTextColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTextColor(textType, colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `textType` | `HTMLTextType` |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
