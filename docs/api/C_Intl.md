# C_Intl

- **Present in:** Forever, Retail
- **Namespace:** `C_Intl` (functions are called as `C_Intl.Name(...)`)
- **Blizzard system name(s):** Intl
- **Source file(s):** `IntlDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CompareStrings](#c_intlcomparestrings) | ✓ | ✓ | · | · | · |
| [CreateLocaleContext](#c_intlcreatelocalecontext) | ✓ | ✓ | · | · | · |
| [FindBreaks](#c_intlfindbreaks) | ✓ | ✓ | · | · | · |
| [FindStringMatches](#c_intlfindstringmatches) | ✓ | ✓ | · | · | · |
| [FoldCase](#c_intlfoldcase) | ✓ | ✓ | · | · | · |
| [FormatCurrency](#c_intlformatcurrency) | ✓ | ✓ | · | · | · |
| [FormatDate](#c_intlformatdate) | ✓ | ✓ | · | · | · |
| [FormatDateTime](#c_intlformatdatetime) | ✓ | ✓ | · | · | · |
| [FormatNumber](#c_intlformatnumber) | ✓ | ✓ | · | · | · |
| [FormatTime](#c_intlformattime) | ✓ | ✓ | · | · | · |
| [GetCharacterProperties](#c_intlgetcharacterproperties) | ✓ | ✓ | · | · | · |
| [GetCurrencyFractionDigits](#c_intlgetcurrencyfractiondigits) | ✓ | ✓ | · | · | · |
| [GetCurrencyName](#c_intlgetcurrencyname) | ✓ | ✓ | · | · | · |
| [GetCurrentLocale](#c_intlgetcurrentlocale) | ✓ | ✓ | · | · | · |
| [GetDisplayName](#c_intlgetdisplayname) | ✓ | ✓ | · | · | · |
| [GetSortKey](#c_intlgetsortkey) | ✓ | ✓ | · | · | · |
| [IsNormalized](#c_intlisnormalized) | ✓ | ✓ | · | · | · |
| [Length](#c_intllength) | ✓ | ✓ | · | · | · |
| [Normalize](#c_intlnormalize) | ✓ | ✓ | · | · | · |
| [ParseCurrency](#c_intlparsecurrency) | ✓ | ✓ | · | · | · |
| [ParseNumber](#c_intlparsenumber) | ✓ | ✓ | · | · | · |
| [SelectPlural](#c_intlselectplural) | ✓ | ✓ | · | · | · |
| [ToLower](#c_intltolower) | ✓ | ✓ | · | · | · |
| [ToTitle](#c_intltotitle) | ✓ | ✓ | · | · | · |
| [ToUpper](#c_intltoupper) | ✓ | ✓ | · | · | · |
| [TransformLocale](#c_intltransformlocale) | ✓ | ✓ | · | · | · |
| [Transliterate](#c_intltransliterate) | ✓ | ✓ | · | · | · |

### C_Intl.CompareStrings

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.CompareStrings(left, right, strength)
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

### C_Intl.CreateLocaleContext

**Versions:** Forever, Retail `[FR---]`

```lua
context = C_Intl.CreateLocaleContext(locale)
```

> Creates a locale context object for locale-scoped internationalization operations.

| Argument | Type | Notes |
|---|---|---|
| `locale` | `cstring` | The locale ID used to initialize the locale context object. |

| Return | Type | Notes |
|---|---|---|
| `context` | `LuaLocaleContext` | A locale context userdata object for calling locale-scoped APIs. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Intl.FindBreaks

**Versions:** Forever, Retail `[FR---]`

```lua
byteOffsets = C_Intl.FindBreaks(text, breakType)
```

> Opens a break iterator for locating text boundaries in a specified locale.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose boundary offsets are requested. |
| `breakType` | [`BreakType`](IntlSharedTypes.md#breaktype) | The break iterator kind to use for boundary analysis. |

| Return | Type | Notes |
|---|---|---|
| `byteOffsets` | `luaIndex[]` | The native UTF-8 string indices for the text boundaries (returned with 1-based indexes for lua convenience). |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.FindStringMatches

**Versions:** Forever, Retail `[FR---]`

```lua
byteOffsets = C_Intl.FindStringMatches(text, pattern, strength)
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

### C_Intl.FoldCase

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FoldCase(text)
```

> Case-folds the characters in a string; case-folding is locale-independent and not context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted with locale-independent case folding. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The case-folded string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.FormatCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FormatCurrency(number, currencyCode)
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

### C_Intl.FormatDate

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FormatDate(unixTimeSeconds, style, timeZone)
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

### C_Intl.FormatDateTime

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FormatDateTime(unixTimeSeconds, dateStyle, timeStyle, timeZone)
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

### C_Intl.FormatNumber

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FormatNumber(number, style)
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

### C_Intl.FormatTime

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.FormatTime(unixTimeSeconds, style, timeZone)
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

### C_Intl.GetCharacterProperties

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.GetCharacterProperties(text)
```

> Returns Unicode property values for the first code point in a string.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The string whose first code point is tested. |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CharacterProperties`](IntlSharedTypes.md#characterproperties) | Unicode property values for the first code point. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.GetCurrencyFractionDigits

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.GetCurrencyFractionDigits(currencyCode)
```

> Returns the number of fraction digits that should be displayed for the given currency.

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `cstring` | The null-terminated 3-letter ISO 4217 currency code. |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | The non-negative number of fraction digits to be displayed, or 0 if the lookup fails. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.GetCurrencyName

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.GetCurrencyName(currencyCode, nameStyle)
```

> Returns the display name for a currency in the given locale.

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `cstring` | The null-terminated 3-letter ISO 4217 currency code. |
| `nameStyle` | [`CurrencyNameStyle`](IntlSharedTypes.md#currencynamestyle) | The selector for which kind of currency name to return. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The display string for the currency, or the currency code itself if no localized name is available. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.GetCurrentLocale

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.GetCurrentLocale()
```

> Gets the current locale used by C_Intl.

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` | The current locale ID. |

### C_Intl.GetDisplayName

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.GetDisplayName(displayLocale)
```

> Gets a display name suitable for the specified locale.

| Argument | Type | Notes |
|---|---|---|
| `displayLocale` | `cstring` | The locale whose language conventions are used for the display name |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The displayable name for the locale. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.GetSortKey

**Versions:** Forever, Retail `[FR---]`

```lua
sortKey = C_Intl.GetSortKey(text, strength)
```

> Transforms a string into a collation sort key.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted into collation sort-key bytes. |
| `strength` | [`CollationStrength`](IntlSharedTypes.md#collationstrength) | The comparison level used by the collator; lower strengths ignore later-level differences. |

| Return | Type | Notes |
|---|---|---|
| `sortKey` | `string` | The sort key bytes excluding the terminating zero byte. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.IsNormalized

**Versions:** Forever, Retail `[FR---]`

```lua
isNormalized = C_Intl.IsNormalized(text, form)
```

> Tests if the string is normalized according to the specified normalization form.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text checked against the requested normalization form. |
| `form` | [`NormalizationForm`](IntlSharedTypes.md#normalizationform) | The normalization form to test against. |

| Return | Type | Notes |
|---|---|---|
| `isNormalized` | `bool` | True if the string is normalized according to the specified form. |

Flags: `SecretArguments=AllowedWhenTainted`

### C_Intl.Length

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.Length(text)
```

> Counts character break boundaries in UTF-8 text.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text counted by character break iteration. |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` | The number of character boundaries minus the initial boundary. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.Normalize

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.Normalize(text, form)
```

> Writes the normalized form of the source string to the destination string.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text that is normalized. |
| `form` | [`NormalizationForm`](IntlSharedTypes.md#normalizationform) | The normalization form to write. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The normalized form of the source string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.ParseCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.ParseCurrency(text)
```

> Parses an entire localized currency string into a double amount and ISO 4217 currency code.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The localized currency text to parse for both amount and ISO 4217 code. |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CurrencyParseResult`](IntlSharedTypes.md#currencyparseresult) | The numeric amount and ISO 4217 currency code parsed from the localized currency text. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.ParseNumber

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.ParseNumber(text, style)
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

### C_Intl.SelectPlural

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.SelectPlural(number, pluralType)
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

### C_Intl.ToLower

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.ToLower(text)
```

> Lowercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are lowercased. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The lowercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.ToTitle

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.ToTitle(text)
```

> Titlecases a string using titlecase positions determined by the default Unicode algorithm.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose titlecase positions are mapped. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The titlecased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.ToUpper

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.ToUpper(text)
```

> Uppercases the characters in a string; casing is locale-dependent and context-sensitive.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text whose characters are uppercased. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The uppercased string, which may be longer or shorter than the original. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.TransformLocale

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.TransformLocale(transform)
```

> Applies a locale transform to the current locale and returns the transformed locale string.

| Argument | Type | Notes |
|---|---|---|
| `transform` | [`LocaleTransform`](IntlSharedTypes.md#localetransform) | The locale transform to apply. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The transformed locale string. |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Intl.Transliterate

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Intl.Transliterate(text, transliteratorID)
```

> Opens a system transliterator by ID and transliterates the text in place.

| Argument | Type | Notes |
|---|---|---|
| `text` | `cstring` | The UTF-8 text converted by the opened transliterator. |
| `transliteratorID` | `cstring` | A registered transliterator ID, such as a source-target system transliterator. |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` | The UTF-8 text after transliterator rules are applied. |

Flags: `MayReturnNothing`, `TransliteratorAllowed`, `SecretArguments=AllowedWhenTainted`

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `TransliteratorAllowed` | Precondition | ReturnNothing | ✓ | ✓ | · | · | · |
