# Events: O

[All letters](INDEX.md)

| Event | Forever | Retail | Era | TBC | MoP | Payload | Docs |
|---|---|---|---|---|---|---|---|
| `OBJECT_ENTERED_AOI` | ✓ | ✓ | ✓ | ✓ | ✓ | guid: WOWGUID | [Unit](../api/Unit.md#object_entered_aoi) |
| `OBJECT_LEFT_AOI` | ✓ | ✓ | ✓ | ✓ | ✓ | guid: WOWGUID | [Unit](../api/Unit.md#object_left_aoi) |
| `OBLITERUM_FORGE_PENDING_ITEM_CHANGED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_TradeSkillUI](../api/C_TradeSkillUI.md#obliterum_forge_pending_item_changed) |
| `OPEN_CHARTER_CONFIRMATION_UI` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodName: string, locationName: string | [C_Housing](../api/C_Housing.md#open_charter_confirmation_ui) |
| `OPEN_CREATE_CHARTER_NEIGHBORHOOD_UI` | ✓ | ✓ | ✓ | ✓ | ✓ | locationName: cstring | [C_Housing](../api/C_Housing.md#open_create_charter_neighborhood_ui) |
| `OPEN_CREATE_GUILD_NEIGHBORHOOD_UI` | ✓ | ✓ | ✓ | ✓ | ✓ | locationName: cstring | [C_Housing](../api/C_Housing.md#open_create_guild_neighborhood_ui) |
| `OPEN_MASTER_LOOT_LIST` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_Loot](../api/C_Loot.md#open_master_loot_list) |
| `OPEN_NEIGHBORHOOD_CHARTER` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodInfo: NeighborhoodInfo, signatures: string[], requiredSignatures: number | [C_Housing](../api/C_Housing.md#open_neighborhood_charter) |
| `OPEN_NEIGHBORHOOD_CHARTER_SIGNATURE_REQUEST` | ✓ | ✓ | ✓ | ✓ | ✓ | neighborhoodInfo: NeighborhoodInfo | [C_Housing](../api/C_Housing.md#open_neighborhood_charter_signature_request) |
| `OPEN_PLOT_CORNERSTONE` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_HousingNeighborhood](../api/C_HousingNeighborhood.md#open_plot_cornerstone) |
| `OPEN_RECIPE_RESPONSE` | ✓ | ✓ | · | · | · | recipeID: number, skillLineID: number, expansionSkillLineID: number | [C_TradeSkillUI](../api/C_TradeSkillUI.md#open_recipe_response) |
| `OPEN_SPLASH_SCREEN` | ✓ | ✓ | · | · | · | info: SplashScreenInfo? | [C_SplashScreen](../api/C_SplashScreen.md#open_splash_screen) |
| `OPEN_TABARD_FRAME` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_GuildInfo](../api/C_GuildInfo.md#open_tabard_frame) |
| `OWNED_AUCTIONS_UPDATED` | ✓ | ✓ | ✓ | ✓ | ✓ |  | [C_AuctionHouse](../api/C_AuctionHouse.md#owned_auctions_updated) |
| `OWNED_AUCTION_BIDDER_INFO_RECEIVED` | ✓ | ✓ | ✓ | ✓ | ✓ | auctionID: number, bidderName: cstring | [C_AuctionHouse](../api/C_AuctionHouse.md#owned_auction_bidder_info_received) |
