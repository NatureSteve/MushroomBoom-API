# C_Tutorial

- **Present in:** all flavors
- **Namespace:** `C_Tutorial` (functions are called as `C_Tutorial.Name(...)`)
- **Blizzard system name(s):** Tutorial
- **Source file(s):** `TutorialDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbandonTutorialArea](#c_tutorialabandontutorialarea) | ✓ | ✓ | · | · | · |
| [GetCombatEventInfo](#c_tutorialgetcombateventinfo) | ✓ | ✓ | · | · | · |
| [ReturnToTutorialArea](#c_tutorialreturntotutorialarea) | ✓ | ✓ | · | · | · |
| [SendTutorialStartButtonTelem](#c_tutorialsendtutorialstartbuttontelem) | ✓ | ✓ | · | · | · |

### C_Tutorial.AbandonTutorialArea

**Versions:** Forever, Retail `[FR---]`

```lua
C_Tutorial.AbandonTutorialArea()
```

### C_Tutorial.GetCombatEventInfo

**Versions:** Forever, Retail `[FR---]`

```lua
C_Tutorial.GetCombatEventInfo()
```

Flags: `RequireNPERestricted`

### C_Tutorial.ReturnToTutorialArea

**Versions:** Forever, Retail `[FR---]`

```lua
C_Tutorial.ReturnToTutorialArea()
```

### C_Tutorial.SendTutorialStartButtonTelem

**Versions:** Forever, Retail `[FR---]`

```lua
C_Tutorial.SendTutorialStartButtonTelem(skipTutorial)
```

| Argument | Type | Notes |
|---|---|---|
| `skipTutorial` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LEAVING_TUTORIAL_AREA](#leaving_tutorial_area) | ✓ | ✓ | · | · | · |
| [NPE_TUTORIAL_UPDATE](#npe_tutorial_update) | ✓ | ✓ | · | · | · |
| [TUTORIAL_COMBAT_EVENT](#tutorial_combat_event) | ✓ | ✓ | · | · | · |
| [TUTORIAL_HIGHLIGHT_SPELL](#tutorial_highlight_spell) | ✓ | ✓ | · | · | · |
| [TUTORIAL_TRIGGER](#tutorial_trigger) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TUTORIAL_UNHIGHLIGHT_SPELL](#tutorial_unhighlight_spell) | ✓ | ✓ | · | · | · |

### LEAVING_TUTORIAL_AREA

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### NPE_TUTORIAL_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### TUTORIAL_COMBAT_EVENT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`, `RequireNPERestricted`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` is refused.**

### TUTORIAL_HIGHLIGHT_SPELL

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `tutorialGlobalStringTag` | `cstring` |  |

Flags: `SynchronousEvent`

### TUTORIAL_TRIGGER

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `tutorialIndex` | `number` |  |
| `forceShow` | `bool` |  |

Flags: `SynchronousEvent`

### TUTORIAL_UNHIGHLIGHT_SPELL

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### FrameTutorialAccount

Lua: `Enum.FrameTutorialAccount`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `HudRevampBagChanges` | 1 |
| `PerksProgramActivitiesIntro` | 2 |
| `EditModeManager` | 3 |
| `TransmogSetsTab` | 4 |
| `MountCollectionDragonriding` | 5 |
| `LFGList` | 6 |
| `HeirloomJournalLevel` | 7 |
| `TimerunnersAdvantage` | 8 |
| `AccountWideReputation` | 9 |
| `TransferableCurrencies` | 10 |
| `BindToAccountUntilEquip` | 11 |
| `CompletedQuestsFilter` | 12 |
| `CompletedQuestsFilterSeen` | 13 |
| `ConcentrationCurrency` | 14 |
| `MapLegendOpened` | 15 |
| `NpcCraftingOrders` | 16 |
| `NpcCraftingOrderCreateButton` | 17 |
| `NpcCraftingOrderTabNew` | 18 |
| `LocalStoriesFilterSeen` | 19 |
| `EventSchedulerTabSeen` | 20 |
| `AssistedCombatRotationDragSpell` | 21 |
| `AssistedCombatRotationActionButton` | 22 |
| `HousingDecorCleanup` | 23 |
| `HousingDecorPlace` | 24 |
| `HousingDecorClippingGrid` | 25 |
| `HousingDecorCustomization` | 26 |
| `HousingDecorLayout` | 27 |
| `HousingHouseFinderMap` | 28 |
| `HousingHouseFinderVisitHouse` | 29 |
| `HousingItemAcquisition` | 30 |
| `HousingNewPip` | 31 |
| `PerksProgramActivitiesOpen` | 32 |
| `EnconterJournalTutorialsTabSeen` | 33 |
| `HousingMarketTab` | 34 |
| `HousingTeleportButton` | 35 |
| `RPETalentStarterBuild` | 36 |
| `HousingInvalidCollision` | 37 |
| `HousingModesUnlocked` | 38 |
| `HousingExpertMode` | 39 |
| `HousingCleanupMode` | 40 |
| `TransmogOutfits` | 41 |
| `TransmogSets` | 42 |
| `TransmogCustomSets` | 43 |
| `TransmogSituations` | 44 |
| `TransmogWeaponOptions` | 45 |
| `TransmogTrialOfStyle` | 46 |
| `TransmogCustomSetsMigration` | 47 |
| `HousingEndeavorsTabSeen` | 48 |
| `RunesOfPower` | 49 |
| `HousingPetBeds` | 50 |
| `Reserved1` | 51 |

**In Retail:**

| Name | Value |
|---|---|
| `HudRevampBagChanges` | 1 |
| `PerksProgramActivitiesIntro` | 2 |
| `EditModeManager` | 3 |
| `TransmogSetsTab` | 4 |
| `MountCollectionDragonriding` | 5 |
| `LFGList` | 6 |
| `HeirloomJournalLevel` | 7 |
| `TimerunnersAdvantage` | 8 |
| `AccountWideReputation` | 9 |
| `TransferableCurrencies` | 10 |
| `BindToAccountUntilEquip` | 11 |
| `CompletedQuestsFilter` | 12 |
| `CompletedQuestsFilterSeen` | 13 |
| `ConcentrationCurrency` | 14 |
| `MapLegendOpened` | 15 |
| `NpcCraftingOrders` | 16 |
| `NpcCraftingOrderCreateButton` | 17 |
| `NpcCraftingOrderTabNew` | 18 |
| `LocalStoriesFilterSeen` | 19 |
| `EventSchedulerTabSeen` | 20 |
| `AssistedCombatRotationDragSpell` | 21 |
| `AssistedCombatRotationActionButton` | 22 |
| `HousingDecorCleanup` | 23 |
| `HousingDecorPlace` | 24 |
| `HousingDecorClippingGrid` | 25 |
| `HousingDecorCustomization` | 26 |
| `HousingDecorLayout` | 27 |
| `HousingHouseFinderMap` | 28 |
| `HousingHouseFinderVisitHouse` | 29 |
| `HousingItemAcquisition` | 30 |
| `HousingNewPip` | 31 |
| `PerksProgramActivitiesOpen` | 32 |
| `EnconterJournalTutorialsTabSeen` | 33 |
| `HousingMarketTab` | 34 |
| `HousingTeleportButton` | 35 |
| `RPETalentStarterBuild` | 36 |
| `HousingInvalidCollision` | 37 |
| `HousingModesUnlocked` | 38 |
| `HousingExpertMode` | 39 |
| `HousingCleanupMode` | 40 |
| `TransmogOutfits` | 41 |
| `TransmogSets` | 42 |
| `TransmogCustomSets` | 43 |
| `TransmogSituations` | 44 |
| `TransmogWeaponOptions` | 45 |
| `TransmogTrialOfStyle` | 46 |
| `TransmogCustomSetsMigration` | 47 |
| `HousingEndeavorsTabSeen` | 48 |
| `RunesOfPower` | 49 |
| `HousingPetBeds` | 50 |
| `Reserved1` | 51 |
| `Reserved2` | 52 |
| `Reserved3` | 53 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HudRevampBagChanges` | 1 |
| `PerksProgramActivitiesIntro` | 2 |
| `EditModeManager` | 3 |
| `TransmogSetsTab` | 4 |
| `MountCollectionDragonriding` | 5 |
| `LFGList` | 6 |
| `HeirloomJournalLevel` | 7 |
| `TimerunnersAdvantage` | 8 |
| `AccountWideReputation` | 9 |
| `TransferableCurrencies` | 10 |
| `BindToAccountUntilEquip` | 11 |
| `CompletedQuestsFilter` | 12 |
| `CompletedQuestsFilterSeen` | 13 |
| `ConcentrationCurrency` | 14 |
| `MapLegendOpened` | 15 |
| `NpcCraftingOrders` | 16 |
| `NpcCraftingOrderCreateButton` | 17 |
| `NpcCraftingOrderTabNew` | 18 |
| `LocalStoriesFilterSeen` | 19 |
| `EventSchedulerTabSeen` | 20 |
| `AssistedCombatRotationDragSpell` | 21 |
| `AssistedCombatRotationActionButton` | 22 |
| `HousingDecorCleanup` | 23 |
| `HousingDecorPlace` | 24 |
| `HousingDecorClippingGrid` | 25 |
| `HousingDecorCustomization` | 26 |
| `HousingDecorLayout` | 27 |
| `HousingHouseFinderMap` | 28 |
| `HousingHouseFinderVisitHouse` | 29 |
| `HousingItemAcquisition` | 30 |
| `HousingNewPip` | 31 |
| `PerksProgramActivitiesOpen` | 32 |
| `EnconterJournalTutorialsTabSeen` | 33 |
| `HousingMarketTab` | 34 |
| `HousingTeleportButton` | 35 |
| `RPETalentStarterBuild` | 36 |
| `HousingInvalidCollision` | 37 |
| `HousingModesUnlocked` | 38 |
| `HousingExpertMode` | 39 |
| `HousingCleanupMode` | 40 |
| `TransmogOutfits` | 41 |
| `TransmogSets` | 42 |
| `TransmogCustomSets` | 43 |
| `TransmogSituations` | 44 |
| `TransmogWeaponOptions` | 45 |
| `TransmogTrialOfStyle` | 46 |
| `TransmogCustomSetsMigration` | 47 |
| `HousingEndeavorsTabSeen` | 48 |
| `RunesOfPower` | 49 |

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequireNPERestricted` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
