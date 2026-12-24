# Global functions: L

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `LaunchURL` | ✓ | ✓ | ✓ | ✓ | ✓ | `LaunchURL(url)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · [Blizzard docs](../api/URL.md#launchurl) |
| `LearnPreviewTalents` | · | · | ✓ | ✓ | ✓ | `LearnPreviewTalents(PlayerTalentFrame.pet);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:6`) · [wiki](https://warcraft.wiki.gg/wiki/API_LearnPreviewTalents) |
| `LearnPvpTalent` | ✓ | ✓ | · | · | · | `LearnPvpTalent(talentID, slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_LearnPvpTalent) · [Wowpedia notes](../../docs/wowpedia/L.md#learnpvptalent) |
| `LearnPvpTalents` | ✓ | ✓ | · | · | · | `LearnPvpTalents()` | Forever client 1.60.1 (71346): `LearnPvpTalents(index, talentID1, [talentID2, ...])` · [wiki](https://warcraft.wiki.gg/wiki/API_LearnPvpTalents) |
| `LearnTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = LearnTalent(talentID)` | Forever client 1.60.1 (71346): `LearnTalent(talentID)` or `LearnTalent(talentID, index)` · [wiki](https://warcraft.wiki.gg/wiki/API_LearnTalent) · [Wowpedia notes](../../docs/wowpedia/L.md#learntalent) |
| `LearnTalents` | ✓ | ✓ | ✓ | ✓ | ✓ | `LearnTalents()` | Forever client 1.60.1 (71346): `LearnTalents(talentID1 [, talentID2, ...])` · [wiki](https://warcraft.wiki.gg/wiki/API_LearnTalents) |
| `LeaveBattlefield` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveBattlefield()` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveBattlefield) · [Wowpedia notes](../../docs/wowpedia/L.md#leavebattlefield) |
| `LeaveChannelByLocalID` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveChannelByLocalID(localID)` | Forever client 1.60.1 (71346): `LeaveChannelByLocalID("localID")` · [wiki](https://warcraft.wiki.gg/wiki/API_LeaveChannelByLocalID) |
| `LeaveChannelByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveChannelByName(channelName)` | Forever client 1.60.1 (71346): `LeaveChannelByName("name")` · [wiki](https://warcraft.wiki.gg/wiki/API_LeaveChannelByName) · [Wowpedia notes](../../docs/wowpedia/L.md#leavechannelbyname) |
| `LeaveLFG` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveLFG(category)` | Forever client 1.60.1 (71346): `LeaveLFG(LE_LFG_CATEGORY)` · [wiki](https://warcraft.wiki.gg/wiki/API_LeaveLFG) |
| `LeaveParty` | · | · | ✓ | ✓ | ✓ | `LeaveParty()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/L.md#leaveparty) |
| `LeaveSingleLFG` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveSingleLFG(category, lfgID)` | Forever client 1.60.1 (71346): `LeaveSingleLFG(LE_LFG_CATEGORY, lfgID)` · [wiki](https://warcraft.wiki.gg/wiki/API_LeaveSingleLFG) |
| `LFGTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `LFGTeleport(toSafety)` | [wiki](https://warcraft.wiki.gg/wiki/API_LFGTeleport) · [Wowpedia notes](../../docs/wowpedia/L.md#lfgteleport) |
| `ListChannelByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `ListChannelByName(channel)` | [wiki](https://warcraft.wiki.gg/wiki/API_ListChannelByName) · [Wowpedia notes](../../docs/wowpedia/L.md#listchannelbyname) |
| `ListChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `ListChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_ListChannels) · [Wowpedia notes](../../docs/wowpedia/L.md#listchannels) |
| `LoadBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `LoadBindings(bindingSet)` | Forever client 1.60.1 (71346): `LoadBindings(0//1//2)` · [wiki](https://warcraft.wiki.gg/wiki/API_LoadBindings) · [Wowpedia notes](../../docs/wowpedia/L.md#loadbindings) |
| `LoadURLIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `LoadURLIndex(index, param?)` | [Blizzard docs](../api/URL.md#loadurlindex) |
| `LocalizedClassList` | ✓ | ✓ | · | · | · | `result = LocalizedClassList(isFemale)` | [Blizzard docs](../api/Localization.md#localizedclasslist) |
| `LoggingChat` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLogging = LoggingChat(newState?)` | [wiki](https://warcraft.wiki.gg/wiki/API_LoggingChat) · [Wowpedia notes](../../docs/wowpedia/L.md#loggingchat) |
| `LoggingCombat` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLogging = LoggingCombat(newState?)` | [wiki](https://warcraft.wiki.gg/wiki/API_LoggingCombat) · [Wowpedia notes](../../docs/wowpedia/L.md#loggingcombat) |
| `Logout` | ✓ | ✓ | ✓ | ✓ | ✓ | `Logout()` | [Blizzard docs](../api/ConnectionScript.md#logout) |
| `LootMoneyNotify` | ✓ | ✓ | ✓ | ✓ | ✓ | `LootMoneyNotify(money, soleLooter)` | Forever client 1.60.1 (71346): `LootMoneyNotify(money, soleLooter)` · [wiki](https://warcraft.wiki.gg/wiki/API_LootMoneyNotify) |
| `LootSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `LootSlot(slot)` | Forever client 1.60.1 (71346): `LootSlot(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_LootSlot) · [Wowpedia notes](../../docs/wowpedia/L.md#lootslot) |
| `LootSlotHasItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLootItem = LootSlotHasItem(lootSlot)` | Forever client 1.60.1 (71346): `LootSlotHasItem(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_LootSlotHasItem) · [Wowpedia notes](../../docs/wowpedia/L.md#lootslothasitem) |
