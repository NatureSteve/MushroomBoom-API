# Events: H

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `HANDLE_UI_ACTION` | ✓ | ✓ | ✓ | ✓ | ✓ | actionType: UIActionType | [C_UIActionHandler](../api/C_UIActionHandler.md#handle_ui_action) |
| `HARDCORE_DEATHS` | ✓ | ✓ | ✓ | ✓ | ✓ | memberName: cstring | [C_DeathAlert](../api/C_DeathAlert.md#hardcore_deaths) |
| `HEARTHSTONE_BOUND` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Unit](../api/Unit.md#hearthstone_bound) |
| `HEIRLOOMS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | itemID: number?, updateReason: cstring?, hideUntilLearned: bool? | [C_HeirloomInfo](../api/C_HeirloomInfo.md#heirlooms_updated) |
| `HEIRLOOM_UPGRADE_TARGETING_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | pendingHeirloomUpgradeSpellcast: bool | [C_HeirloomInfo](../api/C_HeirloomInfo.md#heirloom_upgrade_targeting_changed) |
| `HIDDEN_GROUP_BUFFS_CHANGED` | ✓ | ✓ | · | · | · | spellIDs: number[] | [C_UnitAuras](../api/C_UnitAuras.md#hidden_group_buffs_changed) |
| `HIDE_HYPERLINK_TOOLTIP` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TooltipInfo](../api/C_TooltipInfo.md#hide_hyperlink_tooltip) |
| `HIDE_SUBTITLE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [Cinematic](../api/Cinematic.md#hide_subtitle) |
| `HONOR_LEVEL_UPDATE` | ✓ | ✓ | · | · | · | isHigherLevel: bool | [C_PvP](../api/C_PvP.md#honor_level_update) |
| `HONOR_XP_UPDATE` | ✓ | ✓ | ✓ | ✓ | ✓ | unitTarget: UnitTokenVariant | [Unit](../api/Unit.md#honor_xp_update) |
| `HOUSE_DECOR_ADDED_TO_CHEST` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID, decorID: number | [C_HousingDecor](../api/C_HousingDecor.md#house_decor_added_to_chest) |
| `HOUSE_EDITOR_AVAILABILITY_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HouseEditor](../api/C_HouseEditor.md#house_editor_availability_changed) |
| `HOUSE_EDITOR_MODE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | currentEditMode: HouseEditorMode | [C_HouseEditor](../api/C_HouseEditor.md#house_editor_mode_changed) |
| `HOUSE_EDITOR_MODE_CHANGE_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_HouseEditor](../api/C_HouseEditor.md#house_editor_mode_change_failure) |
| `HOUSE_EXTERIOR_DECOR_HIDDEN_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isDecorHidden: bool | [C_HouseExterior](../api/C_HouseExterior.md#house_exterior_decor_hidden_changed) |
| `HOUSE_EXTERIOR_POSITION_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ | housingResult: HousingResult | [C_HousingDecor](../api/C_HousingDecor.md#house_exterior_position_failure) |
| `HOUSE_EXTERIOR_POSITION_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingDecor](../api/C_HousingDecor.md#house_exterior_position_success) |
| `HOUSE_EXTERIOR_TYPE_UNLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | fixtureID: number | [C_HouseExterior](../api/C_HouseExterior.md#house_exterior_type_unlocked) |
| `HOUSE_FINDER_NEIGHBORHOOD_DATA_RECIEVED` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodPlots: NeighborhoodPlotMapInfo[] | [C_Housing](../api/C_Housing.md#house_finder_neighborhood_data_recieved) |
| `HOUSE_INFO_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#house_info_updated) |
| `HOUSE_LEVEL_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | newHouseLevelInfo: HouseLevelInfo? | [C_Housing](../api/C_Housing.md#house_level_changed) |
| `HOUSE_LEVEL_FAVOR_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | houseLevelFavor: HouseLevelFavor | [C_Housing](../api/C_Housing.md#house_level_favor_updated) |
| `HOUSE_PLOT_ENTERED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#house_plot_entered) |
| `HOUSE_PLOT_EXITED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#house_plot_exited) |
| `HOUSE_RESERVATION_RESPONSE_RECIEVED` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_Housing](../api/C_Housing.md#house_reservation_response_recieved) |
| `HOUSE_RESET_COMPLETED` | ✓ | ✓ | · | · | · |  | [C_Housing](../api/C_Housing.md#house_reset_completed) |
| `HOUSE_RESET_FAILED` | ✓ | ✓ | · | · | · | result: HousingResult | [C_Housing](../api/C_Housing.md#house_reset_failed) |
| `HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasHoveredTarget: bool, targetType: HousingBasicModeTargetType | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_basic_mode_hovered_target_changed) |
| `HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | targetType: HousingBasicModeTargetType, activeFlags: HousingDecorPlacementRestriction | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_basic_mode_placement_flags_updated) |
| `HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelectedTarget: bool, targetType: HousingBasicModeTargetType, isPreview: bool | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_basic_mode_selected_target_changed) |
| `HOUSING_BLUEPRINTS_AVAILABILITY_CHANGED` | ✓ | ✓ | · | · | · |  | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprints_availability_changed) |
| `HOUSING_BLUEPRINT_COLLECTION_FAILURE` | ✓ | ✓ | · | · | · | result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_collection_failure) |
| `HOUSING_BLUEPRINT_COLLECTION_RECEIVED` | ✓ | ✓ | · | · | · | collection: HousingBlueprintCollection | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_collection_received) |
| `HOUSING_BLUEPRINT_CONTENTS_FAILURE` | ✓ | ✓ | · | · | · | blueprintShareCode: string, result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_contents_failure) |
| `HOUSING_BLUEPRINT_CONTENTS_RECEIVED` | ✓ | ✓ | · | · | · | contentInfo: HousingBlueprintContentInfo | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_contents_received) |
| `HOUSING_BLUEPRINT_DELETE_FAILURE` | ✓ | ✓ | · | · | · | blueprintID: BigUInteger, result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_delete_failure) |
| `HOUSING_BLUEPRINT_DELETE_SUCCESS` | ✓ | ✓ | · | · | · | blueprintID: BigUInteger | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_delete_success) |
| `HOUSING_BLUEPRINT_EXPORT_FAILURE` | ✓ | ✓ | · | · | · | result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_export_failure) |
| `HOUSING_BLUEPRINT_EXPORT_SUCCESS` | ✓ | ✓ | · | · | · | blueprintShareCode: string | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_export_success) |
| `HOUSING_BLUEPRINT_IMPORT_FAILURE` | ✓ | ✓ | · | · | · | result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_import_failure) |
| `HOUSING_BLUEPRINT_IMPORT_STARTED` | ✓ | ✓ | · | · | · |  | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_import_started) |
| `HOUSING_BLUEPRINT_IMPORT_SUCCESS` | ✓ | ✓ | · | · | · |  | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_import_success) |
| `HOUSING_BLUEPRINT_RENAME_FAILURE` | ✓ | ✓ | · | · | · | blueprintID: BigUInteger, result: HousingResult | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_rename_failure) |
| `HOUSING_BLUEPRINT_RENAME_SUCCESS` | ✓ | ✓ | · | · | · | blueprintID: BigUInteger, name: string | [C_HousingBlueprint](../api/C_HousingBlueprint.md#housing_blueprint_rename_success) |
| `HOUSING_CATALOG_CATEGORY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | categoryID: number | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_catalog_category_updated) |
| `HOUSING_CATALOG_SUBCATEGORY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | subcategoryID: number | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_catalog_subcategory_updated) |
| `HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasHoveredTarget: bool, targetType: HousingCleanupModeTargetType | [C_HousingCleanupMode](../api/C_HousingCleanupMode.md#housing_cleanup_mode_hovered_target_changed) |
| `HOUSING_CLEANUP_MODE_TARGET_SELECTED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingCleanupMode](../api/C_HousingCleanupMode.md#housing_cleanup_mode_target_selected) |
| `HOUSING_CORE_FIXTURE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | coreFixtureType: HousingFixtureType | [C_HouseExterior](../api/C_HouseExterior.md#housing_core_fixture_changed) |
| `HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasHoveredTarget: bool, targetType: HousingCustomizeModeTargetType | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_customize_mode_hovered_target_changed) |
| `HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelectedTarget: bool, targetType: HousingCustomizeModeTargetType | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_customize_mode_selected_target_changed) |
| `HOUSING_DECOR_ADD_TO_PREVIEW_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ | previewItemData: HousingPreviewItemData | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_decor_add_to_preview_list) |
| `HOUSING_DECOR_CUSTOMIZATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_decor_customization_changed) |
| `HOUSING_DECOR_DYE_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID, housingResult: HousingResult | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_decor_dye_failure) |
| `HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isFreePlaceEnabled: bool | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_decor_free_place_status_changed) |
| `HOUSING_DECOR_GRID_SNAP_OCCURRED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_decor_grid_snap_occurred) |
| `HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isGridSnapEnabled: bool | [C_HousingBasicMode](../api/C_HousingBasicMode.md#housing_decor_grid_snap_status_changed) |
| `HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isGridVisible: bool | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_grid_visibility_status_changed) |
| `HOUSING_DECOR_PLACE_FAILURE` | ✓ | ✓ | ✓ | ✓ | ✓ | housingResult: HousingResult | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_place_failure) |
| `HOUSING_DECOR_PLACE_SUCCESS` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID, size: HousingCatalogEntrySize, isNew: bool, isPreview: bool | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_place_success) |
| `HOUSING_DECOR_PRECISION_MANIPULATION_EVENT` | ✓ | ✓ | ✓ | ✓ | ✓ | event: TransformManipulatorEvent | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_decor_precision_manipulation_event) |
| `HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isManipulatingSelection: bool | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_decor_precision_manipulation_status_changed) |
| `HOUSING_DECOR_PRECISION_SUBMODE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | activeSubmode: HousingPrecisionSubmode? | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_decor_precision_submode_changed) |
| `HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_decor_preview_list_remove_from_world) |
| `HOUSING_DECOR_PREVIEW_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_decor_preview_list_updated) |
| `HOUSING_DECOR_PREVIEW_STATE_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isPreviewState: bool | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_preview_state_changed) |
| `HOUSING_DECOR_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ | decorGUID: WOWGUID | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_removed) |
| `HOUSING_DECOR_SELECT_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_HousingDecor](../api/C_HousingDecor.md#housing_decor_select_response) |
| `HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasHoveredTarget: bool, targetType: HousingExpertModeTargetType | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_expert_mode_hovered_target_changed) |
| `HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | targetType: HousingExpertModeTargetType, activeFlags: HousingDecorPlacementRestriction | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_expert_mode_placement_flags_updated) |
| `HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelectedTarget: bool, targetType: HousingExpertModeTargetType | [C_HousingExpertMode](../api/C_HousingExpertMode.md#housing_expert_mode_selected_target_changed) |
| `HOUSING_FIXTURE_HOVER_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | anyHovered: bool | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_hover_changed) |
| `HOUSING_FIXTURE_POINT_FRAMES_RELEASED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_point_frames_released) |
| `HOUSING_FIXTURE_POINT_FRAME_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | pointFrame: HousingFixturePointFrame | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_point_frame_added) |
| `HOUSING_FIXTURE_POINT_FRAME_RELEASED` | ✓ | ✓ | ✓ | ✓ | ✓ | pointFrame: HousingFixturePointFrame | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_point_frame_released) |
| `HOUSING_FIXTURE_POINT_SELECTION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelection: bool | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_point_selection_changed) |
| `HOUSING_FIXTURE_UNLOCKED` | ✓ | ✓ | ✓ | ✓ | ✓ | fixtureID: number | [C_HouseExterior](../api/C_HouseExterior.md#housing_fixture_unlocked) |
| `HOUSING_INSPECT_MODE_DECOR_HOVERED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingInspectMode](../api/C_HousingInspectMode.md#housing_inspect_mode_decor_hovered_changed) |
| `HOUSING_INSPECT_MODE_STATE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingInspectMode](../api/C_HousingInspectMode.md#housing_inspect_mode_state_updated) |
| `HOUSING_LAYOUT_DOOR_SELECTED` | ✓ | ✓ | ✓ | ✓ | ✓ | roomGUID: WOWGUID, componentID: number | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_door_selected) |
| `HOUSING_LAYOUT_DOOR_SELECTION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelection: bool | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_door_selection_changed) |
| `HOUSING_LAYOUT_DRAG_TARGET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | isDraggingRoom: bool | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_drag_target_changed) |
| `HOUSING_LAYOUT_FLOORPLAN_SELECTION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelection: bool, roomID: number, blueprintShareCode: cstring? | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_floorplan_selection_changed) |
| `HOUSING_LAYOUT_NUM_FLOORS_CHANGED` | · | · | ✓ | ✓ | ✓ | prevNumFloors: number, numFloors: number | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_num_floors_changed) |
| `HOUSING_LAYOUT_OCCUPIED_FLOOR_RANGE_CHANGED` | ✓ | ✓ | · | · | · | lowestFloor: number, highestFloor: number | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_occupied_floor_range_changed) |
| `HOUSING_LAYOUT_PIN_FRAMES_RELEASED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_pin_frames_released) |
| `HOUSING_LAYOUT_PIN_FRAME_ADDED` | ✓ | ✓ | ✓ | ✓ | ✓ | pinFrame: HousingLayoutPinFrame | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_pin_frame_added) |
| `HOUSING_LAYOUT_PIN_FRAME_RELEASED` | ✓ | ✓ | ✓ | ✓ | ✓ | pinFrame: HousingLayoutPinFrame | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_pin_frame_released) |
| `HOUSING_LAYOUT_ROOM_COMPONENT_THEME_SET_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | roomGUID: WOWGUID, componentID: number, newThemeSet: number, result: HousingResult | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_component_theme_set_changed) |
| `HOUSING_LAYOUT_ROOM_MOVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_moved) |
| `HOUSING_LAYOUT_ROOM_MOVE_INVALID` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_move_invalid) |
| `HOUSING_LAYOUT_ROOM_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | playAddedSound: bool | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_received) |
| `HOUSING_LAYOUT_ROOM_REMOVED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_removed) |
| `HOUSING_LAYOUT_ROOM_RETURNED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_returned) |
| `HOUSING_LAYOUT_ROOM_SELECTION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | hasSelection: bool | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_selection_changed) |
| `HOUSING_LAYOUT_ROOM_SNAPPED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_room_snapped) |
| `HOUSING_LAYOUT_VIEWED_FLOOR_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | floor: number | [C_HousingLayout](../api/C_HousingLayout.md#housing_layout_viewed_floor_changed) |
| `HOUSING_MARKET_AVAILABILITY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#housing_market_availability_updated) |
| `HOUSING_NEW_DECOR_PLACE_COMPLETE` | ✓ | ✓ | · | · | · | decorGUID: WOWGUID | [C_HousingDecor](../api/C_HousingDecor.md#housing_new_decor_place_complete) |
| `HOUSING_NUM_DECOR_PLACED_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingDecor](../api/C_HousingDecor.md#housing_num_decor_placed_changed) |
| `HOUSING_REFUND_LIST_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_refund_list_updated) |
| `HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ | roomGUID: WOWGUID, componentID: number | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_room_component_customization_changed) |
| `HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED` | ✓ | ✓ | ✓ | ✓ | ✓ | roomGUID: WOWGUID, componentID: number, housingResult: HousingResult | [C_HousingCustomizeMode](../api/C_HousingCustomizeMode.md#housing_room_component_customization_change_failed) |
| `HOUSING_SERVICES_AVAILABILITY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Housing](../api/C_Housing.md#housing_services_availability_updated) |
| `HOUSING_SET_EXTERIOR_HOUSE_SIZE_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_HouseExterior](../api/C_HouseExterior.md#housing_set_exterior_house_size_response) |
| `HOUSING_SET_EXTERIOR_HOUSE_TYPE_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_HouseExterior](../api/C_HouseExterior.md#housing_set_exterior_house_type_response) |
| `HOUSING_SET_FIXTURE_RESPONSE` | ✓ | ✓ | ✓ | ✓ | ✓ | result: HousingResult | [C_HouseExterior](../api/C_HouseExterior.md#housing_set_fixture_response) |
| `HOUSING_STORAGE_ENTRY_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ | entryVariantID: HousingCatalogEntryVariantID | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_storage_entry_updated) |
| `HOUSING_STORAGE_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingCatalog](../api/C_HousingCatalog.md#housing_storage_updated) |
