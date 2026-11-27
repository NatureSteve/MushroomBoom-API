# Wowpedia notes: R

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## RejectProposal

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Declines a LFG invite and leaves the queue.

```lua
RejectProposal()
```

Blizzard UI call (Forever, `Blizzard_QueueStatusFrame/Mainline/QueueStatusFrame.lua:1277`):

```lua
RejectProposal(category);
```

## RemoveChatWindowChannel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Removes the specified chat channel from a chat window.

```lua
RemoveChatWindowChannel(windowId, channelName)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/ChatFrame.lua:188`):

```lua
RemoveChatWindowChannel(self:GetID(), channel);
```

**Arguments**

- **windowId**: `number` - index of the chat window/frame (ascending from 1) to remove the channel from.
- **channelName**: `string` - name of the chat channel to remove from the frame.

**Details**

- Chat output architecture has changed since release; calling this function alone is no longer sufficient to block a channel from a particular frame in the default UI. Use `ChatFrame_RemoveChannel`(chatFrame, "channelName") instead, like so:
 ChatFrame_RemoveChannel(ChatWindow1, "Trade"); -- DEFAULT_CHAT_FRAME works well, too

## RemoveChatWindowMessages

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Removes the specified chat message type from a chat window.

```lua
RemoveChatWindowMessages(index, messageGroup)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/ChatFrame.lua:116`):

```lua
RemoveChatWindowMessages(self:GetID(), group);
```

**Arguments**

- **index**: `number` - chat window index, ascending from 1.
- **messageGroup**: `string` - message type the chat window should no longer receive, e.g. "EMOTE", "SAY", "RAID".

## RemoveItemFromArtifact

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-29

__NOTOC__
Removes a Keystone from the selected artifact.

```lua
keystoneRemoved = RemoveItemFromArtifact()
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:712`):

```lua
RemoveItemFromArtifact();
```

**Returns**

- **keystoneRemoved**: `boolean` - True if the keystone is successfully removed.

## RemoveQuestWatch

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Removes a quest from being watched.

```lua
RemoveQuestWatch(questIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestLogFrame.lua:761`):

```lua
RemoveQuestWatch(GetQuestLogIndexByID(lowestID));
```

**Arguments**

- **questIndex**: `number` - The index of the quest in the quest log.

## RemoveTrackedAchievement

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Untracks an achievement from the WatchFrame.

```lua
RemoveTrackedAchievement(achievementId)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:928`):

```lua
RemoveTrackedAchievement(id);
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to add to tracking.

**Details**

- A maximum of WATCHFRAME_MAXACHIEVEMENTS (10 as of 5.4.8) tracked achievements can be displayed by the WatchFrame at a time. 
- You may need to manually updated the AchievementUI and WatchFrame after calling this function.

**Triggers events**

- `TRACKED_ACHIEVEMENT_UPDATE`

**Patch changes**

Patch 3.1.0: Added.

## RenamePetition

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Renames the current petition.

```lua
RenamePetition(name)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:913`):

```lua
RenamePetition(text);
```

**Arguments**

- **name**: `string` - The new name of the group being created by the petition

## RepairAllItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Repairs all equipped and inventory items.

```lua
RepairAllItems([guildBankRepair])
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:568`):

```lua
RepairAllItems();
```

**Arguments**

- **guildBankRepair**: `boolean?` - `true` to use guild funds to repair, otherwise uses player funds.

**Patch changes**

Patch 2.3.0: `guildBankRepair` argument added.

## ReplaceEnchant

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Confirms the "Replace Enchant" dialog.

```lua
ReplaceEnchant()
```

**Details**

- When the player attempts to apply an enchant or weapon buff to an item which already has one, the game presents the "Replace Enchant" dialog. This method confirms that dialog allowing the application of the enchant/buff to continue.

**Patch changes**

Patch 2.4.0: Protected.

## ReplaceGuildMaster

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Impeaches the current Guild Master.

```lua
ReplaceGuildMaster()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2969`):

```lua
OnAccept = function(dialog, data) ReplaceGuildMaster(); end,
```

**Patch changes**

Patch 4.3.0: Added.

## ReplaceTradeEnchant

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Confirms that an enchant applied to the trade frame should replace an existing enchant.

```lua
ReplaceTradeEnchant()
```

**Patch changes**

Patch 2.4.0: Protected.

## RequestBattlefieldScoreData

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

Requests the latest battlefield score data from the server.

```lua
RequestBattlefieldScoreData()
```

Blizzard UI call (Forever, `Blizzard_PVPMatch/Camelot/PVPMatchScoreboard.lua:89`):

```lua
RequestBattlefieldScoreData();
```

**Triggers events**

- `UPDATE_BATTLEFIELD_SCORE` fires when updated (altered) data is available.

## RequestBattlegroundInstanceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Requests the available instances of a battleground.

```lua
RequestBattlegroundInstanceInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:467`):

```lua
RequestBattlegroundInstanceInfo(PVPHonorFrame.selectedPvpID);
```

**Arguments**

- **index**: `number` - Index of the battleground type to request instance information for; valid indices start from 1 and go up to `GetNumBattlegroundTypes()`.

**Details**

- Calling `JoinBattlefield` after calling this function, but before {api|t=e|PVPQUEUE_ANYWHERE_SHOW}}, will fail silently; you must wait for the instance list to become available before you can queue for an instance.

**Triggers events**

- `PVPQUEUE_ANYWHERE_SHOW` is fired when the requested information becomes available.

## RequestInspectHonorData

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Requests PvP participation information for the currently inspected target.

```lua
RequestInspectHonorData()
```

Blizzard UI call (Era, `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:18`):

```lua
RequestInspectHonorData();
```

**Triggers events**

- `INSPECT_HONOR_UPDATE` fires when the requested information is available.

**Patch changes**

Patch 8.1.5: Deprecated. [https://www.townlong-yak.com/framexml/8.1.5/Blizzard_Deprecated/Deprecated_8_1_5.lua#25]

## RequestInviteFromUnit

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Attempt to request an invite into the target party.

```lua
RequestInviteFromUnit(targetName)
```

Blizzard UI call (Era, `Blizzard_ChatFrameBase/Classic/SlashCommandsOverrides.lua:188`):

```lua
RequestInviteFromUnit(msg);
```

**Arguments**

- **targetName**: `string`

## RequestRaidInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Requests which instances the player is saved to.

```lua
RequestRaidInfo()
```

Blizzard UI call (Forever, `Blizzard_EncounterJournal/Mainline/Blizzard_EncounterJournal.lua:866`):

```lua
RequestRaidInfo();
```

**Triggers events**

- **`UPDATE_INSTANCE_INFO`**: When your query has finished processing on the server and the raid info is available.

## RequestRandomBattlegroundInstanceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Requests information about battleground rewards.

```lua
RequestRandomBattlegroundInstanceInfo()
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:119`):

```lua
RequestRandomBattlegroundInstanceInfo();
```

**Details**

- Information about the honor/conquest rewards for winning/losing a random battleground is not available immediately. This function can be used to request that information from the server.

**Triggers events**

- `PVPQUEUE_ANYWHERE_SHOW`

**Patch changes**

Patch 5.2.0: Added.

## RequestRatedInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Requests information about the player's rated PvP stats from the server.

```lua
RequestRatedInfo()
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:1210`):

```lua
RequestRatedInfo();
```

**Details**

- Triggers `PVP_RATED_STATS_UPDATE` when the client receives a reply from the server.
- FrameXML (counterintuitively) uses the event to update player's PvP currencies and random/holiday battleground rewards.

**Patch changes**

Patch 5.4.0: Added, replaces `RequestRatedBattlegroundInfo` and `RequestRatedArenaInfo`.

## ResetTutorials

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Starts with the first tutorial again

```lua
ResetTutorials()
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Frame/Mainline/InterfaceOverrides.lua:278`):

```lua
ResetTutorials();
```

**Returns**

Nothing

**Details**

Using this function will immediately display the first tutorial, even if you don't have them enabled.

## RollOnLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Rolls or passes on loot.

```lua
RollOnLoot(rollID[, rollType])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/GroupLootFrame.lua:1274`):

```lua
RollOnLoot(self.rollID, 0);
```

**Arguments**

- **rollID**: `number` - The number increases with every roll you have in a party. Maximum value is unknown.
- **rollType**: `number?` - 0 or nil to pass, 1 to roll Need, 2 to roll Greed, or 3 to roll Disenchant.

## RunBinding

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Executes a key binding.

```lua
RunBinding(command[, up])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/CoinPickupFrame.lua:183`):

```lua
RunBinding(GetBindingAction(key));
```

**Arguments**

- **command**: `string` - Name of the key binding to be executed
- **up**: `string` - Optional, if "up", the binding is run as if the key was released.

**Details**

The "command" argument must match one of the (usually capitalized) binding names in a Bindings.xml file. This can be a name that appears in the Blizzard FrameXML Bindings.xml, or one that is specified in an AddOn.

RunBinding cannot be used to call a Protected Function from insecure execution paths.

By default, the key binding is executed as if the key was pressed down, in other words the keystate variable will have value "down" during the binding's execution. By specifying the optional second argument (the actual string "up"), the binding is instead executed as if the key was released, in other words the keystate variable will have value "up" during the binding's execution.

## RunMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Executes a macro.

```lua
RunMacro(macroID or macroName)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/SecureTemplates.lua:457`):

```lua
RunMacro(macro, button);
```

**Arguments**

- **macroID**: `number` - the position of the macro in the macro frame. Starting at the top left macro with 1, counting from left to right and top to bottom. The IDs of the first page (all characters) range from 1-36, the second page 37-54.
OR
- **macroName**: `string` - the name of the macro as it is displayed in the macro frame

**Patch changes**

Patch 2.0.1: Protected.

