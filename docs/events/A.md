# Events: A

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_CurrencyInfo](../api/C_CurrencyInfo.md#account_character_currency_data_received) |
| `ACCOUNT_CVARS_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Glue](../api/C_Glue.md#account_cvars_loaded) |
| `ACCOUNT_MONEY` | ✓ | ✓ | · | · | · |  | [C_CurrencyInfo](../api/C_CurrencyInfo.md#account_money) |
| `ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | currencyID: number | [C_AccountStore](../api/C_AccountStore.md#account_store_currency_available_updated) |
| `ACCOUNT_STORE_FRONT_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | storeFrontID: number | [C_AccountStore](../api/C_AccountStore.md#account_store_front_updated) |
| `ACCOUNT_STORE_ITEM_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_AccountStore](../api/C_AccountStore.md#account_store_item_info_updated) |
| `ACCOUNT_STORE_TRANSACTION_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ | result: AccountStoreTransactionResult | [C_AccountStore](../api/C_AccountStore.md#account_store_transaction_error) |
| `ACHIEVEMENT_EARNED` | ✓ | ✓ | ✓ | ✓ | ✓ | achievementID: number, alreadyEarned: bool? | [C_AchievementInfo](../api/C_AchievementInfo.md#achievement_earned) |
| `ACHIEVEMENT_PLAYER_NAME` | ✓ | ✓ | ✓ | ✓ | ✓ | achievementID: number | [C_AchievementInfo](../api/C_AchievementInfo.md#achievement_player_name) |
| `ACHIEVEMENT_SEARCH_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AchievementInfo](../api/C_AchievementInfo.md#achievement_search_updated) |
| `ACTIONBAR_HIDEGRID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_hidegrid) |
| `ACTIONBAR_PAGE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_page_changed) |
| `ACTIONBAR_SHOWGRID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_showgrid) |
| `ACTIONBAR_SHOW_BOTTOMLEFT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_show_bottomleft) |
| `ACTIONBAR_SLOT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number | [C_ActionBar](../api/C_ActionBar.md#actionbar_slot_changed) |
| `ACTIONBAR_UPDATE_COOLDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_update_cooldown) |
| `ACTIONBAR_UPDATE_STATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_update_state) |
| `ACTIONBAR_UPDATE_USABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#actionbar_update_usable) |
| `ACTION_COMBAT_ACTION_RANGE_CHECK_UPDATE` | · | ✓ | · | · | · | slot: luaIndex, isInRange: bool, checksRange: bool | [C_ActionBar](../api/C_ActionBar.md#action_combat_action_range_check_update) |
| `ACTION_RANGE_CHECK_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: luaIndex, isInRange: bool, checksRange: bool | [C_ActionBar](../api/C_ActionBar.md#action_range_check_update) |
| `ACTION_USABLE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | changes: ActionUsableState[] | [C_ActionBar](../api/C_ActionBar.md#action_usable_changed) |
| `ACTION_WILL_BIND_ITEM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Item](../api/C_Item.md#action_will_bind_item) |
| `ACTIVATE_GLYPH` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number | [C_GlyphInfo](../api/C_GlyphInfo.md#activate_glyph) |
| `ACTIVE_COMBAT_CONFIG_CHANGED` | ✓ | ✓ | · | · | · | configID: number | [C_ClassTalents](../api/C_ClassTalents.md#active_combat_config_changed) |
| `ACTIVE_DELVE_DATA_UPDATE` | ✓ | ✓ | · | · | · |  | [C_DelvesUI](../api/C_DelvesUI.md#active_delve_data_update) |
| `ACTIVE_GAME_MODE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | gameMode: GameMode | [C_GameRules](../api/C_GameRules.md#active_game_mode_updated) |
| `ACTIVE_PLAYER_SPECIALIZATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#active_player_specialization_changed) |
| `ACTIVE_TALENT_GROUP_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | curr: number, prev: number | [C_SpecializationInfo](../api/C_SpecializationInfo.md#active_talent_group_changed) |
| `ADAPTER_LIST_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#adapter_list_changed) |
| `ADDONS_UNLOADING` | ✓ | ✓ | ✓ | ✓ | ✓ | closingClient: bool | [C_AddOns](../api/C_AddOns.md#addons_unloading) |
| `ADDON_ACTION_BLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | isTainted: cstring, function: cstring | [C_RestrictedActions](../api/C_RestrictedActions.md#addon_action_blocked) |
| `ADDON_ACTION_FORBIDDEN` | ✓ | ✓ | ✓ | ✓ | ✓ | isTainted: cstring, function: cstring | [C_RestrictedActions](../api/C_RestrictedActions.md#addon_action_forbidden) |
| `ADDON_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ | addOnName: cstring, containsBindings: bool | [C_AddOns](../api/C_AddOns.md#addon_loaded) |
| `ADDON_RESTRICTION_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | type: AddOnRestrictionType, state: AddOnRestrictionState | [C_RestrictedActions](../api/C_RestrictedActions.md#addon_restriction_state_changed) |
| `ADD_NEIGHBORHOOD_CHARTER_SIGNATURE` | ✓ | ✓ | ✓ | ✓ | ✓ | signature: cstring | [C_Housing](../api/C_Housing.md#add_neighborhood_charter_signature) |
| `ADVENTURE_MAP_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureMap](../api/C_AdventureMap.md#adventure_map_close) |
| `ADVENTURE_MAP_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ | followerTypeID: number | [C_AdventureMap](../api/C_AdventureMap.md#adventure_map_open) |
| `ADVENTURE_MAP_QUEST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number | [C_AdventureMap](../api/C_AdventureMap.md#adventure_map_quest_update) |
| `ADVENTURE_MAP_UPDATE_INSETS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureMap](../api/C_AdventureMap.md#adventure_map_update_insets) |
| `ADVENTURE_MAP_UPDATE_POIS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureMap](../api/C_AdventureMap.md#adventure_map_update_pois) |
| `AJ_DUNGEON_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ | lfgDungeonID: number | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_dungeon_action) |
| `AJ_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_open) |
| `AJ_OPEN_COLLECTIONS_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_open_collections_action) |
| `AJ_PVE_LFG_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pve_lfg_action) |
| `AJ_PVP_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ | battleMasterListID: number | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_action) |
| `AJ_PVP_LFG_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_lfg_action) |
| `AJ_PVP_RBG_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_rbg_action) |
| `AJ_PVP_SKIRMISH_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_skirmish_action) |
| `AJ_PVP_SPECIAL_BG_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_special_bg_action) |
| `AJ_PVP_TRAINING_GROUNDS_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_pvp_training_grounds_action) |
| `AJ_QUEST_LOG_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number, uiMapID: number | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_quest_log_open) |
| `AJ_RAID_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ | lfgDungeonID: number | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_raid_action) |
| `AJ_REFRESH_DISPLAY` | ✓ | ✓ | ✓ | ✓ | ✓ | newAdventureNotice: bool | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_refresh_display) |
| `AJ_REWARD_DATA_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AdventureJournal](../api/C_AdventureJournal.md#aj_reward_data_received) |
| `ALERT_AGE_VERIFICATION_RESTRICTED` | ✓ | ✓ | · | · | · |  | [C_SocialRestrictions](../api/C_SocialRestrictions.md#alert_age_verification_restricted) |
| `ALERT_REGIONAL_CHAT_DISABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SocialRestrictions](../api/C_SocialRestrictions.md#alert_regional_chat_disabled) |
| `ALLIED_RACE_CLOSE` | ✓ | ✓ | · | · | · |  | [C_AlliedRaces](../api/C_AlliedRaces.md#allied_race_close) |
| `ALLIED_RACE_OPEN` | ✓ | ✓ | · | · | · | raceID: number | [C_AlliedRaces](../api/C_AlliedRaces.md#allied_race_open) |
| `ALTERNATIVE_DEFAULT_LANGUAGE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ChatInfo](../api/C_ChatInfo.md#alternative_default_language_changed) |
| `ANIMA_DIVERSION_CLOSE` | ✓ | ✓ | · | · | · |  | [C_AnimaDiversion](../api/C_AnimaDiversion.md#anima_diversion_close) |
| `ANIMA_DIVERSION_OPEN` | ✓ | ✓ | · | · | · | info: AnimaDiversionFrameInfo | [C_AnimaDiversion](../api/C_AnimaDiversion.md#anima_diversion_open) |
| `ANIMA_DIVERSION_TALENT_UPDATED` | ✓ | ✓ | · | · | · |  | [C_AnimaDiversion](../api/C_AnimaDiversion.md#anima_diversion_talent_updated) |
| `ARCHAEOLOGY_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ResearchInfo](../api/C_ResearchInfo.md#archaeology_closed) |
| `ARCHAEOLOGY_FIND_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | numFindsCompleted: number, totalFinds: number, researchBranchID: number | [C_ResearchInfo](../api/C_ResearchInfo.md#archaeology_find_complete) |
| `ARCHAEOLOGY_SURVEY_CAST` | ✓ | ✓ | ✓ | ✓ | ✓ | numFindsCompleted: number, totalFinds: number, researchBranchID: number, successfulFind: number | [C_ResearchInfo](../api/C_ResearchInfo.md#archaeology_survey_cast) |
| `ARCHAEOLOGY_TOGGLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ResearchInfo](../api/C_ResearchInfo.md#archaeology_toggle) |
| `AREA_POIS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AreaPoiInfo](../api/C_AreaPoiInfo.md#area_pois_updated) |
| `AREA_SPIRIT_HEALER_IN_RANGE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#area_spirit_healer_in_range) |
| `AREA_SPIRIT_HEALER_OUT_OF_RANGE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#area_spirit_healer_out_of_range) |
| `ARENA_COOLDOWNS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#arena_cooldowns_update) |
| `ARENA_CROWD_CONTROL_SPELL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, spellID: number | [Unit](../api/Unit.md#arena_crowd_control_spell_update) |
| `ARENA_OPPONENT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitToken: cstring, updateReason: cstring | [C_PvP](../api/C_PvP.md#arena_opponent_update) |
| `ARENA_PREP_OPPONENT_SPECIALIZATIONS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_prep_opponent_specializations) |
| `ARENA_REGISTRAR_CLOSED` | · | · | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_registrar_closed) |
| `ARENA_REGISTRAR_SHOW` | · | · | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_registrar_show) |
| `ARENA_REGISTRAR_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_registrar_update) |
| `ARENA_SEASON_WORLD_STATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_season_world_state) |
| `ARENA_TEAM_INVITE_REQUEST` | · | · | ✓ | ✓ | ✓ | inviter: cstring, teamName: cstring | [C_PvP](../api/C_PvP.md#arena_team_invite_request) |
| `ARENA_TEAM_ROSTER_UPDATE` | · | · | ✓ | ✓ | ✓ | allowQuery: bool? | [C_PvP](../api/C_PvP.md#arena_team_roster_update) |
| `ARENA_TEAM_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#arena_team_update) |
| `ARTIFACT_CLOSE` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_close) |
| `ARTIFACT_DIGSITE_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | researchBranchID: number | [C_ResearchInfo](../api/C_ResearchInfo.md#artifact_digsite_complete) |
| `ARTIFACT_ENDGAME_REFUND` | ✓ | ✓ | · | · | · | numRefundedPowers: number, refundedTier: ArtifactTiers, bagOrSlotIndex: luaIndex, slotIndex: luaIndex? | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_endgame_refund) |
| `ARTIFACT_RELIC_FORGE_CLOSE` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_relic_forge_close) |
| `ARTIFACT_RELIC_FORGE_PREVIEW_RELIC_CHANGED` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_relic_forge_preview_relic_changed) |
| `ARTIFACT_RELIC_FORGE_UPDATE` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_relic_forge_update) |
| `ARTIFACT_RELIC_INFO_RECEIVED` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_relic_info_received) |
| `ARTIFACT_RESPEC_PROMPT` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_respec_prompt) |
| `ARTIFACT_TIER_CHANGED` | ✓ | ✓ | · | · | · | newTier: luaIndex, bagOrSlotIndex: luaIndex, slotIndex: luaIndex? | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_tier_changed) |
| `ARTIFACT_UPDATE` | ✓ | ✓ | · | · | · | newItem: bool | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_update) |
| `ARTIFACT_XP_UPDATE` | ✓ | ✓ | · | · | · |  | [C_ArtifactUI](../api/C_ArtifactUI.md#artifact_xp_update) |
| `ASSISTED_COMBAT_ACTION_SPELL_CAST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AssistedCombat](../api/C_AssistedCombat.md#assisted_combat_action_spell_cast) |
| `AUCTION_BIDDER_LIST_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_bidder_list_update) |
| `AUCTION_CANCELED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_canceled) |
| `AUCTION_HOUSE_AUCTIONS_EXPIRED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_auctions_expired) |
| `AUCTION_HOUSE_AUCTION_CREATED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_auction_created) |
| `AUCTION_HOUSE_BROWSE_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_browse_failure) |
| `AUCTION_HOUSE_BROWSE_RESULTS_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | addedBrowseResults: BrowseResultInfo[] | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_browse_results_added) |
| `AUCTION_HOUSE_BROWSE_RESULTS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_browse_results_updated) |
| `AUCTION_HOUSE_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_closed) |
| `AUCTION_HOUSE_DISABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_disabled) |
| `AUCTION_HOUSE_FAVORITES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_favorites_updated) |
| `AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | purchasedItemDeliveryDelay: number, cancelledItemDeliveryDelay: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_item_delivery_delay_update) |
| `AUCTION_HOUSE_NEW_BID_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_new_bid_received) |
| `AUCTION_HOUSE_NEW_RESULTS_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemKey: ItemKey? | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_new_results_received) |
| `AUCTION_HOUSE_POST_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_post_error) |
| `AUCTION_HOUSE_POST_WARNING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_post_warning) |
| `AUCTION_HOUSE_PURCHASE_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_purchase_completed) |
| `AUCTION_HOUSE_SCRIPT_DEPRECATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_script_deprecated) |
| `AUCTION_HOUSE_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_show) |
| `AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ | commodityName: string, commodityQuantity: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_show_commodity_won_notification) |
| `AUCTION_HOUSE_SHOW_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ | error: AuctionHouseError | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_show_error) |
| `AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ | notification: AuctionHouseNotification, text: string, auctionID: number? | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_show_formatted_notification) |
| `AUCTION_HOUSE_SHOW_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ | notification: AuctionHouseNotification | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_show_notification) |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_throttled_message_dropped) |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_throttled_message_queued) |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_throttled_message_response_received) |
| `AUCTION_HOUSE_THROTTLED_MESSAGE_SENT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_throttled_message_sent) |
| `AUCTION_HOUSE_THROTTLED_SYSTEM_READY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_house_throttled_system_ready) |
| `AUCTION_ITEM_LIST_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_item_list_update) |
| `AUCTION_MULTISELL_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_multisell_failure) |
| `AUCTION_MULTISELL_START` | ✓ | ✓ | ✓ | ✓ | ✓ | numRepetitions: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_multisell_start) |
| `AUCTION_MULTISELL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | createdCount: number, totalToCreate: number | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_multisell_update) |
| `AUCTION_OWNED_LIST_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#auction_owned_list_update) |
| `AURA_DATA_PROVIDER_SWITCH` | ✓ | ✓ | ✓ | ✓ | ✓ | useRealDataProvider: bool | [C_UnitAuras](../api/C_UnitAuras.md#aura_data_provider_switch) |
| `AUTOFOLLOW_BEGIN` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [Unit](../api/Unit.md#autofollow_begin) |
| `AUTOFOLLOW_END` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#autofollow_end) |
| `AVAILABLE_GAME_MODES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GameRules](../api/C_GameRules.md#available_game_modes_updated) |
| `AVATAR_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | clubType: ClubType | [C_Club](../api/C_Club.md#avatar_list_updated) |
| `AVOIDANCE_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#avoidance_update) |
| `AZERITE_EMPOWERED_ITEM_EQUIPPED_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isHeartEquipped: bool | [C_AzeriteEmpoweredItem](../api/C_AzeriteEmpoweredItem.md#azerite_empowered_item_equipped_status_changed) |
| `AZERITE_EMPOWERED_ITEM_LOOTED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemLink: cstring | [C_Loot](../api/C_Loot.md#azerite_empowered_item_looted) |
| `AZERITE_EMPOWERED_ITEM_SELECTION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | azeriteEmpoweredItemLocation: AzeriteEmpoweredItemLocation (ItemLocationMixin) | [C_AzeriteEmpoweredItem](../api/C_AzeriteEmpoweredItem.md#azerite_empowered_item_selection_updated) |
| `AZERITE_ESSENCE_ACTIVATED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: AzeriteEssenceSlot, essenceID: number | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_activated) |
| `AZERITE_ESSENCE_ACTIVATION_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: AzeriteEssenceSlot, essenceID: number | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_activation_failed) |
| `AZERITE_ESSENCE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | essenceID: number, newRank: number | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_changed) |
| `AZERITE_ESSENCE_FORGE_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_forge_close) |
| `AZERITE_ESSENCE_FORGE_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_forge_open) |
| `AZERITE_ESSENCE_MILESTONE_UNLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | milestoneID: number | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_milestone_unlocked) |
| `AZERITE_ESSENCE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AzeriteEssence](../api/C_AzeriteEssence.md#azerite_essence_update) |
| `AZERITE_ITEM_ENABLED_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | enabled: bool | [C_AzeriteItem](../api/C_AzeriteItem.md#azerite_item_enabled_state_changed) |
| `AZERITE_ITEM_EXPERIENCE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | azeriteItemLocation: AzeriteItemLocation (ItemLocationMixin), oldExperienceAmount: number, newExperienceAmount: number | [C_AzeriteItem](../api/C_AzeriteItem.md#azerite_item_experience_changed) |
| `AZERITE_ITEM_POWER_LEVEL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | azeriteItemLocation: AzeriteItemLocation (ItemLocationMixin), oldPowerLevel: number, newPowerLevel: number, unlockedEmpoweredItemsInfo: UnlockedAzeriteEmpoweredItems[], azeriteItemID: number | [C_AzeriteItem](../api/C_AzeriteItem.md#azerite_item_power_level_changed) |
