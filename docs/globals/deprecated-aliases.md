# Deprecated aliases and Lua-defined compatibility globals

These globals are not C functions: Blizzard defines them in Lua inside the `Blizzard_Deprecated*` addons so that old addon code keeps working (for example `CombatLogGetCurrentEventInfo` is an alias of `C_CombatLog.GetCurrentEventInfo` in the Classic clients). They can disappear in any patch, so new code should call the target directly. Many of these files start with `if not GetCVarBool("loadDeprecationFallbacks") then return end`, so the alias only exists while that CVar is on. ◦ means the file defines the alias but its target function is missing from that client (for example `CombatLogGetCurrentEventInfo` in Forever and Retail, where the combat log reader moved to the secure environment), so the alias is `nil` there.

| Global | Forever | Retail | Era | TBC | MoP | Points to | Defined in |
|---|---|---|---|---|---|---|---|
| `AcceptSockets` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.AcceptSockets` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `ActionBindsItem` | · | · | ✓ | ✓ | ✓ | `C_Item.ActionBindsItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ActionHasRange` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `BindEnchant` | · | · | ✓ | ✓ | ✓ | `C_Item.BindEnchant` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `BNGetFriendInviteInfo` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNInviteFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNIsSelf` | · | ◦ | · | · | · | `C_BattleNet.IsSelf` | `Blizzard_Deprecated/Shared/Deprecated_12_1_7.lua` |
| `BNSendGameData` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNSendVerifiedBattleTagInvite` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNSendWhisper` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNSetBlocked` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `BNSetCustomMessage` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedBattleNet/Deprecated_BattleNet.lua` |
| `CancelEmote` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedChatInfo/Deprecated_ChatInfo.lua` |
| `CancelItemTempEnchantment` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Shared/Deprecated_12_1_0.lua` |
| `CastingInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedUnitScript/Classic/Deprecated_UnitScriptOverrides.lua` |
| `ChangeActionBarPage` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `ChannelInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedUnitScript/Classic/Deprecated_UnitScriptOverrides.lua` |
| `ClickSocketButton` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.ClickSocketButton` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `CloseSocketInfo` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.CloseSocketInfo` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `CombatLog_Color_ColorArrayByEventType` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_ColorArrayBySchool` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_ColorArrayByUnitType` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_ColorStringByEventType` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_ColorStringBySchool` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_ColorStringByUnitType` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Color_FloatToText` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLog_Object_IsA` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatLog.DoesObjectMatchFilter` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogAddFilter` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.AddEventFilter` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogClearEntries` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatLog.ClearEntries` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogGetCurrentEntry` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.GetCurrentEntryInfo` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogGetCurrentEventInfo` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.GetCurrentEventInfo` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogGetNumEntries` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.GetEntryCount` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogGetRetentionTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatLog.GetEntryRetentionTime` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogResetFilter` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.ClearEventFilters` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogSetRetentionTime` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatLog.SetEntryRetentionTime` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatLogShowCurrentEntry` | ◦ | ◦ | ✓ | ✓ | ✓ | `C_CombatLog.ShouldShowCurrentEntry` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `CombatTextSetActiveUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatText.SetActiveUnit` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `ConfirmBindOnUse` | · | · | ✓ | ✓ | ✓ | `C_Item.ConfirmBindOnUse` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ConfirmNoRefundOnUse` | · | · | ✓ | ✓ | ✓ | `C_Item.ConfirmNoRefundOnUse` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ConfirmOnUse` | · | · | ✓ | ✓ | ✓ | `C_Item.ConfirmOnUse` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ConfirmReadyCheck` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `DeathRecap_GetEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_DeathRecap.GetRecapEvents` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `DeathRecap_HasEvents` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_DeathRecap.HasRecapEvents` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `DemoteAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `DoEmote` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedChatInfo/Deprecated_ChatInfo.lua` |
| `DoesItemContainSpec` | · | · | ✓ | ✓ | ✓ | `C_Item.DoesItemContainSpec` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `DoReadyCheck` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `DropItemOnUnit` | · | · | ✓ | ✓ | ✓ | `C_Item.DropItemOnUnit` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `EndBoundTradeable` | · | · | ✓ | ✓ | ✓ | `C_Item.EndBoundTradeable` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `EndRefund` | · | · | ✓ | ✓ | ✓ | `C_Item.EndRefund` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `EquipItemByName` | · | · | ✓ | ✓ | ✓ | `C_Item.EquipItemByName` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `FindBaseSpellByID` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `FindFlyoutSlotBySpellID` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `FindSpellOverrideByID` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `GetActionAutocast` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionBarPage` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionCharges` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionCount` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionLossOfControlCooldown` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionText` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActionTexture` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetActiveSpecGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetActiveSpecGroup` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Standard.lua` |
| `GetActiveTalentGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetActiveSpecGroup` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `GetAutoCompletePresenceID` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedAutoComplete/Deprecated_AutoComplete.lua` |
| `GetAutoCompleteRealms` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedAutoComplete/Deprecated_AutoComplete.lua` |
| `GetAutoCompleteResults` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedAutoComplete/Deprecated_AutoComplete.lua` |
| `GetBattlefieldScore` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Mainline/Deprecated_12_0_1.lua` |
| `GetBattlefieldStatData` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Mainline/Deprecated_12_0_1.lua` |
| `GetBonusBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetBonusBarOffset` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetCoinIcon` | · | · | ✓ | ✓ | ✓ | `C_CurrencyInfo.GetCoinIcon` | `Blizzard_DeprecatedCurrencyScript/Deprecated_CurrencyScript.lua` |
| `GetCoinText` | · | · | ✓ | ✓ | ✓ | `C_CurrencyInfo.GetCoinText` | `Blizzard_DeprecatedCurrencyScript/Deprecated_CurrencyScript.lua` |
| `GetCoinTextureString` | · | · | ✓ | ✓ | ✓ | `C_CurrencyInfo.GetCoinTextureString` | `Blizzard_DeprecatedCurrencyScript/Deprecated_CurrencyScript.lua` |
| `GetCurrentCombatTextEventInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_CombatText.GetCurrentEventInfo` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `GetDeathRecapLink` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_DeathRecap.GetRecapLink` | `Blizzard_DeprecatedCombatLog/Deprecated_CombatLog.lua` |
| `GetDetailedItemLevelInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetDetailedItemLevelInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetExistingSocketInfo` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetExistingSocketInfo` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetExistingSocketLink` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetExistingSocketLink` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetExtraBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetGuildInfoText` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.GetInfoText` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GetGuildRosterMOTD` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.GetMOTD` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GetInspectSpecialization` | ✓ | ✓ | · | · | · | `C_SpecializationInfo.GetInspectSpecialization` | `Blizzard_Deprecated/Shared/Deprecated_12_1_0.lua` |
| `GetItemChildInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemChildInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemClassInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemClassInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemCooldown` | · | · | ◦ | ◦ | ◦ | `C_Item.GetItemCooldown` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemCount` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemCount` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemCreationContext` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemCreationContext` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemFamily` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemFamily` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemGem` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemGem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemIcon` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemIconByID` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemInfoInstant` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemInfoInstant` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemInventorySlotInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemInventorySlotInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemQualityColor` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemQualityColor` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemSetInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemSetInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemSpecInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemSpecInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemSpell` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemSpell` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemSubClassInfo` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemSubClassInfo` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetItemUniqueness` | · | · | ✓ | ✓ | ✓ | `C_Item.GetItemUniqueness` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `GetMaxSpellStartRecoveryOffset` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_Spell.GetSpellQueueWindow` | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `GetMerchantCurrencies` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Mainline/Deprecated_12_0_7.lua` |
| `GetMultiCastBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetNewSocketInfo` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetNewSocketInfo` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetNewSocketLink` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetNewSocketLink` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetNumSockets` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetNumSockets` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetNumSpecializationsForClassID` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetNumSpecializationsForClassID` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Standard.lua` |
| `GetOverrideBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetOverrideBarSkin` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetPetTalentTree` | · | · | ✓ | ✓ | ✓ | `C_PetInfo.GetPetTalentTree` | `Blizzard_DeprecatedPetInfo/Deprecated_PetInfo.lua` |
| `GetPrimaryTalentTree` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetSpecialization` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `GetSchoolString` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_Spell.GetSchoolString` | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `GetSocketItemBoundTradeable` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetSocketItemBoundTradeable` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetSocketItemInfo` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetSocketItemInfo` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetSocketItemRefundable` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetSocketItemRefundable` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetSocketTypes` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.GetSocketTypes` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `GetSpecialization` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetSpecialization` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Standard.lua` |
| `GetSpecializationInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.GetSpecializationInfo` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Standard.lua` |
| `GetSpecializationMasterySpells` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Standard.lua` |
| `GetSpellQueueWindow` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_Spell.GetSpellQueueWindow` | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `GetTalentInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `GetTalentTabInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `GetTalentTreeMasterySpells` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `GetTempShapeshiftBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetVehicleBarIndex` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `GetWeaponEnchantInfo` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Shared/Deprecated_12_1_0.lua` |
| `GetZonePVPInfo` | · | · | ✓ | ✓ | ✓ | `C_PvP.GetZonePVPInfo` | `Blizzard_DeprecatedPvpScript/Deprecated_PvpScript.lua` |
| `GuildDemote` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Demote` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildDisband` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Disband` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Invite` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildLeave` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Leave` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildPromote` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Promote` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildSetLeader` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.SetLeader` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildSetMOTD` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.SetMOTD` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `GuildUninvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.Uninvite` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `HasAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `HasBonusActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `HasBoundGemProposed` | · | · | ✓ | ✓ | ✓ | `C_ItemSocketInfo.HasBoundGemProposed` | `Blizzard_DeprecatedItemSocketInfo/Deprecated_ItemSocketInfo.lua` |
| `HasExtraActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `HasOverrideActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `HasTempShapeshiftActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `HasVehicleActionBar` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsActionInRange` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsArtifactPowerItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsArtifactPowerItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsAttackAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsAutoRepeatAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsConsumableAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsConsumableItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsConsumableItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsCorruptedItem` | · | · | ◦ | ◦ | ◦ | `C_Item.IsCorruptedItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsCosmeticItem` | · | · | ◦ | ◦ | ◦ | `C_Item.IsCosmeticItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsCurrentAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsCurrentItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsCurrentItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsDressableItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsDressableItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsEncounterInProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedInstanceEncounter/Deprecated_InstanceEncounter.lua` |
| `IsEncounterLimitingResurrections` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedInstanceEncounter/Deprecated_InstanceEncounter.lua` |
| `IsEncounterSuppressingRelease` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedInstanceEncounter/Deprecated_InstanceEncounter.lua` |
| `IsEquippableItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsEquippableItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsEquippedAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsEquippedItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsEquippedItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsEquippedItemType` | · | · | ✓ | ✓ | ✓ | `C_Item.IsEquippedItemType` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsGUIDInGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `IsHarmfulItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsHarmfulItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsHelpfulItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsHelpfulItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsItemAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsItemInRange` | · | · | ✓ | ✓ | ✓ | `C_Item.IsItemInRange` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `IsPlayerSpell` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `IsPossessBarVisible` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsRecognizedName` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedAutoComplete/Deprecated_AutoComplete.lua` |
| `IsSpellKnown` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `IsSpellKnownOrOverridesKnown` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellBook/Deprecated_SpellBook.lua` |
| `IsStackableAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsSubZonePVPPOI` | · | · | ✓ | ✓ | ✓ | `C_PvP.IsSubZonePVPPOI` | `Blizzard_DeprecatedPvpScript/Deprecated_PvpScript.lua` |
| `IsUsableAction` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `IsUsableItem` | · | · | ✓ | ✓ | ✓ | `C_Item.IsUsableItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ItemHasRange` | · | · | ✓ | ✓ | ✓ | `C_Item.ItemHasRange` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `PetAssistMode` | · | · | ✓ | ✓ | ✓ | `C_PetInfo.PetAssistMode` | `Blizzard_DeprecatedPetInfo/Deprecated_PetInfo.lua` |
| `PickupItem` | · | · | ✓ | ✓ | ✓ | `C_Item.PickupItem` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `PickupTradeMoney` | · | · | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedTradeInfo/Deprecated_TradeInfo.lua` |
| `PlayVocalErrorSoundID` | · | · | ✓ | ✓ | ✓ | `C_Sound.PlayVocalErrorSound` | `Blizzard_DeprecatedSoundScript/Deprecated_SoundScript.lua` |
| `PromoteToAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `PromoteToLeader` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `RaidNotice_AddMessage` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedRaidWarning/Deprecated_RaidWarning.lua` |
| `RaidNotice_Clear` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedRaidWarning/Deprecated_RaidWarning.lua` |
| `RaidNotice_FadeInit` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedRaidWarning/Deprecated_RaidWarning.lua` |
| `RaidNotice_UpdateSlot` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_DeprecatedRaidWarning/Deprecated_RaidWarning.lua` |
| `ReplaceEnchant` | · | · | ✓ | ✓ | ✓ | `C_Item.ReplaceEnchant` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ReplaceTradeEnchant` | · | · | ✓ | ✓ | ✓ | `C_Item.ReplaceTradeEnchant` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `ReplaceTradeskillEnchant` | · | · | ◦ | ◦ | ◦ | `C_Item.ReplaceTradeskillEnchant` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
| `SendChatMessage` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedChatInfo/Deprecated_ChatInfo.lua` |
| `SetActionUIButton` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedActionBar/Deprecated_ActionBar.lua` |
| `SetActiveTalentGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_SpecializationInfo.SetActiveSpecGroup` | `Blizzard_DeprecatedSpecialization/Deprecated_Specialization_Cata.lua` |
| `SetEveryoneIsAssistant` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `SetGuildInfoText` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_GuildInfo.SetInfoText` | `Blizzard_DeprecatedGuildScript/Deprecated_GuildScript.lua` |
| `SetPVP` | · | · | ✓ | ✓ | ✓ | `C_PvP.SetPVP` | `Blizzard_DeprecatedPvpScript/Deprecated_PvpScript.lua` |
| `ShowBossFrameWhenUninteractable` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedUnitScript/Deprecated_UnitScript.lua` |
| `SpellGetVisibilityInfo` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `SpellIsPriorityAura` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `SpellIsSelfBuff` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `TargetSpellReplacesBonusTree` | ✓ | ✓ | ✓ | ✓ | ✓ | `C_Spell.TargetSpellReplacesBonusTree` | `Blizzard_DeprecatedSpellScript/Deprecated_SpellScript.lua` |
| `TogglePVP` | · | · | ✓ | ✓ | ✓ | `C_PvP.TogglePVP` | `Blizzard_DeprecatedPvpScript/Deprecated_PvpScript.lua` |
| `UninviteUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_DeprecatedPartyInfo/Deprecated_PartyInfo.lua` |
| `UnitAura` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_Deprecated/Classic/Deprecated_1_15_8.lua` |
| `UnitBuff` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_Deprecated/Classic/Deprecated_1_15_8.lua` |
| `UnitDebuff` | ✓ | ✓ | ✓ | ✓ | ✓ | (wrapper function) | `Blizzard_Deprecated/Classic/Deprecated_1_15_8.lua` |
| `UnitIsSpellTarget` | ✓ | ✓ | · | · | · | (wrapper function) | `Blizzard_Deprecated/Mainline/Deprecated_12_0_1.lua` |
| `UseItemByName` | · | · | ✓ | ✓ | ✓ | `C_Item.UseItemByName` | `Blizzard_DeprecatedItemScript/Deprecated_ItemScript.lua` |
