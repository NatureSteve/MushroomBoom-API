# Events: D

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `DAILY_RESET_INSTANCE_WELCOME` | ✓ | ✓ | ✓ | ✓ | ✓ | mapname: cstring, timeLeft: number | [C_ChatInfo](../api/C_ChatInfo.md#daily_reset_instance_welcome) |
| `DAMAGE_METER_COMBAT_SESSION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | type: DamageMeterType, sessionID: number | [C_DamageMeter](../api/C_DamageMeter.md#damage_meter_combat_session_updated) |
| `DAMAGE_METER_CURRENT_SESSION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DamageMeter](../api/C_DamageMeter.md#damage_meter_current_session_updated) |
| `DAMAGE_METER_RESET` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DamageMeter](../api/C_DamageMeter.md#damage_meter_reset) |
| `DECLINE_NEIGHBORHOOD_INVITATION_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | success: bool | [C_Housing](../api/C_Housing.md#decline_neighborhood_invitation_response) |
| `DELETE_ITEM_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | itemName: cstring, qualityID: number, bonding: number, questWarn: number, itemGUID: WOWGUID? | [C_Item](../api/C_Item.md#delete_item_confirm) |
| `DELVES_ACCOUNT_DATA_ELEMENT_CHANGED` | ✓ | ✓ | · | · | · |  | [C_DelvesUI](../api/C_DelvesUI.md#delves_account_data_element_changed) |
| `DELVE_ASSIST_ACTION` | ✓ | ✓ | · | · | · | data: DelveAssistActionData | [C_DelvesUI](../api/C_DelvesUI.md#delve_assist_action) |
| `DIEL_CYCLE_CHANGED` | ✓ | ✓ | · | · | · | isDayTime: bool | [C_DateAndTime](../api/C_DateAndTime.md#diel_cycle_changed) |
| `DISABLE_DECLINE_GUILD_INVITE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#disable_decline_guild_invite) |
| `DISABLE_LOW_LEVEL_RAID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#disable_low_level_raid) |
| `DISABLE_TAXI_BENCHMARK` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#disable_taxi_benchmark) |
| `DISABLE_XP_GAIN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#disable_xp_gain) |
| `DISCORD_GUILD_ACHIEVEMENT` | ✓ | ✓ | · | · | · | achievementID: number | [C_Discord](../api/C_Discord.md#discord_guild_achievement) |
| `DISCORD_GUILD_LOBBY_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Discord](../api/C_Discord.md#discord_guild_lobby_update) |
| `DISCORD_GUILD_SETTINGS_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Discord](../api/C_Discord.md#discord_guild_settings_update) |
| `DISCORD_LINK_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Discord](../api/C_Discord.md#discord_link_update) |
| `DISCORD_SERVER_LIST_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Discord](../api/C_Discord.md#discord_server_list_update) |
| `DISCORD_STATUS_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Discord](../api/C_Discord.md#discord_status_update) |
| `DISPLAY_EVENT_TOASTS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EventToastManager](../api/C_EventToastManager.md#display_event_toasts) |
| `DISPLAY_EVENT_TOAST_LINK` | ✓ | ✓ | ✓ | ✓ | ✓ | link: string | [C_EventToastManager](../api/C_EventToastManager.md#display_event_toast_link) |
| `DISPLAY_SIZE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_VideoOptions](../api/C_VideoOptions.md#display_size_changed) |
| `DUEL_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DuelInfo](../api/C_DuelInfo.md#duel_finished) |
| `DUEL_INBOUNDS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DuelInfo](../api/C_DuelInfo.md#duel_inbounds) |
| `DUEL_OUTOFBOUNDS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DuelInfo](../api/C_DuelInfo.md#duel_outofbounds) |
| `DUEL_REQUESTED` | ✓ | ✓ | ✓ | ✓ | ✓ | playerName: cstring | [C_DuelInfo](../api/C_DuelInfo.md#duel_requested) |
| `DUEL_TO_THE_DEATH_REQUESTED` | ✓ | ✓ | ✓ | ✓ | ✓ | playerName: cstring | [C_DuelInfo](../api/C_DuelInfo.md#duel_to_the_death_requested) |
| `DYE_COLOR_CATEGORY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | dyeColorCategoryID: number | [C_DyeColor](../api/C_DyeColor.md#dye_color_category_updated) |
| `DYE_COLOR_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | dyeColorID: number | [C_DyeColor](../api/C_DyeColor.md#dye_color_updated) |
| `DYNAMIC_GOSSIP_POI_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GossipInfo](../api/C_GossipInfo.md#dynamic_gossip_poi_updated) |
