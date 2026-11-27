# C_StringUtil

- **Present in:** all flavors
- **Namespace:** `C_StringUtil` (functions are called as `C_StringUtil.Name(...)`)
- **Blizzard system name(s):** StringUtil
- **Source file(s):** `StringUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateAbbreviatedNumberFormatter](#c_stringutilcreateabbreviatednumberformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateNumericRuleFormatter](#c_stringutilcreatenumericruleformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateSecondsFormatter](#c_stringutilcreatesecondsformatter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EscapeDecimalNonPrintables](#c_stringutilescapedecimalnonprintables) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EscapeLuaFormatString](#c_stringutilescapeluaformatstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EscapeLuaPatterns](#c_stringutilescapeluapatterns) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EscapeQuotedCodes](#c_stringutilescapequotedcodes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FloorToNearestString](#c_stringutilfloortoneareststring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveContiguousSpaces](#c_stringutilremovecontiguousspaces) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RoundToNearestString](#c_stringutilroundtoneareststring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StripHyperlinks](#c_stringutilstriphyperlinks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StripTextureMarkupForLooseFiles](#c_stringutilstriptexturemarkupforloosefiles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TruncateWhenZero](#c_stringutiltruncatewhenzero) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WrapString](#c_stringutilwrapstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [trim](#c_stringutiltrim) | · | · | ◦ | ◦ | ◦ |

### C_StringUtil.CreateAbbreviatedNumberFormatter

**Versions:** all flavors `[FRETM]`

```lua
formatter = C_StringUtil.CreateAbbreviatedNumberFormatter()
```

> Creates a numeric formatter that converts numbers to abbreviated strings, eg. 123456 -> '123k'.

| Return | Type | Notes |
|---|---|---|
| `formatter` | `AbbreviatedNumberFormatter` |  |

### C_StringUtil.CreateNumericRuleFormatter

**Versions:** all flavors `[FRETM]`

```lua
formatter = C_StringUtil.CreateNumericRuleFormatter()
```

> Creates a numeric formatter that converts numbers to strings with flexible rulesets.

| Return | Type | Notes |
|---|---|---|
| `formatter` | `NumericRuleFormatter` |  |

### C_StringUtil.CreateSecondsFormatter

**Versions:** all flavors `[FRETM]`

```lua
formatter = C_StringUtil.CreateSecondsFormatter()
```

> Creates a numeric formatter that converts numbers measuring durations in seconds to strings, eg. 93 -> '1m 33s'.

| Return | Type | Notes |
|---|---|---|
| `formatter` | `SecondsFormatter` |  |

### C_StringUtil.EscapeDecimalNonPrintables

**Versions:** all flavors `[FRETM]`

```lua
escapedText = C_StringUtil.EscapeDecimalNonPrintables(text)
```

> Returns a string with ASCII control characters (except \
, r, and 	) and invalid UTF-8 bytes replaced by decimal escape sequences (e.g. \127).

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `escapedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeLuaFormatString

**Versions:** all flavors `[FRETM]`

```lua
escapedText = C_StringUtil.EscapeLuaFormatString(text)
```

> Returns a string with Lua format string tokens ('%') escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `escapedText` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeLuaPatterns

**Versions:** all flavors `[FRETM]`

```lua
escapedText = C_StringUtil.EscapeLuaPatterns(text)
```

> Returns a string with all Lua pattern characters escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `escapedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.EscapeQuotedCodes

**Versions:** all flavors `[FRETM]`

```lua
escaped = C_StringUtil.EscapeQuotedCodes(text)
```

> Returns a string with all quoted code sequences ('|' characters) escaped.

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `escaped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.FloorToNearestString

**Versions:** all flavors `[FRETM]`

```lua
text = C_StringUtil.FloorToNearestString(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.RemoveContiguousSpaces

**Versions:** all flavors `[FRETM]`

```lua
trimmedText = C_StringUtil.RemoveContiguousSpaces(text, maxAllowedSpaces)
```

> Returns a string with all contiguous occurrences of ASCII space characters truncated.

| Argument | Type | Notes |
|---|---|---|
| `text` | `stringView` |  |
| `maxAllowedSpaces` | `number` | Maximum number of permitted contiguous space characters; excessive spaces will be truncated to this count.; NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `trimmedText` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.RoundToNearestString

**Versions:** all flavors `[FRETM]`

```lua
text = C_StringUtil.RoundToNearestString(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.StripHyperlinks

**Versions:** all flavors `[FRETM]`

```lua
stripped = C_StringUtil.StripHyperlinks(text, maintainColor, maintainBrackets, stripNewlines, maintainAtlases, maintainTextures)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `maintainColor` | `bool` | default `False`; If true, preserve all '/c' and '/r' quoted code sequences. |
| `maintainBrackets` | `bool` | default `False`; If true, preserve all '[' and ']' characters. |
| `stripNewlines` | `bool` | default `False`; If true, remove all '/n' quoted code sequences. |
| `maintainAtlases` | `bool` | default `False`; If true, preserve all balanced '/A' and '/a' quoted code sequences. |
| `maintainTextures` | `bool` | default `False`; If true, preserve all balanced '/T' and '/t' quoted code sequences. |

| Return | Type | Notes |
|---|---|---|
| `stripped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.StripTextureMarkupForLooseFiles

**Versions:** all flavors `[FRETM]`

```lua
stripped = C_StringUtil.StripTextureMarkupForLooseFiles(text)
```

| Argument | Type | Notes |
|---|---|---|
| `text` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `stripped` | `stringView` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.TruncateWhenZero

**Versions:** all flavors `[FRETM]`

```lua
text = C_StringUtil.TruncateWhenZero(number)
```

> Formats the given number to a string as an integer (rounding down). If the integer is zero, returns an empty string.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.WrapString

**Versions:** all flavors `[FRETM]`

```lua
text = C_StringUtil.WrapString(infix, prefix?, suffix?)
```

> Returns a string with 'prefix' and 'suffix' joined to 'infix' iif 'infix' is not an empty string. Else, an empty string is returned.

| Argument | Type | Notes |
|---|---|---|
| `infix` | `stringView` |  |
| `prefix` | `stringView?` |  |
| `suffix` | `stringView?` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `string` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_StringUtil.trim

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
trimmed = C_StringUtil.trim(str, characters)
```

> Returns a string with all bytes in the 'characters' set removed from the start and end.

| Argument | Type | Notes |
|---|---|---|
| `str` | `stringView` |  |
| `characters` | `stringView` | default ` \r\n\t` |

| Return | Type | Notes |
|---|---|---|
| `trimmed` | `stringView` |  |

Flags: `Namespace=string`

## Types (enums, structures, constants)

### StripHyperlinkOptions

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `maintainColor` | `bool` | default `False`; If true, preserve all '/c' and '/r' quoted code sequences. |
| `maintainBrackets` | `bool` | default `False`; If true, preserve all '[' and ']' characters. |
| `stripNewlines` | `bool` | default `False`; If true, remove all '/n' quoted code sequences. |
| `maintainAtlases` | `bool` | default `False`; If true, preserve all balanced '/A' and '/a' quoted code sequences. |
| `maintainTextures` | `bool` | default `False`; If true, preserve all balanced '/T' and '/t' quoted code sequences. |
