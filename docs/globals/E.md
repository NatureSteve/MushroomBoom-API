# Global functions: E

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `EditMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `macroID = EditMacro(macroInfo, name?, icon?, body?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EditMacro) |
| `EJ_ClearSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_ClearSearch()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_ClearSearch) |
| `EJ_EndSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_EndSearch()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_EndSearch) |
| `EJ_GetContentTuningID` | ✓ | ✓ | ✓ | ✓ | ✓ | `tuningID = EJ_GetContentTuningID()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetContentTuningID) |
| `EJ_GetCreatureInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, displayInfo, iconImage, uiModelSceneID = EJ_GetCreatureInfo(index, encounterID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetCreatureInfo) |
| `EJ_GetCurrentTier` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = EJ_GetCurrentTier()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetCurrentTier) |
| `EJ_GetDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `difficultyId = EJ_GetDifficulty()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetDifficulty) |
| `EJ_GetEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, journalEncounterID, rootSectionID, link, journalInstanceID, dungeonEncounterID, instanceID = EJ_GetEncounterInfo(journalEncounterID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetEncounterInfo) |
| `EJ_GetEncounterInfoByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, journalEncounterID, rootSectionID, link, journalInstanceID, dungeonEncounterID, instanceID = EJ_GetEncounterInfoByIndex(index, journalInstanceID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetEncounterInfoByIndex) |
| `EJ_GetInstanceByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID, name, description, bgImage, buttonImage1, loreImage, buttonImage2, dungeonAreaMapID, link, shouldDisplayDifficulty, mapID, covenantID, isRaid = EJ_GetInstanceByIndex(index, isRaid)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceByIndex) |
| `EJ_GetInstanceForMap` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID = EJ_GetInstanceForMap(mapID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceForMap) |
| `EJ_GetInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, bgImage, buttonImage1, loreImage, buttonImage2, dungeonAreaMapID, link, shouldDisplayDifficulty, mapID, covenantID, isRaid = EJ_GetInstanceInfo(journalInstanceID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInstanceInfo) |
| `EJ_GetInvTypeSortOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `sortOrder = EJ_GetInvTypeSortOrder(invType)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetInvTypeSortOrder) |
| `EJ_GetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `classID, specID = EJ_GetLootFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetLootFilter) |
| `EJ_GetMapEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `x, y, instanceID, name, description, encounterID, rootSectionID, link = EJ_GetMapEncounter(uiMapID, index, fromJournal?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetMapEncounter) |
| `EJ_GetNumEncountersForLootByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLoot = EJ_GetNumEncountersForLootByIndex(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumEncountersForLootByIndex) |
| `EJ_GetNumLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLoot = EJ_GetNumLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumLoot) |
| `EJ_GetNumSearchResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `numResults = EJ_GetNumSearchResults()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumSearchResults) |
| `EJ_GetNumTiers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTiers = EJ_GetNumTiers()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetNumTiers) |
| `EJ_GetSearchProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchProgress = EJ_GetSearchProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchProgress) |
| `EJ_GetSearchResult` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, stype, difficultyID, instanceID, encounterID, itemLink = EJ_GetSearchResult(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchResult) |
| `EJ_GetSearchSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchSize = EJ_GetSearchSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSearchSize) |
| `EJ_GetSectionPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `sectionID, parent1SectionID, parent2SectionID, rootSectionID = EJ_GetSectionPath(sectionID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetSectionPath) |
| `EJ_GetTierInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, link = EJ_GetTierInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_GetTierInfo) |
| `EJ_HandleLinkPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceID, encounterID, sectionID, tierIndex = EJ_HandleLinkPath(journalType, id)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_HandleLinkPath) |
| `EJ_InstanceIsRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `isRaid = EJ_InstanceIsRaid()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_InstanceIsRaid) |
| `EJ_IsLootListOutOfDate` | ✓ | ✓ | ✓ | ✓ | ✓ | `listOutOfDate = EJ_IsLootListOutOfDate()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsLootListOutOfDate) |
| `EJ_IsSearchFinished` | ✓ | ✓ | ✓ | ✓ | ✓ | `isFinished = EJ_IsSearchFinished()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsSearchFinished) |
| `EJ_IsValidInstanceDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `isValid = EJ_IsValidInstanceDifficulty(difficultyID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_IsValidInstanceDifficulty) |
| `EJ_ResetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_ResetLootFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_ResetLootFilter) |
| `EJ_SelectEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectEncounter(encounterID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectEncounter) |
| `EJ_SelectInstance` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectInstance(journalInstanceID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectInstance) |
| `EJ_SelectTier` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SelectTier(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SelectTier) |
| `EJ_SetDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetDifficulty(difficultyID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetDifficulty) |
| `EJ_SetLootFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetLootFilter(classID, specID)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetLootFilter) |
| `EJ_SetSearch` | ✓ | ✓ | ✓ | ✓ | ✓ | `EJ_SetSearch(text)` | [wiki](https://warcraft.wiki.gg/wiki/API_EJ_SetSearch) |
| `EjectPassengerFromSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `EjectPassengerFromSeat(virtualSeatIndex)` | [Blizzard docs](../api/Unit.md#ejectpassengerfromseat) |
| `EnableSpellAutocast` | · | · | ✓ | ✓ | ✓ | `EnableSpellAutocast(spell);` | inferred from Blizzard UI (Era `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:26`) · [wiki](https://warcraft.wiki.gg/wiki/API_EnableSpellAutocast) |
| `EnumerateFrames` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextFrame = EnumerateFrames(currentFrame?)` | [wiki](https://warcraft.wiki.gg/wiki/API_EnumerateFrames) |
| `EnumerateServerChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = EnumerateServerChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_EnumerateServerChannels) |
| `EquipCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `EquipCursorItem(slot)` | [Blizzard docs](../api/GameCursor.md#equipcursoritem) |
| `EquipPendingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `EquipPendingItem(index)` | [Blizzard docs](../api/PlayerScript.md#equippendingitem) |
| `ExpandAllFactionHeaders` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandAllFactionHeaders) |
| `ExpandCraftSkillLine` | · | · | ✓ | ✓ | ✓ | `ExpandCraftSkillLine(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:329`) · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandCraftSkillLine) |
| `ExpandCurrencyList` | · | · | ✓ | ✓ | ✓ | `ExpandCurrencyList(self.index, 0);` | inferred from Blizzard UI (Era `Blizzard_TokenUI/Blizzard_TokenUI.lua:242`) · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandCurrencyList) |
| `ExpandFactionHeader` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandFactionHeader) |
| `ExpandGuildTradeSkillHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandGuildTradeSkillHeader(tradeSkillID)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandGuildTradeSkillHeader) |
| `ExpandQuestHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandQuestHeader(index, isAuto)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandQuestHeader) |
| `ExpandSkillHeader` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandSkillHeader) |
| `ExpandTradeSkillSubClass` | · | · | ✓ | ✓ | ✓ | `ExpandTradeSkillSubClass(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:450`) · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandTradeSkillSubClass) |
| `ExpandTrainerSkillLine` | · | · | ✓ | ✓ | ✓ | `ExpandTrainerSkillLine(id);` | inferred from Blizzard UI (Era `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:352`) · [wiki](https://warcraft.wiki.gg/wiki/API_ExpandTrainerSkillLine) |
| `ExpandWarGameHeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `ExpandWarGameHeader(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ExpandWarGameHeader) |
