# LocalizationShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LocalizationShared
- **Source file(s):** `LocalizationSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AbbreviationDataError

Lua: `Enum.AbbreviationDataError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `InvalidBreakpoint` | 1 |
| `InvalidSignificandDivisor` | 2 |
| `InvalidFractionDivisor` | 4 |
| `NotMultipleOfTen` | 8 |

### NamePartType

Lua: `Enum.NamePartType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Firstname` | 0 |
| `Surname` | 1 |
| `Combined` | 2 |

### NumberAbbreviationBreakpoint

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `breakpoint` | `number` | Breakpoints should generally be specified as pairs, with one at the named order (1,000) with fractionDivisor = 10, and one a single order higher (eg. 10,000) with fractionDivisor = 1., This ruleset means numbers like '1234' will be abbreviated to '1.2k' and numbers like '12345' to '12k'. |
| `abbreviation` | `string` | Abbreviation name to be looked up as a global string. |
| `significandDivisor` | `number` | significandDivisor and fractionDivisor should multiply such that they become equal to a named order of magnitude, such as thousands or  millions. |
| `fractionDivisor` | `number` |  |
| `abbreviationIsGlobal` | `bool` | default `True`; Defaults to true. Set to false to skip the global string lookup and use the raw abbreviation string when formatting results |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresRestrictedAbbreviationBreakpoints` | Precondition | Error | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresValidAbbreviationBreakpoints` | Precondition | Error | ✓ | ✓ | ✓ | ✓ | ✓ |
