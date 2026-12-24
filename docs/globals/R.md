# Global functions: R

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `RaidProfileExists` | ✓ | ✓ | ✓ | ✓ | ✓ | `RaidProfileExists(profile)` | Forever client 1.60.1 (71346): `RaidProfileExists("profile")` · [wiki](https://warcraft.wiki.gg/wiki/API_RaidProfileExists) |
| `RaidProfileHasUnsavedChanges` | ✓ | ✓ | ✓ | ✓ | ✓ | `RaidProfileHasUnsavedChanges()` | [wiki](https://warcraft.wiki.gg/wiki/API_RaidProfileHasUnsavedChanges) |
| `RandomRoll` | ✓ | ✓ | ✓ | ✓ | ✓ | `RandomRoll(min, max)` | [Blizzard docs](../api/PlayerScript.md#randomroll) |
| `ReagentsFromBankAllowed` | ✓ | ✓ | · | · | · | `allowed = ReagentsFromBankAllowed()` | [Blizzard docs](../api/PlayerScript.md#reagentsfrombankallowed) |
| `RedockChatWindows` | ✓ | ✓ | ✓ | ✓ | ✓ | `RedockChatWindows()` | [wiki](https://warcraft.wiki.gg/wiki/API_RedockChatWindows) |
| `RefreshLFGList` | ✓ | ✓ | ✓ | ✓ | ✓ | `RefreshLFGList()` | [wiki](https://warcraft.wiki.gg/wiki/API_RefreshLFGList) |
| `RegionalUniqueNamesEnabled` | ✓ | ✓ | · | · | · | `result = RegionalUniqueNamesEnabled()` | [Blizzard docs](../api/Unit.md#regionaluniquenamesenabled) |
| `RegisterEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterEventCallback(eventName, callback)` | [Blizzard docs](../api/FrameScript.md#registereventcallback) |
| `RegisterStaticConstants` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterStaticConstants(table)` | Forever client 1.60.1 (71346): `RegisterStaticConstants(table)` · [wiki](https://warcraft.wiki.gg/wiki/API_RegisterStaticConstants) |
| `RegisterUnitEventCallback` | ✓ | ✓ | ✓ | ✓ | ✓ | `RegisterUnitEventCallback(eventName, callback, unit)` | [Blizzard docs](../api/FrameScript.md#registeruniteventcallback) |
| `RejectProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `RejectProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_RejectProposal) · [Wowpedia notes](../../docs/wowpedia/R.md#rejectproposal) |
| `ReleaseAction` | ✓ | ✓ | · | · | · | `ReleaseAction()` | Forever client 1.60.1 (71346): `ReleaseAction(slot, [, target] [, button])` · [wiki](https://warcraft.wiki.gg/wiki/API_ReleaseAction) |
| `RemoveAutoQuestPopUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveAutoQuestPopUp()` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveAutoQuestPopUp) |
| `RemoveChatWindowChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveChatWindowChannel(windowId, channelName)` | Forever client 1.60.1 (71346): `RemoveChatWindowChannel(index, "channel")` · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveChatWindowChannel) · [Wowpedia notes](../../docs/wowpedia/R.md#removechatwindowchannel) |
| `RemoveChatWindowMessages` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveChatWindowMessages(index, messageGroup)` | Forever client 1.60.1 (71346): `RemoveChatWindowMessages(index, "messageGroup")` · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveChatWindowMessages) · [Wowpedia notes](../../docs/wowpedia/R.md#removechatwindowmessages) |
| `RemoveGlyphFromSocket` | · | · | · | · | ✓ | `RemoveGlyphFromSocket(data.id);` | inferred from Blizzard UI (Forever `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:8`) · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveGlyphFromSocket) |
| `RemoveItemFromArtifact` | ✓ | ✓ | · | · | ✓ | `keystoneRemoved = RemoveItemFromArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_RemoveItemFromArtifact) · [Wowpedia notes](../../docs/wowpedia/R.md#removeitemfromartifact) |
| `RemovePvpTalent` | ✓ | ✓ | · | · | · | `RemovePvpTalent()` | Forever client 1.60.1 (71346): `RemovePvpTalent(talentID)` · [wiki](https://warcraft.wiki.gg/wiki/API_RemovePvpTalent) |
| `RemoveQuestWatch` | · | · | ✓ | ✓ | ✓ | `RemoveQuestWatch(questIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/R.md#removequestwatch) |
| `RemoveRaidTargets` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveRaidTargets()` | [Blizzard docs](../api/RaidMarkers.md#removeraidtargets) |
| `RemoveTalent` | ✓ | ✓ | ✓ | ✓ | ✓ | `RemoveTalent(talentID)` | Forever client 1.60.1 (71346): `RemoveTalent(talentID)` · [wiki](https://warcraft.wiki.gg/wiki/API_RemoveTalent) |
| `RemoveTrackedAchievement` | · | · | ✓ | ✓ | ✓ | `RemoveTrackedAchievement(achievementId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/R.md#removetrackedachievement) |
| `RenamePetition` | ✓ | ✓ | ✓ | ✓ | ✓ | `RenamePetition(name)` | Forever client 1.60.1 (71346): `RenamePetition("name")` · [wiki](https://warcraft.wiki.gg/wiki/API_RenamePetition) · [Wowpedia notes](../../docs/wowpedia/R.md#renamepetition) |
| `RepairAllItems` | ✓ | ✓ | ✓ | ✓ | ✓ | `RepairAllItems(guildBankRepair?)` | [wiki](https://warcraft.wiki.gg/wiki/API_RepairAllItems) · [Wowpedia notes](../../docs/wowpedia/R.md#repairallitems) |
| `ReplaceGuildMaster` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReplaceGuildMaster()` | [wiki](https://warcraft.wiki.gg/wiki/API_ReplaceGuildMaster) · [Wowpedia notes](../../docs/wowpedia/R.md#replaceguildmaster) |
| `RepopMe` | ✓ | ✓ | ✓ | ✓ | ✓ | `RepopMe()` | [Blizzard docs](../api/PlayerScript.md#repopme) |
| `ReportBug` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportBug(description)` | [Blizzard docs](../api/Client.md#reportbug) |
| `ReportPlayerIsPVPAFK` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportPlayerIsPVPAFK(unit)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · [Blizzard docs](../api/Unit.md#reportplayerispvpafk) |
| `ReportSuggestion` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReportSuggestion(description)` | [Blizzard docs](../api/Client.md#reportsuggestion) |
| `RequestBattlefieldScoreData` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestBattlefieldScoreData()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestBattlefieldScoreData) · [Wowpedia notes](../../docs/wowpedia/R.md#requestbattlefieldscoredata) |
| `RequestBattlegroundInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestBattlegroundInstanceInfo(index)` | Forever client 1.60.1 (71346): `RequestBattlegroundInstanceInfo(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_RequestBattlegroundInstanceInfo) · [Wowpedia notes](../../docs/wowpedia/R.md#requestbattlegroundinstanceinfo) |
| `RequestBottomLeftActionBar` | ✓ | ✓ | · | · | · | `RequestBottomLeftActionBar()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestBottomLeftActionBar) |
| `RequestGuildChallengeInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildChallengeInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildChallengeInfo) |
| `RequestGuildPartyState` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildPartyState()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildPartyState) |
| `RequestGuildRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestGuildRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestGuildRewards) |
| `RequestInspectHonorData` | · | · | ✓ | ✓ | ✓ | `RequestInspectHonorData()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/R.md#requestinspecthonordata) |
| `RequestInviteFromUnit` | · | · | ✓ | ✓ | ✓ | `RequestInviteFromUnit(targetName)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/R.md#requestinvitefromunit) |
| `RequestLFDPartyLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestLFDPartyLockInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestLFDPartyLockInfo) |
| `RequestLFDPlayerLockInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestLFDPlayerLockInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestLFDPlayerLockInfo) |
| `RequestPVPOptionsEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestPVPOptionsEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestPVPOptionsEnabled) |
| `RequestPVPRewards` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestPVPRewards()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestPVPRewards) |
| `RequestRaidInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRaidInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRaidInfo) · [Wowpedia notes](../../docs/wowpedia/R.md#requestraidinfo) |
| `RequestRandomBattlegroundInstanceInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRandomBattlegroundInstanceInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRandomBattlegroundInstanceInfo) · [Wowpedia notes](../../docs/wowpedia/R.md#requestrandombattlegroundinstanceinfo) |
| `RequestRatedInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `RequestRatedInfo()` | [wiki](https://warcraft.wiki.gg/wiki/API_RequestRatedInfo) · [Wowpedia notes](../../docs/wowpedia/R.md#requestratedinfo) |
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
| `ResetTutorials` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetTutorials()` | [wiki](https://warcraft.wiki.gg/wiki/API_ResetTutorials) · [Wowpedia notes](../../docs/wowpedia/R.md#resettutorials) |
| `ResetView` | ✓ | ✓ | ✓ | ✓ | ✓ | `ResetView(index)` | Forever client 1.60.1 (71346): `ResetView(viewModeIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_ResetView) |
| `ResistancePercent` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResistancePercent(resistance, casterLevel)` | [Blizzard docs](../api/Unit.md#resistancepercent) |
| `RespondInstanceLock` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondInstanceLock(acceptLock)` | [Blizzard docs](../api/PlayerScript.md#respondinstancelock) |
| `RespondMailLockSendItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondMailLockSendItem(slot, keepItem)` | Forever client 1.60.1 (71346): `RespondMailLockSendItem(slot, keepItem)` · [wiki](https://warcraft.wiki.gg/wiki/API_RespondMailLockSendItem) |
| `RespondToInviteConfirmation` | ✓ | ✓ | ✓ | ✓ | ✓ | `RespondToInviteConfirmation(guid, accept)` | Forever client 1.60.1 (71346): `RespondToInviteConfirmation(guid, accept)` · [wiki](https://warcraft.wiki.gg/wiki/API_RespondToInviteConfirmation) |
| `RestartGx` | ✓ | ✓ | ✓ | ✓ | ✓ | `RestartGx()` | [Blizzard docs](../api/Client.md#restartgx) |
| `RestoreRaidProfileFromCopy` | ✓ | ✓ | ✓ | ✓ | ✓ | `RestoreRaidProfileFromCopy()` | [wiki](https://warcraft.wiki.gg/wiki/API_RestoreRaidProfileFromCopy) |
| `ResurrectGetOfferer` | ✓ | ✓ | ✓ | ✓ | ✓ | `name = ResurrectGetOfferer()` | [Blizzard docs](../api/PlayerScript.md#resurrectgetofferer) |
| `ResurrectHasSickness` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResurrectHasSickness()` | [Blizzard docs](../api/PlayerScript.md#resurrecthassickness) |
| `ResurrectHasTimer` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ResurrectHasTimer()` | [Blizzard docs](../api/PlayerScript.md#resurrecthastimer) |
| `RetrieveCorpse` | ✓ | ✓ | ✓ | ✓ | ✓ | `RetrieveCorpse()` | [Blizzard docs](../api/PlayerScript.md#retrievecorpse) |
| `ReturnInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `ReturnInboxItem(index)` | Forever client 1.60.1 (71346): `ReturnInboxItem(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_ReturnInboxItem) |
| `RollOnLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `RollOnLoot(rollID, rollType?)` | Forever client 1.60.1 (71346): `RollOnLoot(id, rollType)` · [wiki](https://warcraft.wiki.gg/wiki/API_RollOnLoot) · [Wowpedia notes](../../docs/wowpedia/R.md#rollonloot) |
| `RunBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunBinding(command, up?)` | Forever client 1.60.1 (71346): `RunBinding("COMMAND")` · [wiki](https://warcraft.wiki.gg/wiki/API_RunBinding) · [Wowpedia notes](../../docs/wowpedia/R.md#runbinding) |
| `RunMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunMacro(name)` | [wiki](https://warcraft.wiki.gg/wiki/API_RunMacro) · [Wowpedia notes](../../docs/wowpedia/R.md#runmacro) |
| `RunScript` | ✓ | ✓ | ✓ | ✓ | ✓ | `RunScript(text)` | [Blizzard docs](../api/FrameScript.md#runscript) |
