# UnitAuraShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UnitAuraShared
- **Source file(s):** `UnitAuraSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### UnitAuraSortDirection

Lua: `Enum.UnitAuraSortDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Normal` | 0 |
| `Reverse` | 1 |

### UnitAuraSortRule

Lua: `Enum.UnitAuraSortRule`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Unsorted` | 0 |
| `Default` | 1 |
| `BigDefensive` | 2 |
| `Expiration` | 3 |
| `ExpirationOnly` | 4 |
| `Name` | 5 |
| `NameOnly` | 6 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresValidUnitAuraInstance` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
