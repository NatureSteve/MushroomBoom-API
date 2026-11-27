# Wowpedia notes: Q

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## QueryAuctionItems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-05-03

Queries the server for information about current auctions, only when `CanSendAuctionQuery()` is true.

```lua
QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, getAll, exactMatch, filterData)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:616`):

```lua
QueryAuctionItems(text, minLevel, maxLevel, page, usable, rarity, false, exactMatch, filterData);
```

**Arguments**

- **text**: `string` -  A part of the item's name, or an empty string; limited to 63 bytes.
- **minLevel**: `number?` - Minimum usable level requirement for items
- **maxLevel**: `number?` - Maximum usable level requirement for items
- **page**: `number` -  What page in the auctionhouse this shows up. Note that pages start at 0.
- **usable**: `boolean` - Restricts items to those usable by the current character.
- **rarity**: `Enum.ItemQuality?` - Restricts the quality of the items found.
- **getAll**: `boolean` - Download the entire auction house as one single page; see other details below.
- **exactMatch**: `boolean` - Will only items whose whole name is the same as searchString be found.
- **filterData**: `table?`

| Field | Type | Description |
|---|---|---|
| classID | `number` | ItemType |
| subClassID | `number?` | Depends on the ItemType |
| inventoryType | `Enum.InventoryType?` |  |

**Details**

- Queries appear to be throttled at 0.3 seconds normally, or 15 minutes with *getAll* mode.  The return values from `CanSendAuctionQuery()` indicate when each mode is permitted.
- *getAll* mode might disconnect players with low bandwidth. Also see relevant details on client-to-server traffic in `GetAuctionItemInfo()`
- *text* longer than 63 bytes might disconnect the player.
- If any of the entered arguments is of the wrong type, the search assumes a nil value.
- No effect if the auction house window is not open.

 In 4.0.1, *getAll* mode only fetches up to 42554 items.  This is usually adequate, but high-population realms might have more.

**Patch changes**

Patch 8.3.0: Removed, replaced with `C_AuctionHouse.SendBrowseQuery()` and `C_AuctionHouse.ReplicateItems()`.
Patch 7.0.3: Replaced *invType*, *class* and *subclass* with *filterData*; shifting other arguments to earlier positions.
Patch 2.3.0: Added *getAll* argument.

## QuestChooseRewardError

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Throws an error when the quest reward method doesn't work.

```lua
QuestChooseRewardError()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:159`):

```lua
QuestChooseRewardError();
```

**Details**

- Fires a UI_ERROR_MESSAGE `ERR_QUEST_MUST_CHOOSE` error.

## QuestGetAutoAccept

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Returns whether the last-offered quest was automatically accepted.

```lua
isAutoAccepted = QuestGetAutoAccept()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:55`):

```lua
if ( QuestGetAutoAccept() and QuestIsFromAreaTrigger()) then
```

**Returns**

- **isAutoAccept**: `boolean` - 1 if the last-offered quest was automatically accepted; nil if the player has to accept it using `AcceptQuest()`.

**Details**

- Automatically-accepted quests are common in starting areas since Patch 3.3.0: simply opening the quest description is sufficient to accept the quest.

**Patch changes**

- Added in Patch 3.3.0

## QuestIsDaily

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the offered quest is a daily quest.

```lua
isDaily = QuestIsDaily()
```

**Returns**

- **isDaily**: `boolean` - 1 if the offered quest is a daily, nil otherwise

**Patch changes**

- Added in Patch 3.3.3.

## QuestIsWeekly

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-08-13

Returns true if the offered quest is a weekly quest.

```lua
isWeekly = QuestIsWeekly()
```

**Returns**

- **isWeekly**: `boolean`

**Patch changes**

Patch 3.3.3: Added.

## QuestLogPushQuest

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-03-16

__NOTOC__
Shares the current quest in the quest log with other players.

```lua
QuestLogPushQuest()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1201`):

```lua
QuestLogPushQuest(GetQuestIndexForWatch(arg1));
```

**Details**

The system only attempts to push the quest to grouped players and will fail if a recipient does not qualify for the quest (too low level or hasn't completed prior chain-quests), currently is on the quest or has already completed it.

## QuestPOIGetIconInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Returns WorldMap POI icon information for the given quest.

```lua
completed, posX, posY, objective = QuestPOIGetIconInfo(questId)
```

**Arguments**

- **questId**: `number` - you can get this from the quest link or from GetQuestLogTitle(questLogIndex).

**Returns**

- **completed**: `boolean` - is the quest completed (the icon is a question mark).
- **posX**: `number` (between 0 and 1 inclusive) - the X position where the icon is shown on the map.
- **posY**: `number` (between 0 and 1 inclusive) - the Y position where the icon is shown on the map.
- **objective**: `number` - which is sometimes negative and doesn't appear to have anything to do with the quest's actual objectives.

