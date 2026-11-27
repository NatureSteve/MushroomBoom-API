# Global functions: R

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `RaidProfileExists` | ✓ | ✓ | ✓ | ✓ | ✓ | `RaidProfileExists(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_RaidProfileExists) |
| `RaidProfileHasUnsavedChanges` | ✓ | ✓ | ✓ | ✓ | ✓ | `RaidProfileHasUnsavedChanges()` | [wiki](https://warcraft.wiki.gg/wiki/API_RaidProfileHasUnsavedChanges) |
| `RandomRoll` | ✓ | ✓ | ✓ | ✓ | ✓ | `RandomRoll(min, max)` | [Blizzard docs](../api/PlayerScript.md#randomroll) |
| `ReagentsFromBankAllowed` | ✓ | · | · | · | · | `allowed = ReagentsFromBankAllowed()` | [Blizzard docs](../api/PlayerScript.md#reagentsfrombankallowed) |
| `RedockChatWindows` | ✓ | ✓ | ✓ | ✓ | ✓ | `RedockChatWindows()` | [wiki](https://warcraft.wiki.gg/wiki/API_RedockChatWindows) |
| `RefreshLFGList` | ✓ | ✓ | ✓ | ✓ | ✓ | `RefreshLFGList()` | [wiki](https://warcraft.wiki.gg/wiki/API_RefreshLFGList) |
| `RegionalUniqueNamesEnabled` | ✓ | · | · | · | · | `result = RegionalUniqueNamesEnabled()` | [Blizzard docs](../api/Unit.md#regionaluniquenamesenabled) |
| `RegisterEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterEventCallback(eventName, callback)` | [Blizzard docs](../api/FrameScript.md#registereventcallback) |
| `RegisterStaticConstants` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterStaticConstants(table)` | [wiki](https://warcraft.wiki.gg/wiki/API_RegisterStaticConstants) |
| `RegisterUnitEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterUnitEventCallback(eventName, callback, unit)` | [Blizzard docs](../api/FrameScript.md#registeruniteventcallback) |
| `RejectProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `RejectProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_RejectProposal) |
| `ReleaseAction` | ✓ | ✓ | · | · | · | `ReleaseAction()` | [wiki](https://warcraft.wiki.gg/wiki/API_ReleaseAction) |
| `RemoveAutoQuestPopUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveAutoQuestPopUp()` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveAutoQuestPopUp) |
| `RemoveChatWindowChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveChatWindowChannel(windowId, channelName)` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveChatWindowChannel) |
| `RemoveChatWindowMessages` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveChatWindowMessages(index, messageGroup)` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveChatWindowMessages) |
| `RemoveGlyphFromSocket` | · | · | · | · | ✓ | `RemoveGlyphFromSocket(data.id);` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:8`) · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveGlyphFromSocket) |
| `RemoveItemFromArtifact` | ✓ | ✓ | · | · | ✓ | `keystoneRemoved = RemoveItemFromArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveItemFromArtifact) |
| `RemovePvpTalent` | ✓ | ✓ | · | · | · | `RemovePvpTalent()` | [wiki](https://warcraft.wiki.gg/wiki/API_RemovePvpTalent) |
| `RemoveQuestWatch` | · | · | ✓ | ✓ | ✓ | `RemoveQuestWatch(GetQuestLogIndexByID(lowestID));` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/QuestLogFrame.lua:761`) · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveQuestWatch) |
| `RemoveRaidTargets` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveRaidTargets()` | [Blizzard docs](../api/RaidMarkers.md#removeraidtargets) |
| `RemoveTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveTalent(talentID)` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveTalent) |
| `RemoveTrackedAchievement` | · | · | ✓ | ✓ | ✓ | `RemoveTrackedAchievement(id);` | inferred from Blizzard UI (Forever `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:928`) · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveTrackedAchievement) |
| `RenamePetition` | ✓ | ✓ | ✓ | ✓ | ✓ | `RenamePetition(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_RenamePetition) |
| `RepairAllItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `RepairAllItems(guildBankRepair?)` | [wiki](https://warcraft.wiki.gg/wiki/API_RepairAllItems) |
| `ReplaceGuildMaster` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReplaceGuildMaster()` | [wiki](https://warcraft.wiki.gg/wiki/API_ReplaceGuildMaster) |
| `RepopMe` | ✓ | ✓ | ✓ | ✓ | ✓ | `RepopMe()` | [Blizzard docs](../api/PlayerScript.md#repopme) |
| `ReportBug` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportBug(description)` | [Blizzard docs](../api/Client.md#reportbug) |
| `ReportPlayerIsPVPAFK` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportPlayerIsPVPAFK(unit)` | [Blizzard docs](../api/Unit.md#reportplayerispvpafk) |
| `ReportSuggestion` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportSuggestion(description)` | [Blizzard docs](../api/Client.md#reportsuggestion) |
| `RequestBattlefieldScoreData` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestBattlefieldScoreData()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestBattlefieldScoreData) |
| `RequestBattlegroundInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestBattlegroundInstanceInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestBattlegroundInstanceInfo) |
| `RequestBottomLeftActionBar` | ✓ | ✓ | · | · | · | `RequestBottomLeftActionBar()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestBottomLeftActionBar) |
| `RequestGuildChallengeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildChallengeInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildChallengeInfo) |
| `RequestGuildPartyState` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildPartyState()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildPartyState) |
| `RequestGuildRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildRewards) |
| `RequestInspectHonorData` | · | · | ✓ | ✓ | ✓ | `RequestInspectHonorData();` | inferred from Blizzard UI (Era `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:18`) · [wiki](https://warcraft.wiki.gg/wiki/API_RequestInspectHonorData) |
| `RequestInviteFromUnit` | · | · | ✓ | ✓ | ✓ | `RequestInviteFromUnit(msg);` | inferred from Blizzard UI (Era `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:188`) · [wiki](https://warcraft.wiki.gg/wiki/API_RequestInviteFromUnit) |
| `RequestLFDPartyLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestLFDPartyLockInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestLFDPartyLockInfo) |
| `RequestLFDPlayerLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestLFDPlayerLockInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestLFDPlayerLockInfo) |
| `RequestPVPOptionsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestPVPOptionsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestPVPOptionsEnabled) |
| `RequestPVPRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestPVPRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestPVPRewards) |
| `RequestRaidInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRaidInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRaidInfo) |
| `RequestRandomBattlegroundInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRandomBattlegroundInstanceInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRandomBattlegroundInstanceInfo) |
| `RequestRatedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRatedInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRatedInfo) |
| `RequestTimePlayed` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestTimePlayed()` | [Blizzard docs](../api/PlayerScript.md#requesttimeplayed) |
| `RequeueSkirmish` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequeueSkirmish()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequeueSkirmish) |
| `ResetChatColors` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetChatColors()` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetChatColors) |
| `ResetChatWindows` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetChatWindows()` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetChatWindows) |
| `ResetCPUUsage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetCPUUsage()` | [Blizzard docs](../api/PerformanceScript.md#resetcpuusage) |
| `ResetCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetCursor()` | [Blizzard docs](../api/GameCursor.md#resetcursor) |
| `ResetGroupPreviewTalentPoints` | · | · | ✓ | ✓ | ✓ | `ResetGroupPreviewTalentPoints(PlayerTalentFrame.pet, PlayerTalentFrame.talentGroup);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:1323`) · [wiki](https://warcraft.wiki.gg/wiki/API_ResetGroupPreviewTalentPoints) |
| `ResetInstances` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetInstances()` | [Blizzard docs](../api/Instance.md#resetinstances) |
| `ResetPreviewTalentPoints` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ResetPreviewTalentPoints) |
| `ResetSetMerchantFilter` | ✓ | ✓ | · | · | · | `ResetSetMerchantFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetSetMerchantFilter) |
| `ResetTutorials` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetTutorials()` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetTutorials) |
| `ResetView` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetView(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetView) |
| `ResistancePercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResistancePercent(resistance, casterLevel)` | [Blizzard docs](../api/Unit.md#resistancepercent) |
| `RespondInstanceLock` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondInstanceLock(acceptLock)` | [Blizzard docs](../api/PlayerScript.md#respondinstancelock) |
| `RespondMailLockSendItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondMailLockSendItem(slot, keepItem)` | [wiki](https://warcraft.wiki.gg/wiki/API_RespondMailLockSendItem) |
| `RespondToInviteConfirmation` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondToInviteConfirmation(guid, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_RespondToInviteConfirmation) |
| `RestartGx` | ✓ | ✓ | ✓ | ✓ | ✓ | `RestartGx()` | [Blizzard docs](../api/Client.md#restartgx) |
| `RestoreRaidProfileFromCopy` | ✓ | ✓ | ✓ | ✓ | ✓ | `RestoreRaidProfileFromCopy()` | [wiki](https://warcraft.wiki.gg/wiki/API_RestoreRaidProfileFromCopy) |
| `ResurrectGetOfferer` | ✓ | ✓ | ✓ | ✓ | ✓ | `name = ResurrectGetOfferer()` | [Blizzard docs](../api/PlayerScript.md#resurrectgetofferer) |
| `ResurrectHasSickness` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResurrectHasSickness()` | [Blizzard docs](../api/PlayerScript.md#resurrecthassickness) |
| `ResurrectHasTimer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResurrectHasTimer()` | [Blizzard docs](../api/PlayerScript.md#resurrecthastimer) |
| `RetrieveCorpse` | ✓ | ✓ | ✓ | ✓ | ✓ | `RetrieveCorpse()` | [Blizzard docs](../api/PlayerScript.md#retrievecorpse) |
| `ReturnInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReturnInboxItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ReturnInboxItem) |
| `RollOnLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `RollOnLoot(rollID, rollType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_RollOnLoot) |
| `RunBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunBinding(command, up?)` | [wiki](https://warcraft.wiki.gg/wiki/API_RunBinding) |
| `RunMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunMacro(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_RunMacro) |
| `RunScript` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunScript(text)` | [Blizzard docs](../api/FrameScript.md#runscript) |
