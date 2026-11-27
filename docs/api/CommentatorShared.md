# CommentatorShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CommentatorShared
- **Source file(s):** `CommentatorSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### TrackedSpellCategory

Lua: `Enum.TrackedSpellCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Offensive` | 1 |
| `Defensive` | 2 |
| `Debuff` | 3 |
| `RacialAbility` | 4 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresActiveCommentator` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresCommentator` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
