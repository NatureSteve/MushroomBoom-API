# Events: R

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `RAF_ENTITLEMENT_DELIVERED` | ✓ | ✓ | ✓ | ✓ | ✓ | entitlementType: WoWEntitlementType, textureID: number, name: string, payloadID: number?, showFancyToast: bool, rafVersion: RecruitAFriendRewardsVersion | [C_WowEntitlementInfo](../api/C_WowEntitlementInfo.md#raf_entitlement_delivered) |
| `RAF_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | info: RafInfo | [C_RecruitAFriend](../api/C_RecruitAFriend.md#raf_info_updated) |
| `RAF_RECRUITING_ENABLED_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ | enabled: bool | [C_RecruitAFriend](../api/C_RecruitAFriend.md#raf_recruiting_enabled_status) |
| `RAF_REWARD_CLAIM_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RecruitAFriend](../api/C_RecruitAFriend.md#raf_reward_claim_failed) |
| `RAF_SYSTEM_ENABLED_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ | enabled: bool | [C_RecruitAFriend](../api/C_RecruitAFriend.md#raf_system_enabled_status) |
| `RAF_SYSTEM_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | systemInfo: RafSystemInfo | [C_RecruitAFriend](../api/C_RecruitAFriend.md#raf_system_info_updated) |
| `RAID_BOSS_EMOTE` | ✓ | ✓ | ✓ | ✓ | ✓ | text: cstring, playerName: cstring, displayTime: number, enableBossEmoteWarningSound: bool | [C_ChatInfo](../api/C_ChatInfo.md#raid_boss_emote) |
| `RAID_BOSS_WHISPER` | ✓ | ✓ | ✓ | ✓ | ✓ | text: cstring, playerName: cstring, displayTime: number, enableBossEmoteWarningSound: bool | [C_ChatInfo](../api/C_ChatInfo.md#raid_boss_whisper) |
| `RAID_INSTANCE_WELCOME` | ✓ | ✓ | ✓ | ✓ | ✓ | mapname: cstring, timeLeft: number, locked: number, extended: number | [C_ChatInfo](../api/C_ChatInfo.md#raid_instance_welcome) |
| `RAID_ROSTER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#raid_roster_update) |
| `RAID_TARGET_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#raid_target_update) |
| `RAISED_AS_GHOUL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#raised_as_ghoul) |
| `READY_CHECK` | ✓ | ✓ | ✓ | ✓ | ✓ | initiatorName: cstring, readyCheckTimeLeft: time_t | [C_PartyInfo](../api/C_PartyInfo.md#ready_check) |
| `READY_CHECK_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, isReady: bool | [C_PartyInfo](../api/C_PartyInfo.md#ready_check_confirm) |
| `READY_CHECK_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ | preempted: bool | [C_PartyInfo](../api/C_PartyInfo.md#ready_check_finished) |
| `RECEIVED_ACHIEVEMENT_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AchievementInfo](../api/C_AchievementInfo.md#received_achievement_list) |
| `RECEIVED_ACHIEVEMENT_MEMBER_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ | achievementID: number | [C_AchievementInfo](../api/C_AchievementInfo.md#received_achievement_member_list) |
| `RECEIVED_HOUSE_LEVEL_REWARDS` | ✓ | ✓ | ✓ | ✓ | ✓ | level: number, rewards: HouseLevelReward[] | [C_Housing](../api/C_Housing.md#received_house_level_rewards) |
| `RECENT_ALLIES_CACHE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RecentAllies](../api/C_RecentAllies.md#recent_allies_cache_update) |
| `RECENT_ALLIES_DATA_READY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RecentAllies](../api/C_RecentAllies.md#recent_allies_data_ready) |
| `RECENT_ALLIES_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RecentAllies](../api/C_RecentAllies.md#recent_allies_system_status_updated) |
| `RECENT_ALLY_DATA_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | characterGUID: WOWGUID | [C_RecentAllies](../api/C_RecentAllies.md#recent_ally_data_updated) |
| `REJECTED_MATCHMAKING_PARTY_INVITE` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [C_FriendList](../api/C_FriendList.md#rejected_matchmaking_party_invite) |
| `REMIX_ARTIFACT_ITEM_SPECS_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ | success: bool | [C_RemixArtifactUI](../api/C_RemixArtifactUI.md#remix_artifact_item_specs_loaded) |
| `REMIX_ARTIFACT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RemixArtifactUI](../api/C_RemixArtifactUI.md#remix_artifact_update) |
| `REMIX_END_OF_EVENT` | ✓ | ✓ | · | · | · |  | [C_TimerunningUI](../api/C_TimerunningUI.md#remix_end_of_event) |
| `REMOVE_NEIGHBORHOOD_CHARTER_SIGNATURE` | ✓ | ✓ | ✓ | ✓ | ✓ | signature: cstring | [C_Housing](../api/C_Housing.md#remove_neighborhood_charter_signature) |
| `REPLACE_ENCHANT` | ✓ | ✓ | ✓ | ✓ | ✓ | existingStr: cstring, replacementStr: cstring | [C_Item](../api/C_Item.md#replace_enchant) |
| `REPLACE_TRADESKILL_ENCHANT` | ✓ | ✓ | ✓ | ✓ | ✓ | existing: cstring, replacement: cstring | [C_Item](../api/C_Item.md#replace_tradeskill_enchant) |
| `REPLICATE_ITEM_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#replicate_item_list_update) |
| `REPORT_PLAYER_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: SendReportResult, reportType: ReportType | [C_ReportSystem](../api/C_ReportSystem.md#report_player_result) |
| `REPORT_SCREENSHOT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ReportSystem](../api/C_ReportSystem.md#report_screenshot_ready) |
| `REQUESTED_GUILD_RENAME_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | newName: cstring, status: GuildErrorType | [C_GuildInfo](../api/C_GuildInfo.md#requested_guild_rename_result) |
| `REQUEST_CEMETERY_LIST_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | isGossipTriggered: bool | [C_DeathInfo](../api/C_DeathInfo.md#request_cemetery_list_response) |
| `REQUEST_INVITE_CONFIRMATION` | ✓ | ✓ | · | · | · | targetName: cstring, partyLevelLink: number, questSessionActive: bool, tank: bool?, healer: bool?, dps: bool? | [C_PartyInfo](../api/C_PartyInfo.md#request_invite_confirmation) |
| `REQUIRED_GUILD_RENAME_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | success: bool | [C_GuildInfo](../api/C_GuildInfo.md#required_guild_rename_result) |
| `RESEARCH_ARTIFACT_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [C_ResearchInfo](../api/C_ResearchInfo.md#research_artifact_complete) |
| `RESEARCH_ARTIFACT_DIG_SITE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ResearchInfo](../api/C_ResearchInfo.md#research_artifact_dig_site_updated) |
| `RESEARCH_ARTIFACT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ResearchInfo](../api/C_ResearchInfo.md#research_artifact_update) |
| `RESURRECT_REQUEST` | ✓ | ✓ | ✓ | ✓ | ✓ | inviter: cstring | [C_DeathInfo](../api/C_DeathInfo.md#resurrect_request) |
| `ROLE_CHANGED_INFORM` | ✓ | ✓ | ✓ | ✓ | ✓ | changedName: cstring, fromName: cstring, oldRole: cstring, newRole: cstring | [UnitRole](../api/UnitRole.md#role_changed_inform) |
| `ROLE_POLL_BEGIN` | ✓ | ✓ | ✓ | ✓ | ✓ | fromName: cstring | [UnitRole](../api/UnitRole.md#role_poll_begin) |
| `RUNEFORGE_LEGENDARY_CRAFTING_CLOSED` | ✓ | ✓ | · | · | · |  | [C_LegendaryCrafting](../api/C_LegendaryCrafting.md#runeforge_legendary_crafting_closed) |
| `RUNEFORGE_LEGENDARY_CRAFTING_OPENED` | ✓ | ✓ | · | · | · | isUpgrade: bool | [C_LegendaryCrafting](../api/C_LegendaryCrafting.md#runeforge_legendary_crafting_opened) |
| `RUNEFORGE_POWER_INFO_UPDATED` | ✓ | ✓ | · | · | · | powerID: number | [C_LegendaryCrafting](../api/C_LegendaryCrafting.md#runeforge_power_info_updated) |
| `RUNE_POWER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | runeIndex: number, added: bool? | [Unit](../api/Unit.md#rune_power_update) |
| `RUNE_TYPE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | runeIndex: number | [Unit](../api/Unit.md#rune_type_update) |
| `RUNE_UPDATED` | · | · | ✓ | ✓ | ✓ | rune: EngravingData? | [C_Engraving](../api/C_Engraving.md#rune_updated) |
