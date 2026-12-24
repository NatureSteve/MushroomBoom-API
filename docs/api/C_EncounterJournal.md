# C_EncounterJournal

- **Present in:** all flavors
- **Namespace:** `C_EncounterJournal` (functions are called as `C_EncounterJournal.Name(...)`)
- **Blizzard system name(s):** EncounterJournal
- **Source file(s):** `EncounterJournalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetBaseDifficultyID](#c_encounterjournalgetbasedifficultyid) | ✓ | ✓ | · | · | · |
| [GetDungeonEntrancesForMap](#c_encounterjournalgetdungeonentrancesformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEncounterJournalLink](#c_encounterjournalgetencounterjournallink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEncountersOnMap](#c_encounterjournalgetencountersonmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInstanceForGameMap](#c_encounterjournalgetinstanceforgamemap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLootInfo](#c_encounterjournalgetlootinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLootInfoByIndex](#c_encounterjournalgetlootinfobyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSectionIconFlags](#c_encounterjournalgetsectioniconflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSectionInfo](#c_encounterjournalgetsectioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSlotFilter](#c_encounterjournalgetslotfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [InitalizeSelectedTier](#c_encounterjournalinitalizeselectedtier) | ✓ | ✓ | · | · | · |
| [InstanceHasDifficultyID](#c_encounterjournalinstancehasdifficultyid) | ✓ | ✓ | · | · | · |
| [InstanceHasLoot](#c_encounterjournalinstancehasloot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEncounterComplete](#c_encounterjournalisencountercomplete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnClose](#c_encounterjournalonclose) | ✓ | ✓ | · | · | · |
| [OnOpen](#c_encounterjournalonopen) | ✓ | ✓ | · | · | · |
| [ResetSlotFilter](#c_encounterjournalresetslotfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPreviewMythicPlusLevel](#c_encounterjournalsetpreviewmythicpluslevel) | ✓ | ✓ | · | · | · |
| [SetPreviewPvpTier](#c_encounterjournalsetpreviewpvptier) | ✓ | ✓ | · | · | · |
| [SetSlotFilter](#c_encounterjournalsetslotfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTab](#c_encounterjournalsettab) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartArathiRPE](#c_encounterjournalstartarathirpe) | ✓ | ✓ | · | · | · |

### C_EncounterJournal.GetBaseDifficultyID

**Versions:** Forever, Retail `[FR---]`

```lua
baseDifficultyID = C_EncounterJournal.GetBaseDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `baseDifficultyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetDungeonEntrancesForMap

**Versions:** all flavors `[FRETM]`

```lua
dungeonEntrances = C_EncounterJournal.GetDungeonEntrancesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `dungeonEntrances` | [`DungeonEntranceMapInfo[]`](#dungeonentrancemapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetEncounterJournalLink

**Versions:** all flavors `[FRETM]`

```lua
link = C_EncounterJournal.GetEncounterJournalLink(linkType, ID, displayText, difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `linkType` | [`JournalLinkTypes`](EncounterJournalConstants.md#journallinktypes) |  |
| `ID` | `number` |  |
| `displayText` | `string` |  |
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetEncountersOnMap

**Versions:** all flavors `[FRETM]`

```lua
encounters = C_EncounterJournal.GetEncountersOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `encounters` | [`EncounterJournalMapEncounterInfo[]`](#encounterjournalmapencounterinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetInstanceForGameMap

**Versions:** all flavors `[FRETM]`

```lua
journalInstanceID = C_EncounterJournal.GetInstanceForGameMap(mapID)
```

> GameMap as opposed to UIMap since we use a mapID not a uiMapID.

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `journalInstanceID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetLootInfo

**Versions:** all flavors `[FRETM]`

```lua
itemInfo = C_EncounterJournal.GetLootInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemInfo` | [`EncounterJournalItemInfo`](#encounterjournaliteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetLootInfoByIndex

**Versions:** all flavors `[FRETM]`

```lua
itemInfo = C_EncounterJournal.GetLootInfoByIndex(index, encounterIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `encounterIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `itemInfo` | [`EncounterJournalItemInfo`](#encounterjournaliteminfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSectionIconFlags

**Versions:** all flavors `[FRETM]`

```lua
iconFlags = C_EncounterJournal.GetSectionIconFlags(sectionID)
```

> Represents the icon indices for this EJ section.  An icon index can be used to arrive at texture coordinates for specific encounter types, e.g.: EncounterJournal_SetFlagIcon

| Argument | Type | Notes |
|---|---|---|
| `sectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `iconFlags` | `number[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSectionInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_EncounterJournal.GetSectionInfo(sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `sectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`EncounterJournalSectionInfo`](#encounterjournalsectioninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.GetSlotFilter

**Versions:** all flavors `[FRETM]`

```lua
filter = C_EncounterJournal.GetSlotFilter()
```

| Return | Type | Notes |
|---|---|---|
| `filter` | [`ItemSlotFilterType`](#itemslotfiltertype) |  |

### C_EncounterJournal.InitalizeSelectedTier

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.InitalizeSelectedTier()
```

### C_EncounterJournal.InstanceHasDifficultyID

**Versions:** Forever, Retail `[FR---]`

```lua
hasDifficultyID = C_EncounterJournal.InstanceHasDifficultyID(difficultyID)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasDifficultyID` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.InstanceHasLoot

**Versions:** all flavors `[FRETM]`

```lua
hasLoot = C_EncounterJournal.InstanceHasLoot(instanceID?)
```

| Argument | Type | Notes |
|---|---|---|
| `instanceID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasLoot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.IsEncounterComplete

**Versions:** all flavors `[FRETM]`

```lua
isEncounterComplete = C_EncounterJournal.IsEncounterComplete(journalEncounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `journalEncounterID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isEncounterComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.OnClose

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.OnClose()
```

Flags: `HasRestrictions`

### C_EncounterJournal.OnOpen

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.OnOpen()
```

Flags: `HasRestrictions`

### C_EncounterJournal.ResetSlotFilter

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterJournal.ResetSlotFilter()
```

### C_EncounterJournal.SetPreviewMythicPlusLevel

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.SetPreviewMythicPlusLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetPreviewPvpTier

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.SetPreviewPvpTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetSlotFilter

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterJournal.SetSlotFilter(filterSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `filterSlot` | [`ItemSlotFilterType`](#itemslotfiltertype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EncounterJournal.SetTab

**Versions:** all flavors `[FRETM]`

```lua
C_EncounterJournal.SetTab(tabIdx)
```

| Argument | Type | Notes |
|---|---|---|
| `tabIdx` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_EncounterJournal.StartArathiRPE

**Versions:** Forever, Retail `[FR---]`

```lua
C_EncounterJournal.StartArathiRPE()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EJ_DIFFICULTY_UPDATE](#ej_difficulty_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EJ_LOOT_DATA_RECIEVED](#ej_loot_data_recieved) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_JOURNEYS_UI](#show_journeys_ui) | ✓ | ✓ | · | · | · |

### EJ_DIFFICULTY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `SynchronousEvent`

### EJ_LOOT_DATA_RECIEVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### SHOW_JOURNEYS_UI

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

> Signaled when the UI needs to display the journeys dashboard at a specific faction.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### DungeonEntranceMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `atlasName` | `string` |  |
| `journalInstanceID` | `number` |  |

### EncounterJournalItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `encounterID` | `number?` |  |
| `name` | `string?` |  |
| `itemQuality` | `string?` |  |
| `filterType` | [`ItemSlotFilterType?`](#itemslotfiltertype) |  |
| `icon` | `fileID?` |  |
| `slot` | `string?` |  |
| `armorType` | `string?` |  |
| `link` | `string?` |  |
| `handError` | `bool?` |  |
| `weaponTypeError` | `bool?` |  |
| `displayAsPerPlayerLoot` | `bool?` |  |
| `displayAsVeryRare` | `bool?` |  |
| `displayAsExtremelyRare` | `bool?` |  |
| `displaySeasonID` | `number?` |  |

### EncounterJournalMapEncounterInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `mapX` | `number` |  |
| `mapY` | `number` |  |

### EncounterJournalSectionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `title` | `cstring` |  |
| `description` | `string?` |  |
| `headerType` | `number` |  |
| `abilityIcon` | `fileID` |  |
| `creatureDisplayID` | `number` |  |
| `uiModelSceneID` | `number` |  |
| `siblingSectionID` | `number?` |  |
| `firstChildSectionID` | `number?` |  |
| `filteredByDifficulty` | `bool` |  |
| `link` | `string` |  |
| `startsOpen` | `bool` |  |

### ItemSlotFilterType

Lua: `Enum.ItemSlotFilterType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Head` | 0 |
| `Neck` | 1 |
| `Shoulder` | 2 |
| `Cloak` | 3 |
| `Chest` | 4 |
| `Wrist` | 5 |
| `Hand` | 6 |
| `Waist` | 7 |
| `Legs` | 8 |
| `Feet` | 9 |
| `MainHand` | 10 |
| `OffHand` | 11 |
| `Finger` | 12 |
| `Trinket` | 13 |
| `Other` | 14 |
| `NoFilter` | 15 |
