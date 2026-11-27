# Global functions: S

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `SaveBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveBindings(which)` | [wiki](https://warcraft.wiki.gg/wiki/API_SaveBindings) |
| `SaveRaidProfileCopy` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveRaidProfileCopy(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_SaveRaidProfileCopy) |
| `SaveView` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveView(viewIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SaveView) |
| `Screenshot` | ✓ | ✓ | ✓ | ✓ | ✓ | `Screenshot()` | [Blizzard docs](../api/Client.md#screenshot) |
| `scrub` | ✓ | ✓ | ✓ | ✓ | ✓ | `scrubbed = scrub(values)` | [Blizzard docs](../api/FrameScript.md#scrub) |
| `scrubsecretvalues` | ✓ | ✓ | ✓ | ✓ | ✓ | `scrubbed = scrubsecretvalues(values)` | [Blizzard docs](../api/FrameScript.md#scrubsecretvalues) |
| `SearchLFGGetEncounterResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGGetEncounterResults(index, encounterIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetEncounterResults) |
| `SearchLFGGetJoinedID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGGetJoinedID()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetJoinedID) |
| `SearchLFGGetNumResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `numResults, totalResults = SearchLFGGetNumResults()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetNumResults) |
| `SearchLFGGetPartyResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = SearchLFGGetPartyResults(index, partyIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetPartyResults) |
| `SearchLFGGetResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = SearchLFGGetResults(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetResults) |
| `SearchLFGJoin` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGJoin(typeID, lfgID)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGJoin) |
| `SearchLFGLeave` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGLeave()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGLeave) |
| `SearchLFGSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGSort(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGSort) |
| `secretwrap` | ✓ | ✓ | ✓ | ✓ | ✓ | `wrapped = secretwrap(values)` | [Blizzard docs](../api/FrameScript.md#secretwrap) |
| `securecall` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = securecall(funcOrKey, ...)` | [wiki](https://warcraft.wiki.gg/wiki/API_securecall) |
| `securecallfunction` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = securecallfunction(func, ...)` | [wiki](https://warcraft.wiki.gg/wiki/API_securecallfunction) |
| `securecallmethod` | ✓ | ✓ | ✓ | ✓ | ✓ | `results = securecallmethod(object, method, arguments)` | [Blizzard docs](../api/FrameScript.md#securecallmethod) |
| `SecureCmdOptionParse` | ✓ | ✓ | ✓ | ✓ | ✓ | `result, target = SecureCmdOptionParse(options)` | [wiki](https://warcraft.wiki.gg/wiki/API_SecureCmdOptionParse) |
| `securecopy` | ✓ | ✓ | · | · | · | `copy = securecopy(value?, options?)` | [Blizzard docs](../api/FrameScript.md#securecopy) |
| `secureexecuterange` | ✓ | ✓ | ✓ | ✓ | ✓ | `secureexecuterange(tbl, func, ...)` | [wiki](https://warcraft.wiki.gg/wiki/API_secureexecuterange) |
| `SelectActiveQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectActiveQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_SelectActiveQuest) |
| `SelectAvailableQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectAvailableQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_SelectAvailableQuest) |
| `SelectCraft` | · | · | ✓ | ✓ | ✓ | `SelectCraft(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:333`) · [wiki](https://warcraft.wiki.gg/wiki/API_SelectCraft) |
| `SelectedRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `selectedRealmName = SelectedRealmName()` | [Blizzard docs](../api/ConnectionScript.md#selectedrealmname) |
| `SelectQuestLogEntry` | · | · | ✓ | ✓ | ✓ | `SelectQuestLogEntry(GetQuestIndexForWatch(arg1)); -- More or less QuestLogFrameAbandonButton_OnClick, may want to consolidate` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1186`) · [wiki](https://warcraft.wiki.gg/wiki/API_SelectQuestLogEntry) |
| `SelectTradeSkill` | · | · | ✓ | ✓ | ✓ | `SelectTradeSkill(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:455`) · [wiki](https://warcraft.wiki.gg/wiki/API_SelectTradeSkill) |
| `SelectTrainerService` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectTrainerService(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SelectTrainerService) |
| `SellCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SellCursorItem()` | [Blizzard docs](../api/GameCursor.md#sellcursoritem) |
| `SendMail` | ✓ | ✓ | ✓ | ✓ | ✓ | `SendMail(recipient, subject, body?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SendMail) |
| `SendSubscriptionInterstitialResponse` | ✓ | ✓ | · | · | · | `SendSubscriptionInterstitialResponse(response)` | [Blizzard docs](../api/Expansion.md#sendsubscriptioninterstitialresponse) |
| `SendSystemMessage` | ✓ | ✓ | ✓ | ✓ | ✓ | `SendSystemMessage(msg)` | [wiki](https://warcraft.wiki.gg/wiki/API_SendSystemMessage) |
| `SetAbandonQuest` | · | · | ✓ | ✓ | ✓ | `SetAbandonQuest();` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:365`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetAbandonQuest) |
| `SetAchievementComparisonUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = SetAchievementComparisonUnit(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetAchievementComparisonUnit) |
| `SetAchievementSearchString` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchFinished = SetAchievementSearchString(searchText)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetAchievementSearchString) |
| `SetActionBarToggles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetActionBarToggles(bar1, bar2, bar3, bar4, bar5, bar6, bar7, alwaysShow)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetActionBarToggles) |
| `SetAllowDangerousScripts` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAllowDangerousScripts(allowed)` | [Blizzard docs](../api/SlashCommand.md#setallowdangerousscripts) |
| `SetAllowLowLevelRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAllowLowLevelRaid(allow)` | [Blizzard docs](../api/PlayerScript.md#setallowlowlevelraid) |
| `SetAllowRecentAlliesSeeLocation` | ✓ | ✓ | · | · | · | `SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)` | [Blizzard docs](../api/PlayerScript.md#setallowrecentalliesseelocation) |
| `SetArenaTeamRosterSelection` | · | · | ✓ | ✓ | ✓ | `SetArenaTeamRosterSelection(PVPTeamDetails.team, PVPTeamDetails.selectedTeamMember);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:573`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetArenaTeamRosterSelection) |
| `SetArenaTeamRosterShowOffline` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetArenaTeamRosterShowOffline) |
| `SetAuctionsTabShowing` | · | · | ✓ | ✓ | ✓ | `SetAuctionsTabShowing(false);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:413`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetAuctionsTabShowing) |
| `SetAutoDeclineGuildInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAutoDeclineGuildInvites(allow)` | [Blizzard docs](../api/PlayerScript.md#setautodeclineguildinvites) |
| `SetAutoDeclineNeighborhoodInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAutoDeclineNeighborhoodInvites(allow)` | [Blizzard docs](../api/PlayerScript.md#setautodeclineneighborhoodinvites) |
| `SetBarSlotFromIntro` | · | ✓ | ✓ | ✓ | ✓ | `SetBarSlotFromIntro(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBarSlotFromIntro) |
| `SetBattlefieldScoreFaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetBattlefieldScoreFaction(faction)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBattlefieldScoreFaction) |
| `SetBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBinding(key, command?, mode?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBinding) |
| `SetBindingClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingClick(key, buttonName, button)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingClick) |
| `SetBindingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingItem(key, item)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingItem) |
| `SetBindingMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = SetBindingMacro(key, name)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingMacro) |
| `SetBindingSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingSpell(key, spell)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingSpell) |
| `SetCemeteryPreference` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCemeteryPreference(cemetaryID)` | [Blizzard docs](../api/PlayerScript.md#setcemeterypreference) |
| `SetChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChannelOwner(channel, newowner)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChannelOwner) |
| `SetChannelPassword` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChannelPassword(channelName, password)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChannelPassword) |
| `SetChatColorNameByClass` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatColorNameByClass(chatType, colorNameByClass)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatColorNameByClass) |
| `SetChatWindowAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowAlpha(index, alpha)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowAlpha) |
| `SetChatWindowColor` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowColor(index, r, g, b)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowColor) |
| `SetChatWindowDocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowDocked(index, docked)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowDocked) |
| `SetChatWindowLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowLocked(index, locked)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowLocked) |
| `SetChatWindowName` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowName(index, name)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowName) |
| `SetChatWindowSavedDimensions` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSavedDimensions(index, width, height)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSavedDimensions) |
| `SetChatWindowSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSavedPosition(index, point, xOffsetRatio, yOffsetRatio)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSavedPosition) |
| `SetChatWindowShown` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowShown(index, shown)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowShown) |
| `SetChatWindowSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSize(index, size)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSize) |
| `SetChatWindowUninteractable` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowUninteractable(id, isUninteractable)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowUninteractable) |
| `SetConsoleKey` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetConsoleKey(keystring)` | [Blizzard docs](../api/Console.md#setconsolekey) |
| `SetCraftFilter` | · | · | ✓ | ✓ | ✓ | `SetCraftFilter(0);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:61`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetCraftFilter) |
| `SetCurrencyBackpack` | · | · | ✓ | ✓ | ✓ | `SetCurrencyBackpack(TokenFrame.selectedID, 0);` | inferred from Blizzard UI (Era `Blizzard_TokenUI/Blizzard_TokenUI.lua:251`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetCurrencyBackpack) |
| `SetCurrencyUnused` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetCurrencyUnused) |
| `SetCurrentGraphicsSetting` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCurrentGraphicsSetting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetCurrentGraphicsSetting) |
| `SetCurrentGuildBankTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCurrentGuildBankTab(tab)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetCurrentGuildBankTab) |
| `SetCurrentTitle` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCurrentTitle(titleMaskID)` | [Blizzard docs](../api/Title.md#setcurrenttitle) |
| `SetCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = SetCursor(name?)` | [Blizzard docs](../api/GameCursor.md#setcursor) |
| `SetCursorByMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = SetCursorByMode(mode)` | [Blizzard docs](../api/GameCursor.md#setcursorbymode) |
| `SetCursorHoveredItem` | ✓ | ✓ | · | · | · | `SetCursorHoveredItem(item)` | [Blizzard docs](../api/GameCursor.md#setcursorhovereditem) |
| `SetCursorHoveredItemTradeItem` | ✓ | ✓ | · | · | · | `SetCursorHoveredItemTradeItem(enabled)` | [Blizzard docs](../api/GameCursor.md#setcursorhovereditemtradeitem) |
| `SetCursorPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCursorPosition(xPosition, yPosition)` | [Blizzard docs](../api/Input.md#setcursorposition) |
| `SetCursorVirtualItem` | ✓ | ✓ | · | · | · | `SetCursorVirtualItem(itemInfo, cursorType)` | [Blizzard docs](../api/GameCursor.md#setcursorvirtualitem) |
| `SetDungeonDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetDungeonDifficultyID(difficultyID)` | [Blizzard docs](../api/Instance.md#setdungeondifficultyid) |
| `SetErrorCallstackHeight` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetErrorCallstackHeight(height?)` | [Blizzard docs](../api/FrameScript.md#seterrorcallstackheight) |
| `seterrorhandler` | ✓ | ✓ | ✓ | ✓ | ✓ | `seterrorhandler(errFunc)` | [wiki](https://warcraft.wiki.gg/wiki/API_seterrorhandler) |
| `SetEuropeanNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetEuropeanNumbers(enabled)` | [Blizzard docs](../api/Localization.md#seteuropeannumbers) |
| `SetFactionActive` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetFactionActive) |
| `SetFactionInactive` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetFactionInactive) |
| `SetFocusedAchievement` | ✓ | ✓ | · | · | ✓ | `SetFocusedAchievement(id?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetFocusedAchievement) |
| `SetGamePadCursorControl` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGamePadCursorControl()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGamePadCursorControl) |
| `SetGamePadFreeLook` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGamePadFreeLook()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGamePadFreeLook) |
| `SetGlyphFilter` | · | · | · | · | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetGlyphFilter) |
| `SetGlyphNameFilter` | · | · | · | · | ✓ | `SetGlyphNameFilter("");` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:106`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetGlyphNameFilter) |
| `SetGuildBankTabInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabInfo(tab, name, icon)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabInfo) |
| `SetGuildBankTabItemWithdraw` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabItemWithdraw()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabItemWithdraw) |
| `SetGuildBankTabPermissions` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabPermissions(tab, index, enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabPermissions) |
| `SetGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankText(tab, infoText)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankText) |
| `SetGuildBankWithdrawGoldLimit` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankWithdrawGoldLimit(amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankWithdrawGoldLimit) |
| `SetGuildMemberRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildMemberRank(playerIndex, rankIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildMemberRank) |
| `SetGuildNewsFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildNewsFilter(index, bool)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildNewsFilter) |
| `SetGuildRosterSelection` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildRosterSelection(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildRosterSelection) |
| `SetGuildRosterShowOffline` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildRosterShowOffline(enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildRosterShowOffline) |
| `SetGuildTradeSkillCategoryFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildTradeSkillCategoryFilter(tradeSkillID)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildTradeSkillCategoryFilter) |
| `SetGuildTradeSkillItemNameFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildTradeSkillItemNameFilter(itemName)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildTradeSkillItemNameFilter) |
| `SetInventoryPortraitTexture` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetInventoryPortraitTexture) |
| `SetInWorldUIVisibility` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetInWorldUIVisibility(visible)` | [Blizzard docs](../api/GameUI.md#setinworlduivisibility) |
| `SetLegacyRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLegacyRaidDifficultyID(difficultyID, force)` | [Blizzard docs](../api/Instance.md#setlegacyraiddifficultyid) |
| `SetLFGBootVote` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGBootVote(shouldKick)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGBootVote) |
| `SetLFGComment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGComment(comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGComment) |
| `SetLFGDungeon` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGDungeon(LE_LFG_CATEGORY, type)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGDungeon) |
| `SetLFGDungeonEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGDungeonEnabled(dungeonID, isEnabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGDungeonEnabled) |
| `SetLFGHeaderCollapsed` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGHeaderCollapsed(headerID, isCollapsed)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGHeaderCollapsed) |
| `SetLFGRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGRoles(leader, tank, healer, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGRoles) |
| `SetLootPortrait` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootPortrait()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLootPortrait) |
| `SetLootSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootSpecialization(specializationID)` | [Blizzard docs](../api/PlayerScript.md#setlootspecialization) |
| `SetLootThreshold` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootThreshold(threshold)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLootThreshold) |
| `SetMacroItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMacroItem(macro, item, target)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMacroItem) |
| `SetMacroSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMacroSpell(name, spell, target)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMacroSpell) |
| `SetMerchantFilter` | ✓ | ✓ | · | · | · | `SetMerchantFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMerchantFilter) |
| `SetModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetModifiedClick(action, key)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetModifiedClick) |
| `SetMouselookOverrideBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMouselookOverrideBinding(key, command)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMouselookOverrideBinding) |
| `SetMoveEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMoveEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMoveEnabled) |
| `SetMultiCastSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMultiCastSpell(actionID, spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMultiCastSpell) |
| `SetOptOutOfLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOptOutOfLoot(optOut)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOptOutOfLoot) |
| `SetOverrideBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBinding(owner, isPriority, key, command)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBinding) |
| `SetOverrideBindingClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingClick(owner, isPriority, key, buttonName, mouseClick?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingClick) |
| `SetOverrideBindingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingItem(owner, isPriority, key, item)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingItem) |
| `SetOverrideBindingMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingMacro(owner, isPriority, key, macro)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingMacro) |
| `SetOverrideBindingSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingSpell(owner, isPriority, key, spell)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingSpell) |
| `SetPartyAssignment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPartyAssignment(assignment, player)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPartyAssignment) |
| `SetPendingReportArenaTeamName` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPendingReportArenaTeamName) |
| `SetPetSlot` | · | · | ✓ | ✓ | ✓ | `SetPetSlot(petSlot, self.petSlot);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PetStable.lua:332`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetPetSlot) |
| `SetPetStablePaperdoll` | · | · | ✓ | ✓ | ✓ | `SetPetStablePaperdoll(PetStableModel);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PetStable.lua:31`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetPetStablePaperdoll) |
| `SetPOIIconOverlapDistance` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPOIIconOverlapDistance(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPOIIconOverlapDistance) |
| `SetPOIIconOverlapPushDistance` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPOIIconOverlapPushDistance(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPOIIconOverlapPushDistance) |
| `SetPortraitTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPortraitTexture(textureObject, unitToken, disableMasking)` | [Blizzard docs](../api/Unit.md#setportraittexture) |
| `SetPortraitTextureFromCreatureDisplayID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPortraitTextureFromCreatureDisplayID(textureObject, creatureDisplayID)` | [Blizzard docs](../api/Unit.md#setportraittexturefromcreaturedisplayid) |
| `SetPortraitToTexture` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPortraitToTexture) |
| `SetPreferredGamepadInteractTarget` | ✓ | · | · | · | · | `SetPreferredGamepadInteractTarget(unit?)` | [Blizzard docs](../api/TargetScript.md#setpreferredgamepadinteracttarget) |
| `SetPreviewPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPreviewPrimaryTalentTree) |
| `SetPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPrimaryTalentTree) |
| `SetPVPRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPVPRoles(tank, healer, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPVPRoles) |
| `SetRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidDifficultyID(difficultyID, force)` | [Blizzard docs](../api/Instance.md#setraiddifficultyid) |
| `SetRaidProfileOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidProfileOption(profile, optionName, value)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidProfileOption) |
| `SetRaidProfileSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidProfileSavedPosition(profile, isDynamic, topPoint, topOffset, bottomPoint, bottomOffset, leftPoint, leftOffset)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidProfileSavedPosition) |
| `SetRaidSubgroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidSubgroup(index, subgroup)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidSubgroup) |
| `SetRaidTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidTarget(target, userIndex)` | [Blizzard docs](../api/RaidMarkers.md#setraidtarget) |
| `SetSavedInstanceExtend` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSavedInstanceExtend(index, extend)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSavedInstanceExtend) |
| `setsecurehookforbidden` | ✓ | ✓ | ✓ | ✓ | ✓ | `setsecurehookforbidden()` | [wiki](https://warcraft.wiki.gg/wiki/API_setsecurehookforbidden) |
| `SetSelectedArtifact` | ✓ | ✓ | · | · | ✓ | `SetSelectedArtifact(raceIndex, index?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedArtifact) |
| `SetSelectedAuctionItem` | · | · | ✓ | ✓ | ✓ | `SetSelectedAuctionItem("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame));` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:506`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedAuctionItem) |
| `SetSelectedDisplayChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedDisplayChannel(channelID)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedDisplayChannel) |
| `SetSelectedFaction` | · | · | ✓ | ✓ | ✓ | `SetSelectedFaction(self.index);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:144`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedFaction) |
| `SetSelectedScreenResolutionIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedScreenResolutionIndex(integerIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedScreenResolutionIndex) |
| `SetSelectedSkill` | · | · | ✓ | ✓ | ✓ | `SetSelectedSkill(0);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:12`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedSkill) |
| `SetSelectedWarGameType` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedWarGameType(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedWarGameType) |
| `SetSendMailCOD` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailCOD(amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailCOD) |
| `SetSendMailMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailMoney(amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailMoney) |
| `SetSendMailShowing` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailShowing(shown)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailShowing) |
| `SetSpecialization` | · | · | ✓ | ✓ | ✓ | `SetSpecialization(self.data.previewSpec, self.data.isPet);` | inferred from Blizzard UI (Era `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:70`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSpecialization) |
| `SetSpellbookPetAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSpellbookPetAction(slot, target)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSpellbookPetAction) |
| `SetSuperTrackedQuestID` | · | · | ✓ | ✓ | ✓ | `SetSuperTrackedQuestID(self.questID);` | inferred from Blizzard UI (Era `Blizzard_SharedMapDataProviders/WorldQuestDataProvider.lua:420`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSuperTrackedQuestID) |
| `settablesecurity` | ✓ | ✓ | · | · | · | `settablesecurity(table, option)` | [Blizzard docs](../api/FrameScript.md#settablesecurity) |
| `SetTableSecurityOption` | · | · | ✓ | ✓ | ✓ | `SetTableSecurityOption(table, option)` | [Blizzard docs](../api/FrameScript.md#settablesecurityoption) |
| `SetTaxiBenchmarkMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTaxiBenchmarkMode(enable)` | [Blizzard docs](../api/PlayerScript.md#settaxibenchmarkmode) |
| `SetTaxiMap` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTaxiMap(texture)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTaxiMap) |
| `SetTradeCurrency` | ✓ | ✓ | · | · | · | `SetTradeCurrency(type, amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeCurrency) |
| `SetTradeSkillInvSlotFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillInvSlotFilter(filterIndex, filtered, 1);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:96`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeSkillInvSlotFilter) |
| `SetTradeSkillItemLevelFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillItemLevelFilter(minLevel, maxLevel);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:642`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeSkillItemLevelFilter) |
| `SetTradeSkillItemNameFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillItemNameFilter("");	--In case they are switching from an inspect WITH a filter directly to their own without.` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:236`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeSkillItemNameFilter) |
| `SetTradeSkillSubClassFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillSubClassFilter(0);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:110`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeSkillSubClassFilter) |
| `SetTrainerServiceTypeFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTrainerServiceTypeFilter(type, enable, exclusive)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTrainerServiceTypeFilter) |
| `SetTurnEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTurnEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTurnEnabled) |
| `SetUIVisibility` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetUIVisibility(visible)` | [Blizzard docs](../api/GameUI.md#setuivisibility) |
| `SetUnitCursorTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasCursor = SetUnitCursorTexture(textureObject, unit, style?, includeLowPriority?, preferGamepadIcon?)` | [Blizzard docs](../api/Unit.md#setunitcursortexture) |
| `SetupFullscreenScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetupFullscreenScale(frame)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetupFullscreenScale) |
| `SetView` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetView(viewIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetView) |
| `SetWatchedFactionIndex` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetWatchedFactionIndex) |
| `ShiftQuestWatches` | · | · | ✓ | ✓ | ✓ | `ShiftQuestWatches(GetQuestWatchIndex(questLogIndex), GetQuestWatchIndex(VISIBLE_WATCHES[indexEnd]));` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1515`) · [wiki](https://warcraft.wiki.gg/wiki/API_ShiftQuestWatches) |
| `ShouldDisplayRaidRolesInSocialFrame` | ✓ | · | · | · | · | `result = ShouldDisplayRaidRolesInSocialFrame()` | [Blizzard docs](../api/PlayerScript.md#shoulddisplayraidrolesinsocialframe) |
| `ShouldDisplayStoryModeTooltipInSocialFrame` | ✓ | · | · | · | · | `result = ShouldDisplayStoryModeTooltipInSocialFrame()` | [Blizzard docs](../api/PlayerScript.md#shoulddisplaystorymodetooltipinsocialframe) |
| `ShouldKnowUnitHealth` | · | · | ✓ | ✓ | ✓ | `shouldKnowUnitHealth = ShouldKnowUnitHealth(unit)` | [Blizzard docs](../api/Unit.md#shouldknowunithealth) |
| `ShouldShowExpansionUpgradeBanner` | ✓ | ✓ | · | · | · | `showUpgradeBanner = ShouldShowExpansionUpgradeBanner()` | [Blizzard docs](../api/Expansion.md#shouldshowexpansionupgradebanner) |
| `ShouldShowIslandsWeeklyPOI` | ✓ | ✓ | · | · | · | `result = ShouldShowIslandsWeeklyPOI()` | [Blizzard docs](../api/PlayerScript.md#shouldshowislandsweeklypoi) |
| `ShouldShowSpecialSplashScreen` | ✓ | ✓ | · | · | · | `result = ShouldShowSpecialSplashScreen()` | [Blizzard docs](../api/PlayerScript.md#shouldshowspecialsplashscreen) |
| `ShowBuybackSellCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowBuybackSellCursor(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ShowBuybackSellCursor) |
| `ShowCloak` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowCloak(show)` | [Blizzard docs](../api/PlayerScript.md#showcloak) |
| `ShowHelm` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowHelm(show)` | [Blizzard docs](../api/PlayerScript.md#showhelm) |
| `ShowingCloak` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ShowingCloak()` | [Blizzard docs](../api/PlayerScript.md#showingcloak) |
| `ShowingHelm` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ShowingHelm()` | [Blizzard docs](../api/PlayerScript.md#showinghelm) |
| `ShowInventorySellCursor` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ShowInventorySellCursor) |
| `ShowQuestComplete` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowQuestComplete(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_ShowQuestComplete) |
| `ShowQuestOffer` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowQuestOffer(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ShowQuestOffer) |
| `ShowRepairCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowRepairCursor()` | [wiki](https://warcraft.wiki.gg/wiki/API_ShowRepairCursor) |
| `SignPetition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SignPetition()` | [wiki](https://warcraft.wiki.gg/wiki/API_SignPetition) |
| `SimulateMouseClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseClick(button)` | [Blizzard docs](../api/Input.md#simulatemouseclick) |
| `SimulateMouseDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseDown(button)` | [Blizzard docs](../api/Input.md#simulatemousedown) |
| `SimulateMouseUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseUp(button)` | [Blizzard docs](../api/Input.md#simulatemouseup) |
| `SimulateMouseWheel` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseWheel(delta)` | [Blizzard docs](../api/Input.md#simulatemousewheel) |
| `SitStandOrDescendStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `SitStandOrDescendStart()` | [Blizzard docs](../api/PlayerScript.md#sitstandordescendstart) |
| `SocketInventoryItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SocketInventoryItem(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_SocketInventoryItem) |
| `SocketItemToArtifact` | ✓ | ✓ | · | · | ✓ | `keystoneAdded = SocketItemToArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_SocketItemToArtifact) |
| `SolveArtifact` | ✓ | ✓ | · | · | ✓ | `SolveArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_SolveArtifact) |
| `SortArenaTeamRoster` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SortArenaTeamRoster) |
| `SortAuctionApplySort` | · | · | ✓ | ✓ | ✓ | `SortAuctionApplySort(sortTable);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:581`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionApplySort) |
| `SortAuctionClearSort` | · | · | ✓ | ✓ | ✓ | `SortAuctionClearSort(sortTable);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:546`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionClearSort) |
| `SortAuctionItems` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionItems) |
| `SortAuctionSetSort` | · | · | ✓ | ✓ | ✓ | `SortAuctionSetSort(sortTable, sort, not row.reverse);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:557`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionSetSort) |
| `SortBattlefieldScoreData` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortBattlefieldScoreData(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_SortBattlefieldScoreData) |
| `SortBGList` | ✓ | ✓ | · | · | ✓ | `unk = SortBGList()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortBGList) |
| `SortGuildRoster` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortGuildRoster(sortType)` | [wiki](https://warcraft.wiki.gg/wiki/API_SortGuildRoster) |
| `SortGuildTradeSkill` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortGuildTradeSkill(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_SortGuildTradeSkill) |
| `SortQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortQuests) |
| `SortQuestSortTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortQuestSortTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortQuestSortTypes) |
| `SortQuestWatches` | · | · | ✓ | ✓ | ✓ | `if ( SortQuestWatches() ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:392`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortQuestWatches) |
| `Sound_ChatSystem_GetInputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetInputDriverNameByIndex(InputDriverIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetInputDriverNameByIndex) |
| `Sound_ChatSystem_GetNumInputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetNumInputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetNumInputDrivers) |
| `Sound_ChatSystem_GetNumOutputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetNumOutputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetNumOutputDrivers) |
| `Sound_ChatSystem_GetOutputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetOutputDriverNameByIndex(OutputDriverIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetOutputDriverNameByIndex) |
| `Sound_GameSystem_GetInputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetInputDriverNameByIndex(InputDriverIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetInputDriverNameByIndex) |
| `Sound_GameSystem_GetNumInputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetNumInputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetNumInputDrivers) |
| `Sound_GameSystem_GetNumOutputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetNumOutputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetNumOutputDrivers) |
| `Sound_GameSystem_GetOutputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetOutputDriverNameByIndex(OutputDriverIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetOutputDriverNameByIndex) |
| `Sound_GameSystem_RestartSoundSystem` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_RestartSoundSystem()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_RestartSoundSystem) |
| `SpellCancelQueuedSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCancelQueuedSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCancelQueuedSpell) |
| `SpellCanTargetGarrisonFollower` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonFollower()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonFollower) |
| `SpellCanTargetGarrisonFollowerAbility` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonFollowerAbility()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonFollowerAbility) |
| `SpellCanTargetGarrisonMission` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonMission()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonMission) |
| `SpellCanTargetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCanTargetItem()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetItem) |
| `SpellCanTargetItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCanTargetItemID()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetItemID) |
| `SpellCanTargetQuest` | ✓ | ✓ | · | · | · | `SpellCanTargetQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetQuest) |
| `SpellCanTargetUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `canTarget = SpellCanTargetUnit(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetUnit) |
| `SpellHasRange` | · | · | ✓ | ✓ | ✓ | `SpellHasRange(spellID/name) = C_Spell.SpellHasRange(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:44`) · [wiki](https://warcraft.wiki.gg/wiki/API_SpellHasRange) |
| `SpellIsTargeting` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTargeting = SpellIsTargeting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellIsTargeting) |
| `SpellStopCasting` | ✓ | ✓ | ✓ | ✓ | ✓ | `stopped = SpellStopCasting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellStopCasting) |
| `SpellStopTargeting` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellStopTargeting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellStopTargeting) |
| `SpellTargetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellTargetItem(item)` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellTargetItem) |
| `SpellTargetUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellTargetUnit(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellTargetUnit) |
| `SplashFrameCanBeShown` | ✓ | ✓ | · | · | · | `result = SplashFrameCanBeShown()` | [Blizzard docs](../api/PlayerScript.md#splashframecanbeshown) |
| `SplitGuildBankItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SplitGuildBankItem(tab, slot, amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SplitGuildBankItem) |
| `StartAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartAttack(name, exactMatch)` | [Blizzard docs](../api/PlayerScript.md#startattack) |
| `StartAuction` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_StartAuction) |
| `StartAutoRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartAutoRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartAutoRun) |
| `StartDuel` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartDuel(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartDuel) |
| `StartSoloShuffleWarGameByName` | ✓ | ✓ | · | · | · | `StartSoloShuffleWarGameByName()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSoloShuffleWarGameByName) |
| `StartSpectatorSoloShuffleWarGame` | ✓ | ✓ | · | · | · | `StartSpectatorSoloShuffleWarGame()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSpectatorSoloShuffleWarGame) |
| `StartSpectatorWarGame` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartSpectatorWarGame(target1, target2, size, area, isTournamentMode)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSpectatorWarGame) |
| `StartWarGame` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartWarGame(target, name, isTournament)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartWarGame) |
| `StartWarGameByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartWarGameByName(msg)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartWarGameByName) |
| `StopAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopAttack()` | [Blizzard docs](../api/PlayerScript.md#stopattack) |
| `StopAutoRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopAutoRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopAutoRun) |
| `StopCinematic` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopCinematic()` | [Blizzard docs](../api/Cinematic.md#stopcinematic) |
| `StopMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopMacro()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopMacro) |
| `StopMusic` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopMusic()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopMusic) |
| `StopSound` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopSound(soundHandle, fadeoutTime?)` | [wiki](https://warcraft.wiki.gg/wiki/API_StopSound) |
| `StopTradeSkillRepeat` | · | · | ✓ | ✓ | ✓ | `StopTradeSkillRepeat();` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:207`) · [wiki](https://warcraft.wiki.gg/wiki/API_StopTradeSkillRepeat) |
| `StoreSecureReference` | ✓ | ✓ | ✓ | ✓ | ✓ | `StoreSecureReference(name, obj)` | [wiki](https://warcraft.wiki.gg/wiki/API_StoreSecureReference) |
| `StrafeLeftStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeLeftStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeLeftStart) |
| `StrafeLeftStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeLeftStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeLeftStop) |
| `StrafeRightStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeRightStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeRightStart) |
| `StrafeRightStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeRightStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeRightStop) |
| `Stuck` | ✓ | ✓ | ✓ | ✓ | ✓ | `Stuck()` | [Blizzard docs](../api/PlayerScript.md#stuck) |
| `SubmitRequiredGuildRename` | ✓ | ✓ | ✓ | ✓ | ✓ | `SubmitRequiredGuildRename()` | [wiki](https://warcraft.wiki.gg/wiki/API_SubmitRequiredGuildRename) |
| `SummonRandomCritter` | ✓ | ✓ | · | · | · | `SummonRandomCritter()` | [wiki](https://warcraft.wiki.gg/wiki/API_SummonRandomCritter) |
| `SupportsClipCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `supportsClipCursor = SupportsClipCursor()` | [Blizzard docs](../api/Build.md#supportsclipcursor) |
| `SurrenderArena` | ✓ | ✓ | · | · | · | `SurrenderArena()` | [wiki](https://warcraft.wiki.gg/wiki/API_SurrenderArena) |
| `SwapRaidSubgroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwapRaidSubgroup(index1, index2)` | [wiki](https://warcraft.wiki.gg/wiki/API_SwapRaidSubgroup) |
| `SwapToGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwapToGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_SwapToGlobalEnvironment) |
| `SwitchAchievementSearchTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwitchAchievementSearchTab(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SwitchAchievementSearchTab) |
