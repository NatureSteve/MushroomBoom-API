# FontString

- **Present in:** all flavors
- **Inherits:** [Region](Region.md), [FontInstance](FontInstance.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `CalculateScreenAreaFromCharacterSpan` | ✓ | ✓ | ✓ | ✓ | ✓ | [`areas = FontString:CalculateScreenAreaFromCharacterSpan(leftIndex, rightIndex)`](../api/Widget_SimpleFontStringAPI.md#calculatescreenareafromcharacterspan) |
| `CanNonSpaceWrap` | ✓ | ✓ | ✓ | ✓ | ✓ | [`wrap = FontString:CanNonSpaceWrap()`](../api/Widget_SimpleFontStringAPI.md#cannonspacewrap) |
| `CanWordWrap` | ✓ | ✓ | ✓ | ✓ | ✓ | [`wrap = FontString:CanWordWrap()`](../api/Widget_SimpleFontStringAPI.md#canwordwrap) |
| `ClearAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:ClearAlphaGradient()`](../api/Widget_SimpleFontStringAPI.md#clearalphagradient) |
| `ClearText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:ClearText()`](../api/Widget_SimpleFontStringAPI.md#cleartext) |
| `FindCharacterIndexAtCoordinate` | ✓ | ✓ | ✓ | ✓ | ✓ | [`characterIndex, inside = FontString:FindCharacterIndexAtCoordinate(x, y)`](../api/Widget_SimpleFontStringAPI.md#findcharacterindexatcoordinate) |
| `GetAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`start, length = FontString:GetAlphaGradient()`](../api/Widget_SimpleFontStringAPI.md#getalphagradient) |
| `GetFieldSize` | ✓ | ✓ | ✓ | ✓ | ✓ | [`fieldSize = FontString:GetFieldSize()`](../api/Widget_SimpleFontStringAPI.md#getfieldsize) |
| `GetFontHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`height = FontString:GetFontHeight()`](../api/Widget_SimpleFontAPI.md#getfontheight) |
| `GetLineHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`lineHeight = FontString:GetLineHeight()`](../api/Widget_SimpleFontStringAPI.md#getlineheight) |
| `GetMaxLines` | ✓ | ✓ | ✓ | ✓ | ✓ | [`maxLines = FontString:GetMaxLines()`](../api/Widget_SimpleFontStringAPI.md#getmaxlines) |
| `GetNumLines` | ✓ | ✓ | ✓ | ✓ | ✓ | [`lines = FontString:GetNumLines()`](../api/Widget_SimpleEditBoxAPI.md#getnumlines) |
| `GetScaleAnimationMode` | ✓ | ✓ | ✓ | ✓ | ✓ | [`scaleAnimationMode = FontString:GetScaleAnimationMode()`](../api/Widget_SimpleFontStringAPI.md#getscaleanimationmode) |
| `GetSmoothScaling` | ✓ | ✓ | ✓ | ✓ | ✓ | [`smoothScaling = FontString:GetSmoothScaling()`](../api/Widget_SimpleFontStringAPI.md#getsmoothscaling) |
| `GetStringHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`height = FontString:GetStringHeight()`](../api/Widget_SimpleFontStringAPI.md#getstringheight) |
| `GetStringWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width = FontString:GetStringWidth()`](../api/Widget_SimpleFontStringAPI.md#getstringwidth) |
| `GetText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`text = FontString:GetText()`](../api/Widget_SimpleButtonAPI.md#gettext) |
| `GetTextScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`textScale = FontString:GetTextScale()`](../api/Widget_SimpleFontStringAPI.md#gettextscale) |
| `GetUnboundedStringWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width = FontString:GetUnboundedStringWidth()`](../api/Widget_SimpleFontStringAPI.md#getunboundedstringwidth) |
| `GetUnboundedStringWidthForText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width = FontString:GetUnboundedStringWidthForText(text)`](../api/Widget_SimpleFontStringAPI.md#getunboundedstringwidthfortext) |
| `GetWrappedWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | [`width = FontString:GetWrappedWidth()`](../api/Widget_SimpleFontStringAPI.md#getwrappedwidth) |
| `IsTruncated` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isTruncated = FontString:IsTruncated()`](../api/Widget_SimpleFontStringAPI.md#istruncated) |
| `OnColorsUpdated` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:OnColorsUpdated()`](../api/Widget_SimpleFontStringAPI.md#oncolorsupdated) |
| `SetAlphaGradient` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isWithinText = FontString:SetAlphaGradient(start, length)`](../api/Widget_SimpleFontStringAPI.md#setalphagradient) |
| `SetDesaturateEmbeddedTextures` | ✓ | ✓ | · | · | · | [`FontString:SetDesaturateEmbeddedTextures(desaturate)`](../api/Widget_SimpleFontStringAPI.md#setdesaturateembeddedtextures) |
| `SetFixedColor` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetFixedColor(fixedColor)`](../api/Widget_SimpleFontStringAPI.md#setfixedcolor) |
| `SetFontHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetFontHeight(height)`](../api/Widget_SimpleFontAPI.md#setfontheight) |
| `SetFormattedText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetFormattedText(text)`](../api/Widget_SimpleButtonAPI.md#setformattedtext) |
| `SetMaxLines` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetMaxLines(maxLines)`](../api/Widget_SimpleFontStringAPI.md#setmaxlines) |
| `SetNonSpaceWrap` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetNonSpaceWrap(wrap)`](../api/Widget_SimpleFontStringAPI.md#setnonspacewrap) |
| `SetScaleAnimationMode` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetScaleAnimationMode(scaleAnimationMode)`](../api/Widget_SimpleFontStringAPI.md#setscaleanimationmode) |
| `SetSmoothScaling` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetSmoothScaling(smoothScaling)`](../api/Widget_SimpleFontStringAPI.md#setsmoothscaling) |
| `SetText` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetText(text, colorR, colorG, colorB, alpha, wrap)`](../api/Widget_FrameAPITooltip.md#settext) |
| `SetTextHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetTextHeight(height)`](../api/Widget_SimpleFontStringAPI.md#settextheight) |
| `SetTextScale` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetTextScale(textScale)`](../api/Widget_SimpleFontStringAPI.md#settextscale) |
| `SetTextToFit` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetTextToFit(text)`](../api/Widget_SimpleFontStringAPI.md#settexttofit) |
| `SetWordWrap` | ✓ | ✓ | ✓ | ✓ | ✓ | [`FontString:SetWordWrap(wrap)`](../api/Widget_SimpleFontStringAPI.md#setwordwrap) |
