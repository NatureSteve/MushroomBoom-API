# Wowpedia notes: A

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## AbandonQuest

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

Abandons the quest specified by `SetAbandonQuest()`

```lua
AbandonQuest()
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:758`):

```lua
AbandonQuest();
```

**Details**

- Calling `SetAbandonQuest()` triggers a dialog to confirm the user's intention, and the dialog calls `AbandonQuest()` when the user clicks "accept".

## AbandonSkill

**Versions:** Retail, Era, TBC, MoP `[-RETM]` · Wowpedia page edited 2023-08-13

The player abandons a skill.

```lua
AbandonSkill(skillLineID)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/Mainline/GameDialogDefs.lua:1111`):

```lua
AbandonSkill(skillLine);
```

**Arguments**

- **skillLineID**: `number` - The Skill Line ID (can be found with API GetProfessionInfo())

## AcceptBattlefieldPort

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Enters the Battleground if the queue is ready.

```lua
AcceptBattlefieldPort(index, accept)
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/PVPHelper.lua:457`):

```lua
if ( AcceptBattlefieldPort(self:GetParent().activeIndex, acceptPort) ) then
```

**Arguments**

- **index**: `number` - The battlefield in queue to enter.
- **accept**: `boolean` - Whether or not to accept entry to the battlefield.

**Patch changes**

Patch 4.1.0: Protected; requires a hardware event.
Patch 1.9.0: Added *index* argument.
Patch 1.4.0: Added.

## AcceptDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Accepts a duel challenge.

```lua
AcceptDuel()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2037`):

```lua
AcceptDuel();
```

## AcceptGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-06-15

Accepts the invitation from a group.

```lua
AcceptGroup()
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Shared/LFGInvitePopup.lua:29`):

```lua
AcceptGroup(LFGRole_GetChecked(LFGInvitePopupRoleButtonTank), LFGRole_GetChecked(LFGInvitePopupRoleButtonHealer), LFGRole_GetChecked(LFGInvitePopupRoleButtonDPS));
```

**Details**

- You can use this after recieving the `PARTY_INVITE_REQUEST` event. If there is no invitation to a party, this function doesn't do anything.
- Calling this function does NOT cause the "accept/decline dialog" to go away. Use `StaticPopup_Hide`("PARTY_INVITE") to hide the dialog.
- :Depending on the order events are dispatched in, your event handler may run before UIParent's, and therefore attempt to hide the dialog before it is shown. Delaying the attempt to hide the popup until `PARTY_MEMBERS_CHANGED` resolves this.

## AcceptProposal

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Enters the Dungeon if the LFG queue is ready.

```lua
AcceptProposal()
```

Blizzard UI call (Forever, `Blizzard_QueueStatusFrame/Mainline/QueueStatusFrame.lua:1273`):

```lua
AcceptProposal();
```

## AcceptQuest

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

Accepts the currently offered quest.

```lua
AcceptQuest()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:546`):

```lua
AcceptQuest();
```

**Details**

- You can call this function once the `QUEST_DETAIL` event fires.

## AcceptSockets

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

Confirms pending gems for socketing.

```lua
AcceptSockets()
```

**Details**

- The socketing API designates a single item (`SocketInventoryItem`, `SocketContainerItem`) to be considered for socketing at a time. While an item is being considered for socketing, players may drop new gems into its sockets (`ClickSocketButton`). If the user wishes to actually perform the socketing, AcceptSockets() must be called to confirm.
- There is no dedicated API call to *reject* a tentative socketing, although you may use `CloseSocketInfo()` to exit socketing without making any changes to item. You can then select the item for socketing again.
- Replaces existing gems if necessary.

## AcceptSpellConfirmationPrompt

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-04-01

Confirms a spell confirmation prompt (e.g. bonus loot roll).

```lua
AcceptSpellConfirmationPrompt(spellID)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2988`):

```lua
AcceptSpellConfirmationPrompt(data);
```

**Arguments**

- **spellID**: `number` - spell ID of the prompt to confirm.

**Details**

- `SPELL_CONFIRMATION_PROMPT` fires when a spell confirmation prompt might be presented to the player; it provides the spellID and information about the type, text, and duration of the confirmation. Notably, the event does not guarantee that the player can actually cast the spell.
- Calling this function *accepts* the spell prompt, performing the action in question.
- `SPELL_CONFIRMATION_TIMEOUT` fires if the spell is not confirmed within the prompt duration.

**Patch changes**

Patch 10.0.7: Protected.
Patch 5.0.4: Added.

## AcceptTrade

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Accepts the current trade offer.

```lua
AcceptTrade()
```

## AcknowledgeAutoAcceptQuest

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-03

Acknowledges that the currently-offered auto-accept quest has been accepted by the player.

```lua
AcknowledgeAutoAcceptQuest()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:644`):

```lua
AcknowledgeAutoAcceptQuest();
```

**Details**

- Quests flagged for auto-accept are forced into the player's quest log immediately, rendering accepting the quest a mere formality.
- Calling this function allows the server to keep track of whether it should keep trying to get you to accept the quest via autoquest popups.
- You'll acknowledge the last quest for which the `QUEST_DETAIL` event fired.

**Patch changes**

Patch 5.0.4: Added.

## ActionHasRange

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the action has has a range requirement.

```lua
hasRange = ActionHasRange(slotID)
```

**Arguments**

- **slotID**: `number` - The slot ID to test.

**Returns**

- **hasRange**: `boolean` - True if the specified slot contains an action which has a numeric range requirement.

**Details**

This function returns true if the action in the specified slot ID has a numeric range requirement as shown in the action's tooltip, e.g. Fire Blast has a numeric range of 20 yards.  For actions like Attack which have no numeric range requirement in their tooltip (even though they only work within a certain range), this function will return false.

## AddAutoQuestPopUp

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Adds a notification to the ObjectiveTrackerFrame that a quest is available or completed.

```lua
AddAutoQuestPopUp(questID, type)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AutoQuestPopUpTracker.lua:35`):

```lua
if AddAutoQuestPopUp(questID, popUpType) then
```

**Arguments**

- **questID**: `number` - the quest id
- **type**: `string` - popup type, one of "OFFER" or "COMPLETE"

## AddChatWindowChannel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Enables messages from a chat channel index for a chat window.

```lua
AddChatWindowChannel(windowId, channelName)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/ChatFrame.lua:155`):

```lua
local zoneChannel = AddChatWindowChannel(self:GetID(), channel);
```

**Arguments**

- **windowId**: `number` - index of the chat window/frame (ascending from 1) to add the channel to.
- **channelName**: `string` - name of the chat channel to add to the frame.

**Details**

- A single channel may be configured to display in multiple chat windows/frames.
- Chat output architecture has changed since release; calling this function alone is no longer sufficient to add a channel to a particular frame in the default UI. Use `ChatFrame_AddChannel`(chatFrame, "channelName") instead, like so:
 ChatFrame_AddChannel(ChatWindow1, "Trade"); -- DEFAULT_CHAT_FRAME works well, too

## AddChatWindowMessages

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Enables messages from the chat message type (e.g. "SAY") for a chat window.

```lua
AddChatWindowMessages(index, messageGroup)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/ChatFrame.lua:76`):

```lua
AddChatWindowMessages(self:GetID(), group);
```

**Arguments**

- **index**: `number` - The chat window index, ascending from 1.
- **messageGroup**: `string` - Message group to add to the chat window, e.g. "SAY", "EMOTE", "MONSTER_BOSS_EMOTE".

## addframetext

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-10-06

Appends a string to the debug frame text buffer for crash reporting.

```lua
addframetext(text)
```

Blizzard UI call (Forever, `Blizzard_ScriptErrors/Blizzard_ScriptErrors.lua:79`):

```lua
addframetext(formattedMessage);
```

**Arguments**

- **text**: `string` - A string to log in the frame text buffer.

**Details**

- The frame text buffer is included as part of crash dumps generated by the client.
- The frame text buffer is not cleared every frame. Instead, the client will keep accumulating strings into the buffer across multiple frames until it reaches a fixed capacity, at which point the buffer is then cleared.

**Patch changes**

- Patch 8.0.1: Added.

## AddQuestWatch

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Adds a quest to the list of quests being watched with an optional time to watch it.

```lua
AddQuestWatch(questIndex [, watchTime])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:748`):

```lua
AddQuestWatch(questIndex);
```

**Arguments**

- **questIndex**: `number` - The index of the quest in the quest log.
- **watchTime**: `number` - The amount of time to watch the quest in seconds.

**Returns**

None

## AddTrackedAchievement

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Tracks an achievement.

```lua
AddTrackedAchievement(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:947`):

```lua
AddTrackedAchievement(id);
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to add to tracking.

**Details**

- A maximum of WATCHFRAME_MAXACHIEVEMENTS (10 as of 5.4.8) tracked achievements can be displayed by the WatchFrame at a time. 
- You may need to manually updated the AchievementUI and WatchFrame after calling this function.

**Triggers events**

- `TRACKED_ACHIEVEMENT_UPDATE`

**Patch changes**

Patch 3.1.0: Renamed from SetTrackedAchievement to AddTrackedAchievement.
Patch 3.0.2: Added.

## ArchaeologyMapUpdateAll

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-08-01

Updates and returns the amount of digsites in a zone.

```lua
numSites = ArchaeologyMapUpdateAll(uiMapID)
```

**Arguments**

- **uiMapID**: `number` : UiMapID

**Returns**

- **numSites**: `number` - How many digsites the player can survey in a zone. The player must actually be in a zone that can be surveyed.

**Patch changes**

Patch 5.4.0: Added.

## ArenaTeamRoster

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Requests the arena team information from the server

```lua
ArenaTeamRoster(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:46`):

```lua
ArenaTeamRoster(PVPTeamDetails.team);
```

**Arguments**

- **index**: `number` - Index of the arena team to request information from, 1 through 3.

**Details**

- Because this sends a request to the server, you will not get the data instantly you must register and watch for the `ARENA_TEAM_ROSTER_UPDATE` event.
- It appears that `ARENA_TEAM_ROSTER_UPDATE` will not fire if you requested the same team index last call.

**Patch changes**

Patch 5.4.0: Removed.

## AscendStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Called when the player releases the jump key.

```lua
AscendStop()
```

**Details**

- This doesn't appear to affect the actual jump at all, but may be hooked to monitor when the jump key is released.
- Called as the jump key is released, regardless if you are in the middle of the jump or held it down until the jump finished.

## AutoStoreGuildBankItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Withdraws an item from the Guild Bank to the character's inventory.

```lua
AutoStoreGuildBankItem(tab, slot)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:711`):

```lua
AutoStoreGuildBankItem(GetCurrentGuildBankTab(), self:GetID());
```

**Arguments**

- **tab**: `number` - The index of the tab in the guild bank
- **slot**: `number` - The index of the slot in the chosen tab.

