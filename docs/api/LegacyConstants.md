# LegacyConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LegacyConstants
- **Source file(s):** `LegacyConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### LegacyConsts

*Constants* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Name | Type | Value |
|---|---|---|
| `LEGACY_REWARD_TRACK_FACTION_ID` | `number` | `2802` |
| `LEGACY_POINTS_TRAIT_CURRENCY_ID` | `number` | `4225` |
| `LEGACY_TREE_PROFESSIONS_ID` | `number` | `1187` |
| `LEGACY_TREE_ADVENTURE_ID` | `number` | `1188` |
| `LEGACY_TREE_PROGRESSION_ID` | `number` | `1189` |
| `LEGACY_TREE_ADVENTURE_TALENTED_NODE_ID` | `number` | `110298` |
| `LEGACY_DEFAULT_CATEGORY_WARRIOR` | `number` | `15585` |
| `LEGACY_DEFAULT_CATEGORY_PALADIN` | `number` | `15580` |
| `LEGACY_DEFAULT_CATEGORY_HUNTER` | `number` | `15578` |
| `LEGACY_DEFAULT_CATEGORY_ROGUE` | `number` | `15582` |
| `LEGACY_DEFAULT_CATEGORY_PRIEST` | `number` | `15581` |
| `LEGACY_DEFAULT_CATEGORY_SHAMAN` | `number` | `15583` |
| `LEGACY_DEFAULT_CATEGORY_MAGE` | `number` | `15579` |
| `LEGACY_DEFAULT_CATEGORY_WARLOCK` | `number` | `15584` |
| `LEGACY_DEFAULT_CATEGORY_DRUID` | `number` | `15577` |

**In Retail:**

| Name | Type | Value |
|---|---|---|
| `LEGACY_REWARD_TRACK_FACTION_ID` | `number` | `2802` |
| `LEGACY_POINTS_TRAIT_CURRENCY_ID` | `number` | `4225` |
| `LEGACY_REWARD_MAX_LEGACY_POINTS` | `number` | `90` |
| `LEGACY_REWARD_TEXTURE_KIT_ID` | `number` | `5578` |
| `LEGACY_REWARD_GLOBAL_COLOR_ID` | `number` | `296` |
| `LEGACY_TREE_PROFESSIONS_ID` | `number` | `1187` |
| `LEGACY_TREE_ADVENTURE_ID` | `number` | `1188` |
| `LEGACY_TREE_PROGRESSION_ID` | `number` | `1189` |
| `LEGACY_TREE_ADVENTURE_TALENTED_NODE_ID` | `number` | `110298` |
| `LEGACY_DEFAULT_CATEGORY_WARRIOR` | `number` | `15585` |
| `LEGACY_DEFAULT_CATEGORY_PALADIN` | `number` | `15580` |
| `LEGACY_DEFAULT_CATEGORY_HUNTER` | `number` | `15578` |
| `LEGACY_DEFAULT_CATEGORY_ROGUE` | `number` | `15582` |
| `LEGACY_DEFAULT_CATEGORY_PRIEST` | `number` | `15581` |
| `LEGACY_DEFAULT_CATEGORY_SHAMAN` | `number` | `15583` |
| `LEGACY_DEFAULT_CATEGORY_MAGE` | `number` | `15579` |
| `LEGACY_DEFAULT_CATEGORY_WARLOCK` | `number` | `15584` |
| `LEGACY_DEFAULT_CATEGORY_DRUID` | `number` | `15577` |

### LegacyRewardFlags

Lua: `Enum.LegacyRewardFlags`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Milestone` | 1 |
| `Capstone` | 2 |
| `Hidden` | 4 |
