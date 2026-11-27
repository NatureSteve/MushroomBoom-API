# LuaLocaleContextAPI

- **Present in:** Forever, Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaLocaleContextAPI
- **Source file(s):** `LuaLocaleContextAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CompareStrings](#objcomparestrings) | ✓ | ✓ | · | · | · |
| [FindBreaks](#objfindbreaks) | ✓ | ✓ | · | · | · |
| [FindStringMatches](#objfindstringmatches) | ✓ | ✓ | · | · | · |
| [FoldCase](#objfoldcase) | ✓ | ✓ | · | · | · |
| [FormatCurrency](#objformatcurrency) | ✓ | ✓ | · | · | · |
| [FormatDate](#objformatdate) | ✓ | ✓ | · | · | · |
| [FormatDateTime](#objformatdatetime) | ✓ | ✓ | · | · | · |
| [FormatNumber](#objformatnumber) | ✓ | ✓ | · | · | · |
| [FormatTime](#objformattime) | ✓ | ✓ | · | · | · |
| [GetCurrencyName](#objgetcurrencyname) | ✓ | ✓ | · | · | · |
| [GetDisplayName](#objgetdisplayname) | ✓ | ✓ | · | · | · |
| [GetLocale](#objgetlocale) | ✓ | ✓ | · | · | · |
| [GetSortKey](#objgetsortkey) | ✓ | ✓ | · | · | · |
| [Length](#objlength) | ✓ | ✓ | · | · | · |
| [ParseCurrency](#objparsecurrency) | ✓ | ✓ | · | · | · |
| [ParseNumber](#objparsenumber) | ✓ | ✓ | · | · | · |
| [SelectPlural](#objselectplural) | ✓ | ✓ | · | · | · |
| [SetLocale](#objsetlocale) | ✓ | ✓ | · | · | · |
| [ToLower](#objtolower) | ✓ | ✓ | · | · | · |
| [ToTitle](#objtotitle) | ✓ | ✓ | · | · | · |
| [ToUpper](#objtoupper) | ✓ | ✓ | · | · | · |
| [TransformLocale](#objtransformlocale) | ✓ | ✓ | · | · | · |

### CompareStrings

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:CompareStrings(left, right, strength)
```

> Compares two UTF-8 strings using the options specified on a collator.

| Argument | Type | Notes |
|---|---|---|
| `left` | `cstring` | The first UTF-8 string passed to collation comparison. |
| `right` | `cstring` | The second UTF-8 string passed to collation comparison. |
| `strength` | [`CollationStrength`](IntlSharedTypes.md#collationstrength) | The comparison level used by the collator for ordering and equality. |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | The comparison result: less than, equal to, or greater than zero. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FindBreaks

**Versions:** Forever, Retail `[FR---]`

```lua
byteOffsets = obj:FindBreaks(text, breakType)
```

> Opens a break iterator for locating text boundaries in the context locale.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose boundary offsets are requested. |
| `breakType` | [`BreakType`](IntlSharedTypes.md#breaktype) | The break iterator kind to use for boundary analysis. |

| Return | Type | Notes |
|---|---|---|
| `byteOffsets` | `luaIndex[]` | The native UTF-8 string indices for the text boundaries (returned with 1-based indexes for lua convenience). |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FindStringMatches

**Versions:** Forever, Retail `[FR---]`

```lua
byteOffsets = obj:FindStringMatches(text, pattern, strength)
```

> Creates a string search iterator using a collator and returns every match position.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text scanned by the string search iterator. |
| `pattern` | `cstring` | The UTF-8 pattern whose collation-aware matches are returned. |
| `strength` | [`CollationStrength`](IntlSharedTypes.md#collationstrength) | The comparison level used by the collator while searching for matches. |

| Return | Type | Notes |
|---|---|---|
| `byteOffsets` | `luaIndex[]` | The UTF-8 byte offsets of matches in the text (returned with 1-based indexes for lua convenience). |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FoldCase

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FoldCase(text)
```

> Case-folds the characters in a string; case-folding is locale-independent and not context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted with locale-independent case folding. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The case-folded string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FormatCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FormatCurrency(number, currencyCode)
```

> Formats a double as a localized currency value using the provided ISO 4217 currency code.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The double value formatted by the locale currency formatter. |
| `currencyCode` | `cstring` | The 3-letter null-terminated ISO 4217 currency code for currency formatting. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The localized currency text produced by the formatter. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FormatDate

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FormatDate(unixTimeSeconds, style, timeZone)
```

> Formats Unix time as localized date text using locale date patterns, symbols, style, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The date as seconds since the Unix epoch; this API converts it to milliseconds. |
| `style` | [`DateTimeStyle`](IntlSharedTypes.md#datetimestyle) | The date format length; None omits the date portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted date string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FormatDateTime

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FormatDateTime(unixTimeSeconds, dateStyle, timeStyle, timeZone)
```

> Formats Unix time as localized date and time text using locale patterns, symbols, styles, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The date and time as seconds since the Unix epoch; this API converts it to milliseconds. |
| `dateStyle` | [`DateTimeStyle`](IntlSharedTypes.md#datetimestyle) | The date format length; None omits the date portion. |
| `timeStyle` | [`DateTimeStyle`](IntlSharedTypes.md#datetimestyle) | The time format length; None omits the time portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted date and time string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FormatNumber

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FormatNumber(number, style)
```

> Formats a double with locale number formatting using locale symbols, grouping, and the selected non-currency style.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The double value formatted according to the selected number formatter. |
| `style` | [`NumberStyle`](IntlSharedTypes.md#numberstyle) | The number style to format with; Currency is not accepted here, use FormatCurrency instead. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The localized number text produced by the formatter. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### FormatTime

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:FormatTime(unixTimeSeconds, style, timeZone)
```

> Formats Unix time as localized time text using locale time patterns, symbols, style, and optional time zone.

| Argument | Type | Notes |
|---|---|---|
| `unixTimeSeconds` | `number` | The time as seconds since the Unix epoch; this API converts it to milliseconds. |
| `style` | [`DateTimeStyle`](IntlSharedTypes.md#datetimestyle) | The time format length; None omits the time portion. |
| `timeZone` | `cstring` | The time zone ID applied to the formatter; empty strings keep the formatter default. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The formatted time string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### GetCurrencyName

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:GetCurrencyName(currencyCode, style)
```

> Returns the display name for a currency in the context locale.

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `cstring` | The null-terminated 3-letter ISO 4217 currency code. |
| `style` | [`CurrencyNameStyle`](IntlSharedTypes.md#currencynamestyle) | The selector for which kind of currency name to return. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The display string for the currency, or the currency code itself if no localized name is available. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### GetDisplayName

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:GetDisplayName(displayLocale)
```

> Gets a display name suitable for the specified locale.

| Argument | Type | Notes |
|---|---|---|
| `displayLocale` | `cstring` | The locale whose language conventions are used for the display name |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The displayable name for the locale. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### GetLocale

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:GetLocale()
```

> Gets the locale used by this locale context.

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The locale ID of this locale context. |

### GetSortKey

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:GetSortKey(text, strength)
```

> Transforms a string into a collation sort key.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted into collation sort-key bytes. |
| `strength` | [`CollationStrength`](IntlSharedTypes.md#collationstrength) | The comparison level used by the collator; lower strengths ignore later-level differences. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The sort key bytes excluding the terminating zero byte. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### Length

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:Length(text)
```

> Counts character break boundaries in UTF-8 text.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text counted by character break iteration. |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | The number of character boundaries minus the initial boundary. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### ParseCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:ParseCurrency(text)
```

> Parses an entire localized currency string into a double amount and ISO 4217 currency code.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The localized currency text to parse for both amount and ISO 4217 code. |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CurrencyParseResult`](IntlSharedTypes.md#currencyparseresult) | The numeric amount and ISO 4217 currency code parsed from the localized currency text. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### ParseNumber

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:ParseNumber(text, style)
```

> Parses an entire localized number string into a double using the selected non-currency number formatter.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The localized numeric text to parse with the selected style. |
| `style` | [`NumberStyle`](IntlSharedTypes.md#numberstyle) | The number style to parse with; Currency is not accepted here, use ParseCurrency instead. |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | The numeric value parsed from the localized number text. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### SelectPlural

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:SelectPlural(number, pluralType)
```

> Returns the keyword of the first plural rule that applies to a number.

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` | The number for which the plural rule has to be determined. |
| `pluralType` | [`PluralType`](IntlSharedTypes.md#pluraltype) | The plural rule type, cardinal or ordinal. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The plural keyword for the rule that applies to the number. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### SetLocale

**Versions:** Forever, Retail `[FR---]`

```lua
success = obj:SetLocale(locale)
```

> Sets the locale used by this locale context.

| Argument | Type | Notes |
|---|---|---|
| `locale` | `cstring` | The locale ID used by subsequent locale context calls. |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` | True if the locale was updated. |

Flags: `SecretArguments=AllowedWhenUntainted`

### ToLower

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:ToLower(text)
```

> Lowercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are lowercased. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The lowercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### ToTitle

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:ToTitle(text)
```

> Titlecases a string using titlecase positions determined by the default Unicode algorithm.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose titlecase positions are mapped. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The titlecased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### ToUpper

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:ToUpper(text)
```

> Uppercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are uppercased. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The uppercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### TransformLocale

**Versions:** Forever, Retail `[FR---]`

```lua
result = obj:TransformLocale(transform)
```

> Applies a locale transform to the context locale and returns the transformed locale string.

| Argument | Type | Notes |
|---|---|---|
| `transform` | [`LocaleTransform`](IntlSharedTypes.md#localetransform) | The locale transform to apply. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The transformed locale string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`
