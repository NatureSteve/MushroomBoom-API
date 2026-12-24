# Global functions: S

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `SaveBindings` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveBindings(which)` | Forever client 1.60.1 (71346): `SaveBindings(1//2)` · [wiki](https://warcraft.wiki.gg/wiki/API_SaveBindings) · [Wowpedia notes](../../docs/wowpedia/S.md#savebindings) |
| `SaveRaidProfileCopy` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveRaidProfileCopy(profile)` | Forever client 1.60.1 (71346): `SaveRaidProfileCopy("profile")` · [wiki](https://warcraft.wiki.gg/wiki/API_SaveRaidProfileCopy) |
| `SaveView` | ✓ | ✓ | ✓ | ✓ | ✓ | `SaveView(viewIndex)` | Forever client 1.60.1 (71346): `SaveView(viewModeIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_SaveView) · [Wowpedia notes](../../docs/wowpedia/S.md#saveview) |
| `Screenshot` | ✓ | ✓ | ✓ | ✓ | ✓ | `Screenshot()` | [Blizzard docs](../api/Client.md#screenshot) |
| `scrub` | ✓ | ✓ | ✓ | ✓ | ✓ | `scrubbed, ... = scrub(values)` | [Blizzard docs](../api/FrameScript.md#scrub) |
| `scrubsecretvalues` | ✓ | ✓ | ✓ | ✓ | ✓ | `scrubbed, ... = scrubsecretvalues(values)` | [Blizzard docs](../api/FrameScript.md#scrubsecretvalues) |
| `SearchLFGGetEncounterResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGGetEncounterResults(index, encounterIndex)` | Forever client 1.60.1 (71346): `SearchLFGGetEncounterResults(index, encounterIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetEncounterResults) |
| `SearchLFGGetJoinedID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGGetJoinedID()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetJoinedID) |
| `SearchLFGGetNumResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `numResults, totalResults = SearchLFGGetNumResults()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetNumResults) · [Wowpedia notes](../../docs/wowpedia/S.md#searchlfggetnumresults) |
| `SearchLFGGetPartyResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = SearchLFGGetPartyResults(index, partyIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetPartyResults) · [Wowpedia notes](../../docs/wowpedia/S.md#searchlfggetpartyresults) |
| `SearchLFGGetResults` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = SearchLFGGetResults(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGGetResults) · [Wowpedia notes](../../docs/wowpedia/S.md#searchlfggetresults) |
| `SearchLFGJoin` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGJoin(typeID, lfgID)` | Forever client 1.60.1 (71346): `SearchLFGJoin(typeID, lfgID)` · [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGJoin) · [Wowpedia notes](../../docs/wowpedia/S.md#searchlfgjoin) |
| `SearchLFGLeave` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGLeave()` | [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGLeave) |
| `SearchLFGSort` | ✓ | ✓ | ✓ | ✓ | ✓ | `SearchLFGSort(type)` | Forever client 1.60.1 (71346): `SearchLFGSort("type")` · [wiki](https://warcraft.wiki.gg/wiki/API_SearchLFGSort) |
| `secretwrap` | ✓ | ✓ | ✓ | ✓ | ✓ | `wrapped, ... = secretwrap(values)` | [Blizzard docs](../api/FrameScript.md#secretwrap) |
| `securecall` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = securecall(funcOrKey, ...)` | [wiki](https://warcraft.wiki.gg/wiki/API_securecall) · [Wowpedia notes](../../docs/wowpedia/S.md#securecall) |
| `securecallfunction` | ✓ | ✓ | ✓ | ✓ | ✓ | `... = securecallfunction(func, ...)` | [wiki](https://warcraft.wiki.gg/wiki/API_securecallfunction) · [Wowpedia notes](../../docs/wowpedia/S.md#securecallfunction) |
| `securecallmethod` | ✓ | ✓ | ✓ | ✓ | ✓ | `results, ... = securecallmethod(object, method, arguments)` | [Blizzard docs](../api/FrameScript.md#securecallmethod) |
| `SecureCmdOptionParse` | ✓ | ✓ | ✓ | ✓ | ✓ | `result, target = SecureCmdOptionParse(options)` | Forever client 1.60.1 (71346): `SecureCmdOptionParse("options")` · [wiki](https://warcraft.wiki.gg/wiki/API_SecureCmdOptionParse) · [Wowpedia notes](../../docs/wowpedia/S.md#securecmdoptionparse) |
| `securecopy` | ✓ | ✓ | · | · | · | `copy = securecopy(value?, options?)` | [Blizzard docs](../api/FrameScript.md#securecopy) |
| `secureexecuterange` | ✓ | ✓ | ✓ | ✓ | ✓ | `secureexecuterange(tbl, func, ...)` | Forever client 1.60.1 (71346): `secureexecuterange(table, callback)` · [wiki](https://warcraft.wiki.gg/wiki/API_secureexecuterange) · [Wowpedia notes](../../docs/wowpedia/S.md#secureexecuterange) |
| `SelectActiveQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectActiveQuest()` | Forever client 1.60.1 (71346): `SelectActiveQuest(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SelectActiveQuest) |
| `SelectAvailableQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectAvailableQuest()` | Forever client 1.60.1 (71346): `SelectAvailableQuest(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SelectAvailableQuest) |
| `SelectCraft` | · | · | ✓ | ✓ | ✓ | `SelectCraft(id);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:333`) · [wiki](https://warcraft.wiki.gg/wiki/API_SelectCraft) |
| `SelectedRealmName` | ✓ | ✓ | ✓ | ✓ | ✓ | `selectedRealmName = SelectedRealmName()` | [Blizzard docs](../api/ConnectionScript.md#selectedrealmname) |
| `SelectQuestLogEntry` | · | · | ✓ | ✓ | ✓ | `SelectQuestLogEntry(questIndex)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#selectquestlogentry) |
| `SelectTradeSkill` | · | · | ✓ | ✓ | ✓ | `SelectTradeSkill(id);` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:455`) · [wiki](https://warcraft.wiki.gg/wiki/API_SelectTradeSkill) |
| `SelectTrainerService` | ✓ | ✓ | ✓ | ✓ | ✓ | `SelectTrainerService(index)` | Forever client 1.60.1 (71346): `SelectTrainerService(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SelectTrainerService) · [Wowpedia notes](../../docs/wowpedia/S.md#selecttrainerservice) |
| `SellCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SellCursorItem()` | [Blizzard docs](../api/GameCursor.md#sellcursoritem) |
| `SendMail` | ✓ | ✓ | ✓ | ✓ | ✓ | `SendMail(recipient, subject, body?)` | Forever client 1.60.1 (71346): `SendMail(target, subject, body[, replyMessageIndex])` · [wiki](https://warcraft.wiki.gg/wiki/API_SendMail) · [Wowpedia notes](../../docs/wowpedia/S.md#sendmail) |
| `SendSubscriptionInterstitialResponse` | ✓ | ✓ | · | · | · | `SendSubscriptionInterstitialResponse(response)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · [Blizzard docs](../api/Expansion.md#sendsubscriptioninterstitialresponse) |
| `SendSystemMessage` | ✓ | ✓ | ✓ | ✓ | ✓ | `SendSystemMessage(msg)` | Forever client 1.60.1 (71346): `SendSystemMessage("message")` · [wiki](https://warcraft.wiki.gg/wiki/API_SendSystemMessage) · [Wowpedia notes](../../docs/wowpedia/S.md#sendsystemmessage) |
| `SetAbandonQuest` | · | · | ✓ | ✓ | ✓ | `SetAbandonQuest()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setabandonquest) |
| `SetAchievementComparisonUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = SetAchievementComparisonUnit(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetAchievementComparisonUnit) · [Wowpedia notes](../../docs/wowpedia/S.md#setachievementcomparisonunit) |
| `SetAchievementSearchString` | ✓ | ✓ | ✓ | ✓ | ✓ | `searchFinished = SetAchievementSearchString(searchText)` | Forever client 1.60.1 (71346): `SetAchievementSearchString(updatedSearch)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetAchievementSearchString) · [Wowpedia notes](../../docs/wowpedia/S.md#setachievementsearchstring) |
| `SetActionBarToggles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetActionBarToggles(bar1, bar2, bar3, bar4, bar5, bar6, bar7, alwaysShow)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetActionBarToggles) · [Wowpedia notes](../../docs/wowpedia/S.md#setactionbartoggles) |
| `SetAllowDangerousScripts` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAllowDangerousScripts(allowed)` | [Blizzard docs](../api/SlashCommand.md#setallowdangerousscripts) |
| `SetAllowLowLevelRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAllowLowLevelRaid(allow)` | [Blizzard docs](../api/PlayerScript.md#setallowlowlevelraid) |
| `SetAllowRecentAlliesSeeLocation` | ✓ | ✓ | · | · | · | `SetAllowRecentAlliesSeeLocation(allowRecentAlliesSeeLocation)` | [Blizzard docs](../api/PlayerScript.md#setallowrecentalliesseelocation) |
| `SetArenaTeamRosterSelection` | · | · | ✓ | ✓ | ✓ | `SetArenaTeamRosterSelection(PVPTeamDetails.team, PVPTeamDetails.selectedTeamMember);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:573`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetArenaTeamRosterSelection) |
| `SetArenaTeamRosterShowOffline` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetArenaTeamRosterShowOffline) |
| `SetAuctionsTabShowing` | · | · | ✓ | ✓ | ✓ | `SetAuctionsTabShowing(false);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:413`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetAuctionsTabShowing) |
| `SetAutoDeclineGuildInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAutoDeclineGuildInvites(allow)` | [Blizzard docs](../api/PlayerScript.md#setautodeclineguildinvites) |
| `SetAutoDeclineNeighborhoodInvites` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetAutoDeclineNeighborhoodInvites(allow)` | [Blizzard docs](../api/PlayerScript.md#setautodeclineneighborhoodinvites) |
| `SetBarSlotFromIntro` | · | · | ✓ | ✓ | ✓ | `SetBarSlotFromIntro(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBarSlotFromIntro) |
| `SetBattlefieldScoreFaction` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetBattlefieldScoreFaction(faction)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetBattlefieldScoreFaction) · [Wowpedia notes](../../docs/wowpedia/S.md#setbattlefieldscorefaction) |
| `SetBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBinding(key, command?, mode?)` | Forever client 1.60.1 (71346): `SetBinding("KEY"[, "COMMAND", "CONTEXT"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetBinding) · [Wowpedia notes](../../docs/wowpedia/S.md#setbinding) |
| `SetBindingClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingClick(key, buttonName, button)` | Forever client 1.60.1 (71346): `SetBindingClick("KEY", "buttonName"[, "mouseButton", "context"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingClick) · [Wowpedia notes](../../docs/wowpedia/S.md#setbindingclick) |
| `SetBindingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingItem(key, item)` | Forever client 1.60.1 (71346): `SetBindingItem("KEY", "itemname"[, "context"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingItem) · [Wowpedia notes](../../docs/wowpedia/S.md#setbindingitem) |
| `SetBindingMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `success = SetBindingMacro(key, name)` | Forever client 1.60.1 (71346): `SetBindingMacro("KEY", "macroname"/macroid[, "context"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingMacro) · [Wowpedia notes](../../docs/wowpedia/S.md#setbindingmacro) |
| `SetBindingSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `ok = SetBindingSpell(key, spell)` | Forever client 1.60.1 (71346): `SetBindingSpell("KEY", "spellname"[, "context"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetBindingSpell) · [Wowpedia notes](../../docs/wowpedia/S.md#setbindingspell) |
| `SetCemeteryPreference` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCemeteryPreference(cemetaryID)` | [Blizzard docs](../api/PlayerScript.md#setcemeterypreference) |
| `SetChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChannelOwner(channel, newowner)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetChannelOwner) · [Wowpedia notes](../../docs/wowpedia/S.md#setchannelowner) |
| `SetChannelPassword` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChannelPassword(channelName, password)` | Forever client 1.60.1 (71346): `SetChannelPassword("name", "password")` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChannelPassword) · [Wowpedia notes](../../docs/wowpedia/S.md#setchannelpassword) |
| `SetChatColorNameByClass` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatColorNameByClass(chatType, colorNameByClass)` | Forever client 1.60.1 (71346): `SetChatColorNameByClass(chatType, colorNameByClass)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatColorNameByClass) |
| `SetChatWindowAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowAlpha(index, alpha)` | Forever client 1.60.1 (71346): `SetChatWindowAlpha(index, alpha)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowAlpha) |
| `SetChatWindowColor` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowColor(index, r, g, b)` | Forever client 1.60.1 (71346): `SetChatWindowColor(index, r, g, b)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowColor) |
| `SetChatWindowDocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowDocked(index, docked)` | Forever client 1.60.1 (71346): `SetChatWindowDocked(index, docked)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowDocked) |
| `SetChatWindowLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowLocked(index, locked)` | Forever client 1.60.1 (71346): `SetChatWindowLocked(index, locked)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowLocked) |
| `SetChatWindowName` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowName(index, name)` | Forever client 1.60.1 (71346): `SetChatWindowName(index, "name")` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowName) |
| `SetChatWindowSavedDimensions` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSavedDimensions(index, width, height)` | Forever client 1.60.1 (71346): `SetChatWindowSavedDimensions(index, width, height)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSavedDimensions) |
| `SetChatWindowSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSavedPosition(index, point, xOffsetRatio, yOffsetRatio)` | Forever client 1.60.1 (71346): `SetChatWindowSavedPosition(index, "point", xOffsetRatio, yOffsetRatio)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSavedPosition) |
| `SetChatWindowShown` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowShown(index, shown)` | Forever client 1.60.1 (71346): `SetChatWindowShown(index, shown)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowShown) |
| `SetChatWindowSize` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowSize(index, size)` | Forever client 1.60.1 (71346): `SetChatWindowSize(index, size)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowSize) |
| `SetChatWindowUninteractable` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetChatWindowUninteractable(id, isUninteractable)` | Forever client 1.60.1 (71346): `SetChatWindowUninteractable(index, uninteractable)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetChatWindowUninteractable) |
| `SetConsoleKey` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetConsoleKey(keystring)` | [Blizzard docs](../api/Console.md#setconsolekey) |
| `SetCraftFilter` | · | · | ✓ | ✓ | ✓ | `SetCraftFilter(0);` | inferred from Blizzard UI (Era `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:61`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetCraftFilter) |
| `SetCurrencyBackpack` | · | · | ✓ | ✓ | ✓ | `SetCurrencyBackpack(id, backpack)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setcurrencybackpack) |
| `SetCurrencyUnused` | · | · | ✓ | ✓ | ✓ | `SetCurrencyUnused(id, unused)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setcurrencyunused) |
| `SetCurrentGraphicsSetting` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetCurrentGraphicsSetting()` | Forever client 1.60.1 (71346): `SetCurrentGraphicsSetting(setting{0=normal, 1=force raid/BG on})` · [wiki](https://warcraft.wiki.gg/wiki/API_SetCurrentGraphicsSetting) |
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
| `seterrorhandler` | ✓ | ✓ | ✓ | ✓ | ✓ | `seterrorhandler(errFunc)` | Forever client 1.60.1 (71346): `seterrorhandler(errfunc)` · [wiki](https://warcraft.wiki.gg/wiki/API_seterrorhandler) · [Wowpedia notes](../../docs/wowpedia/S.md#seterrorhandler) |
| `SetEuropeanNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetEuropeanNumbers(enabled)` | [Blizzard docs](../api/Localization.md#seteuropeannumbers) |
| `SetFactionActive` | · | · | ✓ | ✓ | ✓ | `SetFactionActive(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setfactionactive) |
| `SetFactionInactive` | · | · | ✓ | ✓ | ✓ | `SetFactionInactive(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setfactioninactive) |
| `SetFocusedAchievement` | ✓ | ✓ | · | · | ✓ | `SetFocusedAchievement(id?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetFocusedAchievement) |
| `SetGamePadCursorControl` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGamePadCursorControl()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGamePadCursorControl) |
| `SetGamePadFreeLook` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGamePadFreeLook()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGamePadFreeLook) |
| `SetGlyphFilter` | · | · | · | · | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetGlyphFilter) |
| `SetGlyphNameFilter` | · | · | · | · | ✓ | `SetGlyphNameFilter("");` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:106`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetGlyphNameFilter) |
| `SetGuildBankTabInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabInfo(tab, name, icon)` | Forever client 1.60.1 (71346): `SetGuildBankTabInfo(tab, name, iconFileName)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabInfo) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildbanktabinfo) |
| `SetGuildBankTabItemWithdraw` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabItemWithdraw()` | Forever client 1.60.1 (71346): `SetGuildBankTabItemWithdraw(tab, amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabItemWithdraw) |
| `SetGuildBankTabPermissions` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankTabPermissions(tab, index, enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankTabPermissions) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildbanktabpermissions) |
| `SetGuildBankText` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankText(tab, infoText)` | Forever client 1.60.1 (71346): `SetGuildBankText(tab, text)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankText) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildbanktext) |
| `SetGuildBankWithdrawGoldLimit` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildBankWithdrawGoldLimit(amount)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildBankWithdrawGoldLimit) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildbankwithdrawgoldlimit) |
| `SetGuildMemberRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildMemberRank(playerIndex, rankIndex)` | Forever client 1.60.1 (71346): `SetGuildMemberRank(player index, rank index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildMemberRank) |
| `SetGuildNewsFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildNewsFilter(index, bool)` | Forever client 1.60.1 (71346): `SetGuildNewsFilter(index, bool)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildNewsFilter) |
| `SetGuildRosterSelection` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildRosterSelection(index)` | Forever client 1.60.1 (71346): `SetGuildRosterSelection(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildRosterSelection) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildrosterselection) |
| `SetGuildRosterShowOffline` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildRosterShowOffline(enabled)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildRosterShowOffline) · [Wowpedia notes](../../docs/wowpedia/S.md#setguildrostershowoffline) |
| `SetGuildTradeSkillCategoryFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildTradeSkillCategoryFilter(tradeSkillID)` | Forever client 1.60.1 (71346): `SetGuildTradeSkillCategoryFilter(trade skill ID)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildTradeSkillCategoryFilter) |
| `SetGuildTradeSkillItemNameFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetGuildTradeSkillItemNameFilter(itemName)` | Forever client 1.60.1 (71346): `SetGuildTradeSkillItemNameFilter(item name)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetGuildTradeSkillItemNameFilter) |
| `SetInventoryPortraitTexture` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetInventoryPortraitTexture) |
| `SetInWorldUIVisibility` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetInWorldUIVisibility(visible)` | [Blizzard docs](../api/GameUI.md#setinworlduivisibility) |
| `SetLegacyRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLegacyRaidDifficultyID(difficultyID, force)` | [Blizzard docs](../api/Instance.md#setlegacyraiddifficultyid) |
| `SetLFGBootVote` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGBootVote(shouldKick)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGBootVote) |
| `SetLFGComment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGComment(comment)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGComment) · [Wowpedia notes](../../docs/wowpedia/S.md#setlfgcomment) |
| `SetLFGDungeon` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGDungeon(LE_LFG_CATEGORY, type)` | Forever client 1.60.1 (71346): `SetLFGDungeon(LE_LFG_CATEGORY, type)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGDungeon) |
| `SetLFGDungeonEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGDungeonEnabled(dungeonID, isEnabled)` | Forever client 1.60.1 (71346): `SetLFGDungeonEnabled(dungeonID, isEnabled)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGDungeonEnabled) |
| `SetLFGHeaderCollapsed` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGHeaderCollapsed(headerID, isCollapsed)` | Forever client 1.60.1 (71346): `SetLFGHeaderCollapsed(headerID, isCollapsed)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGHeaderCollapsed) |
| `SetLFGRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLFGRoles(leader, tank, healer, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLFGRoles) |
| `SetLootPortrait` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootPortrait()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLootPortrait) |
| `SetLootSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootSpecialization(specializationID)` | [Blizzard docs](../api/PlayerScript.md#setlootspecialization) |
| `SetLootThreshold` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetLootThreshold(threshold)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetLootThreshold) · [Wowpedia notes](../../docs/wowpedia/S.md#setlootthreshold) |
| `SetMacroItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMacroItem(macro, item, target)` | Forever client 1.60.1 (71346): `SetMacroItem(macro, item [,target])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetMacroItem) |
| `SetMacroSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMacroSpell(name, spell, target)` | Forever client 1.60.1 (71346): `SetMacroSpell(macro, spell [,target])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetMacroSpell) · [Wowpedia notes](../../docs/wowpedia/S.md#setmacrospell) |
| `SetMerchantFilter` | ✓ | ✓ | · | · | · | `SetMerchantFilter()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMerchantFilter) |
| `SetModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetModifiedClick(action, key)` | Forever client 1.60.1 (71346): `SetModifiedClick("action", "binding")` · [wiki](https://warcraft.wiki.gg/wiki/API_SetModifiedClick) · [Wowpedia notes](../../docs/wowpedia/S.md#setmodifiedclick) |
| `SetMouselookOverrideBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMouselookOverrideBinding(key, command)` | Forever client 1.60.1 (71346): `SetMouselookOverrideBinding("key", "binding" or nil)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetMouselookOverrideBinding) |
| `SetMoveEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMoveEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetMoveEnabled) · [Wowpedia notes](../../docs/wowpedia/S.md#setmoveenabled) |
| `SetMultiCastSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetMultiCastSpell(actionID, spellID)` | Forever client 1.60.1 (71346): `SetMultiCastSpell(slot, spellID)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetMultiCastSpell) · [Wowpedia notes](../../docs/wowpedia/S.md#setmulticastspell) |
| `SetOptOutOfLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOptOutOfLoot(optOut)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetOptOutOfLoot) · [Wowpedia notes](../../docs/wowpedia/S.md#setoptoutofloot) |
| `SetOverrideBinding` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBinding(owner, isPriority, key, command)` | Forever client 1.60.1 (71346): `SetOverrideBinding(owner, isPriority, "KEY"[, "COMMAND"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBinding) · [Wowpedia notes](../../docs/wowpedia/S.md#setoverridebinding) |
| `SetOverrideBindingClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingClick(owner, isPriority, key, buttonName, mouseClick?)` | Forever client 1.60.1 (71346): `SetOverrideBindingClick(owner, isPriority, "KEY", "buttonName"[, "mouseButton"])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingClick) · [Wowpedia notes](../../docs/wowpedia/S.md#setoverridebindingclick) |
| `SetOverrideBindingItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingItem(owner, isPriority, key, item)` | Forever client 1.60.1 (71346): `SetOverrideBindingItem(owner, isPriority, "KEY", "itemname")` · [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingItem) · [Wowpedia notes](../../docs/wowpedia/S.md#setoverridebindingitem) |
| `SetOverrideBindingMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingMacro(owner, isPriority, key, macro)` | Forever client 1.60.1 (71346): `SetOverrideBindingMacro(owner, isPriority, "KEY", "macroname"/macroid)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingMacro) · [Wowpedia notes](../../docs/wowpedia/S.md#setoverridebindingmacro) |
| `SetOverrideBindingSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetOverrideBindingSpell(owner, isPriority, key, spell)` | Forever client 1.60.1 (71346): `SetOverrideBindingSpell(owner, isPriority, "KEY", "spellname")` · [wiki](https://warcraft.wiki.gg/wiki/API_SetOverrideBindingSpell) · [Wowpedia notes](../../docs/wowpedia/S.md#setoverridebindingspell) |
| `SetPartyAssignment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPartyAssignment(assignment, player)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPartyAssignment) |
| `SetPendingReportArenaTeamName` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPendingReportArenaTeamName) |
| `SetPetSlot` | · | · | ✓ | ✓ | ✓ | `SetPetSlot(petSlot, self.petSlot);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PetStable.lua:332`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetPetSlot) |
| `SetPetStablePaperdoll` | · | · | ✓ | ✓ | ✓ | `SetPetStablePaperdoll(modelObject)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setpetstablepaperdoll) |
| `SetPOIIconOverlapDistance` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPOIIconOverlapDistance(index)` | Forever client 1.60.1 (71346): `SetPOIIconOverlapDistance(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetPOIIconOverlapDistance) |
| `SetPOIIconOverlapPushDistance` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPOIIconOverlapPushDistance(index)` | Forever client 1.60.1 (71346): `SetPOIIconOverlapPushDistance(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetPOIIconOverlapPushDistance) |
| `SetPortraitTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPortraitTexture(textureObject, unitToken, disableMasking)` | [Blizzard docs](../api/Unit.md#setportraittexture) |
| `SetPortraitTextureFromCreatureDisplayID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPortraitTextureFromCreatureDisplayID(textureObject, creatureDisplayID)` | [Blizzard docs](../api/Unit.md#setportraittexturefromcreaturedisplayid) |
| `SetPortraitToTexture` | · | · | ✓ | ✓ | ✓ | `SetPortraitToTexture(texture, path)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setportraittotexture) |
| `SetPreferredGamepadInteractTarget` | ✓ | ✓ | · | · | · | `SetPreferredGamepadInteractTarget(unit?)` | [Blizzard docs](../api/TargetScript.md#setpreferredgamepadinteracttarget) |
| `SetPreviewPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SetPreviewPrimaryTalentTree) |
| `SetPrimaryTalentTree` | · | · | ✓ | ✓ | ✓ | `SetPrimaryTalentTree(talentTabId)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setprimarytalenttree) |
| `SetPVPRoles` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetPVPRoles(tank, healer, dps)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetPVPRoles) · [Wowpedia notes](../../docs/wowpedia/S.md#setpvproles) |
| `SetRaidDifficultyID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidDifficultyID(difficultyID, force)` | [Blizzard docs](../api/Instance.md#setraiddifficultyid) |
| `SetRaidProfileOption` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidProfileOption(profile, optionName, value)` | Forever client 1.60.1 (71346): `SetRaidProfileOption("profile", "optionName", value)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidProfileOption) |
| `SetRaidProfileSavedPosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidProfileSavedPosition(profile, isDynamic, topPoint, topOffset, bottomPoint, bottomOffset, leftPoint, leftOffset)` | Forever client 1.60.1 (71346): `SetRaidProfileSavedPosition("profile", isDynamic, "topPoint", topOffset, "bottomPoint", bottomOffset, "leftPoint", leftOffset)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidProfileSavedPosition) |
| `SetRaidSubgroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidSubgroup(index, subgroup)` | Forever client 1.60.1 (71346): `SetRaidSubgroup(index, subgroup)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetRaidSubgroup) · [Wowpedia notes](../../docs/wowpedia/S.md#setraidsubgroup) |
| `SetRaidTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetRaidTarget(target, userIndex)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · [Blizzard docs](../api/RaidMarkers.md#setraidtarget) |
| `SetSavedInstanceExtend` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSavedInstanceExtend(index, extend)` | Forever client 1.60.1 (71346): `SetSavedInstanceExtend(index, extend)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSavedInstanceExtend) |
| `setsecurehookforbidden` | ✓ | ✓ | ✓ | ✓ | ✓ | `setsecurehookforbidden()` | Forever client 1.60.1 (71346): `setsecurehookforbidden(function)` · [wiki](https://warcraft.wiki.gg/wiki/API_setsecurehookforbidden) |
| `SetSelectedArtifact` | ✓ | ✓ | · | · | ✓ | `SetSelectedArtifact(raceIndex, index?)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedArtifact) · [Wowpedia notes](../../docs/wowpedia/S.md#setselectedartifact) |
| `SetSelectedAuctionItem` | · | · | ✓ | ✓ | ✓ | `SetSelectedAuctionItem(type, index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setselectedauctionitem) |
| `SetSelectedDisplayChannel` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedDisplayChannel(channelID)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedDisplayChannel) |
| `SetSelectedFaction` | · | · | ✓ | ✓ | ✓ | `SetSelectedFaction(self.index);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:144`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedFaction) |
| `SetSelectedScreenResolutionIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedScreenResolutionIndex(integerIndex)` | Forever client 1.60.1 (71346): `SetSelectedScreenResolutionIndex(integer index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedScreenResolutionIndex) |
| `SetSelectedSkill` | · | · | ✓ | ✓ | ✓ | `SetSelectedSkill(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setselectedskill) |
| `SetSelectedWarGameType` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSelectedWarGameType(index)` | Forever client 1.60.1 (71346): `SetSelectedWarGameType(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSelectedWarGameType) |
| `SetSendMailCOD` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailCOD(amount)` | Forever client 1.60.1 (71346): `SetSendMailCOD(amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailCOD) |
| `SetSendMailMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailMoney(amount)` | Forever client 1.60.1 (71346): `SetSendMailMoney(amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailMoney) |
| `SetSendMailShowing` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSendMailShowing(shown)` | Forever client 1.60.1 (71346): `SetSendMailShowing(bool)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSendMailShowing) |
| `SetSpecialization` | · | · | ✓ | ✓ | ✓ | `SetSpecialization(specIndex [, isPet])` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setspecialization) |
| `SetSpellbookPetAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetSpellbookPetAction(slot, target)` | Forever client 1.60.1 (71346): `SetSpellbookPetAction(slot, target)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetSpellbookPetAction) |
| `SetSuperTrackedQuestID` | · | · | ✓ | ✓ | ✓ | `C_SuperTrack.SetSuperTrackedQuestID(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setsupertrackedquestid) |
| `settablesecurity` | ✓ | ✓ | · | · | · | `settablesecurity(table, option)` | [Blizzard docs](../api/FrameScript.md#settablesecurity) |
| `SetTableSecurityOption` | · | · | ✓ | ✓ | ✓ | `SetTableSecurityOption(table, option)` | [Blizzard docs](../api/FrameScript.md#settablesecurityoption) |
| `SetTaxiBenchmarkMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTaxiBenchmarkMode(enable)` | [Blizzard docs](../api/PlayerScript.md#settaxibenchmarkmode) |
| `SetTaxiMap` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTaxiMap(texture)` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTaxiMap) · [Wowpedia notes](../../docs/wowpedia/S.md#settaximap) |
| `SetTradeCurrency` | ✓ | ✓ | · | · | · | `SetTradeCurrency(type, amount)` | Forever client 1.60.1 (71346): `SetTradeCurrency(type, amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeCurrency) |
| `SetTradeSkillInvSlotFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillInvSlotFilter(slotIndex, onOff{, exclusive} )` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#settradeskillinvslotfilter) |
| `SetTradeSkillItemLevelFilter` | · | · | ✓ | ✓ | ✓ | `nil = SetTradeSkillItemLevelFilter(minLevel, maxLevel)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#settradeskillitemlevelfilter) |
| `SetTradeSkillItemNameFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillItemNameFilter("");	--In case they are switching from an inspect WITH a filter directly to their own without.` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:236`) · [wiki](https://warcraft.wiki.gg/wiki/API_SetTradeSkillItemNameFilter) |
| `SetTradeSkillSubClassFilter` | · | · | ✓ | ✓ | ✓ | `SetTradeSkillSubClassFilter(slotIndex, onOff{, exclusive})` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#settradeskillsubclassfilter) |
| `SetTrainerServiceTypeFilter` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTrainerServiceTypeFilter(type, enable, exclusive)` | Forever client 1.60.1 (71346): `SetTrainerServiceTypeFilter(type (string), on/off (bool) [, exclusive])` · [wiki](https://warcraft.wiki.gg/wiki/API_SetTrainerServiceTypeFilter) · [Wowpedia notes](../../docs/wowpedia/S.md#settrainerservicetypefilter) |
| `SetTurnEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetTurnEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_SetTurnEnabled) · [Wowpedia notes](../../docs/wowpedia/S.md#setturnenabled) |
| `SetUIVisibility` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetUIVisibility(visible)` | [Blizzard docs](../api/GameUI.md#setuivisibility) |
| `SetUnitCursorTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasCursor = SetUnitCursorTexture(textureObject, unit, style?, includeLowPriority?, preferGamepadIcon?)` | [Blizzard docs](../api/Unit.md#setunitcursortexture) |
| `SetupFullscreenScale` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetupFullscreenScale(frame)` | Forever client 1.60.1 (71346): `SetupFullscreenScale(frame)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetupFullscreenScale) · [Wowpedia notes](../../docs/wowpedia/S.md#setupfullscreenscale) |
| `SetView` | ✓ | ✓ | ✓ | ✓ | ✓ | `SetView(viewIndex)` | Forever client 1.60.1 (71346): `SetView(viewModeIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_SetView) · [Wowpedia notes](../../docs/wowpedia/S.md#setview) |
| `SetWatchedFactionIndex` | · | · | ✓ | ✓ | ✓ | `SetWatchedFactionIndex(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#setwatchedfactionindex) |
| `ShiftQuestWatches` | · | · | ✓ | ✓ | ✓ | `ShiftQuestWatches(id1, id2)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#shiftquestwatches) |
| `ShouldDisplayRaidRolesInSocialFrame` | ✓ | ✓ | · | · | · | `result = ShouldDisplayRaidRolesInSocialFrame()` | [Blizzard docs](../api/PlayerScript.md#shoulddisplayraidrolesinsocialframe) |
| `ShouldDisplayStoryModeTooltipInSocialFrame` | ✓ | ✓ | · | · | · | `result = ShouldDisplayStoryModeTooltipInSocialFrame()` | [Blizzard docs](../api/PlayerScript.md#shoulddisplaystorymodetooltipinsocialframe) |
| `ShouldKnowUnitHealth` | · | · | ✓ | ✓ | ✓ | `shouldKnowUnitHealth = ShouldKnowUnitHealth(unit)` | [Blizzard docs](../api/Unit.md#shouldknowunithealth) |
| `ShouldShowExpansionUpgradeBanner` | ✓ | ✓ | · | · | · | `showUpgradeBanner = ShouldShowExpansionUpgradeBanner()` | [Blizzard docs](../api/Expansion.md#shouldshowexpansionupgradebanner) |
| `ShouldShowIslandsWeeklyPOI` | ✓ | ✓ | · | · | · | `result = ShouldShowIslandsWeeklyPOI()` | [Blizzard docs](../api/PlayerScript.md#shouldshowislandsweeklypoi) |
| `ShouldShowSpecialSplashScreen` | ✓ | ✓ | · | · | · | `result = ShouldShowSpecialSplashScreen()` | [Blizzard docs](../api/PlayerScript.md#shouldshowspecialsplashscreen) |
| `ShowBuybackSellCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowBuybackSellCursor(index)` | Forever client 1.60.1 (71346): `ShowBuybackSellCursor(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_ShowBuybackSellCursor) |
| `ShowCloak` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowCloak(show)` | [Blizzard docs](../api/PlayerScript.md#showcloak) |
| `ShowHelm` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowHelm(show)` | [Blizzard docs](../api/PlayerScript.md#showhelm) |
| `ShowingCloak` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ShowingCloak()` | [Blizzard docs](../api/PlayerScript.md#showingcloak) |
| `ShowingHelm` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = ShowingHelm()` | [Blizzard docs](../api/PlayerScript.md#showinghelm) |
| `ShowInventorySellCursor` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_ShowInventorySellCursor) |
| `ShowQuestComplete` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowQuestComplete(questID)` | Forever client 1.60.1 (71346): `ShowQuestComplete(questID)` · [wiki](https://warcraft.wiki.gg/wiki/API_ShowQuestComplete) · [Wowpedia notes](../../docs/wowpedia/S.md#showquestcomplete) |
| `ShowQuestOffer` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowQuestOffer(index)` | Forever client 1.60.1 (71346): `ShowQuestOffer(questID)` · [wiki](https://warcraft.wiki.gg/wiki/API_ShowQuestOffer) |
| `ShowRepairCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `ShowRepairCursor()` | [wiki](https://warcraft.wiki.gg/wiki/API_ShowRepairCursor) · [Wowpedia notes](../../docs/wowpedia/S.md#showrepaircursor) |
| `SignPetition` | ✓ | ✓ | ✓ | ✓ | ✓ | `SignPetition()` | [wiki](https://warcraft.wiki.gg/wiki/API_SignPetition) · [Wowpedia notes](../../docs/wowpedia/S.md#signpetition) |
| `SimulateMouseClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseClick(button)` | [Blizzard docs](../api/Input.md#simulatemouseclick) |
| `SimulateMouseDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseDown(button)` | [Blizzard docs](../api/Input.md#simulatemousedown) |
| `SimulateMouseUp` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseUp(button)` | [Blizzard docs](../api/Input.md#simulatemouseup) |
| `SimulateMouseWheel` | ✓ | ✓ | ✓ | ✓ | ✓ | `SimulateMouseWheel(delta)` | [Blizzard docs](../api/Input.md#simulatemousewheel) |
| `SitStandOrDescendStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `SitStandOrDescendStart()` | [Blizzard docs](../api/PlayerScript.md#sitstandordescendstart) |
| `SocketInventoryItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SocketInventoryItem(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_SocketInventoryItem) |
| `SocketItemToArtifact` | ✓ | ✓ | · | · | ✓ | `keystoneAdded = SocketItemToArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_SocketItemToArtifact) · [Wowpedia notes](../../docs/wowpedia/S.md#socketitemtoartifact) |
| `SolveArtifact` | ✓ | ✓ | · | · | ✓ | `SolveArtifact()` | [wiki](https://warcraft.wiki.gg/wiki/API_SolveArtifact) |
| `SortArenaTeamRoster` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_SortArenaTeamRoster) |
| `SortAuctionApplySort` | · | · | ✓ | ✓ | ✓ | `SortAuctionApplySort(sortTable);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:581`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionApplySort) |
| `SortAuctionClearSort` | · | · | ✓ | ✓ | ✓ | `SortAuctionClearSort(sortTable);` | inferred from Blizzard UI (Era `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:546`) · [wiki](https://warcraft.wiki.gg/wiki/API_SortAuctionClearSort) |
| `SortAuctionItems` | · | · | ✓ | ✓ | ✓ | `SortAuctionItems(type, sort)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#sortauctionitems) |
| `SortAuctionSetSort` | · | · | ✓ | ✓ | ✓ | `SortAuctionSetSort(type, column, reverse)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#sortauctionsetsort) |
| `SortBattlefieldScoreData` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortBattlefieldScoreData(type)` | Forever client 1.60.1 (71346): `SortBattlefieldScoreData("type")` · [wiki](https://warcraft.wiki.gg/wiki/API_SortBattlefieldScoreData) |
| `SortBGList` | ✓ | ✓ | · | · | ✓ | `unk = SortBGList()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortBGList) |
| `SortGuildRoster` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortGuildRoster(sortType)` | Forever client 1.60.1 (71346): `SortGuildRoster("type")` · [wiki](https://warcraft.wiki.gg/wiki/API_SortGuildRoster) · [Wowpedia notes](../../docs/wowpedia/S.md#sortguildroster) |
| `SortGuildTradeSkill` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortGuildTradeSkill(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_SortGuildTradeSkill) |
| `SortQuests` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortQuests()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortQuests) |
| `SortQuestSortTypes` | ✓ | ✓ | ✓ | ✓ | ✓ | `SortQuestSortTypes()` | [wiki](https://warcraft.wiki.gg/wiki/API_SortQuestSortTypes) |
| `SortQuestWatches` | · | · | ✓ | ✓ | ✓ | `changed = SortQuestWatches()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#sortquestwatches) |
| `Sound_ChatSystem_GetInputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetInputDriverNameByIndex(InputDriverIndex)` | Forever client 1.60.1 (71346): `Sound_ChatSystem_GetInputDriverNameByIndex(InputDriverIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetInputDriverNameByIndex) |
| `Sound_ChatSystem_GetNumInputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetNumInputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetNumInputDrivers) |
| `Sound_ChatSystem_GetNumOutputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetNumOutputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetNumOutputDrivers) |
| `Sound_ChatSystem_GetOutputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_ChatSystem_GetOutputDriverNameByIndex(OutputDriverIndex)` | Forever client 1.60.1 (71346): `Sound_ChatSystem_GetOutputDriverNameByIndex(OutputDriverIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_Sound_ChatSystem_GetOutputDriverNameByIndex) |
| `Sound_GameSystem_GetInputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetInputDriverNameByIndex(InputDriverIndex)` | Forever client 1.60.1 (71346): `Sound_GameSystem_GetInputDriverNameByIndex(InputDriverIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetInputDriverNameByIndex) |
| `Sound_GameSystem_GetNumInputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetNumInputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetNumInputDrivers) |
| `Sound_GameSystem_GetNumOutputDrivers` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetNumOutputDrivers()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetNumOutputDrivers) |
| `Sound_GameSystem_GetOutputDriverNameByIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_GetOutputDriverNameByIndex(OutputDriverIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_GetOutputDriverNameByIndex) |
| `Sound_GameSystem_RestartSoundSystem` | ✓ | ✓ | ✓ | ✓ | ✓ | `Sound_GameSystem_RestartSoundSystem()` | [wiki](https://warcraft.wiki.gg/wiki/API_Sound_GameSystem_RestartSoundSystem) |
| `SpellCancelQueuedSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCancelQueuedSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCancelQueuedSpell) |
| `SpellCanTargetGarrisonFollower` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonFollower()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonFollower) |
| `SpellCanTargetGarrisonFollowerAbility` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonFollowerAbility()` | Forever client 1.60.1 (71346): `SpellCanTargetGarrisonFollowerAbility(followerID, garrAbilityID)` · [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonFollowerAbility) |
| `SpellCanTargetGarrisonMission` | ✓ | ✓ | · | · | · | `SpellCanTargetGarrisonMission()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetGarrisonMission) |
| `SpellCanTargetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCanTargetItem()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetItem) |
| `SpellCanTargetItemID` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellCanTargetItemID()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetItemID) |
| `SpellCanTargetQuest` | ✓ | ✓ | · | · | · | `SpellCanTargetQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetQuest) |
| `SpellCanTargetUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `canTarget = SpellCanTargetUnit(unit)` | Forever client 1.60.1 (71346): `SpellCanTargetUnit("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_SpellCanTargetUnit) · [Wowpedia notes](../../docs/wowpedia/S.md#spellcantargetunit) |
| `SpellHasRange` | · | · | ✓ | ✓ | ✓ | `SpellHasRange(spellID/name) = C_Spell.SpellHasRange(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:44`) · [wiki](https://warcraft.wiki.gg/wiki/API_SpellHasRange) |
| `SpellIsTargeting` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTargeting = SpellIsTargeting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellIsTargeting) · [Wowpedia notes](../../docs/wowpedia/S.md#spellistargeting) |
| `SpellStopCasting` | ✓ | ✓ | ✓ | ✓ | ✓ | `stopped = SpellStopCasting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellStopCasting) · [Wowpedia notes](../../docs/wowpedia/S.md#spellstopcasting) |
| `SpellStopTargeting` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellStopTargeting()` | [wiki](https://warcraft.wiki.gg/wiki/API_SpellStopTargeting) · [Wowpedia notes](../../docs/wowpedia/S.md#spellstoptargeting) |
| `SpellTargetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellTargetItem(item)` | **Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon** · Forever client 1.60.1 (71346): `SpellTargetItem(itemID/"name"/"itemlink")` · [wiki](https://warcraft.wiki.gg/wiki/API_SpellTargetItem) |
| `SpellTargetUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `SpellTargetUnit(unit)` | Forever client 1.60.1 (71346): `SpellTargetUnit("unit")` · [wiki](https://warcraft.wiki.gg/wiki/API_SpellTargetUnit) · [Wowpedia notes](../../docs/wowpedia/S.md#spelltargetunit) |
| `SplashFrameCanBeShown` | ✓ | ✓ | · | · | · | `result = SplashFrameCanBeShown()` | [Blizzard docs](../api/PlayerScript.md#splashframecanbeshown) |
| `SplitGuildBankItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `SplitGuildBankItem(tab, slot, amount)` | Forever client 1.60.1 (71346): `SplitGuildBankItem(tab, slot, amount)` · [wiki](https://warcraft.wiki.gg/wiki/API_SplitGuildBankItem) |
| `StartAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartAttack(name, exactMatch)` | [Blizzard docs](../api/PlayerScript.md#startattack) |
| `StartAuction` | · | · | ✓ | ✓ | ✓ | `StartAuction(minBid, buyoutPrice, runTime, stackSize, numStacks)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#startauction) |
| `StartAutoRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartAutoRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartAutoRun) |
| `StartDuel` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartDuel(unit)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartDuel) · [Wowpedia notes](../../docs/wowpedia/S.md#startduel) |
| `StartSoloShuffleWarGameByName` | ✓ | ✓ | · | · | · | `StartSoloShuffleWarGameByName()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSoloShuffleWarGameByName) |
| `StartSpectatorSoloShuffleWarGame` | ✓ | ✓ | · | · | · | `StartSpectatorSoloShuffleWarGame()` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSpectatorSoloShuffleWarGame) |
| `StartSpectatorWarGame` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartSpectatorWarGame(target1, target2, size, area, isTournamentMode)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartSpectatorWarGame) |
| `StartWarGame` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartWarGame(target, name, isTournament)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartWarGame) |
| `StartWarGameByName` | ✓ | ✓ | ✓ | ✓ | ✓ | `StartWarGameByName(msg)` | [wiki](https://warcraft.wiki.gg/wiki/API_StartWarGameByName) |
| `StopAttack` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopAttack()` | [Blizzard docs](../api/PlayerScript.md#stopattack) |
| `StopAutoRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopAutoRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopAutoRun) |
| `StopCinematic` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopCinematic()` | [Blizzard docs](../api/Cinematic.md#stopcinematic) |
| `StopMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopMacro()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopMacro) |
| `StopMusic` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopMusic()` | [wiki](https://warcraft.wiki.gg/wiki/API_StopMusic) · [Wowpedia notes](../../docs/wowpedia/S.md#stopmusic) |
| `StopSound` | ✓ | ✓ | ✓ | ✓ | ✓ | `StopSound(soundHandle, fadeoutTime?)` | Forever client 1.60.1 (71346): `StopSound(soundHandleID, [optional: fadeout time in ms])` · [wiki](https://warcraft.wiki.gg/wiki/API_StopSound) · [Wowpedia notes](../../docs/wowpedia/S.md#stopsound) |
| `StopTradeSkillRepeat` | · | · | ✓ | ✓ | ✓ | `StopTradeSkillRepeat()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/S.md#stoptradeskillrepeat) |
| `StoreSecureReference` | ✓ | ✓ | ✓ | ✓ | ✓ | `StoreSecureReference(name, obj)` | Forever client 1.60.1 (71346): `StoreSecureReference("name", obj)` · [wiki](https://warcraft.wiki.gg/wiki/API_StoreSecureReference) |
| `StrafeLeftStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeLeftStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeLeftStart) · [Wowpedia notes](../../docs/wowpedia/S.md#strafeleftstart) |
| `StrafeLeftStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeLeftStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeLeftStop) · [Wowpedia notes](../../docs/wowpedia/S.md#strafeleftstop) |
| `StrafeRightStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeRightStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeRightStart) · [Wowpedia notes](../../docs/wowpedia/S.md#straferightstart) |
| `StrafeRightStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `StrafeRightStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_StrafeRightStop) · [Wowpedia notes](../../docs/wowpedia/S.md#straferightstop) |
| `Stuck` | ✓ | ✓ | ✓ | ✓ | ✓ | `Stuck()` | [Blizzard docs](../api/PlayerScript.md#stuck) |
| `SubmitRequiredGuildRename` | ✓ | ✓ | ✓ | ✓ | ✓ | `SubmitRequiredGuildRename()` | [wiki](https://warcraft.wiki.gg/wiki/API_SubmitRequiredGuildRename) |
| `SummonRandomCritter` | ✓ | ✓ | · | · | · | `SummonRandomCritter()` | [wiki](https://warcraft.wiki.gg/wiki/API_SummonRandomCritter) · [Wowpedia notes](../../docs/wowpedia/S.md#summonrandomcritter) |
| `SupportsClipCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `supportsClipCursor = SupportsClipCursor()` | [Blizzard docs](../api/Build.md#supportsclipcursor) |
| `SurrenderArena` | ✓ | ✓ | · | · | · | `SurrenderArena()` | [wiki](https://warcraft.wiki.gg/wiki/API_SurrenderArena) |
| `SwapRaidSubgroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwapRaidSubgroup(index1, index2)` | Forever client 1.60.1 (71346): `SwapRaidSubgroup(index1, index2)` · [wiki](https://warcraft.wiki.gg/wiki/API_SwapRaidSubgroup) · [Wowpedia notes](../../docs/wowpedia/S.md#swapraidsubgroup) |
| `SwapToGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwapToGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_SwapToGlobalEnvironment) |
| `SwitchAchievementSearchTab` | ✓ | ✓ | ✓ | ✓ | ✓ | `SwitchAchievementSearchTab(index)` | Forever client 1.60.1 (71346): `SwitchAchievementSearchTab(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_SwitchAchievementSearchTab) |
