# Global functions: Q

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `QueryAuctionItems` | · | · | ✓ | ✓ | ✓ | `QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, getAll, exactMatch, filterData)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/Q.md#queryauctionitems) |
| `QueryGuildBankLog` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankLog(tab)` | Forever client 1.60.1 (71346): `QueryGuildBankLog(tab)` · [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankLog) |
| `QueryGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankTab(tab)` | Forever client 1.60.1 (71346): `QueryGuildBankTab(tab)` · [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankTab) |
| `QueryGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankText()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankText) |
| `QueryGuildEventLog` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildEventLog()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildEventLog) |
| `QueryGuildNews` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildNews()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildNews) |
| `QueryGuildRecipes` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildRecipes()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildRecipes) |
| `QueryWorldCountdownTimer` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_QueryWorldCountdownTimer) |
| `QuestChooseRewardError` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestChooseRewardError()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestChooseRewardError) · [Wowpedia notes](../../docs/wowpedia/Q.md#questchooserewarderror) |
| `QuestFlagsPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestFlagsPVP()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestFlagsPVP) |
| `QuestGetAutoAccept` | ✓ | ✓ | · | · | · | `isAutoAccepted = QuestGetAutoAccept()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestGetAutoAccept) · [Wowpedia notes](../../docs/wowpedia/Q.md#questgetautoaccept) |
| `QuestGetAutoLaunched` | ✓ | ✓ | · | · | · | `QuestGetAutoLaunched()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestGetAutoLaunched) |
| `QuestHasPOIInfo` | ✓ | ✓ | · | · | · | `QuestHasPOIInfo(questID)` | Forever client 1.60.1 (71346): `QuestHasPOIInfo(questID)` · [wiki](https://warcraft.wiki.gg/wiki/API_QuestHasPOIInfo) |
| `QuestIsDaily` | ✓ | ✓ | ✓ | ✓ | ✓ | `isDaily = QuestIsDaily()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsDaily) · [Wowpedia notes](../../docs/wowpedia/Q.md#questisdaily) |
| `QuestIsFromAdventureMap` | ✓ | ✓ | · | · | · | `QuestIsFromAdventureMap()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsFromAdventureMap) |
| `QuestIsFromAreaTrigger` | ✓ | ✓ | · | · | · | `isFromArea = QuestIsFromAreaTrigger()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsFromAreaTrigger) |
| `QuestIsWeekly` | ✓ | ✓ | · | · | · | `isWeekly = QuestIsWeekly()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsWeekly) · [Wowpedia notes](../../docs/wowpedia/Q.md#questisweekly) |
| `QuestLogPushQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestLogPushQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogPushQuest) · [Wowpedia notes](../../docs/wowpedia/Q.md#questlogpushquest) |
| `QuestLogRewardHasTreasurePicker` | ✓ | ✓ | · | · | · | `QuestLogRewardHasTreasurePicker()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogRewardHasTreasurePicker) |
| `QuestLogShouldShowPortrait` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestLogShouldShowPortrait()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogShouldShowPortrait) |
| `QuestMapUpdateAllQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestMapUpdateAllQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestMapUpdateAllQuests) |
| `QuestPOIGetIconInfo` | · | · | ✓ | ✓ | ✓ | `completed, posX, posY, objective = QuestPOIGetIconInfo(questId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/Q.md#questpoigeticoninfo) |
| `QuestPOIGetQuestIDByIndex` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIGetQuestIDByIndex) |
| `QuestPOIGetQuestIDByVisibleIndex` | · | · | ✓ | ✓ | ✓ | `local _questID, questWatchIndex = QuestPOIGetQuestIDByVisibleIndex(questLogIndex);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestMapFrame.lua:642`) · [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIGetQuestIDByVisibleIndex) |
| `QuestPOIUpdateIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestPOIUpdateIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIUpdateIcons) |
| `Quit` | ✓ | ✓ | ✓ | ✓ | ✓ | `Quit()` | [Blizzard docs](../api/ConnectionScript.md#quit) |
