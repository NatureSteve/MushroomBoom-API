# Wowpedia notes: D

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## DeathRecap_GetEvents

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a table representing the last five damaging combat events against the player.

```lua
events = DeathRecap_GetEvents([recapID])
```

**Arguments**

- **recapID**: `number` - The specific death to view, from 1 to the most recent death. If this is not given, the most recent ID is used.

**Returns**

- **events**: `table` - A table of events for the chosen death, or nil if the player has not died this session.

**Details**

The return table contains five sub tables. The keys for these tables are the same as the param names used for COMBAT_LOG_EVENT.

Example:
 [1]={
     [1]={
         timestamp=1421121447.489,
         event="SWING_DAMAGE",
         hideCaster=false,
         sourceGUID="Creature-0-3296-870-59-72280-0000347644",
         sourceName="Manifestation of Pride",
         sourceFlags=2632,
         sourceRaidFlags=0,
         destGUID="Player-3296-0084A447"
         destName="Gethe",
         destFlags=1297,
         destRaidFlags=0,
         amount=1472,
         overkill=-1,
         school=1,
         critical=false,
         glancing=false,
         crushing=false,
         isOffHand=false,
         multistrike=false,
         currentHP=2185,
     },
     [2]={...},
     [3]={...},
     [4]={...},
     [5]={...},
 }

**Patch changes**

Patch 6.1.0: Added

## DeathRecap_HasEvents

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a boolean for if the player has any available death events.

```lua
hasEvents = DeathRecap_HasEvents()
```

**Returns**

- **hasEvents**: `boolean` - Whether or not `DeathRecap_GetEvents` can return a useful value.

**Patch changes**

Patch 6.1.0: Added

## debuglocals

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-04-19

Returns a string dump of all local variables and upvalues at a given stack level.

```lua
locals = debuglocals([level])
```

Blizzard UI call (Forever, `Blizzard_ScriptErrors/Blizzard_ScriptErrors.lua:60`):

```lua
local locals = debuglocals(debugStackLevel, skipFunctionsAndUserdata);
```

**Arguments**

- **level**: `number` - The stack level to inspect. Defaults to 1 (the calling function).

**Returns**

- **locals**: `string?` - A string dump of all local variables, temporaries, and upvalues.

**Details**

- This function will return no values if called outside of the execution of the global error handler function.

**Patch changes**

Patch 10.1.0: This function will now return no results when called within a `__gc` finalizer, and may now be called outside of the global error handler.
Patch 3.2.0: First usage in FrameXML appears.

## debugstack

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-04-19

Returns a string representation of the current calling stack.

```lua
description = debugstack([coroutine,] [start[, count1[, count2]]])
```

Blizzard UI call (Forever, `Blizzard_ScriptErrors/Blizzard_ScriptErrors.lua:59`):

```lua
local stack = debugstack(debugStackLevel);
```

**Arguments**

- **coroutine**: Thread - The thread with the stack to examine (default - the calling thread)
- **start**: `number` - the stack depth at which to start the stack trace (default 1 - the function calling debugstack, or the top of coroutine's stack)
- **count1**: `number` - the number of functions to output at the top of the stack (default 12)
- **count2**: `number` - the number of functions to output at the bottom of the stack (default 10)

**Returns**

- **description**: `string` - a multi-line string showing what the current call stack looks like

If there are more than count1+count2 calls in the stack, they are separated by a "..." line.

Long lines may become truncated.

The string ends with an extra newline character.

**Patch changes**

Patch 10.1.0: This function will now return no results when called within a `__gc` finalizer.

## DeclineChannelInvite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Declines an invitation to join a specific chat channel.

```lua
DeclineChannelInvite(channel)
```

Blizzard UI call (Forever, `Blizzard_Game/Shared/EventImplementation.lua:76`):

```lua
DeclineChannelInvite(arg1);
```

**Arguments**

- **channel**: `string` - name of the channel the player was invited to but does not wish to join.

**Details**

- `CHANNEL_INVITE_REQUEST` fires when the player has been invited to a chat channel.
- There is no equivalent Accept function; FrameXML merely calls `JoinPermanentChannel` when the invitation is accepted.

**Patch changes**

Patch 5.2.0: Added.

## DeclineGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-06-15

Declines an invitation to a group.

```lua
DeclineGroup()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/QuestSession.lua:664`):

```lua
DeclineGroup();
```

**Details**

- You can use this after recieving the `PARTY_INVITE_REQUEST` event. If there is no invitation to a party, this function doesn't do anything.
- Calling this function does NOT cause the "accept/decline dialog" to go away. Use `StaticPopup_Hide`("PARTY_INVITE") to hide the dialog.
- :Depending on the order events are dispatched in, your event handler may run before UIParent's, and therefore attempt to hide the dialog before it is shown. Delaying the attempt to hide the popup until `PARTY_MEMBERS_CHANGED` resolves this.

## DeclineQuest

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

Declines the currently offered quest.

```lua
DeclineQuest()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:531`):

```lua
DeclineQuest();
```

**Details**

- You can call this function once the `QUEST_DETAIL` event fires.

## DeclineSpellConfirmationPrompt

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-04-01

Declines a spell confirmation prompt (e.g. bonus loot roll).

```lua
DeclineSpellConfirmationPrompt(spellID)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2991`):

```lua
DeclineSpellConfirmationPrompt(data);
```

**Arguments**

- **spellID**: `number` - spell ID of the prompt to decline.

**Details**

- `SPELL_CONFIRMATION_PROMPT` fires when a spell confirmation prompt might be presented to the player; it provides the spellID and information about the type, text, and duration of the confirmation prompt.
- Calling this function *declines* the spell prompt: the player does *not* perform the prompted action.

**Patch changes**

Patch 10.0.7: Protected.
Patch 5.0.4: Added.

## DeleteInboxItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Requests the server to remove a mailbox message.

```lua
DeleteInboxItem(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:585`):

```lua
DeleteInboxItem(InboxFrame.openMailID);
```

**Arguments**

- **index**: `number` - the index of the message (1 is the first message)

**Details**

- DeleteInboxItem() returns immediately but one must listen for `MAIL_INBOX_UPDATE`.
- The asynchronous request may fail for different reasons, such as an invalid index or when another deletion request is already in progress
- DeleteInboxItem() is an unconditional request; the server does not check whether the message still has an item or money attached.
  - The confirmation box that appears in game for these conditions is instead triggered by `InboxItemCanDelete` before calling DeleteInboxItem.
  - Note that InboxItemCanDelete is not a permission-checking function, it is just an API for determining whether a message is returnable (and thus has a misleading name).  All messages are in fact deletable.

## DeleteMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Deletes a macro.

```lua
DeleteMacro(index or macroname)
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroUI.lua:317`):

```lua
DeleteMacro(actualIndex);
```

**Arguments**

The sole argument has two forms to identify which macro to delete.
- **index**: `number` - Index ranging from 1 to 120 for account-wide macros and 121 to 138 for character-specific ones.
- **macroname**: `string` - Name of the macro to delete.

**Patch changes**

Patch 2.0.1: Protected during combat, but now also accepts a macro's name as an argument.

## DescendStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Stops descending while flying or swimming.

```lua
DescendStop()
```

Blizzard UI call (Forever, `Blizzard_GamepadActionBars/MainActionBarFrame.lua:436`):

```lua
DescendStop();
```

**Patch changes**

Patch 2.1.0: Added; `SitOrStand` split into `SitStandOrDescendStart` and this function.

## DismissCompanion

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-22

Dismisses the current companion.

```lua
DismissCompanion(type)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:162`):

```lua
DismissCompanion(PetPaperDollFrameCompanionFrame.mode);
```

**Arguments**

- **type**: `string` - type of companion to dismiss, either "MOUNT" or "CRITTER".

**Patch changes**

Patch 3.0.2: Added.

## DisplayChannelOwner

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Prints the name of the owner of the specified channel.

```lua
DisplayChannelOwner(channelName)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:988`):

```lua
DisplayChannelOwner(channel);
```

**Arguments**

- **string**: channelName

## DoEmote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Performs an emote.

```lua
restricted = DoEmote(token [, unit, hold])
```

**Arguments**

- **token**: `string` : EmoteToken - The emote to perform.
- **unit**: `string?` : UnitId - Who the emote will be performed on. Defaults to the current target.
- **hold**: `boolean?` - Supposedly holds the emote animation until canceled, like for the /read emote.

**Returns**

- **restricted**: `boolean` - If an emote is restricted this tells the UI to show it as an unrecognized chat command.[https://github.com/Gethe/wow-ui-source/blob/9.2.0/Interface/FrameXML/ChatFrame.lua#L5192] For example `DoEmote("FORTHEHORDE")` while being alliance.

**Details**

- The list of emotes is in [ChatFrame.lua](https://github.com/Gethe/wow-ui-source/blob/9.2.0/Interface/FrameXML/ChatFrame.lua#L424) and [GlobalStrings.lua](https://www.townlong-yak.com/framexml/9.2.0/GlobalStrings.lua#5188)
- Does not require a hardware event. There is a ~0.25 second server-side throttle on performing an emote, since somewhere in 2011 when it was abused.
- Quirk: UnitIDs like "target" do not appear to work on NPCs, but it works while omitting the param.

## DoesSpellExist

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This function returns true if the player character knows the spell.

```lua
spellExists = DoesSpellExist(spellName)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:99`):

```lua
DoesSpellExist(spellID/name) = C_Spell.DoesSpellExist(spellIdentifier)
```

**Arguments**

- **spellName**: `string`

**Returns**

- **spellExists**: `boolean`

**Patch changes**

Patch 8.0.1: Added.

## DoReadyCheck

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-26

Initiates a ready check.

```lua
DoReadyCheck()
```

**Details**

This function initiates a raid ready check and will cause all raid members to receive a READY_CHECK event. Processing of the ready check results appear to be either server-side or internal to the client and do not seem to be directly available to the scripting system.  

Since there's no event that emits when everyone is ready, you'll have to use CHAT_MSG_SYSTEM events and check if the message contains the string "Everyone is Ready", which is server-sided emitted to the player when everyone is ready in a party.

You can accomplish this by registering the event.
    local frame = CreateFrame("Frame") --Create the frame
    frame:RegisterEvent("CHAT_MSG_SYSTEM") --Register the event
    frame:SetScript("OnEvent", function(self, event, msg) --When the event fires do:
        if strfind(msg, "Everyone is Ready") then --Check if the System Message contains the string "Everyone is Ready".
            --Insert code for when all players are ready!
        end
    end)

## DoTradeSkill

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Performs the tradeskill a specified # of times

```lua
DoTradeSkill(index, repeat)
```

**Arguments**

- **index**: `number` - The index of the tradeskill recipe.
- **repeat**: `number` - The number of times to repeat the creation of the specified recipe.

## DropItemOnUnit

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-07

__NOTOC__
Drops an item from the cursor onto a unit, i.e. to initiate a trade.

```lua
DropItemOnUnit(unit)
```

**Arguments**

- **unit**: `string` : UnitId - Unit to which you want to give the item on the cursor.

