# IntlSharedTypes

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** IntlSharedTypes
- **Source file(s):** `IntlSharedTypesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### BreakType

Lua: `Enum.BreakType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Character` | 0 |
| `Word` | 1 |
| `Sentence` | 2 |
| `Line` | 3 |

### CharacterProperties

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `codePoint` | `number` | The Unicode code point tested for character properties. |
| `isAlphabetic` | `bool` | True if the code point is a letter character with general category L. |
| `isDigit` | `bool` | True if the code point is a digit character with general category Nd. |
| `isWhitespace` | `bool` | True if the code point has the Unicode White_Space property. |
| `generalCategory` | `string` | The short Unicode property value name for the code point's general category. |
| `scriptCode` | `string` | The short ISO 15924 script code for the code point's script. |
| `blockCode` | `string` | The short Unicode property value name for the code point's block. |

> Unicode property values for the first code point in a string.
### CollationStrength

Lua: `Enum.CollationStrength`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Primary` | 0 |
| `Secondary` | 1 |
| `Tertiary` | 2 |
| `Quaternary` | 3 |
| `Identical` | 4 |

### CurrencyNameStyle

Lua: `Enum.CurrencyNameStyle`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Symbol` | 0 |
| `NarrowSymbol` | 1 |
| `Long` | 2 |
| `FormalSymbol` | 3 |
| `VariantSymbol` | 4 |

### CurrencyParseResult

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` | The numeric amount parsed by the currency parser. |
| `currencyCode` | `string` | The ISO 4217 currency code parsed alongside the amount. |

> A parsed numeric amount and currency from a localized currency string.
### DateTimeStyle

Lua: `Enum.DateTimeStyle`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Short` | 1 |
| `Medium` | 2 |
| `Long` | 3 |
| `Full` | 4 |

### LocaleTransform

Lua: `Enum.LocaleTransform`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Canonicalize` | 0 |
| `AddLikelySubtags` | 1 |
| `RemoveLikelySubtags` | 2 |
| `Language` | 3 |
| `Script` | 4 |
| `Region` | 5 |
| `Variant` | 6 |
| `ParentLocale` | 7 |

### NormalizationForm

Lua: `Enum.NormalizationForm`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Nfc` | 0 |
| `Nfd` | 1 |
| `Nfkc` | 2 |
| `Nfkd` | 3 |

### NumberStyle

Lua: `Enum.NumberStyle`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Decimal` | 0 |
| `Integer` | 1 |
| `Percent` | 2 |
| `Currency` | 3 |

### PluralType

Lua: `Enum.PluralType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Cardinal` | 0 |
| `Ordinal` | 1 |
