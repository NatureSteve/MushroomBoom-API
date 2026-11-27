# SimpleFontStringAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleFontStringAPI
- **Source file(s):** `SimpleFontStringAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CalculateScreenAreaFromCharacterSpan](#objcalculatescreenareafromcharacterspan) | ✓ | ✓ | ✓ | ✓ |
| [CanNonSpaceWrap](#objcannonspacewrap) | ✓ | ✓ | ✓ | ✓ |
| [CanWordWrap](#objcanwordwrap) | ✓ | ✓ | ✓ | ✓ |
| [ClearAlphaGradient](#objclearalphagradient) | ✓ | ✓ | ✓ | ✓ |
| [ClearText](#objcleartext) | ✓ | ✓ | ✓ | ✓ |
| [FindCharacterIndexAtCoordinate](#objfindcharacterindexatcoordinate) | ✓ | ✓ | ✓ | ✓ |
| [GetAlphaGradient](#objgetalphagradient) | ✓ | ✓ | ✓ | ✓ |
| [GetFieldSize](#objgetfieldsize) | ✓ | ✓ | ✓ | ✓ |
| [GetFont](#objgetfont) | ✓ | ✓ | ✓ | ✓ |
| [GetFontHeight](#objgetfontheight) | ✓ | ✓ | ✓ | ✓ |
| [GetFontObject](#objgetfontobject) | ✓ | ✓ | ✓ | ✓ |
| [GetIndentedWordWrap](#objgetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyH](#objgetjustifyh) | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyV](#objgetjustifyv) | ✓ | ✓ | ✓ | ✓ |
| [GetLineHeight](#objgetlineheight) | ✓ | ✓ | ✓ | ✓ |
| [GetMaxLines](#objgetmaxlines) | ✓ | ✓ | ✓ | ✓ |
| [GetNumLines](#objgetnumlines) | ✓ | ✓ | ✓ | ✓ |
| [GetRotation](#objgetrotation) | ✓ | ✓ | ✓ | ✓ |
| [GetScaleAnimationMode](#objgetscaleanimationmode) | ✓ | ✓ | ✓ | ✓ |
| [GetShadowColor](#objgetshadowcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetShadowOffset](#objgetshadowoffset) | ✓ | ✓ | ✓ | ✓ |
| [GetSmoothScaling](#objgetsmoothscaling) | ✓ | ✓ | ✓ | ✓ |
| [GetSpacing](#objgetspacing) | ✓ | ✓ | ✓ | ✓ |
| [GetStringHeight](#objgetstringheight) | ✓ | ✓ | ✓ | ✓ |
| [GetStringWidth](#objgetstringwidth) | ✓ | ✓ | ✓ | ✓ |
| [GetText](#objgettext) | ✓ | ✓ | ✓ | ✓ |
| [GetTextColor](#objgettextcolor) | ✓ | ✓ | ✓ | ✓ |
| [GetTextScale](#objgettextscale) | ✓ | ✓ | ✓ | ✓ |
| [GetUnboundedStringWidth](#objgetunboundedstringwidth) | ✓ | ✓ | ✓ | ✓ |
| [GetUnboundedStringWidthForText](#objgetunboundedstringwidthfortext) | ✓ | ✓ | ✓ | ✓ |
| [GetWrappedWidth](#objgetwrappedwidth) | ✓ | ✓ | ✓ | ✓ |
| [IsTruncated](#objistruncated) | ✓ | ✓ | ✓ | ✓ |
| [OnColorsUpdated](#objoncolorsupdated) | ✓ | ✓ | ✓ | ✓ |
| [SetAlphaGradient](#objsetalphagradient) | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturateEmbeddedTextures](#objsetdesaturateembeddedtextures) | ✓ | · | · | · |
| [SetFixedColor](#objsetfixedcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetFont](#objsetfont) | ✓ | ✓ | ✓ | ✓ |
| [SetFontHeight](#objsetfontheight) | ✓ | ✓ | ✓ | ✓ |
| [SetFontObject](#objsetfontobject) | ✓ | ✓ | ✓ | ✓ |
| [SetFormattedText](#objsetformattedtext) | ✓ | ✓ | ✓ | ✓ |
| [SetIndentedWordWrap](#objsetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyH](#objsetjustifyh) | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyV](#objsetjustifyv) | ✓ | ✓ | ✓ | ✓ |
| [SetMaxLines](#objsetmaxlines) | ✓ | ✓ | ✓ | ✓ |
| [SetNonSpaceWrap](#objsetnonspacewrap) | ✓ | ✓ | ✓ | ✓ |
| [SetRotation](#objsetrotation) | ✓ | ✓ | ✓ | ✓ |
| [SetScaleAnimationMode](#objsetscaleanimationmode) | ✓ | ✓ | ✓ | ✓ |
| [SetShadowColor](#objsetshadowcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetShadowOffset](#objsetshadowoffset) | ✓ | ✓ | ✓ | ✓ |
| [SetSmoothScaling](#objsetsmoothscaling) | ✓ | ✓ | ✓ | ✓ |
| [SetSpacing](#objsetspacing) | ✓ | ✓ | ✓ | ✓ |
| [SetText](#objsettext) | ✓ | ✓ | ✓ | ✓ |
| [SetTextColor](#objsettextcolor) | ✓ | ✓ | ✓ | ✓ |
| [SetTextHeight](#objsettextheight) | ✓ | ✓ | ✓ | ✓ |
| [SetTextScale](#objsettextscale) | ✓ | ✓ | ✓ | ✓ |
| [SetTextToFit](#objsettexttofit) | ✓ | ✓ | ✓ | ✓ |
| [SetWordWrap](#objsetwordwrap) | ✓ | ✓ | ✓ | ✓ |

### CalculateScreenAreaFromCharacterSpan

**Versions:** all flavors `[RETM]`

```lua
areas = obj:CalculateScreenAreaFromCharacterSpan(leftIndex, rightIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `leftIndex` | `luaIndex` |  |
| `rightIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `areas` | [`uiBoundsRect[]?`](UIShared.md#uiboundsrect) |  |

Flags: `RequiresFontStringTextAccess`, `SecretWhenAnchoringSecret`, `SecretReturnsForAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### CanNonSpaceWrap

**Versions:** all flavors `[RETM]`

```lua
wrap = obj:CanNonSpaceWrap()
```

| Return | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### CanWordWrap

**Versions:** all flavors `[RETM]`

```lua
wrap = obj:CanWordWrap()
```

| Return | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### ClearAlphaGradient

**Versions:** all flavors `[RETM]`

```lua
obj:ClearAlphaGradient()
```

### ClearText

**Versions:** all flavors `[RETM]`

```lua
obj:ClearText()
```

> Sets text to an empty string and removes the Text secret aspect.

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.RemoveSecretAspects'}]`

### FindCharacterIndexAtCoordinate

**Versions:** all flavors `[RETM]`

```lua
characterIndex, inside = obj:FindCharacterIndexAtCoordinate(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `uiUnit` |  |
| `y` | `uiUnit` |  |

| Return | Type | Notes |
|---|---|---|
| `characterIndex` | `luaIndex` |  |
| `inside` | `bool` |  |

Flags: `MayReturnNothing`, `RequiresFontStringTextAccess`, `SecretWhenAnchoringSecret`, `SecretReturnsForAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### GetAlphaGradient

**Versions:** all flavors `[RETM]`

```lua
start, length = obj:GetAlphaGradient()
```

| Return | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `length` | `number` |  |

### GetFieldSize

**Versions:** all flavors `[RETM]`

```lua
fieldSize = obj:GetFieldSize()
```

| Return | Type | Notes |
|---|---|---|
| `fieldSize` | `number` |  |

### GetFont

**Versions:** all flavors `[RETM]`

```lua
fontFile, fontHeight, flags = obj:GetFont()
```

| Return | Type | Notes |
|---|---|---|
| `fontFile` | `FontAsset?` |  |
| `fontHeight` | `uiUnit` |  |
| `flags` | `TBFFlags` |  |

### GetFontHeight

**Versions:** all flavors `[RETM]`

```lua
height = obj:GetFontHeight(calculated)
```

| Argument | Type | Notes |
|---|---|---|
| `calculated` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFontObject

**Versions:** all flavors `[RETM]`

```lua
font = obj:GetFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetIndentedWordWrap

**Versions:** all flavors `[RETM]`

```lua
wrap = obj:GetIndentedWordWrap()
```

| Return | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

### GetJustifyH

**Versions:** all flavors `[RETM]`

```lua
justifyH = obj:GetJustifyH()
```

| Return | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

### GetJustifyV

**Versions:** all flavors `[RETM]`

```lua
justifyV = obj:GetJustifyV()
```

| Return | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

### GetLineHeight

**Versions:** all flavors `[RETM]`

```lua
lineHeight = obj:GetLineHeight()
```

| Return | Type | Notes |
|---|---|---|
| `lineHeight` | `uiUnit` |  |

### GetMaxLines

**Versions:** all flavors `[RETM]`

```lua
maxLines = obj:GetMaxLines()
```

| Return | Type | Notes |
|---|---|---|
| `maxLines` | `number` |  |

### GetNumLines

**Versions:** all flavors `[RETM]`

```lua
numLines = obj:GetNumLines()
```

| Return | Type | Notes |
|---|---|---|
| `numLines` | `number` |  |

Flags: `SecretWhenAnchoringSecret`

### GetRotation

**Versions:** all flavors `[RETM]`

```lua
radians = obj:GetRotation()
```

| Return | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

### GetScaleAnimationMode

**Versions:** all flavors `[RETM]`

```lua
scaleAnimationMode = obj:GetScaleAnimationMode()
```

| Return | Type | Notes |
|---|---|---|
| `scaleAnimationMode` | [`FontStringScaleAnimationMode`](UIShared.md#fontstringscaleanimationmode) |  |

### GetShadowColor

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
offsetX, offsetY = obj:GetShadowOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### GetSmoothScaling

**Versions:** all flavors `[RETM]`

```lua
smoothScaling = obj:GetSmoothScaling()
```

| Return | Type | Notes |
|---|---|---|
| `smoothScaling` | `bool` |  |

### GetSpacing

**Versions:** all flavors `[RETM]`

```lua
spacing = obj:GetSpacing()
```

| Return | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

### GetStringHeight

**Versions:** all flavors `[RETM]`

```lua
height = obj:GetStringHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### GetStringWidth

**Versions:** all flavors `[RETM]`

```lua
width = obj:GetStringWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### GetText

**Versions:** all flavors `[RETM]`

```lua
text = obj:GetText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

### GetTextColor

**Versions:** all flavors `[RETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetTextColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `MayReturnNothing`, `SecretReturnsForAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`

### GetTextScale

**Versions:** all flavors `[RETM]`

```lua
textScale = obj:GetTextScale()
```

| Return | Type | Notes |
|---|---|---|
| `textScale` | `number` |  |

### GetUnboundedStringWidth

**Versions:** all flavors `[RETM]`

```lua
width = obj:GetUnboundedStringWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### GetUnboundedStringWidthForText

**Versions:** all flavors `[RETM]`

```lua
width = obj:GetUnboundedStringWidthForText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`, `SecretArguments=AllowedWhenUntainted`

### GetWrappedWidth

**Versions:** all flavors `[RETM]`

```lua
width = obj:GetWrappedWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `uiUnit` |  |

Flags: `SecretWhenAnchoringSecret`

### IsTruncated

**Versions:** all flavors `[RETM]`

```lua
isTruncated = obj:IsTruncated()
```

| Return | Type | Notes |
|---|---|---|
| `isTruncated` | `bool` |  |

Flags: `SecretWhenAnchoringSecret`

### OnColorsUpdated

**Versions:** all flavors `[RETM]`

```lua
obj:OnColorsUpdated()
```

### SetAlphaGradient

**Versions:** all flavors `[RETM]`

```lua
isWithinText = obj:SetAlphaGradient(start, length)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` |  |
| `length` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isWithinText` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetDesaturateEmbeddedTextures

**Versions:** Retail `[R---]`

```lua
obj:SetDesaturateEmbeddedTextures(desaturate)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturate` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFixedColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetFixedColor(fixedColor)
```

| Argument | Type | Notes |
|---|---|---|
| `fixedColor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFont

**Versions:** all flavors `[RETM]`

```lua
success = obj:SetFont(fontFile, fontHeight, flags?)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `FontAsset` |  |
| `fontHeight` | `uiFontHeight` |  |
| `flags` | `TBFFlags?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidFontAsset`, `RequiresValidFontHeight`, `SecretArguments=AllowedWhenUntainted`

### SetFontHeight

**Versions:** all flavors `[RETM]`

```lua
obj:SetFontHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFontObject

**Versions:** all flavors `[RETM]`

```lua
obj:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFormattedText

**Versions:** all flavors `[RETM]`

```lua
obj:SetFormattedText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenTainted`

### SetIndentedWordWrap

**Versions:** all flavors `[RETM]`

```lua
obj:SetIndentedWordWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyH

**Versions:** all flavors `[RETM]`

```lua
obj:SetJustifyH(justifyH)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyH` | `JustifyHorizontal` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetJustifyV

**Versions:** all flavors `[RETM]`

```lua
obj:SetJustifyV(justifyV)
```

| Argument | Type | Notes |
|---|---|---|
| `justifyV` | `JustifyVertical` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaxLines

**Versions:** all flavors `[RETM]`

```lua
obj:SetMaxLines(maxLines)
```

| Argument | Type | Notes |
|---|---|---|
| `maxLines` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNonSpaceWrap

**Versions:** all flavors `[RETM]`

```lua
obj:SetNonSpaceWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRotation

**Versions:** all flavors `[RETM]`

```lua
obj:SetRotation(radians)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScaleAnimationMode

**Versions:** all flavors `[RETM]`

```lua
obj:SetScaleAnimationMode(scaleAnimationMode)
```

| Argument | Type | Notes |
|---|---|---|
| `scaleAnimationMode` | [`FontStringScaleAnimationMode`](UIShared.md#fontstringscaleanimationmode) |  |

Flags: `SecretArguments=NotAllowed`

### SetShadowColor

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
obj:SetShadowOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSmoothScaling

**Versions:** all flavors `[RETM]`

```lua
obj:SetSmoothScaling(smoothScaling)
```

| Argument | Type | Notes |
|---|---|---|
| `smoothScaling` | `bool` | If true, text height will not snap to nearest whole numbers for scaled font strings. |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpacing

**Versions:** all flavors `[RETM]`

```lua
obj:SetSpacing(spacing)
```

| Argument | Type | Notes |
|---|---|---|
| `spacing` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetText

**Versions:** all flavors `[RETM]`

```lua
obj:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenTainted`

### SetTextColor

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.VertexColor', 'Enum.SecretAspect.Alpha']`, `SecretArguments=AllowedWhenTainted`

### SetTextHeight

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextHeight(height)
```

| Argument | Type | Notes |
|---|---|---|
| `height` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextScale

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextScale(textScale)
```

| Argument | Type | Notes |
|---|---|---|
| `textScale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextToFit

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextToFit(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | default `` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenTainted`

### SetWordWrap

**Versions:** all flavors `[RETM]`

```lua
obj:SetWordWrap(wrap)
```

| Argument | Type | Notes |
|---|---|---|
| `wrap` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
