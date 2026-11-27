# CursorConst

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CursorConst
- **Source file(s):** `CursorConstDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CursorStyle

Lua: `Enum.CursorStyle`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Mouse` | 0 |
| `Crosshair` | 1 |

### Cursormode

Lua: `Enum.Cursormode`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `NoCursor` | 0 |
| `PointCursor` | 1 |
| `CastCursor` | 2 |
| `BuyCursor` | 3 |
| `AttackCursor` | 4 |
| `InteractCursor` | 5 |
| `SpeakCursor` | 6 |
| `InspectCursor` | 7 |
| `PickupCursor` | 8 |
| `TaxiCursor` | 9 |
| `TrainerCursor` | 10 |
| `MineCursor` | 11 |
| `SkinCursor` | 12 |
| `GatherCursor` | 13 |
| `LockCursor` | 14 |
| `MailCursor` | 15 |
| `LootAllCursor` | 16 |
| `RepairCursor` | 17 |
| `RepairnpcCursor` | 18 |
| `ItemCursor` | 19 |
| `SkinHordeCursor` | 20 |
| `SkinAllianceCursor` | 21 |
| `InnkeeperCursor` | 22 |
| `CampaignQuestCursor` | 23 |
| `CampaignQuestTurninCursor` | 24 |
| `QuestCursor` | 25 |
| `QuestRepeatableCursor` | 26 |
| `QuestTurninCursor` | 27 |
| `QuestLegendaryCursor` | 28 |
| `QuestLegendaryTurninCursor` | 29 |
| `QuestImportantCursor` | 30 |
| `QuestImportantTurninCursor` | 31 |
| `QuestMetaCursor` | 32 |
| `QuestMetaTurninCursor` | 33 |
| `QuestRecurringCursor` | 34 |
| `QuestRecurringTurninCursor` | 35 |
| `VehicleCursor` | 36 |
| `MapPinCursor` | 37 |
| `PingCursor` | 38 |
| `EnchantCursor` | 39 |
| `StablemasterCursor` | 40 |
| `PaletteCursor` | 41 |
| `BroomCursor` | 42 |
| `HoldingHandCursor` | 43 |
| `GrabbingHandCursor` | 44 |
| `UIMoveCursor` | 45 |
| `UIResizeCursor` | 46 |
| `PointErrorCursor` | 47 |
| `CastErrorCursor` | 48 |
| `BuyErrorCursor` | 49 |
| `AttackErrorCursor` | 50 |
| `InteractErrorCursor` | 51 |
| `SpeakErrorCursor` | 52 |
| `InspectErrorCursor` | 53 |
| `PickupErrorCursor` | 54 |
| `TaxiErrorCursor` | 55 |
| `TrainerErrorCursor` | 56 |
| `MineErrorCursor` | 57 |
| `SkinErrorCursor` | 58 |
| `GatherErrorCursor` | 59 |
| `LockErrorCursor` | 60 |
| `MailErrorCursor` | 61 |
| `LootAllErrorCursor` | 62 |
| `RepairErrorCursor` | 63 |
| `RepairnpcErrorCursor` | 64 |
| `ItemErrorCursor` | 65 |
| `SkinHordeErrorCursor` | 66 |
| `SkinAllianceErrorCursor` | 67 |
| `InnkeeperErrorCursor` | 68 |
| `CampaignQuestErrorCursor` | 69 |
| `CampaignQuestTurninErrorCursor` | 70 |
| `QuestErrorCursor` | 71 |
| `QuestRepeatableErrorCursor` | 72 |
| `QuestTurninErrorCursor` | 73 |
| `QuestLegendaryErrorCursor` | 74 |
| `QuestLegendaryTurninErrorCursor` | 75 |
| `QuestImportantErrorCursor` | 76 |
| `QuestImportantTurninErrorCursor` | 77 |
| `QuestMetaErrorCursor` | 78 |
| `QuestMetaTurninErrorCursor` | 79 |
| `QuestRecurringErrorCursor` | 80 |
| `QuestRecurringTurninErrorCursor` | 81 |
| `VehicleErrorCursor` | 82 |
| `MapPinErrorCursor` | 83 |
| `PingErrorCursor` | 84 |
| `EnchantErrorCursor` | 85 |
| `StablemasterErrorCursor` | 86 |
| `PaletteErrorCursor` | 87 |
| `BroomErrorCursor` | 88 |
| `HoldingHandErrorCursor` | 89 |
| `GrabbingHandErrorCursor` | 90 |
| `CustomCursor` | 91 |

### UICursorType

Lua: `Enum.UICursorType`

*Enumeration* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Name | Value |
|---|---|
| `Default` | 0 |
| `Item` | 1 |
| `Money` | 2 |
| `Spell` | 3 |
| `PetAction` | 4 |
| `Merchant` | 5 |
| `ActionBar` | 6 |
| `Macro` | 7 |
| `AmmoObsolete` | 8 |
| `Pet` | 9 |
| `GuildBank` | 10 |
| `GuildBankMoney` | 11 |
| `EquipmentSet` | 12 |
| `Currency` | 13 |
| `Flyout` | 14 |
| `VoidItem` | 15 |
| `BattlePet` | 16 |
| `Mount` | 17 |
| `Toy` | 18 |
| `ConduitCollectionItem` | 19 |
| `PerksProgramVendorItem` | 20 |
| `Outfit` | 21 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Default` | 0 |
| `Item` | 1 |
| `Money` | 2 |
| `Spell` | 3 |
| `PetAction` | 4 |
| `Merchant` | 5 |
| `ActionBar` | 6 |
| `Macro` | 7 |
| `Ammo` | 8 |
| `Pet` | 9 |
| `GuildBank` | 10 |
| `GuildBankMoney` | 11 |
| `EquipmentSet` | 12 |
| `Currency` | 13 |
| `Flyout` | 14 |
| `VoidItem` | 15 |
| `BattlePet` | 16 |
| `Mount` | 17 |
| `Toy` | 18 |
| `ConduitCollectionItem` | 19 |
| `PerksProgramVendorItem` | 20 |
| `Outfit` | 21 |

### WoWClientCursorSize

Lua: `Enum.WoWClientCursorSize`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Standard` | 0 |
| `Medium` | 1 |
| `Large` | 2 |
| `ExtraLarge` | 3 |
| `Massive` | 4 |

### WorldCursorAnchorType

Lua: `Enum.WorldCursorAnchorType`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Default` | 1 |
| `Cursor` | 2 |
| `Nameplate` | 3 |
