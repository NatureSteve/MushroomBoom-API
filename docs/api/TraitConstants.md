# TraitConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TraitConstants
- **Source file(s):** `TraitConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### NodeOpFailureReason

Lua: `Enum.NodeOpFailureReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `MissingEdgeConnection` | 1 |
| `RequiredForEdge` | 2 |
| `MissingRequiredEdge` | 3 |
| `HasMutuallyExclusiveEdge` | 4 |
| `NotEnoughSourcedCurrencySpent` | 5 |
| `NotEnoughCurrencySpent` | 6 |
| `NotEnoughGoldSpent` | 7 |
| `MissingAchievement` | 8 |
| `MissingQuest` | 9 |
| `WrongSpec` | 10 |
| `WrongSelection` | 11 |
| `MaxRank` | 12 |
| `DataError` | 13 |
| `NotEnoughSourcedCurrency` | 14 |
| `NotEnoughCurrency` | 15 |
| `NotEnoughGold` | 16 |
| `SameSelection` | 17 |
| `NodeNotFound` | 18 |
| `EntryNotFound` | 19 |
| `RequiredForCondition` | 20 |
| `WrongTreeID` | 21 |
| `LevelTooLow` | 22 |
| `TreeFlaggedNoRefund` | 23 |
| `NodeNeverPurchasable` | 24 |
| `AccountDataNoMatch` | 25 |
| `NotEnoughRanksInEntry` | 26 |

### RespecType

Lua: `Enum.RespecType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Talents` | 0 |
| `Glyphs` | 1 |
| `SetPrimarySpecialization` | 2 |
| `PetTalents` | 3 |
| `Legacy` | 4 |
| `Specialization` | 5 |

### SharedStringFlag

Lua: `Enum.SharedStringFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `InternalOnly` | 1 |

### TraitCombatConfigFlags

Lua: `Enum.TraitCombatConfigFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `ActiveForSpec` | 1 |
| `StarterBuild` | 2 |
| `SharedActionBars` | 4 |
| `SecondarySpec` | 8 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `ActiveForSpec` | 1 |
| `StarterBuild` | 2 |
| `SharedActionBars` | 4 |

### TraitCondFlag

Lua: `Enum.TraitCondFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `IsGate` | 1 |
| `IsAlwaysMet` | 2 |
| `IsSufficient` | 4 |

**In Retail:**

| Name | Value |
|---|---|
| `IsGate` | 1 |
| `IsAlwaysMet` | 2 |
| `IsSufficient` | 4 |
| `SuppressGrantIfPurchased` | 8 |

### TraitConditionType

Lua: `Enum.TraitConditionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Available` | 0 |
| `Visible` | 1 |
| `Granted` | 2 |
| `Increased` | 3 |
| `DisplayError` | 4 |
| `RanksAllowed` | 5 |

### TraitConfigDbState

Lua: `Enum.TraitConfigDbState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Ready` | 0 |
| `Created` | 1 |
| `Removed` | 2 |
| `Deleted` | 3 |

### TraitConfigType

Lua: `Enum.TraitConfigType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Combat` | 1 |
| `Profession` | 2 |
| `Generic` | 3 |
| `CamelotCombat` | 4 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Combat` | 1 |
| `Profession` | 2 |
| `Generic` | 3 |

### TraitConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `MAX_COMBAT_TRAIT_CONFIGS` | `number` | `40` |
| `COMMIT_COMBAT_TRAIT_CONFIG_CHANGES_SPELL_ID` | `number` | `384255` |
| `INSPECT_TRAIT_CONFIG_ID` | `number` | `-1` |
| `STARTER_BUILD_TRAIT_CONFIG_ID` | `number` | `-2` |
| `VIEW_TRAIT_CONFIG_ID` | `number` | `-3` |

### TraitCurrencyFlag

Lua: `Enum.TraitCurrencyFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ShowQuantityAsSpent` | 1 |
| `TraitSourcedShowMax` | 2 |
| `UseClassIcon` | 4 |
| `UseSpecIcon` | 8 |

### TraitCurrencyType

Lua: `Enum.TraitCurrencyType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Gold` | 0 |
| `CurrencyTypesBased` | 1 |
| `TraitSourced` | 2 |
| `TraitSourcedPlayerDataElement` | 3 |

### TraitDefinitionSubType

Lua: `Enum.TraitDefinitionSubType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DragonflightRed` | 0 |
| `DragonflightBlue` | 1 |
| `DragonflightGreen` | 2 |
| `DragonflightBronze` | 3 |
| `DragonflightBlack` | 4 |

### TraitEdgeType

Lua: `Enum.TraitEdgeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `VisualOnly` | 0 |
| `DeprecatedRankConnection` | 1 |
| `SufficientForAvailability` | 2 |
| `RequiredForAvailability` | 3 |
| `MutuallyExclusive` | 4 |
| `DeprecatedSelectionOption` | 5 |

### TraitEdgeVisualStyle

Lua: `Enum.TraitEdgeVisualStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Straight` | 1 |

### TraitNodeEntryType

Lua: `Enum.TraitNodeEntryType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `SpendHex` | 0 |
| `SpendSquare` | 1 |
| `SpendCircle` | 2 |
| `SpendSmallCircle` | 3 |
| `DeprecatedSelect` | 4 |
| `DragAndDrop` | 5 |
| `SpendDiamond` | 6 |
| `ProfPath` | 7 |
| `ProfPerk` | 8 |
| `ProfPathUnlock` | 9 |
| `RedButton` | 10 |
| `ArmorSet` | 11 |
| `SpendInfinite` | 12 |
| `SpendCapstoneCircle` | 13 |
| `SpendCapstoneSquare` | 14 |

### TraitNodeFlag

Lua: `Enum.TraitNodeFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ShowMultipleIcons` | 1 |
| `NeverPurchasable` | 2 |
| `TestPositionLocked` | 4 |
| `TestGridPositioned` | 8 |
| `ActiveAtFirstRank` | 16 |
| `ShowExpandedSelection` | 32 |
| `HideMaxRank` | 64 |
| `HighestChosenRank` | 128 |
| `ShowTierTrack` | 256 |

### TraitNodeGroupFlag

Lua: `Enum.TraitNodeGroupFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AvailableByDefault` | 1 |

### TraitNodeType

Lua: `Enum.TraitNodeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Single` | 0 |
| `Tiered` | 1 |
| `Selection` | 2 |
| `SubTreeSelection` | 3 |

### TraitPointsOperationType

Lua: `Enum.TraitPointsOperationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | -1 |
| `Set` | 0 |
| `Multiply` | 1 |

### TraitSystemFlag

Lua: `Enum.TraitSystemFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AllowMultipleLoadoutsPerTree` | 1 |
| `ShowSpendConfirmation` | 2 |
| `AllowEditInCombat` | 4 |
| `AllowEditInChallengeMode` | 8 |

### TraitSystemVariationType

Lua: `Enum.TraitSystemVariationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Spec` | 1 |

### TraitTreeFlag

Lua: `Enum.TraitTreeFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CannotRefund` | 1 |
| `HideSingleRankNumbers` | 2 |

### TraitVendorResetFailureReason

Lua: `Enum.TraitVendorResetFailureReason`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `DataError` | 1 |
| `ClassPointDeficit` | 2 |
