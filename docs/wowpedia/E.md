# Wowpedia notes: E

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## EditMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-06-10

Modifies an existing macro.

```lua
macroID = EditMacro(macroInfo, name [, icon, body])
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroIconSelector.lua:112`):

```lua
index = EditMacro(actualIndex, text, iconTexture) - macroFrame.macroBase;
```

**Arguments**

- **macroInfo**: `number,string` - The index or name of the macro to be edited. Index ranges from 1 to 120 for account-wide macros and 121 to 138 for character-specific.
- **name**: `string` - The name to assign to the macro. The current UI imposes a 16-character limit. The existing name remains unchanged if this argument is nil.
- **icon**: `number,string` : FileID - The path to the icon texture to assign to the macro. The existing icon remains unchanged if this argument is nil.
- **body**: `string?` - The macro commands to be executed. If this string is longer than 255 characters, only the first 255 will be saved.

**Returns**

- **macroID**: `number` - The new index of the macro, as displayed in the "Create Macros" UI. Same as argument "index" unless the macro name is changed, as they are sorted alphabetically.

**Details**

- If this function is called from within the macro that is edited, the rest of the macro (from the final character's position of the /run command onward) will run the new version.

## EJ_ClearSearch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Clears the encounter journal search results.

```lua
EJ_ClearSearch()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2653`):

```lua
EJ_ClearSearch();
```

**Patch changes**

Patch 4.2.0: Added.

## EJ_EndSearch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Ends any active encounter journal search.

```lua
EJ_EndSearch()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:903`):

```lua
EJ_EndSearch();
```

**Details**

- Clears any results from `EJ_GetSearchResult`.

**Patch changes**

Patch 7.0.3: Added.

## EJ_GetContentTuningID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the currently selected content tuning ID for BFA instances per `EJ_SelectInstance`.

```lua
tuningID = EJ_GetContentTuningID()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1579`):

```lua
self.tooltipFrame:SetHyperlink(link, EJ_GetDifficulty(), EJ_GetContentTuningID());
```

**Returns**

- **tuningID**: `number` : [ContentTuning.ID](https://wow.tools/dbc/?dbc=contenttuning)

**Values**

| ID | Difficulty | Type |
|---|---|---|
| 500 | 1 | Dungeon - Normal |
| 501 | 2 | Dungeon - Heroic |
| 502 | 23 | Dungeon - Mythic |
| colspan="3" / Uldir |  |  |
| 503 | 14 | Raid - Normal |
| 504 | 15 | Raid - Heroic |
| 505 | 16 | Raid - Mythic |
| 506 | 17 | Raid - Raid Finder |
| colspan="3" / Battle of Dazar'alor |  |  |
| 686 | 14 | Raid - Normal |
| 687 | 15 | Raid - Heroic |
| 688 | 16 | Raid - Mythic |
| 689 | 17 | Raid - Raid Finder |
| colspan="3" / Crucible of Storms |  |  |
| 698 | 14 | Raid - Normal |
| 697 | 15 | Raid - Heroic |
| 696 | 16 | Raid - Mythic |
| 695 | 17 | Raid - Raid Finder |

**Details**

- Used in the FrameXML for `GameTooltip_SetHyperlink` when hovering over inline spell hyperlinks in the overview tab. [https://www.townlong-yak.com/framexml/8.1.5/Blizzard_EncounterJournal/Blizzard_EncounterJournal.lua#1001]

**Patch changes**

Patch 8.0.1: Added.

## EJ_GetCreatureInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns encounter boss info.

```lua
id, name, description, displayInfo, iconImage, uiModelSceneID = EJ_GetCreatureInfo(index [, encounterID])
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1413`):

```lua
id, name, description, displayInfo, iconImage, uiModelSceneID = EJ_GetCreatureInfo(i);
```

**Arguments**

- **index**: `number` - Creature index, up to [nine](https://www.townlong-yak.com/framexml/8.1.5/Blizzard_EncounterJournal/Blizzard_EncounterJournal.lua#4) for encounters with multiple bosses.
- **encounterID**: `number?` : JournalEncounterID - if omitted this will default to the currently viewed encounter.

**Returns**

- **id**: `number`  : [JournalEncounterCreature.ID](https://wow.tools/dbc/?dbc=journalencountercreature)
- **name**: `string`
- **description**: `string`
- **displayInfo**: `number` : displayID
- **iconImage**: `number` : FileID
- **uiModelSceneID**: `number` : ModelSceneID

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetCurrentTier

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the currently active encounter journal tier index.

```lua
index = EJ_GetCurrentTier()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:159`):

```lua
local currentTier = EJ_GetCurrentTier();
```

**Returns**

- **index**: `number` - the current tier index

**Patch changes**

Patch 5.0.4: Added.

## EJ_GetDifficulty

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the currently viewed difficulty in the journal.

```lua
difficultyId = EJ_GetDifficulty()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1242`):

```lua
local difficultyID = EJ_GetDifficulty();
```

**Returns**

- **difficultyId**: `number`

**Patch changes**

Patch 4.3.0: Added.

## EJ_GetEncounterInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-06

Returns encounter info from the journal.

```lua
= EJ_GetEncounterInfo(journalEncounterID)
= EJ_GetEncounterInfoByIndex(index [, journalInstanceID])
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:3577`):

```lua
local name, description, bossID, rootSectionID, link, journalInstanceID, dungeonEncounterID, mapID = EJ_GetEncounterInfo(self.encounterID);
```

**Returns**

- **name**: `string`
- **description**: `string`
- **journalEncounterID**: `number` : JournalEncounterID - IDs for the Encounter Journal
- **rootSectionID**: `number` : [JournalEncounterSection.ID](https://wow.tools/dbc/?dbc=journalencountersection) - The first section article that describes the boss abilities
- **link**: `string` : journalLink
- **journalInstanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance) - The dungeon instance as used by the Encounter Journal
- **dungeonEncounterID**: `number` : DungeonEncounterID - IDs from ENCOUNTER_START
- **instanceID**: `number` : InstanceID - The map instance

**Patch changes**

Patch 8.2.0: Added `dungeonEncounterID, instanceID` returns.[https://www.townlong-yak.com/framexml/8.2.0/Blizzard_EncounterJournal/Blizzard_EncounterJournal.lua/diff#3270]
Patch 8.0.1: Added `journalInstanceID` return.[https://www.townlong-yak.com/framexml/8.0.1/Blizzard_SharedMapDataProviders/EncounterJournalDataProvider.lua#53]
Patch 4.2.0: Added.

## EJ_GetEncounterInfoByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-06

Returns encounter info from the journal.

```lua
= EJ_GetEncounterInfo(journalEncounterID)
= EJ_GetEncounterInfoByIndex(index [, journalInstanceID])
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1203`):

```lua
local name, description, bossID, rootSectionID, link = EJ_GetEncounterInfoByIndex(index);
```

**Returns**

- **name**: `string`
- **description**: `string`
- **journalEncounterID**: `number` : JournalEncounterID - IDs for the Encounter Journal
- **rootSectionID**: `number` : [JournalEncounterSection.ID](https://wow.tools/dbc/?dbc=journalencountersection) - The first section article that describes the boss abilities
- **link**: `string` : journalLink
- **journalInstanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance) - The dungeon instance as used by the Encounter Journal
- **dungeonEncounterID**: `number` : DungeonEncounterID - IDs from ENCOUNTER_START
- **instanceID**: `number` : InstanceID - The map instance

**Patch changes**

Patch 8.2.0: Added `dungeonEncounterID, instanceID` returns.[https://www.townlong-yak.com/framexml/8.2.0/Blizzard_EncounterJournal/Blizzard_EncounterJournal.lua/diff#3270]
Patch 8.0.1: Added `journalInstanceID` return.[https://www.townlong-yak.com/framexml/8.0.1/Blizzard_SharedMapDataProviders/EncounterJournalDataProvider.lua#53]
Patch 4.2.0: Added.

## EJ_GetInstanceByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-10-09

Returns instance info for the Encounter Journal.

```lua
= EJ_GetInstanceByIndex(index, isRaid)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1101`):

```lua
local instanceID, name, description, _, buttonImage, _, _, _, link, _, mapID = EJ_GetInstanceByIndex(dataIndex, showRaid);
```

**Arguments**

- **index**: `number`
- **isRaid**: `boolean` - whether to return raid or normal instances.

**Returns**

- **1. instanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)
- **2. name**: `string`
- **3. description**: `string`
- **4. bgImage**: `number` : FileID
- **5. buttonImage1**: `number` : FileID
- **6. loreImage**: `number` : FileID
- **7. buttonImage2**: `number` : FileID
- **8. dungeonAreaMapID**: `number` : UiMapID - 0 for raids before Siege of Orgrimmar (not including Timewalking raids), raid world bosses, and dungeons.
- **9. link**: `string` : journalLink
- **10. shouldDisplayDifficulty**: `boolean`
- **11. mapID**: `number` - The InstanceID for the instance.

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetInstanceForMap

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns any corresponding instance ID for a UiMapID.

```lua
instanceID = EJ_GetInstanceForMap(mapID)
```

**Arguments**

- **mapID**: `number` : UiMapID

**Returns**

- **instanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)

**Patch changes**

Patch 8.0.1: Added. Replaces `EJ_GetCurrentInstance`.

## EJ_GetInstanceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-17

Returns instance info for the Encounter Journal.

```lua
= EJ_GetInstanceInfo([journalInstanceID])
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1255`):

```lua
local instanceName, description, bgImage, _, loreImage, buttonImage, dungeonAreaMapID, _, _, _, covenantID = EJ_GetInstanceInfo();
```

**Arguments**

- **journalInstanceID**: `number?` : [JournalInstance.ID](https://wago.tools/db2/JournalInstance) - If omitted, defaults to the currently selected instance from `EJ_SelectInstance()`

**Returns**

- **1. name**: `string`
- **2. description**: `string`
- **3. bgImage**: `number` : FileID
- **4. buttonImage1**: `number` : FileID
- **5. loreImage**: `number` : FileID
- **6. buttonImage2**: `number` : FileID
- **7. dungeonAreaMapID**: `number` : UiMapID - 0 for raids before Siege of Orgrimmar (not including Timewalking raids), raid world bosses, and dungeons.
- **8. link**: `string` : journalLink
- **9. shouldDisplayDifficulty**: `boolean`
- **10. mapID**: `number` - The InstanceID for the instance.

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetInvTypeSortOrder

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the sort order for an inventory type.

```lua
sortOrder = EJ_GetInvTypeSortOrder(invType)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_LootJournalItems.lua:242`):

```lua
local order1 = EJ_GetInvTypeSortOrder(entry1.invType);
```

**Arguments**

- **invType**: `number` : Enum.InventoryType

**Returns**

- **sortOrder**: `number`

**Values**

| InvType | InvTypeName | SortOrder |
|---|---|---|
| <center>18</center> | Index2HweaponType | 1 |
| <center>22</center> | IndexWeaponmainhandType | 2 |
| <center>23</center> | IndexWeaponoffhandType | 3 |
| <center>14</center> | IndexWeaponType | 4 |
| <center>16</center> | IndexRangedType | 5 |
| <center>27</center> | IndexRangedrightType | 5 |
| <center>15</center> | IndexShieldType | 6 |
| <center>24</center> | IndexHoldableType | 7 |
| <center>26</center> | IndexThrownType | 8 |
| <center>29</center> | IndexRelicType | 9 |
| <center>2</center> | IndexHeadType | 10 |
| <center>3</center> | IndexNeckType | 11 |
| <center>4</center> | IndexShoulderType | 12 |
| <center>17</center> | IndexCloakType | 13 |
| <center>6</center> | IndexChestType | 14 |
| <center>21</center> | IndexRobeType | 14 |
| <center>10</center> | IndexWristType | 15 |
| <center>11</center> | IndexHandType | 16 |
| <center>7</center> | IndexWaistType | 17 |
| <center>8</center> | IndexLegsType | 18 |
| <center>9</center> | IndexFeetType | 19 |
| <center>12</center> | IndexFingerType | 20 |
| <center>13</center> | IndexTrinketType | 21 |

**Patch changes**

Patch 7.0.3: Added.

## EJ_GetLootFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the currently used loot filter.

```lua
classID, specID = EJ_GetLootFilter()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:502`):

```lua
local filterClassID, filterSpecID = EJ_GetLootFilter();
```

**Returns**

- **classID**: `number`
- **specID**: `number`

**Patch changes**

Patch 5.0.4: Added.

## EJ_GetMapEncounter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-05

Returns boss pin locations on instance maps.

```lua
x, y, instanceID, name, description, encounterID, rootSectionID, link = EJ_GetMapEncounter(mapID, index [, fromJournal])
```

Blizzard UI call (Forever, `Blizzard_PTRFeedback/Blizzard_PTRFeedback_Events.lua:66`):

```lua
displayInfoID = select(4, EJ_GetCreatureInfo(1, select(6, EJ_GetMapEncounter(uiMapID, i))))
```

**Arguments**

- **uiMapID**: `number` : UiMapID
- **index**: `number` - index of the boss pins.
- **fromJournal**: `boolean?` - this function seems to only return results when passing true.

**Returns**

- **x**: `number` - x coordinate
- **y**: `number` - y coordinate
- **instanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)
- **name**: `string`
- **description**: `string`
- **encounterID**: `number` : JournalEncounterID
- **rootSectionID**: `number` : [JournalEncounterSection.ID](https://wow.tools/dbc/?dbc=journalencountersection)
- **link**: `string` : journalLink

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetNumEncountersForLootByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the amount of encounters that drop the same loot item.

```lua
numLoot = EJ_GetNumEncountersForLootByIndex(index)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:222`):

```lua
local numEncounters = EJ_GetNumEncountersForLootByIndex(self.index);
```

**Arguments**

- **index**: `number` - ranging from 1 to `EJ_GetNumLoot`.

**Returns**

- **numLoot**: `number`

**Patch changes**

Patch 7.0.3: Added.

## EJ_GetNumLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the amount of loot for the currently selected instance or encounter per `EJ_SelectInstance`.

```lua
numLoot = EJ_GetNumLoot()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:527`):

```lua
for index = 1, EJ_GetNumLoot() do
```

**Returns**

- **numLoot**: `number`

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetNumSearchResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of search results for the Encounter Journal.

```lua
numResults = EJ_GetNumSearchResults()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2558`):

```lua
local dataProvider = CreateDataProviderByIndexCount(EJ_GetNumSearchResults());
```

**Returns**

- **numResults**: `number`

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetNumTiers

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of valid encounter journal tier indices.

```lua
numTiers = EJ_GetNumTiers()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:687`):

```lua
for tier = startTier or 1, EJ_GetNumTiers() do
```

**Returns**

- **numTiers**: `number` - The number of encounter journal tier indices.

**Patch changes**

Patch 5.0.4: Added.

## EJ_GetSearchProgress

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the search bar's progress ratio.

```lua
searchProgress = EJ_GetSearchProgress()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2625`):

```lua
self:SetValue((EJ_GetSearchProgress() / EJ_GetSearchSize()) * maxValue);
```

**Returns**

- **searchProgress**: `number` - up to `EJ_GetSearchSize`.

**Patch changes**

Patch 7.0.3: Added.

## EJ_GetSearchResult

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns search results for the Encounter Journal.

```lua
id, stype, difficultyID, instanceID, encounterID, itemLink = EJ_GetSearchResult(index)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2459`):

```lua
local id, stype, _, instanceID, encounterID, itemLink = EJ_GetSearchResult(index);
```

**Arguments**

- **index**: `number` - search result index, ascending from 1 to `EJ_GetNumSearchResults()`.

**Returns**

- **id**: `number` - ID of the matching loot/encounter/creature/section or instance.
- **stype**: `number` - result type; ascending from 0 for loot, encounter, creature, section, and instance respectively.
- **difficultyID**: `number` : DifficultyID
- **instanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)
- **encounterID**: `number` : JournalEncounterID
- **itemLink**: `string` : ItemLink

**Details**

- For item results, `id` specifies encounter journal loot id (and additional information is available through `EJ_GetLootInfo`), `stype` is 0, while `instanceID` and `encounterID` specify which encounter the item drops from.

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetSearchSize

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the amount of Encounter Journal objects to search through.

```lua
searchSize = EJ_GetSearchSize()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2699`):

```lua
local dbLoaded = EJ_GetSearchSize() > 0;
```

**Returns**

- **searchSize**: `number`

**Patch changes**

Patch 7.0.3: Added.

## EJ_GetSectionPath

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the parent Section ID if available.

```lua
sectionID, parentSectionID, grandParentSectionID = EJ_GetSectionPath(sectionID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2756`):

```lua
local sectionPath = {EJ_GetSectionPath(sectionID)};
```

**Arguments**

- **sectionID**: `number`

**Returns**

- **sectionID**: `number` : [JournalEncounterSection.ID](https://wow.tools/dbc/?dbc=journalencountersection)
- **parentSectionID**: `number?`
- **grandParentSectionID**: `number?`

**Patch changes**

Patch 4.2.0: Added.

## EJ_GetTierInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Get some information about the encounter journal tier for index.

```lua
name, link = EJ_GetTierInfo(index)
```

Blizzard UI call (Era, `Blizzard_LevelUpDisplay/Cata/LevelUpDisplay.lua:986`):

```lua
local name, link = EJ_GetTierInfo(skill.tier);
```

**Arguments**

- **index**: `number` - The index of the tier. Ranging from 1 to `EJ_GetNumTiers()`. See below for details.

**Returns**

- **name**: `string` - The (localized) tier name.
- **link**: `string` - The (localized) tier link.

**Details**

Tiers:
- 1 = Classic
- 2 = Burning Crusade
- 3 = Wrath of the Lich King
- 4 = Cataclysm
- 5 = Mists of Pandaria
- 6 = Warlords of Draenor
- 7 = Legion
- 8 = Battle for Azeroth

## EJ_HandleLinkPath

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the supplementary instance and encounter ID for an encounter or section ID.

```lua
instanceID, encounterID, sectionID, tierIndex = EJ_HandleLinkPath(jtype, id)
```

Blizzard UI call (Forever, `Blizzard_FrameXMLUtil/AdventureGuideUtil.lua:27`):

```lua
local instanceID, encounterID, sectionID, tierIndex = EJ_HandleLinkPath(journalType, id);
```

**Arguments**

- **jtype**: `number` - journal type
- **id**: `number` - depending on journal type; 0=instanceID, 1=encounterID, 2=sectionID

**Returns**

- **instanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)
- **encounterID**: `number?` : JournalEncounterID
- **sectionID**: `number?` : [JournalEncounterSection.ID](https://wow.tools/dbc/?dbc=journalencountersection)

**Details**

- Used in the FrameXML to open a journalLink to the Encounter Journal.[https://www.townlong-yak.com/framexml/go/EncounterJournal_OpenJournalLink]

**Patch changes**

Patch 4.2.0: Added.

## EJ_InstanceIsRaid

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the selected instance is a raid.

```lua
isRaid = EJ_InstanceIsRaid()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:3019`):

```lua
local _, name = EJ_GetInstanceByIndex(1, EJ_InstanceIsRaid());
```

**Returns**

- **isRaid**: `boolean`

**Patch changes**

Patch 4.2.0: Added.

## EJ_IsLootListOutOfDate

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the loot list is out of date in relation to any filters when getting new loot data.

```lua
listOutOfDate = EJ_IsLootListOutOfDate()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1005`):

```lua
if itemID and not EJ_IsLootListOutOfDate() then
```

**Returns**

- **listOutOfDate**: `boolean`

**Patch changes**

Patch 7.0.3: Added.

## EJ_IsSearchFinished

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the current search has finished.

```lua
isFinished = EJ_IsSearchFinished()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2576`):

```lua
if EJ_IsSearchFinished() then
```

**Returns**

- **isFinished**: `boolean`

**Patch changes**

Patch 7.0.3: Added.

## EJ_IsValidInstanceDifficulty

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the difficultyID is valid for use in the journal.

```lua
isValid = EJ_IsValidInstanceDifficulty(difficultyID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:580`):

```lua
if EJ_IsValidInstanceDifficulty(difficultyID) then
```

**Arguments**

- **difficultyID**: `number` - the following IDs should be valid:

| ID | Name | Type |
|---|---|---|
| 1 | Normal | party |
| 2 | Heroic | party |
| 14 | Normal | raid |
| 15 | Heroic | raid |
| 16 | Mythic | raid |
| 17 | Looking For Raid | raid |
| 23 | Mythic | party |
| 24 | Timewalking | party |
| 33 | Timewalking | raid |

**Returns**

- **isValid**: `boolean`

**Patch changes**

Patch 7.0.3: Added.

## EJ_ResetLootFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Clears any current loot filter in the journal.

```lua
EJ_ResetLootFilter()
```

**Patch changes**

Patch 5.0.4: Added.

## EJ_SelectEncounter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Selects an encounter for the Encounter Journal API state.

```lua
EJ_SelectEncounter(encounterID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1360`):

```lua
EJ_SelectEncounter(encounterID);
```

**Arguments**

- **encounterID**: `number` : JournalEncounterID

**Details**

Requires the corresponding instance to be selected first with `EJ_SelectInstance`.

**Patch changes**

Patch 4.2.0: Added.

## EJ_SelectInstance

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Selects an instance for the Encounter Journal API state.

```lua
EJ_SelectInstance(journalInstanceID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1251`):

```lua
EJ_SelectInstance(instanceID);
```

**Arguments**

- **journalInstanceID**: `number` : [JournalInstance.ID](https://wow.tools/dbc/?dbc=journalinstance)

**Patch changes**

Patch 4.2.0: Added.

## EJ_SelectTier

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Selects a tier for the Encounter Journal API state.

```lua
EJ_SelectTier(index)
```

Blizzard UI call (Era, `Blizzard_EncounterJournal/Cata/Blizzard_EncounterJournal.lua:394`):

```lua
EJ_SelectTier(GetClassicExpansionLevel() + 1);
```

**Arguments**

- **index**: `number` - ranging from 1 to `EJ_GetNumTiers`.

**Patch changes**

Patch 4.2.0: Added.

## EJ_SetDifficulty

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the encounter difficulty shown in the Encounter Journal.

```lua
EJ_SetDifficulty(difficultyID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:769`):

```lua
EJ_SetDifficulty(difficultyID);
```

**Arguments**

- **difficultyID**: `number` - ID of the difficulty to display ability/loot/encounter information for, as per `GetDifficultyInfo`.

**Triggers events**

- `EJ_DIFFICULTY_UPDATE`

**Patch changes**

Patch 5.4.0: This function now uses standard instance difficulty IDs rather than its own enumeration.
Patch 4.2.0: Added.

## EJ_SetLootFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets the loot filter for a specialization.

```lua
EJ_SetLootFilter(classID, specID)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:512`):

```lua
EJ_SetLootFilter(classID, specID);
```

**Arguments**

- **classID**: `number`
- **specID**: `number`

**Patch changes**

Patch 5.0.4: Added.

## EJ_SetSearch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Starts a search in the journal.

```lua
EJ_SetSearch(text)
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:2650`):

```lua
EJ_SetSearch(text);
```

**Arguments**

- **text**: `string`

**Patch changes**

Patch 4.2.0: Added.

## EnumerateFrames

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-11-05

Returns the frame which follows the current frame.

```lua
nextFrame = EnumerateFrames([currentFrame])
```

**Arguments**

- **currentFrame**: `Frame?` - The current frame. If omitted, returns the first frame.

**Returns**

- **nextFrame**: `Frame?` - The frame following `currentFrame`. Returns `nil` if there are no more frames.

**Details**

- This API enumerates **every** single non-forbidden frame whether named, unnamed, or anonymous script handlers. This includes all descendants of other frames.
- If you're using this to search for a frame, make sure you *return* or *break* out of the *while* loop early so you don't continue looping after you get what you need. Not only will you save CPU time, you will also have access to the frame sooner and are less likely to cause lockups.
- If you know the name of the frame you're looking for, don't use this function, just use the frame's name directly or get it from the *_G* table.
- If you're looking for frame(s) that have specific events registered, don't use this function, just use `GetFramesRegisteredForEvent`.
- Don't make new frames inside the *while* loop.
- The order of iteration follows the order that the frames were created in.

## EnumerateServerChannels

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns all available server channels (zone dependent).

```lua
channel1, channel2, ... = EnumerateServerChannels()
```

Blizzard UI call (Era, `Blizzard_ChatFrame/Classic/ChatConfigFrame_Shared.lua:2188`):

```lua
CreateAvailableChatChannelList(ChatConfigChannelSettings, EnumerateServerChannels());
```

**Returns**

- **channel1, channel2, ...**: strings containing all available server channels in this zone

## EquipItemByName

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Equips an item, optionally into a specified slot.

```lua
EquipItemByName(itemId or itemName or itemLink[, slot])
```

**Arguments**

(itemId or "itemName" or "itemLink"[, slot])

- **itemId**: `number` - The numeric ID of the item. ie. 12345
- **itemName**: `string` - The name of the item, ie "Worn Dagger". Partial names are valid inputs as well, ie "Worn". If several items with same piece of name exists, the first one found will be equipped.
- **itemLink**: `string` - The itemLink, when Shift-Clicking items.
- **slot**: `number?` - The inventory slot to put the item in, obtained via GetInventorySlotInfo().

## ExpandCurrencyList

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Alters the expanded state of a currency list header.

```lua
ExpandCurrencyList(id, expanded)
```

Blizzard UI call (Era, `Blizzard_TokenUI/Blizzard_TokenUI.lua:242`):

```lua
ExpandCurrencyList(self.index, 0);
```

**Arguments**

- **id**: Number - Index of the header in the currency list to expand/collapse.
- **expanded**: Number - 0 to set to collapsed state; 1 to set to expanded state.

**Details**

- This function affects the isExpanded return value of the `GetCurrencyListInfo` API function, but has no immediate impact on the currency UI (which caches the expanded state when it is shown).
- Currencies under collapsed headers are still available to `GetCurrencyListInfo`, so this is a purely visual switch.

## ExpandFactionHeader

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Expand a faction header row.

```lua
ExpandFactionHeader(rowIndex)
```

**Arguments**

- **rowIndex**: `number` - The row index of the header to expand (Specifying a non-header row can have unpredictable results). The UPDATE_FACTION event is fired after the change since faction indexes will have been shifted around.

## ExpandQuestHeader

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Expands/collapses a quest log header.

```lua
ExpandQuestHeader(index [, isAuto])
CollapseQuestHeader(index [, isAuto])
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:179`):

```lua
ExpandQuestHeader( GetQuestSortIndex( GetQuestIndexForWatch(self.index) ) );
```

**Arguments**

- **index**: `number` - Position in the quest log from 1 at the top, including collapsed and invisible content.
- **isAuto**: `boolean` - Used when resetting the quest log to a default state.

**Details**

- Applies to all headers when the index does not point to a header, inluding out-of-range values like 0.
- Fires `QUEST_LOG_UPDATE`.  Toggle `QuestMapFrame.ignoreQuestLogUpdate` to supress the normal event handler.

**Patch changes**

Patch 7.0.3: Added *isAuto* optional argument.

## ExpandSkillHeader

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Expands a header in the skills window.

```lua
ExpandSkillHeader(index)
```

**Arguments**

- **index**: `number` - The index of a line in the skills window. Index 0 ("All") will expand all headers.

**Patch changes**

Patch 4.0.1: Removed.

## ExpandTradeSkillSubClass

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Expands a header within a tradeskill window.

```lua
ExpandTradeSkillSubClass(index)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:450`):

```lua
ExpandTradeSkillSubClass(id);
```

**Arguments**

- **index**: `number` - index within the tradeskill window

**Details**

No error is generated when already isExpanded.
 An error is generated when the skillType ~= "header": *Bad skill line in ExpandTradeSkillSubClass*

**Triggers events**

It is unknown whether an event triggers.

## ExpandTrainerSkillLine

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Expands a header in the trainer window, showing all spells below it.

```lua
ExpandTrainerSkillLine(index)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:352`):

```lua
ExpandTrainerSkillLine(id);
```

**Arguments**

- **index**: `number` - The index of a line in the trainer window (if the supplied index is not a header, an error is produced).
Index 0 ("All") will expand all headers.
Note that indices are affected by the trainer filter, see `GetTrainerServiceTypeFilter()` and `SetTrainerServiceTypeFilter()`

**Patch changes**

Patch 4.0.1: Removed.

