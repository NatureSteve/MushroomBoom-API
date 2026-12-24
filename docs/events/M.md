# Events: M

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `MACRO_ACTION_BLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | function: cstring | [C_RestrictedActions](../api/C_RestrictedActions.md#macro_action_blocked) |
| `MACRO_ACTION_FORBIDDEN` | ✓ | ✓ | ✓ | ✓ | ✓ | function: cstring | [C_RestrictedActions](../api/C_RestrictedActions.md#macro_action_forbidden) |
| `MAIL_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_closed) |
| `MAIL_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number? | [C_Mail](../api/C_Mail.md#mail_failed) |
| `MAIL_INBOX_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_inbox_update) |
| `MAIL_LOCK_SEND_ITEMS` | ✓ | ✓ | ✓ | ✓ | ✓ | attachSlot: luaIndex, itemLink: cstring | [C_Mail](../api/C_Mail.md#mail_lock_send_items) |
| `MAIL_OPEN_ALL_CANCELED` | ✓ | ✓ | · | · | · |  | [C_Mail](../api/C_Mail.md#mail_open_all_canceled) |
| `MAIL_SEND_INFO_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_send_info_update) |
| `MAIL_SEND_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_send_success) |
| `MAIL_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_show) |
| `MAIL_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number? | [C_Mail](../api/C_Mail.md#mail_success) |
| `MAIL_UNLOCK_SEND_ITEMS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#mail_unlock_send_items) |
| `MAIN_SPEC_NEED_ROLL` | ✓ | ✓ | · | · | · | rollID: number, roll: number, isWinning: bool | [C_Loot](../api/C_Loot.md#main_spec_need_roll) |
| `MAJOR_FACTION_INTERACTION_ENDED` | ✓ | ✓ | · | · | · |  | [C_MajorFactions](../api/C_MajorFactions.md#major_faction_interaction_ended) |
| `MAJOR_FACTION_INTERACTION_STARTED` | ✓ | ✓ | · | · | · |  | [C_MajorFactions](../api/C_MajorFactions.md#major_faction_interaction_started) |
| `MAJOR_FACTION_RENOWN_LEVEL_CHANGED` | ✓ | ✓ | · | · | · | majorFactionID: number, newRenownLevel: number, oldRenownLevel: number | [C_MajorFactions](../api/C_MajorFactions.md#major_faction_renown_level_changed) |
| `MAJOR_FACTION_UNLOCKED` | ✓ | ✓ | · | · | · | majorFactionID: number | [C_MajorFactions](../api/C_MajorFactions.md#major_faction_unlocked) |
| `MAP_EXPLORATION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MapExplorationInfo](../api/C_MapExplorationInfo.md#map_exploration_updated) |
| `MASTERY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#mastery_update) |
| `MAX_EXPANSION_LEVEL_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Expansion](../api/Expansion.md#max_expansion_level_updated) |
| `MAX_SPELL_START_RECOVERY_OFFSET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | clampedNewQueueWindowMs: number | [C_SpellBook](../api/C_SpellBook.md#max_spell_start_recovery_offset_changed) |
| `MENTORSHIP_STATUS_CHANGED` | ✓ | ✓ | · | · | · |  | [C_PlayerMentorship](../api/C_PlayerMentorship.md#mentorship_status_changed) |
| `MERCHANT_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MerchantFrame](../api/C_MerchantFrame.md#merchant_closed) |
| `MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL` | ✓ | ✓ | ✓ | ✓ | ✓ | itemLink: cstring | [C_Item](../api/C_Item.md#merchant_confirm_trade_timer_removal) |
| `MERCHANT_FILTER_ITEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_MerchantFrame](../api/C_MerchantFrame.md#merchant_filter_item_update) |
| `MERCHANT_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MerchantFrame](../api/C_MerchantFrame.md#merchant_show) |
| `MERCHANT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MerchantFrame](../api/C_MerchantFrame.md#merchant_update) |
| `MINIMAP_PING` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, y: number, x: number | [C_Minimap](../api/C_Minimap.md#minimap_ping) · **Callback event** |
| `MINIMAP_UPDATE_TRACKING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Minimap](../api/C_Minimap.md#minimap_update_tracking) |
| `MINIMAP_UPDATE_ZOOM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Minimap](../api/C_Minimap.md#minimap_update_zoom) |
| `MIN_EXPANSION_LEVEL_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Expansion](../api/Expansion.md#min_expansion_level_updated) |
| `MIRROR_TIMER_PAUSE` | ✓ | ✓ | ✓ | ✓ | ✓ | timerName: cstring, paused: number | [Unit](../api/Unit.md#mirror_timer_pause) |
| `MIRROR_TIMER_START` | ✓ | ✓ | ✓ | ✓ | ✓ | timerName: cstring, value: number, maxValue: number, scale: number, paused: number, timerLabel: cstring | [Unit](../api/Unit.md#mirror_timer_start) |
| `MIRROR_TIMER_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ | timerName: cstring | [Unit](../api/Unit.md#mirror_timer_stop) |
| `MODIFIER_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | key: cstring, down: number | [C_KeyBindings](../api/C_KeyBindings.md#modifier_state_changed) |
| `MOUNT_CURSOR_CLEAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Cursor](../api/C_Cursor.md#mount_cursor_clear) |
| `MOUNT_EQUIPMENT_APPLY_RESULT` | ✓ | ✓ | · | · | · | success: bool | [C_MountJournal](../api/C_MountJournal.md#mount_equipment_apply_result) |
| `MOUNT_JOURNAL_SEARCH_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MountJournal](../api/C_MountJournal.md#mount_journal_search_updated) |
| `MOUNT_JOURNAL_USABILITY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MountJournal](../api/C_MountJournal.md#mount_journal_usability_changed) |
| `MOVE_OUT_RESERVATION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#move_out_reservation_updated) |
| `MUTELIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#mutelist_update) |
| `MYTHIC_PLUS_CURRENT_AFFIX_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_MythicPlus](../api/C_MythicPlus.md#mythic_plus_current_affix_update) |
| `MYTHIC_PLUS_NEW_WEEKLY_RECORD` | ✓ | ✓ | ✓ | ✓ | ✓ | mapChallengeModeID: number, completionMilliseconds: number, level: number | [C_MythicPlus](../api/C_MythicPlus.md#mythic_plus_new_weekly_record) |
