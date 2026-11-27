# PlayerChoiceConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PlayerChoiceConstants
- **Source file(s):** `PlayerChoiceConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PlayerChoiceFlags

Lua: `Enum.PlayerChoiceFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `InfiniteRange` | 1 |
| `HideWarboardHeader` | 2 |
| `KeepOpenAfterChoice` | 4 |
| `DoNotRefresh` | 8 |
| `ShowChoicesAsList` | 16 |
| `RequiresSelection` | 32 |
| `ShowChoicesAsGrid` | 64 |
| `HideAnswerArt` | 128 |
| `ShowChoicesAsColumns` | 256 |

### PlayerChoiceLayout

Lua: `Enum.PlayerChoiceLayout`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Grid` | 1 |
| `List` | 2 |
| `Columns` | 3 |

### PlayerChoiceResponseFlags

Lua: `Enum.PlayerChoiceResponseFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `ShowAnswerDisabled` | 1 |
| `ShowArtDesaturated` | 2 |
| `ShowOptionDisabled` | 4 |
| `InvertCondition` | 8 |
| `ShowAnswerDisabledWhenConditionFails` | 16 |
| `ConsolidateWidgets` | 32 |
| `CheckmarkOnlyButton` | 64 |
| `HideButton` | 128 |
| `ShowAnswerSelected` | 256 |
