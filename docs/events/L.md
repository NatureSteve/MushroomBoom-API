# Events: L

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `LANGUAGE_LIST_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ChatInfo](../api/C_ChatInfo.md#language_list_changed) |
| `LEARNED_SPELL_IN_SKILL_LINE` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number, skillLineIndex: luaIndex, isGuildPerkSpell: bool | [C_SpellBook](../api/C_SpellBook.md#learned_spell_in_skill_line) |
| `LEAVE_PARTY_CONFIRMATION` | ✓ | ✓ | · | · | · | reason: LeavePartyConfirmReason | [C_PartyInfo](../api/C_PartyInfo.md#leave_party_confirmation) |
| `LEAVING_TUTORIAL_AREA` | ✓ | ✓ | · | · | · |  | [C_Tutorial](../api/C_Tutorial.md#leaving_tutorial_area) |
| `LEGACY_FRIEND_SYSTEM_STATUS_UPDATED` | ✓ | ✓ | · | · | · |  | [C_FriendList](../api/C_FriendList.md#legacy_friend_system_status_updated) |
| `LEGACY_LOOT_RULES_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isLegacyLootModeEnabled: bool | [C_Loot](../api/C_Loot.md#legacy_loot_rules_changed) |
| `LET_RECENT_ALLIES_SEE_LOCATION_SETTING_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_RecentAllies](../api/C_RecentAllies.md#let_recent_allies_see_location_setting_updated) |
| `LFG_BOOT_PROPOSAL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_boot_proposal_update) |
| `LFG_COMPLETION_REWARD` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_completion_reward) |
| `LFG_COOLDOWNS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_cooldowns_updated) |
| `LFG_ENABLED_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_enabled_state_changed) |
| `LFG_GROUP_DELISTED_LEADERSHIP_CHANGE` | ✓ | ✓ | ✓ | ✓ | ✓ | listingName: string, automaticDelistTimeRemaining: number | [C_LFGList](../api/C_LFGList.md#lfg_group_delisted_leadership_change) |
| `LFG_INVALID_ERROR_MESSAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | reason: number, subReason1: number, subReason2: number | [C_LFGInfo](../api/C_LFGInfo.md#lfg_invalid_error_message) |
| `LFG_LIST_ACTIVE_ENTRY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | created: bool? | [C_LFGList](../api/C_LFGList.md#lfg_list_active_entry_update) |
| `LFG_LIST_APPLICANT_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | newPendingEntry: bool?, newPendingEntryWithData: bool? | [C_LFGList](../api/C_LFGList.md#lfg_list_applicant_list_updated) |
| `LFG_LIST_APPLICANT_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | applicantID: number | [C_LFGList](../api/C_LFGList.md#lfg_list_applicant_updated) |
| `LFG_LIST_APPLICATION_STATUS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | searchResultID: number, newStatus: cstring, oldStatus: cstring, groupName: kstringLfgListChat | [C_LFGList](../api/C_LFGList.md#lfg_list_application_status_updated) |
| `LFG_LIST_AVAILABILITY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_availability_update) |
| `LFG_LIST_CENSORED_ACTIVE_ENTRY_UPDATE` | ✓ | ✓ | · | · | · | isCensored: bool | [C_LFGList](../api/C_LFGList.md#lfg_list_censored_active_entry_update) |
| `LFG_LIST_ENTRY_CREATION_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_entry_creation_failed) |
| `LFG_LIST_ENTRY_EXPIRED_TIMEOUT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_entry_expired_timeout) |
| `LFG_LIST_ENTRY_EXPIRED_TOO_MANY_PLAYERS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_entry_expired_too_many_players) |
| `LFG_LIST_JOINED_GROUP` | ✓ | ✓ | ✓ | ✓ | ✓ | searchResultID: number, groupName: kstringLfgListChat | [C_LFGList](../api/C_LFGList.md#lfg_list_joined_group) |
| `LFG_LIST_REVEALED_CENSORED_ACTIVE_ENTRY` | ✓ | ✓ | · | · | · |  | [C_LFGList](../api/C_LFGList.md#lfg_list_revealed_censored_active_entry) |
| `LFG_LIST_ROLE_UPDATE` | ✓ | · | ✓ | ✓ | ✓ |  | [C_LFGListRoles](../api/C_LFGListRoles.md#lfg_list_role_update) |
| `LFG_LIST_SEARCH_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | reason: cstring? | [C_LFGList](../api/C_LFGList.md#lfg_list_search_failed) |
| `LFG_LIST_SEARCH_RESULTS_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_search_results_received) |
| `LFG_LIST_SEARCH_RESULT_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | searchResultID: number | [C_LFGList](../api/C_LFGList.md#lfg_list_search_result_updated) |
| `LFG_LIST_SHOW_SEARCH` | ✓ | · | · | · | · | activityIDsFilter: number[]?, showAllLevelRanges: bool | [C_LFGList](../api/C_LFGList.md#lfg_list_show_search) |
| `LFG_LIST_UPDATE_SEARCH_RESULTS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGList](../api/C_LFGList.md#lfg_list_update_search_results) |
| `LFG_LOCK_INFO_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_lock_info_received) |
| `LFG_OFFER_CONTINUE` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, lfgDungeonsID: number, typeID: number | [C_LFGInfo](../api/C_LFGInfo.md#lfg_offer_continue) |
| `LFG_OPEN_FROM_GOSSIP` | ✓ | ✓ | ✓ | ✓ | ✓ | dungeonID: number | [C_LFGInfo](../api/C_LFGInfo.md#lfg_open_from_gossip) |
| `LFG_PROPOSAL_DONE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_proposal_done) |
| `LFG_PROPOSAL_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_proposal_failed) |
| `LFG_PROPOSAL_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_proposal_show) |
| `LFG_PROPOSAL_SUCCEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_proposal_succeeded) |
| `LFG_PROPOSAL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_proposal_update) |
| `LFG_QUEUE_STATUS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_queue_status_update) |
| `LFG_READY_CHECK_DECLINED` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [C_LFGInfo](../api/C_LFGInfo.md#lfg_ready_check_declined) |
| `LFG_READY_CHECK_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_ready_check_hide) |
| `LFG_READY_CHECK_PLAYER_IS_READY` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring | [C_LFGInfo](../api/C_LFGInfo.md#lfg_ready_check_player_is_ready) |
| `LFG_READY_CHECK_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | isRequeue: bool | [C_LFGInfo](../api/C_LFGInfo.md#lfg_ready_check_show) |
| `LFG_READY_CHECK_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_ready_check_update) |
| `LFG_ROLE_CHECK_DECLINED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_check_declined) |
| `LFG_ROLE_CHECK_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_check_hide) |
| `LFG_ROLE_CHECK_ROLE_CHOSEN` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, isTank: bool, isHealer: bool, isDamage: bool | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_check_role_chosen) |
| `LFG_ROLE_CHECK_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | isRequeue: bool | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_check_show) |
| `LFG_ROLE_CHECK_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_check_update) |
| `LFG_ROLE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_role_update) |
| `LFG_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_update) |
| `LFG_UPDATE_RANDOM_INFO` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#lfg_update_random_info) |
| `LIFESTEAL_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#lifesteal_update) |
| `LOADING_SCREEN_DISABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LoadingScreen](../api/C_LoadingScreen.md#loading_screen_disabled) |
| `LOADING_SCREEN_ENABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LoadingScreen](../api/C_LoadingScreen.md#loading_screen_enabled) |
| `LOBBY_MATCHMAKER_QUEUE_ABANDONED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LobbyMatchmakerInfo](../api/C_LobbyMatchmakerInfo.md#lobby_matchmaker_queue_abandoned) |
| `LOBBY_MATCHMAKER_QUEUE_ERROR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LobbyMatchmakerInfo](../api/C_LobbyMatchmakerInfo.md#lobby_matchmaker_queue_error) |
| `LOBBY_MATCHMAKER_QUEUE_EXPIRED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LobbyMatchmakerInfo](../api/C_LobbyMatchmakerInfo.md#lobby_matchmaker_queue_expired) |
| `LOBBY_MATCHMAKER_QUEUE_POPPED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LobbyMatchmakerInfo](../api/C_LobbyMatchmakerInfo.md#lobby_matchmaker_queue_popped) |
| `LOBBY_MATCHMAKER_QUEUE_STATUS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LobbyMatchmakerInfo](../api/C_LobbyMatchmakerInfo.md#lobby_matchmaker_queue_status_update) |
| `LOCALPLAYER_PET_RENAMED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#localplayer_pet_renamed) |
| `LOC_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: cstring | [C_System](../api/C_System.md#loc_result) |
| `LOGOUT_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#logout_cancel) |
| `LOOT_BIND_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | lootSlot: luaIndex | [C_Loot](../api/C_Loot.md#loot_bind_confirm) |
| `LOOT_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#loot_closed) |
| `LOOT_HISTORY_AUTO_SHOW` | · | · | ✓ | ✓ | ✓ | rollID: number, isMasterLoot: bool | [C_Loot](../api/C_Loot.md#loot_history_auto_show) |
| `LOOT_HISTORY_CLEAR_HISTORY` | ✓ | ✓ | · | · | · |  | [C_LootHistory](../api/C_LootHistory.md#loot_history_clear_history) |
| `LOOT_HISTORY_FULL_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#loot_history_full_update) |
| `LOOT_HISTORY_GO_TO_ENCOUNTER` | ✓ | ✓ | · | · | · | encounterID: number | [C_LootHistory](../api/C_LootHistory.md#loot_history_go_to_encounter) |
| `LOOT_HISTORY_ONE_HUNDRED_ROLL` | ✓ | ✓ | · | · | · | encounterID: number, lootListKey: number | [C_LootHistory](../api/C_LootHistory.md#loot_history_one_hundred_roll) |
| `LOOT_HISTORY_ROLL_CHANGED` | · | · | ✓ | ✓ | ✓ | historyIndex: number, playerIndex: number | [C_Loot](../api/C_Loot.md#loot_history_roll_changed) |
| `LOOT_HISTORY_ROLL_COMPLETE` | · | · | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#loot_history_roll_complete) |
| `LOOT_HISTORY_UPDATE_DROP` | ✓ | ✓ | · | · | · | encounterID: number, lootListKey: number | [C_LootHistory](../api/C_LootHistory.md#loot_history_update_drop) |
| `LOOT_HISTORY_UPDATE_ENCOUNTER` | ✓ | ✓ | · | · | · | encounterID: number | [C_LootHistory](../api/C_LootHistory.md#loot_history_update_encounter) |
| `LOOT_ITEM_AVAILABLE` | ✓ | ✓ | ✓ | ✓ | ✓ | itemTooltip: cstring, lootHandle: number | [C_Loot](../api/C_Loot.md#loot_item_available) |
| `LOOT_ITEM_ROLL_WON` | ✓ | ✓ | ✓ | ✓ | ✓ | itemLink: cstring, rollQuantity: number, rollType: number, roll: number, upgraded: bool | [C_Loot](../api/C_Loot.md#loot_item_roll_won) |
| `LOOT_JOURNAL_ITEM_UPDATE` | ✓ | ✓ | · | · | · |  | [C_LootJournal](../api/C_LootJournal.md#loot_journal_item_update) |
| `LOOT_OPENED` | ✓ | ✓ | ✓ | ✓ | ✓ | autoLoot: bool, isFromItem: bool | [C_Loot](../api/C_Loot.md#loot_opened) |
| `LOOT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ | autoloot: bool | [C_Loot](../api/C_Loot.md#loot_ready) |
| `LOOT_ROLLS_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | lootHandle: number | [C_Loot](../api/C_Loot.md#loot_rolls_complete) |
| `LOOT_SLOT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | lootSlot: luaIndex | [C_Loot](../api/C_Loot.md#loot_slot_changed) |
| `LOOT_SLOT_CLEARED` | ✓ | ✓ | ✓ | ✓ | ✓ | lootSlot: luaIndex | [C_Loot](../api/C_Loot.md#loot_slot_cleared) |
| `LORE_TEXT_UPDATED_CAMPAIGN` | ✓ | ✓ | · | · | · | campaignID: number, textEntries: LoreTextEntry[] | [C_LoreText](../api/C_LoreText.md#lore_text_updated_campaign) |
| `LOSS_OF_CONTROL_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, effectIndex: luaIndex | [C_LossOfControl](../api/C_LossOfControl.md#loss_of_control_added) |
| `LOSS_OF_CONTROL_COMMENTATOR_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | victim: WOWGUID, effectIndex: luaIndex | [C_LossOfControl](../api/C_LossOfControl.md#loss_of_control_commentator_added) |
| `LOSS_OF_CONTROL_COMMENTATOR_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | victim: WOWGUID | [C_LossOfControl](../api/C_LossOfControl.md#loss_of_control_commentator_update) |
| `LOSS_OF_CONTROL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_LossOfControl](../api/C_LossOfControl.md#loss_of_control_update) |
| `LUA_WARNING` | ✓ | ✓ | ✓ | ✓ | ✓ | warningText: cstring | [C_ScriptWarnings](../api/C_ScriptWarnings.md#lua_warning) |
