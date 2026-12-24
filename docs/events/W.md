# Events: W

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `WALK_IN_DATA_UPDATE` | ✓ | ✓ | · | · | · |  | [C_DelvesUI](../api/C_DelvesUI.md#walk_in_data_update) |
| `WARBAND_SCENE_FAVORITES_UPDATED` | ✓ | ✓ | · | · | · |  | [C_WarbandScene](../api/C_WarbandScene.md#warband_scene_favorites_updated) |
| `WARFRONT_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | mapID: number, winner: number | [C_LFGInfo](../api/C_LFGInfo.md#warfront_completed) |
| `WARGAME_INVITE_SENT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#wargame_invite_sent) |
| `WARGAME_REQUESTED` | ✓ | ✓ | ✓ | ✓ | ✓ | opposingPartyMemberName: cstring, battlegroundName: cstring, timeoutSeconds: time_t, tournamentRules: bool | [C_PvP](../api/C_PvP.md#wargame_requested) |
| `WARGAME_REQUEST_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | responderGUID: WOWGUID, responderName: cstring?, accepted: bool | [C_PvP](../api/C_PvP.md#wargame_request_response) |
| `WAR_MODE_STATUS_UPDATE` | ✓ | ✓ | · | · | · | warModeEnabled: bool | [C_PvP](../api/C_PvP.md#war_mode_status_update) |
| `WAYPOINT_UPDATE` | ✓ | ✓ | · | · | · |  | [C_QuestLog](../api/C_QuestLog.md#waypoint_update) |
| `WEAPON_ENCHANT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Item](../api/C_Item.md#weapon_enchant_changed) |
| `WEAPON_SLOT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#weapon_slot_changed) |
| `WEATHER_CHANGED` | ✓ | ✓ | · | · | · |  | [C_Weather](../api/C_Weather.md#weather_changed) |
| `WEEKLY_REWARDS_ITEM_CHANGED` | ✓ | ✓ | · | · | · |  | [C_WeeklyRewards](../api/C_WeeklyRewards.md#weekly_rewards_item_changed) |
| `WEEKLY_REWARDS_UPDATE` | ✓ | ✓ | · | · | · |  | [C_WeeklyRewards](../api/C_WeeklyRewards.md#weekly_rewards_update) |
| `WHO_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#who_list_update) |
| `WORLD_CURSOR_TOOLTIP_UPDATE` | ✓ | ✓ | · | · | · | anchorType: WorldCursorAnchorType | [C_Cursor](../api/C_Cursor.md#world_cursor_tooltip_update) |
| `WORLD_LOOT_OBJECT_INFO_UPDATED` | ✓ | ✓ | · | · | · | guid: WOWGUID | [C_WorldLootObject](../api/C_WorldLootObject.md#world_loot_object_info_updated) |
| `WORLD_MAP_OPEN` | ✓ | ✓ | · | · | · | uiMapID: number? | [C_Map](../api/C_Map.md#world_map_open) |
| `WORLD_PVP_QUEUE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#world_pvp_queue) |
| `WORLD_QUEST_COMPLETED_BY_SPELL` | ✓ | ✓ | · | · | · | questID: number | [C_QuestLog](../api/C_QuestLog.md#world_quest_completed_by_spell) |
| `WORLD_STATE_TIMER_START` | ✓ | ✓ | ✓ | ✓ | ✓ | timerID: number | [C_WorldStateInfo](../api/C_WorldStateInfo.md#world_state_timer_start) |
| `WORLD_STATE_TIMER_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ | timerID: number | [C_WorldStateInfo](../api/C_WorldStateInfo.md#world_state_timer_stop) |
| `WOW_HACK_STAT_POINTS_CHANGED` | · | ✓ | · | · | · |  | [C_WoWHackCharacterStats](../api/C_WoWHackCharacterStats.md#wow_hack_stat_points_changed) |
| `WOW_MOUSE_NOT_FOUND` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#wow_mouse_not_found) |
