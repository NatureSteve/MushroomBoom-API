# DelvesConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DelvesConstants
- **Source file(s):** `DelvesConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CompanionConfigSlotTypes

Lua: `Enum.CompanionConfigSlotTypes`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Role` | 0 |
| `Utility` | 1 |
| `Combat` | 2 |
| `Flavor` | 3 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Role` | 0 |
| `Utility` | 1 |
| `Combat` | 2 |

### CurioRarity

Lua: `Enum.CurioRarity`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Common` | 1 |
| `Uncommon` | 2 |
| `Rare` | 3 |
| `Epic` | 4 |
| `EpicTier2` | 5 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Common` | 1 |
| `Uncommon` | 2 |
| `Rare` | 3 |
| `Epic` | 4 |

### DelveAssistActionData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `assistedPlayer` | `string` |  |
| `mapName` | `cstring?` |  |
| `creatureName` | `cstring?` |  |
| `receivedSpellID` | `number?` |  |
| `assistAction` | [`AssistActionType`](AsyncAssistActionsConstants.md#assistactiontype) |  |

### DelvesConsts

*Constants* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Type | Value |
|---|---|---|
| `DELVES_MIN_PLAYER_LEVEL_CONTENT_TUNING_ID` | `number` | `2677` |
| `DELVES_NORMAL_KEY_CURRENCY_ID` | `number` | `3028` |
| `DELVES_COMPANION_INFO_SELECTION_CHARACTER_DATA_ELEMENT_ID` | `number` | `13` |
| `DELVES_COMPANION_TOOLTIP_WIDGET_SET_ID` | `number` | `1331` |
| `DELVES_COMPANION_BRANN_CREATURE_ID` | `number` | `210759` |
| `DELVES_COMPANION_VALEERA_CREATURE_ID` | `number` | `248567` |

**In Era, TBC, MoP:**

| Name | Type | Value |
|---|---|---|
| `DELVES_MIN_PLAYER_LEVEL_CONTENT_TUNING_ID` | `number` | `2677` |
| `DELVES_NORMAL_KEY_CURRENCY_ID` | `number` | `3028` |
| `DELVES_COMPANION_INFO_SELECTION_CHARACTER_DATA_ELEMENT_ID` | `number` | `13` |
| `DELVES_COMPANION_TOOLTIP_WIDGET_SET_ID` | `number` | `1331` |

### PlayerCompanionInfoFlags

Lua: `Enum.PlayerCompanionInfoFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IgnoreSeasonInScenarios` | 1 |

### TieredEntranceConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_TIER_LEVEL` | `number` | `1` |
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_MAP_ID` | `number` | `3` |
| `TIERED_ENTRANCE_TIER_SCORE_VALUE_PLAYER_CONDITION_ID` | `number` | `6` |
| `TIERED_ENTRANCE_INFO_WORLD_TIER_DIFFICULTY_CHARACTER_ELEMENT_ID` | `number` | `522` |

### TieredEntranceTierFlag

Lua: `Enum.TieredEntranceTierFlag`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `IsLFG` | 1 |
| `DisableTraitSystem` | 2 |

### TieredEntranceType

Lua: `Enum.TieredEntranceType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Delve` | 1 |
| `Sites` | 2 |
| `WorldTier` | 3 |
| `Lairs` | 4 |
| `Placeholder_5` | 5 |
| `Placeholder_6` | 6 |

**In Retail:**

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Delve` | 1 |
| `Sites` | 2 |
| `WorldTier` | 3 |
| `Lairs` | 4 |
| `Placeholder_5` | 5 |
| `Tale` | 6 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Delve` | 1 |
| `Sites` | 2 |
| `WorldTier` | 3 |

### WorldTierDifficulty

Lua: `Enum.WorldTierDifficulty`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Normal` | 1 |
| `Heroic` | 2 |
| `Mythic` | 3 |
