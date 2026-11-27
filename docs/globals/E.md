# Global functions: E

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `EditMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `macroID = EditMacro(macroInfo, name?, icon?, body?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EditMacro) · [Wowpedia notes](../../docs/wowpedia/E.md#editmacro) |
| `EJ_ClearSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_ClearSearch()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_ClearSearch) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_clearsearch) |
| `EJ_EndSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_EndSearch()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_EndSearch) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_endsearch) |
| `EJ_GetContentTuningID` | ✓ | ✓ | ✓ | ✓ | ✓ | `tuningID = EJ_GetContentTuningID()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetContentTuningID) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getcontenttuningid) |
| `EJ_GetCreatureInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, displayInfo, iconImage, uiModelSceneID = EJ_GetCreatureInfo(index, encounterID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetCreatureInfo) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getcreatureinfo) |
| `EJ_GetCurrentTier` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = EJ_GetCurrentTier()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetCurrentTier) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getcurrenttier) |
| `EJ_GetDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `difficultyId = EJ_GetDifficulty()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetDifficulty) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getdifficulty) |
| `EJ_GetEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, journalEncounterID, rootSectionID, link, journalInstanceID, dungeonEncounterID, instanceID = EJ_GetEncounterInfo(journalEncounterID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetEncounterInfo) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getencounterinfo) |
| `EJ_GetEncounterInfoByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, journalEncounterID, rootSectionID, link, journalInstanceID, dungeonEncounterID, instanceID = EJ_GetEncounterInfoByIndex(index, journalInstanceID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetEncounterInfoByIndex) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getencounterinfobyindex) |
| `EJ_GetInstanceByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID, name, description, bgImage, buttonImage1, loreImage, buttonImage2, dungeonAreaMapID, link, shouldDisplayDifficulty, mapID, covenantID, isRaid = EJ_GetInstanceByIndex(index, isRaid)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceByIndex) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getinstancebyindex) |
| `EJ_GetInstanceForMap` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID = EJ_GetInstanceForMap(mapID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceForMap) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getinstanceformap) |
| `EJ_GetInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, bgImage, buttonImage1, loreImage, buttonImage2, dungeonAreaMapID, link, shouldDisplayDifficulty, mapID, covenantID, isRaid = EJ_GetInstanceInfo(journalInstanceID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceInfo) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getinstanceinfo) |
| `EJ_GetInvTypeSortOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `sortOrder = EJ_GetInvTypeSortOrder(invType)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInvTypeSortOrder) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getinvtypesortorder) |
| `EJ_GetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `classID, specID = EJ_GetLootFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetLootFilter) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getlootfilter) |
| `EJ_GetMapEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `x, y, instanceID, name, description, encounterID, rootSectionID, link = EJ_GetMapEncounter(uiMapID, index, fromJournal?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetMapEncounter) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getmapencounter) |
| `EJ_GetNumEncountersForLootByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLoot = EJ_GetNumEncountersForLootByIndex(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumEncountersForLootByIndex) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getnumencountersforlootbyindex) |
| `EJ_GetNumLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLoot = EJ_GetNumLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumLoot) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getnumloot) |
| `EJ_GetNumSearchResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `numResults = EJ_GetNumSearchResults()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumSearchResults) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getnumsearchresults) |
| `EJ_GetNumTiers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTiers = EJ_GetNumTiers()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumTiers) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getnumtiers) |
| `EJ_GetSearchProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchProgress = EJ_GetSearchProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchProgress) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getsearchprogress) |
| `EJ_GetSearchResult` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, stype, difficultyID, instanceID, encounterID, itemLink = EJ_GetSearchResult(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchResult) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getsearchresult) |
| `EJ_GetSearchSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchSize = EJ_GetSearchSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchSize) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getsearchsize) |
| `EJ_GetSectionPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `sectionID, parent1SectionID, parent2SectionID, rootSectionID = EJ_GetSectionPath(sectionID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSectionPath) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_getsectionpath) |
| `EJ_GetTierInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, link = EJ_GetTierInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetTierInfo) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_gettierinfo) |
| `EJ_HandleLinkPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID, encounterID, sectionID, tierIndex = EJ_HandleLinkPath(journalType, id)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_HandleLinkPath) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_handlelinkpath) |
| `EJ_InstanceIsRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `isRaid = EJ_InstanceIsRaid()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_InstanceIsRaid) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_instanceisraid) |
| `EJ_IsLootListOutOfDate` | ✓ | ✓ | ✓ | ✓ | ✓ | `listOutOfDate = EJ_IsLootListOutOfDate()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsLootListOutOfDate) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_islootlistoutofdate) |
| `EJ_IsSearchFinished` | ✓ | ✓ | ✓ | ✓ | ✓ | `isFinished = EJ_IsSearchFinished()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsSearchFinished) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_issearchfinished) |
| `EJ_IsValidInstanceDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `isValid = EJ_IsValidInstanceDifficulty(difficultyID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsValidInstanceDifficulty) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_isvalidinstancedifficulty) |
| `EJ_ResetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_ResetLootFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_ResetLootFilter) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_resetlootfilter) |
| `EJ_SelectEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectEncounter(encounterID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectEncounter) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_selectencounter) |
| `EJ_SelectInstance` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectInstance(journalInstanceID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectInstance) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_selectinstance) |
| `EJ_SelectTier` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectTier(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectTier) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_selecttier) |
| `EJ_SetDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetDifficulty(difficultyID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetDifficulty) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_setdifficulty) |
| `EJ_SetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetLootFilter(classID, specID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetLootFilter) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_setlootfilter) |
| `EJ_SetSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetSearch(text)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetSearch) · [Wowpedia notes](../../docs/wowpedia/E.md#ej_setsearch) |
| `EjectPassengerFromSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `EjectPassengerFromSeat(virtualSeatIndex)` | [Blizzard docs](../api/Unit.md#ejectpassengerfromseat) |
| `EnableSpellAutocast` | · | · | ✓ | ✓ | ✓ | `EnableSpellAutocast(spell);` | inferred from Blizzard UI (Era `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:26`) · [wiki](https://warcraft.wiki.gg/wiki/API_EnableSpellAutocast) |
| `EnumerateFrames` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextFrame = EnumerateFrames(currentFrame?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EnumerateFrames) · [Wowpedia notes](../../docs/wowpedia/E.md#enumerateframes) |
| `EnumerateServerChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = EnumerateServerChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_EnumerateServerChannels) · [Wowpedia notes](../../docs/wowpedia/E.md#enumerateserverchannels) |
| `EquipCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `EquipCursorItem(slot)` | [Blizzard docs](../api/GameCursor.md#equipcursoritem) |
| `EquipPendingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `EquipPendingItem(index)` | [Blizzard docs](../api/PlayerScript.md#equippendingitem) |
| `ExpandAllFactionHeaders` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandAllFactionHeaders) |
| `ExpandCraftSkillLine` | · | · | ✓ | ✓ | ✓ | `ExpandCraftSkillLine(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:329`) · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandCraftSkillLine) |
| `ExpandCurrencyList` | · | · | ✓ | ✓ | ✓ | `ExpandCurrencyList(id, expanded)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/E.md#expandcurrencylist) |
| `ExpandFactionHeader` | · | · | ✓ | ✓ | ✓ | `ExpandFactionHeader(rowIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/E.md#expandfactionheader) |
| `ExpandGuildTradeSkillHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandGuildTradeSkillHeader(tradeSkillID)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandGuildTradeSkillHeader) |
| `ExpandQuestHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandQuestHeader(index, isAuto)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandQuestHeader) · [Wowpedia notes](../../docs/wowpedia/E.md#expandquestheader) |
| `ExpandSkillHeader` | · | · | ✓ | ✓ | ✓ | `ExpandSkillHeader(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/E.md#expandskillheader) |
| `ExpandTradeSkillSubClass` | · | · | ✓ | ✓ | ✓ | `ExpandTradeSkillSubClass(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/E.md#expandtradeskillsubclass) |
| `ExpandTrainerSkillLine` | · | · | ✓ | ✓ | ✓ | `ExpandTrainerSkillLine(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/E.md#expandtrainerskillline) |
| `ExpandWarGameHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandWarGameHeader(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandWarGameHeader) |
