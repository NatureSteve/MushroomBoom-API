# Global functions: G

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `GetAbandonQuestItems` | · | · | ✓ | ✓ | ✓ | `itemIDs = C_QuestLog.GetAbandonQuestItems()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getabandonquestitems) |
| `GetAbandonQuestName` | · | · | ✓ | ✓ | ✓ | `questName = GetAbandonQuestName()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getabandonquestname) |
| `GetAccountExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetAccountExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getaccountexpansionlevel) |
| `GetAchievementCategory` | ✓ | ✓ | ✓ | ✓ | ✓ | `categoryID = GetAchievementCategory(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCategory) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementcategory) |
| `GetAchievementComparisonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `completed, month, day, year = GetAchievementComparisonInfo(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementComparisonInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementcomparisoninfo) |
| `GetAchievementCriteriaInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `criteriaString, criteriaType, completed, quantity, reqQuantity, charName, flags, assetID, quantityString, criteriaID, eligible, duration, elapsed = GetAchievementCriteriaInfo(achievementID, criteriaIndex, countHidden?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCriteriaInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementcriteriainfo) |
| `GetAchievementCriteriaInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `criteriaString, criteriaType, completed, quantity, reqQuantity, charName, flags, assetID, quantityString, criteriaID, eligible, duration, elapsed = GetAchievementCriteriaInfoByID(achievementID, criteriaID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementCriteriaInfoByID) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementcriteriainfobyid) |
| `GetAchievementGuildRep` | ✓ | ✓ | · | · | ✓ | `requiresRep, hasRep, repLevel = GetAchievementGuildRep(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementGuildRep) |
| `GetAchievementInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, points, completed, month, day, year, description, flags, icon, rewardText, isGuild, wasEarnedByMe, earnedBy, isStatistic = GetAchievementInfo(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementinfo) |
| `GetAchievementLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetAchievementLink(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementlink) |
| `GetAchievementNumCriteria` | ✓ | ✓ | ✓ | ✓ | ✓ | `numCriteria = GetAchievementNumCriteria(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementNumCriteria) · [Wowpedia notes](../../docs/wowpedia/G.md#getachievementnumcriteria) |
| `GetAchievementNumRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementNumRewards(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementNumRewards) |
| `GetAchievementReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementReward(achievementID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementReward) |
| `GetAchievementSearchProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementSearchProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementSearchProgress) |
| `GetAchievementSearchSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAchievementSearchSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAchievementSearchSize) |
| `GetActionBarToggles` | ✓ | ✓ | ✓ | ✓ | ✓ | `bar1, bar2, bar3, bar4, bar5, bar6, bar7 = GetActionBarToggles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActionBarToggles) · [Wowpedia notes](../../docs/wowpedia/G.md#getactionbartoggles) |
| `GetActionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `actionType, id, subType = GetActionInfo(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActionInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getactioninfo) |
| `GetActiveArtifactByRace` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture = GetActiveArtifactByRace(branchIndex, artifactIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveArtifactByRace) · [Wowpedia notes](../../docs/wowpedia/G.md#getactiveartifactbyrace) |
| `GetActiveLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveLevel(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveLevel) |
| `GetActiveLootRollIDs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveLootRollIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveLootRollIDs) |
| `GetActiveQuestID` | ✓ | ✓ | · | · | · | `GetActiveQuestID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveQuestID) |
| `GetActiveTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetActiveTitle(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetActiveTitle) |
| `GetAddOnCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAddOnCPUUsage(name)` | [Blizzard docs](../api/PerformanceScript.md#getaddoncpuusage) |
| `GetAddOnMemoryUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAddOnMemoryUsage(name)` | [Blizzard docs](../api/PerformanceScript.md#getaddonmemoryusage) |
| `GetAllowLowLevelRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAllowLowLevelRaid()` | [Blizzard docs](../api/PlayerScript.md#getallowlowlevelraid) |
| `GetAllowRecentAlliesSeeLocation` | ✓ | ✓ | · | · | · | `allowRecentAlliesSeeLocation = GetAllowRecentAlliesSeeLocation()` | [Blizzard docs](../api/PlayerScript.md#getallowrecentalliesseelocation) |
| `GetAlternativeDefaultLanguage` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAlternativeDefaultLanguage()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAlternativeDefaultLanguage) |
| `GetArchaeologyInfo` | ✓ | ✓ | · | · | ✓ | `localizedName = GetArchaeologyInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getarchaeologyinfo) |
| `GetArchaeologyRaceInfo` | ✓ | ✓ | · | · | ✓ | `raceName, raceTexture, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments = GetArchaeologyRaceInfo(raceIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyRaceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getarchaeologyraceinfo) |
| `GetArchaeologyRaceInfoByID` | ✓ | ✓ | · | · | ✓ | `raceName, raceTextureID, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments = GetArchaeologyRaceInfoByID(branchID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArchaeologyRaceInfoByID) · [Wowpedia notes](../../docs/wowpedia/G.md#getarchaeologyraceinfobyid) |
| `GetAreaSpiritHealerTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAreaSpiritHealerTime()` | [Blizzard docs](../api/PlayerScript.md#getareaspirithealertime) |
| `GetAreaText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetAreaText()` | [Blizzard docs](../api/ZoneScript.md#getareatext) |
| `GetArenaOpponentSpec` | ✓ | ✓ | ✓ | ✓ | ✓ | `specID, gender = GetArenaOpponentSpec(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaOpponentSpec) · [Wowpedia notes](../../docs/wowpedia/G.md#getarenaopponentspec) |
| `GetArenaTeam` | · | · | ✓ | ✓ | ✓ | `teamName, teamSize, teamRating, weekPlayed, weekWins, seasonPlayed, seasonWins, playerPlayed, seasonPlayerPlayed, teamRank, playerRating = GetArenaTeam(id)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getarenateam) |
| `GetArenaTeamGdfInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamGdfInfo) |
| `GetArenaTeamIndexBySize` | · | · | ✓ | ✓ | ✓ | `index = GetArenaTeamIndexBySize(size)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getarenateamindexbysize) |
| `GetArenaTeamRosterInfo` | · | · | ✓ | ✓ | ✓ | `name, rank, level, class, online, played, win, seasonPlayed, seasonWin, personalRating = GetArenaTeamRosterInfo(teamindex, playerid)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getarenateamrosterinfo) |
| `GetArenaTeamRosterSelection` | · | · | ✓ | ✓ | ✓ | `if ( GetArenaTeamRosterSelection(id) == i ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:539`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamRosterSelection) |
| `GetArenaTeamRosterShowOffline` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetArenaTeamRosterShowOffline) |
| `GetArmorPenetration` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetArmorPenetration()` | [Blizzard docs](../api/PlayerScript.md#getarmorpenetration) |
| `GetArtifactInfoByRace` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, firstCompletionTime, completionCount = GetArtifactInfoByRace(raceIndex, artifactIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArtifactInfoByRace) · [Wowpedia notes](../../docs/wowpedia/G.md#getartifactinfobyrace) |
| `GetArtifactProgress` | ✓ | ✓ | · | · | ✓ | `numFragmentsCollected, numFragmentsAdded, numFragmentsRequired = GetArtifactProgress()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetArtifactProgress) · [Wowpedia notes](../../docs/wowpedia/G.md#getartifactprogress) |
| `GetAttackPowerForStat` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAttackPowerForStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getattackpowerforstat) |
| `GetAuctionDeposit` | · | · | ✓ | ✓ | ✓ | `MoneyFrame_Update("AuctionsDepositMoneyFrame", GetAuctionDeposit(AuctionFrameAuctions.duration or 0, startPrice, buyoutPrice, AuctionsStackSizeEntry:GetNumber(), AuctionsNumStacksEntry:GetNumber()));` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1883`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionDeposit) |
| `GetAuctionHouseDepositRate` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionHouseDepositRate) |
| `GetAuctionItemBattlePetInfo` | · | · | ✓ | ✓ | ✓ | `creatureID, displayID = GetAuctionItemBattlePetInfo(type, index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getauctionitembattlepetinfo) |
| `GetAuctionItemInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, count, quality, canUse, level, levelColHeader, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, saleStatus, itemId, hasAllInfo =  GetAuctionItemInfo("list", offset + i);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:977`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionItemInfo) |
| `GetAuctionItemLink` | · | · | ✓ | ✓ | ✓ | `itemLink = GetAuctionItemLink(type, index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getauctionitemlink) |
| `GetAuctionItemSubClasses` | · | · | ✓ | ✓ | ✓ | `subClass1, subClass2, subClass3, ... = GetAuctionItemSubClasses(classID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getauctionitemsubclasses) |
| `GetAuctionItemTimeLeft` | · | · | ✓ | ✓ | ✓ | `timeleft = GetAuctionItemTimeLeft(type, index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getauctionitemtimeleft) |
| `GetAuctionSellItemInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, count, quality, canUse, price, pricePerUnit, stackCount, totalCount, itemID = GetAuctionSellItemInfo()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getauctionselliteminfo) |
| `GetAuctionSort` | · | · | ✓ | ✓ | ✓ | `local existingSortColumn, existingSortReverse = GetAuctionSort(sortTable, 1);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:70`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetAuctionSort) |
| `GetAutoDeclineGuildInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAutoDeclineGuildInvites()` | [Blizzard docs](../api/PlayerScript.md#getautodeclineguildinvites) |
| `GetAutoDeclineNeighborhoodInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAutoDeclineNeighborhoodInvites()` | [Blizzard docs](../api/PlayerScript.md#getautodeclineneighborhoodinvites) |
| `GetAutoQuestPopUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `questID, type = GetAutoQuestPopUp(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAutoQuestPopUp) · [Wowpedia notes](../../docs/wowpedia/G.md#getautoquestpopup) |
| `GetAvailableBandwidth` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetAvailableBandwidth()` | [Blizzard docs](../api/Streaming.md#getavailablebandwidth) |
| `GetAvailableLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAvailableLevel(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableLevel) |
| `GetAvailableLocaleInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeInfos = GetAvailableLocaleInfo(ignoreLocaleRestrictions)` | [Blizzard docs](../api/Locale.md#getavailablelocaleinfo) |
| `GetAvailableLocales` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetAvailableLocales(ignoreLocaleRestrictions)` | [Blizzard docs](../api/Locale.md#getavailablelocales) |
| `GetAvailableQuestInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTrivial, frequency, isRepeatable, isLegendary, questID, isImportant = GetAvailableQuestInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableQuestInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getavailablequestinfo) |
| `GetAvailableTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetAvailableTitle(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAvailableTitle) |
| `GetAverageItemLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `avgItemLevel, avgItemLevelEquipped, avgItemLevelPvp = GetAverageItemLevel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetAverageItemLevel) · [Wowpedia notes](../../docs/wowpedia/G.md#getaverageitemlevel) |
| `GetAvoidance` | ✓ | ✓ | · | · | · | `result = GetAvoidance()` | [Blizzard docs](../api/PlayerScript.md#getavoidance) |
| `GetBackgroundLoadingStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBackgroundLoadingStatus()` | [Blizzard docs](../api/Streaming.md#getbackgroundloadingstatus) |
| `GetBackpackCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, count, icon, currencyID = GetBackpackCurrencyInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbackpackcurrencyinfo) |
| `GetBankSlotCost` | · | · | ✓ | ✓ | ✓ | `cost = GetBankSlotCost(numSlots)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbankslotcost) |
| `GetBaseDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `baseDifficultyID = GetBaseDifficultyID(difficultyID)` | [Blizzard docs](../api/Instance.md#getbasedifficultyid) |
| `GetBattlefieldArenaFaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `myFaction = GetBattlefieldArenaFaction()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldArenaFaction) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldarenafaction) |
| `GetBattlefieldEstimatedWaitTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `waitTime = GetBattlefieldEstimatedWaitTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldEstimatedWaitTime) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldestimatedwaittime) |
| `GetBattlefieldFlagPosition` | · | · | ✓ | ✓ | ✓ | `flagX, flagY, flagToken = GetBattlefieldFlagPosition(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldflagposition) |
| `GetBattlefieldInstanceExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiration = GetBattlefieldInstanceExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldInstanceExpiration) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldinstanceexpiration) |
| `GetBattlefieldInstanceInfo` | · | · | ✓ | ✓ | ✓ | `instanceID = GetBattlefieldInstanceInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldinstanceinfo) |
| `GetBattlefieldInstanceRunTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetBattlefieldInstanceRunTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldInstanceRunTime) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldinstanceruntime) |
| `GetBattlefieldMapIconScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetBattlefieldMapIconScale()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldMapIconScale) |
| `GetBattlefieldPortExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiration = GetBattlefieldPortExpiration(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldPortExpiration) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldportexpiration) |
| `GetBattlefieldScore` | · | · | ✓ | ✓ | ✓ | `name, killingBlows, honorableKills, deaths, honorGained, faction, race, class, classToken, damageDone, healingDone, bgRating, ratingChange, preMatchMMR, mmrChange, talentSpec = GetBattlefieldScore(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldscore) |
| `GetBattlefieldStatData` | · | · | ✓ | ✓ | ✓ | `battlefieldStatData = GetBattlefieldStatData(playerIndex, slotIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldstatdata) |
| `GetBattlefieldStatInfo` | · | · | ✓ | ✓ | ✓ | `name, icon, tooltip = GetBattlefieldStatInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldstatinfo) |
| `GetBattlefieldStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `status, mapName, teamSize, registeredMatch, suspendedQueue, queueType, gameType, role, asGroup, shortDescription, longDescription, isSoloQueue = GetBattlefieldStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldStatus) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldstatus) |
| `GetBattlefieldTeamInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `teamName, oldTeamRating, newTeamRating, teamRating = GetBattlefieldTeamInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldTeamInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldteaminfo) |
| `GetBattlefieldTimeWaited` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeInQueue = GetBattlefieldTimeWaited(battlegroundQueuePosition)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldTimeWaited) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldtimewaited) |
| `GetBattlefieldWinner` | ✓ | ✓ | ✓ | ✓ | ✓ | `winner = GetBattlefieldWinner()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlefieldWinner) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlefieldwinner) |
| `GetBattlegroundInfo` | · | · | ✓ | ✓ | ✓ | `name, canEnter, isHoliday, isRandom, battleGroundID, info = GetBattlegroundInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlegroundinfo) |
| `GetBattlegroundPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `currentPoints, maxPoints = GetBattlegroundPoints(team)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBattlegroundPoints) · [Wowpedia notes](../../docs/wowpedia/G.md#getbattlegroundpoints) |
| `GetBestFlexRaidChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `flexDungeonID = GetBestFlexRaidChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBestFlexRaidChoice) · [Wowpedia notes](../../docs/wowpedia/G.md#getbestflexraidchoice) |
| `GetBestRFChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `dungeonId = GetBestRFChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBestRFChoice) · [Wowpedia notes](../../docs/wowpedia/G.md#getbestrfchoice) |
| `GetBidderAuctionItems` | · | · | ✓ | ✓ | ✓ | `GetBidderAuctionItems(AuctionFrameBid.page);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:312`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetBidderAuctionItems) |
| `GetBillingTimeRested` | ✓ | ✓ | ✓ | ✓ | ✓ | `billingTimeRested = GetBillingTimeRested()` | [Blizzard docs](../api/Client.md#getbillingtimerested) |
| `GetBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `command, category, key1, key2, ... = GetBinding(index, alwaysIncludeGamepad?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBinding) · [Wowpedia notes](../../docs/wowpedia/G.md#getbinding) |
| `GetBindingAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `action = GetBindingAction(binding, checkOverride?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingAction) · [Wowpedia notes](../../docs/wowpedia/G.md#getbindingaction) |
| `GetBindingKey` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetBindingKey(command)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingKey) · [Wowpedia notes](../../docs/wowpedia/G.md#getbindingkey) |
| `GetBindingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetBindingText(key?, prefix?, abbreviate?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBindingText) · [Wowpedia notes](../../docs/wowpedia/G.md#getbindingtext) |
| `GetBindLocation` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBindLocation()` | [Blizzard docs](../api/PlayerScript.md#getbindlocation) |
| `GetBlockChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetBlockChance()` | [Blizzard docs](../api/PlayerScript.md#getblockchance) |
| `GetBuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo = GetBuildInfo()` | [Blizzard docs](../api/Build.md#getbuildinfo) |
| `GetBuildOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSet = GetBuildOption(name)` | [Blizzard docs](../api/Build.md#getbuildoption) |
| `GetButtonMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetButtonMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetButtonMetatable) · [Wowpedia notes](../../docs/wowpedia/G.md#getbuttonmetatable) |
| `GetBuybackItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, price, quantity, numAvailable, isUsable, isBound = GetBuybackItemInfo(slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBuybackItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getbuybackiteminfo) |
| `GetBuybackItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetBuybackItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetBuybackItemLink) |
| `GetCallPetSpellInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCallPetSpellInfo(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCallPetSpellInfo) |
| `GetCallstackHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetCallstackHeight()` | [Blizzard docs](../api/FrameScript.md#getcallstackheight) |
| `GetCameraFOVDefaults` | ✓ | ✓ | ✓ | ✓ | ✓ | `fieldOfViewDegreesDefault, fieldOfViewDegreesPlayerMin, fieldOfViewDegreesPlayerMax = GetCameraFOVDefaults()` | [Blizzard docs](../api/Camera.md#getcamerafovdefaults) |
| `GetCameraZoom` | ✓ | ✓ | ✓ | ✓ | ✓ | `zoom = GetCameraZoom()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCameraZoom) · [Wowpedia notes](../../docs/wowpedia/G.md#getcamerazoom) |
| `GetCategoryAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCategoryAchievementPoints(categoryID, includeSubCategories)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryAchievementPoints) |
| `GetCategoryInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `title, parentCategoryID, flags = GetCategoryInfo(categoryID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getcategoryinfo) |
| `GetCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `idTable = GetCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryList) · [Wowpedia notes](../../docs/wowpedia/G.md#getcategorylist) |
| `GetCategoryNumAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed, incompleted = GetCategoryNumAchievements(categoryId, includeAll?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCategoryNumAchievements) · [Wowpedia notes](../../docs/wowpedia/G.md#getcategorynumachievements) |
| `GetCemeteryPreference` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCemeteryPreference()` | [Blizzard docs](../api/PlayerScript.md#getcemeterypreference) |
| `GetChannelDisplayInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, header, collapsed, channelNumber, count, active, category, channelType = GetChannelDisplayInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelDisplayInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getchanneldisplayinfo) |
| `GetChannelList` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, disabled, ... = GetChannelList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelList) · [Wowpedia notes](../../docs/wowpedia/G.md#getchannellist) |
| `GetChannelName` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, instanceID, isCommunitiesChannel = GetChannelName(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChannelName) · [Wowpedia notes](../../docs/wowpedia/G.md#getchannelname) |
| `GetChatTypeIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetChatTypeIndex(messageGroup)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatTypeIndex) · [Wowpedia notes](../../docs/wowpedia/G.md#getchattypeindex) |
| `GetChatWindowChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `channelName1, channelId1, ... = GetChatWindowChannels(frameId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowChannels) · [Wowpedia notes](../../docs/wowpedia/G.md#getchatwindowchannels) |
| `GetChatWindowInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, fontSize, r, g, b, alpha, shown, locked, docked, uninteractable = GetChatWindowInfo(frameIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getchatwindowinfo) |
| `GetChatWindowMessages` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetChatWindowMessages(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowMessages) · [Wowpedia notes](../../docs/wowpedia/G.md#getchatwindowmessages) |
| `GetChatWindowSavedDimensions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetChatWindowSavedDimensions(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowSavedDimensions) |
| `GetChatWindowSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetChatWindowSavedPosition(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetChatWindowSavedPosition) |
| `GetClassicExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetClassicExpansionLevel()` | [Blizzard docs](../api/ExpansionInfo.md#getclassicexpansionlevel) |
| `GetClassInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `className, classFile, classID = GetClassInfo(classID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetClassInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getclassinfo) |
| `GetClickFrame` | ✓ | ✓ | ✓ | ✓ | ✓ | `frame = GetClickFrame(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetClickFrame) · [Wowpedia notes](../../docs/wowpedia/G.md#getclickframe) |
| `GetClientDisplayExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetClientDisplayExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getclientdisplayexpansionlevel) |
| `GetCollapsingStarCost` | ✓ | ✓ | · | · | · | `cost = GetCollapsingStarCost()` | [Blizzard docs](../api/PlayerScript.md#getcollapsingstarcost) |
| `GetCombatRating` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCombatRating(ratingIndex)` | [Blizzard docs](../api/PlayerScript.md#getcombatrating) |
| `GetCombatRatingBonus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCombatRatingBonus(ratingIndex)` | [Blizzard docs](../api/PlayerScript.md#getcombatratingbonus) |
| `GetCombatRatingBonusForCombatRatingValue` | ✓ | ✓ | · | · | · | `result = GetCombatRatingBonusForCombatRatingValue(ratingIndex, value)` | [Blizzard docs](../api/PlayerScript.md#getcombatratingbonusforcombatratingvalue) |
| `GetComboPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetComboPoints(unit, target)` | [Blizzard docs](../api/Unit.md#getcombopoints) |
| `GetCompanionCooldown` | · | · | ✓ | ✓ | ✓ | `startTime, duration, isEnabled = GetCompanionCooldown("type", id)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcompanioncooldown) |
| `GetCompanionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `creatureID, creatureName, creatureSpellID, icon, issummoned, mountType = GetCompanionInfo(type, id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCompanionInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getcompanioninfo) |
| `GetComparisonAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetComparisonAchievementPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonAchievementPoints) |
| `GetComparisonCategoryNumAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetComparisonCategoryNumAchievements(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonCategoryNumAchievements) |
| `GetComparisonStatistic` | ✓ | ✓ | ✓ | ✓ | ✓ | `value = GetComparisonStatistic(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetComparisonStatistic) · [Wowpedia notes](../../docs/wowpedia/G.md#getcomparisonstatistic) |
| `GetCorpseRecoveryDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCorpseRecoveryDelay()` | [Blizzard docs](../api/PlayerScript.md#getcorpserecoverydelay) |
| `GetCorruption` | ✓ | ✓ | · | · | · | `result = GetCorruption()` | [Blizzard docs](../api/PlayerScript.md#getcorruption) |
| `GetCorruptionResistance` | ✓ | ✓ | · | · | · | `result = GetCorruptionResistance()` | [Blizzard docs](../api/PlayerScript.md#getcorruptionresistance) |
| `GetCraftButtonToken` | · | · | ✓ | ✓ | ✓ | `CraftCreateButton:SetText(getglobal(GetCraftButtonToken()));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:125`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftButtonToken) |
| `GetCraftCooldown` | · | · | ✓ | ✓ | ✓ | `local craftCooldownTime = GetCraftCooldown(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:368`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftCooldown) |
| `GetCraftDescription` | · | · | ✓ | ✓ | ✓ | `craftDescription = GetCraftDescription(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftdescription) |
| `GetCraftDisplaySkillLine` | · | · | ✓ | ✓ | ✓ | `name, rank, maxRank = GetCraftDisplaySkillLine()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftdisplayskillline) |
| `GetCraftFilter` | · | · | ✓ | ✓ | ✓ | `return GetCraftFilter(index);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:64`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftFilter) |
| `GetCraftIcon` | · | · | ✓ | ✓ | ✓ | `CraftIcon:SetNormalTexture(GetCraftIcon(id));` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:342`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftIcon) |
| `GetCraftInfo` | · | · | ✓ | ✓ | ✓ | `craftName, craftSubSpellName, craftType, numAvailable, isExpanded, trainingPointCost, requiredLevel = GetCraftInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftinfo) |
| `GetCraftItemLink` | · | · | ✓ | ✓ | ✓ | `itemLink = GetCraftItemLink(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftitemlink) |
| `GetCraftName` | · | · | ✓ | ✓ | ✓ | `craftName = GetCraftName()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftname) |
| `GetCraftNumMade` | · | · | ✓ | ✓ | ✓ | `local minMade,maxMade = GetCraftNumMade(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:345`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftNumMade) |
| `GetCraftNumReagents` | · | · | ✓ | ✓ | ✓ | `numRequiredReagents = GetCraftNumReagents(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftnumreagents) |
| `GetCraftReagentInfo` | · | · | ✓ | ✓ | ✓ | `name, texturePath, numRequired, numHave = GetCraftReagentInfo(index, n)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftreagentinfo) |
| `GetCraftReagentItemLink` | · | · | ✓ | ✓ | ✓ | `reagentLink = GetCraftReagentItemLink(index, n)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftreagentitemlink) |
| `GetCraftRecipeLink` | · | · | ✓ | ✓ | ✓ | `link = GetCraftRecipeLink(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftrecipelink) |
| `GetCraftSelectionIndex` | · | · | ✓ | ✓ | ✓ | `local selection = GetCraftSelectionIndex();` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:516`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSelectionIndex) |
| `GetCraftSkillLine` | · | · | ✓ | ✓ | ✓ | `currentCraftingWindow = GetCraftSkillLine(n)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftskillline) |
| `GetCraftSlots` | · | · | ✓ | ✓ | ✓ | `for index, slot in ipairs({GetCraftSlots()}) do -- Dropdown table can change, so ensure we do not cache this.` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:76`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCraftSlots) |
| `GetCraftSpellFocus` | · | · | ✓ | ✓ | ✓ | `catalystName, number1 = GetCraftSpellFocus(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcraftspellfocus) |
| `GetCreditsDisplayInfo` | ✓ | ✓ | · | · | · | `info = GetCreditsDisplayInfo()` | [Blizzard docs](../api/Expansion.md#getcreditsdisplayinfo) |
| `GetCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCritChance()` | [Blizzard docs](../api/PlayerScript.md#getcritchance) |
| `GetCritChanceFromAgility` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(STAT_TOOLTIP_BONUS_AP, BreakUpLargeNumbers(attackPower)) .. format(statFrame.tooltip2, GetCritChanceFromAgility("player"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:802`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCritChanceFromAgility) |
| `GetCritChanceFromStat` | ✓ | ✓ | · | · | · | `critChance = GetCritChanceFromStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getcritchancefromstat) |
| `GetCritChanceProvidesParryEffect` | ✓ | ✓ | · | · | · | `result = GetCritChanceProvidesParryEffect()` | [Blizzard docs](../api/PlayerScript.md#getcritchanceprovidesparryeffect) |
| `GetCriteriaSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCriteriaSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCriteriaSpell) |
| `GetCurrencyLink` | · | · | ✓ | ✓ | ✓ | `currencyLink = GetCurrencyLink(currencyID,currencyAmount)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrencylink) |
| `GetCurrencyListInfo` | · | · | ✓ | ✓ | ✓ | `name, isHeader, isExpanded, isUnused, isWatched, count, icon, maximum, hasWeeklyLimit, currentWeeklyAmount, unknown, itemID = GetCurrencyListInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrencylistinfo) |
| `GetCurrencyListSize` | · | · | ✓ | ✓ | ✓ | `listSize = GetCurrencyListSize();` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrencylistsize) |
| `GetCurrentArenaSeason` | ✓ | ✓ | ✓ | ✓ | ✓ | `season = GetCurrentArenaSeason()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentArenaSeason) · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrentarenaseason) |
| `GetCurrentArenaSeasonUsesTeams` | · | · | ✓ | ✓ | ✓ | `if ( not GetCurrentArenaSeasonUsesTeams() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:69`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentArenaSeasonUsesTeams) |
| `GetCurrentBindingSet` | ✓ | ✓ | ✓ | ✓ | ✓ | `which = GetCurrentBindingSet()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentBindingSet) · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrentbindingset) |
| `GetCurrentCinematicSummary` | ✓ | ✓ | ✓ | ✓ | ✓ | `summary = GetCurrentCinematicSummary()` | [Blizzard docs](../api/Cinematic.md#getcurrentcinematicsummary) |
| `GetCurrentEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentEnvironment) |
| `GetCurrentEventID` | ✓ | ✓ | ✓ | ✓ | ✓ | `eventID = GetCurrentEventID()` | [Blizzard docs](../api/FrameScript.md#getcurrenteventid) |
| `GetCurrentGlyphNameForSpell` | ✓ | ✓ | · | · | · | `GetCurrentGlyphNameForSpell(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGlyphNameForSpell) |
| `GetCurrentGraphicsAPI` | ✓ | ✓ | ✓ | ✓ | ✓ | `gxAPI = GetCurrentGraphicsAPI()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGraphicsAPI) · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrentgraphicsapi) |
| `GetCurrentGraphicsSetting` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentGraphicsSetting()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGraphicsSetting) |
| `GetCurrentGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentGuildBankTab()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentGuildBankTab) |
| `GetCurrentKeyBoardFocus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentKeyBoardFocus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentKeyBoardFocus) |
| `GetCurrentLevelFeatures` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentLevelFeatures(level)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentLevelFeatures) |
| `GetCurrentLevelSpells` | · | · | ✓ | ✓ | ✓ | `id = GetCurrentLevelSpells(level)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getcurrentlevelspells) |
| `GetCurrentRegion` | ✓ | ✓ | ✓ | ✓ | ✓ | `region = GetCurrentRegion()` | [Blizzard docs](../api/Locale.md#getcurrentregion) |
| `GetCurrentRegionName` | ✓ | ✓ | ✓ | ✓ | ✓ | `regionName = GetCurrentRegionName()` | [Blizzard docs](../api/Expansion.md#getcurrentregionname) |
| `GetCurrentScaledResolution` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCurrentScaledResolution()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetCurrentScaledResolution) |
| `GetCurrentTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetCurrentTitle()` | [Blizzard docs](../api/Title.md#getcurrenttitle) |
| `GetCursorCenterPosition` | ✓ | ✓ | · | · | · | `posX, posY = GetCursorCenterPosition()` | [Blizzard docs](../api/Input.md#getcursorcenterposition) |
| `GetCursorDelta` | ✓ | ✓ | ✓ | ✓ | ✓ | `deltaX, deltaY = GetCursorDelta()` | [Blizzard docs](../api/Input.md#getcursordelta) |
| `GetCursorInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetCursorInfo()` | [Blizzard docs](../api/GameCursor.md#getcursorinfo) |
| `GetCursorMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetCursorMoney()` | [Blizzard docs](../api/GameCursor.md#getcursormoney) |
| `GetCursorPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `posX, posY = GetCursorPosition()` | [Blizzard docs](../api/Input.md#getcursorposition) |
| `GetDailyQuestsCompleted` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDailyQuestsCompleted()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDailyQuestsCompleted) |
| `GetDefaultLanguage` | ✓ | ✓ | ✓ | ✓ | ✓ | `language, languageID = GetDefaultLanguage()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDefaultLanguage) · [Wowpedia notes](../../docs/wowpedia/G.md#getdefaultlanguage) |
| `GetDefaultScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `scale = GetDefaultScale()` | [Blizzard docs](../api/Screen.md#getdefaultscale) |
| `GetDemotionRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDemotionRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDemotionRank) |
| `GetDifficultyInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, instanceType, isHeroic, isChallengeMode, displayHeroic, displayMythic, toggleDifficultyID, isLFR, minPlayers, maxPlayers, isUserSelectable = GetDifficultyInfo(difficultyID)` | [Blizzard docs](../api/Instance.md#getdifficultyinfo) |
| `GetDodgeChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDodgeChance()` | [Blizzard docs](../api/PlayerScript.md#getdodgechance) |
| `GetDodgeChanceFromAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDodgeChanceFromAttribute()` | [Blizzard docs](../api/PlayerScript.md#getdodgechancefromattribute) |
| `GetDownloadedPercentage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDownloadedPercentage()` | [Blizzard docs](../api/Streaming.md#getdownloadedpercentage) |
| `GetDuelerInfo` | · | · | ✓ | ✓ | ✓ | `local guid, level = GetDuelerInfo();` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/GameDialogDefs.lua:3603`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetDuelerInfo) |
| `GetDungeonDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetDungeonDifficultyID()` | [Blizzard docs](../api/Instance.md#getdungeondifficultyid) |
| `GetDungeonForRandomSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetDungeonForRandomSlot(randomID, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetDungeonForRandomSlot) |
| `GetEclipseDirection` | · | · | ✓ | ✓ | ✓ | `direction = GetEclipseDirection()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#geteclipsedirection) |
| `GetEditBoxMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetEditBoxMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetEditBoxMetatable) · [Wowpedia notes](../../docs/wowpedia/G.md#geteditboxmetatable) |
| `GetEquipmentNameFromSpell` | ✓ | ✓ | · | · | · | `GetEquipmentNameFromSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetEquipmentNameFromSpell) |
| `GetErrorCallstackHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetErrorCallstackHeight()` | [Blizzard docs](../api/FrameScript.md#geterrorcallstackheight) |
| `geterrorhandler` | ✓ | ✓ | ✓ | ✓ | ✓ | `handler = geterrorhandler()` | [wiki](https://warcraft.wiki.gg/wiki/API_geterrorhandler) · [Wowpedia notes](../../docs/wowpedia/G.md#geterrorhandler) |
| `GetEventCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetEventCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#geteventcpuusage) |
| `GetEventTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `totalElapsedTime, numExecutedHandlers, slowestHandlerName, slowestHandlerTime = GetEventTime(eventProfileIndex)` | [Blizzard docs](../api/FrameScript.md#geteventtime) |
| `GetEvictionTimeRemaining` | ✓ | ✓ | · | · | · | `result = GetEvictionTimeRemaining()` | [Blizzard docs](../api/PlayerScript.md#getevictiontimeremaining) |
| `GetExpansionDisplayInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetExpansionDisplayInfo(expansionLevel, desiredReleaseType?)` | [Blizzard docs](../api/Expansion.md#getexpansiondisplayinfo) |
| `GetExpansionForLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetExpansionForLevel(playerLevel)` | [Blizzard docs](../api/Expansion.md#getexpansionforlevel) |
| `GetExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getexpansionlevel) |
| `GetExpansionTrialInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `isExpansionTrialAccount, expansionTrialRemainingSeconds = GetExpansionTrialInfo()` | [Blizzard docs](../api/Expansion.md#getexpansiontrialinfo) |
| `GetExpertise` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainhandExpertise, offhandExpertise, rangedExpertise = GetExpertise()` | [Blizzard docs](../api/PlayerScript.md#getexpertise) |
| `GetExpertisePercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `mainhandExpertisePercent, offhandExpertisePercent, rangedExpertisePercent = GetExpertisePercent()` | [Blizzard docs](../api/PlayerScript.md#getexpertisepercent) |
| `GetFactionInfo` | · | · | ✓ | ✓ | ✓ | `= GetFactionInfo(factionIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getfactioninfo) |
| `GetFactionInfoByID` | · | · | ✓ | ✓ | ✓ | `= GetFactionInfo(factionIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getfactioninfobyid) |
| `GetFailedPVPTalentIDs` | ✓ | ✓ | · | · | · | `GetFailedPVPTalentIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFailedPVPTalentIDs) |
| `GetFailedTalentIDs` | ✓ | ✓ | · | · | · | `GetFailedTalentIDs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFailedTalentIDs) |
| `GetFileIDFromPath` | ✓ | ✓ | ✓ | ✓ | ✓ | `fileID = GetFileIDFromPath(filePath)` | [Blizzard docs](../api/Client.md#getfileidfrompath) |
| `GetFileStreamingStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetFileStreamingStatus()` | [Blizzard docs](../api/Streaming.md#getfilestreamingstatus) |
| `GetFilteredAchievementID` | ✓ | ✓ | ✓ | ✓ | ✓ | `achievementID = GetFilteredAchievementID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFilteredAchievementID) · [Wowpedia notes](../../docs/wowpedia/G.md#getfilteredachievementid) |
| `GetFirstBagBankSlotIndex` | · | · | ✓ | ✓ | ✓ | `index = GetFirstBagBankSlotIndex()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getfirstbagbankslotindex) |
| `GetFirstTradeSkill` | · | · | ✓ | ✓ | ✓ | `skillId = GetFirstTradeSkill()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getfirsttradeskill) |
| `GetFlexRaidDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetFlexRaidDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlexRaidDungeonInfo) |
| `GetFlyoutID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetFlyoutID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutID) |
| `GetFlyoutInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, description, numSlots, isKnown = GetFlyoutInfo(flyoutID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getflyoutinfo) |
| `GetFlyoutSlotInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `flyoutSpellID, overrideSpellID, isKnown, spellName, slotSpecID = GetFlyoutSlotInfo(flyoutID, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFlyoutSlotInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getflyoutslotinfo) |
| `GetFollowerTypeIDFromSpell` | ✓ | ✓ | · | · | · | `GetFollowerTypeIDFromSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFollowerTypeIDFromSpell) |
| `GetFontInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetFontInfo(fontObject)` | [Blizzard docs](../api/Font.md#getfontinfo) |
| `GetFonts` | ✓ | ✓ | ✓ | ✓ | ✓ | `fontNames = GetFonts()` | [Blizzard docs](../api/Font.md#getfonts) |
| `GetFontStringMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetFontStringMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFontStringMetatable) · [Wowpedia notes](../../docs/wowpedia/G.md#getfontstringmetatable) |
| `GetFrameCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetFrameCPUUsage(frame, includeChildren)` | [Blizzard docs](../api/PerformanceScript.md#getframecpuusage) |
| `GetFrameMetatable` | ✓ | ✓ | ✓ | ✓ | ✓ | `metatable = GetFrameMetatable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFrameMetatable) · [Wowpedia notes](../../docs/wowpedia/G.md#getframemetatable) |
| `GetFramerate` | ✓ | ✓ | ✓ | ✓ | ✓ | `framerate = GetFramerate()` | [Blizzard docs](../api/Client.md#getframerate) |
| `GetFramesRegisteredForEvent` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = GetFramesRegisteredForEvent(event)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetFramesRegisteredForEvent) · [Wowpedia notes](../../docs/wowpedia/G.md#getframesregisteredforevent) |
| `GetFunctionCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `call_time, call_count = GetFunctionCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#getfunctioncpuusage) |
| `GetGameFamily` | · | ✓ | · | · | · | `gameFamily = GetGameFamily()` | [Blizzard docs](../api/Build.md#getgamefamily) |
| `GetGameMessageInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `errorName, soundKitID, voiceID = GetGameMessageInfo(gameErrorIndex)` | [Blizzard docs](../api/GameError.md#getgamemessageinfo) |
| `GetGameTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `hour, minute = GetGameTime()` | [Blizzard docs](../api/SystemTime.md#getgametime) |
| `GetGameType` | · | ✓ | · | · | · | `gameType = GetGameType()` | [Blizzard docs](../api/Build.md#getgametype) |
| `GetGlancingBlowChance` | ✓ | ✓ | · | · | · | `result = GetGlancingBlowChance(playerWeaponSkill?, targetDefenseSkill)` | [Blizzard docs](../api/PlayerScript.md#getglancingblowchance) |
| `GetGlancingBlowPenalty` | ✓ | ✓ | · | · | · | `result = GetGlancingBlowPenalty(playerWeaponSkill?, targetDefenseSkill)` | [Blizzard docs](../api/PlayerScript.md#getglancingblowpenalty) |
| `GetGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGlobalEnvironment) |
| `GetGlyphClearInfo` | · | · | · | · | ✓ | `name, count, icon, spellId, cost = GetGlyphClearInfo()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getglyphclearinfo) |
| `GetGlyphInfo` | · | · | · | · | ✓ | `name, glyphType, isKnown, icon, glyphId, glyphLink, spec, specMatches, excluded = GetGlyphInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getglyphinfo) |
| `GetGlyphSocketInfo` | · | · | · | · | ✓ | `enabled, glyphType, glyphSpellID, iconFile = GetGlyphSocketInfo(socketID[, talentGroup])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getglyphsocketinfo) |
| `GetGMStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGMStatus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGMStatus) |
| `GetGMTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGMTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGMTicket) |
| `GetGraphicsAPIs` | ✓ | ✓ | ✓ | ✓ | ✓ | `cvarValues = GetGraphicsAPIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGraphicsAPIs) · [Wowpedia notes](../../docs/wowpedia/G.md#getgraphicsapis) |
| `GetGraphicsCVarValueForQualityLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGraphicsCVarValueForQualityLevel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGraphicsCVarValueForQualityLevel) |
| `GetGreetingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGreetingText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGreetingText) |
| `GetGroupMemberCounts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGroupMemberCounts()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGroupMemberCounts) |
| `GetGroupPreviewTalentPointsSpent` | · | · | ✓ | ✓ | ✓ | `local unspentPoints = talentPoints - GetGroupPreviewTalentPointsSpent(TalentFrame.pet, TalentFrame.talentGroup);` | inferred from Blizzard UI (Forever `Blizzard_FrameXML/Cata/TalentFrameBase.lua:379`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetGroupPreviewTalentPointsSpent) |
| `GetGuildAchievementMemberInfo` | ✓ | ✓ | · | · | ✓ | `leftMemberName = GetGuildAchievementMemberInfo(achievementID, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementMemberInfo) |
| `GetGuildAchievementMembers` | ✓ | ✓ | · | · | ✓ | `GetGuildAchievementMembers(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementMembers) |
| `GetGuildAchievementNumMembers` | ✓ | ✓ | · | · | ✓ | `numMembers = GetGuildAchievementNumMembers(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildAchievementNumMembers) |
| `GetGuildBankBonusDepositMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankBonusDepositMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankBonusDepositMoney) |
| `GetGuildBankItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, itemCount, locked, isFiltered, quality = GetGuildBankItemInfo(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankiteminfo) |
| `GetGuildBankItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetGuildBankItemLink(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankitemlink) |
| `GetGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `retVal1 = GetGuildBankMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankMoney) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankmoney) |
| `GetGuildBankMoneyTransaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `transactionType, name, amount, years, months, days, hours = GetGuildBankMoneyTransaction(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankMoneyTransaction) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankmoneytransaction) |
| `GetGuildBankTabCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankTabCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabCost) |
| `GetGuildBankTabInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, isViewable, canDeposit, numWithdrawals, remainingWithdrawals, filtered = GetGuildBankTabInfo(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbanktabinfo) |
| `GetGuildBankTabPermissions` | ✓ | ✓ | ✓ | ✓ | ✓ | `canView, canDeposit, canEdit, stacksPerDay = GetGuildBankTabPermissions(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTabPermissions) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbanktabpermissions) |
| `GetGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildBankText(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankText) |
| `GetGuildBankTransaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `type, name, itemLink, count, tab1, tab2, year, month, day, hour = GetGuildBankTransaction(tab, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankTransaction) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbanktransaction) |
| `GetGuildBankWithdrawGoldLimit` | ✓ | ✓ | ✓ | ✓ | ✓ | `dailyWithdrawLimit = GetGuildBankWithdrawGoldLimit()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankWithdrawGoldLimit) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankwithdrawgoldlimit) |
| `GetGuildBankWithdrawMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `withdrawLimit = GetGuildBankWithdrawMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildBankWithdrawMoney) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildbankwithdrawmoney) |
| `GetGuildCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildCategoryList) |
| `GetGuildChallengeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildChallengeInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildChallengeInfo) |
| `GetGuildCharterCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildCharterCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildCharterCost) |
| `GetGuildEventInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildEventInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildEventInfo) |
| `GetGuildFactionGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildFactionGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildFactionGroup) |
| `GetGuildFactionInfo` | · | · | ✓ | ✓ | ✓ | `guildName, description, standingID, barMin, barMax, barValue = GetGuildFactionInfo()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getguildfactioninfo) |
| `GetGuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `guildName, guildRankName, guildRankIndex, realm = GetGuildInfo(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildinfo) |
| `GetGuildLogoInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildLogoInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildLogoInfo) |
| `GetGuildMemberRecipes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildMemberRecipes(name, skillLineID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildMemberRecipes) |
| `GetGuildNewsFilters` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsFilters()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsFilters) |
| `GetGuildNewsMemberName` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsMemberName(index, nameIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsMemberName) |
| `GetGuildNewsSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildNewsSort()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildNewsSort) |
| `GetGuildPerkInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildPerkInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildPerkInfo) |
| `GetGuildRecipeInfoPostQuery` | ✓ | ✓ | ✓ | ✓ | ✓ | `professionID, recipeID, numMembers = GetGuildRecipeInfoPostQuery()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRecipeInfoPostQuery) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrecipeinfopostquery) |
| `GetGuildRecipeMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, online = GetGuildRecipeMember(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRecipeMember) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrecipemember) |
| `GetGuildRenameRequired` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRenameRequired()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRenameRequired) |
| `GetGuildRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRewardInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRewardInfo) |
| `GetGuildRosterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rankName, rankIndex, level, classDisplayName, zone, publicNote, officerNote, isOnline, status, class, achievementPoints, achievementRank, isMobile, canSoR, repStanding, guid = GetGuildRosterInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrosterinfo) |
| `GetGuildRosterLargestAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetGuildRosterLargestAchievementPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterLargestAchievementPoints) |
| `GetGuildRosterLastOnline` | ✓ | ✓ | ✓ | ✓ | ✓ | `yearsOffline, monthsOffline, daysOffline, hoursOffline = GetGuildRosterLastOnline(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterLastOnline) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrosterlastonline) |
| `GetGuildRosterSelection` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetGuildRosterSelection()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterSelection) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrosterselection) |
| `GetGuildRosterShowOffline` | ✓ | ✓ | ✓ | ✓ | ✓ | `showoffline = GetGuildRosterShowOffline()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildRosterShowOffline) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildrostershowoffline) |
| `GetGuildTabardFiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `tabardBackgroundUpper, tabardBackgroundLower, tabardEmblemUpper, tabardEmblemLower, tabardBorderUpper, tabardBorderLower = GetGuildTabardFiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildTabardFiles) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildtabardfiles) |
| `GetGuildTradeSkillInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillID, isCollapsed, iconTexture, headerName, numOnline, numVisible, numPlayers, playerName, playerNameWithRealm, class, online, zone, skill, classFileName, isMobile, isAway = GetGuildTradeSkillInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetGuildTradeSkillInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getguildtradeskillinfo) |
| `GetHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetHaste()` | [Blizzard docs](../api/PlayerScript.md#gethaste) |
| `GetHealthRegen` | ✓ | ✓ | · | · | · | `healthRegen, combatHealthRegen = GetHealthRegen()` | [Blizzard docs](../api/PlayerScript.md#gethealthregen) |
| `GetHealthRegenFromSpirit` | ✓ | ✓ | · | · | · | `healthRegen, combatHealthRegen = GetHealthRegenFromSpirit()` | [Blizzard docs](../api/PlayerScript.md#gethealthregenfromspirit) |
| `GetHitModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetHitModifier()` | [Blizzard docs](../api/PlayerScript.md#gethitmodifier) |
| `GetHomePartyInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `homePlayers = GetHomePartyInfo(homePlayers)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetHomePartyInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gethomepartyinfo) |
| `GetInboxHeaderInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, hasItem, wasRead, wasReturned, textCreated, canReply, isGM = GetInboxHeaderInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxHeaderInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxheaderinfo) |
| `GetInboxInvoiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `invoiceType, itemName, playerName, bid, buyout, deposit, consignment, moneyDelay, etaHour, etaMin, count, commerceAuction = GetInboxInvoiceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxInvoiceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxinvoiceinfo) |
| `GetInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, itemID, texture, count, quality, canUse = GetInboxItem(index, itemIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxItem) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxitem) |
| `GetInboxItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetInboxItemLink(message, attachment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxitemlink) |
| `GetInboxNumItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems, totalItems = GetInboxNumItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxNumItems) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxnumitems) |
| `GetInboxText` | ✓ | ✓ | ✓ | ✓ | ✓ | `bodyText, stationaryMiddle, stationaryEdge, isTakeable, isInvoice, isConsortium = GetInboxText(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInboxText) · [Wowpedia notes](../../docs/wowpedia/G.md#getinboxtext) |
| `GetInspectArenaData` | ✓ | ✓ | ✓ | ✓ | ✓ | `rating, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon = GetInspectArenaData(bracketId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectArenaData) · [Wowpedia notes](../../docs/wowpedia/G.md#getinspectarenadata) |
| `GetInspectArenaTeamData` | · | · | ✓ | ✓ | ✓ | `teamName, teamSize, teamRating, teamPlayed, teamWins,  playerPlayed, playerRating, background.r, background.g, background.b, emblem, emblemColor.r, emblemColor.g, emblemColor.b, border, borderColor.r, borderColor.g, borderColor.b = GetInspectArenaTeamData(value.index);` | inferred from Blizzard UI (Era `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:157`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectArenaTeamData) |
| `GetInspectHonorData` | ✓ | ✓ | ✓ | ✓ | ✓ | `todayHK, todayHonor, yesterdayHK, yesterdayHonor, lifetimeHK, lifetimeRank = GetInspectHonorData()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectHonorData) · [Wowpedia notes](../../docs/wowpedia/G.md#getinspecthonordata) |
| `GetInspectPVPRankProgress` | · | · | ✓ | ✓ | ✓ | `rankProgress = GetInspectPVPRankProgress()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getinspectpvprankprogress) |
| `GetInspectSpecialization` | · | · | ✓ | ✓ | ✓ | `id = GetInspectSpecialization(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectSpecialization) · [Wowpedia notes](../../docs/wowpedia/G.md#getinspectspecialization) |
| `GetInspectTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetInspectTalent()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInspectTalent) |
| `GetInstanceBootTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetInstanceBootTimeRemaining()` | [Blizzard docs](../api/Instance.md#getinstanceboottimeremaining) |
| `GetInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, instanceType, difficultyID, difficultyName, maxPlayers, dynamicDifficulty, isDynamic, instanceID, instanceGroupSize, lfgDungeonID, hasWorldTier = GetInstanceInfo()` | [Blizzard docs](../api/Instance.md#getinstanceinfo) |
| `GetInstanceLockTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft, extending, encountersTotal, encountersCompleted = GetInstanceLockTimeRemaining()` | [Blizzard docs](../api/Instance.md#getinstancelocktimeremaining) |
| `GetInstanceLockTimeRemainingEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `encounterName, texture, isKilled, ineligible = GetInstanceLockTimeRemainingEncounter(encounterIndex)` | [Blizzard docs](../api/Instance.md#getinstancelocktimeremainingencounter) |
| `GetInventoryAlertStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `alertStatus = GetInventoryAlertStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryAlertStatus) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryalertstatus) |
| `GetInventoryItemBroken` | ✓ | ✓ | ✓ | ✓ | ✓ | `isBroken = GetInventoryItemBroken(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemBroken) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitembroken) |
| `GetInventoryItemCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `start, duration, enable = GetInventoryItemCooldown(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemCooldown) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemcooldown) |
| `GetInventoryItemCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `count = GetInventoryItemCount(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemCount) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemcount) |
| `GetInventoryItemDurability` | ✓ | ✓ | ✓ | ✓ | ✓ | `current, maximum = GetInventoryItemDurability(invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemDurability) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemdurability) |
| `GetInventoryItemEquippedUnusable` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetInventoryItemEquippedUnusable(unit, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemEquippedUnusable) |
| `GetInventoryItemGems` | · | · | ✓ | ✓ | ✓ | `gem1, gem2, ... = GetInventoryItemGems(invSlot);` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemgems) |
| `GetInventoryItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemId, unknown = GetInventoryItemID(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemID) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemid) |
| `GetInventoryItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetInventoryItemLink(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemlink) |
| `GetInventoryItemQuality` | ✓ | ✓ | ✓ | ✓ | ✓ | `quality = GetInventoryItemQuality(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemQuality) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemquality) |
| `GetInventoryItemsForSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `returnTable = GetInventoryItemsForSlot(slot, returnTable, transmogrify?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemsForSlot) |
| `GetInventoryItemTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture = GetInventoryItemTexture(unit, invSlotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventoryItemTexture) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryitemtexture) |
| `GetInventorySlotInfo` | · | · | ✓ | ✓ | ✓ | `invSlotId, textureName, checkRelic = GetInventorySlotInfo(invSlotName)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInventorySlotInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getinventoryslotinfo) |
| `GetInviteConfirmationInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `confirmationType, name, guid, rolesInvalid, willConvertToRaid, level, spec, itemLevel = GetInviteConfirmationInfo(guid)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetInviteConfirmationInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getinviteconfirmationinfo) |
| `GetInviteReferralInfo` | · | · | ✓ | ✓ | ✓ | `outReferredByGuid, outReferredByName, outRelationType, outIsQuickJoin, outClubId = C_PartyInfo.GetInviteReferralInfo(inviteGUID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getinvitereferralinfo) |
| `GetItemLevelColor` | ✓ | ✓ | · | · | · | `r, g, b = GetItemLevelColor()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetItemLevelColor) |
| `GetItemStatDelta` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetItemStatDelta) |
| `GetItemStats` | · | · | ✓ | ✓ | ✓ | `stats = GetItemStats(itemLink, [statTable])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getitemstats) |
| `GetJailersTowerLevel` | ✓ | ✓ | · | · | · | `result = GetJailersTowerLevel()` | [Blizzard docs](../api/PlayerScript.md#getjailerstowerlevel) |
| `GetJournalInfoForSpellConfirmation` | ✓ | ✓ | · | · | · | `GetJournalInfoForSpellConfirmation(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetJournalInfoForSpellConfirmation) |
| `GetLanguageByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `language, languageID = GetLanguageByIndex(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLanguageByIndex) · [Wowpedia notes](../../docs/wowpedia/G.md#getlanguagebyindex) |
| `GetLatestCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestCompletedAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestCompletedAchievements) |
| `GetLatestCompletedComparisonAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLatestCompletedComparisonAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestCompletedComparisonAchievements) |
| `GetLatestThreeSenders` | ✓ | ✓ | ✓ | ✓ | ✓ | `sender1, sender2, sender3 = GetLatestThreeSenders()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLatestThreeSenders) · [Wowpedia notes](../../docs/wowpedia/G.md#getlatestthreesenders) |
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
| `GetLFGBootProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `inProgress, didVote, myVote, targetName, totalVotes, bootVotes, timeLeft, reason = GetLFGBootProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGBootProposal) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgbootproposal) |
| `GetLFGCategoryForID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCategoryForID(partySlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCategoryForID) |
| `GetLFGCompletionReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionReward()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionReward) |
| `GetLFGCompletionRewardItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionRewardItem(rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionRewardItem) |
| `GetLFGCompletionRewardItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGCompletionRewardItemLink(rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGCompletionRewardItemLink) |
| `GetLFGDeserterExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiryTime = GetLFGDeserterExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDeserterExpiration) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgdeserterexpiration) |
| `GetLFGDungeonEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `bossName, texture, isKilled, unknown4 = GetLFGDungeonEncounterInfo(dungeonID, encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonEncounterInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgdungeonencounterinfo) |
| `GetLFGDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalker, name2, minGearLevel, isScalingDungeon, lfgMapID = GetLFGDungeonInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgdungeoninfo) |
| `GetLFGDungeonNumEncounters` | ✓ | ✓ | ✓ | ✓ | ✓ | `numEncounters, numCompleted = GetLFGDungeonNumEncounters(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonNumEncounters) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgdungeonnumencounters) |
| `GetLFGDungeonRewardCapBarInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `currencyID, dungeonID, quantity, limit, overallQuantity, overallLimit, periodPurseQuantity, periodPurseLimit, purseQuantity, purseLimit = GetLFGDungeonRewardCapBarInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardCapBarInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgdungeonrewardcapbarinfo) |
| `GetLFGDungeonRewardCapInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardCapInfo(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardCapInfo) |
| `GetLFGDungeonRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardInfo(dungeonID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardInfo) |
| `GetLFGDungeonRewardLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewardLink(dungeonID, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewardLink) |
| `GetLFGDungeonRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonRewards(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonRewards) |
| `GetLFGDungeonShortageRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonShortageRewardInfo(dungeonID, shortageIndex, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonShortageRewardInfo) |
| `GetLFGDungeonShortageRewardLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGDungeonShortageRewardLink(dungeonID, shortageIndex, rewardIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGDungeonShortageRewardLink) |
| `GetLFGInfoServer` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInfoServer(category, lfgID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInfoServer) |
| `GetLFGInviteRoleAvailability` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInviteRoleAvailability(roleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInviteRoleAvailability) |
| `GetLFGInviteRoleRestrictions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGInviteRoleRestrictions(roleID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGInviteRoleRestrictions) |
| `GetLFGProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `proposalExists, id, typeID, subtypeID, name, texture, role, hasResponded, totalEncounters, completedEncounters, numMembers, isLeader, isHoliday, proposalCategory = GetLFGProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposal) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgproposal) |
| `GetLFGProposalEncounter` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGProposalEncounter(encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposalEncounter) |
| `GetLFGProposalMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGProposalMember(memberIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGProposalMember) |
| `GetLFGQueuedList` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGQueuedList(category, table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGQueuedList) |
| `GetLFGQueueStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasData, leaderNeeds, tankNeeds, healerNeeds, dpsNeeds, totalTanks, totalHealers, totalDPS, instanceType, instanceSubType, instanceName, averageWait, tankWait, healerWait, dpsWait, myWait, queuedTime, activeID = GetLFGQueueStats(category, activeID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGQueueStats) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgqueuestats) |
| `GetLFGRandomCooldownExpiration` | ✓ | ✓ | ✓ | ✓ | ✓ | `expiryTime = GetLFGRandomCooldownExpiration()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRandomCooldownExpiration) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgrandomcooldownexpiration) |
| `GetLFGRandomDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficultyID, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalker, name2, minGearLevel, isScalingDungeon = GetLFGRandomDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRandomDungeonInfo) |
| `GetLFGReadyCheckUpdate` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGReadyCheckUpdate()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGReadyCheckUpdate) |
| `GetLFGReadyCheckUpdateBattlegroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGReadyCheckUpdateBattlegroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGReadyCheckUpdateBattlegroundInfo) |
| `GetLFGRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLeader, isTank, isHealer, isDPS = GetLFGRoles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoles) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgroles) |
| `GetLFGRoleShortageRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `eligible, forTank, forHealer, forDamage, itemCount, money, xp = GetLFGRoleShortageRewards(dungeonID, shortageSeverity)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleShortageRewards) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgroleshortagerewards) |
| `GetLFGRoleUpdate` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGRoleUpdate()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdate) |
| `GetLFGRoleUpdateBattlegroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `queueName = GetLFGRoleUpdateBattlegroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateBattlegroundInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgroleupdatebattlegroundinfo) |
| `GetLFGRoleUpdateMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGRoleUpdateMember(memberIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateMember) |
| `GetLFGRoleUpdateSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `dungeonID, dungeonType, dungeonSubType = GetLFGRoleUpdateSlot(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGRoleUpdateSlot) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfgroleupdateslot) |
| `GetLFGSuspendedPlayers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLFGSuspendedPlayers(category)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFGSuspendedPlayers) |
| `GetLFRChoiceOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `raidList = GetLFRChoiceOrder(LFRRaidList)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLFRChoiceOrder) · [Wowpedia notes](../../docs/wowpedia/G.md#getlfrchoiceorder) |
| `GetLifesteal` | ✓ | ✓ | · | · | · | `result = GetLifesteal()` | [Blizzard docs](../api/PlayerScript.md#getlifesteal) |
| `GetLocale` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetLocale()` | [Blizzard docs](../api/Locale.md#getlocale) |
| `GetLocalGameTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `hour, minute = GetLocalGameTime()` | [Blizzard docs](../api/SystemTime.md#getlocalgametime) |
| `GetLooseMacroIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLooseMacroIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLooseMacroIcons) |
| `GetLooseMacroItemIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetLooseMacroItemIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLooseMacroItemIcons) |
| `GetLootInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `info = GetLootInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootinfo) |
| `GetLootRollItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, name, count, quality, bindOnPickUp, canNeed, canGreed, canDisenchant, reasonNeed, reasonGreed, reasonDisenchant, deSkillRequired, canTransmog = GetLootRollItemInfo(rollID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootrolliteminfo) |
| `GetLootRollItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetLootRollItemLink(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootrollitemlink) |
| `GetLootRollTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetLootRollTimeLeft(rollID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootRollTimeLeft) |
| `GetLootSlotInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `lootIcon, lootName, lootQuantity, currencyID, lootQuality, locked, isQuestItem, questID, isActive, isCoin = GetLootSlotInfo(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootslotinfo) |
| `GetLootSlotLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetLootSlotLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootslotlink) |
| `GetLootSlotType` | ✓ | ✓ | ✓ | ✓ | ✓ | `slotType = GetLootSlotType(slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSlotType) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootslottype) |
| `GetLootSourceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `guid, quantity = GetLootSourceInfo(lootSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootSourceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootsourceinfo) |
| `GetLootSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `specializationID = GetLootSpecialization()` | [Blizzard docs](../api/PlayerScript.md#getlootspecialization) |
| `GetLootThreshold` | ✓ | ✓ | ✓ | ✓ | ✓ | `threshold = GetLootThreshold()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetLootThreshold) · [Wowpedia notes](../../docs/wowpedia/G.md#getlootthreshold) |
| `GetMacroBody` | ✓ | ✓ | ✓ | ✓ | ✓ | `body = GetMacroBody(macro)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroBody) · [Wowpedia notes](../../docs/wowpedia/G.md#getmacrobody) |
| `GetMacroIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMacroIcons(table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroIcons) |
| `GetMacroIndexByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `macroSlot = GetMacroIndexByName(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroIndexByName) · [Wowpedia notes](../../docs/wowpedia/G.md#getmacroindexbyname) |
| `GetMacroInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, body = GetMacroInfo(macro)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getmacroinfo) |
| `GetMacroItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemLink = GetMacroItem(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroItem) |
| `GetMacroItemIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMacroItemIcons(table)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroItemIcons) |
| `GetMacroSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `id = GetMacroSpell(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMacroSpell) · [Wowpedia notes](../../docs/wowpedia/G.md#getmacrospell) |
| `GetMajorTalentTreeBonuses` | · | · | ✓ | ✓ | ✓ | `bonuses =  {GetMajorTalentTreeBonuses(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:790`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMajorTalentTreeBonuses) |
| `GetManaRegen` | ✓ | ✓ | ✓ | ✓ | ✓ | `baseManaRegen, castingManaRegen = GetManaRegen()` | [Blizzard docs](../api/PlayerScript.md#getmanaregen) |
| `GetManaRegenFromSpirit` | ✓ | ✓ | · | · | · | `powerRegen, combatPowerRegen = GetManaRegenFromSpirit()` | [Blizzard docs](../api/PlayerScript.md#getmanaregenfromspirit) |
| `GetMasterLootCandidate` | ✓ | ✓ | ✓ | ✓ | ✓ | `candidate = GetMasterLootCandidate(slot, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMasterLootCandidate) · [Wowpedia notes](../../docs/wowpedia/G.md#getmasterlootcandidate) |
| `GetMastery` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetMastery()` | [Blizzard docs](../api/PlayerScript.md#getmastery) |
| `GetMasteryEffect` | ✓ | ✓ | ✓ | ✓ | ✓ | `masteryEffect, bonusCoefficient = GetMasteryEffect()` | [Blizzard docs](../api/PlayerScript.md#getmasteryeffect) |
| `GetMaxBattlefieldID` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxBattlefieldID = GetMaxBattlefieldID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxBattlefieldID) · [Wowpedia notes](../../docs/wowpedia/G.md#getmaxbattlefieldid) |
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
| `GetMaxTalentTier` | ✓ | ✓ | · | · | · | `tiers = GetMaxTalentTier()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMaxTalentTier) · [Wowpedia notes](../../docs/wowpedia/G.md#getmaxtalenttier) |
| `GetMeleeHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetMeleeHaste()` | [Blizzard docs](../api/PlayerScript.md#getmeleehaste) |
| `GetMeleeHitChanceTakenModifier` | · | ✓ | · | · | · | `result = GetMeleeHitChanceTakenModifier()` | [Blizzard docs](../api/PlayerScript.md#getmeleehitchancetakenmodifier) |
| `GetMerchantFilter` | ✓ | ✓ | · | · | · | `GetMerchantFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantFilter) |
| `GetMerchantItemCostInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemCount = GetMerchantItemCostInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemCostInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantitemcostinfo) |
| `GetMerchantItemCostItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemTexture, itemValue, itemLink, currencyName = GetMerchantItemCostItem(index, itemIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemCostItem) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantitemcostitem) |
| `GetMerchantItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemID = GetMerchantItemID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemID) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantitemid) |
| `GetMerchantItemInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, price, quantity, numAvailable, isPurchasable, isUsable, extendedCost = GetMerchantItemInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantiteminfo) |
| `GetMerchantItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetMerchantItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantitemlink) |
| `GetMerchantItemMaxStack` | ✓ | ✓ | ✓ | ✓ | ✓ | `maxStack = GetMerchantItemMaxStack(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantItemMaxStack) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantitemmaxstack) |
| `GetMerchantNumItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems = GetMerchantNumItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMerchantNumItems) · [Wowpedia notes](../../docs/wowpedia/G.md#getmerchantnumitems) |
| `GetMinimapZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetMinimapZoneText()` | [Blizzard docs](../api/ZoneScript.md#getminimapzonetext) |
| `GetMinimumExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `expansionLevel = GetMinimumExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getminimumexpansionlevel) |
| `GetMinorTalentTreeBonuses` | · | · | ✓ | ✓ | ✓ | `bonuses = {GetMinorTalentTreeBonuses(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:810`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetMinorTalentTreeBonuses) |
| `GetMinRenderScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetMinRenderScale()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMinRenderScale) |
| `GetMirrorTimerInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, startValue, maxValue, scale, paused, label, spellID = GetMirrorTimerInfo(timerIndex)` | [Blizzard docs](../api/MirrorTimer.md#getmirrortimerinfo) |
| `GetMirrorTimerProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | `progress = GetMirrorTimerProgress(timerName)` | [Blizzard docs](../api/MirrorTimer.md#getmirrortimerprogress) |
| `GetModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `key = GetModifiedClick(action)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetModifiedClick) · [Wowpedia notes](../../docs/wowpedia/G.md#getmodifiedclick) |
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
| `GetMultiCastTotemSpells` | ✓ | ✓ | ✓ | ✓ | ✓ | `totem1, totem2, totem3, totem4, totem5, totem6, totem7 = GetMultiCastTotemSpells(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetMultiCastTotemSpells) · [Wowpedia notes](../../docs/wowpedia/G.md#getmulticasttotemspells) |
| `GetNativeRealmID` | ✓ | ✓ | ✓ | ✓ | ✓ | `nativeRealmID = GetNativeRealmID()` | [Blizzard docs](../api/ConnectionScript.md#getnativerealmid) |
| `GetNegativeCorruptionEffectInfo` | ✓ | ✓ | · | · | · | `corruptionEffects = GetNegativeCorruptionEffectInfo()` | [Blizzard docs](../api/Unit.md#getnegativecorruptioneffectinfo) |
| `GetNetIpTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `ipTypes = GetNetIpTypes()` | [Blizzard docs](../api/ConnectionScript.md#getnetiptypes) |
| `GetNetStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `in, out, latencyList = GetNetStats()` | [Blizzard docs](../api/ConnectionScript.md#getnetstats) |
| `GetNextAchievement` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextID, completed = GetNextAchievement(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextAchievement) · [Wowpedia notes](../../docs/wowpedia/G.md#getnextachievement) |
| `GetNextAvailableRaidTargetMarkerIndex` | ✓ | ✓ | · | · | · | `nextAvailableRaidTargetMarkerIndex = GetNextAvailableRaidTargetMarkerIndex(startIndex, reverseSearch, wrapSearch, treatDeadNonFriendlyAsAvailable)` | [Blizzard docs](../api/RaidMarkers.md#getnextavailableraidtargetmarkerindex) |
| `GetNextCompleatedTutorial` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNextCompleatedTutorial(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextCompleatedTutorial) |
| `GetNextPendingInviteConfirmation` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNextPendingInviteConfirmation()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNextPendingInviteConfirmation) |
| `GetNextPetTalentLevel` | · | · | ✓ | ✓ | ✓ | `local nextPetTalentLevel = GetNextPetTalentLevel();` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:1249`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNextPetTalentLevel) |
| `GetNextStableSlotCost` | · | · | ✓ | ✓ | ✓ | `nextSlotCost = GetNextStableSlotCost()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnextstableslotcost) |
| `GetNextTalentLevel` | · | · | ✓ | ✓ | ✓ | `nextLevel = GetNextTalentLevel([level]);` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnexttalentlevel) |
| `GetNormalizedRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetNormalizedRealmName()` | [Blizzard docs](../api/PlayerScript.md#getnormalizedrealmname) |
| `GetNumActiveQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `numActiveQuests = GetNumActiveQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumActiveQuests) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumactivequests) |
| `GetNumArchaeologyRaces` | ✓ | ✓ | · | · | ✓ | `numRaces = GetNumArchaeologyRaces()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArchaeologyRaces) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumarchaeologyraces) |
| `GetNumArenaOpponents` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumArenaOpponents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaOpponents) |
| `GetNumArenaOpponentSpecs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumArenaOpponentSpecs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaOpponentSpecs) |
| `GetNumArenaTeamMembers` | · | · | ✓ | ✓ | ✓ | `local numMembers = GetNumArenaTeamMembers(id, 1);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:406`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArenaTeamMembers) |
| `GetNumArtifactsByRace` | ✓ | ✓ | · | · | ✓ | `numProjects = GetNumArtifactsByRace(raceIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumArtifactsByRace) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumartifactsbyrace) |
| `GetNumAuctionItems` | · | · | ✓ | ✓ | ✓ | `batch,count = GetNumAuctionItems(list)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumauctionitems) |
| `GetNumAutoQuestPopUps` | ✓ | ✓ | ✓ | ✓ | ✓ | `numPopups = GetNumAutoQuestPopUps()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumAutoQuestPopUps) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumautoquestpopups) |
| `GetNumAvailableQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `nbrAvailableQuests = GetNumAvailableQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumAvailableQuests) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumavailablequests) |
| `GetNumBankSlots` | · | · | ✓ | ✓ | ✓ | `numSlots, full = GetNumBankSlots()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbankslots) |
| `GetNumBattlefieldFlagPositions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumBattlefieldFlagPositions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldFlagPositions) |
| `GetNumBattlefields` | · | · | ✓ | ✓ | ✓ | `numBattlefields = GetNumBattlefields()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbattlefields) |
| `GetNumBattlefieldScores` | ✓ | ✓ | ✓ | ✓ | ✓ | `numBattlefieldScores = GetNumBattlefieldScores()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldScores) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbattlefieldscores) |
| `GetNumBattlefieldStats` | · | · | ✓ | ✓ | ✓ | `local numStats = GetNumBattlefieldStats()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbattlefieldstats) |
| `GetNumBattlefieldVehicles` | ✓ | ✓ | · | · | · | `GetNumBattlefieldVehicles(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlefieldVehicles) |
| `GetNumBattlegroundTypes` | ✓ | ✓ | · | · | ✓ | `numBattlegrounds = GetNumBattlegroundTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBattlegroundTypes) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbattlegroundtypes) |
| `GetNumBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `numKeyBindings = GetNumBindings()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBindings) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbindings) |
| `GetNumBuybackItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numItems = GetNumBuybackItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumBuybackItems) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumbuybackitems) |
| `GetNumChannelMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumChannelMembers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumChannelMembers) |
| `GetNumClasses` | ✓ | ✓ | ✓ | ✓ | ✓ | `numClasses = GetNumClasses()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumClasses) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumclasses) |
| `GetNumCompanions` | ✓ | ✓ | ✓ | ✓ | ✓ | `count = GetNumCompanions(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumCompanions) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumcompanions) |
| `GetNumComparisonCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed = GetNumComparisonCompletedAchievements(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumComparisonCompletedAchievements) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumcomparisoncompletedachievements) |
| `GetNumCompletedAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `total, completed = GetNumCompletedAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumCompletedAchievements) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumcompletedachievements) |
| `GetNumCrafts` | · | · | ✓ | ✓ | ✓ | `numberOfCrafts = GetNumCrafts()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumcrafts) |
| `GetNumDeclensionSets` | ✓ | ✓ | ✓ | ✓ | ✓ | `numDeclensionSets = GetNumDeclensionSets(name, gender?, namePartType?)` | [Blizzard docs](../api/Localization.md#getnumdeclensionsets) |
| `GetNumDisplayChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `channelCount = GetNumDisplayChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumDisplayChannels) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumdisplaychannels) |
| `GetNumDungeonForRandomSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumDungeonForRandomSlot(randomID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumDungeonForRandomSlot) |
| `GetNumExpansions` | ✓ | ✓ | ✓ | ✓ | ✓ | `numExpansions = GetNumExpansions()` | [Blizzard docs](../api/Expansion.md#getnumexpansions) |
| `GetNumFactions` | · | · | ✓ | ✓ | ✓ | `numFactions = GetNumFactions()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumfactions) |
| `GetNumFilteredAchievements` | ✓ | ✓ | ✓ | ✓ | ✓ | `numFiltered = GetNumFilteredAchievements()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFilteredAchievements) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumfilteredachievements) |
| `GetNumFlexRaidDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numInstances = GetNumFlexRaidDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFlexRaidDungeons) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumflexraiddungeons) |
| `GetNumFlyouts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumFlyouts()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumFlyouts) |
| `GetNumGlyphs` | · | · | · | · | ✓ | `numGlyphs = GetNumGlyphs()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumglyphs) |
| `GetNumGlyphSockets` | · | · | · | · | ✓ | `numGlyphSockets = GetNumGlyphSockets();` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumglyphsockets) |
| `GetNumGroupChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGroupChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGroupChannels) |
| `GetNumGroupMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numMembers = GetNumGroupMembers(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGroupMembers) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumgroupmembers) |
| `GetNumGuildBankMoneyTransactions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankMoneyTransactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankMoneyTransactions) |
| `GetNumGuildBankTabs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankTabs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankTabs) |
| `GetNumGuildBankTransactions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildBankTransactions(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildBankTransactions) |
| `GetNumGuildChallenges` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildChallenges()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildChallenges) |
| `GetNumGuildEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildEvents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildEvents) |
| `GetNumGuildMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTotal, numOnline = GetNumGuildMembers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildMembers) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumguildmembers) |
| `GetNumGuildNews` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildNews()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildNews) |
| `GetNumGuildPerks` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildPerks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildPerks) |
| `GetNumGuildRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildRewards) |
| `GetNumGuildTradeSkill` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumGuildTradeSkill()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumGuildTradeSkill) |
| `GetNumLanguages` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLanguages = GetNumLanguages()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumLanguages) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumlanguages) |
| `GetNumLootItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numLootItems = GetNumLootItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumLootItems) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumlootitems) |
| `GetNumMacros` | ✓ | ✓ | ✓ | ✓ | ✓ | `global, perChar = GetNumMacros()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumMacros) · [Wowpedia notes](../../docs/wowpedia/G.md#getnummacros) |
| `GetNumMembersInRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumMembersInRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumMembersInRank) |
| `GetNumModifiedClickActions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumModifiedClickActions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumModifiedClickActions) |
| `GetNumPetitionNames` | ✓ | ✓ | ✓ | ✓ | ✓ | `numNames = GetNumPetitionNames()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumPetitionNames) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumpetitionnames) |
| `GetNumPrimaryProfessions` | · | · | ✓ | ✓ | ✓ | `local profCount = GetNumPrimaryProfessions();` | inferred from Blizzard UI (Era `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:24`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumPrimaryProfessions) |
| `GetNumQuestChoices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numChoices = GetNumQuestChoices()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestChoices) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestchoices) |
| `GetNumQuestCurrencies` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumQuestCurrencies()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestCurrencies) |
| `GetNumQuestItemDrops` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumQuestItemDrops()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestItemDrops) |
| `GetNumQuestItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRequiredItems = GetNumQuestItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestItems) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestitems) |
| `GetNumQuestLeaderBoards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numObjectives = GetNumQuestLeaderBoards(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLeaderBoards) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestleaderboards) |
| `GetNumQuestLogChoices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numQuestChoices = GetNumQuestLogChoices(questID, includeCurrencies?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogChoices) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestlogchoices) |
| `GetNumQuestLogEntries` | · | · | ✓ | ✓ | ✓ | `numEntries, numQuests = GetNumQuestLogEntries()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestlogentries) |
| `GetNumQuestLogRewardCurrencies` | · | · | ✓ | ✓ | ✓ | `numQuestCurrencies = GetNumQuestLogRewardCurrencies();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:468`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewardCurrencies) |
| `GetNumQuestLogRewardFactions` | ✓ | ✓ | · | · | · | `GetNumQuestLogRewardFactions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewardFactions) |
| `GetNumQuestLogRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numQuestRewards = GetNumQuestLogRewards(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogRewards) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestlogrewards) |
| `GetNumQuestLogTasks` | ✓ | ✓ | · | · | · | `GetNumQuestLogTasks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestLogTasks) |
| `GetNumQuestRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRewards = GetNumQuestRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumQuestRewards) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestrewards) |
| `GetNumQuestWatches` | · | · | ✓ | ✓ | ✓ | `numWatches = GetNumQuestWatches()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumquestwatches) |
| `GetNumRaidProfiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRaidProfiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRaidProfiles) |
| `GetNumRandomDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRandomDungeons = GetNumRandomDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRandomDungeons) |
| `GetNumRandomScenarios` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRandomScenarios()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRandomScenarios) |
| `GetNumRewardCurrencies` | · | · | ✓ | ✓ | ✓ | `numCurrencies = GetNumRewardCurrencies()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumrewardcurrencies) |
| `GetNumRFDungeons` | ✓ | ✓ | ✓ | ✓ | ✓ | `numRFDungeons = GetNumRFDungeons()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRFDungeons) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumrfdungeons) |
| `GetNumRoutes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumRoutes(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumRoutes) |
| `GetNumSavedInstances` | ✓ | ✓ | ✓ | ✓ | ✓ | `numInstances = GetNumSavedInstances()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSavedInstances) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumsavedinstances) |
| `GetNumSavedWorldBosses` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSavedWorldBosses = GetNumSavedWorldBosses()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSavedWorldBosses) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumsavedworldbosses) |
| `GetNumScenarios` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumScenarios()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumScenarios) |
| `GetNumShapeshiftForms` | ✓ | ✓ | ✓ | ✓ | ✓ | `numForms = GetNumShapeshiftForms()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumShapeshiftForms) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumshapeshiftforms) |
| `GetNumSkillLines` | · | · | ✓ | ✓ | ✓ | `numSkills = GetNumSkillLines()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumskilllines) |
| `GetNumSpecGroups` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSpecGroups = GetNumSpecGroups(b)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSpecGroups) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumspecgroups) |
| `GetNumSpecializations` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSpecializations = GetNumSpecializations(isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSpecializations) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumspecializations) |
| `GetNumSpellTabs` | · | · | ✓ | ✓ | ✓ | `numTabs = GetNumSpellTabs()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumspelltabs) |
| `GetNumStableSlots` | · | · | ✓ | ✓ | ✓ | `numSlots = GetNumStableSlots()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumstableslots) |
| `GetNumSubgroupMembers` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSubgroupMembers = GetNumSubgroupMembers(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumSubgroupMembers) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumsubgroupmembers) |
| `GetNumTalentGroups` | · | · | ✓ | ✓ | ✓ | `num = GetNumTalentGroups([isInspect])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtalentgroups) |
| `GetNumTalentPoints` | · | · | ✓ | ✓ | ✓ | `if (PlayerTalentFrame.primaryTree or GetNumTalentPoints() == 0) then` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:608`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTalentPoints) |
| `GetNumTalents` | · | · | ✓ | ✓ | ✓ | `numTalents = GetNumTalents(tabIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtalents) |
| `GetNumTalentTabs` | · | · | ✓ | ✓ | ✓ | `numTabs = GetNumTalentTabs([isInspect])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtalenttabs) |
| `GetNumTitles` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetNumTitles()` | [Blizzard docs](../api/Title.md#getnumtitles) |
| `GetNumTotemSlots` | ✓ | ✓ | ✓ | ✓ | ✓ | `numSlots = GetNumTotemSlots()` | [Blizzard docs](../api/Totem.md#getnumtotemslots) |
| `GetNumTrackedAchievements` | · | · | ✓ | ✓ | ✓ | `numTracked = GetNumTrackedAchievements()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtrackedachievements) |
| `GetNumTradeSkills` | · | · | ✓ | ✓ | ✓ | `numSkills = GetNumTradeSkills()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtradeskills) |
| `GetNumTrainerServices` | ✓ | ✓ | ✓ | ✓ | ✓ | `numTrainerServices = GetNumTrainerServices()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTrainerServices) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumtrainerservices) |
| `GetNumTreasurePickerItems` | ✓ | ✓ | · | · | · | `GetNumTreasurePickerItems()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumTreasurePickerItems) |
| `GetNumUnspentPvpTalents` | ✓ | ✓ | · | · | · | `GetNumUnspentPvpTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumUnspentPvpTalents) |
| `GetNumUnspentTalents` | ✓ | ✓ | ✓ | ✓ | ✓ | `numUnspentTalents = GetNumUnspentTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumUnspentTalents) · [Wowpedia notes](../../docs/wowpedia/G.md#getnumunspenttalents) |
| `GetNumWarGameTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetNumWarGameTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetNumWarGameTypes) |
| `GetObjectiveText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetObjectiveText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetObjectiveText) |
| `GetOffhandHitModifier` | ✓ | ✓ | · | · | · | `result = GetOffhandHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getoffhandhitmodifier) |
| `GetOnlyShowMakeable` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowMakeable(not GetOnlyShowMakeable());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:141`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetOnlyShowMakeable) |
| `GetOnlyShowSkillUps` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowSkillUps(not GetOnlyShowSkillUps());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:136`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetOnlyShowSkillUps) |
| `GetOptOutOfLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `optedOut = GetOptOutOfLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetOptOutOfLoot) · [Wowpedia notes](../../docs/wowpedia/G.md#getoptoutofloot) |
| `GetOSLocale` | ✓ | ✓ | ✓ | ✓ | ✓ | `localeName = GetOSLocale()` | [Blizzard docs](../api/Locale.md#getoslocale) |
| `GetOverrideAPBySpellPower` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetOverrideAPBySpellPower()` | [Blizzard docs](../api/PlayerScript.md#getoverrideapbyspellpower) |
| `GetOverrideSpellPowerByAP` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetOverrideSpellPowerByAP()` | [Blizzard docs](../api/PlayerScript.md#getoverridespellpowerbyap) |
| `GetOwnerAuctionItems` | · | · | ✓ | ✓ | ✓ | `GetOwnerAuctionItems()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getownerauctionitems) |
| `GetParryChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetParryChance()` | [Blizzard docs](../api/PlayerScript.md#getparrychance) |
| `GetParryChanceFromAttribute` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetParryChanceFromAttribute()` | [Blizzard docs](../api/PlayerScript.md#getparrychancefromattribute) |
| `GetPartyAssignment` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAssigned = GetPartyAssignment(assignment, raidmember?, exactMatch?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyAssignment) · [Wowpedia notes](../../docs/wowpedia/G.md#getpartyassignment) |
| `GetPartyLFGBackfillInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPartyLFGBackfillInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyLFGBackfillInfo) |
| `GetPartyLFGID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPartyLFGID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPartyLFGID) |
| `GetPendingGlyphInfo` | · | · | · | · | ✓ | `local newGlyphName = GetPendingGlyphInfo();` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:553`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingGlyphInfo) |
| `GetPendingGlyphName` | ✓ | ✓ | · | · | · | `GetPendingGlyphName()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingGlyphName) |
| `GetPendingInviteConfirmations` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPendingInviteConfirmations()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPendingInviteConfirmations) |
| `GetPersonalRatedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `rating, seasonBest, weeklyBest, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon, cap = GetPersonalRatedInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPersonalRatedInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getpersonalratedinfo) |
| `GetPetActionCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, enable = GetPetActionCooldown(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionCooldown) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetactioncooldown) |
| `GetPetActionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, isToken, isActive, autoCastAllowed, autoCastEnabled, spellID, checksRange, inRange = GetPetActionInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetactioninfo) |
| `GetPetActionSlotUsable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isUsable = GetPetActionSlotUsable(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionSlotUsable) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetactionslotusable) |
| `GetPetActionsUsable` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetActionsUsable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetActionsUsable) |
| `GetPetCritChance` | ✓ | ✓ | · | · | · | `meleeCrit, spellCrit = GetPetCritChance()` | [Blizzard docs](../api/PlayerScript.md#getpetcritchance) |
| `GetPetDodgeChance` | ✓ | ✓ | · | · | · | `result = GetPetDodgeChance()` | [Blizzard docs](../api/PlayerScript.md#getpetdodgechance) |
| `GetPetExperience` | ✓ | ✓ | ✓ | ✓ | ✓ | `currXP, nextXP = GetPetExperience()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetExperience) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetexperience) |
| `GetPetFoodTypes` | · | · | ✓ | ✓ | ✓ | `... = GetPetFoodTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetFoodTypes) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetfoodtypes) |
| `GetPetHappiness` | · | · | ✓ | ✓ | ✓ | `happiness, damagePercentage, loyaltyRate = GetPetHappiness()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpethappiness) |
| `GetPetHitChanceModifier` | ✓ | ✓ | · | · | · | `result = GetPetHitChanceModifier()` | [Blizzard docs](../api/PlayerScript.md#getpethitchancemodifier) |
| `GetPetIcon` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetIcon()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetIcon) |
| `GetPetitionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `petitionType, title, bodyText, maxSigs, originator, isOriginator, minSigs = GetPetitionInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getpetitioninfo) |
| `GetPetitionItemPrice` | · | · | ✓ | ✓ | ✓ | `local price = GetPetitionItemPrice(ArenaRegistrarPurchaseFrame.id);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:71`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionItemPrice) |
| `GetPetitionNameInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetitionNameInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetitionNameInfo) |
| `GetPetLoyalty` | · | · | ✓ | ✓ | ✓ | `petLoyaltyText = GetPetLoyalty()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpetloyalty) |
| `GetPetMeleeHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPetMeleeHaste()` | [Blizzard docs](../api/PlayerScript.md#getpetmeleehaste) |
| `GetPetSpellBonusDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPetSpellBonusDamage()` | [Blizzard docs](../api/PlayerScript.md#getpetspellbonusdamage) |
| `GetPetSpellHitChanceModifier` | ✓ | ✓ | · | · | · | `result = GetPetSpellHitChanceModifier()` | [Blizzard docs](../api/PlayerScript.md#getpetspellhitchancemodifier) |
| `GetPetTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPetTimeRemaining()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPetTimeRemaining) |
| `GetPetTrainingPoints` | · | · | ✓ | ✓ | ✓ | `totalPoints, spent = GetPetTrainingPoints()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpettrainingpoints) |
| `GetPhysicalScreenSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `sizeX, sizeY = GetPhysicalScreenSize()` | [Blizzard docs](../api/Screen.md#getphysicalscreensize) |
| `GetPlayerFacing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPlayerFacing()` | [Blizzard docs](../api/PlayerScript.md#getplayerfacing) |
| `GetPlayerInfoByGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `localizedClass, englishClass, localizedRace, englishRace, sex, name, realmName, level = GetPlayerInfoByGUID(guid)` | [Blizzard docs](../api/PlayerScript.md#getplayerinfobyguid) |
| `GetPlayerTradeCurrency` | ✓ | ✓ | · | · | · | `GetPlayerTradeCurrency()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPlayerTradeCurrency) |
| `GetPlayerTradeMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `tradeMoney = GetPlayerTradeMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPlayerTradeMoney) · [Wowpedia notes](../../docs/wowpedia/G.md#getplayertrademoney) |
| `GetPossessInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `texture, spellID, enabled = GetPossessInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPossessInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getpossessinfo) |
| `GetPowerRegen` | ✓ | ✓ | ✓ | ✓ | ✓ | `basePowerRegen, castingPowerRegen = GetPowerRegen()` | [Blizzard docs](../api/PlayerScript.md#getpowerregen) |
| `GetPowerRegenForPowerType` | ✓ | ✓ | ✓ | ✓ | ✓ | `basePowerRegen, castingPowerRegen = GetPowerRegenForPowerType(powerType)` | [Blizzard docs](../api/PlayerScript.md#getpowerregenforpowertype) |
| `GetPrevCompleatedTutorial` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPrevCompleatedTutorial(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPrevCompleatedTutorial) |
| `GetPreviewPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ | `PlayerTalentFrame.primaryTree = GetPreviewPrimaryTalentTree(PlayerTalentFrame.inspect, PlayerTalentFrame.pet, PlayerTalentFrame.talentGroup)` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:533`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviewPrimaryTalentTree) |
| `GetPreviewTalentPointsSpent` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviewTalentPointsSpent) |
| `GetPreviousAchievement` | ✓ | ✓ | ✓ | ✓ | ✓ | `previousAchievementID = GetPreviousAchievement(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousAchievement) · [Wowpedia notes](../../docs/wowpedia/G.md#getpreviousachievement) |
| `GetPreviousArenaSeason` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPreviousArenaSeason()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousArenaSeason) |
| `GetPreviousArenaSeasonUsesTeams` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetPreviousArenaSeasonUsesTeams) |
| `GetPrimarySpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPrimarySpecialization()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPrimarySpecialization) |
| `GetProfessionInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, icon, skillLevel, maxSkillLevel, numAbilities, spelloffset, skillLine, skillModifier, specializationIndex, specializationOffset, skillLineName = GetProfessionInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProfessionInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getprofessioninfo) |
| `GetProfessions` | ✓ | ✓ | ✓ | ✓ | ✓ | `prof1, prof2, archaeology, fishing, cooking = GetProfessions()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProfessions) · [Wowpedia notes](../../docs/wowpedia/G.md#getprofessions) |
| `GetProgressText` | ✓ | ✓ | ✓ | ✓ | ✓ | `progress = GetProgressText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetProgressText) · [Wowpedia notes](../../docs/wowpedia/G.md#getprogresstext) |
| `GetPromotionRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetPromotionRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPromotionRank) |
| `GetProtocolTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `protocolTypes = GetProtocolTypes()` | [Blizzard docs](../api/ConnectionScript.md#getprotocoltypes) |
| `GetPVPDesired` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPVPDesired()` | [Blizzard docs](../api/PlayerScript.md#getpvpdesired) |
| `GetPVPGearStatRules` | ✓ | ✓ | · | · | · | `result = GetPVPGearStatRules()` | [Blizzard docs](../api/PlayerScript.md#getpvpgearstatrules) |
| `GetPVPLastWeekStats` | · | · | ✓ | ✓ | ✓ | `hk, dk, contribution, rank = GetPVPLastWeekStats()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpvplastweekstats) |
| `GetPVPLifetimeStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `lifetimeHonorableKills, lifetimeMaxPVPRank = GetPVPLifetimeStats()` | [Blizzard docs](../api/PlayerScript.md#getpvplifetimestats) |
| `GetPvpPowerDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPvpPowerDamage()` | [Blizzard docs](../api/PlayerScript.md#getpvppowerdamage) |
| `GetPvpPowerHealing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPvpPowerHealing()` | [Blizzard docs](../api/PlayerScript.md#getpvppowerhealing) |
| `GetPVPRankInfo` | · | · | ✓ | ✓ | ✓ | `rankName, rankNumber = GetPVPRankInfo(rankID [, faction])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpvprankinfo) |
| `GetPVPRankProgress` | · | · | ✓ | ✓ | ✓ | `progress = GetPVPRankProgress()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpvprankprogress) |
| `GetPVPRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `tank, healer, dps = GetPVPRoles()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPVPRoles) · [Wowpedia notes](../../docs/wowpedia/G.md#getpvproles) |
| `GetPVPSessionStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `honorableKills, dishonorableKills = GetPVPSessionStats()` | [Blizzard docs](../api/PlayerScript.md#getpvpsessionstats) |
| `GetPvpTalentInfoByID` | ✓ | ✓ | · | · | · | `talentID, name, icon, selected, available, spellID, unlocked, row, column, known, grantedByAura = GetPvpTalentInfoByID(talentID, specGroupIndex?, isInspect?, inspectedUnit?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentInfoByID) · [Wowpedia notes](../../docs/wowpedia/G.md#getpvptalentinfobyid) |
| `GetPvpTalentInfoBySpecialization` | ✓ | ✓ | · | · | · | `GetPvpTalentInfoBySpecialization()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentInfoBySpecialization) |
| `GetPvpTalentLink` | ✓ | ✓ | · | · | · | `GetPvpTalentLink()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetPvpTalentLink) |
| `GetPVPThisWeekStats` | · | · | ✓ | ✓ | ✓ | `hk, contribution = GetPVPThisWeekStats()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getpvpthisweekstats) |
| `GetPVPTimer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetPVPTimer()` | [Blizzard docs](../api/PlayerScript.md#getpvptimer) |
| `GetPVPYesterdayStats` | ✓ | ✓ | ✓ | ✓ | ✓ | `honorableKills, dishonorableKills = GetPVPYesterdayStats()` | [Blizzard docs](../api/PlayerScript.md#getpvpyesterdaystats) |
| `GetQuestBackgroundMaterial` | ✓ | ✓ | ✓ | ✓ | ✓ | `material = GetQuestBackgroundMaterial()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestBackgroundMaterial) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestbackgroundmaterial) |
| `GetQuestCurrencyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestCurrencyID(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestCurrencyID) |
| `GetQuestCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, numItems, quality = GetQuestCurrencyInfo(itemType, index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestcurrencyinfo) |
| `GetQuestExpansion` | ✓ | ✓ | · | · | · | `GetQuestExpansion(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestExpansion) |
| `GetQuestFactionGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `factionGroup = GetQuestFactionGroup(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestFactionGroup) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestfactiongroup) |
| `GetQuestGreenRange` | · | · | ✓ | ✓ | ✓ | `range = GetQuestGreenRange()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestgreenrange) |
| `GetQuestID` | ✓ | ✓ | ✓ | ✓ | ✓ | `questID = GetQuestID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestID) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestid) |
| `GetQuestIndexForTimer` | · | · | ✓ | ✓ | ✓ | `questIndex = GetQuestIndexForTimer(timerId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestindexfortimer) |
| `GetQuestIndexForWatch` | · | · | ✓ | ✓ | ✓ | `questIndex = GetQuestIndexForWatch(watchIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestindexforwatch) |
| `GetQuestItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, count, quality, isUsable, itemID = GetQuestItemInfo(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestiteminfo) |
| `GetQuestItemInfoLootType` | ✓ | ✓ | · | · | · | `GetQuestItemInfoLootType(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemInfoLootType) |
| `GetQuestItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetQuestItemLink(type, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestitemlink) |
| `GetQuestLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `questLink = GetQuestLink(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlink) |
| `GetQuestLogChoiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemTexture, quantity, quality, isUsable, itemID = GetQuestLogChoiceInfo(index, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogChoiceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogchoiceinfo) |
| `GetQuestLogChoiceInfoLootType` | ✓ | ✓ | · | · | · | `GetQuestLogChoiceInfoLootType(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogChoiceInfoLootType) |
| `GetQuestLogCompletionText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogCompletionText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogCompletionText) |
| `GetQuestLogCriteriaSpell` | ✓ | ✓ | · | · | · | `GetQuestLogCriteriaSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogCriteriaSpell) |
| `GetQuestLogGroupNum` | · | · | ✓ | ✓ | ✓ | `suggestedGroup = GetQuestLogGroupNum(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestloggroupnum) |
| `GetQuestLogIndexByID` | · | · | ✓ | ✓ | ✓ | `questLogIndex = GetQuestLogIndexByID(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogindexbyid) |
| `GetQuestLogIsAutoComplete` | · | · | ✓ | ✓ | ✓ | `info = C_QuestLog.GetInfo(questLogIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogisautocomplete) |
| `GetQuestLogItemDrop` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogItemDrop(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogItemDrop) |
| `GetQuestLogItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetQuestLogItemLink(type, index, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogitemlink) |
| `GetQuestLogLeaderBoard` | ✓ | ✓ | ✓ | ✓ | ✓ | `description, objectiveType, isCompleted = GetQuestLogLeaderBoard(objIndex, questIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogLeaderBoard) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogleaderboard) |
| `GetQuestLogPortraitGiver` | · | · | ✓ | ✓ | ✓ | `local questPortrait, questPortraitText, questPortraitName, questPortraitMount, questPortraitModelSceneID = GetQuestLogPortraitGiver();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:532`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogPortraitGiver) |
| `GetQuestLogPortraitTurnIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogPortraitTurnIn()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogPortraitTurnIn) |
| `GetQuestLogPushable` | · | · | ✓ | ✓ | ✓ | `isPushable = GetQuestLogPushable()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogpushable) |
| `GetQuestLogQuestText` | ✓ | ✓ | ✓ | ✓ | ✓ | `questDescription, questObjectives = GetQuestLogQuestText(questLogIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogQuestText) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogquesttext) |
| `GetQuestLogQuestType` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogQuestType()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogQuestType) |
| `GetQuestLogRequiredMoney` | · | · | ✓ | ✓ | ✓ | `requiredMoney = C_QuestLog.GetRequiredMoney([questID])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogrequiredmoney) |
| `GetQuestLogRewardArenaPoints` | · | · | ✓ | ✓ | ✓ | `arenaPoints = GetQuestLogRewardArenaPoints();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:480`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardArenaPoints) |
| `GetQuestLogRewardArtifactXP` | ✓ | ✓ | · | · | · | `GetQuestLogRewardArtifactXP()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardArtifactXP) |
| `GetQuestLogRewardCurrencyInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, numItems, currencyId, quality = GetQuestLogRewardCurrencyInfo(index [, questId])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogrewardcurrencyinfo) |
| `GetQuestLogRewardFactionInfo` | ✓ | ✓ | · | · | · | `GetQuestLogRewardFactionInfo(questIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardFactionInfo) |
| `GetQuestLogRewardHonor` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardHonor(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardHonor) |
| `GetQuestLogRewardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemName, itemTexture, numItems, quality, isUsable, itemID, itemLevel = GetQuestLogRewardInfo(itemIndex, questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogrewardinfo) |
| `GetQuestLogRewardMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `money = GetQuestLogRewardMoney(questID?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardMoney) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogrewardmoney) |
| `GetQuestLogRewardSkillPoints` | ✓ | ✓ | · | · | · | `GetQuestLogRewardSkillPoints()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardSkillPoints) |
| `GetQuestLogRewardTalents` | · | · | ✓ | ✓ | ✓ | `talents = GetQuestLogRewardTalents();` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestInfo.lua:482`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardTalents) |
| `GetQuestLogRewardTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardTitle()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardTitle) |
| `GetQuestLogRewardXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestLogRewardXP(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogRewardXP) |
| `GetQuestLogSelectedID` | · | · | ✓ | ✓ | ✓ | `local questID = QuestInfoFrame.questLog and GetQuestLogSelectedID() or GetQuestID();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:446`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSelectedID) |
| `GetQuestLogSelection` | · | · | ✓ | ✓ | ✓ | `questSelected = GetQuestLogSelection()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogselection) |
| `GetQuestLogSpecialItemCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `start, duration, enable = GetQuestLogSpecialItemCooldown(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSpecialItemCooldown) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogspecialitemcooldown) |
| `GetQuestLogSpecialItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `link, item, charges, showItemWhenComplete = GetQuestLogSpecialItemInfo(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogSpecialItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogspecialiteminfo) |
| `GetQuestLogTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetQuestLogTimeLeft()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestLogTimeLeft) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogtimeleft) |
| `GetQuestLogTitle` | · | · | ✓ | ✓ | ✓ | `title, level, suggestedGroup, isHeader, isCollapsed, isComplete, frequency, questID, startEvent, displayQuestID, isOnMap, hasLocalPOI, isTask, isBounty, isStory, isHidden, isScaling = GetQuestLogTitle(questLogIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestlogtitle) |
| `GetQuestMoneyToGet` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestMoneyToGet()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestMoneyToGet) |
| `GetQuestObjectiveInfo` | ✓ | ✓ | · | · | · | `text, objectiveType, finished, fulfilled, required = GetQuestObjectiveInfo(questID, objectiveIndex, displayComplete)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestObjectiveInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestobjectiveinfo) |
| `GetQuestPOIBlobCount` | ✓ | ✓ | · | · | · | `GetQuestPOIBlobCount(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOIBlobCount) |
| `GetQuestPOILeaderBoard` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPOILeaderBoard(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOILeaderBoard) |
| `GetQuestPOIs` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPOIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPOIs) |
| `GetQuestPortraitGiver` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPortraitGiver()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPortraitGiver) |
| `GetQuestPortraitTurnIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestPortraitTurnIn()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestPortraitTurnIn) |
| `GetQuestProgressBarPercent` | ✓ | ✓ | · | · | · | `percent = GetQuestProgressBarPercent(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestProgressBarPercent) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestprogressbarpercent) |
| `GetQuestResetTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `nextReset = GetQuestResetTime()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestResetTime) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestresettime) |
| `GetQuestReward` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestReward(itemChoice)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestReward) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestreward) |
| `GetQuestsCompleted` | · | · | ✓ | ✓ | ✓ | `questsCompleted = GetQuestsCompleted([table])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquestscompleted) |
| `GetQuestSortIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `sortIndex = GetQuestSortIndex(questLogIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestSortIndex) · [Wowpedia notes](../../docs/wowpedia/G.md#getquestsortindex) |
| `GetQuestTagInfo` | · | · | ✓ | ✓ | ✓ | `tagID, tagName, worldQuestType, rarity, isElite, tradeskillLineIndex, displayTimeLeft = GetQuestTagInfo(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquesttaginfo) |
| `GetQuestText` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestText) |
| `GetQuestTimers` | · | · | ✓ | ✓ | ✓ | `questTimers = GetQuestTimers()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getquesttimers) |
| `GetQuestUiMapID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetQuestUiMapID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestUiMapID) |
| `GetQuestWatchIndex` | · | · | ✓ | ✓ | ✓ | `ShiftQuestWatches(GetQuestWatchIndex(questLogIndex), GetQuestWatchIndex(VISIBLE_WATCHES[indexEnd]));` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1515`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestWatchIndex) |
| `GetQuestWatchInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetQuestWatchInfo) |
| `GetRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRaidDifficultyID()` | [Blizzard docs](../api/Instance.md#getraiddifficultyid) |
| `GetRaidProfileFlattenedOptions` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileFlattenedOptions(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileFlattenedOptions) |
| `GetRaidProfileName` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileName(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileName) |
| `GetRaidProfileOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileOption(profile, optionName)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileOption) |
| `GetRaidProfileSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRaidProfileSavedPosition(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidProfileSavedPosition) |
| `GetRaidRosterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rank, subgroup, level, class, fileName, zone, online, isDead, role, isML, combatRole = GetRaidRosterInfo(raidIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRaidRosterInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getraidrosterinfo) |
| `GetRaidTargetIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRaidTargetIndex(target)` | [Blizzard docs](../api/RaidMarkers.md#getraidtargetindex) |
| `GetRandomDungeonBestChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomDungeonBestChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomDungeonBestChoice) |
| `GetRandomScenarioBestChoice` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomScenarioBestChoice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomScenarioBestChoice) |
| `GetRandomScenarioInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRandomScenarioInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRandomScenarioInfo) |
| `GetRangedAttackPowerForStat` | ✓ | ✓ | · | · | · | `result = GetRangedAttackPowerForStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getrangedattackpowerforstat) |
| `GetRangedCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetRangedCritChance()` | [Blizzard docs](../api/PlayerScript.md#getrangedcritchance) |
| `GetRangedHaste` | ✓ | ✓ | ✓ | ✓ | ✓ | `result, quiverHaste = GetRangedHaste()` | [Blizzard docs](../api/PlayerScript.md#getrangedhaste) |
| `GetRangedHitModifier` | ✓ | ✓ | · | · | · | `result = GetRangedHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getrangedhitmodifier) |
| `GetRatedBattleGroundInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRatedBattleGroundInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRatedBattleGroundInfo) |
| `GetReadyCheckStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetReadyCheckStatus(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetReadyCheckStatus) |
| `GetReadyCheckTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetReadyCheckTimeLeft()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetReadyCheckTimeLeft) |
| `GetRealmID` | ✓ | ✓ | ✓ | ✓ | ✓ | `realmID = GetRealmID()` | [Blizzard docs](../api/ConnectionScript.md#getrealmid) |
| `GetRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `realmName = GetRealmName()` | [Blizzard docs](../api/ConnectionScript.md#getrealmname) |
| `GetRealZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetRealZoneText(mapID?)` | [Blizzard docs](../api/ZoneScript.md#getrealzonetext) |
| `GetReleaseTimeRemaining` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetReleaseTimeRemaining()` | [Blizzard docs](../api/PlayerScript.md#getreleasetimeremaining) |
| `GetRepairAllCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `repairAllCost, canRepair = GetRepairAllCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRepairAllCost) · [Wowpedia notes](../../docs/wowpedia/G.md#getrepairallcost) |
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
| `GetRewardText` | ✓ | ✓ | ✓ | ✓ | ✓ | `reward = GetRewardText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardText) · [Wowpedia notes](../../docs/wowpedia/G.md#getrewardtext) |
| `GetRewardTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRewardTitle()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardTitle) |
| `GetRewardXP` | ✓ | ✓ | ✓ | ✓ | ✓ | `xp = GetRewardXP()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRewardXP) · [Wowpedia notes](../../docs/wowpedia/G.md#getrewardxp) |
| `GetRFDungeonInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalking, name2, minGearLevel, isScaling, lfgMapID = GetRFDungeonInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRFDungeonInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getrfdungeoninfo) |
| `GetRuneCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, isRuneReady = GetRuneCooldown(runeIndex)` | [Blizzard docs](../api/PlayerScript.md#getrunecooldown) |
| `GetRuneCount` | ✓ | ✓ | · | · | · | `result = GetRuneCount(runeIndex)` | [Blizzard docs](../api/PlayerScript.md#getrunecount) |
| `GetRuneType` | · | · | ✓ | ✓ | ✓ | `runeType = GetRuneType(id)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getrunetype) |
| `GetRunningMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRunningMacro()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRunningMacro) |
| `GetRunningMacroButton` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetRunningMacroButton()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetRunningMacroButton) |
| `GetSavedInstanceChatLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `instanceChatLink = GetSavedInstanceChatLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceChatLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getsavedinstancechatlink) |
| `GetSavedInstanceEncounterInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `bossName, fileDataID, isKilled, unknown4 = GetSavedInstanceEncounterInfo(instanceIndex, encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceEncounterInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getsavedinstanceencounterinfo) |
| `GetSavedInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, lockoutId, reset, difficultyId, locked, extended, instanceIDMostSig, isRaid, maxPlayers, difficultyName, numEncounters, encounterProgress, extendDisabled, instanceId = GetSavedInstanceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedInstanceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getsavedinstanceinfo) |
| `GetSavedWorldBossInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, worldBossID, reset = GetSavedWorldBossInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSavedWorldBossInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getsavedworldbossinfo) |
| `GetScenariosChoiceOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | `allScenarios = GetScenariosChoiceOrder(allScenarios?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetScenariosChoiceOrder) · [Wowpedia notes](../../docs/wowpedia/G.md#getscenarioschoiceorder) |
| `GetScreenDPIScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `scale = GetScreenDPIScale()` | [Blizzard docs](../api/Screen.md#getscreendpiscale) |
| `GetScreenHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `height = GetScreenHeight()` | [Blizzard docs](../api/Screen.md#getscreenheight) |
| `GetScreenWidth` | ✓ | ✓ | ✓ | ✓ | ✓ | `width = GetScreenWidth()` | [Blizzard docs](../api/Screen.md#getscreenwidth) |
| `GetScriptBucketThrottleLimits` | ✓ | ✓ | · | · | · | `limits = GetScriptBucketThrottleLimits()` | [Blizzard docs](../api/FrameScript.md#getscriptbucketthrottlelimits) |
| `GetScriptCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetScriptCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#getscriptcpuusage) |
| `GetSecondsUntilParentalControlsKick` | ✓ | ✓ | ✓ | ✓ | ✓ | `remaining = GetSecondsUntilParentalControlsKick()` | [Blizzard docs](../api/ParentalControls.md#getsecondsuntilparentalcontrolskick) |
| `GetSelectedArtifactInfo` | ✓ | ✓ | · | · | ✓ | `artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, spellID = GetSelectedArtifactInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedArtifactInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getselectedartifactinfo) |
| `GetSelectedAuctionItem` | · | · | ✓ | ✓ | ✓ | `local selected = GetSelectedAuctionItem(selectedType);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:2111`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedAuctionItem) |
| `GetSelectedDisplayChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSelectedDisplayChannel()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedDisplayChannel) |
| `GetSelectedFaction` | · | · | ✓ | ✓ | ✓ | `if ( factionIndex == GetSelectedFaction() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:95`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedFaction) |
| `GetSelectedGlyphSpellIndex` | · | · | · | · | ✓ | `local selectedIndex = GetSelectedGlyphSpellIndex();` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:252`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedGlyphSpellIndex) |
| `GetSelectedSkill` | · | · | ✓ | ✓ | ✓ | `skillIndex = GetSelectedSkill()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getselectedskill) |
| `GetSelectedStablePet` | · | · | ✓ | ✓ | ✓ | `selectedPet = GetSelectedStablePet()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getselectedstablepet) |
| `GetSelectedWarGameType` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSelectedWarGameType()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSelectedWarGameType) |
| `GetSendMailCOD` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetSendMailCOD()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailCOD) · [Wowpedia notes](../../docs/wowpedia/G.md#getsendmailcod) |
| `GetSendMailItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, itemID, texture, count, quality = GetSendMailItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailItem) · [Wowpedia notes](../../docs/wowpedia/G.md#getsendmailitem) |
| `GetSendMailItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetSendMailItemLink(attachment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#getsendmailitemlink) |
| `GetSendMailMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSendMailMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailMoney) |
| `GetSendMailPrice` | ✓ | ✓ | ✓ | ✓ | ✓ | `sendPrice = GetSendMailPrice()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSendMailPrice) · [Wowpedia notes](../../docs/wowpedia/G.md#getsendmailprice) |
| `GetServerExpansionLevel` | ✓ | ✓ | ✓ | ✓ | ✓ | `serverExpansionLevel = GetServerExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getserverexpansionlevel) |
| `GetServerTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetServerTime()` | [Blizzard docs](../api/SystemTime.md#getservertime) |
| `GetSessionTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetSessionTime()` | [Blizzard docs](../api/SystemTime.md#getsessiontime) |
| `GetShapeshiftForm` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetShapeshiftForm(flag?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftForm) · [Wowpedia notes](../../docs/wowpedia/G.md#getshapeshiftform) |
| `GetShapeshiftFormCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `startTime, duration, isActive = GetShapeshiftFormCooldown(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormCooldown) · [Wowpedia notes](../../docs/wowpedia/G.md#getshapeshiftformcooldown) |
| `GetShapeshiftFormID` | ✓ | ✓ | ✓ | ✓ | ✓ | `index = GetShapeshiftFormID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormID) · [Wowpedia notes](../../docs/wowpedia/G.md#getshapeshiftformid) |
| `GetShapeshiftFormInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `icon, active, castable, spellID = GetShapeshiftFormInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetShapeshiftFormInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getshapeshiftforminfo) |
| `GetSheathState` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSheathState()` | [Blizzard docs](../api/PlayerScript.md#getsheathstate) |
| `GetShieldBlock` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetShieldBlock()` | [Blizzard docs](../api/PlayerScript.md#getshieldblock) |
| `GetSkillLineInfo` | · | · | ✓ | ✓ | ✓ | `skillDescription = GetSkillLineInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getskilllineinfo) |
| `GetSoundEntryCount` | ✓ | ✓ | ✓ | ✓ | ✓ | `entryCount = GetSoundEntryCount(soundKit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSoundEntryCount) · [Wowpedia notes](../../docs/wowpedia/G.md#getsoundentrycount) |
| `GetSourceLocation` | ✓ | ✓ | ✓ | ✓ | ✓ | `location = GetSourceLocation()` | [Blizzard docs](../api/FrameScript.md#getsourcelocation) |
| `GetSpecializationInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, classFile, className = GetSpecializationInfoByID(specID, gender?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationInfoByID) · [Wowpedia notes](../../docs/wowpedia/G.md#getspecializationinfobyid) |
| `GetSpecializationInfoForClassID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForClassID(classID, index, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationinfoforclassid) |
| `GetSpecializationInfoForSpecID` | ✓ | ✓ | ✓ | ✓ | ✓ | `id, name, description, icon, role, recommended, allowedForBoost, masterySpell1, masterySpell2 = GetSpecializationInfoForSpecID(specID, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationinfoforspecid) |
| `GetSpecializationNameForSpecID` | ✓ | ✓ | ✓ | ✓ | ✓ | `name = GetSpecializationNameForSpecID(specID, gender?)` | [Blizzard docs](../api/SpecializationShared.md#getspecializationnameforspecid) |
| `GetSpecializationRole` | ✓ | ✓ | ✓ | ✓ | ✓ | `roleToken = GetSpecializationRole(specIndex, isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRole) · [Wowpedia notes](../../docs/wowpedia/G.md#getspecializationrole) |
| `GetSpecializationRoleByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `roleToken = GetSpecializationRoleByID(specID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleByID) · [Wowpedia notes](../../docs/wowpedia/G.md#getspecializationrolebyid) |
| `GetSpecializationRoleEnum` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecializationRoleEnum()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleEnum) |
| `GetSpecializationRoleEnumByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecializationRoleEnumByID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationRoleEnumByID) |
| `GetSpecializationSpells` | ✓ | ✓ | ✓ | ✓ | ✓ | `spellID, level, ... = GetSpecializationSpells(specIndex, isInspect?, isPet?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecializationSpells) · [Wowpedia notes](../../docs/wowpedia/G.md#getspecializationspells) |
| `GetSpecializationSystem` | ✓ | ✓ | ✓ | ✓ | · | `system = GetSpecializationSystem()` | [Blizzard docs](../api/SpecializationShared.md#getspecializationsystem) |
| `GetSpecsForSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpecsForSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpecsForSpell) |
| `GetSpeed` | ✓ | ✓ | · | · | · | `result = GetSpeed()` | [Blizzard docs](../api/PlayerScript.md#getspeed) |
| `GetSpellAutocast` | · | · | ✓ | ✓ | ✓ | `autocastable, autostate = GetSpellAutocast("spellName" or spellId, bookType)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellautocast) |
| `GetSpellAvailableLevel` | · | · | ✓ | ✓ | ✓ | `local level = GetSpellAvailableLevel(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:377`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellAvailableLevel) |
| `GetSpellBaseCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | `cooldownMS, gcdMS = GetSpellBaseCooldown(spellid)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellBaseCooldown) · [Wowpedia notes](../../docs/wowpedia/G.md#getspellbasecooldown) |
| `GetSpellBonusDamage` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellBonusDamage(school)` | [Blizzard docs](../api/PlayerScript.md#getspellbonusdamage) |
| `GetSpellBonusHealing` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellBonusHealing()` | [Blizzard docs](../api/PlayerScript.md#getspellbonushealing) |
| `GetSpellBookItemInfo` | · | · | ✓ | ✓ | ✓ | `spellType, id = GetSpellBookItemInfo(spellName)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellbookiteminfo) |
| `GetSpellBookItemName` | · | · | ✓ | ✓ | ✓ | `spellName, spellSubName, spellID = GetSpellBookItemName(spellName)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellbookitemname) |
| `GetSpellBookItemTexture` | · | · | ✓ | ✓ | ✓ | `icon = GetSpellBookItemTexture(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellbookitemtexture) |
| `GetSpellCharges` | · | · | ✓ | ✓ | ✓ | `= GetSpellCharges(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellcharges) |
| `GetSpellConfirmationPromptsInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetSpellConfirmationPromptsInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellConfirmationPromptsInfo) |
| `GetSpellCooldown` | · | · | ✓ | ✓ | ✓ | `start, duration, enabled, modRate = GetSpellCooldown(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellcooldown) |
| `GetSpellCount` | · | · | ✓ | ✓ | ✓ | `numCasts = GetSpellCount(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellcount) |
| `GetSpellCritChance` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellCritChance()` | [Blizzard docs](../api/PlayerScript.md#getspellcritchance) |
| `GetSpellCritChanceFromIntellect` | · | · | ✓ | ✓ | ✓ | `statFrame.tooltip2 = format(statFrame.tooltip2, baseInt + moreInt*MANA_PER_INTELLECT, max(0, effectiveStat-10), GetSpellCritChanceFromIntellect("player"));` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:824`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellCritChanceFromIntellect) |
| `GetSpellCritChanceFromStat` | ✓ | ✓ | · | · | · | `spellCritChance = GetSpellCritChanceFromStat(stat, value)` | [Blizzard docs](../api/PlayerScript.md#getspellcritchancefromstat) |
| `GetSpellDescription` | · | · | ✓ | ✓ | ✓ | `desc = GetSpellDescription(spellID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelldescription) |
| `GetSpellHitModifier` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellHitModifier()` | [Blizzard docs](../api/PlayerScript.md#getspellhitmodifier) |
| `GetSpellInfo` | · | · | ✓ | ✓ | ✓ | `= GetSpellInfo(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellinfo) |
| `GetSpellLevelLearned` | · | · | ✓ | ✓ | ✓ | `level = GetSpellLevelLearned(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelllevellearned) |
| `GetSpellLink` | · | · | ✓ | ✓ | ✓ | `link, spellId = GetSpellLink(spell` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelllink) |
| `GetSpellLossOfControlCooldown` | · | · | ✓ | ✓ | ✓ | `start, duration = GetSpellLossOfControlCooldown(spellSlot[, bookType] or spellName or spellID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelllossofcontrolcooldown) |
| `GetSpellPenetration` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetSpellPenetration()` | [Blizzard docs](../api/PlayerScript.md#getspellpenetration) |
| `GetSpellPowerCost` | · | · | ✓ | ✓ | ✓ | `costs = GetSpellPowerCost(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspellpowercost) |
| `GetSpellRank` | · | · | ✓ | ✓ | ✓ | `local rank = GetSpellRank(recipeID);` | inferred from Blizzard UI (Era `Blizzard_FrameXML/Classic/AlertFrameSystems.lua:921`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellRank) |
| `GetSpellsForCharacterUpgradeTier` | ✓ | ✓ | · | · | · | `GetSpellsForCharacterUpgradeTier(tierIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellsForCharacterUpgradeTier) |
| `GetSpellSubtext` | · | · | ✓ | ✓ | ✓ | `GetSpellSubtext(spellID) = C_Spell.GetSpellSubtext(spellIdentifier);` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:104`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellSubtext) |
| `GetSpellTabInfo` | · | · | ✓ | ✓ | ✓ | `name, texture, offset, numSlots, isGuild, offspecID = GetSpellTabInfo(tabIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelltabinfo) |
| `GetSpellTexture` | · | · | ✓ | ✓ | ✓ | `icon = GetSpellTexture(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getspelltexture) |
| `GetSpellTradeSkillLink` | · | · | ✓ | ✓ | ✓ | `local tradeSkillLink, tradeSkillSpellID = GetSpellTradeSkillLink(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SpellBookFrame.lua:254`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetSpellTradeSkillLink) |
| `GetStablePetFoodTypes` | · | · | ✓ | ✓ | ✓ | `local PetFoodList = { GetStablePetFoodTypes(index) }` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getstablepetfoodtypes) |
| `GetStablePetInfo` | · | · | ✓ | ✓ | ✓ | `petIcon, petName, petLevel, petType, petTalents = GetStablePetInfo(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getstablepetinfo) |
| `GetStatistic` | ✓ | ✓ | ✓ | ✓ | ✓ | `value, skip, id = GetStatistic(category, index?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetStatistic) · [Wowpedia notes](../../docs/wowpedia/G.md#getstatistic) |
| `GetStatisticsCategoryList` | ✓ | ✓ | ✓ | ✓ | ✓ | `categories = GetStatisticsCategoryList()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetStatisticsCategoryList) · [Wowpedia notes](../../docs/wowpedia/G.md#getstatisticscategorylist) |
| `GetStringFromModifiers` | ✓ | ✓ | ✓ | ✓ | ✓ | `modifierString = GetStringFromModifiers(modifiers)` | [Blizzard docs](../api/Input.md#getstringfrommodifiers) |
| `GetSturdiness` | ✓ | ✓ | · | · | · | `result = GetSturdiness()` | [Blizzard docs](../api/PlayerScript.md#getsturdiness) |
| `GetSubZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetSubZoneText()` | [Blizzard docs](../api/ZoneScript.md#getsubzonetext) |
| `GetSuggestedGroupNum` | · | · | ✓ | ✓ | ✓ | `suggestedGroupSize = C_QuestLog.GetSuggestedGroupSize(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getsuggestedgroupnum) |
| `GetSuggestedGroupSize` | ✓ | ✓ | · | · | · | `GetSuggestedGroupSize()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetSuggestedGroupSize) |
| `GetSuperTrackedQuestID` | · | · | ✓ | ✓ | ✓ | `questID = C_SuperTrack.GetSuperTrackedQuestID()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getsupertrackedquestid) |
| `GetTabardCreationCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTabardCreationCost()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTabardCreationCost) |
| `GetTabardInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTabardInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTabardInfo) |
| `GetTalentClearInfo` | · | · | ✓ | ✓ | ✓ | `name, count, icon, spellId, cost = GetTalentClearInfo()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettalentclearinfo) |
| `GetTalentGroupRole` | · | · | ✓ | ✓ | ✓ | `role = GetTalentGroupRole(groupIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettalentgrouprole) |
| `GetTalentInfoByID` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTalentInfoByID(talentID, specGroupIndex, isInspect, inspectUnit)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentInfoByID) · [Wowpedia notes](../../docs/wowpedia/G.md#gettalentinfobyid) |
| `GetTalentInfoBySpecialization` | ✓ | ✓ | · | · | · | `GetTalentInfoBySpecialization(specIndex, tier, column)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentInfoBySpecialization) · [Wowpedia notes](../../docs/wowpedia/G.md#gettalentinfobyspecialization) |
| `GetTalentLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTalentLink(talentID, isInspect, specGroup, inspectID, classID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentLink) |
| `GetTalentPrereqs` | · | · | ✓ | ✓ | ✓ | `tier, column, isLearnable = GetTalentPrereqs(tabIndex, talentIndex [, isInspect, isPet, talentGroup)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettalentprereqs) |
| `GetTalentTierInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `tierAvailable, selectedTalent, tierUnlockLevel = GetTalentTierInfo(tier, specGroupIndex, isInspect?, inspectUnit?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentTierInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gettalenttierinfo) |
| `GetTalentTreeEarlySpells` | · | · | ✓ | ✓ | ✓ | `bonuses = {GetTalentTreeEarlySpells(self.talentTree, self.inspect, self.pet)};` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:820`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTalentTreeEarlySpells) |
| `GetTalentTreeRoles` | · | · | ✓ | ✓ | ✓ | `tabRole1, tabRole2 = GetTalentTreeRoles(talentTreeId, [isInspect[, isPet]])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettalenttreeroles) |
| `GetTargetTradeCurrency` | ✓ | ✓ | · | · | · | `GetTargetTradeCurrency()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTargetTradeCurrency) |
| `GetTargetTradeMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `amount = GetTargetTradeMoney()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTargetTradeMoney) · [Wowpedia notes](../../docs/wowpedia/G.md#gettargettrademoney) |
| `GetTaskInfo` | ✓ | ✓ | · | · | · | `isInArea, isOnMap, numObjectives = GetTaskInfo(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaskInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gettaskinfo) |
| `GetTaskPOIs` | ✓ | ✓ | · | · | · | `GetTaskPOIs()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaskPOIs) |
| `GetTasksTable` | ✓ | ✓ | · | · | · | `GetTasksTable()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTasksTable) |
| `GetTaxiBenchmarkMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetTaxiBenchmarkMode()` | [Blizzard docs](../api/PlayerScript.md#gettaxibenchmarkmode) |
| `GetTaxiMapID` | ✓ | ✓ | ✓ | ✓ | ✓ | `taxiMapID = GetTaxiMapID()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTaxiMapID) · [Wowpedia notes](../../docs/wowpedia/G.md#gettaximapid) |
| `GetText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetText(token, gender, ordinal)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetText) · [Wowpedia notes](../../docs/wowpedia/G.md#gettext) |
| `GetTextureMetatable` | ✓ | ✓ | · | · | · | `local TextureMetatable = CopyTable(GetTextureMetatable().__index);` | inferred from Blizzard UI (Forever `Blizzard_UnitFrame/Shared/UnitFrameUtil.lua:129`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTextureMetatable) |
| `GetThreatStatusColor` | ✓ | ✓ | ✓ | ✓ | ✓ | `colorR, colorG, colorB = GetThreatStatusColor(gameErrorIndex)` | [Blizzard docs](../api/Threat.md#getthreatstatuscolor) |
| `GetTickTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTickTime()` | [Blizzard docs](../api/SystemTime.md#getticktime) |
| `GetTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTime()` | [Blizzard docs](../api/SystemTime.md#gettime) |
| `GetTimePreciseSec` | ✓ | ✓ | ✓ | ✓ | ✓ | `time = GetTimePreciseSec()` | [Blizzard docs](../api/Os.md#gettimeprecisesec) |
| `GetTitleName` | ✓ | ✓ | ✓ | ✓ | ✓ | `titleString, playerTitle = GetTitleName(titleMaskID)` | [Blizzard docs](../api/Title.md#gettitlename) |
| `GetTitleText` | ✓ | ✓ | ✓ | ✓ | ✓ | `title = GetTitleText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTitleText) · [Wowpedia notes](../../docs/wowpedia/G.md#gettitletext) |
| `GetTotalAchievementPoints` | ✓ | ✓ | ✓ | ✓ | ✓ | `points = GetTotalAchievementPoints(guild?)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTotalAchievementPoints) · [Wowpedia notes](../../docs/wowpedia/G.md#gettotalachievementpoints) |
| `GetTotemCannotDismiss` | ✓ | ✓ | ✓ | ✓ | ✓ | `cannotDismiss = GetTotemCannotDismiss(slot)` | [Blizzard docs](../api/Totem.md#gettotemcannotdismiss) |
| `GetTotemDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | `duration = GetTotemDuration(slot)` | [Blizzard docs](../api/Totem.md#gettotemduration) |
| `GetTotemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `haveTotem, totemName, startTime, duration, icon, modRate, spellID = GetTotemInfo(slot)` | [Blizzard docs](../api/Totem.md#gettoteminfo) |
| `GetTotemTimeLeft` | ✓ | ✓ | ✓ | ✓ | ✓ | `timeLeft = GetTotemTimeLeft(slot)` | [Blizzard docs](../api/Totem.md#gettotemtimeleft) |
| `GetTrackedAchievements` | · | · | ✓ | ✓ | ✓ | `id1, id2, ..., idn = GetTrackedAchievements()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettrackedachievements) |
| `GetTrackingTexture` | · | · | ✓ | ✓ | ✓ | `icon = GetTrackingTexture()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettrackingtexture) |
| `GetTradePlayerItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, numItems, quality, enchantment, canLoseTransmog = GetTradePlayerItemInfo(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradePlayerItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeplayeriteminfo) |
| `GetTradePlayerItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetTradePlayerItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradePlayerItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeplayeritemlink) |
| `GetTradeSkillCooldown` | · | · | ✓ | ✓ | ✓ | `if ( GetTradeSkillCooldown(id) ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:475`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillCooldown) |
| `GetTradeSkillDescription` | · | · | ✓ | ✓ | ✓ | `description = GetTradeSkillDescription(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskilldescription) |
| `GetTradeSkillIcon` | · | · | ✓ | ✓ | ✓ | `local icon = GetTradeSkillIcon(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:480`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillIcon) |
| `GetTradeSkillInfo` | · | · | ✓ | ✓ | ✓ | `skillName, skillType, numAvailable, isExpanded, altVerb, numSkillUps, indentLevel, showProgressBar, currentRank, maxRank, startingRank = GetTradeSkillInfo(skillIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillinfo) |
| `GetTradeSkillInvSlotFilter` | · | · | ✓ | ✓ | ✓ | `isVisible GetTradeSkillInvSlotFilter(slotIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillinvslotfilter) |
| `GetTradeSkillInvSlots` | · | · | ✓ | ✓ | ✓ | `invSlots = GetTradeSkillInvSlots()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillinvslots) |
| `GetTradeSkillItemLevelFilter` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemLevelFilter) |
| `GetTradeSkillItemLink` | · | · | ✓ | ✓ | ✓ | `link = GetTradeSkillItemLink(skillId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillitemlink) |
| `GetTradeSkillItemNameFilter` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeSkillItemNameFilter) |
| `GetTradeSkillItemStats` | · | · | ✓ | ✓ | ✓ | `itemStats = GetTradeSkillItemStats(skillId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillitemstats) |
| `GetTradeSkillLine` | · | · | ✓ | ✓ | ✓ | `tradeskillName, currentLevel, maxLevel, skillLineModifier = GetTradeSkillLine()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillline) |
| `GetTradeSkillListLink` | · | · | ✓ | ✓ | ✓ | `link = GetTradeSkillListLink()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskilllistlink) |
| `GetTradeSkillNumMade` | · | · | ✓ | ✓ | ✓ | `minMade, maxMade = GetTradeSkillNumMade(skillId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillnummade) |
| `GetTradeSkillNumReagents` | · | · | ✓ | ✓ | ✓ | `numReagents = GetTradeSkillNumReagents(tradeSkillRecipeId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillnumreagents) |
| `GetTradeSkillReagentInfo` | · | · | ✓ | ✓ | ✓ | `reagentName, reagentTexture, reagentCount, playerReagentCount = GetTradeSkillReagentInfo(tradeSkillRecipeId, reagentId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillreagentinfo) |
| `GetTradeSkillReagentItemLink` | · | · | ✓ | ✓ | ✓ | `link = GetTradeSkillReagentItemLink(skillId, reagentId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillreagentitemlink) |
| `GetTradeSkillRecipeLink` | · | · | ✓ | ✓ | ✓ | `link = GetTradeSkillRecipeLink(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillrecipelink) |
| `GetTradeskillRepeatCount` | · | · | ✓ | ✓ | ✓ | `local repeatCount = GetTradeskillRepeatCount()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillrepeatcount) |
| `GetTradeSkillSelectionIndex` | · | · | ✓ | ✓ | ✓ | `local tradeSkillIndex = GetTradeSkillSelectionIndex()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillselectionindex) |
| `GetTradeSkillSubClasses` | · | · | ✓ | ✓ | ✓ | `subClasses = GetTradeSkillSubClasses()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillsubclasses) |
| `GetTradeSkillSubClassFilter` | · | · | ✓ | ✓ | ✓ | `isVisible = GetTradeSkillSubClassFilter(filterIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskillsubclassfilter) |
| `GetTradeSkillTools` | · | · | ✓ | ✓ | ✓ | `GetTradeSkillTools(skillIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gettradeskilltools) |
| `GetTradeTargetItemInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, texture, quantity, quality, isUsable, enchant = GetTradeTargetItemInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeTargetItemInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gettradetargetiteminfo) |
| `GetTradeTargetItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `itemLink = GetTradeTargetItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTradeTargetItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#gettradetargetitemlink) |
| `GetTrainerGreetingText` | ✓ | ✓ | ✓ | ✓ | ✓ | `greetingText = GetTrainerGreetingText()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerGreetingText) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainergreetingtext) |
| `GetTrainerSelectionIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `selectionIndex = GetTrainerSelectionIndex()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerSelectionIndex) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerselectionindex) |
| `GetTrainerServiceAbilityReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `ability, hasReq = GetTrainerServiceAbilityReq(trainerIndex, reqIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceAbilityReq) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceabilityreq) |
| `GetTrainerServiceCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `serviceCost, talentCost, professionCost = GetTrainerServiceCost(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceCost) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerservicecost) |
| `GetTrainerServiceDescription` | ✓ | ✓ | ✓ | ✓ | ✓ | `serviceDescription = GetTrainerServiceDescription(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceDescription) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerservicedescription) |
| `GetTrainerServiceIcon` | ✓ | ✓ | ✓ | ✓ | ✓ | `icon = GetTrainerServiceIcon(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceIcon) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceicon) |
| `GetTrainerServiceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `name, rank, category, expanded = GetTrainerServiceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceinfo) |
| `GetTrainerServiceItemLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `link = GetTrainerServiceItemLink(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceItemLink) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceitemlink) |
| `GetTrainerServiceLevelReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `reqLevel = GetTrainerServiceLevelReq(id)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceLevelReq) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerservicelevelreq) |
| `GetTrainerServiceNumAbilityReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTrainerServiceNumAbilityReq()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceNumAbilityReq) |
| `GetTrainerServiceSkillLine` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillLine = GetTrainerServiceSkillLine(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceSkillLine) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceskillline) |
| `GetTrainerServiceSkillReq` | ✓ | ✓ | ✓ | ✓ | ✓ | `skillName, skillLevel, hasReq = GetTrainerServiceSkillReq(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceSkillReq) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerserviceskillreq) |
| `GetTrainerServiceStepIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetTrainerServiceStepIndex()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceStepIndex) |
| `GetTrainerServiceTypeFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `status = GetTrainerServiceTypeFilter(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetTrainerServiceTypeFilter) · [Wowpedia notes](../../docs/wowpedia/G.md#gettrainerservicetypefilter) |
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
| `GetUnspentTalentPoints` | · | · | ✓ | ✓ | ✓ | `talentPoints = GetUnspentTalentPoints(isInspected, isPet, talentGroup)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#getunspenttalentpoints) |
| `GetUpgradeExpansionLevel` | ✓ | ✓ | · | · | · | `upgradeExpansionLevel = GetUpgradeExpansionLevel()` | [Blizzard docs](../api/Expansion.md#getupgradeexpansionlevel) |
| `GetVehicleUIIndicator` | ✓ | ✓ | ✓ | ✓ | ✓ | `backgroundTextureID, numSeatIndicators = GetVehicleUIIndicator(vehicleIndicatorID)` | [Blizzard docs](../api/Unit.md#getvehicleuiindicator) |
| `GetVehicleUIIndicatorSeat` | ✓ | ✓ | ✓ | ✓ | ✓ | `virtualSeatIndex, xPos, yPos = GetVehicleUIIndicatorSeat(vehicleIndicatorID, indicatorSeatIndex)` | [Blizzard docs](../api/Unit.md#getvehicleuiindicatorseat) |
| `GetVersatilityBonus` | ✓ | ✓ | · | · | · | `result = GetVersatilityBonus(combatRating)` | [Blizzard docs](../api/PlayerScript.md#getversatilitybonus) |
| `GetVideoCaps` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetVideoCaps()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetVideoCaps) |
| `GetWarGameQueueStatus` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWarGameQueueStatus()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWarGameQueueStatus) |
| `GetWarGameTypeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWarGameTypeInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWarGameTypeInfo) |
| `GetWeaponEnchantInfo` | · | · | ✓ | ✓ | ✓ | `hasMainHandEnchant, mainHandExpiration, mainHandCharges, mainHandEnchantID, hasOffHandEnchant, offHandExpiration, offHandCharges, offHandEnchantID, hasRangedEnchant, rangedExpiration, rangedCharges, rangedEnchantID = GetWeaponEnchantInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWeaponEnchantInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#getweaponenchantinfo) |
| `GetWebTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWebTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWebTicket) · [Wowpedia notes](../../docs/wowpedia/G.md#getwebticket) |
| `GetWorldElapsedTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `description, elapsedTime, type = GetWorldElapsedTime(timerID)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldElapsedTime) · [Wowpedia notes](../../docs/wowpedia/G.md#getworldelapsedtime) |
| `GetWorldElapsedTimers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GetWorldElapsedTimers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldElapsedTimers) |
| `GetWorldMapActionButtonSpellInfo` | ✓ | ✓ | · | · | · | `GetWorldMapActionButtonSpellInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldMapActionButtonSpellInfo) |
| `GetWorldPVPQueueMapName` | · | · | ✓ | ✓ | ✓ | `dialog:SetText(WORLD_PVP_INVITED_WARMUP:format(GetWorldPVPQueueMapName(true)));` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:1610`) · [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldPVPQueueMapName) |
| `GetWorldPVPQueueStatus` | ✓ | ✓ | · | · | ✓ | `status, mapName, queueID, expireTime, averageWaitTime, queuedTime, suspended = GetWorldPVPQueueStatus(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GetWorldPVPQueueStatus) |
| `GetXPExhaustion` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = GetXPExhaustion()` | [Blizzard docs](../api/PlayerScript.md#getxpexhaustion) |
| `GetZoneText` | ✓ | ✓ | ✓ | ✓ | ✓ | `text = GetZoneText()` | [Blizzard docs](../api/ZoneScript.md#getzonetext) |
| `GiveMasterLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `GiveMasterLoot(slot, index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GiveMasterLoot) · [Wowpedia notes](../../docs/wowpedia/G.md#givemasterloot) |
| `GlyphMatchesSocket` | · | · | · | · | ✓ | `if ( GlyphMatchesSocket(self:GetID()) and self.background:IsShown() ) then` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Wrath/Blizzard_GlyphUI.lua:227`) · [wiki](https://warcraft.wiki.gg/wiki/API_GlyphMatchesSocket) |
| `GMEuropaBugsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaBugsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaBugsEnabled) |
| `GMEuropaComplaintsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaComplaintsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaComplaintsEnabled) |
| `GMEuropaSuggestionsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaSuggestionsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaSuggestionsEnabled) |
| `GMEuropaTicketsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMEuropaTicketsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMEuropaTicketsEnabled) |
| `GMItemRestorationButtonEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMItemRestorationButtonEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMItemRestorationButtonEnabled) |
| `GMQuickTicketSystemEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMQuickTicketSystemEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMQuickTicketSystemEnabled) |
| `GMQuickTicketSystemThrottled` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMQuickTicketSystemThrottled()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMQuickTicketSystemThrottled) |
| `GMReportLag` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMReportLag()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMReportLag) |
| `GMRequestPlayerInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMRequestPlayerInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMRequestPlayerInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#gmrequestplayerinfo) |
| `GMResponseResolve` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMResponseResolve()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMResponseResolve) |
| `GMSubmitBug` | · | · | ✓ | ✓ | ✓ | `success = C_UserFeedback.SubmitBug(bugInfo [, suppressNotification])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gmsubmitbug) |
| `GMSubmitSuggestion` | · | · | ✓ | ✓ | ✓ | `success = C_UserFeedback.SubmitSuggestion(suggestion)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/G.md#gmsubmitsuggestion) |
| `GMSurveyAnswer` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyAnswer()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyAnswer) |
| `GMSurveyAnswerSubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyAnswerSubmit(question, rank, comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyAnswerSubmit) |
| `GMSurveyCommentSubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyCommentSubmit(comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyCommentSubmit) |
| `GMSurveyNumAnswers` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyNumAnswers()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyNumAnswers) |
| `GMSurveyQuestion` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveyQuestion(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveyQuestion) · [Wowpedia notes](../../docs/wowpedia/G.md#gmsurveyquestion) |
| `GMSurveySubmit` | ✓ | ✓ | ✓ | ✓ | ✓ | `GMSurveySubmit()` | [wiki](https://warcraft.wiki.gg/wiki/API_GMSurveySubmit) |
| `GroupHasOfflineMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `GroupHasOfflineMember()` | [wiki](https://warcraft.wiki.gg/wiki/API_GroupHasOfflineMember) |
| `GuildControlAddRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlAddRank(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlAddRank) |
| `GuildControlDelRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlDelRank(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlDelRank) · [Wowpedia notes](../../docs/wowpedia/G.md#guildcontroldelrank) |
| `GuildControlGetAllowedShifts` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetAllowedShifts(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetAllowedShifts) |
| `GuildControlGetNumRanks` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetNumRanks()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetNumRanks) |
| `GuildControlGetRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlGetRank()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetRank) |
| `GuildControlGetRankName` | ✓ | ✓ | ✓ | ✓ | ✓ | `rankName = GuildControlGetRankName(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlGetRankName) · [Wowpedia notes](../../docs/wowpedia/G.md#guildcontrolgetrankname) |
| `GuildControlSaveRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSaveRank(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSaveRank) · [Wowpedia notes](../../docs/wowpedia/G.md#guildcontrolsaverank) |
| `GuildControlSetRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSetRank(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSetRank) · [Wowpedia notes](../../docs/wowpedia/G.md#guildcontrolsetrank) |
| `GuildControlSetRankFlag` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlSetRankFlag(index, enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlSetRankFlag) · [Wowpedia notes](../../docs/wowpedia/G.md#guildcontrolsetrankflag) |
| `GuildControlShiftRankDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlShiftRankDown(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlShiftRankDown) |
| `GuildControlShiftRankUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildControlShiftRankUp(rankOrder)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildControlShiftRankUp) |
| `GuildInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildInfo) · [Wowpedia notes](../../docs/wowpedia/G.md#guildinfo) |
| `GuildMasterAbsent` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildMasterAbsent()` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildMasterAbsent) |
| `GuildNewsSetSticky` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildNewsSetSticky(index, bool)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildNewsSetSticky) |
| `GuildNewsSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `GuildNewsSort(byDate)` | [wiki](https://warcraft.wiki.gg/wiki/API_GuildNewsSort) |
