# Global functions: I

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `import` | ✓ | · | · | · | · | `local FocusFX = import('.ActionBarFocusFX');` | inferred from Blizzard UI (Forever `Blizzard_GamepadActionBars/ActionBarEditFrame.lua:24`) · [wiki](https://warcraft.wiki.gg/wiki/API_import) |
| `InActiveBattlefield` | · | · | ✓ | ✓ | ✓ | `local overridePartyType = (InActiveBattlefield() and IsInRaid() and IsInGroup(LE_PARTY_CATEGORY_HOME)) and LE_PARTY_CATEGORY_HOME or nil;` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/UnitPositionFrameTemplates.lua:277`) · [wiki](https://warcraft.wiki.gg/wiki/API_InActiveBattlefield) |
| `InboxItemCanDelete` | ✓ | ✓ | ✓ | ✓ | ✓ | `canDelete = InboxItemCanDelete(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_InboxItemCanDelete) |
| `InCinematic` | ✓ | ✓ | ✓ | ✓ | ✓ | `inCinematic = InCinematic()` | [Blizzard docs](../api/Cinematic.md#incinematic) |
| `InCombatLockdown` | ✓ | ✓ | ✓ | ✓ | ✓ | `inLockdown = InCombatLockdown()` | [wiki](https://warcraft.wiki.gg/wiki/API_InCombatLockdown) |
| `InGuildParty` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGroup, numGuildPresent, numGuildRequired, xpMultiplier = InGuildParty()` | [wiki](https://warcraft.wiki.gg/wiki/API_InGuildParty) |
| `InitiateRolePoll` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = InitiateRolePoll()` | [Blizzard docs](../api/UnitRole.md#initiaterolepoll) |
| `InitiateTrade` | ✓ | ✓ | ✓ | ✓ | ✓ | `InitiateTrade(guid)` | [Blizzard docs](../api/PlayerScript.md#initiatetrade) |
| `InRepairMode` | ✓ | ✓ | ✓ | ✓ | ✓ | `inRepairMode = InRepairMode()` | [wiki](https://warcraft.wiki.gg/wiki/API_InRepairMode) |
| `Is64BitClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `is64Bit = Is64BitClient()` | [Blizzard docs](../api/Build.md#is64bitclient) |
| `IsAccountSecured` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsAccountSecured()` | [Blizzard docs](../api/PlayerScript.md#isaccountsecured) |
| `IsAchievementEligible` | ✓ | ✓ | ✓ | ✓ | ✓ | `eligible = IsAchievementEligible(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsAchievementEligible) |
| `IsActiveBattlefieldArena` | ✓ | ✓ | ✓ | ✓ | ✓ | `isArena, isRegistered = IsActiveBattlefieldArena()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveBattlefieldArena) |
| `IsActiveQuestLegendary` | · | · | ✓ | ✓ | ✓ | `if ( IsActiveQuestLegendary(i) ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/QuestFrame.lua:342`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveQuestLegendary) |
| `IsActiveQuestTrivial` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsActiveQuestTrivial(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsActiveQuestTrivial) |
| `IsAdvancedFlyableArea` | ✓ | ✓ | · | · | · | `result = IsAdvancedFlyableArea()` | [Blizzard docs](../api/PlayerScript.md#isadvancedflyablearea) |
| `IsAllowedToUserTeleport` | ✓ | ✓ | ✓ | ✓ | ✓ | `allowedToTeleport = IsAllowedToUserTeleport()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsAllowedToUserTeleport) |
| `IsAltKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsAltKeyDown()` | [Blizzard docs](../api/Input.md#isaltkeydown) |
| `IsArenaSeasonActive` | · | · | ✓ | ✓ | ✓ | `if ( CanJoinAsGroup() and IsArenaSeasonActive()) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaFrame.lua:20`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaSeasonActive) |
| `IsArenaSkirmish` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsArenaSkirmish()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaSkirmish) |
| `IsArenaTeamCaptain` | · | · | ✓ | ✓ | ✓ | `if ( not IsArenaTeamCaptain(PVPTeamDetails.team) ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:412`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsArenaTeamCaptain) |
| `IsArtifactCompletionHistoryAvailable` | ✓ | ✓ | · | · | ✓ | `available = IsArtifactCompletionHistoryAvailable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsArtifactCompletionHistoryAvailable) |
| `IsAtStableMaster` | · | · | ✓ | ✓ | ✓ | `if(IsAtStableMaster()) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Wrath/PetStable.lua:44`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsAtStableMaster) |
| `IsAttackSpell` | · | · | ✓ | ✓ | ✓ | `IsAttackSpell(spellName) = C_Spell.IsAutoAttackSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:108`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsAttackSpell) |
| `IsAuctionSortReversed` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsAuctionSortReversed) |
| `IsAutoRepeatSpell` | · | · | ✓ | ✓ | ✓ | `IsAutoRepeatSpell(spellID/name) = C_Spell.IsAutoRepeatSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:114`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsAutoRepeatSpell) |
| `IsAvailableQuestTrivial` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsAvailableQuestTrivial(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsAvailableQuestTrivial) |
| `IsBattlefieldArena` | · | · | ✓ | ✓ | ✓ | `elseif ( event == "BATTLEFIELDS_SHOW" and not IsBattlefieldArena() ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:116`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsBattlefieldArena) |
| `IsBetaBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isBetaBuild = IsBetaBuild()` | [Blizzard docs](../api/Build.md#isbetabuild) |
| `IsBindingForGamePad` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsBindingForGamePad(KEY)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsBindingForGamePad) |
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
| `IsCurrentSpell` | · | · | ✓ | ✓ | ✓ | `IsCurrentSpell(spellID/name) = C_Spell.IsCurrentSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:115`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsCurrentSpell) |
| `IsCursorVisible` | ✓ | · | · | · | · | `visible = IsCursorVisible()` | [Blizzard docs](../api/Input.md#iscursorvisible) |
| `IsDebugBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isDebugBuild = IsDebugBuild()` | [Blizzard docs](../api/Build.md#isdebugbuild) |
| `IsDemonHunterAvailable` | ✓ | ✓ | · | · | · | `available = IsDemonHunterAvailable()` | [Blizzard docs](../api/Expansion.md#isdemonhunteravailable) |
| `IsDisplayChannelModerator` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsDisplayChannelModerator()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsDisplayChannelModerator) |
| `IsDisplayChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsDisplayChannelOwner()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsDisplayChannelOwner) |
| `IsDrivableArea` | ✓ | ✓ | · | · | · | `result = IsDrivableArea()` | [Blizzard docs](../api/PlayerScript.md#isdrivablearea) |
| `IsDualWielding` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsDualWielding()` | [Blizzard docs](../api/PlayerScript.md#isdualwielding) |
| `IsEuropeanNumbers` | ✓ | ✓ | ✓ | ✓ | ✓ | `enabled = IsEuropeanNumbers()` | [Blizzard docs](../api/Localization.md#iseuropeannumbers) |
| `IsEveryoneAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsEveryoneAssistant()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsEveryoneAssistant) |
| `IsExpansionTrial` | ✓ | ✓ | ✓ | ✓ | ✓ | `isExpansionTrialAccount = IsExpansionTrial()` | [Blizzard docs](../api/Expansion.md#isexpansiontrial) |
| `IsFactionInactive` | · | · | ✓ | ✓ | ✓ | `if ( IsFactionInactive(factionIndex) ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:112`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsFactionInactive) |
| `IsFalling` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFalling(unit?)` | [Blizzard docs](../api/Unit.md#isfalling) |
| `IsFishingLoot` | ✓ | ✓ | ✓ | ✓ | ✓ | `isFishingLoot = IsFishingLoot()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsFishingLoot) |
| `IsFlyableArea` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFlyableArea()` | [Blizzard docs](../api/PlayerScript.md#isflyablearea) |
| `IsFlying` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsFlying(unit?)` | [Blizzard docs](../api/Unit.md#isflying) |
| `IsGamePadCursorControlEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGamePadCursorControlEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGamePadCursorControlEnabled) |
| `IsGamePadFreelookEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGamePadFreelookEnabled()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGamePadFreelookEnabled) |
| `IsGlyphFlagSet` | · | · | · | · | ✓ | `local known = IsGlyphFlagSet(GLYPH_FILTER_KNOWN);` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:81`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsGlyphFlagSet) |
| `IsGMClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isGM = IsGMClient()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGMClient) |
| `IsGraphicsCVarValueSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGraphicsCVarValueSupported()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGraphicsCVarValueSupported) |
| `IsGraphicsSettingValueSupported` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGraphicsSettingValueSupported()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGraphicsSettingValueSupported) |
| `IsGuildLeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsGuildLeader()` | [Blizzard docs](../api/PlayerScript.md#isguildleader) |
| `IsGuildMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `isGuildMember = IsGuildMember(player)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGuildMember) |
| `IsGuildRankAssignmentAllowed` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsGuildRankAssignmentAllowed(playerIndex, rankIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsGuildRankAssignmentAllowed) |
| `IsHarmfulSpell` | · | · | ✓ | ✓ | ✓ | `IsHarmfulSpell(spellID/name) = C_Spell.IsSpellHarmful(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:38`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsHarmfulSpell) |
| `IsHelpfulSpell` | · | · | ✓ | ✓ | ✓ | `IsHelpfulSpell(spellID/name) = C_Spell.IsSpellHelpful(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:36`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsHelpfulSpell) |
| `IsInActiveWorldPVP` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInActiveWorldPVP()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInActiveWorldPVP) |
| `IsInArenaTeam` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsInArenaTeam) |
| `IsInAuthenticatedRank` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInAuthenticatedRank()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInAuthenticatedRank) |
| `IsInCinematicScene` | ✓ | ✓ | ✓ | ✓ | ✓ | `inCinematicScene = IsInCinematicScene()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInCinematicScene) |
| `IsIndoors` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsIndoors()` | [Blizzard docs](../api/PlayerScript.md#isindoors) |
| `IsInGlobalEnvironment` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInGlobalEnvironment()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGlobalEnvironment) |
| `IsInGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGroup = IsInGroup(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGroup) |
| `IsInGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsInGuild()` | [Blizzard docs](../api/PlayerScript.md#isinguild) |
| `IsInGuildGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `inGuildGroup = IsInGuildGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInGuildGroup) |
| `IsInInstance` | ✓ | ✓ | ✓ | ✓ | ✓ | `isInInstance, instanceType = IsInInstance()` | [Blizzard docs](../api/Instance.md#isininstance) |
| `IsInJailersTower` | ✓ | ✓ | · | · | · | `result = IsInJailersTower()` | [Blizzard docs](../api/PlayerScript.md#isinjailerstower) |
| `IsInLFGDungeon` | ✓ | ✓ | ✓ | ✓ | ✓ | `inLFGDungeon = IsInLFGDungeon()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInLFGDungeon) |
| `IsInRaid` | ✓ | ✓ | ✓ | ✓ | ✓ | `isInRaid = IsInRaid(groupType?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInRaid) |
| `IsInsane` | ✓ | ✓ | · | · | · | `result = IsInsane()` | [Blizzard docs](../api/PlayerScript.md#isinsane) |
| `IsInScenarioGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInScenarioGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInScenarioGroup) |
| `IsInventoryItemLocked` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLocked = IsInventoryItemLocked(slotId)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsInventoryItemLocked) |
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
| `IsLFGComplete` | ✓ | ✓ | ✓ | ✓ | ✓ | `isComplete = IsLFGComplete()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsLFGComplete) |
| `IsLFGDungeonJoinable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAvailableForAll, isAvailableForPlayer, hideIfNotJoinable, totalGroupSizeRequired = IsLFGDungeonJoinable(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsLFGDungeonJoinable) |
| `IsLinuxClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isLinux = IsLinuxClient()` | [Blizzard docs](../api/Build.md#islinuxclient) |
| `IsLoggedIn` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsLoggedIn()` | [Blizzard docs](../api/PlayerScript.md#isloggedin) |
| `IsMacClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isMac = IsMacClient()` | [Blizzard docs](../api/Build.md#ismacclient) |
| `IsMasterLooter` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsMasterLooter()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsMasterLooter) |
| `IsMetaKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsMetaKeyDown()` | [Blizzard docs](../api/Input.md#ismetakeydown) |
| `IsModifiedClick` | ✓ | ✓ | ✓ | ✓ | ✓ | `isHeld = IsModifiedClick(action?)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsModifiedClick) |
| `IsModifierKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsModifierKeyDown()` | [Blizzard docs](../api/Input.md#ismodifierkeydown) |
| `IsMounted` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsMounted()` | [Blizzard docs](../api/PlayerScript.md#ismounted) |
| `IsMouseButtonDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsMouseButtonDown(button?)` | [Blizzard docs](../api/Input.md#ismousebuttondown) |
| `IsMouselooking` | ✓ | ✓ | ✓ | ✓ | ✓ | `isMouseLooking = IsMouselooking()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsMouselooking) |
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
| `IsPassiveSpell` | · | · | ✓ | ✓ | ✓ | `local isPassive = IsPassiveSpell(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:303`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsPassiveSpell) |
| `IsPendingGlyphRemoval` | ✓ | ✓ | · | · | · | `IsPendingGlyphRemoval()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPendingGlyphRemoval) |
| `IsPetActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPetActive()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPetActive) |
| `IsPetAssistAvailable` | · | · | ✓ | ✓ | ✓ | `if ( IsPetAssistAvailable() and SecureCmdOptionParse(msg) ) then` | inferred from Blizzard UI (Era `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:18`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAssistAvailable) |
| `IsPetAttackAction` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsPetAttackAction(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAttackAction) |
| `IsPetAttackActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `isActive = IsPetAttackActive()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPetAttackActive) |
| `IsPlayerAttacking` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsPlayerAttacking) |
| `IsPlayerInGuildFromGUID` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsInGuild = IsPlayerInGuildFromGUID(playerGUID)` | [Blizzard docs](../api/Unit.md#isplayeringuildfromguid) |
| `IsPlayerInWorld` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPlayerInWorld()` | [Blizzard docs](../api/PlayerScript.md#isplayerinworld) |
| `IsPlayerMoving` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPlayerMoving()` | [Blizzard docs](../api/PlayerScript.md#isplayermoving) |
| `IsPlayerNeutral` | ✓ | ✓ | ✓ | ✓ | ✓ | `isNeutral = IsPlayerNeutral()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsPlayerNeutral) |
| `IsPublicBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isPublicBuild = IsPublicBuild()` | [Blizzard docs](../api/Build.md#ispublicbuild) |
| `IsPublicTestClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isPublicTestClient = IsPublicTestClient()` | [Blizzard docs](../api/Build.md#ispublictestclient) |
| `IsPVPTimerRunning` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsPVPTimerRunning()` | [Blizzard docs](../api/PlayerScript.md#ispvptimerrunning) |
| `IsQuestCompletable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isQuestCompletable = IsQuestCompletable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestCompletable) |
| `IsQuestComplete` | · | · | ✓ | ✓ | ✓ | `local isComplete = IsQuestComplete(questID);` | inferred from Blizzard UI (Era `Blizzard_SharedMapDataProviders/QuestDataProvider.lua:139`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestComplete) |
| `IsQuestHardWatched` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestHardWatched) |
| `IsQuestIDValidSpellTarget` | ✓ | ✓ | · | · | · | `IsQuestIDValidSpellTarget(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestIDValidSpellTarget) |
| `IsQuestItemHidden` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsQuestItemHidden(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestItemHidden) |
| `IsQuestLogSpecialItemInRange` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsQuestLogSpecialItemInRange(index, target)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestLogSpecialItemInRange) |
| `IsQuestSequenced` | ✓ | ✓ | · | · | · | `IsQuestSequenced(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestSequenced) |
| `IsQuestWatched` | · | · | ✓ | ✓ | ✓ | `if (not IsQuestWatched(questIndex)) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:103`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsQuestWatched) |
| `IsRaidMarkerActive` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRaidMarkerActive(index)` | [Blizzard docs](../api/RaidMarkers.md#israidmarkeractive) |
| `IsRaidMarkerSystemEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `enabled = IsRaidMarkerSystemEnabled()` | [Blizzard docs](../api/RaidMarkers.md#israidmarkersystemenabled) |
| `IsRangedWeapon` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRangedWeapon()` | [Blizzard docs](../api/PlayerScript.md#israngedweapon) |
| `IsRatedBattleground` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsRatedBattleground) |
| `IsResting` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsResting()` | [Blizzard docs](../api/PlayerScript.md#isresting) |
| `IsRestrictedAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsRestrictedAccount()` | [Blizzard docs](../api/PlayerScript.md#isrestrictedaccount) |
| `IsRightAltKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightAltKeyDown()` | [Blizzard docs](../api/Input.md#isrightaltkeydown) |
| `IsRightControlKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightControlKeyDown()` | [Blizzard docs](../api/Input.md#isrightcontrolkeydown) |
| `IsRightMetaKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightMetaKeyDown()` | [Blizzard docs](../api/Input.md#isrightmetakeydown) |
| `IsRightShiftKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsRightShiftKeyDown()` | [Blizzard docs](../api/Input.md#isrightshiftkeydown) |
| `issecrettable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecretOrContentsSecret = issecrettable(table)` | [Blizzard docs](../api/FrameScript.md#issecrettable) |
| `issecretvalue` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecret = issecretvalue(value)` | [Blizzard docs](../api/FrameScript.md#issecretvalue) |
| `issecure` | ✓ | ✓ | ✓ | ✓ | ✓ | `secure = issecure()` | [wiki](https://warcraft.wiki.gg/wiki/API_issecure) |
| `issecurevalue` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecure, taint = issecurevalue(value)` | [wiki](https://warcraft.wiki.gg/wiki/API_issecurevalue) |
| `issecurevariable` | ✓ | ✓ | ✓ | ✓ | ✓ | `isSecure, taint = issecurevariable(tbl, variable)` | [wiki](https://warcraft.wiki.gg/wiki/API_issecurevariable) |
| `IsSelectedSpellBookItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsSelectedSpellBookItem(spellSlot)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSelectedSpellBookItem) |
| `IsServerControlledBackfill` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsServerControlledBackfill()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsServerControlledBackfill) |
| `IsShiftKeyDown` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsShiftKeyDown()` | [Blizzard docs](../api/Input.md#isshiftkeydown) |
| `IsSpecializationActivateSpell` | ✓ | ✓ | · | · | · | `IsSpecializationActivateSpell()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSpecializationActivateSpell) |
| `IsSpellClassOrSpec` | ✓ | ✓ | ✓ | ✓ | ✓ | `spec, class = IsSpellClassOrSpec(spellName)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellClassOrSpec) |
| `IsSpellHidden` | · | · | ✓ | ✓ | ✓ | `local hidden = GetClassicExpansionLevel() < LE_EXPANSION_WRATH_OF_THE_LICH_KING and slot and IsSpellHidden(slot, SpellBookFrame.bookType);` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:270`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellHidden) |
| `IsSpellInRange` | · | · | ✓ | ✓ | ✓ | `IsSpellInRange(spellID/name) C_Spell.IsSpellInRange(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:46`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellInRange) |
| `IsSpellValidForPendingGlyph` | ✓ | ✓ | · | · | ✓ | `IsSpellValidForPendingGlyph(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsSpellValidForPendingGlyph) |
| `IsStealthed` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsStealthed()` | [Blizzard docs](../api/PlayerScript.md#isstealthed) |
| `IsStoryQuest` | ✓ | ✓ | · | · | · | `IsStoryQuest(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsStoryQuest) |
| `IsSubmerged` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsSubmerged(unit?)` | [Blizzard docs](../api/Unit.md#issubmerged) |
| `IsSwimming` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsSwimming(unit?)` | [Blizzard docs](../api/Unit.md#isswimming) |
| `IsTalentSpell` | · | · | ✓ | ✓ | ✓ | `IsTalentSpell(spellID/name) = C_Spell.IsClassTalentSpell(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:118`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsTalentSpell) |
| `IsTargetLoose` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTargetLoose = IsTargetLoose()` | [Blizzard docs](../api/TargetScript.md#istargetloose) |
| `IsTestBuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTestBuild = IsTestBuild()` | [Blizzard docs](../api/Build.md#istestbuild) |
| `IsThreatWarningEnabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsThreatWarningEnabled()` | [Blizzard docs](../api/Threat.md#isthreatwarningenabled) |
| `IsTitleKnown` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsTitleKnown(titleMaskID)` | [Blizzard docs](../api/Title.md#istitleknown) |
| `IsTrackedAchievement` | · | · | ✓ | ✓ | ✓ | `if ( IsTrackedAchievement(id) ) then` | inferred from Blizzard UI (Forever `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1043`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsTrackedAchievement) |
| `IsTradeSkillLinked` | · | · | ✓ | ✓ | ✓ | `if ( rank < 75 ) and ( not IsTradeSkillLinked() ) then` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:234`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsTradeSkillLinked) |
| `IsTradeskillTrainer` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTradeskillTrainer = IsTradeskillTrainer()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsTradeskillTrainer) |
| `IsTrainerServiceLearnSpell` | · | · | ✓ | ✓ | ✓ | `isLearnSpell, isPetLearnSpell = IsTrainerServiceLearnSpell(id);` | inferred from Blizzard UI (Era `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:467`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsTrainerServiceLearnSpell) |
| `IsTrialAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `isTrialAccount = IsTrialAccount()` | [Blizzard docs](../api/Expansion.md#istrialaccount) |
| `IsTutorialFlagged` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsTutorialFlagged(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_IsTutorialFlagged) |
| `IsUnitModelReadyForUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `isReady = IsUnitModelReadyForUI(unitToken)` | [Blizzard docs](../api/Unit.md#isunitmodelreadyforui) |
| `IsUnitOnQuest` | · | · | ✓ | ✓ | ✓ | `if ( IsUnitOnQuest(questIndex, "party"..j) ) then` | inferred from Blizzard UI (Forever `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:264`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsUnitOnQuest) |
| `IsUnitOnQuestByQuestID` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_IsUnitOnQuestByQuestID) |
| `IsUsableSpell` | · | · | ✓ | ✓ | ✓ | `IsUsableSpell(spellID/name) = C_Spell.IsSpellUsable(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:41`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsUsableSpell) |
| `IsUsingFixedTimeStep` | ✓ | ✓ | ✓ | ✓ | ✓ | `isUsingFixedTimeStep = IsUsingFixedTimeStep()` | [Blizzard docs](../api/SystemTime.md#isusingfixedtimestep) |
| `IsUsingGamepad` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsUsingGamepad()` | [Blizzard docs](../api/Input.md#isusinggamepad) |
| `IsUsingLegacyAuctionClient` | · | · | ✓ | ✓ | ✓ | `if IsUsingLegacyAuctionClient() then` | inferred from Blizzard UI (Forever `Blizzard_Game/Classic/EventImplementation.lua:101`) · [wiki](https://warcraft.wiki.gg/wiki/API_IsUsingLegacyAuctionClient) |
| `IsUsingMouse` | ✓ | ✓ | ✓ | ✓ | ✓ | `down = IsUsingMouse()` | [Blizzard docs](../api/Input.md#isusingmouse) |
| `IsUsingVehicleControls` | ✓ | ✓ | ✓ | ✓ | ✓ | `IsUsingVehicleControls()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsUsingVehicleControls) |
| `IsVehicleAimAngleAdjustable` | ✓ | ✓ | · | · | ✓ | `adjustable = IsVehicleAimAngleAdjustable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsVehicleAimAngleAdjustable) |
| `IsVehicleAimPowerAdjustable` | ✓ | ✓ | · | · | ✓ | `adjustable = IsVehicleAimPowerAdjustable()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsVehicleAimPowerAdjustable) |
| `IsVeteranTrialAccount` | ✓ | ✓ | ✓ | ✓ | ✓ | `isVeteranTrialAccount = IsVeteranTrialAccount()` | [Blizzard docs](../api/Expansion.md#isveterantrialaccount) |
| `IsWargame` | ✓ | ✓ | ✓ | ✓ | ✓ | `isWargame = IsWargame()` | [wiki](https://warcraft.wiki.gg/wiki/API_IsWargame) |
| `IsWindowsClient` | ✓ | ✓ | ✓ | ✓ | ✓ | `isWindows = IsWindowsClient()` | [Blizzard docs](../api/Build.md#iswindowsclient) |
| `IsXPUserDisabled` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = IsXPUserDisabled()` | [Blizzard docs](../api/PlayerScript.md#isxpuserdisabled) |
| `ItemAddedToArtifact` | ✓ | ✓ | · | · | ✓ | `added = ItemAddedToArtifact(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemAddedToArtifact) |
| `ItemCanTargetGarrisonFollowerAbility` | ✓ | ✓ | · | · | · | `ItemCanTargetGarrisonFollowerAbility()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemCanTargetGarrisonFollowerAbility) |
| `ItemTextGetCreator` | ✓ | ✓ | ✓ | ✓ | ✓ | `creatorName = ItemTextGetCreator()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetCreator) |
| `ItemTextGetItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `textName = ItemTextGetItem()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetItem) |
| `ItemTextGetMaterial` | ✓ | ✓ | ✓ | ✓ | ✓ | `materialName = ItemTextGetMaterial()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetMaterial) |
| `ItemTextGetPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `pageNum = ItemTextGetPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetPage) |
| `ItemTextGetText` | ✓ | ✓ | ✓ | ✓ | ✓ | `pageBody = ItemTextGetText()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextGetText) |
| `ItemTextHasNextPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasNext = ItemTextHasNextPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextHasNextPage) |
| `ItemTextIsFullPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextIsFullPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextIsFullPage) |
| `ItemTextNextPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextNextPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextNextPage) |
| `ItemTextPrevPage` | ✓ | ✓ | ✓ | ✓ | ✓ | `ItemTextPrevPage()` | [wiki](https://warcraft.wiki.gg/wiki/API_ItemTextPrevPage) |
