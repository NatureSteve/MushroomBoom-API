# Events: U

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `UI_ERROR_MESSAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | errorType: luaIndex, message: string | [C_System](../api/C_System.md#ui_error_message) |
| `UI_ERROR_POPUP` | ✓ | ✓ | · | · | · | errorType: luaIndex, message: string | [C_System](../api/C_System.md#ui_error_popup) |
| `UI_INFO_MESSAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | errorType: luaIndex, message: string | [C_System](../api/C_System.md#ui_info_message) |
| `UI_MODEL_SCENE_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ModelInfo](../api/C_ModelInfo.md#ui_model_scene_info_updated) |
| `UI_SCALE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_UI](../api/C_UI.md#ui_scale_changed) |
| `ULTIMATE_PROGRESS_CHANGED` | · | ✓ | · | · | · |  | [C_ActionBar](../api/C_ActionBar.md#ultimate_progress_changed) |
| `UNIQUE_QUEST_CHOICE_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_QuestChoice](../api/C_QuestChoice.md#unique_quest_choice_update) |
| `UNIT_ABSORB_AMOUNT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_absorb_amount_changed) |
| `UNIT_AREA_CHANGED` | ✓ | ✓ | · | · | · | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_area_changed) |
| `UNIT_ARENA_COOLDOWNS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_arena_cooldowns_update) |
| `UNIT_ATTACK` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_attack) |
| `UNIT_ATTACK_POWER` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_attack_power) |
| `UNIT_ATTACK_SPEED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_attack_speed) |
| `UNIT_AURA` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, updateInfo: UnitAuraUpdateInfo | [C_UnitAuras](../api/C_UnitAuras.md#unit_aura) |
| `UNIT_AURA_BLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, auraInstanceID: number | [C_UnitAuras](../api/C_UnitAuras.md#unit_aura_blocked) |
| `UNIT_AURA_BLOCK_LIST_CLEARED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_UnitAuras](../api/C_UnitAuras.md#unit_aura_block_list_cleared) |
| `UNIT_CHEAT_TOGGLE_EVENT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#unit_cheat_toggle_event) |
| `UNIT_CLASSIFICATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_classification_changed) |
| `UNIT_COMBAT` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, event: cstring, flagText: cstring, amount: number, schoolMask: number | [Unit](../api/Unit.md#unit_combat) |
| `UNIT_CONNECTION` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, isConnected: bool | [Unit](../api/Unit.md#unit_connection) |
| `UNIT_CTR_OPTIONS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_ctr_options) |
| `UNIT_DAMAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_damage) |
| `UNIT_DEFENSE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_defense) |
| `UNIT_DIED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitGUID: WOWGUID | [Unit](../api/Unit.md#unit_died) |
| `UNIT_DISPLAYPOWER` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_displaypower) |
| `UNIT_DISTANCE_CHECK_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, isInDistance: bool | [Unit](../api/Unit.md#unit_distance_check_update) |
| `UNIT_ENTERED_VEHICLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, showVehicleFrame: bool, isControlSeat: bool, vehicleUIIndicatorID: number, vehicleGUID: WOWGUID, mayChooseExit: bool, hasPitch: bool | [C_Vehicle](../api/C_Vehicle.md#unit_entered_vehicle) |
| `UNIT_ENTERING_VEHICLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, showVehicleFrame: bool, isControlSeat: bool, vehicleUIIndicatorID: number, vehicleGUID: WOWGUID, mayChooseExit: bool, hasPitch: bool | [C_Vehicle](../api/C_Vehicle.md#unit_entering_vehicle) |
| `UNIT_EXITED_VEHICLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_Vehicle](../api/C_Vehicle.md#unit_exited_vehicle) |
| `UNIT_EXITING_VEHICLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_Vehicle](../api/C_Vehicle.md#unit_exiting_vehicle) |
| `UNIT_FACTION` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_faction) |
| `UNIT_FLAGS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_flags) |
| `UNIT_FORM_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_form_changed) |
| `UNIT_GUILD_LEVEL` | ✓ | ✓ | ✓ | ✓ | ✓ | newLevel: number | [C_GuildInfo](../api/C_GuildInfo.md#unit_guild_level) |
| `UNIT_HAPPINESS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_happiness) |
| `UNIT_HEALTH` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_health) |
| `UNIT_HEALTH_FREQUENT` | · | · | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_health_frequent) |
| `UNIT_HEAL_ABSORB_AMOUNT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_heal_absorb_amount_changed) |
| `UNIT_HEAL_PREDICTION` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_heal_prediction) |
| `UNIT_INVENTORY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_inventory_changed) |
| `UNIT_IN_RANGE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, isInRange: bool | [Unit](../api/Unit.md#unit_in_range_update) |
| `UNIT_LEVEL` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_level) |
| `UNIT_LOOT` | ✓ | ✓ | ✓ | ✓ | ✓ | unitGUID: WOWGUID, hasLoot: bool | [Unit](../api/Unit.md#unit_loot) |
| `UNIT_MANA` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_mana) |
| `UNIT_MAXHEALTH` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_maxhealth) |
| `UNIT_MAXPOWER` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, powerType: cstring | [Unit](../api/Unit.md#unit_maxpower) |
| `UNIT_MAX_HEALTH_MODIFIERS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, percentMaxHealthAdjusted: number | [Unit](../api/Unit.md#unit_max_health_modifiers_changed) |
| `UNIT_MODEL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_model_changed) |
| `UNIT_NAME_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_name_update) |
| `UNIT_OTHER_PARTY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_other_party_changed) |
| `UNIT_PET` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_pet) |
| `UNIT_PET_EXPERIENCE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_pet_experience) |
| `UNIT_PET_TRAINING_POINTS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_pet_training_points) |
| `UNIT_PHASE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_phase) |
| `UNIT_PING_PIN_ADDED` | ✓ | ✓ | · | · | · | guid: WOWGUID, uiTextureKit: textureKit | [C_PingSecure](../api/C_PingSecure.md#unit_ping_pin_added) |
| `UNIT_PING_PIN_REMOVED` | ✓ | ✓ | · | · | · | guid: WOWGUID | [C_PingSecure](../api/C_PingSecure.md#unit_ping_pin_removed) |
| `UNIT_PORTRAIT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_portrait_update) |
| `UNIT_POWER_BAR_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_power_bar_hide) |
| `UNIT_POWER_BAR_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_power_bar_show) |
| `UNIT_POWER_BAR_TIMER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_power_bar_timer_update) |
| `UNIT_POWER_FREQUENT` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, powerType: cstring | [Unit](../api/Unit.md#unit_power_frequent) |
| `UNIT_POWER_POINT_CHARGE` | ✓ | ✓ | · | · | · | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_power_point_charge) |
| `UNIT_POWER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, powerType: cstring | [Unit](../api/Unit.md#unit_power_update) |
| `UNIT_QUEST_LOG_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_quest_log_changed) |
| `UNIT_RANGEDDAMAGE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_rangeddamage) |
| `UNIT_RANGED_ATTACK_POWER` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_ranged_attack_power) |
| `UNIT_RESISTANCES` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_resistances) |
| `UNIT_SPELLCAST_CHANNEL_START` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_channel_start) |
| `UNIT_SPELLCAST_CHANNEL_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, interruptedBy: WOWGUID, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_channel_stop) |
| `UNIT_SPELLCAST_CHANNEL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_channel_update) |
| `UNIT_SPELLCAST_DELAYED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_delayed) |
| `UNIT_SPELLCAST_EMPOWER_START` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_empower_start) |
| `UNIT_SPELLCAST_EMPOWER_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, complete: bool, interruptedBy: WOWGUID, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_empower_stop) |
| `UNIT_SPELLCAST_EMPOWER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_empower_update) |
| `UNIT_SPELLCAST_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_failed) |
| `UNIT_SPELLCAST_FAILED_QUIET` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_failed_quiet) |
| `UNIT_SPELLCAST_INTERRUPTED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, interruptedBy: WOWGUID, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_interrupted) |
| `UNIT_SPELLCAST_INTERRUPTIBLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_spellcast_interruptible) |
| `UNIT_SPELLCAST_NOT_INTERRUPTIBLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_spellcast_not_interruptible) |
| `UNIT_SPELLCAST_RETICLE_CLEAR` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number | [Unit](../api/Unit.md#unit_spellcast_reticle_clear) |
| `UNIT_SPELLCAST_RETICLE_TARGET` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number | [Unit](../api/Unit.md#unit_spellcast_reticle_target) |
| `UNIT_SPELLCAST_SENT` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, target: cstring, castGUID: WOWGUID, spellID: number | [Unit](../api/Unit.md#unit_spellcast_sent) |
| `UNIT_SPELLCAST_START` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_start) |
| `UNIT_SPELLCAST_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_stop) |
| `UNIT_SPELLCAST_SUCCEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, castGUID: WOWGUID, spellID: number, castBarID: UnitCastBarID? | [Unit](../api/Unit.md#unit_spellcast_succeeded) |
| `UNIT_SPELL_DIMINISH_CATEGORY_STATE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, trackerInfo: SpellDiminishTrackerInfo | [C_SpellDiminish](../api/C_SpellDiminish.md#unit_spell_diminish_category_state_updated) |
| `UNIT_SPELL_HASTE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_spell_haste) |
| `UNIT_STATS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_stats) |
| `UNIT_TARGET` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_target) |
| `UNIT_TARGETABLE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_targetable_changed) |
| `UNIT_THREAT_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_threat_list_update) |
| `UNIT_THREAT_SITUATION_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#unit_threat_situation_update) |
| `UPDATE_ACTIVE_BATTLEFIELD` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#update_active_battlefield) |
| `UPDATE_ALL_UI_WIDGETS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_UIWidgetManager](../api/C_UIWidgetManager.md#update_all_ui_widgets) |
| `UPDATE_BATTLEFIELD_SCORE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#update_battlefield_score) |
| `UPDATE_BATTLEFIELD_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ | battleFieldIndex: number | [C_PvP](../api/C_PvP.md#update_battlefield_status) |
| `UPDATE_BINDINGS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_KeyBindings](../api/C_KeyBindings.md#update_bindings) |
| `UPDATE_BONUS_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#update_bonus_actionbar) |
| `UPDATE_BULLETIN_BOARD_MEMBER_TYPE` | ✓ | ✓ | ✓ | ✓ | ✓ | player: WOWGUID, residentType: ResidentType | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#update_bulletin_board_member_type) |
| `UPDATE_BULLETIN_BOARD_ROSTER` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodInfo: NeighborhoodInfo, rosterMemberList: NeighborhoodRosterMemberInfo[] | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#update_bulletin_board_roster) |
| `UPDATE_BULLETIN_BOARD_ROSTER_STATUSES` | ✓ | ✓ | ✓ | ✓ | ✓ | rosterMemberList: NeighborhoodRosterMemberUpdateInfo[] | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#update_bulletin_board_roster_statuses) |
| `UPDATE_CHAT_COLOR` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, r: number, g: number, b: number | [C_ChatInfo](../api/C_ChatInfo.md#update_chat_color) |
| `UPDATE_CHAT_COLOR_NAME_BY_CLASS` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, colorNameByClass: bool | [C_ChatInfo](../api/C_ChatInfo.md#update_chat_color_name_by_class) |
| `UPDATE_CHAT_WINDOWS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ChatInfo](../api/C_ChatInfo.md#update_chat_windows) |
| `UPDATE_EXHAUSTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#update_exhaustion) |
| `UPDATE_EXTRA_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#update_extra_actionbar) |
| `UPDATE_FACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#update_faction) |
| `UPDATE_FLOATING_CHAT_WINDOWS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ChatInfo](../api/C_ChatInfo.md#update_floating_chat_windows) |
| `UPDATE_INSTANCE_INFO` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_EncounterInfo](../api/C_EncounterInfo.md#update_instance_info) |
| `UPDATE_INVENTORY_ALERTS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#update_inventory_alerts) |
| `UPDATE_INVENTORY_DURABILITY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#update_inventory_durability) |
| `UPDATE_LFG_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LFGInfo](../api/C_LFGInfo.md#update_lfg_list) |
| `UPDATE_MACROS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Macro](../api/C_Macro.md#update_macros) |
| `UPDATE_MASTER_LOOT_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#update_master_loot_list) |
| `UPDATE_MOUSEOVER_UNIT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#update_mouseover_unit) |
| `UPDATE_MULTI_CAST_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#update_multi_cast_actionbar) |
| `UPDATE_OVERRIDE_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#update_override_actionbar) |
| `UPDATE_PENDING_MAIL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Mail](../api/C_Mail.md#update_pending_mail) |
| `UPDATE_POSSESS_BAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#update_possess_bar) |
| `UPDATE_SHAPESHIFT_COOLDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#update_shapeshift_cooldown) |
| `UPDATE_SHAPESHIFT_FORM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#update_shapeshift_form) |
| `UPDATE_SHAPESHIFT_FORMS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#update_shapeshift_forms) |
| `UPDATE_SHAPESHIFT_USABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpellBook](../api/C_SpellBook.md#update_shapeshift_usable) |
| `UPDATE_SPELL_TARGET_ITEM_CONTEXT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Spell](../api/C_Spell.md#update_spell_target_item_context) |
| `UPDATE_STEALTH` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#update_stealth) |
| `UPDATE_SUMMONPETS_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetJournal](../api/C_PetJournal.md#update_summonpets_action) |
| `UPDATE_TRADESKILL_CAST_STOPPED` | ✓ | ✓ | · | · | · | isScrapping: bool | [C_TradeSkillUI](../api/C_TradeSkillUI.md#update_tradeskill_cast_stopped) |
| `UPDATE_TRADESKILL_RECAST` | · | · | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#update_tradeskill_recast) |
| `UPDATE_UI_WIDGET` | ✓ | ✓ | ✓ | ✓ | ✓ | widgetInfo: UIWidgetInfo | [C_UIWidgetManager](../api/C_UIWidgetManager.md#update_ui_widget) |
| `UPDATE_VEHICLE_ACTIONBAR` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#update_vehicle_actionbar) |
| `UPDATE_WEB_TICKET` | ✓ | ✓ | ✓ | ✓ | ✓ | hasTicket: bool, numTickets: number?, ticketStatus: number?, caseIndex: number?, waitTimeMinutes: number?, waitMessage: cstring?, caseTitle: cstring?, caseDescription: cstring? | [C_GMTicketInfo](../api/C_GMTicketInfo.md#update_web_ticket) |
| `URL_TEXTURE_REQUEST_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | texture: SimpleTexture, result: UrlTextureResult | [C_Texture](../api/C_Texture.md#url_texture_request_result) |
| `USER_WAYPOINT_UPDATED` | ✓ | ✓ | · | · | · |  | [C_Map](../api/C_Map.md#user_waypoint_updated) |
| `USE_BIND_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Item](../api/C_Item.md#use_bind_confirm) |
| `USE_COMBINED_BAGS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | useCombinedBags: bool | [C_Container](../api/C_Container.md#use_combined_bags_changed) |
| `USE_GLYPH` | ✓ | ✓ | ✓ | ✓ | ✓ | spellID: number | [C_GlyphInfo](../api/C_GlyphInfo.md#use_glyph) |
| `USE_NO_REFUND_CONFIRM` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Item](../api/C_Item.md#use_no_refund_confirm) |
