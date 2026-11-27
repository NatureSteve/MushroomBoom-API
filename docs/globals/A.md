# Global functions: A

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `AbandonQuest` | · | · | ✓ | ✓ | ✓ | `AbandonQuest();` | inferred from Blizzard UI (Era `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:758`) · [wiki](https://warcraft.wiki.gg/wiki/API_AbandonQuest) |
| `AbandonSkill` | · | ✓ | ✓ | ✓ | ✓ | `AbandonSkill(skillLineID)` | [wiki](https://warcraft.wiki.gg/wiki/API_AbandonSkill) |
| `AbbreviateLargeNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = AbbreviateLargeNumbers(number, options?)` | [Blizzard docs](../api/Localization.md#abbreviatelargenumbers) |
| `AbbreviateNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = AbbreviateNumbers(number, options?)` | [Blizzard docs](../api/Localization.md#abbreviatenumbers) |
| `AcceptAreaSpiritHeal` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptAreaSpiritHeal()` | [Blizzard docs](../api/PlayerScript.md#acceptareaspiritheal) |
| `AcceptArenaTeam` | · | · | ✓ | ✓ | ✓ | `AcceptArenaTeam()` | [Blizzard docs](../api/ArenaTeam.md#acceptarenateam) |
| `AcceptBattlefieldPort` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptBattlefieldPort(index, accept)` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptBattlefieldPort) |
| `AcceptDuel` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptDuel()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptDuel) |
| `AcceptGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptGroup) |
| `AcceptGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptGuild()` | [Blizzard docs](../api/PlayerScript.md#acceptguild) |
| `AcceptProposal` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptProposal()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptProposal) |
| `AcceptQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptQuest) |
| `AcceptResurrect` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptResurrect()` | [Blizzard docs](../api/PlayerScript.md#acceptresurrect) |
| `AcceptSpellConfirmationPrompt` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptSpellConfirmationPrompt(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptSpellConfirmationPrompt) |
| `AcceptTrade` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcceptTrade()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcceptTrade) |
| `AcknowledgeAutoAcceptQuest` | ✓ | ✓ | · | · | · | `AcknowledgeAutoAcceptQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_AcknowledgeAutoAcceptQuest) |
| `AcknowledgeSurvey` | ✓ | ✓ | ✓ | ✓ | ✓ | `AcknowledgeSurvey(caseIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_AcknowledgeSurvey) |
| `AddAutoQuestPopUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `AddAutoQuestPopUp(questID, type)` | [wiki](https://warcraft.wiki.gg/wiki/API_AddAutoQuestPopUp) |
| `AddChatWindowChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `AddChatWindowChannel(windowId, channelName)` | [wiki](https://warcraft.wiki.gg/wiki/API_AddChatWindowChannel) |
| `AddChatWindowMessages` | ✓ | ✓ | ✓ | ✓ | ✓ | `AddChatWindowMessages(index, messageGroup)` | [wiki](https://warcraft.wiki.gg/wiki/API_AddChatWindowMessages) |
| `addframetext` | ✓ | ✓ | ✓ | ✓ | ✓ | `addframetext(text)` | [wiki](https://warcraft.wiki.gg/wiki/API_addframetext) |
| `AddPreviewTalentPoints` | · | · | ✓ | ✓ | ✓ | `AddPreviewTalentPoints(self:GetParent().talentTree, self:GetID(), 1, PlayerTalentFrame.pet, PlayerTalentFrame.talentGroup);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:1100`) · [wiki](https://warcraft.wiki.gg/wiki/API_AddPreviewTalentPoints) |
| `AddQuestWatch` | · | · | ✓ | ✓ | ✓ | `AddQuestWatch(questIndex);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:748`) · [wiki](https://warcraft.wiki.gg/wiki/API_AddQuestWatch) |
| `AddSourceLocationExclude` | ✓ | ✓ | ✓ | ✓ | ✓ | `AddSourceLocationExclude(fileName)` | [Blizzard docs](../api/FrameScript.md#addsourcelocationexclude) |
| `AddTrackedAchievement` | · | · | ✓ | ✓ | ✓ | `AddTrackedAchievement(id);` | inferred from Blizzard UI (Forever `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:947`) · [wiki](https://warcraft.wiki.gg/wiki/API_AddTrackedAchievement) |
| `Ambiguate` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = Ambiguate(fullName, context)` | [Blizzard docs](../api/PlayerScript.md#ambiguate) |
| `AntiAliasingSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `AntiAliasingSupported()` | [wiki](https://warcraft.wiki.gg/wiki/API_AntiAliasingSupported) |
| `ArchaeologyGetIconInfo` | ✓ | ✓ | · | · | ✓ | `ArchaeologyGetIconInfo(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ArchaeologyGetIconInfo) |
| `ArchaeologyMapUpdateAll` | ✓ | ✓ | · | · | ✓ | `numSites = ArchaeologyMapUpdateAll(uiMapID)` | [wiki](https://warcraft.wiki.gg/wiki/API_ArchaeologyMapUpdateAll) |
| `ArcheologyGetVisibleBlobID` | ✓ | ✓ | · | · | ✓ | `blobID = ArcheologyGetVisibleBlobID(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ArcheologyGetVisibleBlobID) |
| `AreClassRolesSoftSuggestions` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = AreClassRolesSoftSuggestions()` | [Blizzard docs](../api/UnitRole.md#areclassrolessoftsuggestions) |
| `AreDangerousScriptsAllowed` | ✓ | ✓ | ✓ | ✓ | ✓ | `allowed = AreDangerousScriptsAllowed()` | [Blizzard docs](../api/SlashCommand.md#aredangerousscriptsallowed) |
| `AreHighResTexturesAvailable` | · | · | ✓ | ✓ | ✓ | `return AreHighResTexturesAvailable() and not C_BattleNet.AreHighResTexturesInstalled();` | inferred from Blizzard UI (Era `Blizzard_GlueXML/Classic/CharacterSelect.lua:138`) · [wiki](https://warcraft.wiki.gg/wiki/API_AreHighResTexturesAvailable) |
| `ArenaTeamDisband` | · | · | ✓ | ✓ | ✓ | `ArenaTeamDisband(index)` | [Blizzard docs](../api/ArenaTeam.md#arenateamdisband) |
| `ArenaTeamInviteByName` | · | · | ✓ | ✓ | ✓ | `ArenaTeamInviteByName(index, target)` | [Blizzard docs](../api/ArenaTeam.md#arenateaminvitebyname) |
| `ArenaTeamLeave` | · | · | ✓ | ✓ | ✓ | `ArenaTeamLeave(index)` | [Blizzard docs](../api/ArenaTeam.md#arenateamleave) |
| `ArenaTeamRoster` | · | · | ✓ | ✓ | ✓ | `ArenaTeamRoster(PVPTeamDetails.team);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:46`) · [wiki](https://warcraft.wiki.gg/wiki/API_ArenaTeamRoster) |
| `ArenaTeamSetLeaderByName` | · | · | ✓ | ✓ | ✓ | `ArenaTeamSetLeaderByName(index, target)` | [Blizzard docs](../api/ArenaTeam.md#arenateamsetleaderbyname) |
| `ArenaTeamUninviteByName` | · | · | ✓ | ✓ | ✓ | `ArenaTeamUninviteByName(index, target)` | [Blizzard docs](../api/ArenaTeam.md#arenateamuninvitebyname) |
| `AreTalentsLocked` | ✓ | ✓ | · | · | · | `AreTalentsLocked()` | [wiki](https://warcraft.wiki.gg/wiki/API_AreTalentsLocked) |
| `AscendStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `AscendStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_AscendStop) |
| `AssistUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `AssistUnit(name, exactMatch)` | [Blizzard docs](../api/TargetScript.md#assistunit) |
| `AttachGlyphToSpell` | ✓ | ✓ | · | · | · | `AttachGlyphToSpell(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_AttachGlyphToSpell) |
| `AttackTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `AttackTarget()` | [Blizzard docs](../api/TargetScript.md#attacktarget) |
| `AutoChooseCurrentGraphicsSetting` | ✓ | ✓ | ✓ | ✓ | ✓ | `AutoChooseCurrentGraphicsSetting()` | [wiki](https://warcraft.wiki.gg/wiki/API_AutoChooseCurrentGraphicsSetting) |
| `AutoEquipCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `AutoEquipCursorItem()` | [Blizzard docs](../api/PlayerScript.md#autoequipcursoritem) |
| `AutoLootMailItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `AutoLootMailItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_AutoLootMailItem) |
| `AutoStoreGuildBankItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `AutoStoreGuildBankItem(tab, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_AutoStoreGuildBankItem) |
