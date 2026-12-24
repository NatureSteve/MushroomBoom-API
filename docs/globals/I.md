# Global functions: I

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `import` | ✓ | ✓ | · | · | · | `local FocusFX = import('.ActionBarFocusFX');` | Forever client 1.60.1 (71346): `import(moduleName)` · inferred from Blizzard UI (Forever `Blizzard_GamepadActionBars/ActionBarEditFrame.lua:24`) · [wiki](https://warcraft.wiki.gg/wiki/API_import) |
| `InActiveBattlefield` | · | · | ✓ | ✓ | ✓ | `inBattlefield = InActiveBattlefield()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#inactivebattlefield) |
| `InboxItemCanDelete` | ✓ | ✓ | ✓ | ✓ | ✓ | `canDelete = InboxItemCanDelete(index)` | Forever client 1.60.1 (71346): `InboxItemCanDelete(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_InboxItemCanDelete) · [Wowpedia notes](../../docs/wowpedia/I.md#inboxitemcandelete) |
| `InCinematic` | ✓ | ✓ | ✓ | ✓ | ✓ | `inCinematic = InCinematic()` | [Blizzard docs](../api/Cinematic.md#incinematic) |
| `InCombatLockdown` | ✓ | ✓ | ✓ | ✓ | ✓ | `inLockdown = InCombatLockdown()` | [wiki](https://warcraft.wiki.gg/wiki/API_InCombatLockdown) · [Wowpedia notes](../../docs/wowpedia/I.md#incombatlockdown) |
| `InGuildParty` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGroup, numGuildPresent, numGuildRequired, xpMultiplier = InGuildParty()` | [wiki](https://warcraft.wiki.gg/wiki/API_InGuildParty) · [Wowpedia notes](../../docs/wowpedia/I.md#inguildparty) |
| `InitiateRolePoll` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = InitiateRolePoll()` | [Blizzard docs](../api/UnitRole.md#initiaterolepoll) |
| `InitiateTrade` | ✓ | ✓ | ✓ | ✓ | ✓ | `InitiateTrade(guid)` | [Blizzard docs](../api/PlayerScript.md#initiatetrade) |
| `InRepairMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `inRepairMode = InRepairMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_InRepairMode) · [Wowpedia notes](../../docs/wowpedia/I.md#inrepairmode) |
| `Is64BitClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `is64Bit = Is64BitClient()` | [Blizzard docs](../api/Build.md#is64bitclient) |
| `IsAccountSecured` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsAccountSecured()` | [Blizzard docs](../api/PlayerScript.md#isaccountsecured) |
| `IsAchievementEligible` | ✓ | ✓ | ✓ | ✓ | ✓ | `eligible = IsAchievementEligible(achievementID)` | Forever client 1.60.1 (71346): `IsAchievementEligible(achievementID)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsAchievementEligible) · [Wowpedia notes](../../docs/wowpedia/I.md#isachievementeligible) |
| `IsActiveBattlefieldArena` | ✓ | ✓ | ✓ | ✓ | ✓ | `isArena, isRegistered = IsActiveBattlefieldArena()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveBattlefieldArena) · [Wowpedia notes](../../docs/wowpedia/I.md#isactivebattlefieldarena) |
| `IsActiveQuestLegendary` | · | · | ✓ | ✓ | ✓ | `if ( IsActiveQuestLegendary(i) ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/QuestFrame.lua:342`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveQuestLegendary) |
| `IsActiveQuestTrivial` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsActiveQuestTrivial(index)` | Forever client 1.60.1 (71346): `IsActiveQuestTrivial(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveQuestTrivial) |
| `IsAdvancedFlyableArea` | ✓ | ✓ | · | · | · | `result = IsAdvancedFlyableArea()` | [Blizzard docs](../api/PlayerScript.md#isadvancedflyablearea) |
| `IsAllowedToUserTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `allowedToTeleport = IsAllowedToUserTeleport()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsAllowedToUserTeleport) · [Wowpedia notes](../../docs/wowpedia/I.md#isallowedtouserteleport) |
| `IsAltKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsAltKeyDown()` | [Blizzard docs](../api/Input.md#isaltkeydown) |
| `IsArenaSeasonActive` | · | · | ✓ | ✓ | ✓ | `if ( CanJoinAsGroup() and IsArenaSeasonActive()) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaFrame.lua:20`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaSeasonActive) |
| `IsArenaSkirmish` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsArenaSkirmish()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaSkirmish) |
| `IsArenaTeamCaptain` | · | · | ✓ | ✓ | ✓ | `if ( not IsArenaTeamCaptain(PVPTeamDetails.team) ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:412`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaTeamCaptain) |
| `IsArtifactCompletionHistoryAvailable` | ✓ | ✓ | · | · | ✓ | `available = IsArtifactCompletionHistoryAvailable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsArtifactCompletionHistoryAvailable) |
| `IsAtStableMaster` | · | · | ✓ | ✓ | ✓ | `if(IsAtStableMaster()) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/PetStable.lua:44`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsAtStableMaster) |
| `IsAttackSpell` | · | · | ✓ | ✓ | ✓ | `isAttack = IsAttackSpell(spellName)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isattackspell) |
| `IsAuctionSortReversed` | · | · | ✓ | ✓ | ✓ | `sorted = IsAuctionSortReversed(type, sort)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isauctionsortreversed) |
| `IsAutoRepeatSpell` | · | · | ✓ | ✓ | ✓ | `IsAutoRepeatSpell(spellID/name) = C_Spell.IsAutoRepeatSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:114`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsAutoRepeatSpell) |
| `IsAvailableQuestTrivial` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsAvailableQuestTrivial(index)` | Forever client 1.60.1 (71346): `IsAvailableQuestTrivial(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsAvailableQuestTrivial) |
| `IsBattlefieldArena` | · | · | ✓ | ✓ | ✓ | `elseif ( event == "BATTLEFIELDS_SHOW" and not IsBattlefieldArena() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:116`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsBattlefieldArena) |
| `IsBetaBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isBetaBuild = IsBetaBuild()` | [Blizzard docs](../api/Build.md#isbetabuild) |
| `IsBindingForGamePad` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsBindingForGamePad(KEY)` | Forever client 1.60.1 (71346): `IsBindingForGamePad("KEY")` · [wiki](https://warcraft.wiki.gg/wiki/API_IsBindingForGamePad) |
| `IsBNLogin` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsBNLogin()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsBNLogin) |
| `IsBreadcrumbQuest` | ✓ | ✓ | · | · | · | `IsBreadcrumbQuest(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsBreadcrumbQuest) |
| `IsCastingGlyph` | ✓ | ✓ | · | · | · | `IsCastingGlyph()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsCastingGlyph) |
| `IsCemeterySelectionAvailable` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsCemeterySelectionAvailable()` | [Blizzard docs](../api/PlayerScript.md#iscemeteryselectionavailable) |
| `IsChannelModerator` | · | · | ✓ | ✓ | ✓ | `if IsChannelModerator(channel.name) or IsChannelOwner(channel.name) then` | inferred from Blizzard UI (Forever `Blizzard_Channels/Classic/ChannelList.lua:378`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsChannelModerator) |
| `IsChannelOwner` | · | · | ✓ | ✓ | ✓ | `if IsChannelOwner(channel.name) then` | inferred from Blizzard UI (Forever `Blizzard_Channels/Classic/ChannelList.lua:372`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsChannelOwner) |
| `IsCharacterNewlyBoosted` | ✓ | ✓ | ✓ | ✓ | ✓ | `newlyBoosted = IsCharacterNewlyBoosted()` | [Blizzard docs](../api/PlayerScript.md#ischaracternewlyboosted) |
| `IsChatAFK` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsChatAFK()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsChatAFK) |
| `IsChatChannelRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsChatChannelRaid()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsChatChannelRaid) |
| `IsChatDND` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsChatDND()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsChatDND) |
| `IsConsumableSpell` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsConsumableSpell) |
| `IsControlKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsControlKeyDown()` | [Blizzard docs](../api/Input.md#iscontrolkeydown) |
| `IsCpuBound` | ✓ | ✓ | ✓ | ✓ | ✓ | `isCpuBound = IsCpuBound()` | [Blizzard docs](../api/Client.md#iscpubound) |
| `IsCurrentQuestFailed` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsCurrentQuestFailed()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsCurrentQuestFailed) |
| `IsCurrentSpell` | · | · | ✓ | ✓ | ✓ | `isCurrent = IsCurrentSpell(spellID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#iscurrentspell) |
| `IsCursorVisible` | ✓ | ✓ | · | · | · | `visible = IsCursorVisible()` | [Blizzard docs](../api/Input.md#iscursorvisible) |
| `IsDebugBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isDebugBuild = IsDebugBuild()` | [Blizzard docs](../api/Build.md#isdebugbuild) |
| `IsDemonHunterAvailable` | ✓ | ✓ | · | · | · | `available = IsDemonHunterAvailable()` | [Blizzard docs](../api/Expansion.md#isdemonhunteravailable) |
| `IsDisplayChannelModerator` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsDisplayChannelModerator()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsDisplayChannelModerator) |
| `IsDisplayChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsDisplayChannelOwner()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsDisplayChannelOwner) |
| `IsDrivableArea` | ✓ | ✓ | · | · | · | `result = IsDrivableArea()` | [Blizzard docs](../api/PlayerScript.md#isdrivablearea) |
| `IsDualWielding` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsDualWielding()` | [Blizzard docs](../api/PlayerScript.md#isdualwielding) |
| `IsEuropeanNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `enabled = IsEuropeanNumbers()` | [Blizzard docs](../api/Localization.md#iseuropeannumbers) |
| `IsEveryoneAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsEveryoneAssistant()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsEveryoneAssistant) |
| `IsExpansionTrial` | ✓ | ✓ | ✓ | ✓ | ✓ | `isExpansionTrialAccount = IsExpansionTrial()` | [Blizzard docs](../api/Expansion.md#isexpansiontrial) |
| `IsFactionInactive` | · | · | ✓ | ✓ | ✓ | `inactive = IsFactionInactive(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isfactioninactive) |
| `IsFalling` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFalling(unit?)` | [Blizzard docs](../api/Unit.md#isfalling) |
| `IsFishingLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `isFishingLoot = IsFishingLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsFishingLoot) · [Wowpedia notes](../../docs/wowpedia/I.md#isfishingloot) |
| `IsFlyableArea` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFlyableArea()` | [Blizzard docs](../api/PlayerScript.md#isflyablearea) |
| `IsFlying` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFlying(unit?)` | [Blizzard docs](../api/Unit.md#isflying) |
| `IsGamePadCursorControlEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGamePadCursorControlEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGamePadCursorControlEnabled) |
| `IsGamePadFreelookEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGamePadFreelookEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGamePadFreelookEnabled) |
| `IsGlyphFlagSet` | · | · | · | · | ✓ | `flag = IsGlyphFlagSet(filter)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isglyphflagset) |
| `IsGMClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isGM = IsGMClient()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGMClient) · [Wowpedia notes](../../docs/wowpedia/I.md#isgmclient) |
| `IsGraphicsCVarValueSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGraphicsCVarValueSupported()` | Forever client 1.60.1 (71346): `IsGraphicsCVarValueSupported(cvar, optionIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsGraphicsCVarValueSupported) |
| `IsGraphicsSettingValueSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGraphicsSettingValueSupported()` | Forever client 1.60.1 (71346): `IsGraphicsSettingValueSupported(cvar, optionIndex [, isRaid])` · [wiki](https://warcraft.wiki.gg/wiki/API_IsGraphicsSettingValueSupported) |
| `IsGuildLeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsGuildLeader()` | [Blizzard docs](../api/PlayerScript.md#isguildleader) |
| `IsGuildMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `isGuildMember = IsGuildMember(player)` | Forever client 1.60.1 (71346): `IsGuildMember(guid or "unitToken")` · [wiki](https://warcraft.wiki.gg/wiki/API_IsGuildMember) |
| `IsGuildRankAssignmentAllowed` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGuildRankAssignmentAllowed(playerIndex, rankIndex)` | Forever client 1.60.1 (71346): `IsGuildRankAssignmentAllowed(player index, rank index)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsGuildRankAssignmentAllowed) |
| `IsHarmfulSpell` | · | · | ✓ | ✓ | ✓ | `IsHarmfulSpell(spellID/name) = C_Spell.IsSpellHarmful(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:38`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsHarmfulSpell) |
| `IsHelpfulSpell` | · | · | ✓ | ✓ | ✓ | `IsHelpfulSpell(spellID/name) = C_Spell.IsSpellHelpful(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:36`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsHelpfulSpell) |
| `IsInActiveWorldPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInActiveWorldPVP()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInActiveWorldPVP) |
| `IsInArenaTeam` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsInArenaTeam) |
| `IsInAuthenticatedRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInAuthenticatedRank()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInAuthenticatedRank) |
| `IsInCinematicScene` | ✓ | ✓ | ✓ | ✓ | ✓ | `inCinematicScene = IsInCinematicScene()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInCinematicScene) · [Wowpedia notes](../../docs/wowpedia/I.md#isincinematicscene) |
| `IsIndoors` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsIndoors()` | [Blizzard docs](../api/PlayerScript.md#isindoors) |
| `IsInGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGlobalEnvironment) |
| `IsInGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGroup = IsInGroup(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGroup) · [Wowpedia notes](../../docs/wowpedia/I.md#isingroup) |
| `IsInGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsInGuild()` | [Blizzard docs](../api/PlayerScript.md#isinguild) |
| `IsInGuildGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGuildGroup = IsInGuildGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGuildGroup) · [Wowpedia notes](../../docs/wowpedia/I.md#isinguildgroup) |
| `IsInInstance` | ✓ | ✓ | ✓ | ✓ | ✓ | `isInInstance, instanceType = IsInInstance()` | [Blizzard docs](../api/Instance.md#isininstance) |
| `IsInJailersTower` | ✓ | ✓ | · | · | · | `result = IsInJailersTower()` | [Blizzard docs](../api/PlayerScript.md#isinjailerstower) |
| `IsInLFGDungeon` | ✓ | ✓ | ✓ | ✓ | ✓ | `inLFGDungeon = IsInLFGDungeon()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInLFGDungeon) · [Wowpedia notes](../../docs/wowpedia/I.md#isinlfgdungeon) |
| `IsInRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `isInRaid = IsInRaid(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInRaid) · [Wowpedia notes](../../docs/wowpedia/I.md#isinraid) |
| `IsInsane` | ✓ | ✓ | · | · | · | `result = IsInsane()` | [Blizzard docs](../api/PlayerScript.md#isinsane) |
| `IsInScenarioGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInScenarioGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInScenarioGroup) |
| `IsInventoryItemLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLocked = IsInventoryItemLocked(slotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInventoryItemLocked) · [Wowpedia notes](../../docs/wowpedia/I.md#isinventoryitemlocked) |
| `IsInventoryItemProfessionBag` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInventoryItemProfessionBag(unit, slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInventoryItemProfessionBag) |
| `IsItemPreferredArmorType` | ✓ | ✓ | ✓ | ✓ | ✓ | `isItemPreferredArmorType = IsItemPreferredArmorType(itemLocation)` | [Blizzard docs](../api/PlayerScript.md#isitempreferredarmortype) |
| `IsJailersTowerLayerTimeLocked` | ✓ | ✓ | · | · | · | `result = IsJailersTowerLayerTimeLocked(layerLevel)` | [Blizzard docs](../api/PlayerScript.md#isjailerstowerlayertimelocked) |
| `IsKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsKeyDown(keyOrMouseName, excludeBindingState)` | [Blizzard docs](../api/Input.md#iskeydown) |
| `IsKeyRingEnabled` | · | · | ✓ | ✓ | ✓ | `if ( IsKeyRingEnabled() and GetCVarBool("showKeyring") ) then` | inferred from Blizzard UI (Era `Blizzard_ActionBar/Classic/MainMenuBar.lua:145`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsKeyRingEnabled) |
| `IsLeftAltKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsLeftAltKeyDown()` | [Blizzard docs](../api/Input.md#isleftaltkeydown) |
| `IsLeftControlKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsLeftControlKeyDown()` | [Blizzard docs](../api/Input.md#isleftcontrolkeydown) |
| `IsLeftMetaKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsLeftMetaKeyDown()` | [Blizzard docs](../api/Input.md#isleftmetakeydown) |
| `IsLeftShiftKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsLeftShiftKeyDown()` | [Blizzard docs](../api/Input.md#isleftshiftkeydown) |
| `IsLegacyDifficulty` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsLegacyDifficulty(difficultyID)` | [Blizzard docs](../api/Instance.md#islegacydifficulty) |
| `IsLFGComplete` | ✓ | ✓ | ✓ | ✓ | ✓ | `isComplete = IsLFGComplete()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsLFGComplete) · [Wowpedia notes](../../docs/wowpedia/I.md#islfgcomplete) |
| `IsLFGDungeonJoinable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAvailableForAll, isAvailableForPlayer, hideIfNotJoinable, totalGroupSizeRequired = IsLFGDungeonJoinable(dungeonID)` | Forever client 1.60.1 (71346): `IsLFGDungeonJoinable(dungeonID)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsLFGDungeonJoinable) |
| `IsLinuxClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLinux = IsLinuxClient()` | [Blizzard docs](../api/Build.md#islinuxclient) |
| `IsLoggedIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsLoggedIn()` | [Blizzard docs](../api/PlayerScript.md#isloggedin) |
| `IsMacClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isMac = IsMacClient()` | [Blizzard docs](../api/Build.md#ismacclient) |
| `IsMasterLooter` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsMasterLooter()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsMasterLooter) |
| `IsMetaKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsMetaKeyDown()` | [Blizzard docs](../api/Input.md#ismetakeydown) |
| `IsModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `isHeld = IsModifiedClick(action?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsModifiedClick) · [Wowpedia notes](../../docs/wowpedia/I.md#ismodifiedclick) |
| `IsModifierKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsModifierKeyDown()` | [Blizzard docs](../api/Input.md#ismodifierkeydown) |
| `IsMounted` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsMounted()` | [Blizzard docs](../api/PlayerScript.md#ismounted) |
| `IsMouseButtonDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsMouseButtonDown(button?)` | [Blizzard docs](../api/Input.md#ismousebuttondown) |
| `IsMouselooking` | ✓ | ✓ | ✓ | ✓ | ✓ | `isMouseLooking = IsMouselooking()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsMouselooking) · [Wowpedia notes](../../docs/wowpedia/I.md#ismouselooking) |
| `IsMovieLocal` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLocal = IsMovieLocal(movieId)` | [Blizzard docs](../api/Movie.md#ismovielocal) |
| `IsMoviePlayable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isPlayable = IsMoviePlayable(movieId)` | [Blizzard docs](../api/Movie.md#ismovieplayable) |
| `IsMovieReadable` | ✓ | ✓ | · | · | · | `readable = IsMovieReadable(movieId)` | [Blizzard docs](../api/Movie.md#ismoviereadable) |
| `IsOnGroundFloorInJailersTower` | ✓ | ✓ | · | · | · | `result = IsOnGroundFloorInJailersTower()` | [Blizzard docs](../api/PlayerScript.md#isongroundfloorinjailerstower) |
| `IsOnTournamentRealm` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsOnTournamentRealm()` | [Blizzard docs](../api/ConnectionScript.md#isontournamentrealm) |
| `IsOutdoors` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsOutdoors()` | [Blizzard docs](../api/PlayerScript.md#isoutdoors) |
| `IsOutlineModeSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsOutlineModeSupported()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsOutlineModeSupported) |
| `IsOutOfBounds` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsOutOfBounds()` | [Blizzard docs](../api/PlayerScript.md#isoutofbounds) |
| `IsPartyLFG` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPartyLFG()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPartyLFG) |
| `IsPartyWorldPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPartyWorldPVP()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPartyWorldPVP) |
| `IsPassiveSpell` | · | · | ✓ | ✓ | ✓ | `isPassive = IsPassiveSpell(spellId or index, bookType)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#ispassivespell) |
| `IsPendingGlyphRemoval` | ✓ | ✓ | · | · | · | `IsPendingGlyphRemoval()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPendingGlyphRemoval) |
| `IsPetActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPetActive()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPetActive) |
| `IsPetAssistAvailable` | · | · | ✓ | ✓ | ✓ | `if ( IsPetAssistAvailable() and SecureCmdOptionParse(msg) ) then` | inferred from Blizzard UI (Era `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:18`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAssistAvailable) |
| `IsPetAttackAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPetAttackAction(index)` | Forever client 1.60.1 (71346): `IsPetAttackAction(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAttackAction) |
| `IsPetAttackActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `isActive = IsPetAttackActive()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAttackActive) · [Wowpedia notes](../../docs/wowpedia/I.md#ispetattackactive) |
| `IsPlayerAttacking` | · | · | ✓ | ✓ | ✓ | `isAttacking = IsPlayerAttacking(unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isplayerattacking) |
| `IsPlayerInGuildFromGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInGuild = IsPlayerInGuildFromGUID(playerGUID)` | [Blizzard docs](../api/Unit.md#isplayeringuildfromguid) |
| `IsPlayerInWorld` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPlayerInWorld()` | [Blizzard docs](../api/PlayerScript.md#isplayerinworld) |
| `IsPlayerMoving` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPlayerMoving()` | [Blizzard docs](../api/PlayerScript.md#isplayermoving) |
| `IsPlayerNeutral` | ✓ | ✓ | ✓ | ✓ | ✓ | `isNeutral = IsPlayerNeutral()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPlayerNeutral) · [Wowpedia notes](../../docs/wowpedia/I.md#isplayerneutral) |
| `IsPublicBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isPublicBuild = IsPublicBuild()` | [Blizzard docs](../api/Build.md#ispublicbuild) |
| `IsPublicTestClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isPublicTestClient = IsPublicTestClient()` | [Blizzard docs](../api/Build.md#ispublictestclient) |
| `IsPVPTimerRunning` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPVPTimerRunning()` | [Blizzard docs](../api/PlayerScript.md#ispvptimerrunning) |
| `IsQuestCompletable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isQuestCompletable = IsQuestCompletable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestCompletable) · [Wowpedia notes](../../docs/wowpedia/I.md#isquestcompletable) |
| `IsQuestComplete` | · | · | ✓ | ✓ | ✓ | `isComplete = IsQuestComplete(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isquestcomplete) |
| `IsQuestHardWatched` | · | · | ✓ | ✓ | ✓ | `watchType = C_QuestLog.GetQuestWatchType(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isquesthardwatched) |
| `IsQuestIDValidSpellTarget` | ✓ | ✓ | · | · | · | `IsQuestIDValidSpellTarget(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestIDValidSpellTarget) |
| `IsQuestItemHidden` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsQuestItemHidden(index)` | Forever client 1.60.1 (71346): `IsQuestItemHidden(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestItemHidden) |
| `IsQuestLogSpecialItemInRange` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsQuestLogSpecialItemInRange(index, target)` | Forever client 1.60.1 (71346): `IsQuestLogSpecialItemInRange(index [,target])` · [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestLogSpecialItemInRange) |
| `IsQuestSequenced` | ✓ | ✓ | · | · | · | `IsQuestSequenced(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestSequenced) |
| `IsQuestWatched` | · | · | ✓ | ✓ | ✓ | `watchType = C_QuestLog.GetQuestWatchType(questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isquestwatched) |
| `IsRaidMarkerActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRaidMarkerActive(index)` | [Blizzard docs](../api/RaidMarkers.md#israidmarkeractive) |
| `IsRaidMarkerSystemEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `enabled = IsRaidMarkerSystemEnabled()` | [Blizzard docs](../api/RaidMarkers.md#israidmarkersystemenabled) |
| `IsRangedWeapon` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRangedWeapon()` | [Blizzard docs](../api/PlayerScript.md#israngedweapon) |
| `IsRatedBattleground` | · | · | ✓ | ✓ | ✓ | `isRatedBattleground = C_PvP.IsRatedBattleground()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isratedbattleground) |
| `IsResting` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsResting()` | [Blizzard docs](../api/PlayerScript.md#isresting) |
| `IsRestrictedAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRestrictedAccount()` | [Blizzard docs](../api/PlayerScript.md#isrestrictedaccount) |
| `IsRightAltKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightAltKeyDown()` | [Blizzard docs](../api/Input.md#isrightaltkeydown) |
| `IsRightControlKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightControlKeyDown()` | [Blizzard docs](../api/Input.md#isrightcontrolkeydown) |
| `IsRightMetaKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightMetaKeyDown()` | [Blizzard docs](../api/Input.md#isrightmetakeydown) |
| `IsRightShiftKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightShiftKeyDown()` | [Blizzard docs](../api/Input.md#isrightshiftkeydown) |
| `issecrettable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecretOrContentsSecret = issecrettable(table)` | [Blizzard docs](../api/FrameScript.md#issecrettable) |
| `issecretvalue` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecret = issecretvalue(value)` | [Blizzard docs](../api/FrameScript.md#issecretvalue) |
| `issecure` | ✓ | ✓ | ✓ | ✓ | ✓ | `secure = issecure()` | [wiki](https://warcraft.wiki.gg/wiki/API_issecure) · [Wowpedia notes](../../docs/wowpedia/I.md#issecure) |
| `issecurevalue` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecure, taint = issecurevalue(value)` | [wiki](https://warcraft.wiki.gg/wiki/API_issecurevalue) |
| `issecurevariable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecure, taint = issecurevariable(tbl, variable)` | Forever client 1.60.1 (71346): `issecurevariable([table,] "variable")` · [wiki](https://warcraft.wiki.gg/wiki/API_issecurevariable) · [Wowpedia notes](../../docs/wowpedia/I.md#issecurevariable) |
| `IsSelectedSpellBookItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsSelectedSpellBookItem(spellSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSelectedSpellBookItem) |
| `IsServerControlledBackfill` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsServerControlledBackfill()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsServerControlledBackfill) |
| `IsShiftKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsShiftKeyDown()` | [Blizzard docs](../api/Input.md#isshiftkeydown) |
| `IsSpecializationActivateSpell` | ✓ | ✓ | · | · | · | `IsSpecializationActivateSpell()` | Forever client 1.60.1 (71346): `IsSpecializationActivateSpell(spellID)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsSpecializationActivateSpell) |
| `IsSpellClassOrSpec` | ✓ | ✓ | ✓ | ✓ | ✓ | `spec, class = IsSpellClassOrSpec(spellName)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellClassOrSpec) · [Wowpedia notes](../../docs/wowpedia/I.md#isspellclassorspec) |
| `IsSpellHidden` | · | · | ✓ | ✓ | ✓ | `local hidden = GetClassicExpansionLevel() < LE_EXPANSION_WRATH_OF_THE_LICH_KING and slot and IsSpellHidden(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:270`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellHidden) |
| `IsSpellInRange` | · | · | ✓ | ✓ | ✓ | `inRange = IsSpellInRange(spellName, unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isspellinrange) |
| `IsSpellValidForPendingGlyph` | ✓ | ✓ | · | · | ✓ | `IsSpellValidForPendingGlyph(spellID)` | Forever client 1.60.1 (71346): `IsSpellValidForPendingGlyph(spellID)` · [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellValidForPendingGlyph) |
| `IsStealthed` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsStealthed()` | [Blizzard docs](../api/PlayerScript.md#isstealthed) |
| `IsStoryQuest` | ✓ | ✓ | · | · | · | `IsStoryQuest(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsStoryQuest) |
| `IsSubmerged` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsSubmerged(unit?)` | [Blizzard docs](../api/Unit.md#issubmerged) |
| `IsSwimming` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsSwimming(unit?)` | [Blizzard docs](../api/Unit.md#isswimming) |
| `IsTalentSpell` | · | · | ✓ | ✓ | ✓ | `isTalentSpell = IsTalentSpell( spellName or slotIndex, bookType )` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#istalentspell) |
| `IsTargetLoose` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTargetLoose = IsTargetLoose()` | [Blizzard docs](../api/TargetScript.md#istargetloose) |
| `IsTestBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTestBuild = IsTestBuild()` | [Blizzard docs](../api/Build.md#istestbuild) |
| `IsThreatWarningEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsThreatWarningEnabled()` | [Blizzard docs](../api/Threat.md#isthreatwarningenabled) |
| `IsTitleKnown` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsTitleKnown(titleMaskID)` | [Blizzard docs](../api/Title.md#istitleknown) |
| `IsTrackedAchievement` | · | · | ✓ | ✓ | ✓ | `tracked = GetAchievementNumCriteria(achievementID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#istrackedachievement) |
| `IsTradeSkillLinked` | · | · | ✓ | ✓ | ✓ | `isLink, playerName = IsTradeSkillLinked()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#istradeskilllinked) |
| `IsTradeskillTrainer` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTradeskillTrainer = IsTradeskillTrainer()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsTradeskillTrainer) · [Wowpedia notes](../../docs/wowpedia/I.md#istradeskilltrainer) |
| `IsTrainerServiceLearnSpell` | · | · | ✓ | ✓ | ✓ | `isLearnSpell, isPetLearnSpell = IsTrainerServiceLearnSpell(index)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#istrainerservicelearnspell) |
| `IsTrialAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTrialAccount = IsTrialAccount()` | [Blizzard docs](../api/Expansion.md#istrialaccount) |
| `IsTutorialFlagged` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsTutorialFlagged(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsTutorialFlagged) |
| `IsUnitModelReadyForUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `isReady = IsUnitModelReadyForUI(unitToken)` | [Blizzard docs](../api/Unit.md#isunitmodelreadyforui) |
| `IsUnitOnQuest` | · | · | ✓ | ✓ | ✓ | `IsUnitOnQuest(questIndex, unit)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isunitonquest) |
| `IsUnitOnQuestByQuestID` | · | · | ✓ | ✓ | ✓ | `isOnQuest = C_QuestLog.IsUnitOnQuest(unit, questID)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isunitonquestbyquestid) |
| `IsUsableSpell` | · | · | ✓ | ✓ | ✓ | `usable, noMana = IsUsableSpell(spell)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/I.md#isusablespell) |
| `IsUsingFixedTimeStep` | ✓ | ✓ | ✓ | ✓ | ✓ | `isUsingFixedTimeStep = IsUsingFixedTimeStep()` | [Blizzard docs](../api/SystemTime.md#isusingfixedtimestep) |
| `IsUsingGamepad` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsUsingGamepad()` | [Blizzard docs](../api/Input.md#isusinggamepad) |
| `IsUsingLegacyAuctionClient` | · | · | ✓ | ✓ | ✓ | `if IsUsingLegacyAuctionClient() then` | inferred from Blizzard UI (Forever `Blizzard_Game/Classic/EventImplementation.lua:101`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsUsingLegacyAuctionClient) |
| `IsUsingMouse` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsUsingMouse()` | [Blizzard docs](../api/Input.md#isusingmouse) |
| `IsUsingVehicleControls` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsUsingVehicleControls()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsUsingVehicleControls) |
| `IsVehicleAimAngleAdjustable` | ✓ | ✓ | · | · | ✓ | `adjustable = IsVehicleAimAngleAdjustable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsVehicleAimAngleAdjustable) |
| `IsVehicleAimPowerAdjustable` | ✓ | ✓ | · | · | ✓ | `adjustable = IsVehicleAimPowerAdjustable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsVehicleAimPowerAdjustable) |
| `IsVeteranTrialAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `isVeteranTrialAccount = IsVeteranTrialAccount()` | [Blizzard docs](../api/Expansion.md#isveterantrialaccount) |
| `IsWargame` | ✓ | ✓ | ✓ | ✓ | ✓ | `isWargame = IsWargame()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsWargame) · [Wowpedia notes](../../docs/wowpedia/I.md#iswargame) |
| `IsWindowsClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isWindows = IsWindowsClient()` | [Blizzard docs](../api/Build.md#iswindowsclient) |
| `IsXPUserDisabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsXPUserDisabled()` | [Blizzard docs](../api/PlayerScript.md#isxpuserdisabled) |
| `ItemAddedToArtifact` | ✓ | ✓ | · | · | ✓ | `added = ItemAddedToArtifact(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemAddedToArtifact) |
| `ItemCanTargetGarrisonFollowerAbility` | ✓ | ✓ | · | · | · | `ItemCanTargetGarrisonFollowerAbility()` | Forever client 1.60.1 (71346): `ItemCanTargetGarrisonFollowerAbility(followerID, garrAbilityID)` · [wiki](https://warcraft.wiki.gg/wiki/API_ItemCanTargetGarrisonFollowerAbility) |
| `ItemTextGetCreator` | ✓ | ✓ | ✓ | ✓ | ✓ | `creatorName = ItemTextGetCreator()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetCreator) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextgetcreator) |
| `ItemTextGetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `textName = ItemTextGetItem()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetItem) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextgetitem) |
| `ItemTextGetMaterial` | ✓ | ✓ | ✓ | ✓ | ✓ | `materialName = ItemTextGetMaterial()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetMaterial) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextgetmaterial) |
| `ItemTextGetPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `pageNum = ItemTextGetPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetPage) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextgetpage) |
| `ItemTextGetText` | ✓ | ✓ | ✓ | ✓ | ✓ | `pageBody = ItemTextGetText()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetText) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextgettext) |
| `ItemTextHasNextPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasNext = ItemTextHasNextPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextHasNextPage) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtexthasnextpage) |
| `ItemTextIsFullPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextIsFullPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextIsFullPage) |
| `ItemTextNextPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextNextPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextNextPage) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextnextpage) |
| `ItemTextPrevPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextPrevPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextPrevPage) · [Wowpedia notes](../../docs/wowpedia/I.md#itemtextprevpage) |
