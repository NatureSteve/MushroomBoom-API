# Events: N

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `NAME_PLATE_CREATED` | ✓ | ✓ | ✓ | ✓ | ✓ | namePlateFrame: NamePlateFrame | [C_NamePlateManager](../api/C_NamePlateManager.md#name_plate_created) |
| `NAME_PLATE_UNIT_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitToken: UnitTokenType | [C_NamePlateManager](../api/C_NamePlateManager.md#name_plate_unit_added) |
| `NAME_PLATE_UNIT_BEHIND_CAMERA_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant, isBehindCamera: bool | [C_NamePlateManager](../api/C_NamePlateManager.md#name_plate_unit_behind_camera_changed) |
| `NAME_PLATE_UNIT_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | unitToken: UnitTokenType | [C_NamePlateManager](../api/C_NamePlateManager.md#name_plate_unit_removed) |
| `NAVIGATION_DESTINATION_REACHED` | ✓ | ✓ | · | · | · | isWaypoint: bool | [C_Navigation](../api/C_Navigation.md#navigation_destination_reached) |
| `NAVIGATION_FRAME_CREATED` | ✓ | ✓ | · | · | · | region: ScriptRegion | [C_Navigation](../api/C_Navigation.md#navigation_frame_created) |
| `NAVIGATION_FRAME_DESTROYED` | ✓ | ✓ | · | · | · |  | [C_Navigation](../api/C_Navigation.md#navigation_frame_destroyed) |
| `NEIGHBORHOOD_GUILD_SIZE_VALIDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | approved: bool | [C_Housing](../api/C_Housing.md#neighborhood_guild_size_validated) |
| `NEIGHBORHOOD_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodInfo: NeighborhoodInfo | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#neighborhood_info_updated) |
| `NEIGHBORHOOD_INITIATIVE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_NeighborhoodInitiative](../api/C_NeighborhoodInitiative.md#neighborhood_initiative_updated) |
| `NEIGHBORHOOD_INVITE_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: NeighborhoodInviteResult | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#neighborhood_invite_response) |
| `NEIGHBORHOOD_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult, neighborhoodInfos: NeighborhoodInfo[]? | [C_Housing](../api/C_Housing.md#neighborhood_list_updated) |
| `NEIGHBORHOOD_MAP_DATA_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#neighborhood_map_data_updated) |
| `NEIGHBORHOOD_NAME_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodGuid: WOWGUID, neighborhoodName: cstring | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#neighborhood_name_updated) |
| `NEIGHBORHOOD_NAME_VALIDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | approved: bool | [C_Housing](../api/C_Housing.md#neighborhood_name_validated) |
| `NEUTRAL_FACTION_SELECT_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | success: bool | [Unit](../api/Unit.md#neutral_faction_select_result) |
| `NEWCOMER_GRADUATION` | ✓ | ✓ | · | · | · |  | [C_PlayerMentorship](../api/C_PlayerMentorship.md#newcomer_graduation) |
| `NEW_AUCTION_UPDATE` | · | · | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#new_auction_update) |
| `NEW_HOUSING_ITEM_ACQUIRED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemType: HousingItemToastType, itemName: cstring, icon: fileID? | [C_Housing](../api/C_Housing.md#new_housing_item_acquired) |
| `NEW_MATCHMAKING_PARTY_INVITE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_FriendList](../api/C_FriendList.md#new_matchmaking_party_invite) |
| `NEW_MOUNT_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | mountID: number | [C_MountJournal](../api/C_MountJournal.md#new_mount_added) |
| `NEW_PET_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | battlePetGUID: WOWGUID | [C_PetJournal](../api/C_PetJournal.md#new_pet_added) |
| `NEW_RECIPE_LEARNED` | ✓ | ✓ | ✓ | ✓ | ✓ | recipeID: number, recipeLevel: luaIndex?, baseRecipeID: number? | [C_TradeSkillUI](../api/C_TradeSkillUI.md#new_recipe_learned) |
| `NEW_RUNEFORGE_POWER_ADDED` | ✓ | ✓ | · | · | · | powerID: number | [C_LegendaryCrafting](../api/C_LegendaryCrafting.md#new_runeforge_power_added) |
| `NEW_TOY_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number | [C_ToyBoxInfo](../api/C_ToyBoxInfo.md#new_toy_added) |
| `NEW_WARBAND_SCENE_ADDED` | ✓ | ✓ | · | · | · | warbandScenID: number | [C_WarbandScene](../api/C_WarbandScene.md#new_warband_scene_added) |
| `NEW_WMO_CHUNK` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Map](../api/C_Map.md#new_wmo_chunk) |
| `NOTCHED_DISPLAY_MODE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_UI](../api/C_UI.md#notched_display_mode_changed) |
| `NOTIFY_CHAT_SUPPRESSED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_ChatInfo](../api/C_ChatInfo.md#notify_chat_suppressed) |
| `NOTIFY_PVP_AFK_RESULT` | ✓ | ✓ | ✓ | ✓ | ✓ | offender: cstring, numBlackMarksOnOffender: number, numPlayersIHaveReported: number | [C_PvP](../api/C_PvP.md#notify_pvp_afk_result) |
| `NOTIFY_TURN_STRAFE_CHANGE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_KeyBindings](../api/C_KeyBindings.md#notify_turn_strafe_change) |
| `NPE_TUTORIAL_UPDATE` | ✓ | ✓ | · | · | · |  | [C_Tutorial](../api/C_Tutorial.md#npe_tutorial_update) |
