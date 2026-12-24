# Events: B

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `BAG_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ | bagID: BagIndex | [C_Container](../api/C_Container.md#bag_closed) |
| `BAG_CONTAINER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#bag_container_update) |
| `BAG_NEW_ITEMS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#bag_new_items_updated) |
| `BAG_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ | bagID: number | [C_Container](../api/C_Container.md#bag_open) |
| `BAG_OVERFLOW_WITH_FULL_INVENTORY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#bag_overflow_with_full_inventory) |
| `BAG_SLOT_FLAGS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number | [C_Container](../api/C_Container.md#bag_slot_flags_updated) |
| `BAG_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | bagID: BagIndex | [C_Container](../api/C_Container.md#bag_update) |
| `BAG_UPDATE_COOLDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#bag_update_cooldown) |
| `BAG_UPDATE_DELAYED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#bag_update_delayed) |
| `BANKFRAME_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Bank](../api/C_Bank.md#bankframe_closed) |
| `BANKFRAME_OPENED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Bank](../api/C_Bank.md#bankframe_opened) |
| `BANK_BAG_SLOT_FLAGS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number | [C_Bank](../api/C_Bank.md#bank_bag_slot_flags_updated) |
| `BANK_TABS_CHANGED` | ✓ | ✓ | · | · | · | bankType: BankType | [C_Bank](../api/C_Bank.md#bank_tabs_changed) |
| `BANK_TAB_SETTINGS_UPDATED` | ✓ | ✓ | · | · | · | bankType: BankType | [C_Bank](../api/C_Bank.md#bank_tab_settings_updated) |
| `BARBER_SHOP_APPEARANCE_APPLIED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_appearance_applied) |
| `BARBER_SHOP_CAMERA_VALUES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_camera_values_updated) |
| `BARBER_SHOP_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_close) |
| `BARBER_SHOP_COST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_cost_update) |
| `BARBER_SHOP_FORCE_CUSTOMIZATIONS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_force_customizations_update) |
| `BARBER_SHOP_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BarberShop](../api/C_BarberShop.md#barber_shop_open) |
| `BARBER_SHOP_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | success: bool | [C_BarberShop](../api/C_BarberShop.md#barber_shop_result) |
| `BATTLEFIELDS_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battlefields_closed) |
| `BATTLEFIELDS_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | isArena: bool?, battleMasterListID: number? | [C_PvP](../api/C_PvP.md#battlefields_show) |
| `BATTLEFIELD_AUTO_QUEUE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battlefield_auto_queue) |
| `BATTLEFIELD_AUTO_QUEUE_EJECT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battlefield_auto_queue_eject) |
| `BATTLEFIELD_QUEUE_TIMEOUT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battlefield_queue_timeout) |
| `BATTLEGROUND_OBJECTIVES_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battleground_objectives_update) |
| `BATTLEGROUND_POINTS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#battleground_points_update) |
| `BATTLEPET_FORCE_NAME_DECLENSION` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#battlepet_force_name_declension) |
| `BATTLETAG_INVITE_SHOW` | · | · | ✓ | ✓ | ✓ | name: cstring | [C_FriendList](../api/C_FriendList.md#battletag_invite_show) |
| `BATTLE_NET_FRIEND_TAG_ENABLED_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_FriendList](../api/C_FriendList.md#battle_net_friend_tag_enabled_status_updated) |
| `BATTLE_NET_TITLE_FRIEND_CUSTOM_NAME_ENABLED_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_FriendList](../api/C_FriendList.md#battle_net_title_friend_custom_name_enabled_status_updated) |
| `BATTLE_PET_CURSOR_CLEAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Cursor](../api/C_Cursor.md#battle_pet_cursor_clear) |
| `BC_26_COLD_SWAP_FEATURE_ENABLED_CHANGED` | ✓ | ✓ | · | · | · | newEnabled: bool, oldEnabled: bool | [C_BlizzCon2026](../api/C_BlizzCon2026.md#bc_26_cold_swap_feature_enabled_changed) |
| `BC_26_EXPERIENCE_CHANGED` | ✓ | ✓ | · | · | · | newExperience: Bc26Experience, oldExperience: Bc26Experience | [C_BlizzCon2026](../api/C_BlizzCon2026.md#bc_26_experience_changed) |
| `BEHAVIORAL_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ | notificationType: string, dbId: NotificationDbId | [C_BehavioralMessaging](../api/C_BehavioralMessaging.md#behavioral_notification) |
| `BIDS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#bids_updated) |
| `BID_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | bidID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#bid_added) |
| `BINDINGS_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_KeyBindings](../api/C_KeyBindings.md#bindings_loaded) |
| `BIND_ENCHANT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Item](../api/C_Item.md#bind_enchant) |
| `BLACK_MARKET_BID_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | marketID: number, resultCode: number | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_bid_result) |
| `BLACK_MARKET_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_close) |
| `BLACK_MARKET_ITEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_item_update) |
| `BLACK_MARKET_OPEN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_open) |
| `BLACK_MARKET_OUTBID` | ✓ | ✓ | ✓ | ✓ | ✓ | marketID: number, itemID: number | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_outbid) |
| `BLACK_MARKET_UNAVAILABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_unavailable) |
| `BLACK_MARKET_WON` | ✓ | ✓ | ✓ | ✓ | ✓ | marketID: number, itemID: number | [C_BlackMarketInfo](../api/C_BlackMarketInfo.md#black_market_won) |
| `BNET_REQUEST_INVITE_CONFIRMATION` | ✓ | ✓ | ✓ | ✓ | ✓ | gameAccountID: number, questSessionActive: bool, tank: bool, healer: bool, dps: bool | [C_PartyInfo](../api/C_PartyInfo.md#bnet_request_invite_confirmation) |
| `BN_BLOCK_FAILED_TOO_MANY` | ✓ | ✓ | ✓ | ✓ | ✓ | blockType: cstring | [C_FriendList](../api/C_FriendList.md#bn_block_failed_too_many) |
| `BN_BLOCK_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#bn_block_list_updated) |
| `BN_CHAT_MSG_ADDON` | ✓ | ✓ | ✓ | ✓ | ✓ | prefix: cstring, text: cstring, channel: cstring, senderID: number | [C_ChatInfo](../api/C_ChatInfo.md#bn_chat_msg_addon) |
| `BN_CHAT_WHISPER_UNDELIVERABLE` | ✓ | ✓ | ✓ | ✓ | ✓ | senderID: number | [C_FriendList](../api/C_FriendList.md#bn_chat_whisper_undeliverable) |
| `BN_CONNECTED` | ✓ | ✓ | ✓ | ✓ | ✓ | suppressNotification: bool | [C_FriendList](../api/C_FriendList.md#bn_connected) |
| `BN_CUSTOM_MESSAGE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | id: number? | [C_FriendList](../api/C_FriendList.md#bn_custom_message_changed) |
| `BN_CUSTOM_MESSAGE_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#bn_custom_message_loaded) |
| `BN_DISCONNECTED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: bool, suppressNotification: bool | [C_FriendList](../api/C_FriendList.md#bn_disconnected) |
| `BN_FRIEND_ACCOUNT_OFFLINE` | ✓ | ✓ | ✓ | ✓ | ✓ | friendId: number, isCompanionApp: bool | [C_FriendList](../api/C_FriendList.md#bn_friend_account_offline) |
| `BN_FRIEND_ACCOUNT_ONLINE` | ✓ | ✓ | ✓ | ✓ | ✓ | friendId: number, isCompanionApp: bool | [C_FriendList](../api/C_FriendList.md#bn_friend_account_online) |
| `BN_FRIEND_INFO_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | friendIndex: luaIndex? | [C_FriendList](../api/C_FriendList.md#bn_friend_info_changed) |
| `BN_FRIEND_INVITE_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | accountID: number | [C_FriendList](../api/C_FriendList.md#bn_friend_invite_added) |
| `BN_FRIEND_INVITE_LIST_INITIALIZED` | ✓ | ✓ | ✓ | ✓ | ✓ | listSize: number | [C_FriendList](../api/C_FriendList.md#bn_friend_invite_list_initialized) |
| `BN_FRIEND_INVITE_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#bn_friend_invite_removed) |
| `BN_FRIEND_LIST_SIZE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | accountID: number? | [C_FriendList](../api/C_FriendList.md#bn_friend_list_size_changed) |
| `BN_INFO_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#bn_info_changed) |
| `BN_REQUEST_FOF_SUCCEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#bn_request_fof_succeeded) |
| `BONUS_ROLL_ACTIVATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#bonus_roll_activate) |
| `BONUS_ROLL_DEACTIVATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#bonus_roll_deactivate) |
| `BONUS_ROLL_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#bonus_roll_failed) |
| `BONUS_ROLL_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | typeIdentifier: cstring, itemLink: cstring, quantity: number, specID: number, sex: number, personalLootToast: bool, currencyID: number?, isSecondaryResult: bool, corrupted: bool | [C_Loot](../api/C_Loot.md#bonus_roll_result) |
| `BONUS_ROLL_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#bonus_roll_started) |
| `BOSS_KILL` | ✓ | ✓ | ✓ | ✓ | ✓ | encounterID: number, encounterName: cstring | [C_EncounterInfo](../api/C_EncounterInfo.md#boss_kill) |
| `BULK_PURCHASE_RESULT_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: BulkPurchaseResult, productResults: BulkPurchaseIndividualProductResult[], bestTopUpProductID: number?, totalCost: number? | [C_CatalogShop](../api/C_CatalogShop.md#bulk_purchase_result_received) |
| `BULK_REFUND_RESULT_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: BulkRefundResult | [C_CatalogShop](../api/C_CatalogShop.md#bulk_refund_result_received) |
| `B_NET_NEIGHBORHOOD_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult, neighborhoodInfos: NeighborhoodInfo[]? | [C_Housing](../api/C_Housing.md#b_net_neighborhood_list_updated) |
