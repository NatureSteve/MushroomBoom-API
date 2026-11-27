# NumericRuleFormatterShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** NumericRuleFormatterShared
- **Source file(s):** `NumericRuleFormatterSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### NumericRuleFormatBreakpoint

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `threshold` | `number` | Minimum input value that this rule applies to. |
| `step` | `number?` | If specified, the input value is rounded to multiples of this step before processing. |
| `rounding` | [`NumericRuleFormatRounding`](#numericruleformatrounding) | default `Nearest`; If specified, the rounding mode to apply to the step. |
| `min` | `number?` | If specified, clamps the input value to this value if lesser after rounding. |
| `max` | `number?` | If specified, clamps the input value to this value if greater after rounding. |
| `format` | `string` | The format string to apply at this threshold. If no components are specified, this can include at-most one numeric format specifier - else, should contain an equal number of format specifiers to elements in the components array. |
| `components` | [`NumericRuleFormatComponent[]?`](#numericruleformatcomponent) | Vector of component descriptions for this rule. |

### NumericRuleFormatComponent

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `div` | `number?` | If specified, divide the value by this amount and use the resulting quotient. This is applied before modulo division. |
| `mod` | `number?` | If specified, divide the value by this amount and use the resulting remainder. This is applied after quotient division. |
| `step` | `number?` | If specified, round the value to multiples of this step. This is applied after all division. |
| `rounding` | [`NumericRuleFormatRounding`](#numericruleformatrounding) | default `Nearest`; If specified, rounding mode to apply to the step. |

### NumericRuleFormatRounding

Lua: `Enum.NumericRuleFormatRounding`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Nearest` | 0 |
| `Up` | 1 |
| `Down` | 2 |
