# Events: S

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `SAVED_VARIABLES_TOO_LARGE` | ✓ | ✓ | ✓ | ✓ | ✓ | addOnName: cstring | [C_AddOns](../api/C_AddOns.md#saved_variables_too_large) |
| `SCENARIO_BONUS_OBJECTIVE_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | bonusObjectiveID: number | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_bonus_objective_complete) |
| `SCENARIO_BONUS_VISIBILITY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_bonus_visibility_update) |
| `SCENARIO_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number?, xp: number?, money: number? | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_completed) |
| `SCENARIO_CRITERIA_SHOW_STATE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | show: bool | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_criteria_show_state_update) |
| `SCENARIO_CRITERIA_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | criteriaID: number | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_criteria_update) |
| `SCENARIO_POI_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_poi_update) |
| `SCENARIO_SPELL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_spell_update) |
| `SCENARIO_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | newStep: bool? | [C_ScenarioInfo](../api/C_ScenarioInfo.md#scenario_update) |
| `SCRAPPING_MACHINE_ITEM_ADDED` | ✓ | ✓ | · | · | · | index: number | [C_ScrappingMachineUI](../api/C_ScrappingMachineUI.md#scrapping_machine_item_added) |
| `SCRAPPING_MACHINE_ITEM_REMOVED` | ✓ | ✓ | · | · | · | index: number | [C_ScrappingMachineUI](../api/C_ScrappingMachineUI.md#scrapping_machine_item_removed) |
| `SCRAPPING_MACHINE_PENDING_ITEM_CHANGED` | ✓ | ✓ | · | · | · |  | [C_ScrappingMachineUI](../api/C_ScrappingMachineUI.md#scrapping_machine_pending_item_changed) |
| `SCRAPPING_MACHINE_SCRAPPING_FINISHED` | ✓ | ✓ | · | · | · |  | [C_ScrappingMachineUI](../api/C_ScrappingMachineUI.md#scrapping_machine_scrapping_finished) |
| `SCREENSHOT_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#screenshot_failed) |
| `SCREENSHOT_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#screenshot_started) |
| `SCREENSHOT_SUCCEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#screenshot_succeeded) |
| `SCRIBE_CLASS_CHANGED` | · | ✓ | · | · | · | classID: ScribeClassID | [C_ScribeUI](../api/C_ScribeUI.md#scribe_class_changed) |
| `SCRIPTED_ANIMATIONS_UPDATE` | ✓ | ✓ | · | · | · |  | [C_ScriptedAnimations](../api/C_ScriptedAnimations.md#scripted_animations_update) |
| `SEARCH_DB_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#search_db_loaded) |
| `SECURE_TRANSFER_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_cancel) |
| `SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE` | ✓ | · | ✓ | ✓ | ✓ |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_confirm_housing_purchase) |
| `SECURE_TRANSFER_CONFIRM_SEND_MAIL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_confirm_send_mail) |
| `SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY` | ✓ | ✓ | · | · | · |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_confirm_take_mail_money) |
| `SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_confirm_trade_accept) |
| `SECURE_TRANSFER_CONFIRM_VC_PRODUCT_PURCHASE` | · | ✓ | · | · | · |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_confirm_vc_product_purchase) |
| `SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SecureTransfer](../api/C_SecureTransfer.md#secure_transfer_housing_currency_purchase_confirmation) |
| `SELECTED_LOADOUT_CHANGED` | ✓ | ✓ | · | · | · |  | [C_ClassTalents](../api/C_ClassTalents.md#selected_loadout_changed) |
| `SELF_RES_SPELL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#self_res_spell_changed) |
| `SEND_MAIL_COD_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#send_mail_cod_changed) |
| `SEND_MAIL_MONEY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#send_mail_money_changed) |
| `SETTINGS_HEADER_TEXT_UPDATE` | ✓ | ✓ | · | · | · |  | [C_GameRules](../api/C_GameRules.md#settings_header_text_update) |
| `SETTINGS_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SettingsUtil](../api/C_SettingsUtil.md#settings_loaded) |
| `SETTINGS_PANEL_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ | openToCategoryID: number?, scrollToElementName: stringView? | [C_SettingsUtil](../api/C_SettingsUtil.md#settings_panel_open) |
| `SET_SEEN_PRODUCTS` | ✓ | ✓ | ✓ | ✓ | ✓ | productIds: number[] | [C_CatalogShop](../api/C_CatalogShop.md#set_seen_products) |
| `SHARD_TRANSFER` | ✓ | ✓ | · | · | · |  | [C_System](../api/C_System.md#shard_transfer) |
| `SHARD_TRANSFER_CANCELLED` | ✓ | ✓ | · | · | · |  | [C_System](../api/C_System.md#shard_transfer_cancelled) |
| `SHARD_TRANSFER_IMMINENT` | ✓ | ✓ | · | · | · |  | [C_System](../api/C_System.md#shard_transfer_imminent) |
| `SHIPMENT_CRAFTER_CLOSED` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#shipment_crafter_closed) |
| `SHIPMENT_CRAFTER_INFO` | ✓ | ✓ | · | · | · | success: number, shipmentCount: number, maxShipments: number, ownedShipments: number, plotInstanceID: number | [C_Garrison](../api/C_Garrison.md#shipment_crafter_info) |
| `SHIPMENT_CRAFTER_OPENED` | ✓ | ✓ | · | · | · | charShipmentContainerID: number | [C_Garrison](../api/C_Garrison.md#shipment_crafter_opened) |
| `SHIPMENT_CRAFTER_REAGENT_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Garrison](../api/C_Garrison.md#shipment_crafter_reagent_update) |
| `SHIPMENT_UPDATE` | ✓ | ✓ | · | · | · | shipmentStarted: bool?, hasAttachedFollower: bool? | [C_Garrison](../api/C_Garrison.md#shipment_update) |
| `SHOW_DELVES_COMPANION_CONFIGURATION_UI` | ✓ | ✓ | · | · | · |  | [C_DelvesUI](../api/C_DelvesUI.md#show_delves_companion_configuration_ui) |
| `SHOW_END_OF_MATCH_UI` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EndOfMatchUI](../api/C_EndOfMatchUI.md#show_end_of_match_ui) |
| `SHOW_FACTION_SELECT_UI` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#show_faction_select_ui) |
| `SHOW_HYPERLINK_TOOLTIP` | ✓ | ✓ | ✓ | ✓ | ✓ | hyperlink: string | [C_TooltipInfo](../api/C_TooltipInfo.md#show_hyperlink_tooltip) |
| `SHOW_JOURNEYS_UI` | ✓ | ✓ | · | · | · | factionID: number | [C_EncounterJournal](../api/C_EncounterJournal.md#show_journeys_ui) |
| `SHOW_LFG_EXPAND_SEARCH_PROMPT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#show_lfg_expand_search_prompt) |
| `SHOW_LOOT_TOAST` | ✓ | ✓ | ✓ | ✓ | ✓ | typeIdentifier: cstring, itemLink: cstring, quantity: number, specID: number, sex: number, personalLootToast: bool, toastMethod: number, lessAwesome: bool, upgraded: bool, corrupted: bool | [C_Loot](../api/C_Loot.md#show_loot_toast) |
| `SHOW_LOOT_TOAST_LEGENDARY_LOOTED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemLink: cstring | [C_Loot](../api/C_Loot.md#show_loot_toast_legendary_looted) |
| `SHOW_LOOT_TOAST_UPGRADE` | ✓ | ✓ | ✓ | ✓ | ✓ | itemLink: cstring, quantity: number, specID: number, sex: number, baseQuality: number, personalLootToast: bool, lessAwesome: bool | [C_Loot](../api/C_Loot.md#show_loot_toast_upgrade) |
| `SHOW_NEIGHBORHOOD_OWNERSHIP_TRANSFER_DIALOG` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodName: cstring, cosmeticOwnerName: cstring | [C_Housing](../api/C_Housing.md#show_neighborhood_ownership_transfer_dialog) |
| `SHOW_NEW_PRODUCT_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_CatalogShop](../api/C_CatalogShop.md#show_new_product_notification) |
| `SHOW_PARTY_POSE_UI` | ✓ | ✓ | ✓ | ✓ | ✓ | mapID: number, won: bool | [C_PartyPose](../api/C_PartyPose.md#show_party_pose_ui) |
| `SHOW_PLAYER_EVICTED_DIALOG` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#show_player_evicted_dialog) |
| `SHOW_PVP_FACTION_LOOT_TOAST` | ✓ | ✓ | ✓ | ✓ | ✓ | typeIdentifier: cstring, itemLink: cstring, quantity: number, specID: number, sex: number, personalLootToast: bool, lessAwesome: bool | [C_Loot](../api/C_Loot.md#show_pvp_faction_loot_toast) |
| `SHOW_RATED_PVP_REWARD_TOAST` | ✓ | ✓ | ✓ | ✓ | ✓ | typeIdentifier: cstring, itemLink: cstring, quantity: number, specID: number, sex: number, personalLootToast: bool, lessAwesome: bool | [C_Loot](../api/C_Loot.md#show_rated_pvp_reward_toast) |
| `SHOW_STAIR_DIRECTION_CONFIRMATION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#show_stair_direction_confirmation) |
| `SHOW_SUBSCRIPTION_INTERSTITIAL` | ✓ | ✓ | · | · | · | type: SubscriptionInterstitialType | [Expansion](../api/Expansion.md#show_subscription_interstitial) |
| `SHOW_SUBTITLE` | ✓ | ✓ | ✓ | ✓ | ✓ | subtitle: cstring, sender: cstring? | [Cinematic](../api/Cinematic.md#show_subtitle) |
| `SIMPLE_BROWSER_POPUP` | ✓ | ✓ | ✓ | ✓ | ✓ | url: string | [C_Browser](../api/C_Browser.md#simple_browser_popup) |
| `SIMPLE_BROWSER_SOCIAL_CALLBACK_INVOKED` | ✓ | ✓ | ✓ | ✓ | ✓ | url: string | [C_Browser](../api/C_Browser.md#simple_browser_social_callback_invoked) |
| `SIMPLE_BROWSER_WEB_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ | errorCode: number | [C_Browser](../api/C_Browser.md#simple_browser_web_error) |
| `SIMPLE_BROWSER_WEB_PROXY_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Browser](../api/C_Browser.md#simple_browser_web_proxy_failed) |
| `SIMPLE_CHECKOUT_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Browser](../api/C_Browser.md#simple_checkout_closed) |
| `SKILL_LINES_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SkillInfo](../api/C_SkillInfo.md#skill_lines_changed) |
| `SKILL_LINE_SPECS_RANKS_CHANGED` | ✓ | ✓ | · | · | · |  | [C_ProfSpecs](../api/C_ProfSpecs.md#skill_line_specs_ranks_changed) |
| `SKILL_LINE_SPECS_UNLOCKED` | ✓ | ✓ | · | · | · | skillLineID: number, tradeSkillID: number | [C_ProfSpecs](../api/C_ProfSpecs.md#skill_line_specs_unlocked) |
| `SOCIAL_QUEUE_CONFIG_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SocialQueue](../api/C_SocialQueue.md#social_queue_config_updated) |
| `SOCIAL_QUEUE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | groupGUID: WOWGUID, numAddedItems: number? | [C_SocialQueue](../api/C_SocialQueue.md#social_queue_update) |
| `SOCIAL_UI_FRIENDS_LIST_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_FriendList](../api/C_FriendList.md#social_ui_friends_list_system_status_updated) |
| `SOCIAL_UI_RAID_LIST_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_PartyInfo](../api/C_PartyInfo.md#social_ui_raid_list_system_status_updated) |
| `SOCIAL_UI_SOCIAL_QUEUE_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_SocialQueue](../api/C_SocialQueue.md#social_ui_social_queue_system_status_updated) |
| `SOCIAL_UI_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_SocialUI](../api/C_SocialUI.md#social_ui_system_status_updated) |
| `SOCKET_INFO_ACCEPT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_accept) |
| `SOCKET_INFO_BIND_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_bind_confirm) |
| `SOCKET_INFO_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_close) |
| `SOCKET_INFO_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_failure) |
| `SOCKET_INFO_REFUNDABLE_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_refundable_confirm) |
| `SOCKET_INFO_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_success) |
| `SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | uiType: ItemSocketInfoUIType | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_ui_event_registration_update) |
| `SOCKET_INFO_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemSocketInfo](../api/C_ItemSocketInfo.md#socket_info_update) |
| `SOULBIND_ACTIVATED` | ✓ | ✓ | · | · | · | soulbindID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_activated) |
| `SOULBIND_CONDUIT_COLLECTION_CLEARED` | ✓ | ✓ | · | · | · |  | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_conduit_collection_cleared) |
| `SOULBIND_CONDUIT_COLLECTION_REMOVED` | ✓ | ✓ | · | · | · | conduitID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_conduit_collection_removed) |
| `SOULBIND_CONDUIT_COLLECTION_UPDATED` | ✓ | ✓ | · | · | · | collectionData: ConduitCollectionData | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_conduit_collection_updated) |
| `SOULBIND_CONDUIT_INSTALLED` | ✓ | ✓ | · | · | · | nodeID: number, data: SoulbindConduitData | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_conduit_installed) |
| `SOULBIND_CONDUIT_UNINSTALLED` | ✓ | ✓ | · | · | · | nodeID: number, data: SoulbindConduitData | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_conduit_uninstalled) |
| `SOULBIND_FORGE_INTERACTION_ENDED` | ✓ | ✓ | · | · | · |  | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_forge_interaction_ended) |
| `SOULBIND_FORGE_INTERACTION_STARTED` | ✓ | ✓ | · | · | · |  | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_forge_interaction_started) |
| `SOULBIND_NODE_LEARNED` | ✓ | ✓ | · | · | · | nodeID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_node_learned) |
| `SOULBIND_NODE_UNLEARNED` | ✓ | ✓ | · | · | · | nodeID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_node_unlearned) |
| `SOULBIND_NODE_UPDATED` | ✓ | ✓ | · | · | · | nodeID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_node_updated) |
| `SOULBIND_PATH_CHANGED` | ✓ | ✓ | · | · | · |  | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_path_changed) |
| `SOULBIND_PENDING_CONDUIT_CHANGED` | ✓ | ✓ | · | · | · | nodeID: number, conduitID: number | [C_Soulbinds](../api/C_Soulbinds.md#soulbind_pending_conduit_changed) |
| `SOUNDKIT_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ | soundHandle: number | [C_Sound](../api/C_Sound.md#soundkit_finished) |
| `SOUND_DEVICE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Sound](../api/C_Sound.md#sound_device_update) |
| `SPECIALIZATION_CHANGE_CAST_FAILED` | ✓ | ✓ | · | · | · |  | [C_ClassTalents](../api/C_ClassTalents.md#specialization_change_cast_failed) |
| `SPEC_INVOLUNTARILY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isPet: bool | [C_SpecializationInfo](../api/C_SpecializationInfo.md#spec_involuntarily_changed) |
| `SPEED_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#speed_update) |
| `SPELLS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#spells_changed) |
| `SPELL_ACTIVATION_OVERLAY_GLOW_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number | [C_SpellActivationOverlay](../api/C_SpellActivationOverlay.md#spell_activation_overlay_glow_hide) |
| `SPELL_ACTIVATION_OVERLAY_GLOW_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number | [C_SpellActivationOverlay](../api/C_SpellActivationOverlay.md#spell_activation_overlay_glow_show) |
| `SPELL_ACTIVATION_OVERLAY_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number? | [C_SpellActivationOverlay](../api/C_SpellActivationOverlay.md#spell_activation_overlay_hide) |
| `SPELL_ACTIVATION_OVERLAY_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, overlayFileDataID: number, locationType: ScreenLocationType, scale: number, r: number, g: number, b: number | [C_SpellActivationOverlay](../api/C_SpellActivationOverlay.md#spell_activation_overlay_show) |
| `SPELL_CONFIRMATION_PROMPT` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, effectValue: number, message: cstring, duration: number, currencyTypesID: number, currencyCost: number, currentDifficulty: number, displayItemID: number, itemContext: number, treasureContextLevel: number | [Unit](../api/Unit.md#spell_confirmation_prompt) |
| `SPELL_CONFIRMATION_TIMEOUT` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, effectValue: number | [Unit](../api/Unit.md#spell_confirmation_timeout) |
| `SPELL_DATA_LOAD_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, success: bool | [C_Spell](../api/C_Spell.md#spell_data_load_result) |
| `SPELL_FLYOUT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | flyoutID: number?, spellID: number?, isLearned: bool? | [C_SpellBook](../api/C_SpellBook.md#spell_flyout_update) |
| `SPELL_POWER_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#spell_power_changed) |
| `SPELL_PUSHED_TO_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, slot: luaIndex, page: luaIndex | [C_SpellBook](../api/C_SpellBook.md#spell_pushed_to_actionbar) |
| `SPELL_PUSHED_TO_FLYOUT_ON_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, flyoutSlot: luaIndex, flyoutPage: luaIndex | [C_SpellBook](../api/C_SpellBook.md#spell_pushed_to_flyout_on_actionbar) |
| `SPELL_RANGE_CHECK_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | spellIdentifier: SpellIdentifier, isInRange: bool, checksRange: bool | [C_Spell](../api/C_Spell.md#spell_range_check_update) |
| `SPELL_TEXT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number | [C_Spell](../api/C_Spell.md#spell_text_update) |
| `SPELL_UPDATE_CHARGES` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#spell_update_charges) |
| `SPELL_UPDATE_COOLDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number?, baseSpellID: number?, category: number?, startRecoveryCategory: number?, itemID: number? | [C_SpellBook](../api/C_SpellBook.md#spell_update_cooldown) |
| `SPELL_UPDATE_ICON` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number? | [C_SpellBook](../api/C_SpellBook.md#spell_update_icon) |
| `SPELL_UPDATE_USABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#spell_update_usable) |
| `SPELL_UPDATE_USES` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, baseSpellID: number? | [C_SpellBook](../api/C_SpellBook.md#spell_update_uses) |
| `STARTER_BUILD_ACTIVATION_FAILED` | ✓ | ✓ | · | · | · |  | [C_ClassTalents](../api/C_ClassTalents.md#starter_build_activation_failed) |
| `START_AUTOREPEAT_SPELL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#start_autorepeat_spell) |
| `START_LOOT_ROLL` | ✓ | ✓ | ✓ | ✓ | ✓ | rollID: number, rollTime: number, lootHandle: number? | [C_Loot](../api/C_Loot.md#start_loot_roll) |
| `START_PLAYER_COUNTDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ | initiatedBy: WOWGUID, timeRemaining: time_t, totalTime: time_t, informChat: bool, initiatedByName: string? | [C_WorldStateInfo](../api/C_WorldStateInfo.md#start_player_countdown) |
| `START_TIMER` | ✓ | ✓ | ✓ | ✓ | ✓ | timerType: StartTimerType, timeRemaining: time_t, totalTime: time_t | [C_WorldStateInfo](../api/C_WorldStateInfo.md#start_timer) |
| `STOP_AUTOREPEAT_SPELL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#stop_autorepeat_spell) |
| `STOP_MOVIE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Cinematic](../api/Cinematic.md#stop_movie) |
| `STOP_TIMER_OF_TYPE` | ✓ | ✓ | ✓ | ✓ | ✓ | timerType: StartTimerType | [C_WorldStateInfo](../api/C_WorldStateInfo.md#stop_timer_of_type) |
| `STORE_FRONT_STATE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | storeFrontID: number | [C_AccountStore](../api/C_AccountStore.md#store_front_state_updated) |
| `STREAMING_ICON` | ✓ | ✓ | ✓ | ✓ | ✓ | streamingStatus: number | [C_System](../api/C_System.md#streaming_icon) |
| `STREAM_VIEW_MARKER_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | clubId: ClubId, streamId: ClubStreamId, lastReadTime: BigUInteger? | [C_Club](../api/C_Club.md#stream_view_marker_updated) |
| `STURDINESS_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#sturdiness_update) |
| `SUPER_TRACKED_QUEST_CHANGED` | · | · | ✓ | ✓ | ✓ | superTrackedQuestID: number | [C_QuestLog](../api/C_QuestLog.md#super_tracked_quest_changed) |
| `SUPER_TRACKING_CHANGED` | ✓ | ✓ | · | · | · |  | [C_SuperTrack](../api/C_SuperTrack.md#super_tracking_changed) |
| `SUPER_TRACKING_PATH_UPDATED` | ✓ | ✓ | · | · | · |  | [C_SuperTrack](../api/C_SuperTrack.md#super_tracking_path_updated) |
| `SURVEY_DELIVERED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_WowSurvey](../api/C_WowSurvey.md#survey_delivered) |
| `SYSMSG` | ✓ | ✓ | ✓ | ✓ | ✓ | string: cstring, r: number, g: number, b: number | [C_System](../api/C_System.md#sysmsg) |
| `SYSTEM_VISIBILITY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SystemVisibilityManager](../api/C_SystemVisibilityManager.md#system_visibility_changed) |
