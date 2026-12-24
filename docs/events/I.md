# Events: I

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `IGNORELIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#ignorelist_update) |
| `IGNORE_NEIGHBORHOOD_RESPONSE` | ✓ | ✓ | · | · | · | success: bool, neighborhoodGuid: WOWGUID | [C_Housing](../api/C_Housing.md#ignore_neighborhood_response) |
| `IMMERSIVE_INTERACTION_BEGIN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ImmersiveInteraction](../api/C_ImmersiveInteraction.md#immersive_interaction_begin) |
| `IMMERSIVE_INTERACTION_END` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ImmersiveInteraction](../api/C_ImmersiveInteraction.md#immersive_interaction_end) |
| `INCOMING_RESURRECT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#incoming_resurrect_changed) |
| `INCOMING_SUMMON_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#incoming_summon_changed) |
| `INITIAL_CLUBS_LOADED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Club](../api/C_Club.md#initial_clubs_loaded) |
| `INITIAL_HOTFIXES_APPLIED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#initial_hotfixes_applied) |
| `INITIATIVE_ACTIVITY_LOG_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#initiative_activity_log_updated) |
| `INITIATIVE_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | initiativeTitle: string | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#initiative_completed) |
| `INITIATIVE_TASKS_TRACKED_LIST_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | initiativeTaskID: number, added: bool | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#initiative_tasks_tracked_list_changed) |
| `INITIATIVE_TASKS_TRACKED_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#initiative_tasks_tracked_updated) |
| `INITIATIVE_TASK_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | taskName: string | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#initiative_task_completed) |
| `INPUT_DEVICE_INTERFACE_TRANSITION` | ✓ | ✓ | · | · | · | newMode: InputDeviceInterfaceType, oldMode: InputDeviceInterfaceType | [Input](../api/Input.md#input_device_interface_transition) |
| `INSPECT_ACHIEVEMENT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ | guid: WOWGUID | [C_AchievementInfo](../api/C_AchievementInfo.md#inspect_achievement_ready) |
| `INSPECT_HONOR_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#inspect_honor_update) |
| `INSPECT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ | inspecteeGUID: WOWGUID | [C_PaperDollInfo](../api/C_PaperDollInfo.md#inspect_ready) |
| `INSTANCE_ABANDON_VOTE_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ | votePassed: bool | [C_PartyInfo](../api/C_PartyInfo.md#instance_abandon_vote_finished) |
| `INSTANCE_ABANDON_VOTE_STARTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#instance_abandon_vote_started) |
| `INSTANCE_ABANDON_VOTE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#instance_abandon_vote_updated) |
| `INSTANCE_BOOT_START` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#instance_boot_start) |
| `INSTANCE_BOOT_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#instance_boot_stop) |
| `INSTANCE_ENCOUNTER_ADD_TIMER` | ✓ | ✓ | ✓ | ✓ | ✓ | timeRemaining: number | [C_InstanceEncounter](../api/C_InstanceEncounter.md#instance_encounter_add_timer) |
| `INSTANCE_ENCOUNTER_ENGAGE_UNIT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_InstanceEncounter](../api/C_InstanceEncounter.md#instance_encounter_engage_unit) |
| `INSTANCE_ENCOUNTER_OBJECTIVE_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | objectiveID: number | [C_InstanceEncounter](../api/C_InstanceEncounter.md#instance_encounter_objective_complete) |
| `INSTANCE_ENCOUNTER_OBJECTIVE_START` | ✓ | ✓ | ✓ | ✓ | ✓ | objectiveID: number, objectiveProgress: number | [C_InstanceEncounter](../api/C_InstanceEncounter.md#instance_encounter_objective_start) |
| `INSTANCE_ENCOUNTER_OBJECTIVE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | objectiveID: number, objectiveProgress: number | [C_InstanceEncounter](../api/C_InstanceEncounter.md#instance_encounter_objective_update) |
| `INSTANCE_GROUP_SIZE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#instance_group_size_changed) |
| `INSTANCE_LEAVER_STATUS_CHANGED` | ✓ | ✓ | · | · | · | isLeaver: bool | [C_InstanceLeaver](../api/C_InstanceLeaver.md#instance_leaver_status_changed) |
| `INSTANCE_LOCK_START` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#instance_lock_start) |
| `INSTANCE_LOCK_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#instance_lock_stop) |
| `INSTANCE_LOCK_WARNING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#instance_lock_warning) |
| `INSTANCE_RESET_WARNING` | ✓ | ✓ | ✓ | ✓ | ✓ | warningMessage: cstring, timeLeft: number | [C_ChatInfo](../api/C_ChatInfo.md#instance_reset_warning) |
| `INVENTORY_SEARCH_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Container](../api/C_Container.md#inventory_search_update) |
| `INVITE_TO_PARTY_CONFIRMATION` | ✓ | ✓ | · | · | · | targetName: cstring, willConvertToRaid: bool, questSessionActive: bool | [C_PartyInfo](../api/C_PartyInfo.md#invite_to_party_confirmation) |
| `INVITE_TRAVEL_PASS_CONFIRMATION` | ✓ | ✓ | · | · | · | targetName: cstring, targetGUID: WOWGUID, willConvertToRaid: bool, questSessionActive: bool | [C_PartyInfo](../api/C_PartyInfo.md#invite_travel_pass_confirmation) |
| `ISLANDS_QUEUE_CLOSE` | ✓ | ✓ | · | · | · |  | [C_IslandsQueue](../api/C_IslandsQueue.md#islands_queue_close) |
| `ISLANDS_QUEUE_OPEN` | ✓ | ✓ | · | · | · |  | [C_IslandsQueue](../api/C_IslandsQueue.md#islands_queue_open) |
| `ISLAND_AZERITE_GAIN` | ✓ | ✓ | · | · | · | amount: number, gainedByPlayer: bool, factionIndex: number, gainedBy: WOWGUID, gainedFrom: WOWGUID | [C_IslandsInfo](../api/C_IslandsInfo.md#island_azerite_gain) |
| `ISLAND_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | mapID: number, winner: number | [C_LFGInfo](../api/C_LFGInfo.md#island_completed) |
| `ITEM_CHANGED` | ✓ | ✓ | · | · | · | previousHyperlink: string, newHyperlink: string | [C_Item](../api/C_Item.md#item_changed) |
| `ITEM_CONVERSION_DATA_READY` | ✓ | ✓ | · | · | · | itemGUID: WOWGUID | [C_Item](../api/C_Item.md#item_conversion_data_ready) |
| `ITEM_COUNT_CHANGED` | ✓ | ✓ | · | · | · | itemID: number | [C_Item](../api/C_Item.md#item_count_changed) |
| `ITEM_DATA_LOAD_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number, success: bool | [C_Item](../api/C_Item.md#item_data_load_result) |
| `ITEM_INTERACTION_CHARGE_INFO_UPDATED` | ✓ | ✓ | · | · | · |  | [C_ItemInteraction](../api/C_ItemInteraction.md#item_interaction_charge_info_updated) |
| `ITEM_INTERACTION_ITEM_SELECTION_UPDATED` | ✓ | ✓ | · | · | · | itemLocation: ItemLocation (ItemLocationMixin)? | [C_ItemInteraction](../api/C_ItemInteraction.md#item_interaction_item_selection_updated) |
| `ITEM_KEY_ITEM_INFO_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#item_key_item_info_received) |
| `ITEM_LOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | bagOrSlotIndex: BagIndex, slotIndex: luaIndex? | [C_Container](../api/C_Container.md#item_locked) |
| `ITEM_LOCK_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | bagOrSlotIndex: BagIndex, slotIndex: luaIndex? | [C_Container](../api/C_Container.md#item_lock_changed) |
| `ITEM_PURCHASED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#item_purchased) |
| `ITEM_PUSH` | ✓ | ✓ | ✓ | ✓ | ✓ | bagSlot: luaIndex, iconFileID: number | [C_Loot](../api/C_Loot.md#item_push) |
| `ITEM_RESTORATION_BUTTON_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GMTicketInfo](../api/C_GMTicketInfo.md#item_restoration_button_status) |
| `ITEM_SEARCH_RESULTS_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemKey: ItemKey | [C_AuctionHouse](../api/C_AuctionHouse.md#item_search_results_added) |
| `ITEM_SEARCH_RESULTS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemKey: ItemKey, newAuctionID: number? | [C_AuctionHouse](../api/C_AuctionHouse.md#item_search_results_updated) |
| `ITEM_TEXT_BEGIN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemText](../api/C_ItemText.md#item_text_begin) |
| `ITEM_TEXT_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemText](../api/C_ItemText.md#item_text_closed) |
| `ITEM_TEXT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemText](../api/C_ItemText.md#item_text_ready) |
| `ITEM_TEXT_TRANSLATION` | ✓ | ✓ | ✓ | ✓ | ✓ | delay: number | [C_ItemText](../api/C_ItemText.md#item_text_translation) |
| `ITEM_UNLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | bagOrSlotIndex: BagIndex, slotIndex: luaIndex? | [C_Container](../api/C_Container.md#item_unlocked) |
| `ITEM_UPGRADE_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemUpgrade](../api/C_ItemUpgrade.md#item_upgrade_failed) |
| `ITEM_UPGRADE_MASTER_SET_ITEM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemUpgrade](../api/C_ItemUpgrade.md#item_upgrade_master_set_item) |
| `ITEM_UPGRADE_MASTER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ItemUpgrade](../api/C_ItemUpgrade.md#item_upgrade_master_update) |
