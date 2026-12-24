# Events: G

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `GAMEPAD_POSSESS_BAR_OVERRIDE_CHANGED` | ✓ | ✓ | · | · | · | oldOverride: GamepadPossessBarOverride, newOverride: GamepadPossessBarOverride | [C_GamepadUI](../api/C_GamepadUI.md#gamepad_possess_bar_override_changed) |
| `GAMEPAD_STANCE_BAR_OVERRIDE_CHANGED` | ✓ | ✓ | · | · | · | oldOverride: GamepadStanceBarOverride, newOverride: GamepadStanceBarOverride | [C_GamepadUI](../api/C_GamepadUI.md#gamepad_stance_bar_override_changed) |
| `GAME_MODE_DISPLAY_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GameRules](../api/C_GameRules.md#game_mode_display_info_updated) |
| `GAME_MODE_DISPLAY_MODE_TOGGLE_DISABLED` | ✓ | ✓ | ✓ | ✓ | ✓ | gameModeRecordID: number, disabled: bool | [C_GameRules](../api/C_GameRules.md#game_mode_display_mode_toggle_disabled) |
| `GAME_MODE_EXP_BAR_DATA_UPDATED` | · | ✓ | · | · | · |  | [C_GameModeExpBar](../api/C_GameModeExpBar.md#game_mode_exp_bar_data_updated) |
| `GAME_PAD_ACTIVE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isActive: bool | [C_GamePad](../api/C_GamePad.md#game_pad_active_changed) |
| `GAME_PAD_ALLOW_HOVER_EVENTS_WITH_FREE_LOOK_CHANGED` | ✓ | ✓ | · | · | · | enabled: bool | [C_GamePad](../api/C_GamePad.md#game_pad_allow_hover_events_with_free_look_changed) |
| `GAME_PAD_CONFIGS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GamePad](../api/C_GamePad.md#game_pad_configs_changed) |
| `GAME_PAD_CONNECTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GamePad](../api/C_GamePad.md#game_pad_connected) |
| `GAME_PAD_DISCONNECTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GamePad](../api/C_GamePad.md#game_pad_disconnected) |
| `GAME_PAD_POWER_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | powerLevel: GamePadPowerLevel | [C_GamePad](../api/C_GamePad.md#game_pad_power_changed) |
| `GAME_RULES_CHANGED` | ✓ | ✓ | · | · | · |  | [C_GameRules](../api/C_GameRules.md#game_rules_changed) |
| `GARRISON_ARCHITECT_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_architect_closed) |
| `GARRISON_ARCHITECT_OPENED` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_architect_opened) |
| `GARRISON_BUILDING_ACTIVATABLE` | ✓ | ✓ | · | · | · | buildingName: cstring, garrisonType: number | [C_Garrison](../api/C_Garrison.md#garrison_building_activatable) |
| `GARRISON_BUILDING_ACTIVATED` | ✓ | ✓ | · | · | · | garrisonPlotInstanceID: number, garrisonBuildingID: number | [C_Garrison](../api/C_Garrison.md#garrison_building_activated) |
| `GARRISON_BUILDING_ERROR` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_building_error) |
| `GARRISON_BUILDING_LIST_UPDATE` | ✓ | ✓ | · | · | · | categoryID: number | [C_Garrison](../api/C_Garrison.md#garrison_building_list_update) |
| `GARRISON_BUILDING_PLACED` | ✓ | ✓ | · | · | · | garrisonPlotInstanceID: number, newPlacement: bool | [C_Garrison](../api/C_Garrison.md#garrison_building_placed) |
| `GARRISON_BUILDING_REMOVED` | ✓ | ✓ | · | · | · | garrPlotInstanceID: number, garrBuildingID: number | [C_Garrison](../api/C_Garrison.md#garrison_building_removed) |
| `GARRISON_BUILDING_UPDATE` | ✓ | ✓ | · | · | · | garrisonBuildingID: number, garrPlotInstanceID: number? | [C_Garrison](../api/C_Garrison.md#garrison_building_update) |
| `GARRISON_FOLLOWER_ADDED` | ✓ | ✓ | · | · | · | followerDbID: GarrisonFollower, followerName: cstring, followerClassName: cstring, followerLevel: number, followerQuality: number, isUpgraded: bool, textureKit: textureKit, followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_follower_added) |
| `GARRISON_FOLLOWER_CATEGORIES_UPDATED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_follower_categories_updated) |
| `GARRISON_FOLLOWER_DURABILITY_CHANGED` | ✓ | ✓ | · | · | · | garrFollowerTypeID: number, followerDbID: GarrisonFollower, followerDurability: number | [C_Garrison](../api/C_Garrison.md#garrison_follower_durability_changed) |
| `GARRISON_FOLLOWER_HEALED` | ✓ | ✓ | · | · | · | followerID: GarrisonFollower | [C_Garrison](../api/C_Garrison.md#garrison_follower_healed) |
| `GARRISON_FOLLOWER_LIST_UPDATE` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_follower_list_update) |
| `GARRISON_FOLLOWER_REMOVED` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_follower_removed) |
| `GARRISON_FOLLOWER_UPGRADED` | ✓ | ✓ | · | · | · | followerDbID: GarrisonFollower | [C_Garrison](../api/C_Garrison.md#garrison_follower_upgraded) |
| `GARRISON_FOLLOWER_XP_CHANGED` | ✓ | ✓ | · | · | · | garrFollowerTypeID: number, followerDbID: GarrisonFollower, xpChange: number, oldFollowerXp: number, oldFollowerLevel: number, oldFollowerQuality: number | [C_Garrison](../api/C_Garrison.md#garrison_follower_xp_changed) |
| `GARRISON_HIDE_LANDING_PAGE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_hide_landing_page) |
| `GARRISON_INVASION_AVAILABLE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_invasion_available) |
| `GARRISON_INVASION_UNAVAILABLE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_invasion_unavailable) |
| `GARRISON_LANDINGPAGE_SHIPMENTS` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_landingpage_shipments) |
| `GARRISON_MISSION_AREA_BONUS_ADDED` | ✓ | ✓ | · | · | · | garrisonMissonBonusAbilityID: number | [C_Garrison](../api/C_Garrison.md#garrison_mission_area_bonus_added) |
| `GARRISON_MISSION_BONUS_ROLL_COMPLETE` | ✓ | ✓ | · | · | · | missionID: number, success: bool | [C_Garrison](../api/C_Garrison.md#garrison_mission_bonus_roll_complete) |
| `GARRISON_MISSION_BONUS_ROLL_LOOT` | ✓ | ✓ | · | · | · | itemID: number, quantity: number | [C_Loot](../api/C_Loot.md#garrison_mission_bonus_roll_loot) |
| `GARRISON_MISSION_COMPLETE_RESPONSE` | ✓ | ✓ | · | · | · | missionID: number, canComplete: bool, success: bool, bonusRollSuccess: bool, followerDeaths: GarrisonFollowerDeathInfo[], autoCombatResult: AutoCombatResult? | [C_Garrison](../api/C_Garrison.md#garrison_mission_complete_response) |
| `GARRISON_MISSION_FINISHED` | ✓ | ✓ | · | · | · | followerTypeID: number, missionID: number | [C_Garrison](../api/C_Garrison.md#garrison_mission_finished) |
| `GARRISON_MISSION_LIST_UPDATE` | ✓ | ✓ | · | · | · | garrFollowerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_mission_list_update) |
| `GARRISON_MISSION_NPC_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_mission_npc_closed) |
| `GARRISON_MISSION_NPC_OPENED` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_mission_npc_opened) |
| `GARRISON_MISSION_REWARD_INFO` | ✓ | ✓ | · | · | · | missionID: number, followerDbID: GarrisonFollower | [C_Garrison](../api/C_Garrison.md#garrison_mission_reward_info) |
| `GARRISON_MISSION_STARTED` | ✓ | ✓ | · | · | · | garrFollowerTypeID: number, missionID: number | [C_Garrison](../api/C_Garrison.md#garrison_mission_started) |
| `GARRISON_MONUMENT_CLOSE_UI` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_monument_close_ui) |
| `GARRISON_MONUMENT_LIST_LOADED` | ✓ | ✓ | · | · | · | success: bool | [C_Garrison](../api/C_Garrison.md#garrison_monument_list_loaded) |
| `GARRISON_MONUMENT_REPLACED` | ✓ | ✓ | · | · | · | success: bool | [C_Garrison](../api/C_Garrison.md#garrison_monument_replaced) |
| `GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED` | ✓ | ✓ | · | · | · | success: bool | [C_Garrison](../api/C_Garrison.md#garrison_monument_selected_trophy_id_loaded) |
| `GARRISON_MONUMENT_SHOW_UI` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_monument_show_ui) |
| `GARRISON_RANDOM_MISSION_ADDED` | ✓ | ✓ | · | · | · | followerTypeID: number, missionID: number | [C_Garrison](../api/C_Garrison.md#garrison_random_mission_added) |
| `GARRISON_RECALL_PORTAL_LAST_USED_TIME` | ✓ | ✓ | · | · | · | success: bool, recallPortalLastUsedTime: number | [C_Garrison](../api/C_Garrison.md#garrison_recall_portal_last_used_time) |
| `GARRISON_RECALL_PORTAL_USED` | ✓ | ✓ | · | · | · | success: bool | [C_Garrison](../api/C_Garrison.md#garrison_recall_portal_used) |
| `GARRISON_RECRUITMENT_FOLLOWERS_GENERATED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_recruitment_followers_generated) |
| `GARRISON_RECRUITMENT_NPC_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_recruitment_npc_closed) |
| `GARRISON_RECRUITMENT_NPC_OPENED` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_recruitment_npc_opened) |
| `GARRISON_RECRUITMENT_READY` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_recruitment_ready) |
| `GARRISON_RECRUIT_FOLLOWER_RESULT` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_recruit_follower_result) |
| `GARRISON_SHIPMENT_RECEIVED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_shipment_received) |
| `GARRISON_SHIPYARD_NPC_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_shipyard_npc_closed) |
| `GARRISON_SHIPYARD_NPC_OPENED` | ✓ | ✓ | · | · | · | followerTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_shipyard_npc_opened) |
| `GARRISON_SHOW_LANDING_PAGE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_show_landing_page) |
| `GARRISON_SPEC_GROUPS_CLEARED` | ✓ | ✓ | · | · | · | garrTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_spec_groups_cleared) |
| `GARRISON_SPEC_GROUP_UPDATED` | ✓ | ✓ | · | · | · | garrTypeID: number, specID: number | [C_Garrison](../api/C_Garrison.md#garrison_spec_group_updated) |
| `GARRISON_TALENT_COMPLETE` | ✓ | ✓ | · | · | · | garrTypeID: number, doAlert: bool | [C_Garrison](../api/C_Garrison.md#garrison_talent_complete) |
| `GARRISON_TALENT_EVENT_UPDATE` | ✓ | ✓ | · | · | · | eventType: number, eventID: number | [C_Garrison](../api/C_Garrison.md#garrison_talent_event_update) |
| `GARRISON_TALENT_NPC_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_talent_npc_closed) |
| `GARRISON_TALENT_NPC_OPENED` | ✓ | ✓ | · | · | · | garrisonTypeID: number, garrisonTalentTreeID: number | [C_Garrison](../api/C_Garrison.md#garrison_talent_npc_opened) |
| `GARRISON_TALENT_RESEARCH_STARTED` | ✓ | ✓ | · | · | · | garrTypeID: number, garrisonTalentTreeID: number, garrTalentID: number | [C_Garrison](../api/C_Garrison.md#garrison_talent_research_started) |
| `GARRISON_TALENT_UNLOCKS_RESULT` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_talent_unlocks_result) |
| `GARRISON_TALENT_UPDATE` | ✓ | ✓ | · | · | · | garrTypeID: number | [C_Garrison](../api/C_Garrison.md#garrison_talent_update) |
| `GARRISON_TRADESKILL_NPC_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_tradeskill_npc_closed) |
| `GARRISON_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_update) |
| `GARRISON_UPGRADEABLE_RESULT` | ✓ | ✓ | · | · | · | garrisonUpgradeable: bool | [C_Garrison](../api/C_Garrison.md#garrison_upgradeable_result) |
| `GARRISON_USE_PARTY_GARRISON_CHANGED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#garrison_use_party_garrison_changed) |
| `GDF_SIM_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#gdf_sim_complete) |
| `GENERIC_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ | errorMessage: cstring | [C_System](../api/C_System.md#generic_error) |
| `GENERIC_WIDGET_DISPLAY_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | info: GenericWidgetDisplayFrameInfo | [C_GenericWidgetDisplay](../api/C_GenericWidgetDisplay.md#generic_widget_display_show) |
| `GET_ITEM_INFO_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number, success: bool | [C_Item](../api/C_Item.md#get_item_info_received) |
| `GLOBAL_MOUSE_DOWN` | ✓ | ✓ | ✓ | ✓ | ✓ | button: cstring | [C_System](../api/C_System.md#global_mouse_down) |
| `GLOBAL_MOUSE_UP` | ✓ | ✓ | ✓ | ✓ | ✓ | button: cstring | [C_System](../api/C_System.md#global_mouse_up) |
| `GLOBAL_REGION_MOUSE_DOWN` | ✓ | ✓ | · | · | · | region: ScriptRegion, button: cstring | [C_System](../api/C_System.md#global_region_mouse_down) |
| `GLOBAL_REGION_MOUSE_UP` | ✓ | ✓ | · | · | · | region: ScriptRegion, button: cstring | [C_System](../api/C_System.md#global_region_mouse_up) |
| `GLUE_SCREENSHOT_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#glue_screenshot_failed) |
| `GLUE_SCREENSHOT_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#glue_screenshot_started) |
| `GLUE_SCREENSHOT_SUCCEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#glue_screenshot_succeeded) |
| `GLYPH_ADDED` | · | · | ✓ | ✓ | ✓ | glyphSlot: number | [C_GlyphInfo](../api/C_GlyphInfo.md#glyph_added) |
| `GLYPH_REMOVED` | · | · | ✓ | ✓ | ✓ | glyphSlot: number | [C_GlyphInfo](../api/C_GlyphInfo.md#glyph_removed) |
| `GLYPH_UPDATED` | · | · | ✓ | ✓ | ✓ | glyphSlot: number | [C_GlyphInfo](../api/C_GlyphInfo.md#glyph_updated) |
| `GM_PLAYER_INFO` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, info: cstring | [C_GMTicketInfo](../api/C_GMTicketInfo.md#gm_player_info) |
| `GOSSIP_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ | interactionIsContinuing: bool | [C_GossipInfo](../api/C_GossipInfo.md#gossip_closed) |
| `GOSSIP_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | gossipID: number, text: string, cost: WOWMONEY | [C_GossipInfo](../api/C_GossipInfo.md#gossip_confirm) |
| `GOSSIP_CONFIRM_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GossipInfo](../api/C_GossipInfo.md#gossip_confirm_cancel) |
| `GOSSIP_ENTER_CODE` | ✓ | ✓ | ✓ | ✓ | ✓ | gossipID: number | [C_GossipInfo](../api/C_GossipInfo.md#gossip_enter_code) |
| `GOSSIP_OPTIONS_REFRESHED` | ✓ | ✓ | · | · | · |  | [C_GossipInfo](../api/C_GossipInfo.md#gossip_options_refreshed) |
| `GOSSIP_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | uiTextureKit: textureKit? | [C_GossipInfo](../api/C_GossipInfo.md#gossip_show) |
| `GROUP_BUFF_VISUAL_ALERTS_CHANGED` | ✓ | ✓ | · | · | · | visualAlerts: GroupBuffVisualAlertInfo[] | [C_UnitAuras](../api/C_UnitAuras.md#group_buff_visual_alerts_changed) |
| `GROUP_FORMED` | ✓ | ✓ | ✓ | ✓ | ✓ | category: number, partyGUID: WOWGUID | [C_PartyInfo](../api/C_PartyInfo.md#group_formed) |
| `GROUP_INVITE_CONFIRMATION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#group_invite_confirmation) |
| `GROUP_JOINED` | ✓ | ✓ | ✓ | ✓ | ✓ | category: number, partyGUID: WOWGUID | [C_PartyInfo](../api/C_PartyInfo.md#group_joined) |
| `GROUP_LEFT` | ✓ | ✓ | ✓ | ✓ | ✓ | category: number, partyGUID: WOWGUID | [C_PartyInfo](../api/C_PartyInfo.md#group_left) |
| `GROUP_ROSTER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#group_roster_update) |
| `GUILDBANKBAGSLOTS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbankbagslots_changed) |
| `GUILDBANKFRAME_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbankframe_closed) |
| `GUILDBANKFRAME_OPENED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbankframe_opened) |
| `GUILDBANKLOG_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbanklog_update) |
| `GUILDBANK_ITEM_LOCK_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbank_item_lock_changed) |
| `GUILDBANK_TEXT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | guildBankTab: luaIndex | [C_GuildBank](../api/C_GuildBank.md#guildbank_text_changed) |
| `GUILDBANK_UPDATE_MONEY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbank_update_money) |
| `GUILDBANK_UPDATE_TABS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbank_update_tabs) |
| `GUILDBANK_UPDATE_TEXT` | ✓ | ✓ | ✓ | ✓ | ✓ | guildBankTab: number | [C_GuildBank](../api/C_GuildBank.md#guildbank_update_text) |
| `GUILDBANK_UPDATE_WITHDRAWMONEY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildBank](../api/C_GuildBank.md#guildbank_update_withdrawmoney) |
| `GUILDTABARD_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guildtabard_update) |
| `GUILD_CHALLENGE_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | challengeType: number, currentCount: number, maxCount: number, goldAwarded: number | [C_GuildInfo](../api/C_GuildInfo.md#guild_challenge_completed) |
| `GUILD_CHALLENGE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_challenge_updated) |
| `GUILD_EVENT_LOG_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_event_log_update) |
| `GUILD_INVITE_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_invite_cancel) |
| `GUILD_INVITE_REQUEST` | ✓ | ✓ | ✓ | ✓ | ✓ | inviter: cstring, guildName: cstring, guildAchievementPoints: number, oldGuildName: cstring, isNewGuild: bool?, tabardInfo: GuildTabardInfo? | [C_GuildInfo](../api/C_GuildInfo.md#guild_invite_request) |
| `GUILD_MOTD` | ✓ | ✓ | ✓ | ✓ | ✓ | motdText: cstring | [C_GuildInfo](../api/C_GuildInfo.md#guild_motd) |
| `GUILD_NEWS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_news_update) |
| `GUILD_PARTY_STATE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | inGuildParty: bool | [C_GuildInfo](../api/C_GuildInfo.md#guild_party_state_updated) |
| `GUILD_PREFERRED_PLAY_SETTINGS_UPDATED` | ✓ | ✓ | · | · | · | status: PreferredPlaySettingsStatus, preferredLocaleID: number, preferredDatacenterLocalityID: number, lastPreferredLocaleChangeDate: time_t, lastPreferredDatacenterLocalityChangeDate: time_t | [C_GuildInfo](../api/C_GuildInfo.md#guild_preferred_play_settings_updated) |
| `GUILD_RANKS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_ranks_update) |
| `GUILD_RANKS_UPDATE_ACTIVE_PLAYER` | ✓ | ✓ | · | · | · |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_ranks_update_active_player) |
| `GUILD_RECIPE_KNOWN_BY_MEMBERS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_recipe_known_by_members) |
| `GUILD_REGISTRAR_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_registrar_closed) |
| `GUILD_REGISTRAR_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_registrar_show) |
| `GUILD_RENAME_NAME_CHECK` | ✓ | ✓ | ✓ | ✓ | ✓ | desiredName: cstring, status: GuildErrorType, nameErrorToken: cstring? | [C_GuildInfo](../api/C_GuildInfo.md#guild_rename_name_check) |
| `GUILD_RENAME_REFUND_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | guildName: cstring, status: GuildErrorType | [C_GuildInfo](../api/C_GuildInfo.md#guild_rename_refund_result) |
| `GUILD_RENAME_REQUIRED` | ✓ | ✓ | ✓ | ✓ | ✓ | flagSet: bool | [C_GuildInfo](../api/C_GuildInfo.md#guild_rename_required) |
| `GUILD_RENAME_STATUS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | status: GuildRenameStatus | [C_GuildInfo](../api/C_GuildInfo.md#guild_rename_status_update) |
| `GUILD_REWARDS_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_rewards_list) |
| `GUILD_REWARDS_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_rewards_list_update) |
| `GUILD_ROSTER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | canRequestRosterUpdate: bool | [C_GuildInfo](../api/C_GuildInfo.md#guild_roster_update) |
| `GUILD_TRADESKILL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#guild_tradeskill_update) |
| `GX_RESTARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#gx_restarted) |
