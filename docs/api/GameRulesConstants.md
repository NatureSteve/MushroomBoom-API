# GameRulesConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GameRulesConstants
- **Source file(s):** `GameRulesConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### EventRealmQueues

Lua: `Enum.EventRealmQueues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PlunderstormSolo` | 1 |
| `PlunderstormDuo` | 2 |
| `PlunderstormTrio` | 4 |
| `PlunderstormTraining` | 8 |

### GameRuleFlags

Lua: `Enum.GameRuleFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AllowClient` | 1 |
| `RequiresDefault` | 2 |

### GameRuleType

Lua: `Enum.GameRuleType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Int` | 0 |
| `Float` | 1 |
| `Bool` | 2 |

### RewardsShopFlags

Lua: `Enum.RewardsShopFlags`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Enabled` | 1 |
