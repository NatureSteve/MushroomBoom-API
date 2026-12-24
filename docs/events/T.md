# Events: T

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `TABARD_CANSAVE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#tabard_cansave_changed) |
| `TABARD_SAVE_PENDING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#tabard_save_pending) |
| `TALENTS_INVOLUNTARILY_RESET` | ✓ | ✓ | ✓ | ✓ | ✓ | isPetTalents: bool | [C_SpecializationInfo](../api/C_SpecializationInfo.md#talents_involuntarily_reset) |
| `TALENT_GROUP_ROLE_CHANGED` | · | · | ✓ | ✓ | ✓ | groupIndex: number, newRole: cstring | [C_PaperDollInfo](../api/C_PaperDollInfo.md#talent_group_role_changed) |
| `TALE_RUN_CLEAR_RESULT` | · | ✓ | · | · | · | success: bool | [C_DelvesUI](../api/C_DelvesUI.md#tale_run_clear_result) |
| `TALKINGHEAD_CLOSE` | ✓ | ✓ | · | · | · |  | [C_TalkingHead](../api/C_TalkingHead.md#talkinghead_close) |
| `TALKINGHEAD_REQUESTED` | ✓ | ✓ | · | · | · |  | [C_TalkingHead](../api/C_TalkingHead.md#talkinghead_requested) |
| `TASK_PROGRESS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestLog](../api/C_QuestLog.md#task_progress_update) |
| `TAXIMAP_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TaxiMap](../api/C_TaxiMap.md#taximap_closed) |
| `TAXIMAP_OPENED` | ✓ | ✓ | ✓ | ✓ | ✓ | system: number | [C_TaxiMap](../api/C_TaxiMap.md#taximap_opened) |
| `TAXI_NODE_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TaxiMap](../api/C_TaxiMap.md#taxi_node_status_changed) |
| `TIME_PLAYED_MSG` | ✓ | ✓ | ✓ | ✓ | ✓ | totalTimePlayed: number, timePlayedThisLevel: number | [C_System](../api/C_System.md#time_played_msg) |
| `TOGGLE_CONSOLE` | ✓ | ✓ | ✓ | ✓ | ✓ | showConsole: bool? | [Console](../api/Console.md#toggle_console) |
| `TOKEN_AUCTION_SOLD` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_auction_sold) |
| `TOKEN_BUY_CONFIRM_REQUIRED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_buy_confirm_required) |
| `TOKEN_BUY_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_WowTokenUI](../api/C_WowTokenUI.md#token_buy_result) |
| `TOKEN_CAN_VETERAN_BUY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_WowTokenUI](../api/C_WowTokenUI.md#token_can_veteran_buy_update) |
| `TOKEN_DISTRIBUTIONS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_WowTokenUI](../api/C_WowTokenUI.md#token_distributions_updated) |
| `TOKEN_MARKET_PRICE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_WowTokenUI](../api/C_WowTokenUI.md#token_market_price_updated) |
| `TOKEN_REDEEM_BALANCE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_redeem_balance_updated) |
| `TOKEN_REDEEM_CONFIRM_REQUIRED` | ✓ | ✓ | ✓ | ✓ | ✓ | choiceType: luaIndex | [C_WowTokenUI](../api/C_WowTokenUI.md#token_redeem_confirm_required) |
| `TOKEN_REDEEM_FRAME_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_redeem_frame_show) |
| `TOKEN_REDEEM_GAME_TIME_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_redeem_game_time_updated) |
| `TOKEN_REDEEM_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: luaIndex, choiceType: luaIndex | [C_WowTokenUI](../api/C_WowTokenUI.md#token_redeem_result) |
| `TOKEN_SELL_CONFIRMED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_sell_confirmed) |
| `TOKEN_SELL_CONFIRM_REQUIRED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_sell_confirm_required) |
| `TOKEN_SELL_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_WowTokenUI](../api/C_WowTokenUI.md#token_sell_result) |
| `TOKEN_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowTokenUI](../api/C_WowTokenUI.md#token_status_changed) |
| `TOOLTIP_DATA_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | dataInstanceID: number? | [C_TooltipInfo](../api/C_TooltipInfo.md#tooltip_data_update) |
| `TOOLTIP_SHOW_ITEM_COMPARISON` | ✓ | ✓ | ✓ | ✓ | ✓ | comparisonItem: TooltipComparisonItem, tooltip: Tooltip, anchorFrame: SimpleFrame? | [C_TooltipComparison](../api/C_TooltipComparison.md#tooltip_show_item_comparison) · **Callback event** |
| `TOYS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number?, isNew: bool?, hasFanfare: bool? | [C_ToyBoxInfo](../api/C_ToyBoxInfo.md#toys_updated) |
| `TRACKABLE_INFO_UPDATE` | ✓ | ✓ | · | · | · | type: ContentTrackingType, id: number | [C_ContentTracking](../api/C_ContentTracking.md#trackable_info_update) |
| `TRACKED_ACHIEVEMENT_LIST_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | achievementID: number?, added: bool? | [C_AchievementInfo](../api/C_AchievementInfo.md#tracked_achievement_list_changed) |
| `TRACKED_ACHIEVEMENT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | achievementID: number, criteriaID: number?, elapsed: time_t?, duration: number? | [C_AchievementInfo](../api/C_AchievementInfo.md#tracked_achievement_update) |
| `TRACKED_HOUSE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | trackedHouse: WOWGUID? | [C_Housing](../api/C_Housing.md#tracked_house_changed) |
| `TRACKED_RECIPE_UPDATE` | ✓ | ✓ | · | · | · | recipeID: number, tracked: bool | [C_TradeSkillUI](../api/C_TradeSkillUI.md#tracked_recipe_update) |
| `TRACKING_TARGET_INFO_UPDATE` | ✓ | ✓ | · | · | · | targetType: ContentTrackingTargetType, targetID: number | [C_ContentTracking](../api/C_ContentTracking.md#tracking_target_info_update) |
| `TRADE_ACCEPT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | playerAccepted: number, targetAccepted: number | [C_TradeInfo](../api/C_TradeInfo.md#trade_accept_update) |
| `TRADE_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_closed) |
| `TRADE_CURRENCY_CHANGED` | ✓ | ✓ | · | · | · |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_currency_changed) |
| `TRADE_MONEY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_money_changed) |
| `TRADE_PLAYER_ITEM_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | tradeSlotIndex: number | [C_TradeInfo](../api/C_TradeInfo.md#trade_player_item_changed) |
| `TRADE_POTENTIAL_BIND_ENCHANT` | ✓ | ✓ | ✓ | ✓ | ✓ | canBecomeBoundForTrade: bool | [C_TradeInfo](../api/C_TradeInfo.md#trade_potential_bind_enchant) |
| `TRADE_POTENTIAL_REMOVE_TRANSMOG` | ✓ | ✓ | · | · | · | itemLink: cstring, tradeSlotIndex: number | [C_TradeInfo](../api/C_TradeInfo.md#trade_potential_remove_transmog) |
| `TRADE_REPLACE_ENCHANT` | ✓ | ✓ | ✓ | ✓ | ✓ | existing: cstring, replacement: cstring | [C_Item](../api/C_Item.md#trade_replace_enchant) |
| `TRADE_REQUEST` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [C_TradeInfo](../api/C_TradeInfo.md#trade_request) |
| `TRADE_REQUEST_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_request_cancel) |
| `TRADE_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_show) |
| `TRADE_SKILL_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_close) |
| `TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED` | ✓ | ✓ | · | · | · | itemID: number | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_crafting_reagent_bonus_text_updated) |
| `TRADE_SKILL_CRAFT_BEGIN` | ✓ | ✓ | · | · | · | recipeSpellID: number | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_craft_begin) |
| `TRADE_SKILL_CURRENCY_REWARD_RESULT` | ✓ | ✓ | · | · | · | data: CraftingCurrencyResultData | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_currency_reward_result) |
| `TRADE_SKILL_DATA_SOURCE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_data_source_changed) |
| `TRADE_SKILL_DATA_SOURCE_CHANGING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_data_source_changing) |
| `TRADE_SKILL_DETAILS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_details_update) |
| `TRADE_SKILL_FAVORITES_CHANGED` | ✓ | ✓ | · | · | · | isFavorite: bool, recipeSpellID: number | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_favorites_changed) |
| `TRADE_SKILL_FILTER_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_filter_update) |
| `TRADE_SKILL_ITEM_CRAFTED_RESULT` | ✓ | ✓ | · | · | · | data: CraftingItemResultData | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_item_crafted_result) |
| `TRADE_SKILL_ITEM_UPDATE` | ✓ | ✓ | · | · | · | itemGUID: WOWGUID | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_item_update) |
| `TRADE_SKILL_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_list_update) |
| `TRADE_SKILL_NAME_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_name_update) |
| `TRADE_SKILL_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_show) |
| `TRADE_SKILL_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#trade_skill_update) |
| `TRADE_TARGET_ITEM_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | tradeSlotIndex: number | [C_TradeInfo](../api/C_TradeInfo.md#trade_target_item_changed) |
| `TRADE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_update) |
| `TRADE_UPDATE_WARNINGS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#trade_update_warnings) |
| `TRAINER_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Trainer](../api/C_Trainer.md#trainer_closed) |
| `TRAINER_DESCRIPTION_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Trainer](../api/C_Trainer.md#trainer_description_update) |
| `TRAINER_SERVICE_INFO_NAME_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Trainer](../api/C_Trainer.md#trainer_service_info_name_update) |
| `TRAINER_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Trainer](../api/C_Trainer.md#trainer_show) |
| `TRAINER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Trainer](../api/C_Trainer.md#trainer_update) |
| `TRAINING_GROUNDS_ENABLED_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#training_grounds_enabled_status_updated) |
| `TRAIT_COND_INFO_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | condID: number | [C_Traits](../api/C_Traits.md#trait_cond_info_changed) |
| `TRAIT_CONFIG_CREATED` | ✓ | ✓ | ✓ | ✓ | ✓ | configInfo: TraitConfigInfo | [C_Traits](../api/C_Traits.md#trait_config_created) |
| `TRAIT_CONFIG_DELETED` | ✓ | ✓ | ✓ | ✓ | ✓ | configID: number | [C_Traits](../api/C_Traits.md#trait_config_deleted) |
| `TRAIT_CONFIG_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Traits](../api/C_Traits.md#trait_config_list_updated) |
| `TRAIT_CONFIG_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | configID: number | [C_Traits](../api/C_Traits.md#trait_config_updated) |
| `TRAIT_NODE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | nodeID: number | [C_Traits](../api/C_Traits.md#trait_node_changed) |
| `TRAIT_NODE_CHANGED_PARTIAL` | ✓ | ✓ | ✓ | ✓ | ✓ | ID: number, info: TraitNodeInfoPartial | [C_Traits](../api/C_Traits.md#trait_node_changed_partial) |
| `TRAIT_NODE_ENTRY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | nodeEntryID: number | [C_Traits](../api/C_Traits.md#trait_node_entry_updated) |
| `TRAIT_SUB_TREE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | subTreeID: number | [C_Traits](../api/C_Traits.md#trait_sub_tree_changed) |
| `TRAIT_SYSTEM_INTERACTION_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ | treeID: number | [C_Traits](../api/C_Traits.md#trait_system_interaction_started) |
| `TRAIT_SYSTEM_NPC_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Traits](../api/C_Traits.md#trait_system_npc_closed) |
| `TRAIT_TREE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | treeID: number | [C_Traits](../api/C_Traits.md#trait_tree_changed) |
| `TRAIT_TREE_CURRENCY_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | treeID: number | [C_Traits](../api/C_Traits.md#trait_tree_currency_info_updated) |
| `TRANSMOGRIFY_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmogrify_close) |
| `TRANSMOGRIFY_ITEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmogrify_item_update) |
| `TRANSMOGRIFY_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmogrify_open) |
| `TRANSMOGRIFY_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ | transmogLocation: TransmogLocation (TransmogLocationMixin) | [C_Transmog](../api/C_Transmog.md#transmogrify_success) |
| `TRANSMOGRIFY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | transmogLocation: TransmogLocation (TransmogLocationMixin)?, action: cstring? | [C_Transmog](../api/C_Transmog.md#transmogrify_update) |
| `TRANSMOG_COLLECTION_CAMERA_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmog_collection_camera_update) |
| `TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | itemAppearanceID: number, isFavorite: bool | [C_Transmog](../api/C_Transmog.md#transmog_collection_item_favorite_update) |
| `TRANSMOG_COLLECTION_ITEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmog_collection_item_update) |
| `TRANSMOG_COLLECTION_SOURCE_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemModifiedAppearanceID: number | [C_Transmog](../api/C_Transmog.md#transmog_collection_source_added) |
| `TRANSMOG_COLLECTION_SOURCE_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemModifiedAppearanceID: number | [C_Transmog](../api/C_Transmog.md#transmog_collection_source_removed) |
| `TRANSMOG_COLLECTION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | collectionIndex: luaIndex?, modID: number?, itemAppearanceID: number?, reason: cstring? | [C_Transmog](../api/C_Transmog.md#transmog_collection_updated) |
| `TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemModifiedAppearanceID: number | [C_Transmog](../api/C_Transmog.md#transmog_cosmetic_collection_source_added) |
| `TRANSMOG_CUSTOM_SETS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EquipmentSet](../api/C_EquipmentSet.md#transmog_custom_sets_changed) |
| `TRANSMOG_DISPLAYED_OUTFIT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#transmog_displayed_outfit_changed) |
| `TRANSMOG_OUTFITS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | newOutfitID: number? | [C_TransmogOutfitInfo](../api/C_TransmogOutfitInfo.md#transmog_outfits_changed) |
| `TRANSMOG_SEARCH_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | searchType: TransmogSearchType, collectionType: TransmogCollectionType? | [C_Transmog](../api/C_Transmog.md#transmog_search_updated) |
| `TRANSMOG_SETS_UPDATE_FAVORITE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Transmog](../api/C_Transmog.md#transmog_sets_update_favorite) |
| `TRANSMOG_SOURCE_COLLECTABILITY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | itemModifiedAppearanceID: number, collectable: bool | [C_Transmog](../api/C_Transmog.md#transmog_source_collectability_update) |
| `TREASURE_PICKER_CACHE_FLUSH` | ✓ | ✓ | · | · | · |  | [C_QuestLog](../api/C_QuestLog.md#treasure_picker_cache_flush) |
| `TRIAL_CAP_REACHED_MONEY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#trial_cap_reached_money) |
| `TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ | nodeFinishedOn: number | [C_Traits](../api/C_Traits.md#try_purchase_to_node_partial_success) |
| `TUTORIAL_COMBAT_EVENT` | ✓ | ✓ | · | · | · |  | [C_Tutorial](../api/C_Tutorial.md#tutorial_combat_event) |
| `TUTORIAL_HIGHLIGHT_SPELL` | ✓ | ✓ | · | · | · | spellID: number, tutorialGlobalStringTag: cstring | [C_Tutorial](../api/C_Tutorial.md#tutorial_highlight_spell) |
| `TUTORIAL_TRIGGER` | ✓ | ✓ | ✓ | ✓ | ✓ | tutorialIndex: number, forceShow: bool | [C_Tutorial](../api/C_Tutorial.md#tutorial_trigger) |
| `TUTORIAL_UNHIGHLIGHT_SPELL` | ✓ | ✓ | · | · | · |  | [C_Tutorial](../api/C_Tutorial.md#tutorial_unhighlight_spell) |
