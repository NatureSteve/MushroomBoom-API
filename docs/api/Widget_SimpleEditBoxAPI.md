# SimpleEditBoxAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleEditBoxAPI
- **Source file(s):** `SimpleEditBoxAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddHistoryLine](#objaddhistoryline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearFocus](#objclearfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearHighlightText](#objclearhighlighttext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearHistory](#objclearhistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Disable](#objdisable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Enable](#objenable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAltArrowKeyMode](#objgetaltarrowkeymode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBlinkSpeed](#objgetblinkspeed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCursorPosition](#objgetcursorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDisplayText](#objgetdisplaytext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFont](#objgetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontObject](#objgetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHighlightColor](#objgethighlightcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHistoryLines](#objgethistorylines) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIndentedWordWrap](#objgetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInputLanguage](#objgetinputlanguage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyH](#objgetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetJustifyV](#objgetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxBytes](#objgetmaxbytes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxLetters](#objgetmaxletters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumLetters](#objgetnumletters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumLines](#objgetnumlines) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumber](#objgetnumber) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowColor](#objgetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetShadowOffset](#objgetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpacing](#objgetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetText](#objgettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextColor](#objgettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextInsets](#objgettextinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUTF8CursorPosition](#objgetutf8cursorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVisibleTextByteLimit](#objgetvisibletextbytelimit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasFocus](#objhasfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasText](#objhastext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HighlightText](#objhighlighttext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Insert](#objinsert) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAlphabeticOnly](#objisalphabeticonly) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAutoFocus](#objisautofocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCountInvisibleLetters](#objiscountinvisibleletters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#objisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsInIMECompositionMode](#objisinimecompositionmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMultiLine](#objismultiline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNumeric](#objisnumeric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNumericFullRange](#objisnumericfullrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPassword](#objispassword) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSecureText](#objissecuretext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetInputMode](#objresetinputmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAlphabeticOnly](#objsetalphabeticonly) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAltArrowKeyMode](#objsetaltarrowkeymode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAutoFocus](#objsetautofocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBlinkSpeed](#objsetblinkspeed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCountInvisibleLetters](#objsetcountinvisibleletters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCursorPosition](#objsetcursorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEnabled](#objsetenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFocus](#objsetfocus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFont](#objsetfont) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFontObject](#objsetfontobject) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHighlightColor](#objsethighlightcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHistoryLines](#objsethistorylines) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIndentedWordWrap](#objsetindentedwordwrap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyH](#objsetjustifyh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetJustifyV](#objsetjustifyv) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaxBytes](#objsetmaxbytes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaxLetters](#objsetmaxletters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMultiLine](#objsetmultiline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNumber](#objsetnumber) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNumeric](#objsetnumeric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNumericFullRange](#objsetnumericfullrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPassword](#objsetpassword) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSecureText](#objsetsecuretext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSecurityDisablePaste](#objsetsecuritydisablepaste) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSecurityDisableSetText](#objsetsecuritydisablesettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowColor](#objsetshadowcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetShadowOffset](#objsetshadowoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSpacing](#objsetspacing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetText](#objsettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTextColor](#objsettextcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTextInsets](#objsettextinsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetVisibleTextByteLimit](#objsetvisibletextbytelimit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ToggleInputLanguage](#objtoggleinputlanguage) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddHistoryLine

**Versions:** all flavors `[FRETM]`

```lua
obj:AddHistoryLine(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ClearFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearFocus()
```

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptedInput'}]`

### ClearHighlightText

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearHighlightText()
```

### ClearHistory

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearHistory()
```

### Disable

**Versions:** all flavors `[FRETM]`

```lua
obj:Disable()
```

### Enable

**Versions:** all flavors `[FRETM]`

```lua
obj:Enable()
```

### GetAltArrowKeyMode

**Versions:** all flavors `[FRETM]`

```lua
altMode = obj:GetAltArrowKeyMode()
```

| Return | Type | Notes |
|---|---|---|
| `altMode` | `bool` |  |

### GetBlinkSpeed

**Versions:** all flavors `[FRETM]`

```lua
cursorBlinkSpeedSec = obj:GetBlinkSpeed()
```

| Return | Type | Notes |
|---|---|---|
| `cursorBlinkSpeedSec` | `number` |  |

### GetCursorPosition

**Versions:** all flavors `[FRETM]`

```lua
cursorPosition = obj:GetCursorPosition()
```

| Return | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Cursor', 'Enum.SecretAspect.Text']`

### GetDisplayText

**Versions:** all flavors `[FRETM]`

```lua
displayText = obj:GetDisplayText()
```

| Return | Type | Notes |
|---|---|---|
| `displayText` | `string` |  |

Flags: `MayReturnNothing`, `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

### GetFont

**Versions:** all flavors `[FRETM]`

```lua
name, fontHeight, flags = obj:GetFont()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `fontHeight` | `uiUnit` |  |
| `flags` | `TBFFlags` |  |

### GetFontObject

**Versions:** all flavors `[FRETM]`

```lua
font = obj:GetFontObject()
```

| Return | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

### GetHighlightColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB, colorA = obj:GetHighlightColor()
```

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

### GetHistoryLines

**Versions:** all flavors `[FRETM]`

```lua
numHistoryLines = obj:GetHistoryLines()
```

| Return | Type | Notes |
|---|---|---|
| `numHistoryLines` | `number` |  |

### GetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
isIndented = obj:GetIndentedWordWrap()
```

| Return | Type | Notes |
|---|---|---|
| `isIndented` | `bool` |  |

### GetInputLanguage

**Versions:** all flavors `[FRETM]`

```lua
language = obj:GetInputLanguage()
```

| Return | Type | Notes |
|---|---|---|
| `language` | `cstring` |  |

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

### GetMaxBytes

**Versions:** all flavors `[FRETM]`

```lua
maxBytes = obj:GetMaxBytes()
```

| Return | Type | Notes |
|---|---|---|
| `maxBytes` | `number` |  |

### GetMaxLetters

**Versions:** all flavors `[FRETM]`

```lua
maxLetters = obj:GetMaxLetters()
```

| Return | Type | Notes |
|---|---|---|
| `maxLetters` | `number` |  |

### GetNumLetters

**Versions:** all flavors `[FRETM]`

```lua
numLetters = obj:GetNumLetters()
```

| Return | Type | Notes |
|---|---|---|
| `numLetters` | `number` |  |

Flags: `MayReturnNothing`

### GetNumLines

**Versions:** all flavors `[FRETM]`

```lua
lines = obj:GetNumLines()
```

| Return | Type | Notes |
|---|---|---|
| `lines` | `number` |  |

### GetNumber

**Versions:** all flavors `[FRETM]`

```lua
number = obj:GetNumber()
```

| Return | Type | Notes |
|---|---|---|
| `number` | `number?` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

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
fontHeight = obj:GetSpacing()
```

| Return | Type | Notes |
|---|---|---|
| `fontHeight` | `uiUnit` |  |

### GetText

**Versions:** all flavors `[FRETM]`

```lua
text = obj:GetText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Text']`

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

### GetTextInsets

**Versions:** all flavors `[FRETM]`

```lua
left, right, top, bottom = obj:GetTextInsets()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### GetUTF8CursorPosition

**Versions:** all flavors `[FRETM]`

```lua
cursorPosition = obj:GetUTF8CursorPosition()
```

| Return | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Cursor', 'Enum.SecretAspect.Text']`

### GetVisibleTextByteLimit

**Versions:** all flavors `[FRETM]`

```lua
maxVisibleBytes = obj:GetVisibleTextByteLimit()
```

| Return | Type | Notes |
|---|---|---|
| `maxVisibleBytes` | `number` |  |

### HasFocus

**Versions:** all flavors `[FRETM]`

```lua
hasFocus = obj:HasFocus()
```

| Return | Type | Notes |
|---|---|---|
| `hasFocus` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryFocus'}]`

### HasText

**Versions:** all flavors `[FRETM]`

```lua
hasText = obj:HasText()
```

| Return | Type | Notes |
|---|---|---|
| `hasText` | `bool` |  |

### HighlightText

**Versions:** all flavors `[FRETM]`

```lua
obj:HighlightText(start, stop)
```

| Argument | Type | Notes |
|---|---|---|
| `start` | `number` | default `0` |
| `stop` | `number` | default `-1` |

Flags: `SecretArguments=AllowedWhenUntainted`

### Insert

**Versions:** all flavors `[FRETM]`

```lua
obj:Insert(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### IsAlphabeticOnly

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:IsAlphabeticOnly()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsAutoFocus

**Versions:** all flavors `[FRETM]`

```lua
autoFocus = obj:IsAutoFocus()
```

| Return | Type | Notes |
|---|---|---|
| `autoFocus` | `bool` |  |

### IsCountInvisibleLetters

**Versions:** all flavors `[FRETM]`

```lua
countInvisibleLetters = obj:IsCountInvisibleLetters()
```

| Return | Type | Notes |
|---|---|---|
| `countInvisibleLetters` | `bool` |  |

### IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = obj:IsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### IsInIMECompositionMode

**Versions:** all flavors `[FRETM]`

```lua
isInIMECompositionMode = obj:IsInIMECompositionMode()
```

| Return | Type | Notes |
|---|---|---|
| `isInIMECompositionMode` | `bool` |  |

### IsMultiLine

**Versions:** all flavors `[FRETM]`

```lua
multiline = obj:IsMultiLine()
```

| Return | Type | Notes |
|---|---|---|
| `multiline` | `bool` |  |

### IsNumeric

**Versions:** all flavors `[FRETM]`

```lua
isNumeric = obj:IsNumeric()
```

| Return | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` |  |

### IsNumericFullRange

**Versions:** all flavors `[FRETM]`

```lua
isNumeric = obj:IsNumericFullRange()
```

| Return | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` |  |

### IsPassword

**Versions:** all flavors `[FRETM]`

```lua
isPassword = obj:IsPassword()
```

| Return | Type | Notes |
|---|---|---|
| `isPassword` | `bool` |  |

### IsSecureText

**Versions:** all flavors `[FRETM]`

```lua
isSecure = obj:IsSecureText()
```

| Return | Type | Notes |
|---|---|---|
| `isSecure` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.SecureText']`

### ResetInputMode

**Versions:** all flavors `[FRETM]`

```lua
obj:ResetInputMode()
```

### SetAlphabeticOnly

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAlphabeticOnly(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAltArrowKeyMode

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAltArrowKeyMode(altMode)
```

| Argument | Type | Notes |
|---|---|---|
| `altMode` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAutoFocus(autoFocus)
```

| Argument | Type | Notes |
|---|---|---|
| `autoFocus` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBlinkSpeed

**Versions:** all flavors `[FRETM]`

```lua
obj:SetBlinkSpeed(cursorBlinkSpeedSec)
```

| Argument | Type | Notes |
|---|---|---|
| `cursorBlinkSpeedSec` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCountInvisibleLetters

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCountInvisibleLetters(countInvisibleLetters)
```

| Argument | Type | Notes |
|---|---|---|
| `countInvisibleLetters` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorPosition

**Versions:** all flavors `[FRETM]`

```lua
obj:SetCursorPosition(cursorPosition)
```

| Argument | Type | Notes |
|---|---|---|
| `cursorPosition` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Cursor']`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptedInput'}]`

### SetEnabled

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEnabled(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFocus

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFocus()
```

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptedInput'}]`

### SetFont

**Versions:** all flavors `[FRETM]`

```lua
success = obj:SetFont(fontFile, height, flags)
```

| Argument | Type | Notes |
|---|---|---|
| `fontFile` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresValidFontAsset`, `RequiresValidFontHeight`, `SecretArguments=AllowedWhenUntainted`

### SetFontObject

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFontObject(font)
```

| Argument | Type | Notes |
|---|---|---|
| `font` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHighlightColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHighlightColor(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHistoryLines

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHistoryLines(numHistoryLines)
```

| Argument | Type | Notes |
|---|---|---|
| `numHistoryLines` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIndentedWordWrap

**Versions:** all flavors `[FRETM]`

```lua
obj:SetIndentedWordWrap(isIndented)
```

| Argument | Type | Notes |
|---|---|---|
| `isIndented` | `bool` | default `False` |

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

### SetMaxBytes

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaxBytes(maxBytes)
```

| Argument | Type | Notes |
|---|---|---|
| `maxBytes` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaxLetters

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaxLetters(maxLetters)
```

| Argument | Type | Notes |
|---|---|---|
| `maxLetters` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMultiLine

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMultiLine(multiline)
```

| Argument | Type | Notes |
|---|---|---|
| `multiline` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNumber

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNumber(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

### SetNumeric

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNumeric(isNumeric)
```

| Argument | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetNumericFullRange

**Versions:** all flavors `[FRETM]`

```lua
obj:SetNumericFullRange(isNumeric)
```

| Argument | Type | Notes |
|---|---|---|
| `isNumeric` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPassword

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPassword(isPassword)
```

| Argument | Type | Notes |
|---|---|---|
| `isPassword` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSecureText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSecureText(isSecure)
```

| Argument | Type | Notes |
|---|---|---|
| `isSecure` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.SecureText']`, `SecretArguments=AllowedWhenUntainted`

### SetSecurityDisablePaste

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSecurityDisablePaste()
```

### SetSecurityDisableSetText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetSecurityDisableSetText()
```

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
obj:SetSpacing(fontHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `fontHeight` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetText

**Versions:** all flavors `[FRETM]`

```lua
obj:SetText(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Text']`, `SecretArguments=AllowedWhenUntainted`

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

### SetTextInsets

**Versions:** all flavors `[FRETM]`

```lua
obj:SetTextInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetVisibleTextByteLimit

**Versions:** all flavors `[FRETM]`

```lua
obj:SetVisibleTextByteLimit(maxVisibleBytes)
```

| Argument | Type | Notes |
|---|---|---|
| `maxVisibleBytes` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ToggleInputLanguage

**Versions:** all flavors `[FRETM]`

```lua
obj:ToggleInputLanguage()
```
