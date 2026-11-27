# Global functions: Q

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `QueryAuctionItems` | · | · | ✓ | ✓ | ✓ | `QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, false, exactMatch, filterData);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:616`) · [wiki](https://warcraft.wiki.gg/wiki/API_QueryAuctionItems) |
| `QueryGuildBankLog` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankLog(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankLog) |
| `QueryGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankTab(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankTab) |
| `QueryGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildBankText()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildBankText) |
| `QueryGuildEventLog` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildEventLog()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildEventLog) |
| `QueryGuildNews` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildNews()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildNews) |
| `QueryGuildRecipes` | ✓ | ✓ | ✓ | ✓ | ✓ | `QueryGuildRecipes()` | [wiki](https://warcraft.wiki.gg/wiki/API_QueryGuildRecipes) |
| `QueryWorldCountdownTimer` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_QueryWorldCountdownTimer) |
| `QuestChooseRewardError` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestChooseRewardError()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestChooseRewardError) |
| `QuestFlagsPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestFlagsPVP()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestFlagsPVP) |
| `QuestGetAutoAccept` | ✓ | ✓ | · | · | · | `isAutoAccepted = QuestGetAutoAccept()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestGetAutoAccept) |
| `QuestGetAutoLaunched` | ✓ | ✓ | · | · | · | `QuestGetAutoLaunched()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestGetAutoLaunched) |
| `QuestHasPOIInfo` | ✓ | ✓ | · | · | · | `QuestHasPOIInfo(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestHasPOIInfo) |
| `QuestIsDaily` | ✓ | ✓ | ✓ | ✓ | ✓ | `isDaily = QuestIsDaily()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsDaily) |
| `QuestIsFromAdventureMap` | ✓ | ✓ | · | · | · | `QuestIsFromAdventureMap()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsFromAdventureMap) |
| `QuestIsFromAreaTrigger` | ✓ | ✓ | · | · | · | `isFromArea = QuestIsFromAreaTrigger()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsFromAreaTrigger) |
| `QuestIsWeekly` | ✓ | ✓ | · | · | · | `isWeekly = QuestIsWeekly()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestIsWeekly) |
| `QuestLogPushQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestLogPushQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogPushQuest) |
| `QuestLogRewardHasTreasurePicker` | ✓ | ✓ | · | · | · | `QuestLogRewardHasTreasurePicker()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogRewardHasTreasurePicker) |
| `QuestLogShouldShowPortrait` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestLogShouldShowPortrait()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestLogShouldShowPortrait) |
| `QuestMapUpdateAllQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestMapUpdateAllQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestMapUpdateAllQuests) |
| `QuestPOIGetIconInfo` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIGetIconInfo) |
| `QuestPOIGetQuestIDByIndex` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIGetQuestIDByIndex) |
| `QuestPOIGetQuestIDByVisibleIndex` | · | · | ✓ | ✓ | ✓ | `local _questID, questWatchIndex = QuestPOIGetQuestIDByVisibleIndex(questLogIndex);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/QuestMapFrame.lua:642`) · [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIGetQuestIDByVisibleIndex) |
| `QuestPOIUpdateIcons` | ✓ | ✓ | ✓ | ✓ | ✓ | `QuestPOIUpdateIcons()` | [wiki](https://warcraft.wiki.gg/wiki/API_QuestPOIUpdateIcons) |
| `Quit` | ✓ | ✓ | ✓ | ✓ | ✓ | `Quit()` | [Blizzard docs](../api/ConnectionScript.md#quit) |
