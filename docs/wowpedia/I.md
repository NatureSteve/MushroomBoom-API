# Wowpedia notes: I

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## InActiveBattlefield

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns whether you are currently in a battleground/battlefield.

```lua
inBattlefield = InActiveBattlefield()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/UnitPositionFrameTemplates.lua:277`):

```lua
local overridePartyType = (InActiveBattlefield() and IsInRaid() and IsInGroup(LE_PARTY_CATEGORY_HOME)) and LE_PARTY_CATEGORY_HOME or nil;
```

**Returns**

- **inBattlefield**: `boolean` - true if the player is in an active battlefield, false otherwise.

**Patch changes**

Patch 5.1.0: Added.

## InboxItemCanDelete

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if a message can be deleted, false if it can be returned to sender.

```lua
canDelete = InboxItemCanDelete(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:399`):

```lua
if ( InboxItemCanDelete(index) ) then
```

**Arguments**

- **index**: `number` - the index of the message (1 is the first message)

**Returns**

- **canDelete**: Flag - false if a mailed item or money is returnable, true otherwise.

**Details**

InboxItemCanDelete() is used by Blizzard's MailFrame.lua to determine whether a mail message is returnable, and thus whether it should put a "Return" button on the message frame or a "Delete" button.  This is true when the message has been sent by the Auction House or an NPC, or has been bounced back (returned) from a player character.  It will be false when it is an original message from a player character.

This function should not be confused with whether DeleteInboxItem will succeed or not; despite its name, InboxItemCanDelete is not checking for whether you are allowed to delete a message.  For safety, assume that DeleteInboxItem will succeed whenever it is passed a valid index, regardless of whether the message contains any item or money.  It is Blizzard's MailFrame.lua that provides confirmation boxes for deleting messages that still have an item or money attached.

## InCombatLockdown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the combat lockdown restrictions are active.

```lua
inLockdown = InCombatLockdown()
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:384`):

```lua
handle = FrameHandleMapper(not InCombatLockdown(), relativeFrame);
```

**Returns**

- **inLockdown**: `boolean` - true if lockdown restrictions are currently in effect, false otherwise.

**Details**

- Combat lockdown begins *after* the `PLAYER_REGEN_DISABLED` event fires, and ends *before* the `PLAYER_REGEN_ENABLED` event fires.

## InGuildParty

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns whether or not you are in a guild party.
    - Usage***:

```lua
inGroup, numGuildPresent, numGuildRequired, xpMultiplier = InGuildParty()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/InstanceDifficulty.lua:221`):

```lua
local _, numGuildPresent, numGuildRequired, xpMultiplier = InGuildParty();
```

**Arguments**

None

**Returns**

- **inGroup**: `boolean` - True if you are in a valid guild group, otherwise false.
- **numGuildPresent**: `number` - The number of guild members currently in the group.
- **numGuildRequired**: `number` - The total number of members required to make the group into a guild group.
- **xpMultiplier**: `number` - The amount to multiply the Guild Experience by.

## InRepairMode

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the cursor is in repair mode.

```lua
inRepairMode = InRepairMode()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/CharacterFrame.lua:421`):

```lua
local isInRepairMode = InRepairMode();
```

**Returns**

- **inRepairMode `boolean`**

## IsAchievementEligible

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Indicates whether the specified achievement is eligible to be completed.

```lua
eligible = IsAchievementEligible(achievementID)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AchievementObjectiveTracker.lua:182`):

```lua
local colorStyle = (not timerFailed and IsAchievementEligible(achievementID)) and OBJECTIVE_TRACKER_COLOR["Normal"] or OBJECTIVE_TRACKER_COLOR["Failed"];
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to query.

**Returns**

- **eligible**: `boolean`

**Details**

- This function is used in the watch frame to determine whether a tracked achievement should be shown in red text (not eligible) or normal colors (eligible).

**Patch changes**

Patch 4.0.1: Added.

## IsActionInRange

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified action is in range.

```lua
inRange = IsActionInRange(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - The action slot to test.

**Returns**

- **inRange**: `boolean` - nil if the slot has no action, or if the action cannot be used on the current target, or if range does not apply; false if the action is out of range, and true otherwise.

**Patch changes**

Patch 6.0.2: Return values are now true/false instead of 1/0

## IsActiveBattlefieldArena

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player is inside a (rated) arena.

```lua
isArena, isRegistered = IsActiveBattlefieldArena()
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:64`):

```lua
local isArena, isRanked = IsActiveBattlefieldArena();
```

**Returns**

- **isArena**: `boolean` - If the player is inside an arena.
- **isRegistered**: `boolean` - If the player is playing a rated arena match.

**Details**

- If you are in waiting room and/or countdown is going on, it will return false.

## IsAllowedToUserTeleport

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player can teleport to/from an LFG instance.

```lua
allowedToTeleport = IsAllowedToUserTeleport()
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Shared/LFGUtilShared.lua:66`):

```lua
if IsAllowedToUserTeleport() then
```

**Returns**

- **allowedToTeleport**: `boolean` - true if the player can teleport to/from an LFG instance, false otherwise.

**Details**

- The player cannot teleport out of the solo scenarios introduced in Patch 5.2.

**Patch changes**

Patch 5.2.0: Added.

## IsAttackAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if an action is the "Auto Attack" action.

```lua
isAttack = IsAttackAction(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - The action slot to test.

**Returns**

- **isAttack**: Flag - nil if the specified slot is not an attack action, or is empty. 1 if the slot is an attack action and should flash red during combat.

## IsAttackSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if a spellbook item is the "Auto Attack" spell.

```lua
isAttack = IsAttackSpell(spellName)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:108`):

```lua
IsAttackSpell(spellName) = C_Spell.IsAutoAttackSpell(spellIdentifier)
```

**Arguments**

- **spellName**: `string` - The spell name to test.

**Returns**

- **isAttack**: Flag - Returns 1 if the spell is the "Attack" spell, nil otherwise

## IsAuctionSortReversed

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Returns the sorting for a column on the auction house display.
----
- ***Arguments***
(String type, String sort)
- **type**: One of the following:
    - **"list"**: An item up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: An item the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: An item the player has up for auction, the "Auctions" tab in the dialog.
- **sort**: One of the following:
    - **"quality"**: The rarity of the item.
    - **"level"**: The minimum required level (if any).  Only applies to "Browse" and "Bids" tabs.
    - **"status"**: On the "Browse" tab, this is the "Seller" column.  On the "Bids" tab it is the "Bid Status" column.  On the "Auctions" tab it is the "High Bidder" column.
    - **"duration"**: The amount of time left in the auction
    - **"bid"**: An item the player has up for auction, the "Auctions" tab in the dialog.
    - **"name"**: The name of the item.  Only applies to "Browse" and "Bids" tabs.  This is normally not shown as a separate sortable column (but is enabled with the AuctionSort adddon).
    - **"buyout"**: An item the player has up for auction, the "Auctions" tab in the dialog.  This is normally not shown as a separate sortable column (but is enabled with the AuctionSort adddon).  SEE RESULTS NOTE BELOW.
----
- ***Returns***
1 or nil
SEE RESULT NOTE BELOW.
- **1**: The auction list is sorted by this column.
- **nil**: The auction list is not sorted by this column.
----
- ***Example***
- ***Result***
The value of the sort is now stored in "sorted".
----
- ***Details***
 The return values correspond to the arrows displayed.  An up arrow means IsAuctionSortReversed ==1.  A down arrow means IsAuctionSortReversed== nil.
 Two important notes.  First, this does NOT tell you how the auction list is actually sorted.  For example, if you sort by Lvl (reverse) and then sort by Seller, IsAuctionSortReversed("list", "level") will still return 1.  This is true even though the sorting on Seller has overriden the sorting on Lvl.  Second, the sorting returned by IsAuctionSortReversed(..., "buyout") is OPPOSITE of how it should be.
 See also: SortAuctionItems(type, sort)

```lua
sorted = IsAuctionSortReversed(type, sort)
sorted = IsAuctionSortReversed("list", "bid");
```

## IsAutoRepeatAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if an action is currently auto-repeating (e.g. Shoot for wand and Auto Shot for Hunters).

```lua
isRepeating = IsAutoRepeatAction(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - The action slot to query.

**Returns**

- **isRepeating**: `boolean` - true if the action in the slot is currently auto-repeating, false if it is not auto-repeating or the slot is empty.

## IsConsumableAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if an action is a consumable, i.e. it has a count.

```lua
isTrue = IsConsumableAction(slotID)
```

**Arguments**

<big>**Arguments**</big>
- **slotID - ActionSlot**: The tested action slot.

<big>**Returns**</big>
- **isTrue - Boolean**
* True if the action in the specified slot is linked to a consumable, e.g. a potion action.
* False if the action is not consumable or if the action is empty.

**Details**

- Most consumable actions have a small number displayed in the bottom right corner of their action icon.
- However, in Classic, spells requiring a reagent may return true to **IsConsumableAction()** but false to both `IsItemAction` and `IsStackableAction`; such spells *do not* display a number.

- [This statement may be out of date] Currently thrown weapons show up with a count of 1. In WoW 2.0 throwing weapons have durability and can be repaired, so this is likely a bug.

## IsConsumableItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns whether an item is consumed when used.

```lua
isConsumable = IsConsumableItem(itemID or itemLink or itemName)
```

**Arguments**

- **item**: Mixed - An item ID (number), item link or item name (string) to query

**Returns**

- **isConsumable**: `boolean` - 1 if the item is consumed when used, nil otherwise

## IsCorruptedItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
isCorruptedItem = IsCorruptedItem(itemID or name or itemlink)
```

**Arguments**

- **itemID|"name"|"itemlink"**: number|string

**Returns**

- **isCorruptedItem**: `boolean`

**Patch changes**

Patch 8.3.0: Added.

## IsCurrentAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified action is currently being used.

```lua
isCurrent = IsCurrentAction(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - action slot ID to query.

**Returns**

- **isCurrent**: `boolean` - 1 if the action in the slot is currently executing, nil otherwise.

## IsCurrentSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified spell ID is currently being casted or queued.
If spell is current then action bar indicates its slot with highlighted frame.

```lua
isCurrent = IsCurrentSpell(spellID)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:115`):

```lua
IsCurrentSpell(spellID/name) = C_Spell.IsCurrentSpell(spellIdentifier)
```

**Arguments**

- **spellID**: `number` - spell ID to query.

**Returns**

- **isCurrent**: `boolean` - true if currently being casted or queued, false otherwise.

## IsEquippableItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if an item is equipable by the player.

```lua
result = IsEquippableItem(itemId or itemName or itemLink)
```

**Arguments**

(itemId or "itemName" or "itemLink")

- **itemId**: `number` - The numeric ID of the item. ie. 12345
- **itemName**: `string` - The Name of the Item, e.g. "Heavy Silk Bandage"
- **itemLink**: `string` - The itemLink, when Shift-Clicking items.

**Returns**

- **result**: 1 if equip-able, nil otherwise.

## IsEquippedAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified action slot is an equipped item.

```lua
isEquipped = IsEquippedAction(slotID)
```

**Arguments**

- **slotID**: `number` (actionSlot) : Action slot to query.

**Returns**

- **isEquipped**: `boolean` - true if the specified action slot contains a currently equipped item, false otherwise.

## IsEquippedItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Determines if an item is equipped.

```lua
isEquipped = IsEquippedItem(itemID or itemName)
```

**Arguments**

- **itemId**: `number` - identifier for each unique item
- **itemname**: `string` - localized name of an item

**Returns**

- **isEquipped**: `boolean` - is item equipped

## IsEquippedItemType

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if an item of a given type is equipped.

```lua
isEquipped = IsEquippedItemType(type)
```

**Arguments**

- **type**: `string` (ItemType) - any valid inventory type, item class, or item subclass

**Returns**

- **isEquipped**: `boolean` - is an item of the given type equipped

## IsFactionInactive

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified faction is marked inactive.

```lua
inactive = IsFactionInactive(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:112`):

```lua
if ( IsFactionInactive(factionIndex) ) then
```

**Arguments**

- **index**: `number` - index of the faction within the faction list, ascending from 1.

**Returns**

- **inactive**: `boolean` - 1 if the faction is flagged as inactive, nil otherwise.

**Patch changes**

Patch 1.10.0: Added.

## IsFishingLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
This function is only for determining if the loot window is related to fishing.

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:138`):

```lua
elseif IsFishingLoot() then
```

**Returns**

- **isTrue**: `boolean` - is it true

## IsGlyphFlagSet

**Versions:** MoP `[----M]` · Wowpedia page edited 2020-04-04

__NOTOC__
Returns the information about glyphs

```lua
flag = IsGlyphFlagSet(filter)
```

Blizzard UI call (Era, `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:81`):

```lua
local known = IsGlyphFlagSet(GLYPH_FILTER_KNOWN);
```

**Arguments**

- **filter**: Integer - Index of filter index ( 1 = Primal, 2 = Major, 4 = Minor, 8 = Known, 16 = Unknown )

**Returns**

- **flag**: Boolean - Whether the selected filter has been activated or not

## IsGMClient

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2010-10-25

Returns true if the client downloaded has the GM MPQs attached, returns false otherwise.

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:1475`):

```lua
local isGMClient = IsGMClient();
```

## IsGUIDInGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-07-11

Returns whether or not the unit with the given GUID is in your group.

```lua
inGroup = IsGUIDInGroup(UnitGUID, [groupType])
```

**Arguments**

- **guid**: `WOWGUID`
- **groupType**: `number?`

**Returns**

- **inGroup**: `bool` - True if the given GUID is in your group, considering groupType if provided, otherwise false.

## IsInCinematicScene

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-04

Returns true during in-game cinematics/cutscenes involving NPC actors and scenescripts.

```lua
inCinematicScene = IsInCinematicScene()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Shared/CinematicFrame.lua:123`):

```lua
elseif ( IsInCinematicScene() ) then
```

**Returns**

- **inCinematicScene**: `boolean`

## IsInGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-10

Returns true if the player is in a group.

```lua
inGroup = IsInGroup([groupType])
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:2767`):

```lua
local isPartyLeader = not IsInGroup(LE_PARTY_CATEGORY_HOME) or UnitIsGroupLeader("player", LE_PARTY_CATEGORY_HOME);
```

**Arguments**

- **groupType**: `number?` - If omitted, checks if you're in any type of group.

**Returns**

- **inGroup**: `boolean` - Returns true if the player is in the `groupType` group if specified, or in any type of group.

**Details**

It is possible for a character to belong to a *home* group at the same time they are in an *instance* group (LFR or Flex). To distinguish between a party and a raid, use `IsInRaid()`.

**Patch changes**

Patch 5.0.4: Added `groupType` argument.

## IsInGuildGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-06-15

Returns whether or not you are in a guild party.

```lua
inGuildGroup = IsInGuildGroup()
```

**Arguments**

None

**Returns**

- **inGuildGroup**: `boolean` - True if you are in a valid guild group, otherwise false.

## IsInLFGDungeon

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-01

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/LFGFrame.lua:299`):

```lua
if ( not IsInLFGDungeon() ) then
```

**Returns**

====== isInLFDInstance ======
- boolean - Whether the player is in a LFD instance; nil otherwise.

## IsInRaid

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2024-01-04

Returns true if the player is in a raid.

```lua
isInRaid = IsInRaid([groupType])
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Mainline/Blizzard_CompactRaidFrameManager.lua:604`):

```lua
local isRaid = IsInRaid();
```

**Arguments**

- **groupType**: `number?` - To check for a specific type of group, provide one of:
* LE_PARTY_CATEGORY_HOME : checks for home-realm parties.
* LE_PARTY_CATEGORY_INSTANCE : checks for instance-specific groups.

**Returns**

- **isInRaid**: `boolean` - true if the player is currently in a `groupType` raid group (if `groupType` was not specified, true if in any type of raid), false otherwise

**Details**

This returns true in arenas if groupType is LE_PARTY_CATEGORY_INSTANCE or is unspecified.

**Patch changes**

Patch 5.0.4: Added.

## IsInventoryItemLocked

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns whether an inventory item is locked, usually as it awaits pending action.
----
- ***Arguments***
- **slotId**: `number` - The slot ID used to refer to that slot in the other GetInventory functions.
- ***Returns***
- **isLocked**: `boolean` - 1 if the slot is locked, nil otherwise
----
Notes
- PickupInventoryItem on an empty slot will not lock that slot.
- PickupInventoryItem on the ammo slot will not lock that slot.

```lua
isLocked = IsInventoryItemLocked(slotId)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/PaperDollFrame.lua:2244`):

```lua
SetItemButtonDesaturated(self, IsInventoryItemLocked(self:GetID()));
```

## IsItemInRange

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-10-18

Returns whether the item is in usable range of the unit.

```lua
inRange = IsItemInRange(item [, unit])
```

**Arguments**

- **item**: `number,string` :  - If using an item name, requires the item to be in your inventory. Item IDs and links don't have this requirement.
- **unit**: `string?` : UnitId - Defaults to "target"

**Returns**

- **inRange**: `boolean` - Whether the item is in range; Returns `nil` if there is no unit targeted or the item ID is invalid.

**Patch changes**

Patch 2.0.1: Added.

## IsLFGComplete

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether you have currently finished a Dungeon Finder instance.

```lua
isComplete = IsLFGComplete()
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Shared/LFGUtilShared.lua:6`):

```lua
if ( IsPartyLFG() and not IsLFGComplete() ) then
```

**Returns**

- **isComplete**: `boolean`

frame|right|[ConfirmOrLeaveLFGParty](https://www.townlong-yak.com/framexml/go/ConfirmOrLeaveLFGParty)

**Patch changes**

Patch 5.1.0: Added (PTR [5.1.0.16139](https://github.com/tekkub/wow-ui-source/commit/248d2d6e32fa516b4a36b3d8fcf5324a126872ff#L58R4097))

## IsModifiedClick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the modifier key needed for an an action is pressed.

```lua
isHeld = IsModifiedClick([action])
```

Blizzard UI call (Forever, `Blizzard_AzeriteEssenceUI/Blizzard_AzeriteEssenceUI.lua:617`):

```lua
local linkedToChat = IsModifiedClick("CHATLINK") and HandleModifiedItemClick(C_AzeriteEssence.GetEssenceHyperlink(button.essenceID, button.rank));
```

**Arguments**

- **action**: `string?` - The action to check for. Actions defined by Blizzard:
 AUTOLOOTTOGGLE, CHATLINK, COMPAREITEMS, DRESSUP, FOCUSCAST, OPENALLBAGS, PICKUPACTION, QUESTWATCHTOGGLE, SELFCAST, SHOWITEMFLYOUT, SOCKETITEM, SPLITSTACK, STICKYCAMERA, TOKENWATCHTOGGLE

**Returns**

- **isHeld**: `boolean` - true if the modifier is being held, false otherwise

**Details**

Despite the name, this function does not have anything to do with mouse buttons and can be used at any time to check the state of a modifier key; it is not limited to use in click-related scripts.

This function can be called with no argument to check whether *any* modifier key is pressed; in this case it behaves just like `IsModifierKeyDown`.

**Patch changes**

Patch 2.2.0: Added.

## IsMouselooking

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player is currently in mouselook mode.

```lua
IsMouselooking()
```

**Returns**

*true* if mouselook mode is active, *false* otherwise

**Details**

In 1.10, a Mouselook mode was added to the UI.

## IsPassiveSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified spell is a passive ability.

```lua
isPassive = IsPassiveSpell(spellId or index, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:303`):

```lua
local isPassive = IsPassiveSpell(slot, SpellBookFrame.bookType);
```

**Arguments**

- **spellId**: `number` - spell ID to query.

- **index**: `number` - spellbook slot index, ascending from 1.
- **bookType**: `string` - Either **BOOKTYPE_SPELL** ("spell") or **BOOKTYPE_PET** ("pet"). "spell" is linked to your General Spellbook tab.

**Returns**

- **isPassive**: Flag : 1 if the spell is passive, nil otherwise.

**Details**

With my Human Paladin, here are the "spells" I found to be Passive:
 Block (Passive)
 Diplomacy (Racial Passive)
 Dodge (Passive)
 Mace Specialization (Passive)
 Parry (Passive)
 Sword Specialization (Passive)
 The Human Spirit  (Racial Passive)

## IsPetAttackActive

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the pet is currently auto attacking.

```lua
isActive = IsPetAttackActive()
```

**Returns**

- **isActive**: `boolean`

## IsPlayerAttacking

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-27

Returns if the player is melee attacking the specified unit.

```lua
isAttacking = IsPlayerAttacking(unit)
```

**Arguments**

- **unit**: `string` : UnitId

**Returns**

- **isAttacking**: `boolean`

## IsPlayerNeutral

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player is currently neutral (vs Alliance/Horde).

```lua
isNeutral = IsPlayerNeutral()
```

**Returns**

- **isNeutral**: `boolean` - true if the player has not yet selected a faction, false otherwise.

**Details**

- Pandaren are neutral while on the Wandering Isle.

**Patch changes**

Patch 5.0.4: Added.

## IsPlayerSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player has learned a particular spell.

```lua
isKnown = IsPlayerSpell(spellID)
```

**Arguments**

- **spellID**: `number` - Spell ID of the spell to query, e.g. 1953 for Blink.

**Returns**

- **isKnown**: `boolean` - true if the player can cast this spell (or a different spell that overrides this spell), false otherwise.

**Details**

- Spells can be permanently or temporarily overridden by other spells as a result of procs, talents, or other spell mechanics, e.g.
  - Moonfire is overriden by Sunfire while in Solar Eclipse
  - Trap Launcher replaces trap spells by ranged variants
  - Nether Tempest replaces a permanent base spell Mage Bomb
  - Chakra replaces Holy Word: Chastise with different spells
- Querying the base (replaced) spell will also return true if any of its overrides are currently active.
- Querying an overriding spell may or may not return true even if that spell is currently known, depending on the particular spell.

**Patch changes**

Patch 5.0.4: Added.

## IsQuestCompletable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the displayed quest at a quest giver can be completed.

```lua
isQuestCompletable = IsQuestCompletable()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:218`):

```lua
if ( IsQuestCompletable() ) then
```

**Returns**

- **isQuestCompletable**: `boolean`

## IsQuestComplete

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns whether the supplied quest in the quest log is complete.

```lua
isComplete = IsQuestComplete(questID)
```

Blizzard UI call (Era, `Blizzard_SharedMapDataProviders/QuestDataProvider.lua:139`):

```lua
local isComplete = IsQuestComplete(questID);
```

**Arguments**

- **questID**: `number` - The ID of the quest.

**Returns**

- **isComplete**: `boolean` - true if the quest is both in the quest log and is complete, false otherwise.

**Details**

- This function will only return true if the questID corresponds to a quest in the player's log.  If the player has already completed the quest, this will return false.
- This can return true even when the "isComplete" return of `GetQuestLogTitle` returns false, if the quest in question has no objectives to complete.

## IsQuestHardWatched

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-11

Returns the watchType associated with a given quest.

```lua
watchType = C_QuestLog.GetQuestWatchType(questID)
```

**Arguments**

- **questID**: `number`

**Returns**

- **watchType**: `Enum.QuestWatchType?`

**Patch changes**

Patch 9.0.1: Added.

## IsQuestWatched

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-11

Returns the watchType associated with a given quest.

```lua
watchType = C_QuestLog.GetQuestWatchType(questID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:103`):

```lua
if (not IsQuestWatched(questIndex)) then
```

**Arguments**

- **questID**: `number`

**Returns**

- **watchType**: `Enum.QuestWatchType?`

**Patch changes**

Patch 9.0.1: Added.

## IsRatedBattleground

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
isRatedBattleground = C_PvP.IsRatedBattleground()
```

**Returns**

- **isRatedBattleground**: `boolean`

**Patch changes**

Patch 8.2.0: Moved to `C_PvP.IsRatedBattleground`. The previous alias is deprecated. [https://www.townlong-yak.com/framexml/live/Blizzard_Deprecated/Deprecated_8_2_0.lua#9]
Patch 4.0.1: Added as `IsRatedBattleground`.

## IsRecognizedName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-11

Returns true if a given character name is recognized by the client.

```lua
isRecognized = IsRecognizedName(text, includeBitfield, excludeBitfield)
```

**Arguments**

- **text**: `string` - Name of the character to test.
- **includeBitfield**: `number` - Bitfield of filters that the name must match at least one of.
- **excludeBitfield**: `number` - Bitfield of filters that the name must not match any of.

**Returns**

- **isRecognized**: `boolean` - `true` if the character name is recognized by the client and passes the requested filters.

**Details**

- This function may return false for some filters if the player enters, exits, and re-enters the local area of interest of the tested character name.
- When testing character names that are on the same Battle.net account, the character name must not include any realm identifier if the currently logged in character is on the same realm.

## issecure

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the current execution path is secure.

```lua
secure = issecure()
```

Blizzard UI call (Forever, `Blizzard_NamePlates/Blizzard_NamePlates.lua:113`):

```lua
local namePlateFrameBase = C_NamePlate.GetNamePlateForUnit(namePlateUnitToken, issecure());
```

**Returns**

- **secure**: `boolean` - true if the current path is secure (and able to call protected functions), false otherwise.

**Details**

- This function will return `false` if called from any (insecure) addon code.
- Certain API functions (and FrameXML functions that check this function's return value) cannot be called from tainted execution paths.

## issecurevariable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified variable is secure.

```lua
isSecure, taint = issecurevariable([table,] variable)
```

**Arguments**

- **table**: `table?` - table to check the the key in; if omitted, defaults to the globals table (`_G`).
- **variable**: `string` - string key to check the taint of. Numbers will be converted to a string; other types will throw an error.

**Returns**

- **isSecure**: `boolean` - true if the `table[variable]` key is secure, false if it is tainted.
- **taint**: `string?` - name of the addon that tainted the table field; an empty string if tainted by a macro; nil if secure.

**Details**

- Also returns `true, nil` for keys that have never been used/defined, because nothing has tainted them yet.
- If `table[variable] == nil`, and table has a metatable with `__index`, this function will return whether the metatable's `__index[varible]` is tainted. You must remove the metatable to check whether `table[variable]` itself is tainted.
- Cannot be used to check taint of local variables, or non-string table keys.

## IsSpellClassOrSpec

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a given spell is specific to a specialization and/or class.

```lua
spec, class = IsSpellClassOrSpec(spellName or spellIndex, bookType)
```

**Arguments**

- **spellname**: `string` - name of the spell currently known by the player.
or
- **spellIndex**: `number` - spell book slot index, ascending from 1.
- **bookType**: `string` - spell book type, e.g. BOOKTYPE_SPELL ("spell") for player's spell book.

**Returns**

- **spec**: `string` - name of the specialization the spell is exclusive to, nil if not a specialization-granted spell.
- **class**: `string` - name of the class the spell is exclusive to, nil if not a class ability.

**Patch changes**

Patch 5.0.4: Added.

## IsSpellInRange

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-14

Returns 1 if the player is in range to use the specified spell on the target unit, 0 otherwise.

```lua
inRange = IsSpellInRange(spellName, unit)
= IsSpellInRange(index, bookType, unit)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:46`):

```lua
IsSpellInRange(spellID/name) C_Spell.IsSpellInRange(spellIdentifier)
```

**Arguments**

- **spellName**: `string` - The localized spell name. The player must know the spell.
- **unit**: `string` : UnitId - The unit to use as a target for the spell.

| Spellbook args &nbsp; |
|---|
|  |

**Returns**

- **inRange**: `number?` - `1` if the target is in range of the spell, `0` if the target is not in range of the spell, `nil` if the provided arguments were invalid or inapplicable.

**Details**

- This takes into account talents, and can be used to determine the approximate distance to your raid members.
- The function returns `nil` if:
  - The spell cannot be cast on the unit. i.e. Frostbolt on a friendly unit, or Heal on an hostile unit (such as a mind-controlled raid member)
  - If the unit is not 'visible' (per `UnitIsVisible`) or does not exist (per `UnitExists`)
  - The current player does not know this spell (so you cannot use 'Heal' to test 40 yard range for anyone other than a priest)
  - The spell can only be cast on the player (i.e. a self-buff such as Mage Armor or Barkskin)

## IsSpellKnown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns whether the player (or pet) knows the given spell.

```lua
isKnown = IsSpellKnown(spellID [, isPetSpell])
```

**Arguments**

- **spellID**: `number` - the spell ID number
- **isPetSpell**: `boolean?` - if true, will check if the currently active pet knows the spell; if false or omitted, will check if the player knows the spell

**Returns**

- **isKnown**: `boolean` - whether the player (or pet) knows the given spell

**Details**

- Returns false if querying a spell that has "replaced" a known spell, which returns true whether or not it's replaced (i.e. Retribution's Templar's Verdict (85256) will always be true and Final Verdict (336872) will be false whether or not you have the related legendary equipped). In these cases, use IsSpellKnownOrOverridesKnown(spellID) to check for spells like Final Verdict.

## IsTalentSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the specified spell is learned from a talent.

```lua
isTalentSpell = IsTalentSpell( spellName or slotIndex, bookType )
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:118`):

```lua
IsTalentSpell(spellID/name) = C_Spell.IsClassTalentSpell(spellIdentifier)
```

**Arguments**

- **spellName**: `string` - Name of a spell currently in the player's spellbook

or

- **slotIndex**: `number` - spell book item index. Valid values are 1 through total number of spells in the spell book on all pages and all tabs, ignoring empty slots.
- **bookType**: `string` - one of BOOKTYPE_SPELL ("spell") or BOOKTYPE_PET ("pet").

**Returns**

- **isTalentSpell**: `boolean` - true if the spell is learned from a talent, false otherwise.

**Details**

- The default UI uses this function to determine whether to show the word "Talent" underneath the spell name in the spell book.

## IsTrackedAchievement

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns if an achievement is currently being tracked.

```lua
tracked = GetAchievementNumCriteria(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1043`):

```lua
if ( IsTrackedAchievement(id) ) then
```

**Arguments**

- **achievementID**: Uniquely identifies each achievement

**Returns**

- **eligible**: `boolean`

## IsTradeSkillLinked

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Returns true if the tradeskill being viewed is from a link along with the player's name, nil otherwise.
----
- ***Arguments***
 none
----
- ***Returns***
 isLink - 1 if the tradeskill shown in the UI is from a link (in chat), nil otherwise
 playerName - The name of the player the tradeskill link is for if isLink is 1, nil otherwise.
----
- ***Example***

```lua
isLink, playerName = IsTradeSkillLinked()
if not IsTradeSkillLinked() then
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:234`):

```lua
if ( rank < 75 ) and ( not IsTradeSkillLinked() ) then
```

## IsTradeskillTrainer

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the training window is used for a profession trainer.

```lua
isTradeskillTrainer = IsTradeskillTrainer()
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:871`):

```lua
if ( IsTradeskillTrainer() and ClassTrainerFrame.showDialog) then
```

**Returns**

1 or True if the last open trainer skill list was for a trade skill (as opposed to class skills).

## IsTrainerServiceLearnSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the type of trainer spell in the trainer window.

```lua
isLearnSpell, isPetLearnSpell = IsTrainerServiceLearnSpell(index)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:467`):

```lua
isLearnSpell, isPetLearnSpell = IsTrainerServiceLearnSpell(id);
```

**Arguments**

- **index**: `number` - The index of the spell in the trainer window.

**Returns**

- **isLearnSpell**: `number` - Returns 1 if the spell is a class spell or a learnable profession spell, nil otherwise.
- **isPetLearnSpell**: `number` - Returns 1 if a pet spell, nil otherwise.

**Patch changes**

Patch 2.4.0: Removed.

## IsUnitOnQuest

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns whether the passed unit is on the passed quest. 
----
- ***Arguments***
- **questIndex**: `number` - The index of the quest to check for
- **unit**: `string` : UnitId
----
- ***Returns***
- **bool**
----
- ***Example***
- ***Result***
----
- ***Description***
- Returns whether the specified unit is on the specified quest. One can use any of the defined UnitId values so long as it refers to a unit in the party or raid.

```lua
IsUnitOnQuest(questIndex, unit)
if IsUnitOnQuest(0, "player")  then
SendChatMessage("i am on my quest", "SAY", "Common", "General")
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:264`):

```lua
if ( IsUnitOnQuest(questIndex, "party"..j) ) then
```

## IsUnitOnQuestByQuestID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the unit is on the specified quest.

```lua
isOnQuest = C_QuestLog.IsUnitOnQuest(unit, questID)
```

**Arguments**

- **unit**: `string` : UnitId
- **questID**: `number`

**Returns**

- **isOnQuest**: `boolean`

**Patch changes**

Patch 9.0.1: Moved to `C_QuestLog.IsUnitOnQuest()`
Patch 6.0.2: Added `IsUnitOnQuestByQuestID()`
Patch 1.3.0: Added `IsUnitOnQuest()`

## IsUsableAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the character can currently use the specified action (sufficient mana, reagents and not on cooldown).

```lua
isUsable, notEnoughMana = IsUsableAction(slot)
```

**Arguments**

- **slot**: `number` - Action slot to query

**Returns**

- **isUsable**: `boolean` - true if the action is currently usable (does not check cooldown or range), false otherwise.
- **notEnoughMana**: `boolean` - true if the action is unusable beacuse the player does not have enough mana, rage, etc.; false otherwise.

## IsUsableSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Determines whether a spell can be used by the player character.

```lua
usable, noMana = IsUsableSpell(spell)
= IsUsableSpell(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:41`):

```lua
IsUsableSpell(spellID/name) = C_Spell.IsSpellUsable(spellIdentifier)
```

**Returns**

- **usable**: `boolean` - True if the spell is usable, false otherwise. A spell might be un-usable for a variety of reasons, such as:
* The player hasn't learned the spell
* The player lacks required mana or reagents.
* Reactive conditions haven't been met.
- **noMana**: `boolean` - True if the spell can not be cast due to low mana, false otherwise.

## IsWargame

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player is currently in a War Game.

```lua
isWargame = IsWargame()
```

**Returns**

- **isWargame**: `boolean` - true if the player is currently inside a war game instance, false otherwise.

**Patch changes**

Patch 5.4.0: Added.

## ItemTextGetCreator

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the name of the character who created the item text.

```lua
creatorName = ItemTextGetCreator()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:119`):

```lua
local creator = ItemTextGetCreator();
```

**Returns**

- **creatorName**: `string` - If this item text was created by a player (i.e. Saved mail message) then return their name, otherwise return nil.

**Details**

This is available once the ITEM_TEXT_BEGIN event has been received.

## ItemTextGetItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the item name that the item text belongs to.

```lua
textName = ItemTextGetItem()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:35`):

```lua
self:SetTitle(ItemTextGetItem());
```

**Returns**

- **textName**: `string` - The name of the item text which is being viewed.

**Details**

This is available once the ITEM_TEXT_BEGIN event has been received.

## ItemTextGetMaterial

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the material texture for the item text.

```lua
materialName = ItemTextGetMaterial()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:41`):

```lua
local material = ItemTextGetMaterial();
```

**Returns**

materialName

- **materialName**: `string` - The name of the material touse for displaying the item text. If nil then the material is "Parchment".

**Details**

This is used one the ITEM_TEXT_READY event has been received for a page.

 See FrameXML/ItemTextFrame.lua for examples of how the material is used to select a set of textures.

## ItemTextGetPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the page number of the currently displayed page.

```lua
pageNum = ItemTextGetPage()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:178`):

```lua
local page = ItemTextGetPage();
```

**Returns**

- **pageNum**: `number` - The page number of the currently displayed page, starting at 1.

**Details**

This is used one the ITEM_TEXT_READY event has been received for a page.

 Note that there is no function to return the total number of pages of the text, it must be found by iterating through until ItemTextHasNextPage returns nil.

## ItemTextGetText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the contents of the currently displayed page.

```lua
pageBody = ItemTextGetText()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:122`):

```lua
ItemTextPageText:SetText(ItemTextGetText()..creator);
```

**Returns**

- **pageBody**: `string` - The body of the current page.

**Details**

This is available once the ITEM_TEXT_READY event has been received.

## ItemTextHasNextPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if there is a page after the current page.

```lua
hasNext = ItemTextHasNextPage()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:179`):

```lua
local hasNext = ItemTextHasNextPage();
```

**Returns**

- **hasNext**: Flag - Returns 1 if the there is a page following the currently displayed one, nil otherwise.

**Details**

This is available once the ITEM_TEXT_READY event has been received.

## ItemTextNextPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Moves to the next page of the item text.

```lua
ItemTextNextPage()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:205`):

```lua
ItemTextNextPage();
```

**Details**

This simply requests the next page, you will receive an ITEM_TEXT_READY event when the new page is ready.

 Try only to call this after receiving an ITEM_TEXT_READY event for the current page, and don't call it IN the event handler for that event, things get a little odd (Looks like a synchronization issue in the client) and your page cache might get corrupted.

 Does nothing if called while viewing the last page.

## ItemTextPrevPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Moves to the previous page of the item text.

```lua
ItemTextPrevPage()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/ItemTextFrame.lua:212`):

```lua
ItemTextPrevPage();
```

**Details**

This simply requests the previous page, you will receive an ITEM_TEXT_READY event when the new page is ready.

 Try only to call this after receiving an ITEM_TEXT_READY event for the current page, and dont call it IN the event handler for that event, things get a little odd (Looks like a synchronization issue in the client) and your page cache might get corrupted.

 Does nothing if called while viewing the first page.

