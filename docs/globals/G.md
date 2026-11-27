# Global functions: G

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `GetAbandonQuestItems` | · | · | ✓ | ✓ | ✓ | `local items = GetAbandonQuestItems();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1189`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAbandonQuestItems) |
| `GetAbandonQuestName` | · | · | ✓ | ✓ | ✓ | `if ( GetAbandonQuestName() and CanAbandonQuest(questID)) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:697`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAbandonQuestName) |
| `GetAccountExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetAccountExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getaccountexpansionlevel) |
| `GetAchievementCategory` | ✓ | ✓ | ✓ | ✓ | ✓ | `categoryID = GetAchievementCategory(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCategory) |
| `GetAchievementComparisonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `completed, month, day, year = GetAchievementComparisonInfo(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementComparisonInfo) |
| `GetAchievementCriteriaInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `criteriaString, criteriaType, completed, quantity, reqQuantity, charName, flags, assetID, quantityString, criteriaID, eligible, duration, elapsed = GetAchievementCriteriaInfo(achievementID, criteriaIndex, countHidden?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCriteriaInfo) |
| `GetAchievementCriteriaInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `criteriaString, criteriaType, completed, quantity, reqQuantity, charName, flags, assetID, quantityString, criteriaID, eligible, duration, elapsed = GetAchievementCriteriaInfoByID(achievementID, criteriaID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCriteriaInfoByID) |
| `GetAchievementGuildRep` | ✓ | ✓ | · | · | ✓ | `requiresRep, hasRep, repLevel = GetAchievementGuildRep(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementGuildRep) |
| `GetAchievementInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, points, completed, month, day, year, description, flags, icon, rewardText, isGuild, wasEarnedByMe, earnedBy, isStatistic = GetAchievementInfo(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementInfo) |
| `GetAchievementLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetAchievementLink(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementLink) |
| `GetAchievementNumCriteria` | ✓ | ✓ | ✓ | ✓ | ✓ | `numCriteria = GetAchievementNumCriteria(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementNumCriteria) |
| `GetAchievementNumRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementNumRewards(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementNumRewards) |
| `GetAchievementReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementReward(achievementID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementReward) |
| `GetAchievementSearchProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementSearchProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementSearchProgress) |
| `GetAchievementSearchSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementSearchSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementSearchSize) |
| `GetActionBarToggles` | ✓ | ✓ | ✓ | ✓ | ✓ | `bar1, bar2, bar3, bar4, bar5, bar6, bar7 = GetActionBarToggles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActionBarToggles) |
| `GetActionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `actionType, id, subType = GetActionInfo(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActionInfo) |
| `GetActiveArtifactByRace` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture = GetActiveArtifactByRace(branchIndex, artifactIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveArtifactByRace) |
| `GetActiveLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveLevel(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveLevel) |
| `GetActiveLootRollIDs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveLootRollIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveLootRollIDs) |
| `GetActiveQuestID` | ✓ | ✓ | · | · | · | `GetActiveQuestID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveQuestID) |
| `GetActiveTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveTitle(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveTitle) |
| `GetAddOnCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAddOnCPUUsage(name)` | [Blizzard docs](../api/PerformanceScript.md#getaddoncpuusage) |
| `GetAddOnMemoryUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAddOnMemoryUsage(name)` | [Blizzard docs](../api/PerformanceScript.md#getaddonmemoryusage) |
| `GetAllowLowLevelRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAllowLowLevelRaid()` | [Blizzard docs](../api/PlayerScript.md#getallowlowlevelraid) |
| `GetAllowRecentAlliesSeeLocation` | ✓ | ✓ | · | · | · | `allowRecentAlliesSeeLocation = GetAllowRecentAlliesSeeLocation()` | [Blizzard docs](../api/PlayerScript.md#getallowrecentalliesseelocation) |
| `GetAlternativeDefaultLanguage` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAlternativeDefaultLanguage()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAlternativeDefaultLanguage) |
| `GetArchaeologyInfo` | ✓ | ✓ | · | · | ✓ | `localizedName = GetArchaeologyInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyInfo) |
| `GetArchaeologyRaceInfo` | ✓ | ✓ | · | · | ✓ | `raceName, raceTexture, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments = GetArchaeologyRaceInfo(raceIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyRaceInfo) |
| `GetArchaeologyRaceInfoByID` | ✓ | ✓ | · | · | ✓ | `raceName, raceTextureID, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments = GetArchaeologyRaceInfoByID(branchID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyRaceInfoByID) |
| `GetAreaSpiritHealerTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAreaSpiritHealerTime()` | [Blizzard docs](../api/PlayerScript.md#getareaspirithealertime) |
| `GetAreaText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetAreaText()` | [Blizzard docs](../api/ZoneScript.md#getareatext) |
| `GetArenaOpponentSpec` | ✓ | ✓ | ✓ | ✓ | ✓ | `specID, gender = GetArenaOpponentSpec(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaOpponentSpec) |
| `GetArenaTeam` | · | · | ✓ | ✓ | ✓ | `local teamName, teamSize, teamRating, teamPlayed, teamWins,  seasonTeamPlayed, seasonTeamWins, playerPlayed, seasonPlayerPlayed, teamRank, personalRating  = GetArenaTeam(id);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:408`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeam) |
| `GetArenaTeamGdfInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamGdfInfo) |
| `GetArenaTeamIndexBySize` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamIndexBySize) |
| `GetArenaTeamRosterInfo` | · | · | ✓ | ✓ | ✓ | `name, rank, level, class, online, played, win, seasonPlayed, seasonWin, rating = GetArenaTeamRosterInfo(id, i);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:458`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamRosterInfo) |
| `GetArenaTeamRosterSelection` | · | · | ✓ | ✓ | ✓ | `if ( GetArenaTeamRosterSelection(id) == i ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:539`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamRosterSelection) |
| `GetArenaTeamRosterShowOffline` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamRosterShowOffline) |
| `GetArmorPenetration` | ✓ | · | ✓ | ✓ | ✓ | `result = GetArmorPenetration()` | [Blizzard docs](../api/PlayerScript.md#getarmorpenetration) |
| `GetArtifactInfoByRace` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, firstCompletionTime, completionCount = GetArtifactInfoByRace(raceIndex, artifactIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArtifactInfoByRace) |
| `GetArtifactProgress` | ✓ | ✓ | · | · | ✓ | `numFragmentsCollected, numFragmentsAdded, numFragmentsRequired = GetArtifactProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArtifactProgress) |
| `GetAttackPowerForStat` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAttackPowerForStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getattackpowerforstat) |
| `GetAuctionDeposit` | · | · | ✓ | ✓ | ✓ | `MoneyFrame_Update("AuctionsDepositMoneyFrame", GetAuctionDeposit(AuctionFrameAuctions.duration or 0, startPrice, buyoutPrice, AuctionsStackSizeEntry:GetNumber(), AuctionsNumStacksEntry:GetNumber()));` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1883`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionDeposit) |
| `GetAuctionHouseDepositRate` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionHouseDepositRate) |
| `GetAuctionItemBattlePetInfo` | · | · | ✓ | ✓ | ✓ | `DressUpBattlePet(GetAuctionItemBattlePetInfo("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame)));` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:503`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemBattlePetInfo) |
| `GetAuctionItemInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, count, quality, canUse, level, levelColHeader, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, _, itemID =  GetAuctionItemInfo("bidder", index);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1406`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemInfo) |
| `GetAuctionItemLink` | · | · | ✓ | ✓ | ✓ | `if ( not DressUpItemLink(GetAuctionItemLink("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame))) ) then` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:502`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemLink) |
| `GetAuctionItemSubClasses` | · | · | ✓ | ✓ | ✓ | `GenerateSubClassesHelper(self, classID, GetAuctionItemSubClasses(classID));` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionData.lua:283`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemSubClasses) |
| `GetAuctionItemTimeLeft` | · | · | ✓ | ✓ | ✓ | `duration = GetAuctionItemTimeLeft("owner", (offset - tokenCount) + i);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1674`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemTimeLeft) |
| `GetAuctionSellItemInfo` | · | · | ✓ | ✓ | ✓ | `local name, texture, count, quality, canUse, price, pricePerUnit, stackCount, totalCount, itemID = GetAuctionSellItemInfo();` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1888`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionSellItemInfo) |
| `GetAuctionSort` | · | · | ✓ | ✓ | ✓ | `local existingSortColumn, existingSortReverse = GetAuctionSort(sortTable, 1);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:70`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionSort) |
| `GetAutoDeclineGuildInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAutoDeclineGuildInvites()` | [Blizzard docs](../api/PlayerScript.md#getautodeclineguildinvites) |
| `GetAutoDeclineNeighborhoodInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAutoDeclineNeighborhoodInvites()` | [Blizzard docs](../api/PlayerScript.md#getautodeclineneighborhoodinvites) |
| `GetAutoQuestPopUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `questID, type = GetAutoQuestPopUp(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAutoQuestPopUp) |
| `GetAvailableBandwidth` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAvailableBandwidth()` | [Blizzard docs](../api/Streaming.md#getavailablebandwidth) |
| `GetAvailableLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAvailableLevel(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableLevel) |
| `GetAvailableLocaleInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeInfos = GetAvailableLocaleInfo(ignoreLocaleRestrictions)` | [Blizzard docs](../api/Locale.md#getavailablelocaleinfo) |
| `GetAvailableLocales` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetAvailableLocales(ignoreLocaleRestrictions)` | [Blizzard docs](../api/Locale.md#getavailablelocales) |
| `GetAvailableQuestInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTrivial, frequency, isRepeatable, isLegendary, questID, isImportant = GetAvailableQuestInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableQuestInfo) |
| `GetAvailableTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAvailableTitle(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableTitle) |
| `GetAverageItemLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `avgItemLevel, avgItemLevelEquipped, avgItemLevelPvp = GetAverageItemLevel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAverageItemLevel) |
| `GetAvoidance` | ✓ | ✓ | · | · | · | `result = GetAvoidance()` | [Blizzard docs](../api/PlayerScript.md#getavoidance) |
| `GetBackgroundLoadingStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBackgroundLoadingStatus()` | [Blizzard docs](../api/Streaming.md#getbackgroundloadingstatus) |
| `GetBackpackCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, count, icon, itemID = GetBackpackCurrencyInfo(i);` | inferred from Blizzard UI (Era `Blizzard_TokenUI/Blizzard_TokenUI.lua:167`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBackpackCurrencyInfo) |
| `GetBankSlotCost` | · | · | ✓ | ✓ | ✓ | `local cost = GetBankSlotCost(numSlots);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:228`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBankSlotCost) |
| `GetBaseDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `baseDifficultyID = GetBaseDifficultyID(difficultyID)` | [Blizzard docs](../api/Instance.md#getbasedifficultyid) |
| `GetBattlefieldArenaFaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `myFaction = GetBattlefieldArenaFaction()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldArenaFaction) |
| `GetBattlefieldEstimatedWaitTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `waitTime = GetBattlefieldEstimatedWaitTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldEstimatedWaitTime) |
| `GetBattlefieldFlagPosition` | · | · | ✓ | ✓ | ✓ | `local flagX, flagY, flagTexture = GetBattlefieldFlagPosition(self.flagIndex);` | inferred from Blizzard UI (Era `Blizzard_SharedMapDataProviders/BattlefieldFlagDataProvider.lua:43`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldFlagPosition) |
| `GetBattlefieldInstanceExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiration = GetBattlefieldInstanceExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldInstanceExpiration) |
| `GetBattlefieldInstanceInfo` | · | · | ✓ | ✓ | ✓ | `local mapName, mapDescription, maxGroup = GetBattlefieldInstanceInfo(BGindex);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/BattlefieldFrame.lua:447`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldInstanceInfo) |
| `GetBattlefieldInstanceRunTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetBattlefieldInstanceRunTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldInstanceRunTime) |
| `GetBattlefieldMapIconScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetBattlefieldMapIconScale()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldMapIconScale) |
| `GetBattlefieldPortExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiration = GetBattlefieldPortExpiration(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldPortExpiration) |
| `GetBattlefieldScore` | · | · | ✓ | ✓ | ✓ | `name, killingBlows, honorableKills, deaths, honorGained, faction, rank, race, class, classToken, damageDone, healingDone, ratingChange, preMatchMMR = GetBattlefieldScore(index);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/TBC/WorldStateFrame.lua:279`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldScore) |
| `GetBattlefieldStatData` | · | · | ✓ | ✓ | ✓ | `columnData = GetBattlefieldStatData(index, j);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/TBC/WorldStateFrame.lua:368`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldStatData) |
| `GetBattlefieldStatInfo` | · | · | ✓ | ✓ | ✓ | `text, icon, tooltip = GetBattlefieldStatInfo(i);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/TBC/WorldStateFrame.lua:218`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldStatInfo) |
| `GetBattlefieldStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `status, mapName, teamSize, registeredMatch, suspendedQueue, queueType, gameType, role, asGroup, shortDescription, longDescription, isSoloQueue = GetBattlefieldStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldStatus) |
| `GetBattlefieldTeamInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `teamName, oldTeamRating, newTeamRating, teamRating = GetBattlefieldTeamInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldTeamInfo) |
| `GetBattlefieldTimeWaited` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeInQueue = GetBattlefieldTimeWaited(battlegroundQueuePosition)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldTimeWaited) |
| `GetBattlefieldWinner` | ✓ | ✓ | ✓ | ✓ | ✓ | `winner = GetBattlefieldWinner()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldWinner) |
| `GetBattlegroundInfo` | · | · | ✓ | ✓ | ✓ | `local localizedName, canEnter, isHoliday, isRandom, battleGroundID, mapDescription, BGMapID, maxPlayers, gameType, iconTexture, shortDescription, longDescription, hasControllingHoliday = GetBattlegroundInfo(index);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:661`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlegroundInfo) |
| `GetBattlegroundPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `currentPoints, maxPoints = GetBattlegroundPoints(team)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlegroundPoints) |
| `GetBestFlexRaidChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `flexDungeonID = GetBestFlexRaidChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBestFlexRaidChoice) |
| `GetBestRFChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `dungeonId = GetBestRFChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBestRFChoice) |
| `GetBidderAuctionItems` | · | · | ✓ | ✓ | ✓ | `GetBidderAuctionItems(AuctionFrameBid.page);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:312`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBidderAuctionItems) |
| `GetBillingTimeRested` | ✓ | ✓ | ✓ | ✓ | ✓ | `billingTimeRested = GetBillingTimeRested()` | [Blizzard docs](../api/Client.md#getbillingtimerested) |
| `GetBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `command, category, key1, key2, ... = GetBinding(index, alwaysIncludeGamepad?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBinding) |
| `GetBindingAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `action = GetBindingAction(binding, checkOverride?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingAction) |
| `GetBindingKey` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetBindingKey(command)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingKey) |
| `GetBindingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetBindingText(key?, prefix?, abbreviate?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingText) |
| `GetBindLocation` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBindLocation()` | [Blizzard docs](../api/PlayerScript.md#getbindlocation) |
| `GetBlockChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBlockChance()` | [Blizzard docs](../api/PlayerScript.md#getblockchance) |
| `GetBuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo = GetBuildInfo()` | [Blizzard docs](../api/Build.md#getbuildinfo) |
| `GetBuildOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSet = GetBuildOption(name)` | [Blizzard docs](../api/Build.md#getbuildoption) |
| `GetButtonMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetButtonMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetButtonMetatable) |
| `GetBuybackItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, price, quantity, numAvailable, isUsable, isBound = GetBuybackItemInfo(slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBuybackItemInfo) |
| `GetBuybackItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetBuybackItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBuybackItemLink) |
| `GetCallPetSpellInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCallPetSpellInfo(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCallPetSpellInfo) |
| `GetCallstackHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetCallstackHeight()` | [Blizzard docs](../api/FrameScript.md#getcallstackheight) |
| `GetCameraFOVDefaults` | ✓ | ✓ | ✓ | ✓ | ✓ | `fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax = GetCameraFOVDefaults()` | [Blizzard docs](../api/Camera.md#getcamerafovdefaults) |
| `GetCameraZoom` | ✓ | ✓ | ✓ | ✓ | ✓ | `zoom = GetCameraZoom()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCameraZoom) |
| `GetCategoryAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCategoryAchievementPoints(categoryID, includeSubCategories)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryAchievementPoints) |
| `GetCategoryInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `title, parentCategoryID, flags = GetCategoryInfo(categoryID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryInfo) |
| `GetCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `idTable = GetCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryList) |
| `GetCategoryNumAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed, incompleted = GetCategoryNumAchievements(categoryId, includeAll?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryNumAchievements) |
| `GetCemeteryPreference` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCemeteryPreference()` | [Blizzard docs](../api/PlayerScript.md#getcemeterypreference) |
| `GetChannelDisplayInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, header, collapsed, channelNumber, count, active, category, channelType = GetChannelDisplayInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelDisplayInfo) |
| `GetChannelList` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, disabled, ... = GetChannelList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelList) |
| `GetChannelName` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, instanceID, isCommunitiesChannel = GetChannelName(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelName) |
| `GetChatTypeIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetChatTypeIndex(messageGroup)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatTypeIndex) |
| `GetChatWindowChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `channelName1, channelId1, ... = GetChatWindowChannels(frameId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowChannels) |
| `GetChatWindowInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, fontSize, r, g, b, alpha, shown, locked, docked, uninteractable = GetChatWindowInfo(frameIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowInfo) |
| `GetChatWindowMessages` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetChatWindowMessages(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowMessages) |
| `GetChatWindowSavedDimensions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetChatWindowSavedDimensions(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowSavedDimensions) |
| `GetChatWindowSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetChatWindowSavedPosition(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowSavedPosition) |
| `GetClassicExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetClassicExpansionLevel()` | [Blizzard docs](../api/ExpansionInfo.md#getclassicexpansionlevel) |
| `GetClassInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `className, classFile, classID = GetClassInfo(classID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetClassInfo) |
| `GetClickFrame` | ✓ | ✓ | ✓ | ✓ | ✓ | `frame = GetClickFrame(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetClickFrame) |
| `GetClientDisplayExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetClientDisplayExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getclientdisplayexpansionlevel) |
| `GetCollapsingStarCost` | ✓ | ✓ | · | · | · | `cost = GetCollapsingStarCost()` | [Blizzard docs](../api/PlayerScript.md#getcollapsingstarcost) |
| `GetCombatRating` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCombatRating(ratingIndex)` | [Blizzard docs](../api/PlayerScript.md#getcombatrating) |
| `GetCombatRatingBonus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCombatRatingBonus(ratingIndex)` | [Blizzard docs](../api/PlayerScript.md#getcombatratingbonus) |
| `GetCombatRatingBonusForCombatRatingValue` | ✓ | ✓ | · | · | · | `result = GetCombatRatingBonusForCombatRatingValue(ratingIndex, value)` | [Blizzard docs](../api/PlayerScript.md#getcombatratingbonusforcombatratingvalue) |
| `GetComboPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetComboPoints(unit, target)` | [Blizzard docs](../api/Unit.md#getcombopoints) |
| `GetCompanionCooldown` | · | · | ✓ | ✓ | ✓ | `local start, duration, enable = GetCompanionCooldown(PetPaperDollFrameCompanionFrame.mode, offset + button:GetID());` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:336`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCompanionCooldown) |
| `GetCompanionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `creatureID, creatureName, creatureSpellID, icon, issummoned, mountType = GetCompanionInfo(type, id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCompanionInfo) |
| `GetComparisonAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetComparisonAchievementPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonAchievementPoints) |
| `GetComparisonCategoryNumAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetComparisonCategoryNumAchievements(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonCategoryNumAchievements) |
| `GetComparisonStatistic` | ✓ | ✓ | ✓ | ✓ | ✓ | `value = GetComparisonStatistic(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonStatistic) |
| `GetCorpseRecoveryDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCorpseRecoveryDelay()` | [Blizzard docs](../api/PlayerScript.md#getcorpserecoverydelay) |
| `GetCorruption` | ✓ | ✓ | · | · | · | `result = GetCorruption()` | [Blizzard docs](../api/PlayerScript.md#getcorruption) |
| `GetCorruptionResistance` | ✓ | ✓ | · | · | · | `result = GetCorruptionResistance()` | [Blizzard docs](../api/PlayerScript.md#getcorruptionresistance) |
| `GetCraftButtonToken` | · | · | ✓ | ✓ | ✓ | `CraftCreateButton:SetText(getglobal(GetCraftButtonToken()));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:125`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftButtonToken) |
| `GetCraftCooldown` | · | · | ✓ | ✓ | ✓ | `local craftCooldownTime = GetCraftCooldown(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:368`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftCooldown) |
| `GetCraftDescription` | · | · | ✓ | ✓ | ✓ | `if ( GetCraftDescription(id) ) then` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:359`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftDescription) |
| `GetCraftDisplaySkillLine` | · | · | ✓ | ✓ | ✓ | `local name, rank, maxRank = GetCraftDisplaySkillLine();` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:136`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftDisplaySkillLine) |
| `GetCraftFilter` | · | · | ✓ | ✓ | ✓ | `return GetCraftFilter(index);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:64`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftFilter) |
| `GetCraftIcon` | · | · | ✓ | ✓ | ✓ | `CraftIcon:SetNormalTexture(GetCraftIcon(id));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:342`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftIcon) |
| `GetCraftInfo` | · | · | ✓ | ✓ | ✓ | `craftName, craftSubSpellName, craftType, numAvailable, isExpanded, trainingPointCost, requiredLevel = GetCraftInfo(craftIndex);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:196`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftInfo) |
| `GetCraftItemLink` | · | · | ✓ | ✓ | ✓ | `HandleModifiedItemClick(GetCraftItemLink(GetCraftSelectionIndex()));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:511`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftItemLink) |
| `GetCraftName` | · | · | ✓ | ✓ | ✓ | `CraftFrameTitleText:SetText(GetCraftName());` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:120`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftName) |
| `GetCraftNumMade` | · | · | ✓ | ✓ | ✓ | `local minMade,maxMade = GetCraftNumMade(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:345`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftNumMade) |
| `GetCraftNumReagents` | · | · | ✓ | ✓ | ✓ | `local numReagents = GetCraftNumReagents(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:377`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftNumReagents) |
| `GetCraftReagentInfo` | · | · | ✓ | ✓ | ✓ | `local reagentName, reagentTexture, reagentCount, playerReagentCount = GetCraftReagentInfo(id, i);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:380`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftReagentInfo) |
| `GetCraftReagentItemLink` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftReagentItemLink) |
| `GetCraftRecipeLink` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftRecipeLink) |
| `GetCraftSelectionIndex` | · | · | ✓ | ✓ | ✓ | `local selection = GetCraftSelectionIndex();` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:516`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSelectionIndex) |
| `GetCraftSkillLine` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSkillLine) |
| `GetCraftSlots` | · | · | ✓ | ✓ | ✓ | `for index, slot in ipairs({GetCraftSlots()}) do -- Dropdown table can change, so ensure we do not cache this.` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:76`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSlots) |
| `GetCraftSpellFocus` | · | · | ✓ | ✓ | ✓ | `local requiredTotems = BuildColoredListString(GetCraftSpellFocus(id));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:415`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSpellFocus) |
| `GetCreditsDisplayInfo` | ✓ | · | · | · | · | `info = GetCreditsDisplayInfo()` | [Blizzard docs](../api/Expansion.md#getcreditsdisplayinfo) |
| `GetCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCritChance()` | [Blizzard docs](../api/PlayerScript.md#getcritchance) |
| `GetCritChanceFromAgility` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(STAT_TOOLTIP_BONUS_AP, BreakUpLargeNumbers(attackPower)) .. format(statFrame.tooltip2, GetCritChanceFromAgility("player"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:802`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCritChanceFromAgility) |
| `GetCritChanceFromStat` | ✓ | · | · | · | · | `critChance = GetCritChanceFromStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getcritchancefromstat) |
| `GetCritChanceProvidesParryEffect` | ✓ | ✓ | · | · | · | `result = GetCritChanceProvidesParryEffect()` | [Blizzard docs](../api/PlayerScript.md#getcritchanceprovidesparryeffect) |
| `GetCriteriaSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCriteriaSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCriteriaSpell) |
| `GetCurrencyLink` | · | · | ✓ | ✓ | ✓ | `fixedLink = GetCurrencyLink(linkID);` | inferred from Blizzard UI (Era `Blizzard_UIPanelTemplates/Classic/UIPanelTemplates.lua:204`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrencyLink) |
| `GetCurrencyListInfo` | · | · | ✓ | ✓ | ✓ | `name, isHeader, isExpanded, isUnused, isWatched, count, icon, maxQuantity, maxEarnable, quantityEarned, isTradeable, itemID = GetCurrencyListInfo(index);` | inferred from Blizzard UI (Era `Blizzard_TokenUI/Blizzard_TokenUI.lua:71`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrencyListInfo) |
| `GetCurrencyListSize` | · | · | ✓ | ✓ | ✓ | `for index=1, GetCurrencyListSize() do` | inferred from Blizzard UI (Era `Blizzard_ActionBar/Classic/MainMenuBar.lua:35`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrencyListSize) |
| `GetCurrentArenaSeason` | ✓ | ✓ | ✓ | ✓ | ✓ | `season = GetCurrentArenaSeason()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentArenaSeason) |
| `GetCurrentArenaSeasonUsesTeams` | · | · | ✓ | ✓ | ✓ | `if ( not GetCurrentArenaSeasonUsesTeams() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:69`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentArenaSeasonUsesTeams) |
| `GetCurrentBindingSet` | ✓ | ✓ | ✓ | ✓ | ✓ | `which = GetCurrentBindingSet()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentBindingSet) |
| `GetCurrentCinematicSummary` | ✓ | ✓ | ✓ | ✓ | ✓ | `summary = GetCurrentCinematicSummary()` | [Blizzard docs](../api/Cinematic.md#getcurrentcinematicsummary) |
| `GetCurrentEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentEnvironment) |
| `GetCurrentEventID` | ✓ | ✓ | ✓ | ✓ | ✓ | `eventID = GetCurrentEventID()` | [Blizzard docs](../api/FrameScript.md#getcurrenteventid) |
| `GetCurrentGlyphNameForSpell` | ✓ | ✓ | · | · | · | `GetCurrentGlyphNameForSpell(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGlyphNameForSpell) |
| `GetCurrentGraphicsAPI` | ✓ | ✓ | ✓ | ✓ | ✓ | `gxAPI = GetCurrentGraphicsAPI()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGraphicsAPI) |
| `GetCurrentGraphicsSetting` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentGraphicsSetting()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGraphicsSetting) |
| `GetCurrentGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentGuildBankTab()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGuildBankTab) |
| `GetCurrentKeyBoardFocus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentKeyBoardFocus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentKeyBoardFocus) |
| `GetCurrentLevelFeatures` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentLevelFeatures(level)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentLevelFeatures) |
| `GetCurrentLevelSpells` | · | · | ✓ | ✓ | ✓ | `local spells = {GetCurrentLevelSpells(self.level)};` | inferred from Blizzard UI (Era `Blizzard_LevelUpDisplay/Cata/LevelUpDisplay.lua:353`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentLevelSpells) |
| `GetCurrentRegion` | ✓ | ✓ | ✓ | ✓ | ✓ | `region = GetCurrentRegion()` | [Blizzard docs](../api/Locale.md#getcurrentregion) |
| `GetCurrentRegionName` | ✓ | ✓ | ✓ | ✓ | ✓ | `regionName = GetCurrentRegionName()` | [Blizzard docs](../api/Expansion.md#getcurrentregionname) |
| `GetCurrentScaledResolution` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentScaledResolution()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentScaledResolution) |
| `GetCurrentTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCurrentTitle()` | [Blizzard docs](../api/Title.md#getcurrenttitle) |
| `GetCursorCenterPosition` | ✓ | · | · | · | · | `posX, posY = GetCursorCenterPosition()` | [Blizzard docs](../api/Input.md#getcursorcenterposition) |
| `GetCursorDelta` | ✓ | ✓ | ✓ | ✓ | ✓ | `deltaX, deltaY = GetCursorDelta()` | [Blizzard docs](../api/Input.md#getcursordelta) |
| `GetCursorInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCursorInfo()` | [Blizzard docs](../api/GameCursor.md#getcursorinfo) |
| `GetCursorMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetCursorMoney()` | [Blizzard docs](../api/GameCursor.md#getcursormoney) |
| `GetCursorPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `posX, posY = GetCursorPosition()` | [Blizzard docs](../api/Input.md#getcursorposition) |
| `GetDailyQuestsCompleted` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDailyQuestsCompleted()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDailyQuestsCompleted) |
| `GetDefaultLanguage` | ✓ | ✓ | ✓ | ✓ | ✓ | `language, languageID = GetDefaultLanguage()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDefaultLanguage) |
| `GetDefaultScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `scale = GetDefaultScale()` | [Blizzard docs](../api/Screen.md#getdefaultscale) |
| `GetDemotionRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDemotionRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDemotionRank) |
| `GetDifficultyInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, instanceType, isHeroic, isChallengeMode, displayHeroic, displayMythic, toggleDifficultyID, isLFR, minPlayers, maxPlayers, isUserSelectable = GetDifficultyInfo(difficultyID)` | [Blizzard docs](../api/Instance.md#getdifficultyinfo) |
| `GetDodgeChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDodgeChance()` | [Blizzard docs](../api/PlayerScript.md#getdodgechance) |
| `GetDodgeChanceFromAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDodgeChanceFromAttribute()` | [Blizzard docs](../api/PlayerScript.md#getdodgechancefromattribute) |
| `GetDownloadedPercentage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDownloadedPercentage()` | [Blizzard docs](../api/Streaming.md#getdownloadedpercentage) |
| `GetDuelerInfo` | · | · | ✓ | ✓ | ✓ | `local guid, level = GetDuelerInfo();` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/GameDialogDefs.lua:3603`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetDuelerInfo) |
| `GetDungeonDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDungeonDifficultyID()` | [Blizzard docs](../api/Instance.md#getdungeondifficultyid) |
| `GetDungeonForRandomSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDungeonForRandomSlot(randomID, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDungeonForRandomSlot) |
| `GetEclipseDirection` | · | · | ✓ | ✓ | ✓ | `local direction = GetEclipseDirection();` | inferred from Blizzard UI (Era `Blizzard_UnitFrame/Cata/EclipseBarFrame.lua:95`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetEclipseDirection) |
| `GetEditBoxMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetEditBoxMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetEditBoxMetatable) |
| `GetEquipmentNameFromSpell` | ✓ | ✓ | · | · | · | `GetEquipmentNameFromSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetEquipmentNameFromSpell) |
| `GetErrorCallstackHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetErrorCallstackHeight()` | [Blizzard docs](../api/FrameScript.md#geterrorcallstackheight) |
| `geterrorhandler` | ✓ | ✓ | ✓ | ✓ | ✓ | `handler = geterrorhandler()` | [wiki](https://warcraft.wiki.gg/wiki/API_geterrorhandler) |
| `GetEventCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetEventCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#geteventcpuusage) |
| `GetEventTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `totalElapsedTime, numExecutedHandlers, slowestHandlerName, slowestHandlerTime = GetEventTime(eventProfileIndex)` | [Blizzard docs](../api/FrameScript.md#geteventtime) |
| `GetEvictionTimeRemaining` | ✓ | · | · | · | · | `result = GetEvictionTimeRemaining()` | [Blizzard docs](../api/PlayerScript.md#getevictiontimeremaining) |
| `GetExpansionDisplayInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetExpansionDisplayInfo(expansionLevel, desiredReleaseType?)` | [Blizzard docs](../api/Expansion.md#getexpansiondisplayinfo) |
| `GetExpansionForLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetExpansionForLevel(playerLevel)` | [Blizzard docs](../api/Expansion.md#getexpansionforlevel) |
| `GetExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getexpansionlevel) |
| `GetExpansionTrialInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `isExpansionTrialAccount, expansionTrialRemainingSeconds = GetExpansionTrialInfo()` | [Blizzard docs](../api/Expansion.md#getexpansiontrialinfo) |
| `GetExpertise` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainhandExpertise, offhandExpertise, rangedExpertise = GetExpertise()` | [Blizzard docs](../api/PlayerScript.md#getexpertise) |
| `GetExpertisePercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent = GetExpertisePercent()` | [Blizzard docs](../api/PlayerScript.md#getexpertisepercent) |
| `GetFactionInfo` | · | · | ✓ | ✓ | ✓ | `local name, description, standingID, barMin, barMax, barValue, atWarWith, canToggleAtWar, isHeader, isCollapsed, hasRep, isWatched, isChild, factionID, hasBonusRepGain, canBeLFGBonus = GetFactionInfo(factionIndex);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:40`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetFactionInfo) |
| `GetFactionInfoByID` | · | · | ✓ | ✓ | ✓ | `factionName = format(REWARD_REPUTATION, GetFactionInfoByID(factionID));` | inferred from Blizzard UI (Era `Blizzard_QuestChoice/Blizzard_QuestChoice.lua:144`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetFactionInfoByID) |
| `GetFailedPVPTalentIDs` | ✓ | ✓ | · | · | · | `GetFailedPVPTalentIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFailedPVPTalentIDs) |
| `GetFailedTalentIDs` | ✓ | ✓ | · | · | · | `GetFailedTalentIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFailedTalentIDs) |
| `GetFileIDFromPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `fileID = GetFileIDFromPath(filePath)` | [Blizzard docs](../api/Client.md#getfileidfrompath) |
| `GetFileStreamingStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetFileStreamingStatus()` | [Blizzard docs](../api/Streaming.md#getfilestreamingstatus) |
| `GetFilteredAchievementID` | ✓ | ✓ | ✓ | ✓ | ✓ | `achievementID = GetFilteredAchievementID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFilteredAchievementID) |
| `GetFirstBagBankSlotIndex` | · | · | ✓ | ✓ | ✓ | `BankFrameItemButton_UpdateLocked(BankSlotsFrame["Bag"..(slot-GetFirstBagBankSlotIndex())]);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:266`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetFirstBagBankSlotIndex) |
| `GetFirstTradeSkill` | · | · | ✓ | ✓ | ✓ | `TradeSkillFrame_SetSelection(GetFirstTradeSkill());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:41`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetFirstTradeSkill) |
| `GetFlexRaidDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetFlexRaidDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlexRaidDungeonInfo) |
| `GetFlyoutID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetFlyoutID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutID) |
| `GetFlyoutInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, numSlots, isKnown = GetFlyoutInfo(flyoutID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutInfo) |
| `GetFlyoutSlotInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `flyoutSpellID, overrideSpellID, isKnown, spellName, slotSpecID = GetFlyoutSlotInfo(flyoutID, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutSlotInfo) |
| `GetFollowerTypeIDFromSpell` | ✓ | ✓ | · | · | · | `GetFollowerTypeIDFromSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFollowerTypeIDFromSpell) |
| `GetFontInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetFontInfo(fontObject)` | [Blizzard docs](../api/Font.md#getfontinfo) |
| `GetFonts` | ✓ | ✓ | ✓ | ✓ | ✓ | `fontNames = GetFonts()` | [Blizzard docs](../api/Font.md#getfonts) |
| `GetFontStringMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetFontStringMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFontStringMetatable) |
| `GetFrameCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetFrameCPUUsage(frame, includeChildren)` | [Blizzard docs](../api/PerformanceScript.md#getframecpuusage) |
| `GetFrameMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetFrameMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFrameMetatable) |
| `GetFramerate` | ✓ | ✓ | ✓ | ✓ | ✓ | `framerate = GetFramerate()` | [Blizzard docs](../api/Client.md#getframerate) |
| `GetFramesRegisteredForEvent` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetFramesRegisteredForEvent(event)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFramesRegisteredForEvent) |
| `GetFunctionCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetFunctionCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#getfunctioncpuusage) |
| `GetGameMessageInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `errorName, soundKitID, voiceID = GetGameMessageInfo(gameErrorIndex)` | [Blizzard docs](../api/GameError.md#getgamemessageinfo) |
| `GetGameTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `hour, minute = GetGameTime()` | [Blizzard docs](../api/SystemTime.md#getgametime) |
| `GetGlancingBlowChance` | ✓ | · | · | · | · | `result = GetGlancingBlowChance(playerWeaponSkill?, targetDefenseSkill)` | [Blizzard docs](../api/PlayerScript.md#getglancingblowchance) |
| `GetGlancingBlowPenalty` | ✓ | · | · | · | · | `result = GetGlancingBlowPenalty(playerWeaponSkill?, targetDefenseSkill)` | [Blizzard docs](../api/PlayerScript.md#getglancingblowpenalty) |
| `GetGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGlobalEnvironment) |
| `GetGlyphClearInfo` | · | · | · | · | ✓ | `local name, count, _, _, cost = GetGlyphClearInfo();` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:14`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetGlyphClearInfo) |
| `GetGlyphInfo` | · | · | · | · | ✓ | `local name, glyphType, isKnown, icon, glyphID, _, subText = GetGlyphInfo(index);` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:258`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetGlyphInfo) |
| `GetGlyphSocketInfo` | · | · | · | · | ✓ | `local enabled, glyphType, glyphTooltipIndex, glyphSpell, iconFilename, glyphID = GetGlyphSocketInfo(id, talentGroup);` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:429`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetGlyphSocketInfo) |
| `GetGMStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGMStatus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGMStatus) |
| `GetGMTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGMTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGMTicket) |
| `GetGraphicsAPIs` | ✓ | ✓ | ✓ | ✓ | ✓ | `cvarValues = GetGraphicsAPIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGraphicsAPIs) |
| `GetGraphicsCVarValueForQualityLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGraphicsCVarValueForQualityLevel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGraphicsCVarValueForQualityLevel) |
| `GetGreetingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGreetingText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGreetingText) |
| `GetGroupMemberCounts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGroupMemberCounts()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGroupMemberCounts) |
| `GetGroupPreviewTalentPointsSpent` | · | · | ✓ | ✓ | ✓ | `local unspentPoints = talentPoints - GetGroupPreviewTalentPointsSpent(TalentFrame.pet, TalentFrame.talentGroup);` | inferred from Blizzard UI (Forever `Blizzard_FrameXML/Cata/TalentFrameBase.lua:379`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetGroupPreviewTalentPointsSpent) |
| `GetGuildAchievementMemberInfo` | ✓ | ✓ | · | · | ✓ | `leftMemberName = GetGuildAchievementMemberInfo(achievementID, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementMemberInfo) |
| `GetGuildAchievementMembers` | ✓ | ✓ | · | · | ✓ | `GetGuildAchievementMembers(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementMembers) |
| `GetGuildAchievementNumMembers` | ✓ | ✓ | · | · | ✓ | `numMembers = GetGuildAchievementNumMembers(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementNumMembers) |
| `GetGuildBankBonusDepositMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankBonusDepositMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankBonusDepositMoney) |
| `GetGuildBankItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, itemCount, locked, isFiltered, quality = GetGuildBankItemInfo(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankItemInfo) |
| `GetGuildBankItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetGuildBankItemLink(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankItemLink) |
| `GetGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `retVal1 = GetGuildBankMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankMoney) |
| `GetGuildBankMoneyTransaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `transactionType, name, amount, years, months, days, hours = GetGuildBankMoneyTransaction(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankMoneyTransaction) |
| `GetGuildBankTabCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankTabCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabCost) |
| `GetGuildBankTabInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, isViewable, canDeposit, numWithdrawals, remainingWithdrawals, filtered = GetGuildBankTabInfo(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabInfo) |
| `GetGuildBankTabPermissions` | ✓ | ✓ | ✓ | ✓ | ✓ | `canView, canDeposit, canEdit, stacksPerDay = GetGuildBankTabPermissions(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabPermissions) |
| `GetGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankText(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankText) |
| `GetGuildBankTransaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `type, name, itemLink, count, tab1, tab2, year, month, day, hour = GetGuildBankTransaction(tab, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTransaction) |
| `GetGuildBankWithdrawGoldLimit` | ✓ | ✓ | ✓ | ✓ | ✓ | `dailyWithdrawLimit = GetGuildBankWithdrawGoldLimit()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankWithdrawGoldLimit) |
| `GetGuildBankWithdrawMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `withdrawLimit = GetGuildBankWithdrawMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankWithdrawMoney) |
| `GetGuildCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildCategoryList) |
| `GetGuildChallengeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildChallengeInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildChallengeInfo) |
| `GetGuildCharterCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildCharterCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildCharterCost) |
| `GetGuildEventInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildEventInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildEventInfo) |
| `GetGuildFactionGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildFactionGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildFactionGroup) |
| `GetGuildFactionInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildFactionInfo) |
| `GetGuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `guildName, guildRankName, guildRankIndex, realm = GetGuildInfo(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildInfo) |
| `GetGuildLogoInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildLogoInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildLogoInfo) |
| `GetGuildMemberRecipes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildMemberRecipes(name, skillLineID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildMemberRecipes) |
| `GetGuildNewsFilters` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsFilters()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsFilters) |
| `GetGuildNewsMemberName` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsMemberName(index, nameIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsMemberName) |
| `GetGuildNewsSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsSort()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsSort) |
| `GetGuildPerkInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildPerkInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildPerkInfo) |
| `GetGuildRecipeInfoPostQuery` | ✓ | ✓ | ✓ | ✓ | ✓ | `professionID, recipeID, numMembers = GetGuildRecipeInfoPostQuery()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRecipeInfoPostQuery) |
| `GetGuildRecipeMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, online = GetGuildRecipeMember(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRecipeMember) |
| `GetGuildRenameRequired` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRenameRequired()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRenameRequired) |
| `GetGuildRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRewardInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRewardInfo) |
| `GetGuildRosterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rankName, rankIndex, level, classDisplayName, zone, publicNote, officerNote, isOnline, status, class, achievementPoints, achievementRank, isMobile, canSoR, repStanding, guid = GetGuildRosterInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterInfo) |
| `GetGuildRosterLargestAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRosterLargestAchievementPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterLargestAchievementPoints) |
| `GetGuildRosterLastOnline` | ✓ | ✓ | ✓ | ✓ | ✓ | `yearsOffline, monthsOffline, daysOffline, hoursOffline = GetGuildRosterLastOnline(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterLastOnline) |
| `GetGuildRosterSelection` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetGuildRosterSelection()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterSelection) |
| `GetGuildRosterShowOffline` | ✓ | ✓ | ✓ | ✓ | ✓ | `showoffline = GetGuildRosterShowOffline()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterShowOffline) |
| `GetGuildTabardFiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `tabardBackgroundUpper, tabardBackgroundLower, tabardEmblemUpper, tabardEmblemLower, tabardBorderUpper, tabardBorderLower = GetGuildTabardFiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildTabardFiles) |
| `GetGuildTradeSkillInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillID, isCollapsed, iconTexture, headerName, numOnline, numVisible, numPlayers, playerName, playerNameWithRealm, class, online, zone, skill, classFileName, isMobile, isAway = GetGuildTradeSkillInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildTradeSkillInfo) |
| `GetHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetHaste()` | [Blizzard docs](../api/PlayerScript.md#gethaste) |
| `GetHealthRegen` | ✓ | · | · | · | · | `healthRegen, combatHealthRegen = GetHealthRegen()` | [Blizzard docs](../api/PlayerScript.md#gethealthregen) |
| `GetHealthRegenFromSpirit` | ✓ | · | · | · | · | `healthRegen, combatHealthRegen = GetHealthRegenFromSpirit()` | [Blizzard docs](../api/PlayerScript.md#gethealthregenfromspirit) |
| `GetHitModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetHitModifier()` | [Blizzard docs](../api/PlayerScript.md#gethitmodifier) |
| `GetHomePartyInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `homePlayers = GetHomePartyInfo(homePlayers)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetHomePartyInfo) |
| `GetInboxHeaderInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, hasItem, wasRead, wasReturned, textCreated, canReply, isGM = GetInboxHeaderInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxHeaderInfo) |
| `GetInboxInvoiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `invoiceType, itemName, playerName, bid, buyout, deposit, consignment, moneyDelay, etaHour, etaMin, count, commerceAuction = GetInboxInvoiceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxInvoiceInfo) |
| `GetInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, itemID, texture, count, quality, canUse = GetInboxItem(index, itemIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxItem) |
| `GetInboxItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetInboxItemLink(message, attachment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxItemLink) |
| `GetInboxNumItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems, totalItems = GetInboxNumItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxNumItems) |
| `GetInboxText` | ✓ | ✓ | ✓ | ✓ | ✓ | `bodyText, stationaryMiddle, stationaryEdge, isTakeable, isInvoice, isConsortium = GetInboxText(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxText) |
| `GetInspectArenaData` | ✓ | ✓ | ✓ | ✓ | ✓ | `rating, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon = GetInspectArenaData(bracketId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectArenaData) |
| `GetInspectArenaTeamData` | · | · | ✓ | ✓ | ✓ | `teamName, teamSize = GetInspectArenaTeamData(i);` | inferred from Blizzard UI (Era `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:145`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectArenaTeamData) |
| `GetInspectHonorData` | ✓ | ✓ | ✓ | ✓ | ✓ | `todayHK, todayHonor, yesterdayHK, yesterdayHonor, lifetimeHK, lifetimeRank = GetInspectHonorData()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectHonorData) |
| `GetInspectPVPRankProgress` | · | · | ✓ | ✓ | ✓ | `InspectHonorFrameProgressBar:SetValue(GetInspectPVPRankProgress());` | inferred from Blizzard UI (Era `Blizzard_InspectUI/Vanilla/InspectHonorFrame.lua:72`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectPVPRankProgress) |
| `GetInspectSpecialization` | · | · | ✓ | ✓ | ✓ | `id = GetInspectSpecialization(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectSpecialization) |
| `GetInspectTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetInspectTalent()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectTalent) |
| `GetInstanceBootTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetInstanceBootTimeRemaining()` | [Blizzard docs](../api/Instance.md#getinstanceboottimeremaining) |
| `GetInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic, instanceID, instanceGroupSize, lfgDungeonID, hasWorldTier = GetInstanceInfo()` | [Blizzard docs](../api/Instance.md#getinstanceinfo) |
| `GetInstanceLockTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft, extending, encountersTotal, encountersCompleted = GetInstanceLockTimeRemaining()` | [Blizzard docs](../api/Instance.md#getinstancelocktimeremaining) |
| `GetInstanceLockTimeRemainingEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `encounterName, texture, isKilled, ineligible = GetInstanceLockTimeRemainingEncounter(encounterIndex)` | [Blizzard docs](../api/Instance.md#getinstancelocktimeremainingencounter) |
| `GetInventoryAlertStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `alertStatus = GetInventoryAlertStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryAlertStatus) |
| `GetInventoryItemBroken` | ✓ | ✓ | ✓ | ✓ | ✓ | `isBroken = GetInventoryItemBroken(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemBroken) |
| `GetInventoryItemCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `start, duration, enable = GetInventoryItemCooldown(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemCooldown) |
| `GetInventoryItemCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `count = GetInventoryItemCount(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemCount) |
| `GetInventoryItemDurability` | ✓ | ✓ | ✓ | ✓ | ✓ | `current, maximum = GetInventoryItemDurability(invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemDurability) |
| `GetInventoryItemEquippedUnusable` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetInventoryItemEquippedUnusable(unit, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemEquippedUnusable) |
| `GetInventoryItemGems` | · | · | ✓ | ✓ | ✓ | `gem1, gem2, gem3 = GetInventoryItemGems(slot);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/Wrath/EquipmentManager.lua:288`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemGems) |
| `GetInventoryItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemId, unknown = GetInventoryItemID(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemID) |
| `GetInventoryItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetInventoryItemLink(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemLink) |
| `GetInventoryItemQuality` | ✓ | ✓ | ✓ | ✓ | ✓ | `quality = GetInventoryItemQuality(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemQuality) |
| `GetInventoryItemsForSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `returnTable = GetInventoryItemsForSlot(slot, returnTable, transmogrify?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemsForSlot) |
| `GetInventoryItemTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture = GetInventoryItemTexture(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemTexture) |
| `GetInventorySlotInfo` | · | · | ✓ | ✓ | ✓ | `invSlotId, textureName, checkRelic = GetInventorySlotInfo(invSlotName)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventorySlotInfo) |
| `GetInviteConfirmationInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `confirmationType, name, guid, rolesInvalid, willConvertToRaid, level, spec, itemLevel = GetInviteConfirmationInfo(guid)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInviteConfirmationInfo) |
| `GetInviteReferralInfo` | · | · | ✓ | ✓ | ✓ | `local suggesterGuid, suggesterName, relationship, isQuickJoin = GetInviteReferralInfo(firstInvite);` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/InviteConfirmationDialog.lua:16`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetInviteReferralInfo) |
| `GetItemLevelColor` | ✓ | ✓ | · | · | · | `r, g, b = GetItemLevelColor()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetItemLevelColor) |
| `GetItemStatDelta` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetItemStatDelta) |
| `GetItemStats` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetItemStats) |
| `GetJailersTowerLevel` | ✓ | ✓ | · | · | · | `result = GetJailersTowerLevel()` | [Blizzard docs](../api/PlayerScript.md#getjailerstowerlevel) |
| `GetJournalInfoForSpellConfirmation` | ✓ | ✓ | · | · | · | `GetJournalInfoForSpellConfirmation(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetJournalInfoForSpellConfirmation) |
| `GetLanguageByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `language, languageID = GetLanguageByIndex(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLanguageByIndex) |
| `GetLatestCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestCompletedAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestCompletedAchievements) |
| `GetLatestCompletedComparisonAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestCompletedComparisonAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestCompletedComparisonAchievements) |
| `GetLatestThreeSenders` | ✓ | ✓ | ✓ | ✓ | ✓ | `sender1, sender2, sender3 = GetLatestThreeSenders()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestThreeSenders) |
| `GetLatestUpdatedComparisonStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestUpdatedComparisonStats()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestUpdatedComparisonStats) |
| `GetLatestUpdatedStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestUpdatedStats()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestUpdatedStats) |
| `GetLegacyRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetLegacyRaidDifficultyID()` | [Blizzard docs](../api/Instance.md#getlegacyraiddifficultyid) |
| `GetLFDChoiceCollapseState` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDChoiceCollapseState(LFGCollapseList)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDChoiceCollapseState) |
| `GetLFDChoiceEnabledState` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDChoiceEnabledState(LFGEnabledList)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDChoiceEnabledState) |
| `GetLFDChoiceOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDChoiceOrder(LFDDungeonList)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDChoiceOrder) |
| `GetLFDLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDLockInfo(dungeonID, playerIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDLockInfo) |
| `GetLFDLockPlayerCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDLockPlayerCount()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDLockPlayerCount) |
| `GetLFDRoleLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDRoleLockInfo(dungeonID, roleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDRoleLockInfo) |
| `GetLFDRoleRestrictions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFDRoleRestrictions(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFDRoleRestrictions) |
| `GetLFGBootProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `inProgress, didVote, myVote, targetName, totalVotes, bootVotes, timeLeft, reason = GetLFGBootProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGBootProposal) |
| `GetLFGCategoryForID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCategoryForID(partySlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCategoryForID) |
| `GetLFGCompletionReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionReward()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionReward) |
| `GetLFGCompletionRewardItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionRewardItem(rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionRewardItem) |
| `GetLFGCompletionRewardItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionRewardItemLink(rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionRewardItemLink) |
| `GetLFGDeserterExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiryTime = GetLFGDeserterExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDeserterExpiration) |
| `GetLFGDungeonEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `bossName, texture, isKilled, unknown4 = GetLFGDungeonEncounterInfo(dungeonID, encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonEncounterInfo) |
| `GetLFGDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalker, name2, minGearLevel, isScalingDungeon, lfgMapID = GetLFGDungeonInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonInfo) |
| `GetLFGDungeonNumEncounters` | ✓ | ✓ | ✓ | ✓ | ✓ | `numEncounters, numCompleted = GetLFGDungeonNumEncounters(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonNumEncounters) |
| `GetLFGDungeonRewardCapBarInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `currencyID, dungeonID, quantity, limit, overallQuantity, overallLimit, periodPurseQuantity, periodPurseLimit, purseQuantity, purseLimit = GetLFGDungeonRewardCapBarInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardCapBarInfo) |
| `GetLFGDungeonRewardCapInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardCapInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardCapInfo) |
| `GetLFGDungeonRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardInfo(dungeonID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardInfo) |
| `GetLFGDungeonRewardLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardLink(dungeonID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardLink) |
| `GetLFGDungeonRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewards(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewards) |
| `GetLFGDungeonShortageRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonShortageRewardInfo(dungeonID, shortageIndex, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonShortageRewardInfo) |
| `GetLFGDungeonShortageRewardLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonShortageRewardLink(dungeonID, shortageIndex, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonShortageRewardLink) |
| `GetLFGInfoServer` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInfoServer(category, lfgID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInfoServer) |
| `GetLFGInviteRoleAvailability` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInviteRoleAvailability(roleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInviteRoleAvailability) |
| `GetLFGInviteRoleRestrictions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInviteRoleRestrictions(roleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInviteRoleRestrictions) |
| `GetLFGProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `proposalExists, id, typeID, subtypeID, name, texture, role, hasResponded, totalEncounters, completedEncounters, numMembers, isLeader, isHoliday, proposalCategory = GetLFGProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposal) |
| `GetLFGProposalEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGProposalEncounter(encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposalEncounter) |
| `GetLFGProposalMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGProposalMember(memberIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposalMember) |
| `GetLFGQueuedList` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGQueuedList(category, table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGQueuedList) |
| `GetLFGQueueStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasData, leaderNeeds, tankNeeds, healerNeeds, dpsNeeds, totalTanks, totalHealers, totalDPS, instanceType, instanceSubType, instanceName, averageWait, tankWait, healerWait, dpsWait, myWait, queuedTime, activeID = GetLFGQueueStats(category, activeID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGQueueStats) |
| `GetLFGRandomCooldownExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiryTime = GetLFGRandomCooldownExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRandomCooldownExpiration) |
| `GetLFGRandomDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficultyID, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalker, name2, minGearLevel, isScalingDungeon = GetLFGRandomDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRandomDungeonInfo) |
| `GetLFGReadyCheckUpdate` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGReadyCheckUpdate()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGReadyCheckUpdate) |
| `GetLFGReadyCheckUpdateBattlegroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGReadyCheckUpdateBattlegroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGReadyCheckUpdateBattlegroundInfo) |
| `GetLFGRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLeader, isTank, isHealer, isDPS = GetLFGRoles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoles) |
| `GetLFGRoleShortageRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `eligible, forTank, forHealer, forDamage, itemCount, money, xp = GetLFGRoleShortageRewards(dungeonID, shortageSeverity)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleShortageRewards) |
| `GetLFGRoleUpdate` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGRoleUpdate()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdate) |
| `GetLFGRoleUpdateBattlegroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `queueName = GetLFGRoleUpdateBattlegroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateBattlegroundInfo) |
| `GetLFGRoleUpdateMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGRoleUpdateMember(memberIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateMember) |
| `GetLFGRoleUpdateSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `dungeonID, dungeonType, dungeonSubType = GetLFGRoleUpdateSlot(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateSlot) |
| `GetLFGSuspendedPlayers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGSuspendedPlayers(category)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGSuspendedPlayers) |
| `GetLFRChoiceOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `raidList = GetLFRChoiceOrder(LFRRaidList)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFRChoiceOrder) |
| `GetLifesteal` | ✓ | ✓ | · | · | · | `result = GetLifesteal()` | [Blizzard docs](../api/PlayerScript.md#getlifesteal) |
| `GetLocale` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetLocale()` | [Blizzard docs](../api/Locale.md#getlocale) |
| `GetLocalGameTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `hour, minute = GetLocalGameTime()` | [Blizzard docs](../api/SystemTime.md#getlocalgametime) |
| `GetLooseMacroIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLooseMacroIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLooseMacroIcons) |
| `GetLooseMacroItemIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLooseMacroItemIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLooseMacroItemIcons) |
| `GetLootInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetLootInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootInfo) |
| `GetLootRollItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, name, count, quality, bindOnPickUp, canNeed, canGreed, canDisenchant, reasonNeed, reasonGreed, reasonDisenchant, deSkillRequired, canTransmog = GetLootRollItemInfo(rollID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollItemInfo) |
| `GetLootRollItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetLootRollItemLink(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollItemLink) |
| `GetLootRollTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetLootRollTimeLeft(rollID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollTimeLeft) |
| `GetLootSlotInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `lootIcon, lootName, lootQuantity, currencyID, lootQuality, locked, isQuestItem, questID, isActive, isCoin = GetLootSlotInfo(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotInfo) |
| `GetLootSlotLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetLootSlotLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotLink) |
| `GetLootSlotType` | ✓ | ✓ | ✓ | ✓ | ✓ | `slotType = GetLootSlotType(slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotType) |
| `GetLootSourceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `guid, quantity = GetLootSourceInfo(lootSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSourceInfo) |
| `GetLootSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `specializationID = GetLootSpecialization()` | [Blizzard docs](../api/PlayerScript.md#getlootspecialization) |
| `GetLootThreshold` | ✓ | ✓ | ✓ | ✓ | ✓ | `threshold = GetLootThreshold()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootThreshold) |
| `GetMacroBody` | ✓ | ✓ | ✓ | ✓ | ✓ | `body = GetMacroBody(macro)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroBody) |
| `GetMacroIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMacroIcons(table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroIcons) |
| `GetMacroIndexByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `macroSlot = GetMacroIndexByName(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroIndexByName) |
| `GetMacroInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, body = GetMacroInfo(macro)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroInfo) |
| `GetMacroItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemLink = GetMacroItem(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroItem) |
| `GetMacroItemIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMacroItemIcons(table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroItemIcons) |
| `GetMacroSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `id = GetMacroSpell(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroSpell) |
| `GetMajorTalentTreeBonuses` | · | · | ✓ | ✓ | ✓ | `bonuses =  {GetMajorTalentTreeBonuses(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:790`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMajorTalentTreeBonuses) |
| `GetManaRegen` | ✓ | ✓ | ✓ | ✓ | ✓ | `baseManaRegen, castingManaRegen = GetManaRegen()` | [Blizzard docs](../api/PlayerScript.md#getmanaregen) |
| `GetManaRegenFromSpirit` | ✓ | · | · | · | · | `powerRegen, combatPowerRegen = GetManaRegenFromSpirit()` | [Blizzard docs](../api/PlayerScript.md#getmanaregenfromspirit) |
| `GetMasterLootCandidate` | ✓ | ✓ | ✓ | ✓ | ✓ | `candidate = GetMasterLootCandidate(slot, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMasterLootCandidate) |
| `GetMastery` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetMastery()` | [Blizzard docs](../api/PlayerScript.md#getmastery) |
| `GetMasteryEffect` | ✓ | ✓ | ✓ | ✓ | ✓ | `masteryEffect, bonusCoefficient = GetMasteryEffect()` | [Blizzard docs](../api/PlayerScript.md#getmasteryeffect) |
| `GetMaxBattlefieldID` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxBattlefieldID = GetMaxBattlefieldID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxBattlefieldID) |
| `GetMaxCombatRatingBonus` | · | · | ✓ | ✓ | ✓ | `local maxBonus = GetMaxCombatRatingBonus(CR_RESILIENCE_CRIT_TAKEN);` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Wrath/PaperDollFrame.lua:683`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxCombatRatingBonus) |
| `GetMaxDailyQuests` | · | · | ✓ | ✓ | ✓ | `QuestLogDailyQuestCount:SetFormattedText(QUEST_LOG_DAILY_COUNT_TEMPLATE, dailyQuestsComplete, GetMaxDailyQuests());` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/TBC/QuestLogFrame.lua:878`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxDailyQuests) |
| `GetMaximumExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetMaximumExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getmaximumexpansionlevel) |
| `GetMaxLevelForExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxLevel = GetMaxLevelForExpansionLevel(expansionLevel)` | [Blizzard docs](../api/Expansion.md#getmaxlevelforexpansionlevel) |
| `GetMaxLevelForLatestExpansion` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxLevel = GetMaxLevelForLatestExpansion()` | [Blizzard docs](../api/Expansion.md#getmaxlevelforlatestexpansion) |
| `GetMaxLevelForPlayerExpansion` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxLevel = GetMaxLevelForPlayerExpansion()` | [Blizzard docs](../api/Expansion.md#getmaxlevelforplayerexpansion) |
| `GetMaxNumCUFProfiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMaxNumCUFProfiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxNumCUFProfiles) |
| `GetMaxPlayerLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxPlayerLevel = GetMaxPlayerLevel()` | [Blizzard docs](../api/PlayerScript.md#getmaxplayerlevel) |
| `GetMaxRenderScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMaxRenderScale()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxRenderScale) |
| `GetMaxRewardCurrencies` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMaxRewardCurrencies()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxRewardCurrencies) |
| `GetMaxTalentTier` | ✓ | ✓ | · | · | · | `tiers = GetMaxTalentTier()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxTalentTier) |
| `GetMeleeHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetMeleeHaste()` | [Blizzard docs](../api/PlayerScript.md#getmeleehaste) |
| `GetMerchantFilter` | ✓ | ✓ | · | · | · | `GetMerchantFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantFilter) |
| `GetMerchantItemCostInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemCount = GetMerchantItemCostInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemCostInfo) |
| `GetMerchantItemCostItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemTexture, itemValue, itemLink, currencyName = GetMerchantItemCostItem(index, itemIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemCostItem) |
| `GetMerchantItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemID = GetMerchantItemID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemID) |
| `GetMerchantItemInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, price, stackCount, numAvailable, isPurchasable, isUsable, extendedCost, currencyID = GetMerchantItemInfo(index);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/MerchantFrame.lua:200`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemInfo) |
| `GetMerchantItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetMerchantItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemLink) |
| `GetMerchantItemMaxStack` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxStack = GetMerchantItemMaxStack(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemMaxStack) |
| `GetMerchantNumItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems = GetMerchantNumItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantNumItems) |
| `GetMinimapZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetMinimapZoneText()` | [Blizzard docs](../api/ZoneScript.md#getminimapzonetext) |
| `GetMinimumExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetMinimumExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getminimumexpansionlevel) |
| `GetMinorTalentTreeBonuses` | · | · | ✓ | ✓ | ✓ | `bonuses = {GetMinorTalentTreeBonuses(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:810`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMinorTalentTreeBonuses) |
| `GetMinRenderScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMinRenderScale()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMinRenderScale) |
| `GetMirrorTimerInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, startValue, maxValue, scale, paused, label, spellID = GetMirrorTimerInfo(timerIndex)` | [Blizzard docs](../api/MirrorTimer.md#getmirrortimerinfo) |
| `GetMirrorTimerProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `progress = GetMirrorTimerProgress(timerName)` | [Blizzard docs](../api/MirrorTimer.md#getmirrortimerprogress) |
| `GetModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `key = GetModifiedClick(action)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetModifiedClick) |
| `GetModifiedClickAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetModifiedClickAction(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetModifiedClickAction) |
| `GetModResilienceDamageReduction` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetModResilienceDamageReduction()` | [Blizzard docs](../api/PlayerScript.md#getmodresiliencedamagereduction) |
| `GetMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetMoney()` | [Blizzard docs](../api/PlayerScript.md#getmoney) |
| `GetMonitorAspectRatio` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMonitorAspectRatio()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMonitorAspectRatio) |
| `GetMonitorCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMonitorCount()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMonitorCount) |
| `GetMonitorName` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMonitorName()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMonitorName) |
| `GetMouseButtonClicked` | ✓ | ✓ | ✓ | ✓ | ✓ | `buttonName = GetMouseButtonClicked()` | [Blizzard docs](../api/Input.md#getmousebuttonclicked) |
| `GetMouseButtonName` | ✓ | ✓ | ✓ | ✓ | ✓ | `buttonName = GetMouseButtonName(button)` | [Blizzard docs](../api/Input.md#getmousebuttonname) |
| `GetMouseFoci` | ✓ | ✓ | ✓ | ✓ | ✓ | `region = GetMouseFoci()` | [Blizzard docs](../api/Input.md#getmousefoci) |
| `GetMovieDownloadProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `inProgress, downloaded, total = GetMovieDownloadProgress(movieId)` | [Blizzard docs](../api/Movie.md#getmoviedownloadprogress) |
| `GetMultiCastTotemSpells` | ✓ | ✓ | ✓ | ✓ | ✓ | `totem1, totem2, totem3, totem4, totem5, totem6, totem7 = GetMultiCastTotemSpells(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMultiCastTotemSpells) |
| `GetNativeRealmID` | ✓ | ✓ | ✓ | ✓ | ✓ | `nativeRealmID = GetNativeRealmID()` | [Blizzard docs](../api/ConnectionScript.md#getnativerealmid) |
| `GetNegativeCorruptionEffectInfo` | ✓ | ✓ | · | · | · | `corruptionEffects = GetNegativeCorruptionEffectInfo()` | [Blizzard docs](../api/Unit.md#getnegativecorruptioneffectinfo) |
| `GetNetIpTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `ipTypes = GetNetIpTypes()` | [Blizzard docs](../api/ConnectionScript.md#getnetiptypes) |
| `GetNetStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `in, out, latencyList = GetNetStats()` | [Blizzard docs](../api/ConnectionScript.md#getnetstats) |
| `GetNextAchievement` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextID, completed = GetNextAchievement(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextAchievement) |
| `GetNextAvailableRaidTargetMarkerIndex` | ✓ | · | · | · | · | `nextAvailableRaidTargetMarkerIndex = GetNextAvailableRaidTargetMarkerIndex(startIndex, reverseSearch, wrapSearch, treatDeadNonFriendlyAsAvailable)` | [Blizzard docs](../api/RaidMarkers.md#getnextavailableraidtargetmarkerindex) |
| `GetNextCompleatedTutorial` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNextCompleatedTutorial(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextCompleatedTutorial) |
| `GetNextPendingInviteConfirmation` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNextPendingInviteConfirmation()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextPendingInviteConfirmation) |
| `GetNextPetTalentLevel` | · | · | ✓ | ✓ | ✓ | `local nextPetTalentLevel = GetNextPetTalentLevel();` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:1249`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNextPetTalentLevel) |
| `GetNextStableSlotCost` | · | · | ✓ | ✓ | ✓ | `elseif ( GetMoney() >= GetNextStableSlotCost() ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PetStable.lua:208`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNextStableSlotCost) |
| `GetNextTalentLevel` | · | · | ✓ | ✓ | ✓ | `if self.level == GetNextTalentLevel(self.level-1)  then` | inferred from Blizzard UI (Era `Blizzard_LevelUpDisplay/Cata/LevelUpDisplay.lua:348`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNextTalentLevel) |
| `GetNormalizedRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetNormalizedRealmName()` | [Blizzard docs](../api/PlayerScript.md#getnormalizedrealmname) |
| `GetNumActiveQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `numActiveQuests = GetNumActiveQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumActiveQuests) |
| `GetNumArchaeologyRaces` | ✓ | ✓ | · | · | ✓ | `numRaces = GetNumArchaeologyRaces()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArchaeologyRaces) |
| `GetNumArenaOpponents` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumArenaOpponents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaOpponents) |
| `GetNumArenaOpponentSpecs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumArenaOpponentSpecs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaOpponentSpecs) |
| `GetNumArenaTeamMembers` | · | · | ✓ | ✓ | ✓ | `local numMembers = GetNumArenaTeamMembers(id, 1);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:406`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaTeamMembers) |
| `GetNumArtifactsByRace` | ✓ | ✓ | · | · | ✓ | `numProjects = GetNumArtifactsByRace(raceIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArtifactsByRace) |
| `GetNumAuctionItems` | · | · | ✓ | ✓ | ✓ | `local numBatchAuctions, totalAuctions = GetNumAuctionItems("list");` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:947`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumAuctionItems) |
| `GetNumAutoQuestPopUps` | ✓ | ✓ | ✓ | ✓ | ✓ | `numPopups = GetNumAutoQuestPopUps()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumAutoQuestPopUps) |
| `GetNumAvailableQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `nbrAvailableQuests = GetNumAvailableQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumAvailableQuests) |
| `GetNumBankSlots` | · | · | ✓ | ✓ | ✓ | `local numSlots,full = GetNumBankSlots();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:212`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBankSlots) |
| `GetNumBattlefieldFlagPositions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumBattlefieldFlagPositions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldFlagPositions) |
| `GetNumBattlefields` | · | · | ✓ | ✓ | ✓ | `local numBattlefields = GetNumBattlefields() + 1;` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/BattlefieldFrame.lua:103`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefields) |
| `GetNumBattlefieldScores` | ✓ | ✓ | ✓ | ✓ | ✓ | `numBattlefieldScores = GetNumBattlefieldScores()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldScores) |
| `GetNumBattlefieldStats` | · | · | ✓ | ✓ | ✓ | `local numStatColumns = GetNumBattlefieldStats();` | inferred from Blizzard UI (Era `Blizzard_FrameXML/TBC/WorldStateFrame.lua:213`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldStats) |
| `GetNumBattlefieldVehicles` | ✓ | ✓ | · | · | · | `GetNumBattlefieldVehicles(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldVehicles) |
| `GetNumBattlegroundTypes` | ✓ | ✓ | · | · | ✓ | `numBattlegrounds = GetNumBattlegroundTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlegroundTypes) |
| `GetNumBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `numKeyBindings = GetNumBindings()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBindings) |
| `GetNumBuybackItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems = GetNumBuybackItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBuybackItems) |
| `GetNumChannelMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumChannelMembers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumChannelMembers) |
| `GetNumClasses` | ✓ | ✓ | ✓ | ✓ | ✓ | `numClasses = GetNumClasses()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumClasses) |
| `GetNumCompanions` | ✓ | ✓ | ✓ | ✓ | ✓ | `count = GetNumCompanions(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumCompanions) |
| `GetNumComparisonCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed = GetNumComparisonCompletedAchievements(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumComparisonCompletedAchievements) |
| `GetNumCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed = GetNumCompletedAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumCompletedAchievements) |
| `GetNumCrafts` | · | · | ✓ | ✓ | ✓ | `local numCrafts = GetNumCrafts();` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:122`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumCrafts) |
| `GetNumDeclensionSets` | ✓ | ✓ | ✓ | ✓ | ✓ | `numDeclensionSets = GetNumDeclensionSets(name, gender?, namePartType?)` | [Blizzard docs](../api/Localization.md#getnumdeclensionsets) |
| `GetNumDisplayChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `channelCount = GetNumDisplayChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumDisplayChannels) |
| `GetNumDungeonForRandomSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumDungeonForRandomSlot(randomID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumDungeonForRandomSlot) |
| `GetNumExpansions` | ✓ | ✓ | ✓ | ✓ | ✓ | `numExpansions = GetNumExpansions()` | [Blizzard docs](../api/Expansion.md#getnumexpansions) |
| `GetNumFactions` | · | · | ✓ | ✓ | ✓ | `local numFactions = GetNumFactions();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:24`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFactions) |
| `GetNumFilteredAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `numFiltered = GetNumFilteredAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFilteredAchievements) |
| `GetNumFlexRaidDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numInstances = GetNumFlexRaidDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFlexRaidDungeons) |
| `GetNumFlyouts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumFlyouts()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFlyouts) |
| `GetNumGlyphs` | · | · | · | · | ✓ | `local numGlyphs = GetNumGlyphs();` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:241`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGlyphs) |
| `GetNumGlyphSockets` | · | · | · | · | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGlyphSockets) |
| `GetNumGroupChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGroupChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGroupChannels) |
| `GetNumGroupMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numMembers = GetNumGroupMembers(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGroupMembers) |
| `GetNumGuildBankMoneyTransactions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankMoneyTransactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankMoneyTransactions) |
| `GetNumGuildBankTabs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankTabs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankTabs) |
| `GetNumGuildBankTransactions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankTransactions(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankTransactions) |
| `GetNumGuildChallenges` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildChallenges()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildChallenges) |
| `GetNumGuildEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildEvents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildEvents) |
| `GetNumGuildMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTotal, numOnline = GetNumGuildMembers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildMembers) |
| `GetNumGuildNews` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildNews()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildNews) |
| `GetNumGuildPerks` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildPerks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildPerks) |
| `GetNumGuildRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildRewards) |
| `GetNumGuildTradeSkill` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildTradeSkill()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildTradeSkill) |
| `GetNumLanguages` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLanguages = GetNumLanguages()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumLanguages) |
| `GetNumLootItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLootItems = GetNumLootItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumLootItems) |
| `GetNumMacros` | ✓ | ✓ | ✓ | ✓ | ✓ | `global, perChar = GetNumMacros()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumMacros) |
| `GetNumMembersInRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumMembersInRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumMembersInRank) |
| `GetNumModifiedClickActions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumModifiedClickActions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumModifiedClickActions) |
| `GetNumPetitionNames` | ✓ | ✓ | ✓ | ✓ | ✓ | `numNames = GetNumPetitionNames()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumPetitionNames) |
| `GetNumPrimaryProfessions` | · | · | ✓ | ✓ | ✓ | `local profCount = GetNumPrimaryProfessions();` | inferred from Blizzard UI (Era `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:24`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumPrimaryProfessions) |
| `GetNumQuestChoices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numChoices = GetNumQuestChoices()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestChoices) |
| `GetNumQuestCurrencies` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumQuestCurrencies()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestCurrencies) |
| `GetNumQuestItemDrops` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumQuestItemDrops()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestItemDrops) |
| `GetNumQuestItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRequiredItems = GetNumQuestItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestItems) |
| `GetNumQuestLeaderBoards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numObjectives = GetNumQuestLeaderBoards(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLeaderBoards) |
| `GetNumQuestLogChoices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numQuestChoices = GetNumQuestLogChoices(questID, includeCurrencies?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogChoices) |
| `GetNumQuestLogEntries` | · | · | ✓ | ✓ | ✓ | `local _numEntries, numQuests = GetNumQuestLogEntries();` | inferred from Blizzard UI (Forever `Blizzard_Game/Classic/EventImplementation.lua:152`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogEntries) |
| `GetNumQuestLogRewardCurrencies` | · | · | ✓ | ✓ | ✓ | `numQuestCurrencies = GetNumQuestLogRewardCurrencies();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:468`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewardCurrencies) |
| `GetNumQuestLogRewardFactions` | ✓ | ✓ | · | · | · | `GetNumQuestLogRewardFactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewardFactions) |
| `GetNumQuestLogRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numQuestRewards = GetNumQuestLogRewards(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewards) |
| `GetNumQuestLogTasks` | ✓ | ✓ | · | · | · | `GetNumQuestLogTasks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogTasks) |
| `GetNumQuestRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRewards = GetNumQuestRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestRewards) |
| `GetNumQuestWatches` | · | · | ✓ | ✓ | ✓ | `for i=1, GetNumQuestWatches() do` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestLogFrame.lua:626`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestWatches) |
| `GetNumRaidProfiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRaidProfiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRaidProfiles) |
| `GetNumRandomDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRandomDungeons = GetNumRandomDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRandomDungeons) |
| `GetNumRandomScenarios` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRandomScenarios()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRandomScenarios) |
| `GetNumRewardCurrencies` | · | · | ✓ | ✓ | ✓ | `numQuestCurrencies = 0;--GetNumRewardCurrencies();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:481`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRewardCurrencies) |
| `GetNumRFDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRFDungeons = GetNumRFDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRFDungeons) |
| `GetNumRoutes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRoutes(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRoutes) |
| `GetNumSavedInstances` | ✓ | ✓ | ✓ | ✓ | ✓ | `numInstances = GetNumSavedInstances()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSavedInstances) |
| `GetNumSavedWorldBosses` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSavedWorldBosses = GetNumSavedWorldBosses()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSavedWorldBosses) |
| `GetNumScenarios` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumScenarios()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumScenarios) |
| `GetNumShapeshiftForms` | ✓ | ✓ | ✓ | ✓ | ✓ | `numForms = GetNumShapeshiftForms()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumShapeshiftForms) |
| `GetNumSkillLines` | · | · | ✓ | ✓ | ✓ | `local numSkills = GetNumSkillLines();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:290`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSkillLines) |
| `GetNumSpecGroups` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSpecGroups = GetNumSpecGroups(b)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSpecGroups) |
| `GetNumSpecializations` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSpecializations = GetNumSpecializations(isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSpecializations) |
| `GetNumSpellTabs` | · | · | ✓ | ✓ | ✓ | `for i = 1, GetNumSpellTabs() do` | inferred from Blizzard UI (Era `Blizzard_FrameXMLBase/Classic/IconDataProviderOverrides.lua:5`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSpellTabs) |
| `GetNumStableSlots` | · | · | ✓ | ✓ | ✓ | `local numSlots = GetNumStableSlots();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PetStable.lua:74`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumStableSlots) |
| `GetNumSubgroupMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSubgroupMembers = GetNumSubgroupMembers(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSubgroupMembers) |
| `GetNumTalentGroups` | · | · | ✓ | ✓ | ✓ | `local activeTalentGroup, numTalentGroups = C_SpecializationInfo.GetActiveSpecGroup(false, PlayerTalentFrame.pet), GetNumTalentGroups(false, PlayerTalentFrame.pet);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:532`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTalentGroups) |
| `GetNumTalentPoints` | · | · | ✓ | ✓ | ✓ | `if (PlayerTalentFrame.primaryTree or GetNumTalentPoints() == 0) then` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:608`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTalentPoints) |
| `GetNumTalents` | · | · | ✓ | ✓ | ✓ | `local numTalents = GetNumTalents(selectedTab, TalentFrame.inspect, TalentFrame.pet);` | inferred from Blizzard UI (Forever `Blizzard_FrameXML/Cata/TalentFrameBase.lua:67`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTalents) |
| `GetNumTalentTabs` | · | · | ✓ | ✓ | ✓ | `numTabs = GetNumTalentTabs(inspect, pet);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/Classic/TalentFrameBase_Shared.lua:327`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTalentTabs) |
| `GetNumTitles` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetNumTitles()` | [Blizzard docs](../api/Title.md#getnumtitles) |
| `GetNumTotemSlots` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSlots = GetNumTotemSlots()` | [Blizzard docs](../api/Totem.md#getnumtotemslots) |
| `GetNumTrackedAchievements` | · | · | ✓ | ✓ | ✓ | `local count = GetNumTrackedAchievements();` | inferred from Blizzard UI (Forever `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:934`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTrackedAchievements) |
| `GetNumTradeSkills` | · | · | ✓ | ✓ | ✓ | `local numTradeSkills = GetNumTradeSkills();` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:202`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTradeSkills) |
| `GetNumTrainerServices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTrainerServices = GetNumTrainerServices()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTrainerServices) |
| `GetNumTreasurePickerItems` | ✓ | ✓ | · | · | · | `GetNumTreasurePickerItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTreasurePickerItems) |
| `GetNumUnspentPvpTalents` | ✓ | ✓ | · | · | · | `GetNumUnspentPvpTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumUnspentPvpTalents) |
| `GetNumUnspentTalents` | ✓ | ✓ | ✓ | ✓ | ✓ | `numUnspentTalents = GetNumUnspentTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumUnspentTalents) |
| `GetNumWarGameTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumWarGameTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumWarGameTypes) |
| `GetObjectiveText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetObjectiveText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetObjectiveText) |
| `GetOffhandHitModifier` | ✓ | · | · | · | · | `result = GetOffhandHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getoffhandhitmodifier) |
| `GetOnlyShowMakeable` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowMakeable(not GetOnlyShowMakeable());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:141`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetOnlyShowMakeable) |
| `GetOnlyShowSkillUps` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowSkillUps(not GetOnlyShowSkillUps());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:136`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetOnlyShowSkillUps) |
| `GetOptOutOfLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `optedOut = GetOptOutOfLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetOptOutOfLoot) |
| `GetOSLocale` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetOSLocale()` | [Blizzard docs](../api/Locale.md#getoslocale) |
| `GetOverrideAPBySpellPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetOverrideAPBySpellPower()` | [Blizzard docs](../api/PlayerScript.md#getoverrideapbyspellpower) |
| `GetOverrideSpellPowerByAP` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetOverrideSpellPowerByAP()` | [Blizzard docs](../api/PlayerScript.md#getoverridespellpowerbyap) |
| `GetOwnerAuctionItems` | · | · | ✓ | ✓ | ✓ | `GetOwnerAuctionItems(AuctionFrameAuctions.page);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:316`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetOwnerAuctionItems) |
| `GetParryChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetParryChance()` | [Blizzard docs](../api/PlayerScript.md#getparrychance) |
| `GetParryChanceFromAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetParryChanceFromAttribute()` | [Blizzard docs](../api/PlayerScript.md#getparrychancefromattribute) |
| `GetPartyAssignment` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAssigned = GetPartyAssignment(assignment, raidmember?, exactMatch?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyAssignment) |
| `GetPartyLFGBackfillInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPartyLFGBackfillInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyLFGBackfillInfo) |
| `GetPartyLFGID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPartyLFGID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyLFGID) |
| `GetPendingGlyphInfo` | · | · | · | · | ✓ | `local newGlyphName = GetPendingGlyphInfo();` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:553`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingGlyphInfo) |
| `GetPendingGlyphName` | ✓ | ✓ | · | · | · | `GetPendingGlyphName()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingGlyphName) |
| `GetPendingInviteConfirmations` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPendingInviteConfirmations()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingInviteConfirmations) |
| `GetPersonalRatedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `rating, seasonBest, weeklyBest, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon, cap = GetPersonalRatedInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPersonalRatedInfo) |
| `GetPetActionCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, enable = GetPetActionCooldown(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionCooldown) |
| `GetPetActionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, isToken, isActive, autoCastAllowed, autoCastEnabled, spellID, checksRange, inRange = GetPetActionInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionInfo) |
| `GetPetActionSlotUsable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isUsable = GetPetActionSlotUsable(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionSlotUsable) |
| `GetPetActionsUsable` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetActionsUsable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionsUsable) |
| `GetPetCritChance` | ✓ | · | · | · | · | `meleeCrit, spellCrit = GetPetCritChance()` | [Blizzard docs](../api/PlayerScript.md#getpetcritchance) |
| `GetPetDodgeChance` | ✓ | · | · | · | · | `result = GetPetDodgeChance()` | [Blizzard docs](../api/PlayerScript.md#getpetdodgechance) |
| `GetPetExperience` | ✓ | ✓ | ✓ | ✓ | ✓ | `currXP, nextXP = GetPetExperience()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetExperience) |
| `GetPetFoodTypes` | · | ✓ | ✓ | ✓ | ✓ | `... = GetPetFoodTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetFoodTypes) |
| `GetPetHappiness` | · | · | ✓ | ✓ | ✓ | `local happiness, damagePercentage, loyaltyRate = GetPetHappiness();` | inferred from Blizzard UI (Era `Blizzard_UnitFrame/Classic/PetFrame.lua:169`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPetHappiness) |
| `GetPetHitChanceModifier` | ✓ | · | · | · | · | `result = GetPetHitChanceModifier()` | [Blizzard docs](../api/PlayerScript.md#getpethitchancemodifier) |
| `GetPetIcon` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetIcon()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetIcon) |
| `GetPetitionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `petitionType, title, bodyText, maxSigs, originator, isOriginator, minSigs = GetPetitionInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionInfo) |
| `GetPetitionItemPrice` | · | · | ✓ | ✓ | ✓ | `local price = GetPetitionItemPrice(ArenaRegistrarPurchaseFrame.id);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:71`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionItemPrice) |
| `GetPetitionNameInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetitionNameInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionNameInfo) |
| `GetPetLoyalty` | · | · | ✓ | ✓ | ✓ | `PetLoyaltyText:SetText(GetPetLoyalty());` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/TBC/PetPaperDollFrame.lua:65`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPetLoyalty) |
| `GetPetMeleeHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPetMeleeHaste()` | [Blizzard docs](../api/PlayerScript.md#getpetmeleehaste) |
| `GetPetSpellBonusDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPetSpellBonusDamage()` | [Blizzard docs](../api/PlayerScript.md#getpetspellbonusdamage) |
| `GetPetSpellHitChanceModifier` | ✓ | · | · | · | · | `result = GetPetSpellHitChanceModifier()` | [Blizzard docs](../api/PlayerScript.md#getpetspellhitchancemodifier) |
| `GetPetTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetTimeRemaining()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetTimeRemaining) |
| `GetPetTrainingPoints` | · | · | ✓ | ✓ | ✓ | `local totalPoints, spent = GetPetTrainingPoints();` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/TBC/PetPaperDollFrame.lua:76`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPetTrainingPoints) |
| `GetPhysicalScreenSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `sizeX, sizeY = GetPhysicalScreenSize()` | [Blizzard docs](../api/Screen.md#getphysicalscreensize) |
| `GetPlayerFacing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPlayerFacing()` | [Blizzard docs](../api/PlayerScript.md#getplayerfacing) |
| `GetPlayerInfoByGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level = GetPlayerInfoByGUID(guid)` | [Blizzard docs](../api/PlayerScript.md#getplayerinfobyguid) |
| `GetPlayerTradeCurrency` | ✓ | ✓ | · | · | · | `GetPlayerTradeCurrency()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPlayerTradeCurrency) |
| `GetPlayerTradeMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `tradeMoney = GetPlayerTradeMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPlayerTradeMoney) |
| `GetPossessInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, spellID, enabled = GetPossessInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPossessInfo) |
| `GetPowerRegen` | ✓ | ✓ | ✓ | ✓ | ✓ | `basePowerRegen, castingPowerRegen = GetPowerRegen()` | [Blizzard docs](../api/PlayerScript.md#getpowerregen) |
| `GetPowerRegenForPowerType` | ✓ | ✓ | ✓ | ✓ | ✓ | `basePowerRegen, castingPowerRegen = GetPowerRegenForPowerType(powerType)` | [Blizzard docs](../api/PlayerScript.md#getpowerregenforpowertype) |
| `GetPrevCompleatedTutorial` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPrevCompleatedTutorial(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPrevCompleatedTutorial) |
| `GetPreviewPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ | `PlayerTalentFrame.primaryTree = GetPreviewPrimaryTalentTree(PlayerTalentFrame.inspect, PlayerTalentFrame.pet, PlayerTalentFrame.talentGroup)` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:533`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviewPrimaryTalentTree) |
| `GetPreviewTalentPointsSpent` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviewTalentPointsSpent) |
| `GetPreviousAchievement` | ✓ | ✓ | ✓ | ✓ | ✓ | `previousAchievementID = GetPreviousAchievement(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousAchievement) |
| `GetPreviousArenaSeason` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPreviousArenaSeason()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousArenaSeason) |
| `GetPreviousArenaSeasonUsesTeams` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousArenaSeasonUsesTeams) |
| `GetPrimarySpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPrimarySpecialization()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPrimarySpecialization) |
| `GetProfessionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, skillLevel, maxSkillLevel, numAbilities, spelloffset, skillLine, skillModifier, specializationIndex, specializationOffset, skillLineName = GetProfessionInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProfessionInfo) |
| `GetProfessions` | ✓ | ✓ | ✓ | ✓ | ✓ | `prof1, prof2, archaeology, fishing, cooking = GetProfessions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProfessions) |
| `GetProgressText` | ✓ | ✓ | ✓ | ✓ | ✓ | `progress = GetProgressText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProgressText) |
| `GetPromotionRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPromotionRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPromotionRank) |
| `GetProtocolTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `protocolTypes = GetProtocolTypes()` | [Blizzard docs](../api/ConnectionScript.md#getprotocoltypes) |
| `GetPVPDesired` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPVPDesired()` | [Blizzard docs](../api/PlayerScript.md#getpvpdesired) |
| `GetPVPGearStatRules` | ✓ | ✓ | · | · | · | `result = GetPVPGearStatRules()` | [Blizzard docs](../api/PlayerScript.md#getpvpgearstatrules) |
| `GetPVPLastWeekStats` | · | · | ✓ | ✓ | ✓ | `hk, dk, contribution, rank = GetPVPLastWeekStats();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:50`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPLastWeekStats) |
| `GetPVPLifetimeStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `lifetimeHonorableKills, lifetimeMaxPVPRank = GetPVPLifetimeStats()` | [Blizzard docs](../api/PlayerScript.md#getpvplifetimestats) |
| `GetPvpPowerDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPvpPowerDamage()` | [Blizzard docs](../api/PlayerScript.md#getpvppowerdamage) |
| `GetPvpPowerHealing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPvpPowerHealing()` | [Blizzard docs](../api/PlayerScript.md#getpvppowerhealing) |
| `GetPVPRankInfo` | · | · | ✓ | ✓ | ✓ | `rankName, rankNumber = GetPVPRankInfo(UnitPVPRank("target"));` | inferred from Blizzard UI (Era `Blizzard_InspectUI/Vanilla/InspectHonorFrame.lua:48`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPRankInfo) |
| `GetPVPRankProgress` | · | · | ✓ | ✓ | ✓ | `HonorFrameProgressBar:SetValue(GetPVPRankProgress());` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:92`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPRankProgress) |
| `GetPVPRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `tank, healer, dps = GetPVPRoles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPRoles) |
| `GetPVPSessionStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `honorableKills, dishonorableKills = GetPVPSessionStats()` | [Blizzard docs](../api/PlayerScript.md#getpvpsessionstats) |
| `GetPvpTalentInfoByID` | ✓ | ✓ | · | · | · | `talentID, name, icon, selected, available, spellID, unlocked, row, column, known, grantedByAura = GetPvpTalentInfoByID(talentID, specGroupIndex?, isInspect?, inspectedUnit?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentInfoByID) |
| `GetPvpTalentInfoBySpecialization` | ✓ | ✓ | · | · | · | `GetPvpTalentInfoBySpecialization()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentInfoBySpecialization) |
| `GetPvpTalentLink` | ✓ | ✓ | · | · | · | `GetPvpTalentLink()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentLink) |
| `GetPVPThisWeekStats` | · | · | ✓ | ✓ | ✓ | `hk, contribution = GetPVPThisWeekStats();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:45`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPThisWeekStats) |
| `GetPVPTimer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPVPTimer()` | [Blizzard docs](../api/PlayerScript.md#getpvptimer) |
| `GetPVPYesterdayStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `honorableKills, dishonorableKills = GetPVPYesterdayStats()` | [Blizzard docs](../api/PlayerScript.md#getpvpyesterdaystats) |
| `GetQuestBackgroundMaterial` | ✓ | ✓ | ✓ | ✓ | ✓ | `material = GetQuestBackgroundMaterial()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestBackgroundMaterial) |
| `GetQuestCurrencyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestCurrencyID(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestCurrencyID) |
| `GetQuestCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, numItems, quality = GetQuestCurrencyInfo(questItem.type, i);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:795`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestCurrencyInfo) |
| `GetQuestExpansion` | ✓ | ✓ | · | · | · | `GetQuestExpansion(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestExpansion) |
| `GetQuestFactionGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `factionGroup = GetQuestFactionGroup(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestFactionGroup) |
| `GetQuestGreenRange` | · | · | ✓ | ✓ | ✓ | `elseif ( -levelDiff <= GetQuestGreenRange() ) then` | inferred from Blizzard UI (Era `Blizzard_UIParent/Cata/UIParent.lua:1621`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestGreenRange) |
| `GetQuestID` | ✓ | ✓ | ✓ | ✓ | ✓ | `questID = GetQuestID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestID) |
| `GetQuestIndexForTimer` | · | · | ✓ | ✓ | ✓ | `QuestLog_SetSelection(GetQuestIndexForTimer(self:GetID()));` | inferred from Blizzard UI (Forever `Blizzard_QuestTimer/Classic/Blizzard_QuestTimerOverrides.lua:7`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestIndexForTimer) |
| `GetQuestIndexForWatch` | · | · | ✓ | ✓ | ✓ | `linkButton.index = i; -- We want the Watch index, we'll get the quest index later with GetQuestIndexForWatch(i);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1091`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestIndexForWatch) |
| `GetQuestItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, count, quality, isUsable, itemID = GetQuestItemInfo(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemInfo) |
| `GetQuestItemInfoLootType` | ✓ | ✓ | · | · | · | `GetQuestItemInfoLootType(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemInfoLootType) |
| `GetQuestItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetQuestItemLink(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemLink) |
| `GetQuestLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `questLink = GetQuestLink(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLink) |
| `GetQuestLogChoiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemTexture, quantity, quality, isUsable, itemID = GetQuestLogChoiceInfo(index, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogChoiceInfo) |
| `GetQuestLogChoiceInfoLootType` | ✓ | ✓ | · | · | · | `GetQuestLogChoiceInfoLootType(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogChoiceInfoLootType) |
| `GetQuestLogCompletionText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogCompletionText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogCompletionText) |
| `GetQuestLogCriteriaSpell` | ✓ | ✓ | · | · | · | `GetQuestLogCriteriaSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogCriteriaSpell) |
| `GetQuestLogGroupNum` | · | · | ✓ | ✓ | ✓ | `local suggestedGroupString = format(QUEST_SUGGESTED_GROUP_NUM, GetQuestLogGroupNum());` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/TBC/QuestLogFrame.lua:451`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogGroupNum) |
| `GetQuestLogIndexByID` | · | · | ✓ | ✓ | ✓ | `local questIndex = GetQuestLogIndexByID(arg1);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:102`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogIndexByID) |
| `GetQuestLogIsAutoComplete` | · | · | ✓ | ✓ | ✓ | `if (self.isComplete and GetQuestLogIsAutoComplete(questIndex)) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:182`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogIsAutoComplete) |
| `GetQuestLogItemDrop` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogItemDrop(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogItemDrop) |
| `GetQuestLogItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetQuestLogItemLink(type, index, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogItemLink) |
| `GetQuestLogLeaderBoard` | ✓ | ✓ | ✓ | ✓ | ✓ | `description, objectiveType, isCompleted = GetQuestLogLeaderBoard(objIndex, questIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogLeaderBoard) |
| `GetQuestLogPortraitGiver` | · | · | ✓ | ✓ | ✓ | `local questPortrait, questPortraitText, questPortraitName, questPortraitMount, questPortraitModelSceneID = GetQuestLogPortraitGiver();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:532`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogPortraitGiver) |
| `GetQuestLogPortraitTurnIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogPortraitTurnIn()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogPortraitTurnIn) |
| `GetQuestLogPushable` | · | · | ✓ | ✓ | ✓ | `if ( GetQuestLogPushable(GetQuestIndexForWatch(self.index)) and ( IsInGroup() ) ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:104`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogPushable) |
| `GetQuestLogQuestText` | ✓ | ✓ | ✓ | ✓ | ✓ | `questDescription, questObjectives = GetQuestLogQuestText(questLogIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogQuestText) |
| `GetQuestLogQuestType` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogQuestType()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogQuestType) |
| `GetQuestLogRequiredMoney` | · | · | ✓ | ✓ | ✓ | `local requiredMoney = GetQuestLogRequiredMoney();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:283`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRequiredMoney) |
| `GetQuestLogRewardArenaPoints` | · | · | ✓ | ✓ | ✓ | `arenaPoints = GetQuestLogRewardArenaPoints();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:480`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardArenaPoints) |
| `GetQuestLogRewardArtifactXP` | ✓ | ✓ | · | · | · | `GetQuestLogRewardArtifactXP()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardArtifactXP) |
| `GetQuestLogRewardCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, numItems, currencyID, quality = GetQuestLogRewardCurrencyInfo(i);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:793`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardCurrencyInfo) |
| `GetQuestLogRewardFactionInfo` | ✓ | ✓ | · | · | · | `GetQuestLogRewardFactionInfo(questIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardFactionInfo) |
| `GetQuestLogRewardHonor` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardHonor(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardHonor) |
| `GetQuestLogRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemTexture, numItems, quality, isUsable, itemID, itemLevel = GetQuestLogRewardInfo(itemIndex, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardInfo) |
| `GetQuestLogRewardMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `money = GetQuestLogRewardMoney(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardMoney) |
| `GetQuestLogRewardSkillPoints` | ✓ | ✓ | · | · | · | `GetQuestLogRewardSkillPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardSkillPoints) |
| `GetQuestLogRewardTalents` | · | · | ✓ | ✓ | ✓ | `talents = GetQuestLogRewardTalents();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:482`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardTalents) |
| `GetQuestLogRewardTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardTitle()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardTitle) |
| `GetQuestLogRewardXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardXP(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardXP) |
| `GetQuestLogSelectedID` | · | · | ✓ | ✓ | ✓ | `local questID = QuestInfoFrame.questLog and GetQuestLogSelectedID() or GetQuestID();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:446`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSelectedID) |
| `GetQuestLogSelection` | · | · | ✓ | ✓ | ✓ | `local questLogSelection = GetQuestLogSelection();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:198`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSelection) |
| `GetQuestLogSpecialItemCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `start, duration, enable = GetQuestLogSpecialItemCooldown(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSpecialItemCooldown) |
| `GetQuestLogSpecialItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `link, item, charges, showItemWhenComplete = GetQuestLogSpecialItemInfo(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSpecialItemInfo) |
| `GetQuestLogTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetQuestLogTimeLeft()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogTimeLeft) |
| `GetQuestLogTitle` | · | · | ✓ | ✓ | ✓ | `questLogTitleText, level, questTag, isHeader, isCollapsed, isComplete, frequency, questID, startEvent, displayQuestID, isOnMap, hasLocalPOI, isTask, isBounty, isStory, isHidden, isScaling = GetQuestLogTitle(questIndex);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:231`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogTitle) |
| `GetQuestMoneyToGet` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestMoneyToGet()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestMoneyToGet) |
| `GetQuestObjectiveInfo` | ✓ | ✓ | · | · | · | `text, objectiveType, finished, fulfilled, required = GetQuestObjectiveInfo(questID, objectiveIndex, displayComplete)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestObjectiveInfo) |
| `GetQuestPOIBlobCount` | ✓ | ✓ | · | · | · | `GetQuestPOIBlobCount(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOIBlobCount) |
| `GetQuestPOILeaderBoard` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPOILeaderBoard(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOILeaderBoard) |
| `GetQuestPOIs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPOIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOIs) |
| `GetQuestPortraitGiver` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPortraitGiver()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPortraitGiver) |
| `GetQuestPortraitTurnIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPortraitTurnIn()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPortraitTurnIn) |
| `GetQuestProgressBarPercent` | ✓ | ✓ | · | · | · | `percent = GetQuestProgressBarPercent(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestProgressBarPercent) |
| `GetQuestResetTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextReset = GetQuestResetTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestResetTime) |
| `GetQuestReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestReward(itemChoice)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestReward) |
| `GetQuestsCompleted` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestsCompleted) |
| `GetQuestSortIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `sortIndex = GetQuestSortIndex(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestSortIndex) |
| `GetQuestTagInfo` | · | · | ✓ | ✓ | ✓ | `local tagID, tagName, worldQuestType, rarity, isElite, tradeskillLineIndex, displayTimeLeft = GetQuestTagInfo(questID);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/Classic/AlertFrameSystems.lua:954`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestTagInfo) |
| `GetQuestText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestText) |
| `GetQuestTimers` | · | · | ✓ | ✓ | ✓ | `self:UpdateQuestTimers(GetQuestTimers());` | inferred from Blizzard UI (Era `Blizzard_QuestTimer/Blizzard_QuestTimer.lua:20`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestTimers) |
| `GetQuestUiMapID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestUiMapID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestUiMapID) |
| `GetQuestWatchIndex` | · | · | ✓ | ✓ | ✓ | `ShiftQuestWatches(GetQuestWatchIndex(questLogIndex), GetQuestWatchIndex(VISIBLE_WATCHES[indexEnd]));` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1515`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestWatchIndex) |
| `GetQuestWatchInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestWatchInfo) |
| `GetRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRaidDifficultyID()` | [Blizzard docs](../api/Instance.md#getraiddifficultyid) |
| `GetRaidProfileFlattenedOptions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileFlattenedOptions(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileFlattenedOptions) |
| `GetRaidProfileName` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileName(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileName) |
| `GetRaidProfileOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileOption(profile, optionName)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileOption) |
| `GetRaidProfileSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileSavedPosition(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileSavedPosition) |
| `GetRaidRosterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rank, subgroup, level, class, fileName, zone, online, isDead, role, isML, combatRole = GetRaidRosterInfo(raidIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidRosterInfo) |
| `GetRaidTargetIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRaidTargetIndex(target)` | [Blizzard docs](../api/RaidMarkers.md#getraidtargetindex) |
| `GetRandomDungeonBestChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomDungeonBestChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomDungeonBestChoice) |
| `GetRandomScenarioBestChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomScenarioBestChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomScenarioBestChoice) |
| `GetRandomScenarioInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomScenarioInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomScenarioInfo) |
| `GetRangedAttackPowerForStat` | ✓ | · | · | · | · | `result = GetRangedAttackPowerForStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getrangedattackpowerforstat) |
| `GetRangedCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRangedCritChance()` | [Blizzard docs](../api/PlayerScript.md#getrangedcritchance) |
| `GetRangedHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result, quiverHaste = GetRangedHaste()` | [Blizzard docs](../api/PlayerScript.md#getrangedhaste) |
| `GetRangedHitModifier` | ✓ | · | · | · | · | `result = GetRangedHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getrangedhitmodifier) |
| `GetRatedBattleGroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRatedBattleGroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRatedBattleGroundInfo) |
| `GetReadyCheckStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetReadyCheckStatus(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetReadyCheckStatus) |
| `GetReadyCheckTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetReadyCheckTimeLeft()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetReadyCheckTimeLeft) |
| `GetRealmID` | ✓ | ✓ | ✓ | ✓ | ✓ | `realmID = GetRealmID()` | [Blizzard docs](../api/ConnectionScript.md#getrealmid) |
| `GetRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `realmName = GetRealmName()` | [Blizzard docs](../api/ConnectionScript.md#getrealmname) |
| `GetRealZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetRealZoneText(mapID?)` | [Blizzard docs](../api/ZoneScript.md#getrealzonetext) |
| `GetReleaseTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetReleaseTimeRemaining()` | [Blizzard docs](../api/PlayerScript.md#getreleasetimeremaining) |
| `GetRepairAllCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `repairAllCost, canRepair = GetRepairAllCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRepairAllCost) |
| `GetResSicknessDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetResSicknessDuration()` | [Blizzard docs](../api/PlayerScript.md#getressicknessduration) |
| `GetRestrictedAccountData` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxLevel, maxMoney, professionCap = GetRestrictedAccountData()` | [Blizzard docs](../api/PlayerScript.md#getrestrictedaccountdata) |
| `GetRestState` | ✓ | ✓ | ✓ | ✓ | ✓ | `exhaustionID, name, factor = GetRestState()` | [Blizzard docs](../api/PlayerScript.md#getreststate) |
| `GetRewardArenaPoints` | · | · | ✓ | ✓ | ✓ | `arenaPoints = GetRewardArenaPoints();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:494`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardArenaPoints) |
| `GetRewardArtifactXP` | ✓ | ✓ | · | · | · | `GetRewardArtifactXP()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardArtifactXP) |
| `GetRewardHonor` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRewardHonor()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardHonor) |
| `GetRewardMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRewardMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardMoney) |
| `GetRewardNumSkillUps` | ✓ | ✓ | · | · | · | `GetRewardNumSkillUps()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardNumSkillUps) |
| `GetRewardPackArtifactPower` | ✓ | ✓ | · | · | · | `GetRewardPackArtifactPower(rewardPackID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackArtifactPower) |
| `GetRewardPackCurrencies` | ✓ | ✓ | · | · | · | `GetRewardPackCurrencies(rewardPackID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackCurrencies) |
| `GetRewardPackItems` | ✓ | ✓ | · | · | · | `GetRewardPackItems(rewardPackID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackItems) |
| `GetRewardPackMoney` | ✓ | ✓ | · | · | · | `GetRewardPackMoney(rewardPackID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackMoney) |
| `GetRewardPackTitle` | ✓ | ✓ | · | · | · | `GetRewardPackTitle(rewardPackID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackTitle) |
| `GetRewardPackTitleName` | ✓ | ✓ | · | · | · | `GetRewardPackTitleName(titleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardPackTitleName) |
| `GetRewardSkillLineID` | ✓ | ✓ | · | · | · | `GetRewardSkillLineID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardSkillLineID) |
| `GetRewardSkillPoints` | ✓ | ✓ | · | · | · | `GetRewardSkillPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardSkillPoints) |
| `GetRewardTalentPoints` | · | · | ✓ | ✓ | ✓ | `talents = GetRewardTalentPoints();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:496`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardTalentPoints) |
| `GetRewardText` | ✓ | ✓ | ✓ | ✓ | ✓ | `reward = GetRewardText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardText) |
| `GetRewardTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRewardTitle()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardTitle) |
| `GetRewardXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `xp = GetRewardXP()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardXP) |
| `GetRFDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalking, name2, minGearLevel, isScaling, lfgMapID = GetRFDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRFDungeonInfo) |
| `GetRuneCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, isRuneReady = GetRuneCooldown(runeIndex)` | [Blizzard docs](../api/PlayerScript.md#getrunecooldown) |
| `GetRuneCount` | ✓ | ✓ | · | · | · | `result = GetRuneCount(runeIndex)` | [Blizzard docs](../api/PlayerScript.md#getrunecount) |
| `GetRuneType` | · | · | ✓ | ✓ | ✓ | `local runeType = GetRuneType(runeIndex);` | inferred from Blizzard UI (Era `Blizzard_CombatText/Classic/CombatTextUtilOverrides.lua:25`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetRuneType) |
| `GetRunningMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRunningMacro()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRunningMacro) |
| `GetRunningMacroButton` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRunningMacroButton()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRunningMacroButton) |
| `GetSavedInstanceChatLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceChatLink = GetSavedInstanceChatLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceChatLink) |
| `GetSavedInstanceEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `bossName, fileDataID, isKilled, unknown4 = GetSavedInstanceEncounterInfo(instanceIndex, encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceEncounterInfo) |
| `GetSavedInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, lockoutId, reset, difficultyId, locked, extended, instanceIDMostSig, isRaid, maxPlayers, difficultyName, numEncounters, encounterProgress, extendDisabled, instanceId = GetSavedInstanceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceInfo) |
| `GetSavedWorldBossInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, worldBossID, reset = GetSavedWorldBossInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedWorldBossInfo) |
| `GetScenariosChoiceOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `allScenarios = GetScenariosChoiceOrder(allScenarios?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetScenariosChoiceOrder) |
| `GetScreenDPIScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `scale = GetScreenDPIScale()` | [Blizzard docs](../api/Screen.md#getscreendpiscale) |
| `GetScreenHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetScreenHeight()` | [Blizzard docs](../api/Screen.md#getscreenheight) |
| `GetScreenWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | `width = GetScreenWidth()` | [Blizzard docs](../api/Screen.md#getscreenwidth) |
| `GetScriptBucketThrottleLimits` | ✓ | ✓ | · | · | · | `limits = GetScriptBucketThrottleLimits()` | [Blizzard docs](../api/FrameScript.md#getscriptbucketthrottlelimits) |
| `GetScriptCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetScriptCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#getscriptcpuusage) |
| `GetSecondsUntilParentalControlsKick` | ✓ | ✓ | ✓ | ✓ | ✓ | `remaining = GetSecondsUntilParentalControlsKick()` | [Blizzard docs](../api/ParentalControls.md#getsecondsuntilparentalcontrolskick) |
| `GetSelectedArtifactInfo` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, spellID = GetSelectedArtifactInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedArtifactInfo) |
| `GetSelectedAuctionItem` | · | · | ✓ | ✓ | ✓ | `local selected = GetSelectedAuctionItem(selectedType);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:2111`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedAuctionItem) |
| `GetSelectedDisplayChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSelectedDisplayChannel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedDisplayChannel) |
| `GetSelectedFaction` | · | · | ✓ | ✓ | ✓ | `if ( factionIndex == GetSelectedFaction() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:95`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedFaction) |
| `GetSelectedGlyphSpellIndex` | · | · | · | · | ✓ | `local selectedIndex = GetSelectedGlyphSpellIndex();` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:252`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedGlyphSpellIndex) |
| `GetSelectedSkill` | · | · | ✓ | ✓ | ✓ | `if (skillIndex == GetSelectedSkill()) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:86`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedSkill) |
| `GetSelectedStablePet` | · | · | ✓ | ✓ | ✓ | `local selectedPet = GetSelectedStablePet() - 1;` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PetStable.lua:54`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedStablePet) |
| `GetSelectedWarGameType` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSelectedWarGameType()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedWarGameType) |
| `GetSendMailCOD` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetSendMailCOD()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailCOD) |
| `GetSendMailItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, itemID, texture, count, quality = GetSendMailItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailItem) |
| `GetSendMailItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetSendMailItemLink(attachment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailItemLink) |
| `GetSendMailMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSendMailMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailMoney) |
| `GetSendMailPrice` | ✓ | ✓ | ✓ | ✓ | ✓ | `sendPrice = GetSendMailPrice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailPrice) |
| `GetServerExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `serverExpansionLevel = GetServerExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getserverexpansionlevel) |
| `GetServerTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetServerTime()` | [Blizzard docs](../api/SystemTime.md#getservertime) |
| `GetSessionTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetSessionTime()` | [Blizzard docs](../api/SystemTime.md#getsessiontime) |
| `GetShapeshiftForm` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetShapeshiftForm(flag?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftForm) |
| `GetShapeshiftFormCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, isActive = GetShapeshiftFormCooldown(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormCooldown) |
| `GetShapeshiftFormID` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetShapeshiftFormID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormID) |
| `GetShapeshiftFormInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `icon, active, castable, spellID = GetShapeshiftFormInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormInfo) |
| `GetSheathState` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSheathState()` | [Blizzard docs](../api/PlayerScript.md#getsheathstate) |
| `GetShieldBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetShieldBlock()` | [Blizzard docs](../api/PlayerScript.md#getshieldblock) |
| `GetSkillLineInfo` | · | · | ✓ | ✓ | ✓ | `local skillName, header, isExpanded, skillRank, numTempPoints, skillModifier, skillMaxRank, isAbandonable, stepCost, rankCost, minLevel, skillCostType, skillDescription = GetSkillLineInfo(skillIndex);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:183`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSkillLineInfo) |
| `GetSoundEntryCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `entryCount = GetSoundEntryCount(soundKit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSoundEntryCount) |
| `GetSourceLocation` | ✓ | ✓ | ✓ | ✓ | ✓ | `location = GetSourceLocation()` | [Blizzard docs](../api/FrameScript.md#getsourcelocation) |
| `GetSpecializationInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, classFile, className = GetSpecializationInfoByID(specID, gender?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationInfoByID) |
| `GetSpecializationInfoForClassID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForClassID(classID, index, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationinfoforclassid) |
| `GetSpecializationInfoForSpecID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForSpecID(specID, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationinfoforspecid) |
| `GetSpecializationNameForSpecID` | ✓ | ✓ | ✓ | ✓ | ✓ | `name = GetSpecializationNameForSpecID(specID, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationnameforspecid) |
| `GetSpecializationRole` | ✓ | ✓ | ✓ | ✓ | ✓ | `roleToken = GetSpecializationRole(specIndex, isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRole) |
| `GetSpecializationRoleByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `roleToken = GetSpecializationRoleByID(specID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleByID) |
| `GetSpecializationRoleEnum` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecializationRoleEnum()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleEnum) |
| `GetSpecializationRoleEnumByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecializationRoleEnumByID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleEnumByID) |
| `GetSpecializationSpells` | ✓ | ✓ | ✓ | ✓ | ✓ | `spellID, level, ... = GetSpecializationSpells(specIndex, isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationSpells) |
| `GetSpecializationSystem` | ✓ | ✓ | ✓ | ✓ | · | `system = GetSpecializationSystem()` | [Blizzard docs](../api/SpecializationShared.md#getspecializationsystem) |
| `GetSpecsForSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecsForSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecsForSpell) |
| `GetSpeed` | ✓ | ✓ | · | · | · | `result = GetSpeed()` | [Blizzard docs](../api/PlayerScript.md#getspeed) |
| `GetSpellAutocast` | · | · | ✓ | ✓ | ✓ | `local autoCastAllowed, autoCastEnabled = GetSpellAutocast(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:298`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellAutocast) |
| `GetSpellAvailableLevel` | · | · | ✓ | ✓ | ✓ | `local level = GetSpellAvailableLevel(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:377`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellAvailableLevel) |
| `GetSpellBaseCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `cooldownMS, gcdMS = GetSpellBaseCooldown(spellid)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellBaseCooldown) |
| `GetSpellBonusDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellBonusDamage(school)` | [Blizzard docs](../api/PlayerScript.md#getspellbonusdamage) |
| `GetSpellBonusHealing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellBonusHealing()` | [Blizzard docs](../api/PlayerScript.md#getspellbonushealing) |
| `GetSpellBookItemInfo` | · | · | ✓ | ✓ | ✓ | `local _, id = GetSpellBookItemInfo(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:206`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellBookItemInfo) |
| `GetSpellBookItemName` | · | · | ✓ | ✓ | ✓ | `local spellName, _, spellID = GetSpellBookItemName(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:302`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellBookItemName) |
| `GetSpellBookItemTexture` | · | · | ✓ | ✓ | ✓ | `texture = GetSpellBookItemTexture(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:262`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellBookItemTexture) |
| `GetSpellCharges` | · | · | ✓ | ✓ | ✓ | `GetSpellCharges(spellID/name) = C_Spell.GetSpellCharges(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:60`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellCharges) |
| `GetSpellConfirmationPromptsInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpellConfirmationPromptsInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellConfirmationPromptsInfo) |
| `GetSpellCooldown` | · | · | ✓ | ✓ | ✓ | `local start, duration, enable, modRate = GetSpellCooldown(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SpellBookFrame.lua:324`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellCooldown) |
| `GetSpellCount` | · | · | ✓ | ✓ | ✓ | `GetSpellCount(spellID/name) = C_Spell.GetSpellCastCount(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:63`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellCount) |
| `GetSpellCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellCritChance()` | [Blizzard docs](../api/PlayerScript.md#getspellcritchance) |
| `GetSpellCritChanceFromIntellect` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(statFrame.tooltip2, baseInt + moreInt*MANA_PER_INTELLECT, max(0, effectiveStat-10), GetSpellCritChanceFromIntellect("player"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:824`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellCritChanceFromIntellect) |
| `GetSpellCritChanceFromStat` | ✓ | · | · | · | · | `spellCritChance = GetSpellCritChanceFromStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getspellcritchancefromstat) |
| `GetSpellDescription` | · | · | ✓ | ✓ | ✓ | `GetSpellDescription(spellID) = C_Spell.GetSpellDescription(spellIdentifier);` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:103`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellDescription) |
| `GetSpellHitModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getspellhitmodifier) |
| `GetSpellInfo` | · | · | ✓ | ✓ | ✓ | `local spellName, _, spellIcon = GetSpellInfo(self.spellID);` | inferred from Blizzard UI (Forever `Blizzard_Collections/Classic/Blizzard_MountCollection.lua:624`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellInfo) |
| `GetSpellLevelLearned` | · | · | ✓ | ✓ | ✓ | `local level = GetSpellLevelLearned(slotID);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Mists/SpellBookFrame.lua:409`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellLevelLearned) |
| `GetSpellLink` | · | · | ✓ | ✓ | ✓ | `link = GetSpellLink(self:GetID());` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:554`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellLink) |
| `GetSpellLossOfControlCooldown` | · | · | ✓ | ✓ | ✓ | `GetSpellLossOfControlCooldown(spellID/name) = C_Spell.GetSpellLossOfControlCooldown(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:56`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellLossOfControlCooldown) |
| `GetSpellPenetration` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellPenetration()` | [Blizzard docs](../api/PlayerScript.md#getspellpenetration) |
| `GetSpellPowerCost` | · | · | ✓ | ✓ | ✓ | `GetSpellPowerCost(spellID/name) = C_Spell.GetSpellPowerCost(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:67`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellPowerCost) |
| `GetSpellRank` | · | · | ✓ | ✓ | ✓ | `local rank = GetSpellRank(recipeID);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/Classic/AlertFrameSystems.lua:921`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellRank) |
| `GetSpellsForCharacterUpgradeTier` | ✓ | ✓ | · | · | · | `GetSpellsForCharacterUpgradeTier(tierIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellsForCharacterUpgradeTier) |
| `GetSpellSubtext` | · | · | ✓ | ✓ | ✓ | `GetSpellSubtext(spellID) = C_Spell.GetSpellSubtext(spellIdentifier);` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:104`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellSubtext) |
| `GetSpellTabInfo` | · | · | ✓ | ✓ | ✓ | `local _, _, offset, numSlots, _, offSpecID, shouldHide, specID = GetSpellTabInfo(SpellBookFrame.selectedSkillLine);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:242`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellTabInfo) |
| `GetSpellTexture` | · | · | ✓ | ✓ | ✓ | `local spellTexture, spellTextureNoOverride = GetSpellTexture(spellID);` | inferred from Blizzard UI (Era `Blizzard_ArenaUI/Blizzard_ArenaUI.lua:273`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellTexture) |
| `GetSpellTradeSkillLink` | · | · | ✓ | ✓ | ✓ | `local tradeSkillLink, tradeSkillSpellID = GetSpellTradeSkillLink(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SpellBookFrame.lua:254`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellTradeSkillLink) |
| `GetStablePetFoodTypes` | · | · | ✓ | ✓ | ✓ | `PetStableDiet.tooltip = format(PET_DIET_TEMPLATE, BuildListString(GetStablePetFoodTypes(PetStableFrame.selectedPet)));` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Cata/PetStable.lua:253`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetStablePetFoodTypes) |
| `GetStablePetInfo` | · | · | ✓ | ✓ | ✓ | `local icon, name, level, family, talent = GetStablePetInfo(petSlot);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PetStable.lua:114`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetStablePetInfo) |
| `GetStatistic` | ✓ | ✓ | ✓ | ✓ | ✓ | `value, skip, id = GetStatistic(category, index?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetStatistic) |
| `GetStatisticsCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `categories = GetStatisticsCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetStatisticsCategoryList) |
| `GetStringFromModifiers` | ✓ | ✓ | ✓ | ✓ | ✓ | `modifierString = GetStringFromModifiers(modifiers)` | [Blizzard docs](../api/Input.md#getstringfrommodifiers) |
| `GetSturdiness` | ✓ | ✓ | · | · | · | `result = GetSturdiness()` | [Blizzard docs](../api/PlayerScript.md#getsturdiness) |
| `GetSubZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetSubZoneText()` | [Blizzard docs](../api/ZoneScript.md#getsubzonetext) |
| `GetSuggestedGroupNum` | · | · | ✓ | ✓ | ✓ | `groupNum = GetSuggestedGroupNum();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:307`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSuggestedGroupNum) |
| `GetSuggestedGroupSize` | ✓ | ✓ | · | · | · | `GetSuggestedGroupSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSuggestedGroupSize) |
| `GetSuperTrackedQuestID` | · | · | ✓ | ✓ | ✓ | `local effectivelyTracked = IsWorldQuestHardWatched(self.questID) or (IsWorldQuestWatched(self.questID) and GetSuperTrackedQuestID() == self.questID);` | inferred from Blizzard UI (Era `Blizzard_WorldMap/WM_WorldQuestDataProvider.lua:51`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSuperTrackedQuestID) |
| `GetTabardCreationCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTabardCreationCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTabardCreationCost) |
| `GetTabardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTabardInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTabardInfo) |
| `GetTalentClearInfo` | · | · | ✓ | ✓ | ✓ | `local resourceName, count, _, _, cost = GetTalentClearInfo();` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:14`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentClearInfo) |
| `GetTalentGroupRole` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentGroupRole) |
| `GetTalentInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTalentInfoByID(talentID, specGroupIndex, isInspect, inspectUnit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentInfoByID) |
| `GetTalentInfoBySpecialization` | ✓ | ✓ | · | · | · | `GetTalentInfoBySpecialization(specIndex, tier, column)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentInfoBySpecialization) |
| `GetTalentLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTalentLink(talentID, isInspect, specGroup, inspectID, classID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentLink) |
| `GetTalentPrereqs` | · | · | ✓ | ✓ | ✓ | `GetTalentPrereqs(selectedTab, i, TalentFrame.inspect, TalentFrame.pet, TalentFrame.talentGroup));` | inferred from Blizzard UI (Forever `Blizzard_FrameXML/Cata/TalentFrameBase.lua:144`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentPrereqs) |
| `GetTalentTierInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `tierAvailable, selectedTalent, tierUnlockLevel = GetTalentTierInfo(tier, specGroupIndex, isInspect?, inspectUnit?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentTierInfo) |
| `GetTalentTreeEarlySpells` | · | · | ✓ | ✓ | ✓ | `bonuses = {GetTalentTreeEarlySpells(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:820`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentTreeEarlySpells) |
| `GetTalentTreeRoles` | · | · | ✓ | ✓ | ✓ | `local role1, role2 = GetTalentTreeRoles(self.talentTree, self.inspect, self.pet);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:701`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentTreeRoles) |
| `GetTargetTradeCurrency` | ✓ | ✓ | · | · | · | `GetTargetTradeCurrency()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTargetTradeCurrency) |
| `GetTargetTradeMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetTargetTradeMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTargetTradeMoney) |
| `GetTaskInfo` | ✓ | ✓ | · | · | · | `isInArea, isOnMap, numObjectives = GetTaskInfo(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaskInfo) |
| `GetTaskPOIs` | ✓ | ✓ | · | · | · | `GetTaskPOIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaskPOIs) |
| `GetTasksTable` | ✓ | ✓ | · | · | · | `GetTasksTable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTasksTable) |
| `GetTaxiBenchmarkMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetTaxiBenchmarkMode()` | [Blizzard docs](../api/PlayerScript.md#gettaxibenchmarkmode) |
| `GetTaxiMapID` | ✓ | ✓ | ✓ | ✓ | ✓ | `taxiMapID = GetTaxiMapID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaxiMapID) |
| `GetText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetText(token, gender, ordinal)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetText) |
| `GetTextureMetatable` | ✓ | ✓ | · | · | · | `local TextureMetatable = CopyTable(GetTextureMetatable().__index);` | inferred from Blizzard UI (Forever `Blizzard_UnitFrame/Shared/UnitFrameUtil.lua:129`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTextureMetatable) |
| `GetThreatStatusColor` | ✓ | ✓ | ✓ | ✓ | ✓ | `colorR, colorG, colorB = GetThreatStatusColor(gameErrorIndex)` | [Blizzard docs](../api/Threat.md#getthreatstatuscolor) |
| `GetTickTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTickTime()` | [Blizzard docs](../api/SystemTime.md#getticktime) |
| `GetTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTime()` | [Blizzard docs](../api/SystemTime.md#gettime) |
| `GetTimePreciseSec` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTimePreciseSec()` | [Blizzard docs](../api/Os.md#gettimeprecisesec) |
| `GetTitleName` | ✓ | ✓ | ✓ | ✓ | ✓ | `titleString, playerTitle = GetTitleName(titleMaskID)` | [Blizzard docs](../api/Title.md#gettitlename) |
| `GetTitleText` | ✓ | ✓ | ✓ | ✓ | ✓ | `title = GetTitleText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTitleText) |
| `GetTotalAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `points = GetTotalAchievementPoints(guild?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTotalAchievementPoints) |
| `GetTotemCannotDismiss` | ✓ | ✓ | ✓ | ✓ | ✓ | `cannotDismiss = GetTotemCannotDismiss(slot)` | [Blizzard docs](../api/Totem.md#gettotemcannotdismiss) |
| `GetTotemDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = GetTotemDuration(slot)` | [Blizzard docs](../api/Totem.md#gettotemduration) |
| `GetTotemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `haveTotem, totemName, startTime, duration, icon, modRate, spellID = GetTotemInfo(slot)` | [Blizzard docs](../api/Totem.md#gettoteminfo) |
| `GetTotemTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetTotemTimeLeft(slot)` | [Blizzard docs](../api/Totem.md#gettotemtimeleft) |
| `GetTrackedAchievements` | · | · | ✓ | ✓ | ✓ | `AchievementFrame_UpdateTrackedAchievements(GetTrackedAchievements());` | inferred from Blizzard UI (Forever `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:532`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTrackedAchievements) |
| `GetTrackingTexture` | · | · | ✓ | ✓ | ✓ | `local icon = GetTrackingTexture();` | inferred from Blizzard UI (Era `Blizzard_Minimap/Classic/MinimapTracking_Simple.lua:31`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTrackingTexture) |
| `GetTradePlayerItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, numItems, quality, enchantment, canLoseTransmog = GetTradePlayerItemInfo(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradePlayerItemInfo) |
| `GetTradePlayerItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetTradePlayerItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradePlayerItemLink) |
| `GetTradeSkillCooldown` | · | · | ✓ | ✓ | ✓ | `if ( GetTradeSkillCooldown(id) ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:475`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillCooldown) |
| `GetTradeSkillDescription` | · | · | ✓ | ✓ | ✓ | `if ( GetTradeSkillDescription(id) ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:562`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillDescription) |
| `GetTradeSkillIcon` | · | · | ✓ | ✓ | ✓ | `local icon = GetTradeSkillIcon(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:480`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillIcon) |
| `GetTradeSkillInfo` | · | · | ✓ | ✓ | ✓ | `skillName, skillType, numAvailable, isExpanded, altVerb, numSkillUps, indentLevel, showProgressBar, currentRank, maxRank, startingRank = GetTradeSkillInfo(skillIndex);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:253`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillInfo) |
| `GetTradeSkillInvSlotFilter` | · | · | ✓ | ✓ | ✓ | `return GetTradeSkillInvSlotFilter(filterIndex) == 1;` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:106`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillInvSlotFilter) |
| `GetTradeSkillInvSlots` | · | · | ✓ | ✓ | ✓ | `for filterIndex, name in ipairs({GetTradeSkillInvSlots()}) do` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:95`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillInvSlots) |
| `GetTradeSkillItemLevelFilter` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemLevelFilter) |
| `GetTradeSkillItemLink` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemLink) |
| `GetTradeSkillItemNameFilter` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemNameFilter) |
| `GetTradeSkillItemStats` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemStats) |
| `GetTradeSkillLine` | · | · | ✓ | ✓ | ✓ | `local name, rank, maxRank = GetTradeSkillLine();` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:204`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillLine) |
| `GetTradeSkillListLink` | · | · | ✓ | ✓ | ✓ | `if ( GetTradeSkillListLink() ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:604`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillListLink) |
| `GetTradeSkillNumMade` | · | · | ✓ | ✓ | ✓ | `local minMade,maxMade = GetTradeSkillNumMade(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:486`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillNumMade) |
| `GetTradeSkillNumReagents` | · | · | ✓ | ✓ | ✓ | `local numReagents = GetTradeSkillNumReagents(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:501`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillNumReagents) |
| `GetTradeSkillReagentInfo` | · | · | ✓ | ✓ | ✓ | `local reagentName, reagentTexture, reagentCount, playerReagentCount = GetTradeSkillReagentInfo(id, i);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:510`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillReagentInfo) |
| `GetTradeSkillReagentItemLink` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillReagentItemLink) |
| `GetTradeSkillRecipeLink` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillRecipeLink) |
| `GetTradeskillRepeatCount` | · | · | ✓ | ✓ | ✓ | `TradeSkillInputBox:SetNumber(GetTradeskillRepeatCount());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:197`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeskillRepeatCount) |
| `GetTradeSkillSelectionIndex` | · | · | ✓ | ✓ | ✓ | `if ( GetTradeSkillSelectionIndex() == 0 ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:40`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillSelectionIndex) |
| `GetTradeSkillSubClasses` | · | · | ✓ | ✓ | ✓ | `for index, name in ipairs({GetTradeSkillSubClasses()}) do` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:152`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillSubClasses) |
| `GetTradeSkillSubClassFilter` | · | · | ✓ | ✓ | ✓ | `return (GetTradeSkillSubClassFilter(filterIndex) == 1);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:119`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillSubClassFilter) |
| `GetTradeSkillTools` | · | · | ✓ | ✓ | ✓ | `local spellFocus = BuildColoredListString(GetTradeSkillTools(id));` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:545`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillTools) |
| `GetTradeTargetItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, quantity, quality, isUsable, enchant = GetTradeTargetItemInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeTargetItemInfo) |
| `GetTradeTargetItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetTradeTargetItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeTargetItemLink) |
| `GetTrainerGreetingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `greetingText = GetTrainerGreetingText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerGreetingText) |
| `GetTrainerSelectionIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `selectionIndex = GetTrainerSelectionIndex()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerSelectionIndex) |
| `GetTrainerServiceAbilityReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `ability, hasReq = GetTrainerServiceAbilityReq(trainerIndex, reqIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceAbilityReq) |
| `GetTrainerServiceCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `serviceCost, talentCost, professionCost = GetTrainerServiceCost(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceCost) |
| `GetTrainerServiceDescription` | ✓ | ✓ | ✓ | ✓ | ✓ | `serviceDescription = GetTrainerServiceDescription(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceDescription) |
| `GetTrainerServiceIcon` | ✓ | ✓ | ✓ | ✓ | ✓ | `icon = GetTrainerServiceIcon(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceIcon) |
| `GetTrainerServiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rank, category, expanded = GetTrainerServiceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceInfo) |
| `GetTrainerServiceItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetTrainerServiceItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceItemLink) |
| `GetTrainerServiceLevelReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `reqLevel = GetTrainerServiceLevelReq(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceLevelReq) |
| `GetTrainerServiceNumAbilityReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTrainerServiceNumAbilityReq()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceNumAbilityReq) |
| `GetTrainerServiceSkillLine` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillLine = GetTrainerServiceSkillLine(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceSkillLine) |
| `GetTrainerServiceSkillReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillName, skillLevel, hasReq = GetTrainerServiceSkillReq(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceSkillReq) |
| `GetTrainerServiceStepIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTrainerServiceStepIndex()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceStepIndex) |
| `GetTrainerServiceTypeFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `status = GetTrainerServiceTypeFilter(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceTypeFilter) |
| `GetTrainerTradeskillRankValues` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTrainerTradeskillRankValues()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerTradeskillRankValues) |
| `GetTreasurePickerItemInfo` | ✓ | ✓ | · | · | · | `GetTreasurePickerItemInfo(index, questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTreasurePickerItemInfo) |
| `GetTutorialsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTutorialsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTutorialsEnabled) |
| `GetUICameraInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `posX, posY, posZ, lookAtX, lookAtY, lookAtZ, animID, animVariation, animFrame, useModelCenter = GetUICameraInfo(uiCameraID)` | [Blizzard docs](../api/Camera.md#getuicamerainfo) |
| `GetUITextureKitInfo` | · | · | ✓ | ✓ | ✓ | `local textureKit = GetUITextureKitInfo(textureKitID);` | inferred from Blizzard UI (Forever `Blizzard_SharedXMLBase/TextureUtil.lua:413`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetUITextureKitInfo) |
| `GetUnitChargedPowerPoints` | ✓ | ✓ | · | · | · | `pointIndices = GetUnitChargedPowerPoints(unit)` | [Blizzard docs](../api/Unit.md#getunitchargedpowerpoints) |
| `GetUnitEmpowerHoldAtMaxTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `holdAtMaxTime = GetUnitEmpowerHoldAtMaxTime(unit)` | [Blizzard docs](../api/Unit.md#getunitempowerholdatmaxtime) |
| `GetUnitEmpowerMinHoldTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `minHoldTime = GetUnitEmpowerMinHoldTime(unit)` | [Blizzard docs](../api/Unit.md#getunitempowerminholdtime) |
| `GetUnitEmpowerStageDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = GetUnitEmpowerStageDuration(unit, index)` | [Blizzard docs](../api/Unit.md#getunitempowerstageduration) |
| `GetUnitHealthModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetUnitHealthModifier(unit)` | [Blizzard docs](../api/Unit.md#getunithealthmodifier) |
| `GetUnitHealthRegenRateFromSpirit` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(statFrame.tooltip2, GetUnitHealthRegenRateFromSpirit("player"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/TBC/PaperDollFrame.lua:422`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetUnitHealthRegenRateFromSpirit) |
| `GetUnitManaRegenRateFromSpirit` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(MANA_REGEN_FROM_SPIRIT, GetUnitManaRegenRateFromSpirit("pet"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:861`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetUnitManaRegenRateFromSpirit) |
| `GetUnitMaxHealthModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetUnitMaxHealthModifier(unit)` | [Blizzard docs](../api/Unit.md#getunitmaxhealthmodifier) |
| `GetUnitPowerBarInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetUnitPowerBarInfo(unitToken)` | [Blizzard docs](../api/Unit.md#getunitpowerbarinfo) |
| `GetUnitPowerBarInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetUnitPowerBarInfoByID(barID)` | [Blizzard docs](../api/Unit.md#getunitpowerbarinfobyid) |
| `GetUnitPowerBarStrings` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, tooltip, cost = GetUnitPowerBarStrings(unitToken)` | [Blizzard docs](../api/Unit.md#getunitpowerbarstrings) |
| `GetUnitPowerBarStringsByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, tooltip, cost = GetUnitPowerBarStringsByID(barID)` | [Blizzard docs](../api/Unit.md#getunitpowerbarstringsbyid) |
| `GetUnitPowerBarTextureInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfo(unitToken, textureIndex, timerIndex?)` | [Blizzard docs](../api/Unit.md#getunitpowerbartextureinfo) |
| `GetUnitPowerBarTextureInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, colorR, colorG, colorB, colorA = GetUnitPowerBarTextureInfoByID(barID, textureIndex)` | [Blizzard docs](../api/Unit.md#getunitpowerbartextureinfobyid) |
| `GetUnitPowerModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetUnitPowerModifier(unit)` | [Blizzard docs](../api/Unit.md#getunitpowermodifier) |
| `GetUnitSpeed` | ✓ | ✓ | ✓ | ✓ | ✓ | `currentSpeed, runSpeed, flightSpeed, swimSpeed = GetUnitSpeed(unit)` | [Blizzard docs](../api/Unit.md#getunitspeed) |
| `GetUnitTotalModifiedMaxHealthPercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetUnitTotalModifiedMaxHealthPercent(unit)` | [Blizzard docs](../api/Unit.md#getunittotalmodifiedmaxhealthpercent) |
| `GetUnspentTalentPoints` | · | · | ✓ | ✓ | ✓ | `local talentPoints = GetUnspentTalentPoints(TalentFrame.inspect, TalentFrame.pet, TalentFrame.talentGroup);` | inferred from Blizzard UI (Forever `Blizzard_FrameXML/Cata/TalentFrameBase.lua:378`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetUnspentTalentPoints) |
| `GetUpgradeExpansionLevel` | ✓ | ✓ | · | · | · | `upgradeExpansionLevel = GetUpgradeExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getupgradeexpansionlevel) |
| `GetVehicleUIIndicator` | ✓ | ✓ | ✓ | ✓ | ✓ | `backgroundTextureID, numSeatIndicators = GetVehicleUIIndicator(vehicleIndicatorID)` | [Blizzard docs](../api/Unit.md#getvehicleuiindicator) |
| `GetVehicleUIIndicatorSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `virtualSeatIndex, xPos, yPos = GetVehicleUIIndicatorSeat(vehicleIndicatorID, indicatorSeatIndex)` | [Blizzard docs](../api/Unit.md#getvehicleuiindicatorseat) |
| `GetVersatilityBonus` | ✓ | ✓ | · | · | · | `result = GetVersatilityBonus(combatRating)` | [Blizzard docs](../api/PlayerScript.md#getversatilitybonus) |
| `GetVideoCaps` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetVideoCaps()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetVideoCaps) |
| `GetWarGameQueueStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWarGameQueueStatus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWarGameQueueStatus) |
| `GetWarGameTypeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWarGameTypeInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWarGameTypeInfo) |
| `GetWeaponEnchantInfo` | · | · | ✓ | ✓ | ✓ | `hasMainHandEnchant, mainHandExpiration, mainHandCharges, mainHandEnchantID, hasOffHandEnchant, offHandExpiration, offHandCharges, offHandEnchantID, hasRangedEnchant, rangedExpiration, rangedCharges, rangedEnchantID = GetWeaponEnchantInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWeaponEnchantInfo) |
| `GetWebTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWebTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWebTicket) |
| `GetWorldElapsedTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `description, elapsedTime, type = GetWorldElapsedTime(timerID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldElapsedTime) |
| `GetWorldElapsedTimers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWorldElapsedTimers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldElapsedTimers) |
| `GetWorldMapActionButtonSpellInfo` | ✓ | ✓ | · | · | · | `GetWorldMapActionButtonSpellInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldMapActionButtonSpellInfo) |
| `GetWorldPVPQueueMapName` | · | · | ✓ | ✓ | ✓ | `dialog:SetText(WORLD_PVP_INVITED_WARMUP:format(GetWorldPVPQueueMapName(true)));` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:1610`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldPVPQueueMapName) |
| `GetWorldPVPQueueStatus` | ✓ | ✓ | · | · | ✓ | `status, mapName, queueID, expireTime, averageWaitTime, queuedTime, suspended = GetWorldPVPQueueStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldPVPQueueStatus) |
| `GetXPExhaustion` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetXPExhaustion()` | [Blizzard docs](../api/PlayerScript.md#getxpexhaustion) |
| `GetZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetZoneText()` | [Blizzard docs](../api/ZoneScript.md#getzonetext) |
| `GiveMasterLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GiveMasterLoot(slot, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GiveMasterLoot) |
| `GlyphMatchesSocket` | · | · | · | · | ✓ | `if ( GlyphMatchesSocket(self:GetID()) and self.background:IsShown() ) then` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Wrath/Blizzard_GlyphUI.lua:227`) · [wiki](https://warcraft.wiki.gg/wiki/API_GlyphMatchesSocket) |
| `GMEuropaBugsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaBugsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaBugsEnabled) |
| `GMEuropaComplaintsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaComplaintsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaComplaintsEnabled) |
| `GMEuropaSuggestionsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaSuggestionsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaSuggestionsEnabled) |
| `GMEuropaTicketsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaTicketsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaTicketsEnabled) |
| `GMItemRestorationButtonEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMItemRestorationButtonEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMItemRestorationButtonEnabled) |
| `GMQuickTicketSystemEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMQuickTicketSystemEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMQuickTicketSystemEnabled) |
| `GMQuickTicketSystemThrottled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMQuickTicketSystemThrottled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMQuickTicketSystemThrottled) |
| `GMReportLag` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMReportLag()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMReportLag) |
| `GMRequestPlayerInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMRequestPlayerInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMRequestPlayerInfo) |
| `GMResponseResolve` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMResponseResolve()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMResponseResolve) |
| `GMSubmitBug` | · | · | ✓ | ✓ | ✓ | `GMSubmitBug(surveyString)` | inferred from Blizzard UI (Era `Blizzard_PTRFeedback/Blizzard_PTRFeedback_Frames.lua:465`) · [wiki](https://warcraft.wiki.gg/wiki/API_GMSubmitBug) |
| `GMSubmitSuggestion` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GMSubmitSuggestion) |
| `GMSurveyAnswer` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyAnswer()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyAnswer) |
| `GMSurveyAnswerSubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyAnswerSubmit(question, rank, comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyAnswerSubmit) |
| `GMSurveyCommentSubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyCommentSubmit(comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyCommentSubmit) |
| `GMSurveyNumAnswers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyNumAnswers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyNumAnswers) |
| `GMSurveyQuestion` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyQuestion(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyQuestion) |
| `GMSurveySubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveySubmit()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveySubmit) |
| `GroupHasOfflineMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GroupHasOfflineMember()` | [wiki](https://warcraft.wiki.gg/wiki/API_GroupHasOfflineMember) |
| `GuildControlAddRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlAddRank(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlAddRank) |
| `GuildControlDelRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlDelRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlDelRank) |
| `GuildControlGetAllowedShifts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetAllowedShifts(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetAllowedShifts) |
| `GuildControlGetNumRanks` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetNumRanks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetNumRanks) |
| `GuildControlGetRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetRank()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetRank) |
| `GuildControlGetRankName` | ✓ | ✓ | ✓ | ✓ | ✓ | `rankName = GuildControlGetRankName(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetRankName) |
| `GuildControlSaveRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSaveRank(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSaveRank) |
| `GuildControlSetRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSetRank(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSetRank) |
| `GuildControlSetRankFlag` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSetRankFlag(index, enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSetRankFlag) |
| `GuildControlShiftRankDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlShiftRankDown(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlShiftRankDown) |
| `GuildControlShiftRankUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlShiftRankUp(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlShiftRankUp) |
| `GuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildInfo) |
| `GuildMasterAbsent` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildMasterAbsent()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildMasterAbsent) |
| `GuildNewsSetSticky` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildNewsSetSticky(index, bool)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildNewsSetSticky) |
| `GuildNewsSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildNewsSort(byDate)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildNewsSort) |
