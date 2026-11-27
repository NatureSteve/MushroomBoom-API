# Wowpedia notes: C

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## C_BlackMarket.Close

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Closes the Black Market window.

```lua
C_BlackMarket.Close()
```

**Details**

- While the black market UI is considered open, the server may notify the client about black market auction updates.
- This function is called by FrameXML when the player manually closes the Black Market window.

**Triggers events**

- `BLACK_MARKET_CLOSE`

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.GetHotItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a Black Market auction.
You can use `GetHotItem` to retrieve information about a "Hot Item!" auction picked by the server, `GetItemInfoByIndex` to iterate through all auctions, and `GetItemInfoByID` to retrieve information about specific auctions. These three functions have identical return values.

```lua
= C_BlackMarket.GetHotItem()
= C_BlackMarket.GetItemInfoByID(marketID)
= C_BlackMarket.GetItemInfoByIndex(index)
```

**Returns**

- **name**: `string` - item name; nil if no such auction exists.
- **texture**: `string` - icon texture path.
- **quantity**: `number` - amount of the item included in the auction.
- **itemType**: `string` - item type, e.g. "Quest", "Mail", or "Companion Pet"
- **level**: `number` - item level requirement.
- **levelType**: `string` - e.g. "REQ_LEVEL_ABBR"
- **sellerName**: `string` - localized name of the NPC "selling" the item.
- **minBid**: `number` - minimum amount of copper you can bid for this item.
- **minIncrement**: `number` - minimum amount of copper you must increase the current bid by.
- **currBid**: `number` - the maximum current bid in copper.
- **youHaveHighBid**: `boolean` - true if your bid on this item is currently the highest bid, false otherwise.
- **numBids**: `number` - number of bids made on this item.
- **timeLeft**: `number` - token indicating remaining auction duration, 0 for completed auctions, larger values indicate larger remaining durations. For a localized text version, use `_G["AUCTION_TIME_LEFT" .. timeLeft]`.
- **link**: `string` - Chat link of the item being auctioned.
- **marketID**: `number` - Black Market auction ID of this auction.

**Details**

- These functions will only return information when the black market UI is open (according to the server, i.e. `BLACK_MARKET_OPEN` has fired, and `BLACK_MARKET_CLOSE` has not fired since).
- You may refresh available information by calling `C_BlackMarket.RequestItems`; `BLACK_MARKET_ITEM_UPDATE` fires to indicate that the return values of these functions may have changed.

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.GetItemInfoByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a Black Market auction.
You can use `GetHotItem` to retrieve information about a "Hot Item!" auction picked by the server, `GetItemInfoByIndex` to iterate through all auctions, and `GetItemInfoByID` to retrieve information about specific auctions. These three functions have identical return values.

```lua
= C_BlackMarket.GetHotItem()
= C_BlackMarket.GetItemInfoByID(marketID)
= C_BlackMarket.GetItemInfoByIndex(index)
```

**Returns**

- **name**: `string` - item name; nil if no such auction exists.
- **texture**: `string` - icon texture path.
- **quantity**: `number` - amount of the item included in the auction.
- **itemType**: `string` - item type, e.g. "Quest", "Mail", or "Companion Pet"
- **level**: `number` - item level requirement.
- **levelType**: `string` - e.g. "REQ_LEVEL_ABBR"
- **sellerName**: `string` - localized name of the NPC "selling" the item.
- **minBid**: `number` - minimum amount of copper you can bid for this item.
- **minIncrement**: `number` - minimum amount of copper you must increase the current bid by.
- **currBid**: `number` - the maximum current bid in copper.
- **youHaveHighBid**: `boolean` - true if your bid on this item is currently the highest bid, false otherwise.
- **numBids**: `number` - number of bids made on this item.
- **timeLeft**: `number` - token indicating remaining auction duration, 0 for completed auctions, larger values indicate larger remaining durations. For a localized text version, use `_G["AUCTION_TIME_LEFT" .. timeLeft]`.
- **link**: `string` - Chat link of the item being auctioned.
- **marketID**: `number` - Black Market auction ID of this auction.

**Details**

- These functions will only return information when the black market UI is open (according to the server, i.e. `BLACK_MARKET_OPEN` has fired, and `BLACK_MARKET_CLOSE` has not fired since).
- You may refresh available information by calling `C_BlackMarket.RequestItems`; `BLACK_MARKET_ITEM_UPDATE` fires to indicate that the return values of these functions may have changed.

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.GetItemInfoByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a Black Market auction.
You can use `GetHotItem` to retrieve information about a "Hot Item!" auction picked by the server, `GetItemInfoByIndex` to iterate through all auctions, and `GetItemInfoByID` to retrieve information about specific auctions. These three functions have identical return values.

```lua
= C_BlackMarket.GetHotItem()
= C_BlackMarket.GetItemInfoByID(marketID)
= C_BlackMarket.GetItemInfoByIndex(index)
```

**Returns**

- **name**: `string` - item name; nil if no such auction exists.
- **texture**: `string` - icon texture path.
- **quantity**: `number` - amount of the item included in the auction.
- **itemType**: `string` - item type, e.g. "Quest", "Mail", or "Companion Pet"
- **level**: `number` - item level requirement.
- **levelType**: `string` - e.g. "REQ_LEVEL_ABBR"
- **sellerName**: `string` - localized name of the NPC "selling" the item.
- **minBid**: `number` - minimum amount of copper you can bid for this item.
- **minIncrement**: `number` - minimum amount of copper you must increase the current bid by.
- **currBid**: `number` - the maximum current bid in copper.
- **youHaveHighBid**: `boolean` - true if your bid on this item is currently the highest bid, false otherwise.
- **numBids**: `number` - number of bids made on this item.
- **timeLeft**: `number` - token indicating remaining auction duration, 0 for completed auctions, larger values indicate larger remaining durations. For a localized text version, use `_G["AUCTION_TIME_LEFT" .. timeLeft]`.
- **link**: `string` - Chat link of the item being auctioned.
- **marketID**: `number` - Black Market auction ID of this auction.

**Details**

- These functions will only return information when the black market UI is open (according to the server, i.e. `BLACK_MARKET_OPEN` has fired, and `BLACK_MARKET_CLOSE` has not fired since).
- You may refresh available information by calling `C_BlackMarket.RequestItems`; `BLACK_MARKET_ITEM_UPDATE` fires to indicate that the return values of these functions may have changed.

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.GetNumItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of auctions on the Black Market Auction House.

```lua
numItems = C_BlackMarket.GetNumItems()
```

**Returns**

- **numItems**: `number` - number of auctions on the black market.

**Details**

- Note that the black market API sometimes exposes information about recently-completed auctions, so some of those items may already be sold.

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.IsViewOnly

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the black market is only viewable and bids are disabled.

```lua
viewOnly = C_BlackMarket.IsViewOnly()
```

**Returns**

- **viewOnly**: `boolean`

**Patch changes**

Patch 6.2.0: Added.

## C_BlackMarket.ItemPlaceBid

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Places a bid on a black market auction.

```lua
C_BlackMarket.ItemPlaceBid(marketID, bid)
```

**Arguments**

- **marketID**: `number` - black market auction ID (**not** line index!) to bid on.
- **bid**: `number` - bid amount, in copper.

**Patch changes**

Patch 5.0.4: Added.

## C_BlackMarket.RequestItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Requests updated black market auction information from the server.

```lua
C_BlackMarket.RequestItems()
```

**Details**

- The black market UI must be open according to the server (i.e. `BLACK_MARKET_OPEN` has fired, and `BLACK_MARKET_CLOSE` has not fired since) in order for this function to have any effect.

**Triggers events**

- `BLACK_MARKET_ITEM_UPDATE`

**Patch changes**

Patch 5.0.4: Added.

## C_FunctionContainers.CreateCallback

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-10-29

Creates a function container that invokes a cancellable callback function.

```lua
container = C_FunctionContainers.CreateCallback(func)
```

**Arguments**

- **func**: `function` - A Lua function to be called.

**Returns**

- **container**: FunctionContainer - A container object bound to the supplied function.

**Details**

- The supplied callback must be a Lua function. The API will reject C functions and any non-function values.

**Patch changes**

- Patch 10.0.0: Added.

## C_Garrison.GetAvailableMissions

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Get a list of available follower missions.

```lua
table = C_Garrison.GetAvailableMissions(garrFollowerTypeID)
```

**Arguments**

- **garrFollowerTypeID**: Number: 1 (Garrison), 2 (Shipyard), 4 (Legion), 22 (Battle for Azeroth), 123 (Shadowlands). Can also use Enum.GarrisonFollowerType.

**Returns**

A table containing a list of available missions.

## C_Garrison.GetBasicMissionInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns a table containing information on the requested mission.

```lua
table = C_Garrison.GetBasicMissionInfo(missionID)
```

**Arguments**

- **missionID**: `number`

**Returns**

A table containing information on the requested mission:
Example answer here:
C_Garrison.GetBasicMissionInfo(165)

 {
  description="Energy-siphoning water spirits are giving our spellcasters fits. Time to bring in reinforcements.",
  cost=10,
  duration="2 hr",
  durationSeconds=7200,
  level=98,
  type="Combat",
  locPrefix="GarrMissionLocation-Nagrand",
  rewards={
    [527]={
      title="Bonus Follower XP",
      followerXP=900,
      tooltip="+900 XP",
      icon="Interface\\Icons\\XPBonus_Icon",
      name="+900 XP"
    }
  },
  numRewards=1,
  numFollowers=1,
  state=-2,
  iLevel=0,
  name="Surge Protection",
  followers={
  },
  location="Nagrand",
  isRare=false,
  typeAtlas="GarrMission_MissionIcon-Combat",
  missionID=165
 }

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetBuildingInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns a table containing all buiildings for a garrison. Each element contains buildingID,plotID,texPrefix,uiTab

```lua
id, name, texPrefix, icon, description, rank, currencyID, currencyQty, goldQty, buildTime, needsPlan, isPrebuilt, possSpecs, upgrades, canUpgrade, isMaxLevel, hasFollowerSlot = C_Garrison.GetBuildingInfo(BuildingID)
```

**Arguments**

- **BuildingID**: `number` - Building ID

**Returns**

id, name, texPrefix, icon, description, rank, currencyID, currencyQty, goldQty, buildTime, needsPlan, isPrebuilt, possSpecs, upgrades, canUpgrade, isMaxLevel, hasFollowerSlot 

Guess them for now

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetFollowerAbilities

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Get the follower abilities for a given ID.

```lua
abilities = C_Garrison.GetFollowerAbilities(followerID)
```

**Arguments**

- **followerID**: `number` : GarrFollowerID

**Returns**

- **abilities**: `table` - A table containing information about abilities of a single follower.

**Details**

```lua
-- Example answer for Dagg (followerID: 32) here:
-- C_Garrison.GetFollowerAbilities(32)
{
  {
    description="Used by a rogue to neutralize a dangerous enemy (or just to annoy you).",
    counters={
      [9]={
        icon="Interface\\ICONS\\Achievement_Boss_TwinOrcBrutes.blp",
        description="An enemy with powerful allies that should be neutralized.",
        name="Deadly Minions"
      }
    },
    id=104,
    name="Sap",
    icon="Interface\\ICONS\\ABILITY_SAP.BLP",
    isTrait=false
  }
}
```

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetFollowerAbilityAtIndex

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns a table containing information about a single follower ability.

```lua
table = C_Garrison.GetFollowerAbilityAtIndex(followerID, index)
```

**Arguments**

- **followerID**: `string` : FollowerGUID
- **index**: `number` - Usually between 1 and 4

**Returns**

- **table - a table containing information about the followers ability**

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetFollowerInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns information about a follower.

```lua
info = C_Garrison.GetFollowerInfo(followerID)
= C_Garrison.GetFollowerInfo(garrFollowerID)
```

**Arguments**

- **followerID**: `string` - a GUID e.g. `"0x0000000004CBDB61"`. Only works for the followers belonging to a character while on that character.
- **garrFollowerID**: `number` - an ID e.g. `856`

**Returns**

- **info**: `GarrFollowerInfo` - Certain information is only returned when using a GUID from an existing follower.

**Details**

quirk: If an ID is passed instead of a GUID, then `followerID` will be that ID instead, and `garrFollowerID` will be `nil`.

```lua
local a = C_Garrison.GetFollowers()[1]
print(a.followerID, a.garrFollowerID)           -- "0x0000000004CBDB61", 856

local byGUID = C_Garrison.GetFollowerInfo(a.followerID)
local byID = C_Garrison.GetFollowerInfo(a.garrFollowerID)
print(byGUID.followerID, byGUID.garrFollowerID) -- "0x0000000004CBDB61", 856
print(byID.followerID, byID.garrFollowerID)     -- 856, nil
```

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetFollowerItems

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Return information about a follower weapon and armor.

```lua
weaponItemID, weaponItemLevel, armorItemID, armorItemLevel = C_Garrison.GetFollowerItems(followerID)
```

**Arguments**

- **followerID**: `string` : FollowerGUID

**Returns**

- **weaponItemID**: `number` - ItemID for displayed item texture
- **weaponItemLevel**: `number` - Current weapon item level
- **armorItemID**: `number` - ItemID for displayed item texture
- **armorItemLevel**: `number` - Current armor item level

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.GetFollowers

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns a list of garrison tech followers.

```lua
info = C_Garrison.GetFollowers([followerType])
```

**Arguments**

- **followerType**: `Enum.GarrisonFollowerType?`

**Returns**

- **info**: `GarrFollowerInfo[]`

**Details**

- This does not return a complete list of all possible followers, it will be whatever is displayed for the character in the Garrison UI.

**Patch changes**

Patch 7.0.3: Supports Legion Troops/Champions.
Patch 6.2.0: Supports the Shipyard.
Patch 6.0.2: Added.

## C_Garrison.GetGarrisonInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns information for your character's garrison.

```lua
garrisonLevel, mapTexture, townHallX, townHallY = C_Garrison.GetGarrisonInfo(garrisonType)
```

**Arguments**

- **garrisonType**: Enum.GarrisonType

**Returns**

- **garrisonLevel**: `number?`
- **mapTexture**: `string?`
- **townHallX**: `number?`
- **townHallY**: `number?`

**Patch changes**

Patch 7.0.3: garrisonType is now required, additional returns added.
Patch 6.0.2: Added.

## C_Garrison.GetInProgressMissions

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Get a list of active follower missions.

```lua
table = C_Garrison.GetInProgressMissions(garrFollowerTypeID)
```

**Arguments**

- **garrFollowerTypeID**: Number: 1 (Garrison), 2 (Shipyard), 4 (Legion), 22 (Battle for Azeroth), 123 (Shadowlands). Can also use Enum.GarrisonFollowerType.

**Returns**

A table containing a list of active missions.

## C_Garrison.GetLandingPageShipmentInfoByContainerID

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns information on Garrison/Class Hall/other shipment in progress.

```lua
name, texture, shipmentCapacity, shipmentsReady, shipmentsTotal, creationTime, duration, timeleftString, itemName, itemTexture, unk1, itemID, followerID = C_Garrison.GetLandingPageShipmentInfoByContainerID(containerID)
```

**Arguments**

- **containerID**: `number` - Container ID as returned from C_Garrison.GetFollowerShipments or C_Garrison.GetLooseShipments.

**Returns**

- **name**: `string` - shipment name
- **texture**: `number` - shipment texture
- **shipmentCapacity**: `number`
- **shipmentsReady**: `number`
- **shipmentsTotal**: `number`
- **creationTime**: `number`
- **duration**: `number`
- **timeleftString**: `string`
- **itemName**: `string` - name of item produced by this shipment
- **itemTexture**: `number` : FileID
- **unk1**: `number`
- **itemID**: `number` - ID of item produced by this shipment
- **followerID**: `number`

**Patch changes**

Patch 7.0.3: Added.

## C_Garrison.GetLooseShipments

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Returns table with information on Garrison/Class Hall/other shipment in progress. Data can be extracted from table using C_Garrison.GetLandingPageShipmentInfoByContainerID.

```lua
looseShipments = C_Garrison.GetLooseShipments(garrisonType)
```

**Arguments**

- **garrisonType**: `number` - Type of the garrison/shipment page. Use LE_GARRISON_TYPE_6_0 - for Draenor Garrison shipments (follower armor, Garrison resosurces etc), and LE_GARRISON_TYPE_7_0 for Legion Class Hall shipments.

**Returns**

- **looseShipments**: `table` - list of shipments

## C_Garrison.GetOwnedBuildingInfoAbbrev

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns basic information on garrison buildings.

```lua
id, name, textureKit, icon, rank, isBuilding, timeStart, buildTime, canActivate, canUpgrade, isPrebuilt = C_Garrison.GetOwnedBuildingInfoAbbrev(plotID)
```

**Arguments**

- **plotID**: `number`

**Returns**

- **1. id**: `number`
- **2. name**: `string`
- **3. textureKit**: `string`
- **4. icon**: `number` : FileID
- **5. rank**: `number` - Rank of the building in this plot, between 1 and 3
- **6. isBuilding**: `boolean` - Returns true when the building in this plot is still in progress.
- **7. timeStart**: `number` - Timestamp when the building was placed.
- **8. buildTime**: `number` - Total duration (in seconds) until the building is completed and can be activated.
- **9. canActivate**: `boolean` - Returns true when the build has been completed but the building has not yet been activated.
- **10. canUpgrade**: `boolean` - Returns true when the building has available upgrades. false when already on max level or or plans not known.
- **11. isPrebuilt**: `boolean`

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.HasShipyard

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-05-19

Returns true if you have a shipyard.

```lua
bool = C_Garrison.HasShipyard()
```

**Returns**

- **bool**
true - Has shipyard
false - Has no shipyard

## C_Garrison.IsUsingPartyGarrison

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-05-19

Returns whether your are viewing your party leader's Garrison.

```lua
view = C_Garrison.IsUsingPartyGarrison()
```

**Returns**

- **view**
true - Currently viewing your party leader's Garrison
false - Currently viewing your own Garrison.

## C_Garrison.MarkMissionComplete

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Acknowledges mission completion.

```lua
C_Garrison.MarkMissionComplete(missionID)
```

**Arguments**

- **missionID**: `number`

**Details**

- Normally follows `GARRISON_MISSION_FINISHED` and preceeds `GARRISON_MISSION_COMPLETE_RESPONSE`

**Patch changes**

Patch 6.0.2: Added.

## C_Garrison.MissionBonusRoll

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Receives mission loot.

```lua
C_Garrison.MissionBonusRoll(missionID)
```

**Arguments**

- **missionID**: `number`

**Details**

- Used after `C_Garrison.MarkMissionComplete()` and `GARRISON_MISSION_COMPLETE_RESPONSE`.
- Fires `GARRISON_MISSION_BONUS_ROLL_COMPLETE`.

## C_Garrison.SetUsingPartyGarrison

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Switches between viewing your party leader's Garrison or your own.

```lua
C_Garrison.SetUsingPartyGarrison(enabled)
```

**Arguments**

- **enabled**: `boolean` - View your party leader's Garrison if true, false to view your own.

## C_Garrison.StartMission

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Starts a mission.

```lua
C_Garrison.StartMission(missionID)
```

**Arguments**

- **missionID**: `number`

**Patch changes**

Patch 6.0.2: Added.

## C_Heirloom.CanHeirloomUpgradeFromPending

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns true if an heirloom can be upgraded by using an upgrade item

```lua
boolean = C_Heirloom.CanHeirloomUpgradeFromPending(itemID)
```

**Arguments**

- **itemID**: `number` - a heirloom itemID

**Returns**

boolean

## C_Heirloom.GetHeirloomInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns information about a heirloom by itemID

```lua
name, itemEquipLoc, isPvP, itemTexture, upgradeLevel, source, searchFiltered, effectiveLevel, minLevel, maxLevel = C_Heirloom.GetHeirloomInfo(itemID)
```

**Arguments**

- **itemID**: `number` - a heirloom itemID

**Returns**

- **name**: `string` - false if not a heirloom item
- **itemEquipLoc**: `string`
- **isPvP**: `boolean`
- **itemTexture**: `string`
- **upgradeLevel**: `number`
- **source**: `number` - heirloom source index
- **searchFiltered**: `boolean`
- **effectiveLevel**: `number`
- **minLevel**: `number`
- **maxLevel**: `number`

## C_Heirloom.GetHeirloomItemIDs

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-24

Returns the heirloom item IDs for all classes.

```lua
itemIDs = C_Heirloom.GetHeirloomItemIDs()
```

**Returns**

- **itemIDs**: `number[]`

## C_LFGList.ApplyToGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
C_LFGList.ApplyToGroup(resultID [, tankOK, healerOK, damageOK])
```

**Arguments**

- **resultID**: `number`
- **tankOK**: `boolean?`
- **healerOK**: `boolean?`
- **damageOK**: `boolean?`

**Patch changes**

Patch 7.2.0: Hardware event protected [https://us.battle.net/forums/en/wow/topic/20754326419].

## C_LFGList.ClearSearchResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
C_LFGList.ClearSearchResults()
```

**Patch changes**

Patch 7.2.0: Hardware event protected [https://us.battle.net/forums/en/wow/topic/20754326419].

## C_LFGList.GetActivityInfoExpensive

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the zone associated with an activity.

```lua
currentArea = C_LFGList.GetActivityInfoExpensive(activityID)
```

**Arguments**

- **activityID**: `number` - The activityID for which information are requested, as returned by C_LFGList.GetAvailableActivities().

**Returns**

- **currentArea**: `boolean` - True if you are in the zone of the activity, false otherwise.

## C_LFGList.GetApplicantMemberInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an applicant.

```lua
name, class, localizedClass, level, itemLevel, honorLevel, tank, healer, damage, assignedRole, relationship, dungeonScore, pvpItemLevel = C_LFGList.GetApplicantMemberInfo(applicantID, memberIndex)
```

**Arguments**

- **applicantID**: `number` - ascending number of applicants since creation of the activity returned by `C_LFGList.GetApplicants()`
- **memberIndex**: `number` - iteration of `C_LFGList.GetApplicants()` argument #4 (numMembers)

**Returns**

- **1. name**: `string` - Character name and realm
- **2. class**: `string` - english class name (uppercase)
- **3. localizedClass**: `string` - localized class name
- **4. level**: `number`
- **5. itemLevel**: `number`
- **6. honorLevel**: `number`
- **7. tank**: `boolean` - true if applicant offer tank role
- **8. healer**: `boolean` - true if applicant offer healer role
- **9. damage**: `boolean` - true if applicant offer damage role
- **10. assignedRole**: `string` - english role name (uppercase)
- **11. relationship**: `boolean?` - true if a friend otherwise nil
- **12. dungeonScore**: `number`
- **13. pvpItemLevel**: `number`

**Patch changes**

Patch 9.1.5: Added `pvpItemLevel`
Patch 9.1.0: Added `dungeonScore`
Patch 7.0.3: Added `honorLevel`
Patch 6.0.2: Added.

## C_LFGList.GetApplicantMemberStats

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the Proving Grounds stats of an applicant.

```lua
stats = C_LFGList.GetApplicantMemberStats(applicantID, memberIndex)
```

**Arguments**

- **applicantID**: `number` - ascending number of applicants since creation of the activity returned by C_LFGList.GetApplicants()
- **memberIndex**: `number` - iteration of C_LFGList.GetApplicants() argument #4 (numMembers)

**Returns**

- **stats**: `table`

**Details**

- Currently used to check proving ground stats of an applicant group member

| Entry | PG Tank |
|---|---|
| stats[23690]>0 | Gold |
| stats[23687]>0 | Silver |
| stats[23684]>0 | Bronze |

| Entry | PG Healer |
|---|---|
| stats[23691]>0 | Gold |
| stats[23688]>0 | Silver |
| stats[23685]>0 | Bronze |

| Entry | PG Damage |
|---|---|
| stats[23689]>0 | Gold |
| stats[23686]>0 | Silver |
| stats[23683]>0 | Bronze |

## C_LFGList.GetApplicants

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the list of applicants to your group.

```lua
applicants = C_LFGList.GetApplicants()
```

**Returns**

- **applicants**: `table` - a simple table with applicantIDs (numbers)

## C_LFGList.GetAvailableActivities

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns a list of available LFG activities.

```lua
activities = C_LFGList.GetAvailableActivities([categoryID [, groupID [, filter]]])
```

**Arguments**

- **categoryID**: `number?` - Use to only get activityIDs associated with a specific category. Use C_LFGList.GetAvailableCategories() to get a list of all available categoryIDs. If omitted the function returns activities of all categories.
- **groupID**: `number?` - Use to only get activityIDs associated with a specific group. See C_LFGList.GetActivityGroupInfo for more information. If omitted the function returns activities of all groups.
- **filter**: `number?` - Bit mask to filter the results. See C_LFGList.GetActivityInfo for more information.

**Returns**

- **activities**: `table` - A table containing the requested activityIDs (not in order).

## C_LFGList.GetAvailableCategories

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns a list of available LFG categories.

```lua
categories = C_LFGList.GetAvailableCategories([filter])
```

**Arguments**

- **filter**: `number?` - Bit mask to filter the results. If omitted the function returns all categories. See C_LFGList.GetActivityInfo for more information.

**Returns**

- **categories**: `table` - A table containing the requested categoryIDs (not in order).

## C_LFGList.InviteApplicant

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Invites a queued applicant to your group.

```lua
C_LFGList.InviteApplicant(applicantID)
```

**Arguments**

- **applicantID**: `number`

**Patch changes**

Patch 6.0.2: Added.

## C_LFGList.RemoveListing

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
C_LFGList.RemoveListing()
```

**Patch changes**

Patch 7.2.0: Hardware event protected [https://us.battle.net/forums/en/wow/topic/20754326419].

## C_LFGList.RequestAvailableActivities

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Signals the server to request that it send the client information about available activities.

```lua
C_LFGList.RequestAvailableActivities()
```

**Details**

- This is a prerequisite for at least some of the C_LFGList.GetAvailable* functions to return meaningful data.

**Triggers events**

- `LFG_LIST_AVAILABILITY_UPDATE`, when this information is available to the client

**Patch changes**

Patch 6.0.2: Added.

## C_LootHistory.GetItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns item details for a loot event

```lua
rollID, itemLink, numPlayers, isDone, winnerIdx, isMasterLoot = C_LootHistory.GetItem(itemIdx)
```

**Arguments**

- **idemIdx**: `number` - Loot history ID

**Returns**

- **rollID**: `number`
- **itemLink**: `string`
- **numPlayers**: `number` - Total players eligible for item
- **isDone**: `boolean`
- **winnerIdx**: `number` - See `C_LootHistory.GetPlayerInfo`
- **isMasterLoot**: `boolean`

## C_LootHistory.GetPlayerInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns player details for a loot event

```lua
name, class, rollType, roll, isWinner, isMe = C_LootHistory.GetPlayerInfo(itemIdx, playerIdx)
```

**Arguments**

- **idemIdx**: `number` - See `C_LootHistory.GetItem`

**Returns**

- **name**: `string`
- **class**: `string`
- **rollType**: `number` - (0:pass, 1:need, 2:greed, 3:disenchant)
- **roll**: `number`
- **isWinner**: `boolean`
- **isMe**: `boolean`

## C_PetBattles.AcceptPVPDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Accepts a pending PvP duel invitation.

```lua
C_PetBattles.AcceptPVPDuel()
```

**Details**

Called in the StaticPopup `PET_BATTLE_PVP_DUEL_REQUESTED`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.AcceptQueuedPVPMatch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Accepts a pending PvP match from the queue.

```lua
C_PetBattles.AcceptQueuedPVPMatch()
```

**Details**

Called by the button `PetBattleQueueReadyFrame.AcceptButton:Click()`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.CanAcceptQueuedPVPMatch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player can currently accept the queued PvP pet battle match.

```lua
canAccept = C_PetBattles.CanAcceptQueuedPVPMatch()
```

**Returns**

- **canAccept**: `boolean` - true if the player can currently accept the queued PvP pet battle match invitation, false otherwise.

**Details**

- Combat (and potentially other conditions) prevent the player from accepting a queued PvP pet battle.
- This function can return `true` even if the player does not have an active invitation to a PvP pet battle.

**Patch changes**

Patch 5.3.0: Added.

## C_PetBattles.CanActivePetSwapOut

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not the active pet can be swapped out in the pet battle.

```lua
usable = C_PetBattles.CanActivePetSwapOut()
```

**Returns**

- **usable**: `boolean` - True if active pet can swap out, false otherwise

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.CancelPVPDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Declines a pending PvP pet battle duel invitation.

```lua
C_PetBattles.CancelPVPDuel()
```

**Details**

Called in the StaticPopup `PET_BATTLE_PVP_DUEL_REQUESTED`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.CanPetSwapIn

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not the pet can swap in to the active position.

```lua
usable = C_PetBattles.CanPetSwapIn(petIndex)
```

**Arguments**

- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **usable**: `boolean` - True if the pet is able to swap in, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.ChangePet

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Changes the active pet out for a different pet in a pet battle.

```lua
C_PetBattles.ChangePet(petIndex)
```

**Arguments**

- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.DeclineQueuedPVPMatch

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Declines a pending PvP match from the queue.

```lua
C_PetBattles.DeclineQueuedPVPMatch()
```

**Details**

Called by the button `PetBattleQueueReadyFrame.DeclineButton:Click()`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.ForfeitGame

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Forfeits the current Pet Battle immediately.

```lua
C_PetBattles.ForfeitGame()
```

**Triggers events**

- `PET_BATTLE_FINAL_ROUND`, immediately after entered
- `PET_BATTLE_OVER`, immediately after entered

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityEffectInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the effect info for a pet's ability.

```lua
value = C_PetBattles.GetAbilityEffectInfo(abilityID, turnIndex, effectIndex, effectName)
```

**Arguments**

- **abilityID**: `number` - The ID of this ability.
- **turnIndex**: `number` - The turn in question for this ability. This can be obtained from `C_PetBattles.GetAbilityProcTurnIndex`.
- **effectIndex**: `number` - The effect in question for this ability. This can be obtained from the unparsed description for this ability with extensive string manipulation, but currently no ability has more than 7 effects, so loops work too.
- **effectName**: `string` - One of the effect names from `C_PetBattles.GetAllEffectNames`.

**Returns**

- **value**: `number` - The information you requested for a specific element of a certain effect of a certain ability at a specific turn.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns ability information for an ability in a slot on a pet that you own.

```lua
id, name, icon, maxCooldown, unparsedDescription, numTurns, petType, noStrongWeakHints = C_PetBattles.GetAbilityInfo(petOwner, petIndex, abilityIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.
- **abilityIndex**: `number` - Accepted values are 1-3, corresponding to the ability in the slot with that number.

**Returns**

- **id**: `number` - The ID of the ability returned back.
- **name**: `string` - The name of the ability.
- **icon**: `string` - The full path to the ability's icon.
- **maxCooldown**: `number` - The normal cooldown period for the ability.
- **unparsedDescription**: `string` - The ability's description in its pure and unparsed form.
- **numTurns**: `number` - Duration of the ability. This is typically 1, but some abilities last multiple rounds.
- **petType**: `number` - Returned values are 1-10, based on the pet's type.
- **noStrongWeakHints**: `boolean` - True if the ability should not show Strong/Weak indicators, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityInfoByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns very detailed information about a specific ability.

```lua
id, name, icon, maxCooldown, unparsedDescription, numTurns, petType, noStrongWeakHints = C_PetBattles.GetAbilityInfoByID(abilityID)
```

**Arguments**

- **abilityID**: `number` - ID of the ability.

**Returns**

- **abilityID**: `number` - The ID of the ability returned back.
- **name**: `string` - The name of the ability.
- **icon**: `string` - The full path to the ability's icon.
- **maxCooldown**: `number` - The normal cooldown period for the ability.
- **unparsedDescription**: `string` - The ability's description in its pure and unparsed form.
- **numTurns**: `number` - Duration of the ability. This is typically 1, but some abilities last multiple rounds.
- **petType**: `number` - Returned values are 1-10, based on the
- **noStrongWeakHints**: `boolean` - True if the ability should not show Strong/Weak indicators, false otherwise.

**Details**

- Despite falling under the realm of C_PetBattles, this function is incredibly useful outside Pet Battles too because it provides **far** more information than its C_PetJournal counterpart - `C_PetJournal.GetPetAbilityInfo`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityProcTurnIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the turn index for a specific ability and proc type.

```lua
turnIndex = C_PetBattles.GetAbilityProcTurnIndex(abilityID, procType)
```

**Arguments**

- **abilityID**: `number` - ID of the ability.
- **procType**: `number` - Index corresponding to a proc type.

**Returns**

- **turnIndex**: `number` - Number of rounds that the ability has been in play.

**Details**

Proc types are defined in FrameXML/Constants.lua. They are currently:
 PET_BATTLE_EVENT_ON_APPLY = 0;
 PET_BATTLE_EVENT_ON_DAMAGE_TAKEN = 1
 PET_BATTLE_EVENT_ON_DAMAGE_DEALT = 2
 PET_BATTLE_EVENT_ON_HEAL_TAKEN = 3
 PET_BATTLE_EVENT_ON_HEAL_DEALT = 4
 PET_BATTLE_EVENT_ON_AURA_REMOVED = 5
 PET_BATTLE_EVENT_ON_ROUND_START = 6
 PET_BATTLE_EVENT_ON_ROUND_END = 7
 PET_BATTLE_EVENT_ON_TURN = 8
 PET_BATTLE_EVENT_ON_ABILITY = 9
 PET_BATTLE_EVENT_ON_SWAP_IN = 10
 PET_BATTLE_EVENT_ON_SWAP_OUT = 11

Since there are only 12 possible values for procType, you can usually afford to just do a loop such as `for procType = 0, 11 do` instead of finding out the actual procType.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityState

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about a pet's ability's current state in the pet battle.

```lua
isUsable, currentCooldown, currentLockdown = C_PetBattles.GetAbilityState(petOwner, petIndex, actionIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.
- **actionIndex**: `number` - Accepted values are 1-3, corresponding to the ability buttons from left to right.

**Returns**

- **isUsable**: `boolean` - if ability can be used
- **currentCooldown**: `number` - turns until ability can be used (if not usable due to cooldown)
- **currentLockdown**: `number` - turns until ability can be used (if not usable due to lockdowns, such as Nevermore)

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAbilityStateModification

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the modification state for an ability.

```lua
abilityStateMod = C_PetBattles.GetAbilityStateModification(abilityID, stateID)
```

**Arguments**

- **abilityID**: `number` - ID of the ability.
- **stateID**: `number` - ID of a state for Pet Battles.

**Returns**

- **abilityStateMod**: `number` - The ability's modification state.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetActivePet

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the index of the active pet for the specified owner in the pet battle.

```lua
petIndex = C_PetBattles.GetActivePet(petOwner)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent

**Returns**

- **petIndex**: `number` - Returned values are always 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAllEffectNames

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the name of an effect parameter for Pet Battles.

```lua
effectParamString1, effectParamString2, effectParamString3, ... = {C_PetBattles.GetAllEffectNames()}
```

**Returns**

- **effectParamString1, effectParamString2, effectParamString3, ...**: `string` - Each return is the name of a different effect parameter for Pet Battles.

**Details**

These effect names can be passed to `C_PetBattles.GetAbilityEffectInfo` in order to return information about that effect. For example, to return the damage variance of Baby Winston's Tesla Cannon:

 /dump C_PetBattles.GetAbilityEffectInfo(1625, 1, 1, "variance")
 [1]=60

This function returns an extreme amount of data and is best dealt with by putting the results directly into a table. This is how Blizzard uses it:

 local effectParamStrings = {C_PetBattles.GetAllEffectNames()}

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAllStates

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns all state IDs.

```lua
[stateID1, stateID2, stateID3, ... =] C_PetBattles.GetAllStates([stateEnv])
```

**Arguments**

- **stateEnv**: Optional Table - This table will be filled with all known state IDs, added to the table's index by state name.

**Returns**

- **stateID1, stateID2, stateID3, ...**: Optional Numbers(s) - Each return is the number of a different state value type for Pet Battles.

**Details**

You need to use either the returns or the argument. It is highly recommended to never assign this to individual returns as the results are volatile. You should either fill a table by passing the table as an argument or by capturing the function's results entirely within the table like so:
 local stateEnv = {C_PetBattles.GetAllStates()}

This function is typically used so that the developer can correlate state IDs (numbers like 125) to state names (strings like "STATE_BIGGLESWORTH_WHISKERS") and/or to use the state IDs in one of the two functions that require them as an argument.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAttackModifier

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the modifier for an attack launched by a pet against an enemy pet.

```lua
modifier = C_PetBattles.GetAttackModifier(petType, enemyPetType)
```

**Arguments**

- **petType**: `number` - Index of the pet's type. Accepted values are 1-10.
- **enemyPetType**: `number` - Index of the enemy pet's type. Accepted values are 1-10.

**Returns**

- **modifier**: `number` - The multiplier that should be applied to an attack from petType launched against enemyPetType.

The returns are currently either: 1 (default), 0.666667 (weak), or 1.5 (strong)

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetAuraInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information for an aura in a pet battle.

```lua
auraID, instanceID, turnsRemaining, isBuff = C_PetBattles.GetAuraInfo(petOwner, petIndex, auraIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent.
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.
- **auraIndex**: `number` - The number from an index of all active auras.

**Returns**

- **auraID**: `number` - The ability ID of the aura (all auras are abilities too).
- **instanceID**: `number` - A unique identifier for this aura; used for differentiation purposes only.
- **turnsRemaining**: `number` - The number of rounds left for the aura to remain active.
- **isBuff**: `boolean` - True if the aura is displayed to the user, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetBattleState

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current battle state for the pet battle.

```lua
battleState = C_PetBattles.GetBattleState()
```

**Returns**

- **battleState**: `number` - A value representing the state of the battle.

**Details**

Note that the constants for battle states are not defined in FrameXML. Here are the currently known ones:
 LE_PET_BATTLE_STATE_CREATED = 1
 LE_PET_BATTLE_STATE_WAITING_PRE_BATTLE = 2
 LE_PET_BATTLE_STATE_ROUND_IN_PROGRESS = 3
 LE_PET_BATTLE_STATE_WAITING_FOR_ROUND_PLAYBACK = 4
 LE_PET_BATTLE_STATE_WAITING_FOR_FRONT_PETS = 5
 LE_PET_BATTLE_STATE_CREATED_FAILED = 6
 LE_PET_BATTLE_STATE_FINAL_ROUND = 7
 LE_PET_BATTLE_STATE_FINISHED = 8

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetDisplayID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current displayID of a specific pet in the pet battle.

```lua
displayID = C_PetBattles.GetDisplayID(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **displayID**: `number` - Display ID of the pet (model/skin combination)

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetForfeitPenalty

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the percentage of current health your pets will lose if you forfeit the battle.

```lua
forfeitPenalty = C_PetBattles.GetForfeitPenalty()
```

**Returns**

- **forfeitPenalty**: `number` - percentage of *current* health each pet in your team will lose, e.g. 10 meaning 10% of current health.

**Details**

- As the health loss is computed based on current health, it will never kill your pets.

**Patch changes**

Patch 5.2.0: Added.

## C_PetBattles.GetHealth

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current health of a specific pet in the current pet battle.

```lua
health = C_PetBattles.GetHealth(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **health**: `number` - Current health amount of the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetLevel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the level of a specific pet in the current pet battle.

```lua
level = C_PetBattles.GetLevel(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **level**: `number` - Level of the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetMaxHealth

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the maximum health of a specific pet in the current pet battle.

```lua
maxHealth = C_PetBattles.GetMaxHealth(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **maxHealth**: `number` - Maximum health amount of the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetNumAuras

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of active auras affecting the current pet in the pet battle.

```lua
numAuras = C_PetBattles.GetNumAuras(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent.
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **numAuras**: `number` - Amount of active auras affecting the pet.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetNumPets

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of pets that the specified owner has in the pet battle.

```lua
numPets = C_PetBattles.GetNumPets(petOwner)
```

**Arguments**

- **petOwner**: `number`

**Returns**

- **numPets**: `number` - Amount of pets that the current owner has in the pet battle (always 1-3).

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetPetSpeciesID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the species ID of a specific pet in the pet battle.

```lua
speciesID = C_PetBattles.GetPetSpeciesID(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **speciesID**: `number` - Species ID of the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetPetType

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current pet type of a specific pet in the pet battle.

```lua
petType = C_PetBattles.GetPetType(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **petType**: `number` - Returned values are 1-10.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetPlayerTrapAbility

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the ability ID for the best trap available to the player in the pet battle.

```lua
trapAbilityID = C_PetBattles.GetPlayerTrapAbility()
```

**Returns**

- **trapAbilityID**: `number` - Ability ID of the best trap you have available.

**Details**

Additional and better traps unlock through achievements, and this function will give different returns as those achievements are accomplished.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetPower

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current Power of a specific pet in the pet battle.

```lua
power = C_PetBattles.GetPower(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **power**: `number` - Current amount of Power that the pet has

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetPVPMatchmakingInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns status information about the current PvP pet battle matchmaking queue.

```lua
queueState, estimatedTime, queuedTime = C_PetBattles.GetPVPMatchmakingInfo()
```

**Returns**

- **queueState**: `string` - Either "proposal", "queued", "suspended", or nil.
- **estimatedTime**: `number` - The current estimated wait time in seconds, rounded to the nearest second.
- **queuedTime**: `number` - The time that the queue started at, in the same format as `GetTime()`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetSelectedAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the selected action of a specific pet in the pet battle.

```lua
selectedActionType, selectedActionIndex = C_PetBattles.GetSelectedAction()
```

**Returns**

- **selectedActionType**: `number` - 2: Ability, 3: Switch Pet, 4: Trap, 5: Skip turn
- **selectedActionIndex**: `number` - Returned values are 1-3, corresponding to the ability buttons from left to right.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetSpeed

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the current Speed of a specific pet in the pet battle.

```lua
speed = C_PetBattles.GetSpeed(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **speed**: `number` - Current amount of Speed that the pet has

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetStateValue

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the value of a specific state for a specific pet in a pet battle.

```lua
stateValue = C_PetBattles.GetStateValue(petOwner, petIndex, stateID)
```

**Arguments**

- **petOwner**: `number` - Accepted values are actually 0 through 2, unlike all (?) other Pet Battle functions.
- **petIndex**: `number` - Accepted values are actually 0 through 3, unlike all (?) other Pet Battle functions.
- **stateID**: `number` - The ID of a Pet Battle's specific State.

**Returns**

- **stateValue**: `number` - The value of the given state for the given pet.

**Details**

petOwner and petIndex can accept a value of zero in this function. A petOwner of "0" refers to the states controlled by the Game. For example, to check the weather state, you want to use a petOwner of "0" and a petIndex of "0" (which is the only valid petIndex for a petOwner of "0"). When petOwner is 1 (player) or 2 (enemy), setting the petIndex to "0" also works, but does something different - it refers to any objects (walls, barrels, bombs, mines, missile launchers, etc) or field effects currently in play for that team. For example, the DoT from Flamethrower is a field effect ("Turns the battlefield") that persists through pet swaps. To check the associated states, you need to set petOwner to 1 or 2 and petIndex to "0".

Note that some values corresponding to stateIDs do NOT update correctly. For example, stateID 78 "STATE_Stat_Gender" is always 0, regardless of petOwner, petIndex, or the pets in question. This suggests that Blizzard updates stateIDs on an individual basis and probably will not update any stateIDs that they do not actively use in Pet Battles at this time, such as those associated with Poison or Cloning.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetTurnTimeInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the remaining time and total time for your current turn in a PvP pet battle.

```lua
timeRemaining, turnTime = C_PetBattles.GetTurnTimeInfo()
```

**Returns**

- **timeRemaining**: `number` - Time in seconds remaining before you are forced to pass your turn
- **turnTime**: `number` - Total time in seconds allotted for you to choose an ability

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.GetXP

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the experience values of a specific pet in the current pet battle.

```lua
xp, maxXp = C_PetBattles.GetXP(petOwner, petIndex)
```

**Arguments**

- **petOwner**: `number` - 1: Current player, 2: Opponent
- **petIndex**: `number` - Accepted values are 1-3, but the order is based on the initial order. Which pet is currently active is irrelevant to the index, if it was your 3rd pet when you entered battle, it will always be 3 on the index.

**Returns**

- **xp**: `number` - Current experience progress towards the next level of the pet
- **maxXp**: `number` - Total amount of experience required for the pet's current level to increase

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.IsInBattle

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not there is a pet battle in progress.

```lua
inBattle = C_PetBattles.IsInBattle()
```

**Returns**

- **inBattle**: `boolean` - True if in a pet battle, false if not

**Details**

This function starts to return true when `PET_BATTLE_OPENING_START` fires. It returns false again after `PET_BATTLE_OVER` fires.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.IsSkipAvailable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not you can skip your turn at the current time.

```lua
usable = C_PetBattles.IsSkipAvailable()
```

**Returns**

- **usable**: `boolean` - True if you can skip your turn, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.IsTrapAvailable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not you can use a trap at this time.

```lua
usable = C_PetBattles.IsTrapAvailable()
```

**Returns**

- **usable**: `boolean` - True if you can use a trap, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.IsWaitingOnOpponent

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not you are waiting on your opponent to decide a course of action in a PvP pet battle.

```lua
isWaiting = C_PetBattles.IsWaitingOnOpponent()
```

**Returns**

- **isWaiting**: `boolean` - True if you are waiting on your opponent to choose an action, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.SetPendingReportBattlePetTarget

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Starts the process of reporting one of your opponent's battle pets for having a bad name.

```lua
C_PetBattles.SetPendingReportBattlePetTarget(petIndex)
```

**Arguments**

- **petIndex**: `number` - Accepted values are 1-3, but the order is based off of the initial order. Which pet is currently active is irrelevant to the index, if it was its 3rd pet when it entered battle, it will always be 3 on the index.

**Details**

Needs to be followed up with `StaticPopup_Show("CONFIRM_REPORT_BATTLEPET_NAME", name)` OR ``ReportPlayer`(PLAYER_REPORT_TYPE_BAD_BATTLEPET_NAME, "pending")` to complete the reporting process.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.SetPendingReportTargetFromUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Starts the process of reporting the specified battle pet for having a bad name.

```lua
C_PetBattles.SetPendingReportTargetFromUnit(unit)
```

**Arguments**

- **unit**: `string` : UnitId

**Details**

Needs to be followed up with `StaticPopup_Show("CONFIRM_REPORT_BATTLEPET_NAME", name)` OR ``ReportPlayer`(PLAYER_REPORT_TYPE_BAD_BATTLEPET_NAME, "pending")` to complete the reporting process.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.ShouldShowPetSelect

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not the UI should show the pet select screen.

```lua
shouldShow = C_PetBattles.ShouldShowPetSelect()
```

**Returns**

- **shouldShow**: `boolean` - True if the pet selection frame should be shown, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.SkipTurn

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Passes your current turn in the pet battle without using an ability.

```lua
C_PetBattles.SkipTurn()
```

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.StartPVPDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Challenges the targeted player to a PvP pet battle duel.

```lua
C_PetBattles.StartPVPDuel()
```

**Details**

Called in the StaticPopup `PET_BATTLE_PVP_DUEL_REQUESTED`.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.StartPVPMatchmaking

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Adds the current player to the PvP matchmaking queue.

```lua
C_PetBattles.StartPVPMatchmaking()
```

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.StopPVPMatchmaking

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Removes the current player from the PvP matchmaking queue.

```lua
C_PetBattles.StopPVPMatchmaking()
```

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.UseAbility

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Uses an ability in the pet battle.

```lua
C_PetBattles.UseAbility(actionIndex)
```

**Arguments**

- **actionIndex**: `number` - Accepted values are 1-3, corresponding to the ability buttons from left to right.

**Patch changes**

Patch 5.0.4: Added.

## C_PetBattles.UseTrap

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Uses a trap to attempt to catch the opponent's active pet in the pet battle.

```lua
C_PetBattles.UseTrap()
```

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.CagePetByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Puts the pet into a cage.

```lua
C_PetJournal.CagePetByID(petID)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.FindPetIDByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns pet species and GUID by pet name.

```lua
speciesId, petGUID = C_PetJournal.FindPetIDByName(petName)
```

**Arguments**

- **petName**: `string` - Name of the pet to find species/GUID of.

**Returns**

- **speciesId**: `number` - Species ID of the first battle pet (or species) with the specified name, nil if no such pet exists.
- **petGUID**: `string` - GUID of the first battle pet collected by the player with the specified name, nil if the player has not collected any pets with the specified name.

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.GetBattlePetLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a battle pet link.

```lua
link = C_PetJournal.GetBattlePetLink(petID)
```

**Arguments**

- **petID**: `string` - GUID specifying a battle pet in your collection.

**Returns**

- **link**: `string` - A chat link to the specified battle pet; nil if there is no pet with the specified petID in your collection.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.GetNumCollectedInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of collected battle pets of a particular species.

```lua
numCollected, limit = C_PetJournal.GetNumCollectedInfo(speciesId)
```

**Arguments**

- **speciesId**: `number` - Battle pet species ID to query, e.g. 635 for Adder battle pets.

**Returns**

- **numCollected**: `number` - Number of battle pets of the queried species the player has collected.
- **limit**: `number` - Maximum number of battle pets of the queried species the player may collect.

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.GetNumPets

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the number of battle pets.

```lua
numPets, numOwned = C_PetJournal.GetNumPets()
```

**Returns**

- **numPets**: `number` - Total number of pets available
- **numOwned**: `number` - Number of pets currently owned

**Patch changes**

Patch 5.2.0: Removed "isWild" argument.
Patch 5.0.4: Added.

## C_PetJournal.GetNumPetSources

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the number of pet sources.

```lua
numSources = C_PetJournal.GetNumPetSources()
```

**Returns**

- **numSources**: `number` - Number of pet sources available

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.GetNumPetTypes

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the number of pet types.

```lua
numTypes = C_PetJournal.GetNumPetTypes()
```

**Returns**

- **numTypes**: `number` - Number of pet types available

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.GetOwnedBattlePetString

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a formatted string how many of a battle pet species the player has collected.

```lua
ownedString = C_PetJournal.GetOwnedBattlePetString(speciesId)
```

**Arguments**

- **speciesId**: `number` - Battle pet species ID.

**Returns**

- **ownedString**: `string` - a description of how many pets of this species you've collected, e.g. "|cFFFFD200Collected (1/3)", or nil if you haven't collected any.

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.GetPetAbilityList

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-07

Returns pet battle abilities available to a particular battle pet species.

```lua
idTable, levelTable = C_PetJournal.GetPetAbilityList(speciesID [, idTable, levelTable])
```

**Arguments**

- **speciesID**: `number` : BattlePetSpeciesID - Battle pet species ID to query the abilities of.
- **idTable**: `table?` - Table that will be used to return ability ID information; a new table will be created if this argument is omitted.
- **levelTable**: `table?`- Table that will be used to return ability level requirement information; a new table will be created if this argument is omitted.

**Returns**

- **idTable**: `number[]` - An array of ability IDs available to the battle pet species.
- **levelTable**: `number[]` - An array of levels at which the corresponding ability in the `idTable` becomes available to the species.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.GetPetCooldownByGUID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the cooldown associated with summoning a battle pet companion.

```lua
start, duration, isEnabled = C_PetJournal.GetPetCooldownByGUID(GUID)
```

**Arguments**

- **GUID**: `string` - GUID of a battle pet in your collection to query the cooldown of.

**Returns**

- **start**: `number` - the time the cooldown period began, based on `GetTime()`.
- **duration**: `number` - the duration of the cooldown period.
- **isEnabled**: `number` - 1 if the cooldown is not paused.

**Details**

- If the queried pet is not currently on a cooldown, this function will return `0, 0, 1`.

**Patch changes**

Patch 5.2.0: Added.

## C_PetJournal.GetPetInfoByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns information about a battle pet.

```lua
petID, speciesID, owned, customName, level, favorite, isRevoked, speciesName, icon, petType, companionID, tooltip, description, isWild, canBattle, isTradeable, isUnique, obtainable = C_PetJournal.GetPetInfoByIndex(index)
```

**Arguments**

- **index**: `number` - Numeric index of the pet in the Pet Journal, ascending from 1.

**Returns**

| Index | Value | Type | Details |
|---|---|---|---|
| 1 | petID | String | GUID#BattlePet/GUID for this specific pet |
| 2 | BattlePetSpeciesID/speciesID | Number | Identifier for the pet species |
| 3 | owned | Boolean | Whether the pet is owned by the player |
| 4 | customName | String | Name assigned by the player or nil if unnamed |
| 5 | level | Number | The pet's current battle level |
| 6 | favorite | Boolean | Whether the pet is marked as a favorite |
| 7 | isRevoked | Boolean | True if the pet is `C_PetJournal.PetIsRevoked`; false otherwise. |
| 8 | speciesName | String | Name of the pet species ("Albino Snake", "Blue Mini Jouster", etc.) |
| 9 | icon | String | Full path for the species' icon |
| 10 | petType | Number | Index of the species' petType. |
| 11 | companionID | Number | NPC ID for the summoned companion pet. |
| 12 | tooltip | String | Section of the tooltip that provides location information |
| 13 | description | String | Section of the tooltip that provides pet description ("flavor text") |
| 14 | isWild | Boolean | True if the pet was/can be caught in the wild, false otherwise. |
| 15 | canBattle | Boolean | True if this pet can be used in battles, false otherwise. |
| 16 | isTradeable | Boolean | True if this pet can be traded, false otherwise. |
| 17 | isUnique | Boolean | True if this pet is unique, false otherwise. |
| 18 | obtainable | Boolean | True if this pet can be obtained, false otherwise (only false for tamer pets and developer/test pets). |

**Details**

- index is subject to filter and search result, eg a Search for "Snake" where index is 1 will return information about the first snake in journal where an empty search and filter will return information about first pet in journal.

**Patch changes**

Patch 5.2.0: Added 18th return value, "obtainable". Removed "isWild" argument.
Patch 5.0.4: Added.

## C_PetJournal.GetPetInfoByItemID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Retrieves information about the battle pet species taught by the specified item.

```lua
displayID, speciesID = C_PetJournal.GetPetInfoByItemID(itemID)
```

**Arguments**

- **itemID**: `number` - an item ID

**Returns**

| Index | Value | Type | Details |
|---|---|---|---|
| 1 | name | String | Name of the pet species ("Albino Snake", "Blue Mini Jouster", etc.) |
| 2 | icon | String | Numeric identifier for the species' icon. |
| 3 | battlePetTypeID/petType | Number | Index of the species' pet type. |
| 4 | creatureID | Number | NPC ID for the summoned companion pet. |
| 5 | sourceText | String | Section of the species tooltip that provides location information. |
| 6 | description | String | Section of the species tooltip that provides pet description ("flavor text"). |
| 7 | isWild | Boolean | For pets in the player's possession, true if the pet *was* caught in the wild. For pets not in the player's possession, true if the pet *can* be caught in the wild. |
| 8 | canBattle | Boolean | True if this pet can be used in battles, false otherwise. |
| 9 | tradeable | Boolean | True if this pet can be traded, false otherwise. |
| 10 | unique | Boolean | True if this pet is unique, false otherwise. |
| 11 | obtainable | Boolean | True if this pet can be obtained, false otherwise (only false for tamer pets and developer/test pets). |
| 12 | creatureDisplayID/displayID | Number | Model display ID of the species. |
| 13 | battlePetSpeciesID/speciesID | Number | ID of the species. |

**Details**

- Unlike many other item-related API functions, this function *only* accepts an item ID; passing an item link will raise an error. However, the item ID may be a string rather than a number.

**Patch changes**

Patch 8.1.0: Added.

## C_PetJournal.GetPetInfoByPetID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about a battle pet.

```lua
speciesID, customName, level, xp, maxXp, displayID, isFavorite, name, icon, petType, creatureID, sourceText, description, isWild, canBattle, tradable, unique, obtainable = C_PetJournal.GetPetInfoByPetID(petID)
```

**Arguments**

- **petID**: `string` : GUID

**Returns**

| Index | Value | Type | Details |
|---|---|---|---|
| 1 | BattlePetSpeciesID/speciesID | Number | Identifier for the pet species |
| 2 | customName | String | Name assigned by the player or nil if unnamed |
| 3 | level | Number | The pet's current battle level |
| 4 | xp | Number | The pet's current xp |
| 5 | maxXp | Number | The pet's maximum xp |
| 6 | CreatureDisplayID/displayID | Number | The display ID of the pet |
| 7 | isFavorite | Boolean | Whether the pet is marked as a favorite |
| 8 | name | String | Name of the pet species ("Albino Snake", "Blue Mini Jouster", etc.) |
| 9 | icon | String | Full path for the species' icon |
| 10 | petType | Number | Index of the species' pet type |
| 11 | creatureID | Number | NPC ID for the summoned companion pet |
| 12 | sourceText | String | Section of the tooltip that provides location information |
| 13 | description | String | Section of the tooltip that provides pet description ("flavor text") |
| 14 | isWild | Boolean | For pets in the player's possession, true if the pet *was* caught in the wild. For pets not in the player's possession, true if the pet *can* be caught in the wild. |
| 15 | canBattle | Boolean | True if this pet can be used in battles, false otherwise. |
| 16 | tradable | Boolean | True if this pet can be traded, false otherwise. |
| 17 | unique | Boolean | True if this pet is unique, false otherwise. |
| 18 | obtainable | Boolean | True if this pet can be obtained, false otherwise (only false for tamer pets and developer/test pets). |

**Details**

- Information about the player's battle pets is available after `UPDATE_SUMMONPETS_ACTION` has fired.

**Patch changes**

Patch 5.2.0: Added 18th return value, "obtainable".
Patch 5.1.0: Added isFavorite return value.
Patch 5.0.4: Added.

## C_PetJournal.GetPetInfoBySpeciesID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about a pet species.

```lua
speciesName, speciesIcon, petType, companionID, tooltipSource, tooltipDescription, isWild, canBattle, isTradeable, isUnique, obtainable, creatureDisplayID = C_PetJournal.GetPetInfoBySpeciesID(speciesID)
```

**Arguments**

- **speciesID**: `number` - identifier for the pet species

**Returns**

| Index | Value | Type | Details |
|---|---|---|---|
| 1 | speciesName | String | Name of the pet species ("Albino Snake", "Blue Mini Jouster", etc.) |
| 2 | speciesIcon | String | Full path for the species' icon |
| 3 | battlePetTypeID/petType | Number | Index of the species' pet type. |
| 4 | companionID | Number | NPC ID for the summoned companion pet. |
| 5 | tooltipSource | String | Section of the species tooltip that provides location information |
| 6 | tooltipDescription | String | Section of the species tooltip that provides pet description ("flavor text") |
| 7 | isWild | Boolean | For pets in the player's possession, true if the pet *was* caught in the wild. For pets not in the player's possession, true if the pet *can* be caught in the wild. |
| 8 | canBattle | Boolean | True if this pet can be used in battles, false otherwise. |
| 9 | isTradeable | Boolean | True if this pet can be traded, false otherwise. |
| 10 | isUnique | Boolean | True if this pet is unique, false otherwise. |
| 11 | obtainable | Boolean | True if this pet can be obtained, false otherwise (only false for tamer pets and developer/test pets). |
| 12 | creatureDisplayID | Number | Creature display ID of the species. |

**Patch changes**

Patch 6.0.2: Added 12th return value, "creatureDisplayID".
Patch 5.2.0: Added 11th return value, "obtainable".
Patch 5.0.4: Added.

## C_PetJournal.GetPetSortParameter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the index of the currently active sort parameter.

```lua
sortParameter = C_PetJournal.GetPetSortParameter()
```

**Returns**

- **sortParameter**: `number` - currently active ordering for `C_PetJournal.GetPetInfoByIndex`, e.g. 1 for sorting by name.

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.GetPetStats

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the stats of a collected battle pet.

```lua
health, maxHealth, power, speed, rarity = C_PetJournal.GetPetStats(petID)
```

**Arguments**

- **petID**: `string` - GUID of pet in Pet Journal (different than speciesID and displayID)

**Returns**

- **health**: `number` - Current health of the pet. Zero or negative if the pet is dead.
- **maxHealth**: `number` - Maximum health of the pet
- **power**: `number`
- **speed**: `number`
- **rarity**: `number` - 1: "Poor", 2: "Common", 3: "Uncommon", 4: "Rare", 5: "Epic", 6: "Legendary"

**Details**

Use _G["BATTLE_PET_BREED_QUALITY"..rarity] to convert the rarity to a String while drawing on Blizzard's pre-existing localization information.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.GetPetTeamAverageLevel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the average level of pets in your battle pet team.

```lua
avgLevel = C_PetJournal.GetPetTeamAverageLevel()
```

**Returns**

- **avgLevel**: `number` - Average level of pets in your current battle pet team.

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.GetSummonedPetGUID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about a battle pet.

```lua
summonedPetGUID = C_PetJournal.GetSummonedPetGUID()
```

**Returns**

- **summonedPetGUID**: `string` - GUID identifying the currently-summoned battle pet, or nil if no battle pet is summoned.

**Details**

Blizzard has moved all petIDs over to the "petGUID" system, but left all of their functions using the petID terminology (not the petGUID terminology) except for this one. For consistency, the term "petID" should continue to be used.

**Patch changes**

Patch 5.1.0: Changed to `C_PetJournal.GetSummonedPetGUID()`, the first argument is now a GUID string.|comment=The GUID can be derived from the old (numeric) unique pet IDs using `petGUID = ("0x%016x"):format(petID)`.
Patch 5.0.4: Added (as `C_PetJournal.GetSummonedPetID()`).

## C_PetJournal.IsFilterChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns true if the selected filter is checked.

```lua
isFiltered = C_PetJournal.IsFilterChecked(filter)
```

**Arguments**

- **filter**: `number` - Bitfield for each filter
 LE_PET_JOURNAL_FILTER_COLLECTED: Pets you have collected
 LE_PET_JOURNAL_FILTER_NOT_COLLECTED: Pets you have not collected

**Returns**

- **isFiltered**: `boolean` - True if the filter is checked, false if the filter is unchecked

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.IsFindBattleEnabled

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player can queue for PvP pet battles.

```lua
isEnabled = C_PetJournal.IsFindBattleEnabled()
```

**Returns**

- **isEnabled**: `boolean` - true if you can queue for a PvP pet battle, false otherwise.

**Details**

- You may not queue for PvP pet battles until you've unlocked all three battle pet slots.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.IsPetSourceChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns true if the pet source is checked.

```lua
isChecked = C_PetJournal.IsPetSourceChecked(index)
```

**Arguments**

- **index**: `number` - Index (from 1 to GetNumPetSources()) of all available pet sources

**Returns**

- **isChecked**: `boolean` - True if the source is checked, false if the source is unchecked

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.IsPetTypeChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns true if the pet type is checked.

```lua
isChecked = C_PetJournal.IsPetTypeChecked(index)
```

**Arguments**

- **index**: `number` - Index (from 1 to GetNumPetTypes()) of all available pet types

**Returns**

- **isChecked**: `boolean` - True if the filter is checked, false if the filter is unchecked

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.PetCanBeReleased

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns true if you can release the pet.

```lua
canRelease = C_PetJournal.PetCanBeReleased(petID)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet

**Returns**

- **canRelease**: `boolean` - True if you can release the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsCapturable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a battle pet in your collection is capturable (i.e. a wild pet).

```lua
isCapturable = C_PetJournal.PetIsCapturable(petID)
```

**Arguments**

- **petID**: `string` - GUID of a battle pet in your collection, e.g. "0x0000000000067932"

**Returns**

- **isCapturable**: `boolean` - true if the pet can be captured through wild pet battles, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsFavorite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the collected battle pet is favorited.

```lua
isFavorite = C_PetJournal.PetIsFavorite(petGUID)
```

**Arguments**

- **petGUID**: `string` - GUID of a battle pet in your collection.

**Returns**

- **isFavorite**: `boolean` - true if this pet is marked as a favorite, false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsHurt

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the specified battle pet is injured and unable to participate in battles.

```lua
isHurt = C_PetJournal.PetIsHurt(petID)
```

**Arguments**

- **petID**: `string` - Battle pet GUID of a pet in your collection.

**Returns**

- **isHurt**: `boolean` - true if the specified pet is injured and cannot fight, false otherwise.

**Details**

- Pets are injured by dying in pet battles, and may be cured by using Revive Battle Pets, a Battle Pet Bandage, or by visiting a Stable master.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsRevoked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether or not the pet is revoked.

```lua
isRevoked = C_PetJournal.PetIsRevoked(petID)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet

**Returns**

- **isRevoked**: `boolean` - true if the pet is revoked.

**Details**

- Revoked pets are pets that have been stripped from the player in every fashion except for their name. They remain in the Pet Journal, but they cannot be summoned or used in battle. In addition, the rarity border and level icon will not appear around and over the pet's name in the Pet Journal's scrolling list.
- This function returns true for Blizzard Pet Store pets on the PTR, which suggests that isRevoked is only ever true for pets that cost money and have not been authorized for a specific World of Warcraft account. This mechanic is likely in place to prevent characters from transferring with an unused Blizzard Pet Store pet to a different account that does not have access to that pet.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsSlotted

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a battle pet in your collection is part of your current battle pet team.

```lua
isSlotted = C_PetJournal.PetIsSlotted(petID)
```

**Arguments**

- **petID**: `string` - GUID of a battle pet in your collection.

**Returns**

- **isSlotted**: `boolean` - true if the battle pet is part of your current team (loadout), false otherwise.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PetIsTradable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns whether or not a pet from the Pet Journal is tradable.

```lua
isTradable = C_PetJournal.PetIsTradable(petID)
```

**Arguments**

- **petID**: `string` - GUID of pet in Pet Journal (different than speciesID and displayID)

**Returns**

- **isTradable**: `boolean`

**Details**

This is used by Blizzard to generate the red "Not Tradable" text on Pet Journal tooltips when false or nil.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.PickupPet

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Places a battle pet onto the mouse cursor.

```lua
C_PetJournal.PickupPet(petID)
```

**Arguments**

- **petID**: `string` - GUID of a battle pet in your collection.

**Details**

- The function places a specific battle pet in your collection on your cursor.
- Battle pets on your cursor can be placed on your action bars.
- Attempting to pick up a battle pet that's already on the cursor clears the cursor instead.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.ReleasePetByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Releases the pet.

```lua
C_PetJournal.ReleasePetByID(petID)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SetAbility

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Selects a battle pet ability to make available in battle.

```lua
C_PetJournal.SetAbility(slotIndex, spellIndex, petSpellID)
```

**Arguments**

- **slotIndex**: `number` - battle pet slot index, integer between 1 and 3.
- **spellIndex**: `number` - ability slot index, integer between 1 and 3.
- **petSpellID**: `number` - pet ability ID to select for the `spellIndex` slot of the pet in the `slotIndex` battle pet slot.

**Details**

- While this function allows you to select abilities outside of those specified by `C_PetJournal.GetPetAbilityList` (or assign those abilities to other ability slots), those abilities will not be usable in pet battles.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SetAllPetSourcesChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets or clears all the pet sources in the filter menu.

```lua
C_PetJournal.SetAllPetSourcesChecked(value)
```

**Arguments**

- **value**: `boolean` - True to set all the pet sources, false to clear all the pet sources

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.SetAllPetTypesChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets or clears all the pet types in the filter menu.

```lua
C_PetJournal.SetAllPetTypesChecked(value)
```

**Arguments**

- **value**: `boolean` - True to set all the pet types, false to clear all the pet types

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.SetCustomName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets a custom name for the pet.

```lua
C_PetJournal.SetCustomName(petID, customName)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet
- **customName**: `string` - Custom name for the pet

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SetFavorite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets (or clears) the pet as a favorite.

```lua
C_PetJournal.SetFavorite(petID, value)
```

**Arguments**

- **petID**: `string` - Unique identifier for this specific pet
- **value**: `number` -
 0: Pet is not a favorite
 1: Pet is a favorite

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SetFilterChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets the filters in the filter menu.

```lua
C_PetJournal.SetFilterChecked(filter, value)
```

**Arguments**

- **filter**: `number` - Bitfield for each filter
 LE_PET_JOURNAL_FILTER_COLLECTED: Pets you have collected
 LE_PET_JOURNAL_FILTER_NOT_COLLECTED: Pets you have not collected
- **value**: `boolean` - True to set the filter, false to clear the filter

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.SetPetLoadOutInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Places the specified pet into a battle pet slot.

```lua
C_PetJournal.SetPetLoadOutInfo(slotIndex, petID)
```

**Arguments**

- **slotIndex**: `number` - Battle pet slot index, integer between 1 and 3.
- **petID**: `string` - Battle pet GUID of a pet in your collection to move into the battle pet slot.

**Details**

- If the pet specified by `petID` is already in a battle pet slot, the pets are exchanged.

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SetPetSortParameter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Changes the battle pet ordering in the pet journal.

```lua
C_PetJournal.SetSortParameter(sortParameter)
```

**Arguments**

- **sortParameter**: `number` - Index of the ordering type that should be applied to `C_PetJournal.GetPetInfoByIndex` returns; one of the following global numeric values:
*LE_SORT_BY_NAME
*LE_SORT_BY_LEVEL
*LE_SORT_BY_RARITY
*LE_SORT_BY_PETTYPE

**Patch changes**

Patch 5.1.0: Added.

## C_PetJournal.SetPetSourceChecked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets the pet source in the filter menu.

```lua
C_PetJournal.SetPetSourceChecked(index, value)
```

**Arguments**

- **index**: `number` - Index (from 1 to GetNumPetSources()) of all available pet sources
- **value**: `boolean` - True to set the pet source, false to clear the pet source

**Patch changes**

Patch 7.0.3: Added.

## C_PetJournal.SetPetTypeFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets the pet type in the filter menu.

```lua
C_PetJournal.SetPetTypeFilter(index, value)
```

**Arguments**

- **index**: `number` - Index (from 1 to GetNumPetTypes()) of all available pet types
- **value**: `boolean` - True to set the pet type, false to clear the pet type

**Patch changes**

Patch 5.0.4: Added.

## C_PetJournal.SummonPetByGUID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Summons (or dismisses) a pet.

```lua
C_PetJournal.SummonPetByGUID(petID)
```

**Arguments**

- **petID**: `string` - GUID of the battle pet to summon. If the pet is already summoned, it will be dismissed.

**Details**

You can dismiss the currently-summoned battle pet by running
 C_PetJournal.SummonPetByGUID(C_PetJournal.GetSummonedPetGUID())
Note that this will throw an error if you do not have a pet summoned.

Blizzard has moved all petIDs over to the "petGUID" system, but left all of their functions using the petID terminology (not the petGUID terminology) except for this one. For consistency, the term "petID" should continue to be used.

**Patch changes**

Patch 5.1.0: Changed to `C_PetJournal.SummonPetByGUID()`, the first argument is now a GUID string.|comment=The GUID can be derived from the old (numeric) unique pet IDs using `petGUID = ("0x%016x"):format(petID)`.
Patch 5.0.4: Added as `C_PetJournal.SummonPetByID()`

## C_PetJournal.SummonRandomPet

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Summons a random battle pet companion.

```lua
C_PetJournal.SummonRandomPet(favoritePets)
```

**Arguments**

- **favoritePets**: `boolean` - false to summon any pet, true to summon one of your favorite pets.

**Details**

- This function is also available via slash commands:
  - /randompet
  - /randomfavoritepet

**Patch changes**

Patch 5.1.0: Added.

## C_PrototypeDialog.EnsureRemoved

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
C_PrototypeDialog.EnsureRemoved(instanceID)
```

**Arguments**

- **instanceID**: `number`

**Patch changes**

Patch 8.2.0: Added.

## C_PrototypeDialog.SelectOption

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
C_PrototypeDialog.SelectOption(instanceID, optionIndex)
```

**Arguments**

- **instanceID**: `number`
- **optionIndex**: `number`

**Patch changes**

Patch 8.2.0: Added.

## C_Scenario.GetProvingGroundsInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for the current Proving Grounds trial.

```lua
difficulty, curWave, maxWave, duration = C_Scenario.GetProvingGroundsInfo()
```

**Returns**

- **difficulty**: `number` - difficulty ID of the current trial, 1 for bronze.
- **curWave**: `number` - current wave index, ascending from 1.
- **maxWave**: `number` - number of waves in the trial.
- **duration**: `number` - total amount of time allotted to complete the current wave; 0 if the wave is not time-limited.

**Details**

- If no Proving Grounds trial is currently active, all four return values are 0.
- The duration represents the total amount of time allotted to complete the current wave, and does not change. The actual counting-down timer is available through `GetWorldElapsedTime`.

**Patch changes**

Patch 5.4.0: Added.

## C_ToyBox.GetNumToys

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-20

Returns the total amount of toys.

```lua
numToys = C_ToyBox.GetNumToys()
```

**Returns**

- **numToys**: `number` - The amount of toys in the game; this is not affected by the toy box filter.

## C_ToyBox.GetToyFromIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-20

Returns a toy by index.

```lua
itemID = C_ToyBox.GetToyFromIndex(index)
```

**Arguments**

- **index**: `number` - Ranging from 1 to `C_ToyBox.GetNumFilteredToys`.

**Returns**

- **itemID**: `number` - The Item ID of the toy. Returns `-1` if the index is invalid.

## C_ToyBox.GetToyInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-13

Returns toy info.

```lua
itemID, toyName, icon, isFavorite, hasFanfare, itemQuality = C_ToyBox.GetToyInfo(itemID)
```

**Arguments**

- **itemID**: `number` - The itemID returned from `C_ToyBox.GetToyFromIndex()`; possible values listed at ToyID.

**Returns**

- **itemID**: `number` - The Item ID of the toy.
- **toyName**: `string` - The name of the toy.
- **icon**: `number` - The icon texture (FileID).
- **isFavorite**: `boolean` - Whether the toy is set to favorite.
- **hasFanfare**: `boolean` - Shows a highlight for the toy.
- **itemQuality**: `Enum.ItemQuality`

**Patch changes**

Patch 6.0.2: Added.

## C_ToyBox.GetToyLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the item link for a toy.

```lua
C_ToyBox.GetToyLink(itemID)
```

**Arguments**

- **itemID**: `number` - Numeric ID of the item.

**Returns**

- **itemLink**: `string?` - The toy's localized itemLink, or nil if that itemID is not a toy.

**Patch changes**

Patch 6.0.2: Added.

## C_TradeSkillUI.GetAllRecipeIDs

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns all recipes for the current profession.

```lua
recipeIDs = C_TradeSkillUI.GetAllRecipeIDs()
```

**Returns**

- **recipeIDs**: `number[]` - The IDs of all the recipes for the current trade skill, or an empty table if the trade skill panel has yet to be opened.

**Details**

- The table that is returned includes both learnt and unlearnt recipes and ignores all filtering.

**Patch changes**

Patch 7.0.3: Added.

## C_TradeSkillUI.GetCategories

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns a table of category IDs for the currently opened trade skill.

```lua
categoryIDs = C_TradeSkillUI.GetCategories()
```

**Returns**

- **categoryIDs**: `number[]`

**Patch changes**

Patch 8.0.1: Changed to return a table (Build 26231).
Patch 7.0.3: Added.

## C_TradeSkillUI.GetCategoryInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-12-10

Returns information for a tradeskill category.

```lua
categoryInfo = C_TradeSkillUI.GetCategoryInfo(categoryID[, returnTable])
```

**Arguments**

- **categoryID**: `number` - The ID of the tradeskill category to get information for.
- **returnTable**: `table` - Optional. The table to return the information in.

**Returns**

- **categoryInfo**: `table` - A table containing information for the category:

| Field | Type | Description |
|---|---|---|
| name | String | Name of the category |
| enabled | Boolean | Is the category enabled |
| categoryID | Number | ID of the category |
| parentCategoryID | Number | ID of the category above this one |
| type | String | How should this category be displayed in the recipe list |
| hasProgressBar | Boolean | Should a progress bar be displayed for this category |
| numIndents | Number | How deeply to indent this category in the recipe list |
| skillLineStartingRank | Number | At what level does this category start learning ranks |
| skillLineMaxLevel | Number | At what level does this category stop learning ranks |
| skillLineCurrentLevel | Number | Current level of category skill |

**Details**

- Using the optional 'returnTable' argument improves performance by not creating a new table for each call to the function. This is particularly useful when iterating over all the recipes for a trade skill.
- type has been seen as either "header", which is used for top-level expansion recipe categories, or "subheader", which is used for what in the old system were specializations (such as "Way of the Grill")

**Patch changes**

Patch 7.0.3: Added.

## C_TradeSkillUI.GetRecipeItemLink

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Returns the result item link for a recipe.

```lua
recipeItemLink = C_TradeSkillUI.GetRecipeItemLink( recipeId )
```

**Returns**

- **recipeLink**: `string` that can be used in chats

**Patch changes**

Patch 7.0.3: Moved from `GetTradeSkillRecipeLink` to `C_TradeSkillUI.GetRecipeItemLink`.

## C_TradeSkillUI.GetTradeSkillLineForRecipe

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-03-04

Get the associated profession information for a recipe.

```lua
tradeSkillID, skillLineName, parentTradeSkillID = C_TradeSkillUI.GetTradeSkillLineForRecipe(recipeID)
```

**Arguments**

- **recipeID**: `number`

**Returns**

- **tradeSkillID**: `number` - skill line ID for profession where recipe comes from (including expansion)
- **skillLineName**: `string` - profession name where recipe comes from (including expansion)
- **parentTradeSkillID**: `number` - skill line ID for the profession (not expansion specific)

## C_TradeSkillUI.GetTradeSkillListLink

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-09-06

Returns a link for the currently displayed profession.

```lua
link = C_TradeSkillUI.GetTradeSkillListLink()
```

**Returns**

- **link**: `string?` : tradeLink

**Patch changes**

Patch 7.0.3: Added.

## C_TradeSkillUI.IsTradeSkillGuild

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Checks if the Trade Skill UI is open for a profession in the guild.

```lua
isGuild = C_TradeSkillUI.IsTradeSkillGuild()
```

**Returns**

- **isGuild**: `boolean` - true if the Trade Skill UI is open for a profession in the guild, false otherwise.

**Details**

- This function will typically only be true if 'View All' has been clicked for a profession in the 'Professions' view of the guild roster.

**Patch changes**

Patch 7.0.3: Added.

## C_TradeSkillUI.IsTradeSkillLinked

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Checks if the Trade Skill UI is open for a profession linked by another character.

```lua
isLinked = C_TradeSkillUI.IsTradeSkillLinked()
```

**Returns**

- **isLinked**: `boolean` - true if the Trade Skill UI is open for a profession linked by another character, false otherwise.

**Patch changes**

Patch 7.0.3: Added. Replaces `IsTradeSkillLinked`.

## C_TradeSkillUI.IsTradeSkillReady

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-01

Checks if the Trade Skill UI is open for a profession.

```lua
isReady = C_TradeSkillUI.IsTradeSkillReady()
```

**Returns**

- **isReady**: `boolean` - true if the Trade Skill UI is open  and loaded for a profession, false otherwise.

**Details**

- The event TRADE_SKILL_UPDATE fires after UI loads all the trade skills; This can be used if isReady returns false

**Patch changes**

Patch 7.0.3: Added.

## CallCompanion

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-06

Summons a companion.

```lua
CallCompanion(type, id)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:165`):

```lua
CallCompanion(PetPaperDollFrameCompanionFrame.mode, selected);
```

**Arguments**

- **type**: `string` - The type of companion to summon or dismiss: "CRITTER" or "MOUNT".
- **id**: `number` - The companion index to summon or dismiss, ascending from 1.

**Details**

- The list of companions is usually, but not always, alphabetically sorted. You may *not* rely on the indices to remain stable, even if the number of companions is not altered.

**Patch changes**

Patch 5.0.3: Companions are now account-wide. This function only works for non-combat companions (battle pets) your character had acquired before the account-wide merge, as well as *all* mounts. For summoning battle pets, use the C_PetJournal API.
Patch 3.0.2: Added.

## CameraOrSelectOrMoveStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Begin "Left click" in the 3D world.

```lua
CameraOrSelectOrMoveStart()
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Mainline/Blizzard_CompactRaidFrameManager.lua:476`):

```lua
CameraOrSelectOrMoveStart();
```

**Details**

- This function is called when left-clicking in the 3-D world. It is most useful for selecting a target for a pending spell cast.
- Calling this function clears the "mouseover" unit.
- When used alone, puts you into a "mouselook" mode until CameraOrSelectOrMoveStop is called.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.10.0: Requires a hardware event.

## CameraOrSelectOrMoveStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Called when you release the "Left-Click" mouse button.

```lua
CameraOrSelectOrMoveStop([stickyFlag])
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Mainline/Blizzard_CompactRaidFrameManager.lua:478`):

```lua
CameraOrSelectOrMoveStop(false);
```

**Arguments**

- **stickyFlag**: Flag *(optional)* - If present and set then any camera offset is 'sticky' and remains until explicitly cancelled.

**Details**

- This function is called when left clicking in the 3-D world.
- When used alone, can cancel a "mouselook" started by a call to CameraOrSelectOrMoveStart.
- IMPORTANT: The normal restrictions regarding hardware event initiations still apply to anything this function might do.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.10.0: Requires a hardware event.

## CameraZoomIn

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Zooms the camera in.

```lua
CameraZoomIn(increment)
```

Blizzard UI call (Forever, `Blizzard_GamepadTargeting/TargetLogic.lua:82`):

```lua
CameraZoomIn(self.zoomSpeed * self.zoomMagnitude * elapsed);
```

**Arguments**

(float increment)

**Details**

- Zooms the camera into the viewplane by *increment*.  The increment must be between 0.0 and 50 with 0.0 indicating no zoom relative to current view and 50 being maximum zoom.  From a completely zoomed out position, an increment of 50 will result in a first person camera angle.
- As of patch 1.9.0 if the 'Interface Options > Advanced Options > Max Camera Distance' setting is set to Low, then the largest value for increment is 15.  If this setting is set to High, then the largest value for increment is 30.  With /console CVar_cameraDistanceMaxFactor the maximum value is 50.

## CameraZoomOut

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Zooms the camera out.

```lua
CameraZoomOut(increment)
```

Blizzard UI call (Forever, `Blizzard_GamepadTargeting/TargetLogic.lua:80`):

```lua
CameraZoomOut(self.zoomSpeed * -self.zoomMagnitude * elapsed);
```

**Arguments**

(float increment)

**Returns**

*nil*

**Details**

Zooms the camera out of the viewplane by *increment*.  The increment must be between 0.0 and the *max camera distance*.  As of patch 1.9.0 if the 'Interface Options > Advanced Options > Max Camera Distance' setting is set to Low, then the largest value for increment is 15. If this setting is set to High, then the largest value for increment is 30.  You can test for the *max camera distance* by zooming in to first person and counting the number of times you can call this function with *increment* set to 1.0 and still zoom out.
----
__NOTOC__

## CanAbandonQuest

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns whether the player can abandon a specific quest

```lua
canAbandon = CanAbandonQuest(questID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:385`):

```lua
if(CanAbandonQuest(questID)) then
```

**Arguments**

- **questID**: `number` - quest ID of the quest to query, e.g. 5944 for In Dreams

**Returns**

- **canAbandon**: `boolean` - 1 if the player is currently on the specified quest and can abandon it, nil otherwise.

**Details**

- Some quests cannot be abandoned. These include some of the Battle Pet Tamers quests.

## CancelDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Forfeits the current duel or declines a duel invitation.

```lua
CancelDuel()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2040`):

```lua
CancelDuel();
```

## CancelItemTempEnchantment

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Removes temporary weapon enchants (e.g. Rogue poisons and sharpening stones).

```lua
CancelItemTempEnchantment(weaponHand)
```

Blizzard UI call (Era, `Blizzard_BuffFrame/BuffFrame.lua:908`):

```lua
CancelItemTempEnchantment(1);
```

**Arguments**

- **weaponHand**: `number` - **1** for Main Hand, **2** for Off Hand.

**Patch changes**

Patch 4.0.1: Protected.

## CancelSell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Stops the process of listing multiple stacks of an item on the auction house.

```lua
CancelSell()
```

## CancelShapeshiftForm

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Cancels a shapeshift form.

```lua
CancelShapeshiftForm()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:416`):

```lua
CancelShapeshiftForm();
```

**Details**

- Shapeshifting cannot be cancelled through normal buff functions as that would allow insecure code to manipulate the [form] macro conditional.
- You can use /cancelform in a macro instead.

**Patch changes**

Patch 3.0.2: Protected.

## CancelTrackingBuff

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Cancels your current tracking buff (skills like Find Minerals and Track Humanoids).

```lua
CancelTrackingBuff()
```

Blizzard UI call (Era, `Blizzard_Minimap/Classic/MinimapTracking_Simple.lua:17`):

```lua
CancelTrackingBuff();
```

**Patch changes**

Patch 2.3.0: Removed.

## CancelUnitBuff

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Removes a specific buff from the character.

```lua
CancelUnitBuff(unit, buffIndex [,filter])
```

Blizzard UI call (Forever, `Blizzard_BuffFrame/BuffFrame.lua:1183`):

```lua
CancelUnitBuff(PlayerFrame.unit, self.buttonInfo.index, self:GetFilter());
```

**Arguments**

- **unit**: `string` : UnitId - The unit to cancel the buff from, must be under the player's control.
- **buffIndex**: `number` - index of the buff to cancel, ascending from 1.
- **filter**: `string` - any of combination of "HELPFUL|HARMFUL|PLAYER|RAID|CANCELABLE|NOT_CANCELABLE".

**Details**

- This function does not work for canceling druid forms, rogue Stealth, death knight presences, or priest Shadowform.

**Patch changes**

Patch 8.0.1: Removed ability to cancel by name and rank. Functionality replaced by `CancelSpellByName`.
Patch 4.0.1: Protected while in combat; tainted code cannot cancel stance-affecting buffs even while out of combat.
Patch 3.0.2: Replaced `CancelPlayerBuff`.

## CanEditMOTD

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if the player can edit the guild message of the day.

```lua
canEdit = CanEditMOTD()
```

Blizzard UI call (Forever, `Blizzard_Communities/GuildInfo.lua:48`):

```lua
if ( CanEditMOTD() ) then
```

**Returns**

- **canEdit**: `boolean` - Returns true if the player can edit the guild MOTD

## CanGuildDemote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player can demote guild members.

```lua
canDemote = CanGuildDemote()
```

Blizzard UI call (Forever, `Blizzard_Communities/GuildRoster.lua:54`):

```lua
local lowestRankOrder = CanGuildDemote() and GuildControlGetNumRanks() or memberRankOrder;
```

**Returns**

- **canDemote**: `boolean` - Returns true if the player can demote.

## CanGuildInvite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player can invite new members to the guild.

```lua
canInvite = CanGuildInvite()
```

Blizzard UI call (Forever, `Blizzard_Communities/CommunitiesFrame.lua:1535`):

```lua
local hasGuildPermissions = CanGuildInvite();
```

**Returns**

- **canInvite**: `boolean` - Whether you can invite people to your current guild

## CanGuildPromote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player can promote guild members.

```lua
canPromote = CanGuildPromote()
```

Blizzard UI call (Forever, `Blizzard_Communities/GuildRoster.lua:53`):

```lua
local highestRankOrder = CanGuildPromote() and (myMemberInfo.guildRankOrder + 1) or memberRankOrder;
```

**Returns**

- **canPromote**: `boolean` - Returns 1 if the player can promote, nil if not.

## CanJoinBattlefieldAsGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if the player can join a battlefield with a group.

```lua
isTrue = CanJoinBattlefieldAsGroup()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/ArenaFrame.lua:86`):

```lua
if ( CanJoinBattlefieldAsGroup() ) then
```

**Returns**

- **isTrue**: `boolean` - returns true, if the player can join the battlefield as group

## CanMerchantRepair

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if the merchant can repair items.

```lua
canRepair = CanMerchantRepair()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:988`):

```lua
if ( CanMerchantRepair() ) then
```

**Returns**

- **canRepair**: `number` - Is 1 if the merchant can repair, nil otherwise.

## CanReplaceGuildMaster

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether you can impeach the Guild Master due to inactivity.

```lua
canReplace = CanReplaceGuildMaster()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:239`):

```lua
local canReplaceGM = CanReplaceGuildMaster();
```

**Returns**

- **canReplace**: `boolean` - true if you can replace the Guild Master.

**Patch changes**

Patch 4.3.0: Added.

## CanScanResearchSite

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2023-08-13

Returns true if the character is on a digsite.

```lua
onSite = CanScanResearchSite()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/ArchaeologyProgressBar.lua:22`):

```lua
if ( not CanScanResearchSite() ) then
```

**Returns**

- **onSite**: `boolean` - true if the player is currently on a digsite (and can use Survey), false otherwise.

**Patch changes**

Patch 5.4.0: Added.

## CanSendAuctionQuery

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Determine if a new auction house query can be sent (via QueryAuctionItems())

```lua
canQuery,canQueryAll = CanSendAuctionQuery()
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:706`):

```lua
if ( CanSendAuctionQuery("list") ) then
```

**Returns**

- **canQuery**: `boolean` - True if a normal auction house query can be made
- **canQueryAll**: `boolean` - True if a full ("getall") auction house query can be made (added in 2.3)

**Details**

- There is always a short delay (usually less than a second) after each query before another query can take place.
- Full ("getall") queries are only allowed once every ~15 minutes.

## CanShowAchievementUI

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns if the AchievementUI can be displayed.

```lua
canShow = CanShowAchievementUI()
```

Blizzard UI call (Forever, `Blizzard_Communities/GuildNews.lua:329`):

```lua
shouldShow = CanShowAchievementUI();
```

**Returns**

- **canShow**: `boolean` - `true` if the achievement data is available (and hence the AchievementUI can be displayed), `false` otherwise.

**Details**

- This function returns `false` if called while the player is logging in (but not on subsequent UI reloads).
- Achievement completion data is streamed to the client when the character logs in.
- The streaming process is indicated by `RECEIVED_ACHIEVEMENT_LIST` events and generally completes before `PLAYER_LOGIN`.

**Patch changes**

Patch 3.0.2: Added.

## CanViewGuildRecipes

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-18

__NOTOC__
Checks if the player can view specific guild recipes.

```lua
canView = CanViewGuildRecipes(skillID)
```

Blizzard UI call (Forever, `Blizzard_Communities/CommunitiesMemberList.lua:1065`):

```lua
professionHeader.AllRecipes:SetShown(CanViewGuildRecipes(professionId));
```

**Arguments**

- **skillID**: `number` - The skill ID to view recipes of. See GetGuildTradeSkillInfo on how to fetch a skill ID.

**Returns**

- **canView**: `boolean` - Returns 1 if the player can promote, nil if not.

**Details**

`QueryGuildRecipes` must be called for the API to return true. You can then use `ViewGuildRecipes` to view the guild recipes for the specific skill ID.

## CastingInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the player's currently casting spell.

```lua
name, text, texture, startTime, endTime, isTradeSkill, castID, notInterruptible, spellID = CastingInfo()
```

**Returns**

- **name**: `string` - The name of the spell.
- **text**: `string` - The name to be displayed.
- **texture**: `number` : FileID
- **startTime**: `number` - Specifies when casting began in milliseconds (corresponds to `GetTime()`*1000).
- **endTime**: `number` - Specifies when casting will end in milliseconds (corresponds to `GetTime()`*1000).
- **isTradeSkill**: `boolean`
- **castID**: `string` - e.g. "Cast-3-4479-0-1318-2053-000014AD63"
- **notInterruptible**: `boolean` - This is always nil.
- **spellID**: `number`

**Details**

- In Classic only casting information for the player is available. This API is essentially the same as `UnitCastingInfo`("player")`

**Patch changes**

Patch 1.13.2: Added.

## CastPetAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Cast the corresponding pet skill.

```lua
CastPetAction(index[, target])
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/PetActionBar.lua:231`):

```lua
CastPetAction(self:GetID());
```

**Arguments**

- **index**: `number` - pet action bar slot index, ascending from 1.
- **target**: `string?` : UnitId - The unit to cast the action on; defaults to "target".

**Patch changes**

Patch 2.0.1: Protected.

## CastShapeshiftForm

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Casts a shapeshift ability.

```lua
CastShapeshiftForm(index)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/StanceBar.lua:107`):

```lua
CastShapeshiftForm(id);
```

**Arguments**

- **index**: `number` - specifies which shapeshift form to activate or toggle; generally equivalent to the index of the form on the stance bar.

**Patch changes**

Patch 2.0.1: Protected.

## CastSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Casts a spell from the spellbook.

```lua
CastSpell(spellIndex, spellbookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:213`):

```lua
CastSpell(slot, SpellBookFrame.bookType);
```

**Arguments**

- **spellIndex**: `number` - index of the spell to cast.
- **spellbookType**: `string` - spellbook to cast the spell from; one of
* BOOKTYPE_SPELL ("spell") for player spells
* BOOKTYPE_PET ("pet") for pet abilities

**Details**

- This function cannot be used from insecure execution paths except to "cast" trade skills (e.g. Cooking, Alchemy).

**Patch changes**

Patch 2.0.1: Protected.

## CastSpellByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Casts a spell by name.

```lua
CastSpellByName(spellName[, target])
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/SpellFlyout.lua:68`):

```lua
CastSpellByName(self.spellName);
```

**Arguments**

- **name**: `string` - Name of the spell to cast, e.g. "Alchemy".
- **target**: `string?` : UnitId - The unit to cast the spell on. If omitted, "target" is assumed for spells that require a target.

**Details**

- You *can* still use this function to open trade skill windows and to summon mounts even from a tainted execution path.

**Patch changes**

Patch 2.0.1: Protected.

## ChangeActionBarPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Changes the current action bar page.

```lua
ChangeActionBarPage(actionBarPage)
```

**Arguments**

- **actionBarPage**: Numer - Which page of your action bar to switch to. Expects an integer 1-6.

**Details**

- Notifies the UI that the current action button set has been updated to the current value of the CURRENT_ACTIONBAR_PAGE global variable.
- Will cause an `ACTIONBAR_PAGE_CHANGED` event to fire only if there was actually a change (tested in 9.0.5).

## ChangeChatColor

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Updates the color for a type of chat message.

```lua
ChangeChatColor(channelname, red, green, blue)
```

Blizzard UI call (Forever, `Blizzard_ChatFrame/Mainline/ChatConfigFrame.lua:1512`):

```lua
ChangeChatColor(FCF_StripChatMsg(value), ColorPickerFrame:GetColorRGB());
```

**Arguments**

- **channelname**: `string` - Name of the channel as given in chat-cache.txt files.
- **red, blue, green**: `number` - RGB values (0-1, floats).

## ChannelBan

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Bans a player from the specified channel.

```lua
ChannelBan(channelName, playerName)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1058`):

```lua
ChannelBan(channel, player);
```

**Arguments**

- **channelName**: `string` - The name of the channel to ban on
- **playerName**: `string` - The name of the player to ban

## ChannelInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the player's currently channeling spell.

```lua
name, text, texture, startTime, endTime, isTradeSkill, notInterruptible, spellID = ChannelInfo()
```

**Returns**

- **name**: `string` - The name of the spell, or nil if no spell is being channeled.
- **text**: `string` - The name to be displayed.
- **texture**: `number` : FileID
- **startTime**: `number` - Specifies when channeling began in milliseconds (corresponds to `GetTime()`*1000).
- **endTime**: `number` - Specifies when channeling will end in milliseconds (corresponds to `GetTime()`*1000).
- **isTradeSkill**: `boolean`
- **notInterruptible**: `boolean` - This is always nil.
- **spellID**: `number`

**Details**

- In Classic only channeling information for the player is available. This API is essentially the same as `UnitChannelInfo`("player")`

**Patch changes**

Patch 1.13.2: Added.

## ChannelInvite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Invites the specified user to the channel.

```lua
ChannelInvite(channelName, playerName)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:1087`):

```lua
ChannelInvite(data, editBox:GetText());
```

**Arguments**

- **channelName**: `string` - The name of the channel to invite to
- **playerName**: `string` - The name of the player to invite

## ChannelKick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Kicks a player from the specified channel.

```lua
ChannelKick(channelName, playerName)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1044`):

```lua
ChannelKick(channel, player);
```

**Arguments**

- **channelName**: `string` - The name of the channel to kick from
- **playerName**: `string` - The name of the player to kick

## ChannelModerator

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the specified player as the channel moderator.
----
- ***Arguments***
(String channelName, String playerName)
- **channelName**: The name of the channel to set moderator status on
- **playerName**: The name of the player to set as a moderator
----
- ***Returns***
- **nil**
----
- ***Example***
- ***Result***
----
- ***Description***
 Sets player playerName as a moderator on channel channelName.

```lua
ChannelModerator(channelName, playerName)
ChannelModerator("uimods", "Sembiance");
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1002`):

```lua
ChannelModerator(channel, player);
```

## ChannelToggleAnnouncements

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Toggles the channel to display announcements either on or off.
----
- ***Arguments***
(String channelName, name)
- **channelName**: The name of the channel to toggle announcements on
----
- ***Returns***
- **nil**
----
- ***Example***
- ***Result***
----
- ***Description***
 Toggles the channel to display announcements either on or off.

```lua
ChannelToggleAnnouncements(channelName, name)
ChannelToggleAnnouncements("uimods", "uimods");
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1079`):

```lua
ChannelToggleAnnouncements(channel);
```

## ChannelUnban

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Unbans a player from the specified channel.
----
- ***Arguments***
(String channelName, String playerName)
- **channelName**: The name of the channel to remove the ban on
- **playerName**: The name of the player to unban
----
- ***Returns***
- **nil**
----
- ***Example***
- ***Result***
----
- ***Description***
 Unbans player playerName from channel channelName.

```lua
ChannelUnban(channelName, playerName)
ChannelUnban("uimods", "alexyoshi");
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1072`):

```lua
ChannelUnban(channel, player);
```

## ChannelUnmoderator

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Takes the specified user away from the moderator status.
----
- ***Arguments***
(String channelName, String playerName)
- **channelName**: The name of the channel to remove moderator status on
- **playerName**: The name of the player to remove moderator status from
----
- ***Returns***
- **nil**
----
- ***Example***
- ***Result***
----
- ***Description***
 Removes moderator status from player playerName on channel channelName.

```lua
ChannelUnmoderator(channelName, playerName)
ChannelUnmoderator("uimods", "Sembiance");
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:2873`):

```lua
ChannelUnmoderator(contextData.channelName, UnitPopupSharedUtil.GetFullPlayerName(contextData));
```

## CheckInbox

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Queries the server for mail.

```lua
CheckInbox()
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:244`):

```lua
CheckInbox();
```

**Details**

- This function requires that the mailbox window is open.
- After it is called and the inbox populated, the client's stored mailbox information can be accessed from anywhere in the world. That is, functions like `GetInboxHeaderInfo()` and `GetInboxNumItems()` may be called from anywhere. Note that only the *stored* information can be accessed -- to get current inbox info, you have to call CheckInbox() again.

## ClearOverrideBindings

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Removes all override bindings owned by a specific frame.

```lua
ClearOverrideBindings(owner)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:538`):

```lua
ClearOverrideBindings(GetHandleFrame(self));
```

**Arguments**

- **owner**: Frame - The frame to clear override bindings for.

**Details**

- The client will automatically restore overridden bindings once override bindings are cleared.

## ClearSendMail

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Clears the text and item attachments in the Send Mail tab.

```lua
ClearSendMail()
```

**Arguments**

none

**Returns**

nil

## ClickAuctionSellItemButton

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

ClickAuctionSellItemButton(frame,button,boolean) - Puts the currently 'picked up' item into the 'create auction' slot. 
In the Auction house, under 'auctions', 'create auction', there is an 'auction item' slot. This
function lets you 'drop' your currently 'picked up' item into it. AFAIK It works as long as the 
'auction' window is up (the one you get by clicking on the auctioneer).
                                      - 
Changes in 4.0
Frame: Unknown
Button: "Leftbutton","rightbutton",3,4,5  --the various mouse buttons that send the input
boolean: is the mouse button held down or not.
See Also:
- API_PickupContainerItem
- API_StartAuction
- World_of_Warcraft_API#Inventory_Functions
- World_of_Warcraft_API#Auction_Functions

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1988`):

```lua
ClickAuctionSellItemButton(self, button);
```

## ClickSendMailItemButton

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Drops or picks up an item from the cursor to the Send Mail tab.

```lua
ClickSendMailItemButton(itemIndex [, clearItem])
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1495`):

```lua
ClickSendMailItemButton(self:GetID(), button == "RightButton");
```

**Arguments**

- **itemIndex**: `number` - The index of the item (1-ATTACHMENTS_MAX_SEND(12))
- **clearItem**: `boolean?` - Clear the item already in this slot. (Done by right clicking an item)

## ClickStablePet

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Selects a stable pet.

```lua
ClickStablePet(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:58`):

```lua
ClickStablePet(1);
```

**Arguments**

- **index**: `number`

**Patch changes**

Patch 4.0.1: Removed.

## CloseAuctionHouse

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Will close the AuctionFrame if opened.

```lua
CloseAuctionHouse()
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:330`):

```lua
CloseAuctionHouse();
```

## CloseBankFrame

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

Closes the bank window.

```lua
CloseBankFrame();
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:256`):

```lua
CloseBankFrame();
```

## CloseItemText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

Close an open item text (book, plaque, etc).

```lua
CloseItemText()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:83`):

```lua
CloseItemText();
```

**Details**

Causes the ITEM_TEXT_CLOSED event to be sent.

## CloseLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Close the loot window.

```lua
CloseLoot([errNum])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:145`):

```lua
CloseLoot(showUnopenableError);
```

**Arguments**

- **errNum**: `number?` - A reason for the window closing.  Unsure whether/how the game deals with error codes passed to it.

**Details**

Pretty self-explanatory.  Unless there is some type of error, don't pass the error argument.

**Triggers events**

- `LOOT_CLOSED`

## CloseMail

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Closes the mail window.

```lua
CloseMail()
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:50`):

```lua
CloseMail();
```

## CloseMerchant

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Closes the merchant window.

```lua
CloseMerchant()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:71`):

```lua
CloseMerchant();
```

## ClosePetition

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Closes the current petition.

```lua
ClosePetition()
```

**Details**

- Triggers `PETITION_CLOSED`.

## ClosePetStables

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

Closes the pet stable window.

```lua
ClosePetStables()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/PetStable.lua:49`):

```lua
ClosePetStables();
```

## CloseSocketInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

Cancels pending gems for socketing.

```lua
CloseSocketInfo()
```

## CloseTaxiMap

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Closes the Flight Map.

```lua
CloseTaxiMap()
```

Blizzard UI call (Forever, `Blizzard_FlightMap/Blizzard_FlightMap.lua:107`):

```lua
CloseTaxiMap();
```

## CloseTrade

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-02-06

Closes the trade window.

```lua
CloseTrade()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TradeFrame.lua:40`):

```lua
CloseTrade();
```

## CloseTradeSkill

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-02-08

Closes an open trade skill window.

```lua
CloseTradeSkill()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:162`):

```lua
CloseTradeSkill();
```

## CloseTrainer

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Closes the trainer window.

```lua
CloseTrainer()
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Blizzard_TrainerUI_Bootstrap.lua:11`):

```lua
CloseTrainer();
```

## CollapseFactionHeader

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Collapse a faction header row.

```lua
CollapseFactionHeader(rowIndex)
```

**Arguments**

- **rowIndex**: `number` - The row index of the header to collapse (Specifying a non-header row can have unpredictable results). The UPDATE_FACTION event is fired after the change since faction indexes will have been shifted around.

## CollapseQuestHeader

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Expands/collapses a quest log header.

```lua
ExpandQuestHeader(index [, isAuto])
CollapseQuestHeader(index [, isAuto])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:380`):

```lua
CollapseQuestHeader(questIndex);
```

**Arguments**

- **index**: `number` - Position in the quest log from 1 at the top, including collapsed and invisible content.
- **isAuto**: `boolean` - Used when resetting the quest log to a default state.

**Details**

- Applies to all headers when the index does not point to a header, inluding out-of-range values like 0.
- Fires `QUEST_LOG_UPDATE`.  Toggle `QuestMapFrame.ignoreQuestLogUpdate` to supress the normal event handler.

**Patch changes**

Patch 7.0.3: Added *isAuto* optional argument.

## CollapseSkillHeader

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Collapses a header in the skills window.

```lua
CollapseSkillHeader(index)
```

**Arguments**

- **index**: `number` - The index of a line in the skills window, can be a header or skill line belonging to a header. Index 0 ("All") will collapse all headers.

**Patch changes**

Patch 4.0.1: Removed.

## CollapseTrainerSkillLine

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Collapses a header in the trainer window, hiding all spells below it.

```lua
CollapseTrainerSkillLine(index)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:350`):

```lua
CollapseTrainerSkillLine(id);
```

**Arguments**

- **index**: `number` - The index of a line in the trainer window (if the supplied index is not a header, an error is produced).
Index 0 ("All") will collapse all headers.
Note that indices are affected by the trainer filter, see `GetTrainerServiceTypeFilter()` and `SetTrainerServiceTypeFilter()`

**Patch changes**

Patch 4.0.1: Removed.

## CombatLog_Object_IsA

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a unit from the combat log matches a given filter.

```lua
isMatch = CombatLog_Object_IsA(unitFlags, mask)
```

**Arguments**

- **unitFlags**: `number` - UnitFlag bitfield, i.e. `sourceFlags` or `destFlags` from `COMBAT_LOG_EVENT`.
- **mask**: `number` - [COMBATLOG_FILTER](https://github.com/Gethe/wow-ui-source/blob/9.2.0/Interface/FrameXML/Constants.lua#L291) constant.

**Returns**

- **isMatch**: `boolean` - True if a bitfield in each of the four main categories matches.

**Details**

- Both of the arguments to this function must be valid Combat Log Objects. That is, for the four main categories of the UnitFlag bitfield, there must be at least one nonzero bit. Passing in a single COMBATLOG_OBJECT constant will cause the check to return false.

**Patch changes**

Patch 2.4.2: Added.

## CombatLogGetCurrentEntry

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-27

Returns the combat log entry that is currently selected by `CombatLogSetCurrentEntry()`.

```lua
local timestamp, subevent, hideCaster, sourceGUID, sourceName, sourceFlags, sourceRaidFlags, destGUID, destName, destFlags, destRaidFlags = CombatLogGetCurrentEntry();
```

**Returns**

This function's returns are identical to those of `CombatLogGetCurrentEventInfo()`. For more details see `COMBAT_LOG_EVENT`.

## CombatLogGetCurrentEventInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-23

Returns the current `COMBAT_LOG_EVENT` payload.

```lua
arg1, arg2, ... = CombatLogGetCurrentEventInfo()
```

**Returns**

- Returns a variable number of values: 11 base values and up to 13 extra values based upon the subtype of the event.

**Details**

- In the new event system for 8.0, supporting the original functionality of the `COMBAT_LOG_EVENT` event was problematic due to the "context" arguments, i.e. each argument can be interpreted differently depending on the previous arguments. The payload was subsequently moved to this function.

**Patch changes**

Patch 8.0.1: Added.

## CombatTextSetActiveUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Changes the entity for which `COMBAT_TEXT_UPDATE` events fire.

```lua
CombatTextSetActiveUnit(unit)
```

**Arguments**

- **unit**: `string` : UnitId - The the entity you want to receive notifications for.

**Details**

- The event is tied to the entity rather than the unit -- thus, if you call CombatTextSetActiveUnit("target") and then target something else, you'll get notifications for the unit you were targeting when calling the function, rather than your new target.
- Only one unit can be "active" at a time.
- The `COMBAT_TEXT_UPDATE` event is used in to provide part of Blizzard's Floating Combat Text functionality; it fires to notify of aura gains/losses and incoming damage and heals.

## CompleteQuest

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Continues the quest dialog to the reward selection step.

```lua
CompleteQuest()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:174`):

```lua
CompleteQuest();
```

**Details**

- Unlike the name would suggest, this does not finalize the completion of a quest. Instead it is called when you press the continue button, and is used to continue from the progress dialog to the completion dialog. See `GetQuestReward()` for actually completing a quest.
- If you're interested in hooking the function called when completing a quest, check out QuestRewardCompleteButton_OnClick (in FrameXML\QuestFrame.lua) instead.

## ConfirmAcceptQuest

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Accepts a quest started by a group member (e.g. escort quests).

```lua
ConfirmAcceptQuest()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:1622`):

```lua
ConfirmAcceptQuest();
```

**Details**

- Can be used after the `QUEST_ACCEPT_CONFIRM` event has fired.

## ConfirmBindOnUse

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2021-06-08

__NOTOC__
Accepts the confirmation to bind an item after attempting to loot a Bind on Pickup item (BoP) or attempting to equip a Bind on Equip item (BoE).

```lua
ConfirmBindOnUse()
```

## ConfirmBNRequestInviteFriend

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
ConfirmBNRequestInviteFriend(presenceID, [tank, heal, dps])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/QuestSession.lua:679`):

```lua
ConfirmBNRequestInviteFriend(unpack(self.confirmationArgs));
```

**Arguments**

- **presenceID**: `number`
- **tank**: `boolean?`
- **healer**: `boolean?`
- **dps**: `boolean?`

**Patch changes**

Patch 8.2.5: Added.

## ConfirmLootRoll

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Confirms a loot roll.

```lua
ConfirmLootRoll(rollID[ ,roll])
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2567`):

```lua
ConfirmLootRoll(id, rollType);
```

**Arguments**

- **rollID**: `number` - As passed by the event. (The number increases with every roll you have in a party)
- **roll**: `number` - Type of roll: (also passed by the event)
1 : Need roll
2 : Greed roll
3 : Disenchant roll

## ConfirmLootSlot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Confirms looting of a BoP item.

```lua
ConfirmLootSlot(slot)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:1472`):

```lua
ConfirmLootSlot(slot);
```

**Arguments**

- **slot**: `number` - the loot slot of a BoP loot item that is waiting for confirmation

**Details**

If the player has already clicked on a LootButton object with loot index 1, and the item is "Bind on Pickup" and awaiting confirmation, then the item will be looted and placed in the player's bags.

## ConfirmReadyCheck

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Responds to a ready check.

```lua
ConfirmReadyCheck(isReady)
```

**Arguments**

- **isReady**: `number?` - 1 if the player is ready, nil if the player is not ready

**Details**

This function is used in response to receiving a READY_CHECK event. Normally this event will display the ReadyCheckFrame dialog which will in turn call ConfirmReadyCheck in response to the user clicking the Yes or No button.

## ConvertToParty

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Converts a raid group with 5 or less members to a party.

```lua
ConvertToParty()
```

Blizzard UI call (Era, `Blizzard_UnitPopup/Classic/UnitPopupButtons_Shared.lua:495`):

```lua
ConvertToParty();
```

**Patch changes**

Patch 4.0.1: Added.

## ConvertToRaid

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
C_PartyInfo.ConvertToRaid()
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:917`):

```lua
ConvertToRaid();
```

**Details**

- Usually this will convert to raid immediately. In some cases (e.g. PartySync) the user will be prompted to confirm converting to raid, because it's potentially destructive.

**Patch changes**

Patch 8.2.5: Moved to `C_PartyInfo.ConvertToRaid()`
Patch 1.0.0: Added as `ConvertToRaid()`

## CreateFont

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-03-23

Creates a `Font` object.

```lua
fontObject = CreateFont(name)
```

Blizzard UI call (Forever, `Blizzard_SharedXML/FontableFrameMixin.lua:131`):

```lua
self.fontObject = CreateFont(tostring(self));
```

**Arguments**

- **name**: `string` - Globally-accessible name to be assigned for use as `_G["name"]`

**Returns**

- **fontObject**: `Font` - Reference to the new font object.

**Details**

- Font objects, similar to XML `Font` elements, may be used to create a common font pattern assigned to several widgets via `FontInstance:SetFontObject(fontObject)`.
  - Subsequently changing the font object will affect the text displayed on every widget it was assigned to.
- Since the new font object is created without any properties, it should be initialized via `FontInstance:SetFont(path, height [, flags])` or `Font:CopyFontObject(otherFont)`.

## CreateFrame

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-21

Creates a `Frame` object.

```lua
frame = CreateFrame(frameType [, name, parent, template, id])
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/FloatingChatFrame.lua:1992`):

```lua
local minFrame = CreateFrame("Button", chatFrame:GetName().."Minimized", FullscreenFrame, "FloatingChatFrameMinimizedTemplate");
```

**Arguments**

- **frameType**: `string` - Type of the frame; e.g. "Frame" or "Button".
- **name**: `string?` - Globally accessible name to assign to the frame, or `nil` for an anonymous frame.
- **parent**: `Frame?` - Parent object to assign to the frame, or `nil` to be parentless; cannot be a string. Can also be set with `Region:SetParent()`
- **template**: `string?` - Comma-delimited list of virtual XML templates to inherit; see also a [complete list](https://github.com/Ketho/BlizzardInterfaceResources/blob/mainline/Resources/Templates.lua) of FrameXML templates.
- **id**: `number?` - ID to assign to the frame. Can also be set with `Frame:SetID()`

**Returns**

- **frame**: `Frame` - The created Frame object or one of the other frame type objects.

**Details**

- Fires the frame's `OnLoad` script, if it has one from an inherited template.
- Frames cannot be deleted or garbage collected, so it may be preferable to `CreateFramePool` them.
- Intrinsic frames may also be used.

**Patch changes**

Patch 2.0.1: The fourth argument, *inheritFrame*, now accepts comma-separated values.
Patch 1.11.0: Added fourth argument, *inheritFrame*.
Patch 1.10.0: Added.

## CreateMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Creates a macro.

```lua
macroId = CreateMacro(name, iconFileID [, body, perCharacter])
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroIconSelector.lua:109`):

```lua
index = CreateMacro(text, iconTexture, nil, isCharacterMacro) - macroFrame.macroBase;
```

**Arguments**

- **name**: `string` - The name of the macro to be displayed in the UI. The current UI imposes a 16-character limit.
- **iconFileID**: `number,string` - A FileID or string identifying the icon texture to use. The available icons can be retrieved by calling `GetMacroIcons()` and `GetMacroItemIcons()`; other textures inside `Interface\ICONS` may also be used.
- **body**: `string?` - The macro commands to be executed. If this string is longer than 255 characters, only the first 255 will be saved.
- **perCharacter**: `boolean?` - true to create a per-character macro, nil to create a general macro available to all characters.

**Returns**

- **macroId**: `number` - The 1-based index of the newly-created macro, as displayed in the "Create Macros" UI.

**Details**

- This function will generate an error if the maximum macros of the specified kind already exist (120 for per account and 18 for per character).
- It is possible to create macros with duplicate names. You should enumerate the current macros using GetNumMacros() and GetMacroInfo(macroId) to ensure that your new macro name doesn't already exist. Macros with duplicate names can be used in most situations, but the behavior of macro functions that retrieve a macro by name is undefined when multiple macros of that name exist.

**Patch changes**

Patch 3.0.2: Macros are now saved on the server by default. The positions of `perCharacter` and `localStore` arguments were switched.
Patch 2.0.1: Now protected while in combat.

## CursorCanGoInSlot

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
True if the item held by the cursor can be equipped in the specified (equipment) inventory slot.

```lua
fitsInSlot = CursorCanGoInSlot(invSlot)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:2559`):

```lua
if ( CursorCanGoInSlot(self:GetID()) ) then
```

**Arguments**

- **invSlot**: `number` : inventorySlotId - Inventory slot to query

**Returns**

- **fitsInSlot**: `boolean` - 1 if the thing currently on the cursor can go into the specified slot, nil otherwise.

