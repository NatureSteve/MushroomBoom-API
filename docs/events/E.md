# Events: E

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `ECLIPSE_DIRECTION_CHANGE` | ✓ | ✓ | ✓ | ✓ | ✓ | direction: cstring | [Unit](../api/Unit.md#eclipse_direction_change) |
| `EDIT_MODE_LAYOUTS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | layoutInfo: EditModeLayouts, reconcileLayouts: bool | [C_EditMode](../api/C_EditMode.md#edit_mode_layouts_updated) |
| `EJ_DIFFICULTY_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | difficultyID: number | [C_EncounterJournal](../api/C_EncounterJournal.md#ej_difficulty_update) |
| `EJ_LOOT_DATA_RECIEVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number? | [C_EncounterJournal](../api/C_EncounterJournal.md#ej_loot_data_recieved) |
| `ENABLE_DECLINE_GUILD_INVITE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#enable_decline_guild_invite) |
| `ENABLE_LOW_LEVEL_RAID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#enable_low_level_raid) |
| `ENABLE_TAXI_BENCHMARK` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#enable_taxi_benchmark) |
| `ENABLE_XP_GAIN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#enable_xp_gain) |
| `ENCHANT_SPELL_COMPLETED` | ✓ | ✓ | ✓ | ✓ | ✓ | successful: bool, enchantedItem: ItemLocation (ItemLocationMixin)? | [C_Spell](../api/C_Spell.md#enchant_spell_completed) |
| `ENCHANT_SPELL_SELECTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Spell](../api/C_Spell.md#enchant_spell_selected) |
| `ENCOUNTER_END` | ✓ | ✓ | ✓ | ✓ | ✓ | encounterID: number, encounterName: cstring, difficultyID: number, groupSize: number, success: number, encounterUnitStatus: EncounterUnitStatus[] | [C_EncounterInfo](../api/C_EncounterInfo.md#encounter_end) |
| `ENCOUNTER_LOOT_RECEIVED` | ✓ | ✓ | · | · | · | encounterID: number, itemID: number, itemLink: cstring, quantity: number, itemName: cstring, fileName: cstring | [C_Loot](../api/C_Loot.md#encounter_loot_received) |
| `ENCOUNTER_START` | ✓ | ✓ | ✓ | ✓ | ✓ | encounterID: number, encounterName: cstring, difficultyID: number, groupSize: number | [C_EncounterInfo](../api/C_EncounterInfo.md#encounter_start) |
| `ENCOUNTER_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isInProgress: bool | [C_InstanceEncounter](../api/C_InstanceEncounter.md#encounter_state_changed) |
| `ENCOUNTER_TIMELINE_EVENT_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventInfo: EncounterTimelineEventInfo | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_added) |
| `ENCOUNTER_TIMELINE_EVENT_BLOCK_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_block_state_changed) |
| `ENCOUNTER_TIMELINE_EVENT_COLOR_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_color_changed) |
| `ENCOUNTER_TIMELINE_EVENT_HIGHLIGHT` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_highlight) |
| `ENCOUNTER_TIMELINE_EVENT_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_removed) |
| `ENCOUNTER_TIMELINE_EVENT_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_state_changed) |
| `ENCOUNTER_TIMELINE_EVENT_TRACK_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventID: EncounterTimelineEventID | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_event_track_changed) |
| `ENCOUNTER_TIMELINE_LAYOUT_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_layout_updated) |
| `ENCOUNTER_TIMELINE_STATE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_state_updated) |
| `ENCOUNTER_TIMELINE_VIEW_ACTIVATED` | ✓ | ✓ | ✓ | ✓ | ✓ | viewType: EncounterTimelineViewType | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_view_activated) |
| `ENCOUNTER_TIMELINE_VIEW_DEACTIVATED` | ✓ | ✓ | ✓ | ✓ | ✓ | viewType: EncounterTimelineViewType | [C_EncounterTimeline](../api/C_EncounterTimeline.md#encounter_timeline_view_deactivated) |
| `ENCOUNTER_WARNING` | ✓ | ✓ | ✓ | ✓ | ✓ | encounterWarningInfo: EncounterWarningInfo | [C_EncounterWarnings](../api/C_EncounterWarnings.md#encounter_warning) |
| `END_BOUND_TRADEABLE` | ✓ | ✓ | ✓ | ✓ | ✓ | reason: cstring | [C_Item](../api/C_Item.md#end_bound_tradeable) |
| `ENGRAVING_MODE_CHANGED` | · | · | ✓ | ✓ | ✓ | enabled: bool | [C_Engraving](../api/C_Engraving.md#engraving_mode_changed) |
| `ENGRAVING_TARGETING_MODE_CHANGED` | · | · | ✓ | ✓ | ✓ | enabled: bool | [C_Engraving](../api/C_Engraving.md#engraving_targeting_mode_changed) |
| `ENTERED_DIFFERENT_INSTANCE_FROM_PARTY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#entered_different_instance_from_party) |
| `ENTITLEMENT_DELIVERED` | ✓ | ✓ | ✓ | ✓ | ✓ | entitlementType: WoWEntitlementType, textureID: number, name: string, payloadID: number?, showFancyToast: bool | [C_WowEntitlementInfo](../api/C_WowEntitlementInfo.md#entitlement_delivered) |
| `EQUIPMENT_SETS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EquipmentSet](../api/C_EquipmentSet.md#equipment_sets_changed) |
| `EQUIPMENT_SWAP_FINISHED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: bool, setID: number? | [C_EquipmentSet](../api/C_EquipmentSet.md#equipment_swap_finished) |
| `EQUIPMENT_SWAP_PENDING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EquipmentSet](../api/C_EquipmentSet.md#equipment_swap_pending) |
| `EQUIP_BIND_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number, itemLocation: ItemLocation (ItemLocationMixin) | [C_PaperDollInfo](../api/C_PaperDollInfo.md#equip_bind_confirm) |
| `EQUIP_BIND_REFUNDABLE_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number, itemLocation: ItemLocation (ItemLocationMixin) | [C_Container](../api/C_Container.md#equip_bind_refundable_confirm) |
| `EQUIP_BIND_TRADEABLE_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number, itemLocation: ItemLocation (ItemLocationMixin) | [C_Container](../api/C_Container.md#equip_bind_tradeable_confirm) |
| `EVENT_REALM_QUEUES_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | eventRealmQueues: EventRealmQueues | [C_GameRules](../api/C_GameRules.md#event_realm_queues_updated) |
| `EVENT_SCHEDULER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EventScheduler](../api/C_EventScheduler.md#event_scheduler_update) |
| `EXPAND_BAG_BAR_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | expandBagBar: bool | [C_Container](../api/C_Container.md#expand_bag_bar_changed) |
| `EXTERNAL_EVENT_LAUNCH_URL_FAILED` | · | ✓ | · | · | · |  | [C_ExternalEventURL](../api/C_ExternalEventURL.md#external_event_launch_url_failed) |
| `EXTERNAL_EVENT_LAUNCH_URL_RESULT` | ✓ | · | · | · | · | result: bool | [C_ExternalEventURL](../api/C_ExternalEventURL.md#external_event_launch_url_result) |
| `EXTERNAL_EVENT_URL_CHANGED` | ✓ | · | · | · | · |  | [C_ExternalEventURL](../api/C_ExternalEventURL.md#external_event_url_changed) |
| `EXTRA_BROWSE_INFO_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_AuctionHouse](../api/C_AuctionHouse.md#extra_browse_info_received) |
