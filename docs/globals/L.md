# Global functions: L

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `LaunchURL` | ✓ | ✓ | ✓ | ✓ | ✓ | `LaunchURL(url)` | [Blizzard docs](../api/URL.md#launchurl) |
| `LearnPreviewTalents` | · | · | ✓ | ✓ | ✓ | `LearnPreviewTalents(PlayerTalentFrame.pet);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:6`) · [wiki](https://warcraft.wiki.gg/wiki/API_LearnPreviewTalents) |
| `LearnPvpTalent` | ✓ | ✓ | · | · | · | `LearnPvpTalent(talentID, slotIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_LearnPvpTalent) |
| `LearnPvpTalents` | ✓ | ✓ | · | · | · | `LearnPvpTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_LearnPvpTalents) |
| `LearnTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = LearnTalent(talentID)` | [wiki](https://warcraft.wiki.gg/wiki/API_LearnTalent) |
| `LearnTalents` | ✓ | ✓ | ✓ | ✓ | ✓ | `LearnTalents()` | [wiki](https://warcraft.wiki.gg/wiki/API_LearnTalents) |
| `LeaveBattlefield` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveBattlefield()` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveBattlefield) |
| `LeaveChannelByLocalID` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveChannelByLocalID(localID)` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveChannelByLocalID) |
| `LeaveChannelByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveChannelByName(channelName)` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveChannelByName) |
| `LeaveLFG` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveLFG(category)` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveLFG) |
| `LeaveParty` | · | · | ✓ | ✓ | ✓ | `LeaveParty();` | inferred from Blizzard UI (Era `Blizzard_UIParent/Cata/UIParent.lua:1758`) · [wiki](https://warcraft.wiki.gg/wiki/API_LeaveParty) |
| `LeaveSingleLFG` | ✓ | ✓ | ✓ | ✓ | ✓ | `LeaveSingleLFG(category, lfgID)` | [wiki](https://warcraft.wiki.gg/wiki/API_LeaveSingleLFG) |
| `LFGTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `LFGTeleport(toSafety)` | [wiki](https://warcraft.wiki.gg/wiki/API_LFGTeleport) |
| `ListChannelByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `ListChannelByName(channel)` | [wiki](https://warcraft.wiki.gg/wiki/API_ListChannelByName) |
| `ListChannels` | ✓ | ✓ | ✓ | ✓ | ✓ | `ListChannels()` | [wiki](https://warcraft.wiki.gg/wiki/API_ListChannels) |
| `LoadBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `LoadBindings(bindingSet)` | [wiki](https://warcraft.wiki.gg/wiki/API_LoadBindings) |
| `LoadURLIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `LoadURLIndex(index, param?)` | [Blizzard docs](../api/URL.md#loadurlindex) |
| `LocalizedClassList` | ✓ | ✓ | · | · | · | `result = LocalizedClassList(isFemale)` | [Blizzard docs](../api/Localization.md#localizedclasslist) |
| `LoggingChat` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLogging = LoggingChat(newState?)` | [wiki](https://warcraft.wiki.gg/wiki/API_LoggingChat) |
| `LoggingCombat` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLogging = LoggingCombat(newState?)` | [wiki](https://warcraft.wiki.gg/wiki/API_LoggingCombat) |
| `Logout` | ✓ | ✓ | ✓ | ✓ | ✓ | `Logout()` | [Blizzard docs](../api/ConnectionScript.md#logout) |
| `LootMoneyNotify` | ✓ | ✓ | ✓ | ✓ | ✓ | `LootMoneyNotify(money, soleLooter)` | [wiki](https://warcraft.wiki.gg/wiki/API_LootMoneyNotify) |
| `LootSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `LootSlot(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_LootSlot) |
| `LootSlotHasItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLootItem = LootSlotHasItem(lootSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_LootSlotHasItem) |
