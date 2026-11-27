# Wowpedia notes: L

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## LearnPvpTalent

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-22

Learns the name of a specified pvp talent in a specified tab.

```lua
LearnPvpTalent( talentID, slotIndex )
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/TalentFrameBase.lua:239`):

```lua
return LearnPvpTalent(value, slotIndex);
```

**Arguments**

- **; talentID**
- **:`string` - Talent ID**

- **; slotIndex**
- **:`number`**

## LearnTalent

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Learns the specified talent.

```lua
success = LearnTalent(talentID)
```

Blizzard UI call (Era, `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:1102`):

```lua
LearnTalent(self:GetParent().talentTree, self:GetID(), PlayerTalentFrame.pet, PlayerTalentFrame.talentGroup);
```

**Arguments**

- **talentID**: `number`

**Returns**

- **success**: `boolean` - Returns `false` when e.g. in combat.

## LeaveBattlefield

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Leaves the current battleground.

```lua
LeaveBattlefield()
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/LFGUtil.lua:45`):

```lua
LeaveBattlefield();
```

**Arguments**

None

----

**Returns**

Nothing

----

**Details**

Leaves the current battlefield the player is inside, pre-2.0.1 this would only leave the battlefield if it had been won or lost this was changed in 2.0.1 to exit you from the battlefield regardless if it was finished or not and will give you deserter.

## LeaveChannelByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Leaves the channel with the specified name.

```lua
LeaveChannelByName(channelName)
```

Blizzard UI call (Forever, `Blizzard_Channels/Classic/ChannelList.lua:396`):

```lua
LeaveChannelByName(channelName);
```

**Arguments**

- **channelName**: `string` - The name of the channel to leave

## LeaveParty

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-02-08

Leaves the current party.

```lua
LeaveParty()
```

Blizzard UI call (Era, `Blizzard_UIParent/Cata/UIParent.lua:1758`):

```lua
LeaveParty();
```

## LFGTeleport

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Teleports the player to or from a LFG dungeon.

```lua
LFGTeleport(toSafety)
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/LFGUtil.lua:30`):

```lua
LFGTeleport(true);
```

**Arguments**

- **toSafety**: `boolean` - false to teleport to the dungeon, true to teleport to where you were before you were teleported to the dungeon.

## ListChannelByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-25

Prints the list of members in the specified channel.

```lua
ListChannelByName(channel)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:957`):

```lua
ListChannelByName(name);
```

**Arguments**

- **channel**: `number,string` - Channel number or case-insensitive channel name from which to list the members, e.g. "trade - city".

## ListChannels

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Prints the list of currently joined chat channel.

```lua
ListChannels()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:959`):

```lua
ListChannels();
```

## LoadBindings

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Loads default, account or character specific key bindings.

```lua
LoadBindings(bindingSet)
```

Blizzard UI call (Forever, `Blizzard_QuickKeybind/QuickKeybind.lua:181`):

```lua
LoadBindings(GetCurrentBindingSet());
```

**Arguments**

- **bindingSet**: `number` - Which binding set to load; one of the following three numeric constants:
* DEFAULT_BINDINGS (0)
* ACCOUNT_BINDINGS (1)
* CHARACTER_BINDINGS (2)

**Details**

- The file it reads from is WTF\Account\ACCOUNTNAME\bindings-cache.wtf.

## LoggingChat

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Gets or sets whether logging chat to Logs\WoWChatLog.txt is enabled.

```lua
isLogging = LoggingChat([newState])
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:847`):

```lua
if ( LoggingChat() ) then
```

**Arguments**

- **newState**: `boolean` - toggles chat logging

**Returns**

- **isLogging**: `boolean` - current state of logging

## LoggingCombat

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Gets or sets whether logging combat to Logs\WoWCombatLog.txt is enabled.

```lua
isLogging = LoggingCombat([newState])
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:858`):

```lua
if ( LoggingCombat() ) then
```

**Arguments**

- **newState**: `boolean` - Toggles combat logging

**Returns**

- **isLogging**: nil - You are not logging
1 - You are logging

**Details**

If no parameter is passed in, LoggingCombat only returns the current state.

## LootSlot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Loots the specified slot; can require confirmation with ConfirmLootSlot.

```lua
LootSlot(slot)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:84`):

```lua
LootSlot(frame:GetSlotIndex());
```

**Arguments**

- **slot**: `number` - the loot slot.

**Returns**

unknown

## LootSlotHasItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a loot slot contains an item.

```lua
isLootItem = LootSlotHasItem(lootSlot)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/LootFrame.lua:168`):

```lua
if ( (LootSlotHasItem(slot)  or (self.AutoLootTable and self.AutoLootTable[slot]) )and index <= numLootToShow) then
```

**Arguments**

- **lootSlot**: `number` - index of the loot slot, ascending from 1 to `GetNumLootItems()`

**Returns**

- **isLootItem**: `boolean` - true if the loot slot contains an item rather than coin.

**Patch changes**

Patch 5.0.4: Renamed from `LootSlotIsItem` to `LootSlotHasItem`.

