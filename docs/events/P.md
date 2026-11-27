# Events: P

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED` | ✓ | ✓ | · | · | · | playerName: string, maxEligibleLevel: number | [C_DelvesUI](../api/C_DelvesUI.md#party_eligibility_for_delve_tiers_changed) |
| `PARTY_INVITE_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#party_invite_cancel) |
| `PARTY_INVITE_REQUEST` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, isTank: bool, isHealer: bool, isDamage: bool, isNativeRealm: bool, isCrossShard: bool, allowMultipleRoles: bool, inviterGUID: WOWGUID, questSessionActive: bool | [C_PartyInfo](../api/C_PartyInfo.md#party_invite_request) |
| `PARTY_KILL` | ✓ | ✓ | ✓ | ✓ | ✓ | attackerGUID: WOWGUID, targetGUID: WOWGUID | [Unit](../api/Unit.md#party_kill) |
| `PARTY_LEADER_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#party_leader_changed) |
| `PARTY_LFG_RESTRICTED` | ✓ | ✓ | · | · | · |  | [C_PartyInfo](../api/C_PartyInfo.md#party_lfg_restricted) |
| `PARTY_LOOT_METHOD_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#party_loot_method_changed) |
| `PARTY_MEMBER_DISABLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_PartyInfo](../api/C_PartyInfo.md#party_member_disable) |
| `PARTY_MEMBER_ENABLE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_PartyInfo](../api/C_PartyInfo.md#party_member_enable) |
| `PENDING_AZERITE_ESSENCE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | essenceID: number? | [C_AzeriteEssence](../api/C_AzeriteEssence.md#pending_azerite_essence_changed) |
| `PENDING_NEIGHBORHOOD_INVITES_RECIEVED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: NeighborhoodInviteResult, pendingInviteList: string[]? | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#pending_neighborhood_invites_recieved) |
| `PERKS_ACTIVITIES_TRACKED_LIST_CHANGED` | ✓ | ✓ | · | · | · | perksActivityID: number, added: bool | [C_PerksActivities](../api/C_PerksActivities.md#perks_activities_tracked_list_changed) |
| `PERKS_ACTIVITIES_TRACKED_UPDATED` | ✓ | ✓ | · | · | · |  | [C_PerksActivities](../api/C_PerksActivities.md#perks_activities_tracked_updated) |
| `PERKS_ACTIVITIES_UPDATED` | ✓ | ✓ | · | · | · |  | [C_PerksActivities](../api/C_PerksActivities.md#perks_activities_updated) |
| `PERKS_ACTIVITY_COMPLETED` | ✓ | ✓ | · | · | · | perksActivityID: number | [C_PerksActivities](../api/C_PerksActivities.md#perks_activity_completed) |
| `PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_add_pending_shop_item) |
| `PERKS_PROGRAM_CLOSE` | ✓ | ✓ | · | · | · |  | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_close) |
| `PERKS_PROGRAM_CURRENCY_AWARDED` | ✓ | ✓ | · | · | · | value: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_currency_awarded) |
| `PERKS_PROGRAM_CURRENCY_REFRESH` | ✓ | ✓ | · | · | · | oldValue: number, newValue: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_currency_refresh) |
| `PERKS_PROGRAM_DATA_REFRESH` | ✓ | ✓ | · | · | · |  | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_data_refresh) |
| `PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_data_specific_item_refresh) |
| `PERKS_PROGRAM_DISABLED` | ✓ | ✓ | · | · | · |  | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_disabled) |
| `PERKS_PROGRAM_OPEN` | ✓ | ✓ | · | · | · |  | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_open) |
| `PERKS_PROGRAM_PURCHASE_CART_SUCCESS` | ✓ | ✓ | · | · | · | vendorItemIDs: number[] | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_purchase_cart_success) |
| `PERKS_PROGRAM_PURCHASE_SUCCESS` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_purchase_success) |
| `PERKS_PROGRAM_REFUND_SUCCESS` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_refund_success) |
| `PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_remove_pending_shop_item) |
| `PERKS_PROGRAM_RESULT_ERROR` | ✓ | ✓ | · | · | · |  | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_result_error) |
| `PERKS_PROGRAM_SET_FROZEN_ITEM` | ✓ | ✓ | · | · | · | vendorItemID: number | [C_PerksProgram](../api/C_PerksProgram.md#perks_program_set_frozen_item) |
| `PETITION_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GMTicketInfo](../api/C_GMTicketInfo.md#petition_closed) |
| `PETITION_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GMTicketInfo](../api/C_GMTicketInfo.md#petition_show) |
| `PET_ATTACK_START` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_attack_start) |
| `PET_ATTACK_STOP` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_attack_stop) |
| `PET_BAR_HIDEGRID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_bar_hidegrid) |
| `PET_BAR_SHOWGRID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_bar_showgrid) |
| `PET_BAR_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ActionBar](../api/C_ActionBar.md#pet_bar_update) |
| `PET_BAR_UPDATE_COOLDOWN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_bar_update_cooldown) |
| `PET_BAR_UPDATE_USABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#pet_bar_update_usable) |
| `PET_BATTLE_ABILITY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, abilityID: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_ability_changed) |
| `PET_BATTLE_ACTION_SELECTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_action_selected) |
| `PET_BATTLE_AURA_APPLIED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, auraInstanceID: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_aura_applied) |
| `PET_BATTLE_AURA_CANCELED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, auraInstanceID: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_aura_canceled) |
| `PET_BATTLE_AURA_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, auraInstanceID: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_aura_changed) |
| `PET_BATTLE_CAPTURED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_captured) |
| `PET_BATTLE_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_close) |
| `PET_BATTLE_FINAL_ROUND` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_final_round) |
| `PET_BATTLE_HEALTH_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, healthChange: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_health_changed) |
| `PET_BATTLE_LEVEL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, newLevel: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_level_changed) |
| `PET_BATTLE_LOOT_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | typeIdentifier: cstring, itemLink: cstring, quantity: number | [C_Loot](../api/C_Loot.md#pet_battle_loot_received) |
| `PET_BATTLE_MAX_HEALTH_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, healthChange: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_max_health_changed) |
| `PET_BATTLE_OPENING_DONE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_opening_done) |
| `PET_BATTLE_OPENING_START` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_opening_start) |
| `PET_BATTLE_OVER` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_over) |
| `PET_BATTLE_OVERRIDE_ABILITY` | ✓ | ✓ | ✓ | ✓ | ✓ | abilityIndex: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_override_ability) |
| `PET_BATTLE_PET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pet_changed) |
| `PET_BATTLE_PET_ROUND_PLAYBACK_COMPLETE` | ✓ | ✓ | ✓ | ✓ | ✓ | roundNumber: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pet_round_playback_complete) |
| `PET_BATTLE_PET_ROUND_RESULTS` | ✓ | ✓ | ✓ | ✓ | ✓ | roundNumber: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pet_round_results) |
| `PET_BATTLE_PET_TYPE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, stateValue: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pet_type_changed) |
| `PET_BATTLE_PVP_DUEL_REQUESTED` | ✓ | ✓ | ✓ | ✓ | ✓ | fullName: cstring | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pvp_duel_requested) |
| `PET_BATTLE_PVP_DUEL_REQUEST_CANCEL` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_pvp_duel_request_cancel) |
| `PET_BATTLE_QUEUE_PROPOSAL_ACCEPTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_queue_proposal_accepted) |
| `PET_BATTLE_QUEUE_PROPOSAL_DECLINED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_queue_proposal_declined) |
| `PET_BATTLE_QUEUE_PROPOSE_MATCH` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_queue_propose_match) |
| `PET_BATTLE_QUEUE_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_BattlePet](../api/C_BattlePet.md#pet_battle_queue_status) |
| `PET_BATTLE_XP_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | owner: number, petIndex: number, xpChange: number | [C_BattlePet](../api/C_BattlePet.md#pet_battle_xp_changed) |
| `PET_DISMISS_START` | ✓ | ✓ | ✓ | ✓ | ✓ | delay: number | [C_PetInfo](../api/C_PetInfo.md#pet_dismiss_start) |
| `PET_FORCE_NAME_DECLENSION` | ✓ | ✓ | ✓ | ✓ | ✓ | name: cstring, petNumber: number?, declinedName1: cstring?, declinedName2: cstring?, declinedName3: cstring?, declinedName4: cstring?, declinedName5: cstring? | [C_PetInfo](../api/C_PetInfo.md#pet_force_name_declension) |
| `PET_INFO_UPDATE` | ✓ | ✓ | · | · | · |  | [C_StableInfo](../api/C_StableInfo.md#pet_info_update) |
| `PET_JOURNAL_AUTO_SLOTTED_PET` | ✓ | ✓ | ✓ | ✓ | ✓ | slotIndex: number, battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#pet_journal_auto_slotted_pet) |
| `PET_JOURNAL_CAGE_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetJournal](../api/C_PetJournal.md#pet_journal_cage_failed) |
| `PET_JOURNAL_LIST_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetJournal](../api/C_PetJournal.md#pet_journal_list_update) |
| `PET_JOURNAL_NEW_BATTLE_SLOT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetJournal](../api/C_PetJournal.md#pet_journal_new_battle_slot) |
| `PET_JOURNAL_PETS_HEALED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetJournal](../api/C_PetJournal.md#pet_journal_pets_healed) |
| `PET_JOURNAL_PET_DELETED` | ✓ | ✓ | ✓ | ✓ | ✓ | battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#pet_journal_pet_deleted) |
| `PET_JOURNAL_PET_RESTORED` | ✓ | ✓ | ✓ | ✓ | ✓ | battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#pet_journal_pet_restored) |
| `PET_JOURNAL_PET_REVOKED` | ✓ | ✓ | ✓ | ✓ | ✓ | battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#pet_journal_pet_revoked) |
| `PET_JOURNAL_TRAP_LEVEL_SET` | ✓ | ✓ | ✓ | ✓ | ✓ | trapLevel: number | [C_PetJournal](../api/C_PetJournal.md#pet_journal_trap_level_set) |
| `PET_ORDER_MOVE_TO_PENDING_CHANGED` | ✓ | · | · | · | · | isPetOrderMoveToPending: bool | [C_PetInfo](../api/C_PetInfo.md#pet_order_move_to_pending_changed) |
| `PET_SPECIALIZATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpecializationInfo](../api/C_SpecializationInfo.md#pet_specialization_changed) |
| `PET_SPELL_POWER_UPDATE` | · | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#pet_spell_power_update) |
| `PET_STABLE_CLOSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_StableInfo](../api/C_StableInfo.md#pet_stable_closed) |
| `PET_STABLE_FAVORITES_UPDATED` | ✓ | ✓ | · | · | · |  | [C_StableInfo](../api/C_StableInfo.md#pet_stable_favorites_updated) |
| `PET_STABLE_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_StableInfo](../api/C_StableInfo.md#pet_stable_show) |
| `PET_STABLE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_StableInfo](../api/C_StableInfo.md#pet_stable_update) |
| `PET_STABLE_UPDATE_PAPERDOLL` | · | · | ✓ | ✓ | ✓ |  | [C_StableInfo](../api/C_StableInfo.md#pet_stable_update_paperdoll) |
| `PET_STATS_UPDATE` | ✓ | · | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#pet_stats_update) |
| `PET_TALENT_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#pet_talent_update) |
| `PET_UI_CLOSE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PetInfo](../api/C_PetInfo.md#pet_ui_close) |
| `PET_UI_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#pet_ui_update) |
| `PHOTO_SHARING_AUTHORIZATION_NEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PhotoSharing](../api/C_PhotoSharing.md#photo_sharing_authorization_needed) |
| `PHOTO_SHARING_AUTHORIZATION_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | showNotification: bool | [C_PhotoSharing](../api/C_PhotoSharing.md#photo_sharing_authorization_updated) |
| `PHOTO_SHARING_PHOTO_UPLOAD_STATUS` | ✓ | ✓ | ✓ | ✓ | ✓ | uploadStatus: PhotoSharingUploadStatus | [C_PhotoSharing](../api/C_PhotoSharing.md#photo_sharing_photo_upload_status) |
| `PHOTO_SHARING_SCREENSHOT_READY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PhotoSharing](../api/C_PhotoSharing.md#photo_sharing_screenshot_ready) |
| `PHOTO_SHARING_THIRD_PARTY_AUTHORIZATION_NEEDED` | ✓ | ✓ | ✓ | ✓ | ✓ | authUrl: string | [C_PhotoSharing](../api/C_PhotoSharing.md#photo_sharing_third_party_authorization_needed) |
| `PING_SYSTEM_ERROR` | ✓ | ✓ | · | · | · | error: cstring | [C_Ping](../api/C_Ping.md#ping_system_error) |
| `PLAYERBANKBAGSLOTS_CHANGED` | · | · | ✓ | ✓ | ✓ |  | [C_Bank](../api/C_Bank.md#playerbankbagslots_changed) |
| `PLAYERBANKSLOTS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | slot: number | [C_Bank](../api/C_Bank.md#playerbankslots_changed) |
| `PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED` | ✓ | ✓ | · | · | · | slot: number | [C_Bank](../api/C_Bank.md#player_account_bank_tab_slots_changed) |
| `PLAYER_ALIVE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#player_alive) |
| `PLAYER_AVG_ITEM_LEVEL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#player_avg_item_level_update) |
| `PLAYER_CAMPING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#player_camping) |
| `PLAYER_CAN_GLIDE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | canGlide: bool | [Unit](../api/Unit.md#player_can_glide_changed) |
| `PLAYER_CHARACTER_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | characterInfos: HouseOwnerCharacterInfo[], ownerListIndex: number | [C_Housing](../api/C_Housing.md#player_character_list_updated) |
| `PLAYER_CHOICE_CLOSE` | ✓ | ✓ | · | · | · |  | [C_PlayerChoice](../api/C_PlayerChoice.md#player_choice_close) |
| `PLAYER_CHOICE_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PlayerChoice](../api/C_PlayerChoice.md#player_choice_update) |
| `PLAYER_CONTROL_GAINED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LossOfControl](../api/C_LossOfControl.md#player_control_gained) |
| `PLAYER_CONTROL_LOST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_LossOfControl](../api/C_LossOfControl.md#player_control_lost) |
| `PLAYER_DAMAGE_DONE_MODS` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_damage_done_mods) |
| `PLAYER_DEAD` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#player_dead) |
| `PLAYER_DIFFICULTY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#player_difficulty_changed) |
| `PLAYER_ENTERING_BATTLEGROUND` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#player_entering_battleground) |
| `PLAYER_ENTERING_WORLD` | ✓ | ✓ | ✓ | ✓ | ✓ | isInitialLogin: bool, isReloadingUi: bool | [C_System](../api/C_System.md#player_entering_world) |
| `PLAYER_ENTER_COMBAT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_enter_combat) |
| `PLAYER_EQUIPMENT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | equipmentSlot: number, hasCurrent: bool | [C_PaperDollInfo](../api/C_PaperDollInfo.md#player_equipment_changed) |
| `PLAYER_FARSIGHT_FOCUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_farsight_focus_changed) |
| `PLAYER_FLAGS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_flags_changed) |
| `PLAYER_FOCUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_focus_changed) |
| `PLAYER_GAINS_VEHICLE_DATA` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, vehicleUIIndicatorID: number | [C_Vehicle](../api/C_Vehicle.md#player_gains_vehicle_data) |
| `PLAYER_GUILD_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_GuildInfo](../api/C_GuildInfo.md#player_guild_update) |
| `PLAYER_HOUSE_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | houseInfos: HouseInfo[] | [C_Housing](../api/C_Housing.md#player_house_list_updated) |
| `PLAYER_IMPULSE_APPLIED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_impulse_applied) |
| `PLAYER_INSIDE_QUEST_BLOB_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | questID: number, isInside: bool | [C_Minimap](../api/C_Minimap.md#player_inside_quest_blob_state_changed) |
| `PLAYER_INTERACTION_MANAGER_FRAME_HIDE` | ✓ | ✓ | ✓ | ✓ | ✓ | type: PlayerInteractionType | [C_PlayerInteractionManager](../api/C_PlayerInteractionManager.md#player_interaction_manager_frame_hide) |
| `PLAYER_INTERACTION_MANAGER_FRAME_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ | type: PlayerInteractionType | [C_PlayerInteractionManager](../api/C_PlayerInteractionManager.md#player_interaction_manager_frame_show) |
| `PLAYER_IN_COMBAT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | inCombat: bool | [PlayerScript](../api/PlayerScript.md#player_in_combat_changed) |
| `PLAYER_IS_GLIDING_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isGliding: bool | [Unit](../api/Unit.md#player_is_gliding_changed) |
| `PLAYER_JOINED_PVP_MATCH` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#player_joined_pvp_match) |
| `PLAYER_LEARN_PVP_TALENT_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpecializationInfo](../api/C_SpecializationInfo.md#player_learn_pvp_talent_failed) |
| `PLAYER_LEARN_TALENT_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpecializationInfo](../api/C_SpecializationInfo.md#player_learn_talent_failed) |
| `PLAYER_LEAVE_COMBAT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_leave_combat) |
| `PLAYER_LEAVING_WORLD` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#player_leaving_world) |
| `PLAYER_LEVEL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | oldLevel: number, newLevel: number, real: bool | [Unit](../api/Unit.md#player_level_changed) |
| `PLAYER_LEVEL_UP` | ✓ | ✓ | ✓ | ✓ | ✓ | level: number, healthDelta: number, powerDelta: number, numNewTalents: number, numNewPvpTalentSlots: number, strengthDelta: number, agilityDelta: number, staminaDelta: number, intellectDelta: number, spiritDelta: number | [Unit](../api/Unit.md#player_level_up) |
| `PLAYER_LOGIN` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#player_login) |
| `PLAYER_LOGOUT` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#player_logout) |
| `PLAYER_LOOT_SPEC_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#player_loot_spec_updated) |
| `PLAYER_LOSES_VEHICLE_DATA` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [C_Vehicle](../api/C_Vehicle.md#player_loses_vehicle_data) |
| `PLAYER_MAP_CHANGED` | ✓ | ✓ | · | · | · | oldMapID: number, newMapID: number | [C_Map](../api/C_Map.md#player_map_changed) |
| `PLAYER_MAX_LEVEL_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_max_level_update) |
| `PLAYER_MONEY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_CurrencyInfo](../api/C_CurrencyInfo.md#player_money) |
| `PLAYER_MOUNT_DISPLAY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_mount_display_changed) |
| `PLAYER_PVP_FLAG_CHANGED` | ✓ | · | · | · | · | isPvpFlagged: bool | [C_PvP](../api/C_PvP.md#player_pvp_flag_changed) |
| `PLAYER_PVP_KILLS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_pvp_kills_changed) |
| `PLAYER_PVP_RANK_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_pvp_rank_changed) |
| `PLAYER_PVP_TALENT_UPDATE` | ✓ | ✓ | · | · | · |  | [C_SpecializationInfo](../api/C_SpecializationInfo.md#player_pvp_talent_update) |
| `PLAYER_QUITING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_System](../api/C_System.md#player_quiting) |
| `PLAYER_REGEN_DISABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_regen_disabled) |
| `PLAYER_REGEN_ENABLED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_regen_enabled) |
| `PLAYER_REPORT_SUBMITTED` | ✓ | ✓ | ✓ | ✓ | ✓ | invitedByGUID: WOWGUID | [C_GMTicketInfo](../api/C_GMTicketInfo.md#player_report_submitted) |
| `PLAYER_ROLES_ASSIGNED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PartyInfo](../api/C_PartyInfo.md#player_roles_assigned) |
| `PLAYER_SKINNED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasFreeRepop: number | [C_DeathInfo](../api/C_DeathInfo.md#player_skinned) |
| `PLAYER_SOFT_ENEMY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_soft_enemy_changed) |
| `PLAYER_SOFT_FRIEND_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_soft_friend_changed) |
| `PLAYER_SOFT_INTERACT_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | oldTarget: WOWGUID, newTarget: WOWGUID | [Unit](../api/Unit.md#player_soft_interact_changed) |
| `PLAYER_SOFT_TARGET_INTERACTION` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_soft_target_interaction) |
| `PLAYER_SPECIALIZATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_specialization_changed) |
| `PLAYER_STARTED_LOOKING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_started_looking) |
| `PLAYER_STARTED_MOVING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_started_moving) |
| `PLAYER_STARTED_TURNING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_started_turning) |
| `PLAYER_STOPPED_LOOKING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_stopped_looking) |
| `PLAYER_STOPPED_MOVING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_stopped_moving) |
| `PLAYER_STOPPED_TURNING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_stopped_turning) |
| `PLAYER_SWING` | ✓ | · | · | · | · | swingDuration: number, swingType: PlayerSwingType | [C_SwingTimer](../api/C_SwingTimer.md#player_swing) |
| `PLAYER_SWING_RANGE_UPDATE` | ✓ | · | · | · | · | swingType: PlayerSwingType, isInRange: bool, checksRange: bool | [C_SwingTimer](../api/C_SwingTimer.md#player_swing_range_update) |
| `PLAYER_TALENT_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_SpecializationInfo](../api/C_SpecializationInfo.md#player_talent_update) |
| `PLAYER_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_target_changed) |
| `PLAYER_TARGET_DIED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [PlayerScript](../api/PlayerScript.md#player_target_died) |
| `PLAYER_TARGET_SET_ATTACKING` | · | · | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_target_set_attacking) |
| `PLAYER_TOTEM_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | totemSlot: luaIndex | [C_SpellBook](../api/C_SpellBook.md#player_totem_update) |
| `PLAYER_TRADE_CURRENCY` | ✓ | ✓ | · | · | · |  | [C_TradeInfo](../api/C_TradeInfo.md#player_trade_currency) |
| `PLAYER_TRADE_MONEY` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeInfo](../api/C_TradeInfo.md#player_trade_money) |
| `PLAYER_TRIAL_XP_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_trial_xp_update) |
| `PLAYER_UNGHOST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_DeathInfo](../api/C_DeathInfo.md#player_unghost) |
| `PLAYER_UPDATE_RESTING` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#player_update_resting) |
| `PLAYER_XP_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#player_xp_update) |
| `PLAY_MOVIE` | ✓ | ✓ | ✓ | ✓ | ✓ | movieID: number | [Cinematic](../api/Cinematic.md#play_movie) |
| `PORTRAITS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#portraits_updated) |
| `POST_MATCH_CURRENCY_REWARD_UPDATE` | ✓ | ✓ | · | · | · | reward: PVPPostMatchCurrencyReward | [C_PvP](../api/C_PvP.md#post_match_currency_reward_update) |
| `POST_MATCH_ITEM_REWARD_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#post_match_item_reward_update) |
| `PREVIEW_PET_TALENT_POINTS_CHANGED` | · | · | ✓ | ✓ | ✓ | talentIndex: number, tabIndex: number, groupIndex: number, points: number | [C_PaperDollInfo](../api/C_PaperDollInfo.md#preview_pet_talent_points_changed) |
| `PREVIEW_TALENT_POINTS_CHANGED` | · | · | ✓ | ✓ | ✓ | talentIndex: number, tabIndex: number, groupIndex: number, points: number | [C_PaperDollInfo](../api/C_PaperDollInfo.md#preview_talent_points_changed) |
| `PREVIEW_TALENT_PRIMARY_TREE_CHANGED` | · | · | ✓ | ✓ | ✓ | newTabID: number | [C_PaperDollInfo](../api/C_PaperDollInfo.md#preview_talent_primary_tree_changed) |
| `PROFESSION_EQUIPMENT_CHANGED` | ✓ | ✓ | · | · | · | skillLineID: number, isTool: bool | [C_PaperDollInfo](../api/C_PaperDollInfo.md#profession_equipment_changed) |
| `PROFESSION_RESPEC_CONFIRMATION` | ✓ | ✓ | · | · | · | skillName: cstring | [C_TradeSkillUI](../api/C_TradeSkillUI.md#profession_respec_confirmation) |
| `PROVING_GROUNDS_SCORE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | points: number | [Unit](../api/Unit.md#proving_grounds_score_update) |
| `PURCHASE_PLOT_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | result: number | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#purchase_plot_result) |
| `PVPQUEUE_ANYWHERE_SHOW` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvpqueue_anywhere_show) |
| `PVPQUEUE_ANYWHERE_UPDATE_AVAILABLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvpqueue_anywhere_update_available) |
| `PVP_BRAWL_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_brawl_info_updated) |
| `PVP_MATCH_ACTIVE` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#pvp_match_active) |
| `PVP_MATCH_COMPLETE` | ✓ | ✓ | · | · | · | winner: number, duration: time_t | [C_PvP](../api/C_PvP.md#pvp_match_complete) |
| `PVP_MATCH_INACTIVE` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#pvp_match_inactive) |
| `PVP_MATCH_STATE_CHANGED` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#pvp_match_state_changed) |
| `PVP_POWER_UPDATE` | ✓ | ✓ | · | · | · |  | [C_PaperDollInfo](../api/C_PaperDollInfo.md#pvp_power_update) |
| `PVP_RATED_STATS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_rated_stats_update) |
| `PVP_REWARDS_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_rewards_update) |
| `PVP_ROLE_POPUP_HIDE` | ✓ | ✓ | · | · | · | readyCheckInfo: PvpReadyCheckInfo? | [C_PvP](../api/C_PvP.md#pvp_role_popup_hide) |
| `PVP_ROLE_POPUP_SHOW` | ✓ | ✓ | · | · | · | readyCheckInfo: PvpReadyCheckInfo | [C_PvP](../api/C_PvP.md#pvp_role_popup_show) |
| `PVP_ROLE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_role_update) |
| `PVP_SPECIAL_EVENT_INFO_UPDATED` | ✓ | ✓ | · | · | · |  | [C_PvP](../api/C_PvP.md#pvp_special_event_info_updated) |
| `PVP_TIMER_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#pvp_timer_update) |
| `PVP_TYPES_ENABLED` | ✓ | ✓ | ✓ | ✓ | ✓ | wargameBattlegrounds: bool, ratedBattlegrounds: bool, ratedArenas: bool, ratedSoloShuffle: bool, ratedBGBlitz: bool | [C_PvP](../api/C_PvP.md#pvp_types_enabled) |
| `PVP_VEHICLE_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_vehicle_info_updated) |
| `PVP_WORLDSTATE_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_PvP](../api/C_PvP.md#pvp_worldstate_update) |
