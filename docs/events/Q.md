# Events: Q

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `QUESTLINE_UPDATE` | ✓ | ✓ | · | · | · | requestRequired: bool | [C_QuestLog](../api/C_QuestLog.md#questline_update) |
| `QUEST_ACCEPTED` | ✓ | ✓ | ✓ | ✓ | ✓ | questId: number | [C_QuestLog](../api/C_QuestLog.md#quest_accepted) |
| `QUEST_ACCEPT_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, questTitle: cstring, questID: number | [C_QuestOffer](../api/C_QuestOffer.md#quest_accept_confirm) |
| `QUEST_AUTOCOMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | questId: number | [C_QuestLog](../api/C_QuestLog.md#quest_autocomplete) |
| `QUEST_BOSS_EMOTE` | ✓ | ✓ | ✓ | ✓ | ✓ | text: cstring, playerName: cstring, displayTime: number, enableBossEmoteWarningSound: bool | [C_ChatInfo](../api/C_ChatInfo.md#quest_boss_emote) |
| `QUEST_CHOICE_CLOSE` | · | · | ✓ | ✓ | ✓ |  | [C_QuestChoice](../api/C_QuestChoice.md#quest_choice_close) |
| `QUEST_CHOICE_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_QuestChoice](../api/C_QuestChoice.md#quest_choice_update) |
| `QUEST_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestLog](../api/C_QuestLog.md#quest_complete) |
| `QUEST_CURRENCY_LOOT_RECEIVED` | ✓ | ✓ | · | · | · | questID: number, currencyId: number, quantity: number | [C_Loot](../api/C_Loot.md#quest_currency_loot_received) |
| `QUEST_DATA_LOAD_RESULT` | ✓ | ✓ | · | · | · | questID: number, success: bool | [C_QuestLog](../api/C_QuestLog.md#quest_data_load_result) |
| `QUEST_DETAIL` | ✓ | ✓ | ✓ | ✓ | ✓ | questStartItemID: number? | [C_QuestLog](../api/C_QuestLog.md#quest_detail) |
| `QUEST_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestOffer](../api/C_QuestOffer.md#quest_finished) |
| `QUEST_GREETING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestOffer](../api/C_QuestOffer.md#quest_greeting) |
| `QUEST_ITEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestOffer](../api/C_QuestOffer.md#quest_item_update) |
| `QUEST_LOG_CRITERIA_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number, specificTreeID: number, description: cstring, numFulfilled: number, numRequired: number | [C_QuestLog](../api/C_QuestLog.md#quest_log_criteria_update) |
| `QUEST_LOG_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestLog](../api/C_QuestLog.md#quest_log_update) |
| `QUEST_LOOT_RECEIVED` | ✓ | ✓ | · | · | · | questID: number, itemLink: cstring, quantity: number | [C_Loot](../api/C_Loot.md#quest_loot_received) |
| `QUEST_POI_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestLog](../api/C_QuestLog.md#quest_poi_update) |
| `QUEST_PROGRESS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestOffer](../api/C_QuestOffer.md#quest_progress) |
| `QUEST_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number, wasReplayQuest: bool | [C_QuestLog](../api/C_QuestLog.md#quest_removed) |
| `QUEST_SESSION_CREATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestSession](../api/C_QuestSession.md#quest_session_created) |
| `QUEST_SESSION_DESTROYED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestSession](../api/C_QuestSession.md#quest_session_destroyed) |
| `QUEST_SESSION_ENABLED_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | enabled: bool | [C_QuestSession](../api/C_QuestSession.md#quest_session_enabled_state_changed) |
| `QUEST_SESSION_JOINED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestSession](../api/C_QuestSession.md#quest_session_joined) |
| `QUEST_SESSION_LEFT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestSession](../api/C_QuestSession.md#quest_session_left) |
| `QUEST_SESSION_MEMBER_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_QuestSession](../api/C_QuestSession.md#quest_session_member_confirm) |
| `QUEST_SESSION_MEMBER_START_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | guid: WOWGUID, response: bool | [C_QuestSession](../api/C_QuestSession.md#quest_session_member_start_response) |
| `QUEST_SESSION_NOTIFICATION` | ✓ | ✓ | ✓ | ✓ | ✓ | result: QuestSessionResult, guid: WOWGUID | [C_QuestSession](../api/C_QuestSession.md#quest_session_notification) |
| `QUEST_TURNED_IN` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number, xpReward: number, moneyReward: number | [C_QuestLog](../api/C_QuestLog.md#quest_turned_in) |
| `QUEST_WATCH_LIST_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number?, added: bool? | [C_QuestLog](../api/C_QuestLog.md#quest_watch_list_changed) |
| `QUEST_WATCH_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number | [C_QuestLog](../api/C_QuestLog.md#quest_watch_update) |
| `QUICK_TICKET_SYSTEM_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GMTicketInfo](../api/C_GMTicketInfo.md#quick_ticket_system_status) |
| `QUICK_TICKET_THROTTLE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GMTicketInfo](../api/C_GMTicketInfo.md#quick_ticket_throttle_changed) |
