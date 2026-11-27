# Wowpedia notes: S

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## SaveBindings

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Saves account or character specific key bindings.

```lua
SaveBindings(which)
```

Blizzard UI call (Forever, `Blizzard_ClickBindingUI/Blizzard_ClickBindingUI.lua:400`):

```lua
SaveBindings(GetCurrentBindingSet());
```

**Arguments**

- **which**: `number` - Whether the key bindings should be saved as account or character specific.[https://github.com/Gethe/wow-ui-source/blob/9.1.5/Interface/AddOns/Blizzard_BindingUI/Blizzard_BindingUI.lua#L5]

| Value | Constant | Description |
|---|---|---|
| 0 | DEFAULT_BINDINGS |  |
| 1 | ACCOUNT_BINDINGS |  |
| 2 | CHARACTER_BINDINGS |  |

**Details**

- Bindings are stored in WTF\Account\ACCOUNTNAME\bindings-cache.wtf.
- Triggers `UPDATE_BINDINGS`

**Patch changes**

====<font color="#4ec9b0">Classic</font>====
Patch 2.5.1: Changed to `SaveBindings()`
Patch 1.13.2: Added as `AttemptToSaveBindings()`

## SaveView

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Saves a camera angle. The last position loaded is stored in the CVar cameraView.

```lua
SaveView(viewIndex)
```

**Arguments**

- **viewIndex**: `number` - The index (2-5) to save the camera angle to. (1 is reserved for first person view)

**Details**

- Saved views are preserved across sessions.
- Use ResetView(viewIndex) to reset a view to its default.
- The last position loaded is stored in the CVar cameraView.

## SearchLFGGetNumResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns how many players listed in raid browser for selected LFG id.

```lua
numResults, totalResults = SearchLFGGetNumResults()
```

**Returns**

- **numResults**: `number` - Amount of players listed in Raid Browser (displayed?)
- **totalResults**: `number` - Total amount of players listed in Raid Browser

## SearchLFGGetPartyResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns information about the party player listed in raid browser.

```lua
local name, level, relationship, className, areaName, comment, isLeader, isTank, isHealer, isDamage, bossKills, specID, isGroupLeader, armor, spellDamage, plusHealing, CritMelee, CritRanged, critSpell, mp5, mp5Combat, attackPower, agility, maxHealth, maxMana, gearRating, avgILevel, defenseRating, dodgeRating, BlockRating, ParryRating, HasteRating, expertise = SearchLFGGetPartyResults(index, partyIndex)
```

**Arguments**

- **index**: `number` - Index of the player to query, ascending from 1 to totalResults return value from `SearchLFGGetNumResults`.
- **partyIndex**: `number` - Index of the party player to query, ascending from 1 to partyMembers return value from `SearchLFGGetResults`.

**Returns**

- **name**: `string` - Name of the player.
- **level**: `number` - Player level.
- **areaName**: `string` - Player's area.
- **comment**: `string` - Player's custom comment.
- **bossKills**: `number` - Sum of all boss kills on normal mode
- **gearRating**: `number` - Some weird value only blizzard has clue about

## SearchLFGGetResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns information about the player listed in raid browser.

```lua
local name, level, areaName, className, comment, partyMembers, status, class, encountersTotal, encountersComplete, isIneligible, isLeader, isTank, isHealer, isDamage, bossKills, specID, isGroupLeader, armor, spellDamage, plusHealing, CritMelee, CritRanged, critSpell, mp5, mp5Combat, attackPower, agility, maxHealth, maxMana, gearRating, avgILevel, defenseRating, dodgeRating, BlockRating, ParryRating, HasteRating, expertise = SearchLFGGetResults(index)
```

**Arguments**

- **index**: `number` - Index of the player to query, ascending from 1 to totalResults return value from `SearchLFGGetNumResults`.

**Returns**

- **name**: `string` - Name of the player.
- **level**: `number` - Player level.
- **areaName**: `string` - Player's area.
- **className**: `string` - Player's class.
- **comment**: `string` - Player's custom comment.
- **partyMembers**: `number` - Count of players in the group.
- **bossKills**: `number` - Sum of all boss kills on normal mode
- **gearRating**: `number` - Some weird value only blizzard has clue about

## SearchLFGJoin

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Allows a player to join Raid Browser list.

```lua
SearchLFGJoin(typeID, lfgID)
```

**Arguments**

- **typeID**: `number` - LFG typeid
- **lfgID**: `number` - ID of LFG dungeon

## securecall

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Calls the specified function without propagating taint to the caller.

```lua
... = securecall(func or functionName, ...)
... = securecallfunction(func, ...)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:831`):

```lua
local ok, err = securecall(pcall, CallMethod_inner, frame, methodName, scrub(...));
```

**Arguments**

- **func**: `function,string` - A direct reference of the function to be called, or for `securecall` a string name of a function to be resolved through a global lookup.
- **...**: Additional arguments to supply to the function.

**Returns**

- **...**: The return values of the called function.

**Details**

- If `securecall` is called from a secure execution path, the execution path will remain secure when `securecall` returns, even if the called function is tainted, or accesses tainted variables.
- Errors that occur within the called function are not propagated to the caller; if an error occurs, `securecall` triggers the `geterrorhandler`, and then returns control to the caller with no return values.
- For `securecallfunction`, no attempt is made to perform a global lookup based on the supplied function argument.

**Patch changes**

Patch 9.1.5: Added `securecallfunction`.
Patch 2.0.1: Added `securecall`.

## securecallfunction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Calls the specified function without propagating taint to the caller.

```lua
... = securecall(func or functionName, ...)
... = securecallfunction(func, ...)
```

Blizzard UI call (Forever, `Blizzard_GamepadSmartNavigation/SecureHelper.lua:56`):

```lua
isValid, isSecure, obj, name, value = securecallfunction(function()
```

**Arguments**

- **func**: `function,string` - A direct reference of the function to be called, or for `securecall` a string name of a function to be resolved through a global lookup.
- **...**: Additional arguments to supply to the function.

**Returns**

- **...**: The return values of the called function.

**Details**

- If `securecall` is called from a secure execution path, the execution path will remain secure when `securecall` returns, even if the called function is tainted, or accesses tainted variables.
- Errors that occur within the called function are not propagated to the caller; if an error occurs, `securecall` triggers the `geterrorhandler`, and then returns control to the caller with no return values.
- For `securecallfunction`, no attempt is made to perform a global lookup based on the supplied function argument.

**Patch changes**

Patch 9.1.5: Added `securecallfunction`.
Patch 2.0.1: Added `securecall`.

## SecureCmdOptionParse

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Evaluates macro conditionals without the need of a macro.

```lua
result, target = SecureCmdOptionParse(options)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/SlashCommandsOverrides.lua:56`):

```lua
local action, target = SecureCmdOptionParse(msg);
```

**Arguments**

- **options**: `string` - a secure command options string to be parsed, e.g. "[mod:alt] ALT is held down; [mod:ctrl] CTRL is held down, but ALT is not; neither ALT nor CTRL is held down".

**Returns**

- **result**: `string` - value of the first satisfied clause in *options*, or no return (nil) if none of the conditions in *options* are satisfied.
- **target**: `string` - the target of the first satisfied clause in *options* (using either the `target=...` or `@...` conditional), nil if the clause does not explicitly specify a target, or no return (nil) if none of the conditions in *options* are satisfied.

**Details**

- Note that item links cannot be part of options string as they contain square brackets [], which get interpreted by the parser as conditions.
- This function is available in the RestrictedEnvironment, and is used to evaluate the options for secure macro commands.

## secureexecuterange

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-07-12

Calls a function for each pair within a table without propagating taint to the caller.

```lua
secureexecuterange(tbl, func, ...)
```

Blizzard UI call (Forever, `Blizzard_GamepadSmartNavigation/Utility.lua:376`):

```lua
secureexecuterange(buttonGroup.buttons, function(_, button)
```

**Arguments**

- **tbl**: `table` - The table to be traversed.
- **func**: `function` - The function to be called for each pair.
- **...**: Additional arguments to supply to the invoked function.

**Details**

- The supplied function will be called with the key and value of each pair within the table as the first two arguments, followed by any additional user-supplied arguments.
- Execution of the supplied function will be tainted in the following scenarios:
  - If the initial state of execution was insecure.
  - If the table pair currently being processed was insecurely inserted.
  - If the supplied function was created by insecure code.
- If execution is tainted during the processing of a single pair, the taint does not propagate to the processing of any remaining pairs within the supplied table.
- Errors that occur during the execution of the supplied function are discarded, and do not propagate to the caller. Additionally, errors do not prevent the function from being called for all remaining pairs within the supplied table so as to prevent insecure code from potentially changing the flow of execution.

**Patch changes**

Patch 9.1.5: Added.

## SelectQuestLogEntry

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Makes a quest in the quest log the currently selected quest.

```lua
SelectQuestLogEntry(questIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1186`):

```lua
SelectQuestLogEntry(GetQuestIndexForWatch(arg1)); -- More or less QuestLogFrameAbandonButton_OnClick, may want to consolidate
```

**Arguments**

- **questIndex**: `number` - quest log entry index to select, ascending from 1.

**Details**

- This function is called whenever the user clicks on a quest name in the quest log.
- It is necessary to call this function to allow other API functions that do not take a questIndex argument to return information about specific quests.

## SelectTrainerService

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Notifies the server that a trainer service has been selected.

```lua
SelectTrainerService(index)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:811`):

```lua
SelectTrainerService(skillIndex or (GetNumTrainerServices() + 1));
```

**Arguments**

- **index**: `number` - Index of the trainer service being selected. Note that indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)

**Returns**

nil

## SendChatMessage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-26

Sends a chat message.

```lua
SendChatMessage(msg [, chatType, languageID, target])
```

**Arguments**

- **msg**: `string` - The message to be sent. Large messages are truncated to max 255 characters, and only valid chat message characters are permitted.
- **chatType**: `string?` - The type of message to be sent, e.g. `"PARTY"`. If omitted, this defaults to `"SAY"`
- **languageID**: `number?` - The languageID used for the message. Only works with chatTypes `"SAY"` and `"YELL"`, and only if not in a group. If omitted the default language will be used: Orcish for the Horde and Common for the Alliance, as returned by `GetDefaultLanguage()`
- **target**: `string,number?` - The player name or channel number receiving the message for `"WHISPER"` or `"CHANNEL"` chatTypes.

**Details**

- Fires CHAT_MSG_* events, e.g. `CHAT_MSG_SAY` and `CHAT_MSG_CHANNEL`
- "RAID_WARNING" is accessible to raid leaders/assistants, or to all members of a party (when not in a raid)
- "WHISPER" works across all realms in a region, it's not restricted to connected realms and you don't need to have interacted with the recipient before.

**Patch changes**

Patch 9.1.0: Added "VOICE_TEXT"
Patch 8.2.5: Including Patch 1.13.3; Partially protected; "SAY", "YELL" and "CHANNEL" must be triggered by a hardware event 
Patch 5.1.0: Added "INSTANCE_CHAT" and removed "BATTLEGROUND"
Patch 5.0.4: Changed language argument from a string to a numeric languageID
Patch 2.4: Large messages are truncated to 255 characters and no longer trigger disconnects
Patch 2.0.1: Throws an error when attempting to speak a language you don't know
Patch 1.11.0: Added "RAID_WARNING" for raid leaders (subsequently available in party mode by all party members circa Patch 2.0)

## SendMail

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Sends in-game mail.

```lua
SendMail(recipient, subject [, body])
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1278`):

```lua
SendMail(SendMailNameEditBox:GetText(), SendMailSubjectEditBox:GetText(), SendMailBodyEditBox:GetText(), replyMailID);
```

**Arguments**

- **recipient**: `string` - Intended recipient of the mail.
- **subject**: `string` - Subject of the mail. Cannot be an empty string or `nil`, but may be whitespace, e.g. `" "`
- **body**: `string?` - Body of the mail.

**Details**

- Triggers `MAIL_SEND_SUCCESS` if mail was sent to the recipient's inbox, or `MAIL_FAILED` otherwise. Repeated calls to SendMail() are ignored until one of these events fire.

**Patch changes**

Patch 9.1.5: Protected when called from a (macro) script.

## SendSystemMessage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Prints a yellow CHAT_MSG_SYSTEM message.

```lua
SendSystemMessage(msg)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1198`):

```lua
SendSystemMessage(ERR_CANNOT_IGNORE_BN_FRIEND);
```

**Arguments**

- **msg**: `string` - The message to be sent. Fires `CHAT_MSG_SYSTEM`.

## SetAbandonQuest

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

Selects the currently selected quest to be abandoned.

```lua
SetAbandonQuest()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:365`):

```lua
SetAbandonQuest();
```

**Details**

- Quests are selected by calling `SelectQuestLogEntry()`.
- After calling this function, you can abandon the quest by calling `AbandonQuest()`

## SetAchievementComparisonUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-26

Sets the unit to be compared to.

```lua
success = SetAchievementComparisonUnit(unit)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:2064`):

```lua
SetAchievementComparisonUnit(unit);
```

**Arguments**

- **unit**: `string` : UnitId

**Returns**

- **success**: `boolean` - Returns true/false depending on whether the unit is valid.

**Triggers events**

- `INSPECT_ACHIEVEMENT_READY`, when your query has finished processing on the server and new information is available

## SetAchievementSearchString

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Starts a search for achievements containing the specified text.

```lua
searchFinished = SetAchievementSearchString(searchText)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:3606`):

```lua
AchievementFrame.HeaderDetails.Filters.SearchBox.fullSearchFinished = SetAchievementSearchString(self:GetText());
```

**Arguments**

- **searchText**: `string` - Text to search for in the achievements.

**Returns**

- **searchFinished**: `boolean` - true if the search is finished, false otherwise.

**Triggers events**

- `ACHIEVEMENT_SEARCH_UPDATED`, when the search has finished and the filtered results are available.

**Patch changes**

Patch 7.0.3: Added.

## SetActionBarToggles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the visible state for each action bar.

```lua
SetActionBarToggles(bottomLeftState, bottomRightState, sideRightState, sideRight2State, alwaysShow)
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Frame/ActionBars.lua:24`):

```lua
SetActionBarToggles(unpack(ActionBarSettingsTogglesCache));
```

**Arguments**

- **bottomLeftState**: Flag - 1 if the left-hand bottom action bar is to be shown, 0 or nil otherwise.
- **bottomRightState**: Flag - 1 if the right-hand bottom action bar is to be shown, 0 or nil otherwise.
- **sideRightState**: Flag - 1 if the first (outer) right side action bar is to be shown, 0 or nil otherwise.
- **sideRight2State**: Flag - 1 if the second (inner) right side action bar is to be shown, 0 or nil otherwise.
- **alwaysShow**: Flag - 1 if the bars are always shown, 0 or nil otherwise.

**Details**

Note that this doesn't actually change the action bar states directly, it simply registers the desired states for the next time the game is loaded. The states during play are in the variables SHOW_MULTI_ACTIONBAR_1, SHOW_MULTI_ACTIONBAR_2, SHOW_MULTI_ACTIONBAR_3, SHOW_MULTI_ACTIONBAR_4, and reflected by calling MultiActionBar_Update().

## SetActiveTalentGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-25

Sets the active talent group of the player. This is the 5 second cast that occurs when clicking the `Activate These Talents` button in the talent pane.

```lua
SetActiveTalentGroup(groupIndex);
```

**Arguments**

- **groupIndex**: `number` - Ranging from `1` to `2` (primary/secondary talent group). To get the current one use `GetActiveTalentGroup()`

**Details**

- Nothing will happen if the **groupIndex** is the currently active talent group

## SetBattlefieldScoreFaction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the faction to show on the battlefield scoreboard.

```lua
SetBattlefieldScoreFaction([faction])
```

Blizzard UI call (Forever, `Blizzard_PVPMatch/Camelot/PVPMatchResults.lua:179`):

```lua
SetBattlefieldScoreFaction(tab.factionEnum);
```

**Arguments**

- **faction**: `number` - nil = All, 0 = Horde, 1 = Alliance

## SetBinding

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets a key binding to an action.

```lua
ok = SetBinding(key [, command, mode])
```

Blizzard UI call (Forever, `Blizzard_Settings_Shared/Blizzard_Keybindings.lua:437`):

```lua
SetBinding(unbindKey, nil, C_KeyBindings.GetBindingContextForAction(action));
```

**Arguments**

- **key**: `string` - Any binding string accepted by World of Warcraft. For example: "ALT-CTRL-F", "SHIFT-T", "W", "BUTTON4".
- **command**: `string?` - Any name attribute value of a Bindings.xml-defined binding, or an action command string, or nil to unbind all bindings from key. For example:
* "SITORSTAND" : a Bindings.xml-defined binding to toggle between sitting and standing
* "CLICK PlayerFrame:LeftButton" : Fire a left-click on the PlayerFrame.
* "SPELL Bloodrage" :  Cast Bloodrage.
* "ITEM Hearthstone" : Use 
* "MACRO Foo" : Run a macro called "Foo"
* "MACRO 1" : Run a macro with index 1.
- **mode**: `number?` - 1 if the binding should be saved to the currently loaded binding set (default), or 2 if to the alternative.

**Returns**

- **ok**: `boolean` - 1 if the binding has been changed successfully, nil otherwise.

**Details**

- There are two binding sets: per-account and per-character bindings; of which one may be presently loaded (`LoadBindings`). You may look up which one is currently loaded using `GetCurrentBindingSet()`.
- A single binding can only be bound to a single command at a time, although multiple bindings may be bound to the same command. The Key Bindings UI will only show the first two bindings, but there is no limit to the number of keys that can be used for the same command.
- The Key Bindings UI will update immediately should this function succeed. However, bindings are not saved without an explicit `SaveBindings()` call. Unless saved, bindings will reset on next log-in / bindings load.
- A list of default FrameXML bindings.xml-defined actions is available: BindingID.
- The Addon API doesn't know what the default binding is for any single action. You can set them all to their defaults by calling ``LoadBindings`(DEFAULT_BINDINGS)`; this is an all-or-nothing action.
- If you set bindings using this API, they will be **permanently saved** to the current set, if you want more control of what bindings are loaded, you may want to use `SetOverrideBindingClick` to enable them for each login session.

## SetBindingClick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets a binding to click the specified Button widget.

```lua
ok = SetBindingClick(key, buttonName[, button])
```

**Arguments**

- **key**: `string` - Any binding string accepted by World of Warcraft. For example: "ALT-CTRL-F", "SHIFT-T", "W", "BUTTON4".
- **buttonName**: `string` - Name of the button you wish to click.
- **button**: `string` - Value of the button argument you wish to pass to the OnClick handler with the click; "LeftButton" by default.

**Returns**

- **ok**: `boolean` - 1 if the binding has been changed successfully, nil otherwise.

**Details**

- This function is functionally equivalent to the following statement.
 ok = `SetBinding`("key", "CLICK " .. buttonName .. (button and (":" .. button) or ""));
- A single binding can only be bound to a single command at a time, although multiple bindings may be bound to the same command. The Key Bindings UI will only show the first two bindings, but there is no limit to the number of keys that can be used for the same command.
- You must use `SetBinding` to unbind a key.

## SetBindingItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets a binding to use a specified item.

```lua
ok = SetBindingItem(key, item)
```

**Arguments**

- **key**: `string` - Any binding string accepted by World of Warcraft. For example: "ALT-CTRL-F", "SHIFT-T", "W", "BUTTON4".
- **item**: `string` - Item name (or item string) you want the binding to use. For example: "Hearthstone", "item:6948"

**Returns**

- **ok**: `boolean` - 1 if the binding has been changed successfully, nil otherwise.

**Details**

- This function is functionally equivalent to the following statement.
 ok = `SetBinding`("key", "ITEM " .. item);
- A single binding can only be bound to a single command at a time, although multiple bindings may be bound to the same command. The Key Bindings UI will only show the first two bindings, but there is no limit to the number of keys that can be used for the same command.
- You must use `SetBinding` to unbind a key.

## SetBindingMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets a binding to click the specified button object.

```lua
ok = SetBindingMacro(key, macroName or macroId)
```

**Arguments**

("key", "macroName") or ("key", macroId)
- **key**: `string` - Any binding string accepted by World of Warcraft. For example: "ALT-CTRL-F", "SHIFT-T", "W", "BUTTON4".
- **macroName**: `string` - Name of the macro you wish to execute.
- **macroId**: `number` - Index of the macro you wish to execute.

**Returns**

- **ok**: `boolean` - 1 if the binding has been changed successfully, nil otherwise.

**Details**

- This function is functionally equivalent to the following statement.
 ok = `SetBinding`("key", "MACRO " .. macroName);
- A single binding can only be bound to a single command at a time, although multiple bindings may be bound to the same command. The Key Bindings UI will only show the first two bindings, but there is no limit to the number of keys that can be used for the same command.
- You must use `SetBinding` to unbind a key.

## SetBindingSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets a binding to cast the specified spell.

```lua
ok = SetBindingSpell(key, spell)
```

**Arguments**

- **key**: `string` - Any binding string accepted by World of Warcraft. For example: "ALT-CTRL-F", "SHIFT-T", "W", "BUTTON4".
- **spell**: `string` - Name of the spell you wish to cast when the binding is pressed.

**Returns**

- **ok**: `boolean` - 1 if the binding has been changed successfully, nil otherwise.

**Details**

- This function is functionally equivalent to the following statement.
 ok = `SetBinding`("key", "SPELL " .. spell);
- A single binding can only be bound to a single command at a time, although multiple bindings may be bound to the same command. The Key Bindings UI will only show the first two bindings, but there is no limit to the number of keys that can be used for the same command.
- You must use `SetBinding` to unbind a key.

## SetChannelOwner

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the channel owner.
----
- ***Arguments***
- **channel**: channel name to be changed
- **newowner**: the new owner of the channel
----
- ***Example***

```lua
SetChannelOwner(channel, newowner)
SetChannelOwner("myFriends", "Sij");
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:2900`):

```lua
SetChannelOwner(contextData.channelName, UnitPopupSharedUtil.GetFullPlayerName(contextData));
```

## SetChannelPassword

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Changes the password of the current channel.

```lua
SetChannelPassword(channelName, password)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:970`):

```lua
SetChannelPassword(name, password);
```

**Arguments**

- **channelName**: `string` - The name of the channel.
- **password**: `any` - The password to assign to the channel.

## SetCurrencyBackpack

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Alters the backpack tracking state of a currency.

```lua
SetCurrencyBackpack(id, backpack)
```

Blizzard UI call (Era, `Blizzard_TokenUI/Blizzard_TokenUI.lua:251`):

```lua
SetCurrencyBackpack(TokenFrame.selectedID, 0);
```

**Arguments**

- **id**: Number - Index of the currency in the currency list to alter tracking of.
- **backpack**: Number - 1 to track; 0 to clear tracking.

**Details**

- This function affects the isWatched return value of `GetCurrencyListInfo`.
- Information about watched currencies is accessible using `GetBackpackCurrencyListInfo`.

## SetCurrencyUnused

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Marks/unmarks a currency as unused.

```lua
SetCurrencyUnused(id, unused)
```

**Arguments**

- **id**: Number - Index of the currency in the currency list to alter unused status of.
- **unused**: Number - 1 to mark the currency as unused; 0 to mark the currency as used.

**Details**

- When a currency is marked as unused, it is is placed under the "Unused" header in the currency list; this is always the last header in the list. This alters the currency's index in the currency list.
- The isUnused return value of `GetCurrencyListInfo` can be used to get the current state.

## seterrorhandler

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the error handler to the given function.

```lua
seterrorhandler(errFunc)
```

Blizzard UI call (Forever, `Blizzard_ScriptErrors/Blizzard_ScriptErrors.lua:101`):

```lua
seterrorhandler(HandleLuaError);
```

**Arguments**

- **errFunc**: `function` - The function to call when an error occurs. The function is passed a single argument containing the error message.

## SetFactionActive

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Flags the specified faction as active in the reputation window.

```lua
SetFactionActive(index)
```

**Arguments**

- **index**: `number` - The index of the faction to mark active, ascending from 1.

**Patch changes**

Patch 1.10.0: Added.

## SetFactionInactive

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Flags the specified faction as inactive in the reputation window.

```lua
SetFactionInactive(index)
```

**Arguments**

- **index**: `number` - The index of the faction to mark inactive, ascending from 1.

**Patch changes**

Patch 1.10.0: Added.

## SetGuildBankTabInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the name and icon of a guild bank tab.

```lua
SetGuildBankTabInfo(tab, name, icon)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:903`):

```lua
SetGuildBankTabInfo(tab, text, iconTexture);
```

**Arguments**

- **tab**: `number` - Bank Tab to edit.
- **name**: `string` - New tab name.
- **icon**: `number` - FileID of the new icon texture.

## SetGuildBankTabPermissions

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Modifies the permissions for a guild bank tab.

```lua
SetGuildBankTabPermissions(tab, index, enabled)
```

Blizzard UI call (Forever, `Blizzard_GuildControlUI/Blizzard_GuildControlUI.lua:146`):

```lua
SetGuildBankTabPermissions(self:GetParent():GetParent().tabIndex, self:GetID(), self:GetChecked());
```

**Arguments**

- **tab**: `number` - Bank Tab to edit.
- **index**: `number` - Index of Permission to edit.
- **enabled**: `boolean` - true or false to Enable or Disable permission.

**Details**

Use GuildControlSetRank() to set what rank you are editting permissions for. Will not save until GuildControlSaveRank() is called. 

Current Known Index Values: 
1 = View Tab 
2 = Deposit Item

## SetGuildBankText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Modifies info text for a tab.

```lua
SetGuildBankText(tab, infoText)
```

**Arguments**

- **tab**: `number` - Bank Tab to edit.
- **infoText**: `string` - Text to set, at most 2047 characters

**Details**

- Although the function accepts up to 2047 characters, the standard interface displays only 500.

## SetGuildBankWithdrawGoldLimit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the gold withdraw limit for the guild bank.

```lua
SetGuildBankWithdrawGoldLimit(amount)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2696`):

```lua
SetGuildBankWithdrawGoldLimit(amount);
```

**Arguments**

- **amount**: `number` - the amount of gold to withdraw per day

**Details**

Sets the value of the Gold Withdrawal field for the current rank (used for repairs and direct withdrawls).  These changes are not saved until a call to GuildControlSaveRank() is made.  In order to actually withdraw or use guild repairs, the flags for those actions must be set using GuildControlSetRankFlag().

## SetGuildInfoText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the guild info text.

```lua
SetGuildInfoText(text)
```

**Arguments**

- **"text"**: `string` - The text to set as the guild info.

## SetGuildRosterSelection

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Selects a guild member in the roster.
----

```lua
SetGuildRosterSelection(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:283`):

```lua
SetGuildRosterSelection(0);
```

**Arguments**

- index**<dl><dd>The index of the current selected guild member in the guild roster or 0 to clear selection.</dd></dl>
----

**Returns**

<dl><dd>None</dd></dl>
----

## SetGuildRosterShowOffline

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the show offline guild members flag.

```lua
SetGuildRosterShowOffline(enabled)
```

**Arguments**

- **enabled**: `boolean` - True includes all guild members; false filters out offline guild members.

**Details**

- Triggers `GUILD_ROSTER_UPDATE` if filtering mode has changed -- facilitating a customary call to `GuildRoster()` if this event is registered.

## SetLFGComment

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Sets the comment in the LFG browser.

```lua
SetLFGComment(comment)
```

**Returns**

none

## SetLootThreshold

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets the loot quality threshold for group/master loot.

```lua
SetLootThreshold(threshold)
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:3408`):

```lua
SetLootThreshold(self:GetID());
```

**Arguments**

- **threshold**: `number` - The loot quality to start using the current loot method with.

| Value | Description |
|---|---|
| 2 | Uncommon |
| 3 | Rare |
| 4 | Epic |
| 5 | Legendary |
| 6 | Artifact |

**Details**

- This function throws an error with Poor (0) or Common (1) qualities, but it is possible to set these lower thresholds using `SetLootMethod()` with "master" as the first argment and 0 or 1 and the third.  e.g. 
```lua
SetLootMethod("master","player",1)
```

- Calling this while the loot method is changing will revert to the original loot method.  To account for this, use `C_Timer.After()` to delay setting the threshold until a moment later. e.g. 
```lua
C_Timer.After(1, function() SetLootMethod(2) end)
```

## SetMacroSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-27

Changes the spell used for dynamic feedback for a macro.

```lua
SetMacroSpell(index, spell [, target])   or   SetMacroSpell(name, spell [, target])
```

**Arguments**

- **index**: `number` - Index of the macro, using the values 1-36 for the first page and 37-54 for the second.
- **name**: `string` - Name of a macro.
- **spell**: `string` - Localized name of a spell to assign.
- **target**: `string` : UnitId - The unit to assign (for range indication).

**Details**

- When assigned to an action button, macros can provide dynamic feedback such as range indication, cooldown, and charges/quantity remaining.
- Normally, this dynamic feedback corresponds the action that the macro will take; however, this function directs the macro to provide feedback based on a particular spell instead.
- This only changes the visual cues appearing on the action buttons, but not the actual logic.  Clicking an action button executes the macro as written.

## SetModifiedClick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Assigns the given modifier key to the given action.

```lua
SetModifiedClick(action, key)
```

Blizzard UI call (Forever, `Blizzard_ClickBindingUI/Blizzard_ClickBindingUI.lua:399`):

```lua
SetModifiedClick("MOUSEOVERCAST", modifierKey);
```

**Arguments**

- **action**: `string` - The action to set a key for. Actions defined by Blizzard:
AUTOLOOTTOGGLE, CHATLINK, COMPAREITEMS, DRESSUP, FOCUSCAST, OPENALLBAGS, PICKUPACTION, QUESTWATCHTOGGLE, SELFCAST, SHOWITEMFLYOUT, SOCKETITEM, SPLITSTACK, STICKYCAMERA, TOKENWATCHTOGGLE
- **key**: `string` - The key to assign. Must be one of:
 ALT, CTRL, SHIFT, NONE

**Details**

The game only provides user options for changing the AUTOLOOTTOGGLE, FOCUSCAST and SELFCAST modifiers. All other modifiers are set to "SHIFT" by default, except for DRESSUP and SOCKETITEM, which are set to "CTRL".

An additional modifier SHOWMULTICASTFLYOUT exists, but was only used in the shaman totem UI, which was removed from the game in Patch 4.0.1.

## SetMoveEnabled

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
SetMoveEnabled()
```

**Patch changes**

Patch 8.2.0: Added.

## SetMultiCastSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-10-11

Sets the totem spell for a specific totem bar slot.

```lua
SetMultiCastSpell(actionID, spellID)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/MultiCastActionBarFrame.lua:522`):

```lua
SetMultiCastSpell(parent.parent.actionButton:CalculateAction(), self.spellId);
```

**Arguments**

- **actionID**: `number` - The totem bar slot number.
{| class="darktable"
  |-
  ! rowspan="2" | Call of the...
  ! colspan="4" | Totem slot
  |-
  ! Fire
  ! Earth
  ! Water
  ! Air
  |-
  | Elements   || 133 || 134 || 135 || 136
  |-
  | Ancestors || 137 || 138 || 139 || 140
  |-
  | Spirits     || 141 || 142 || 143 || 144
  |}

- **spellId**: `number` - The global spell number, found on Wowhead or through COMBAT_LOG_EVENT.

## SetOptOutOfLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Sets whether to automatically pass on all loot.

```lua
SetOptOutOfLoot(optOut)
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:3468`):

```lua
SetOptOutOfLoot(true);
```

**Arguments**

- **optOut**: `boolean` - 1 to make the player pass on all loot, nil otherwise.

## SetOverrideBinding

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets an override key binding.

```lua
SetOverrideBinding(owner, isPriority, key, command)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:542`):

```lua
SetOverrideBinding(GetHandleFrame(self), true, key, nil);
```

**Arguments**

- **owner**: Frame - The frame this binding "belongs" to; this can later be used to clear all override bindings belonging to a particular frame.
- **isPriority**: `boolean` - true if this is a priority binding, false otherwise. Both types of override bindings take precedence over normal bindings.
- **key**: `string` - Binding to bind the command to. For example, "Q", "ALT-Q", "ALT-CTRL-SHIFT-Q", "BUTTON5"
- **command**: String/nil - Any name attribute value of a Bindings.xml-defined binding, or an action command string; nil to remove an override binding. For example:
* "SITORSTAND" : a Bindings.xml-defined binding to toggle between sitting and standing
* "CLICK PlayerFrame:LeftButton" : Fire a left-click on the PlayerFrame.
* "SPELL Bloodrage" :  Cast Bloodrage.
* "ITEM Hearthstone" : Use 
* "MACRO Foo" : Run a macro called "Foo"
* "MACRO 1" : Run a macro with index 1.
- **mode**: `number` - 1 if the binding should be saved to the currently loaded binding set (default), or 2 if to the alternative.

**Details**

- Override bindings take precedence over the normal `SetBinding` bindings. Priority override bindings take precedence over non-priority override bindings.
- Override bindings are never saved, and will be wiped by an interface reload.

## SetOverrideBindingClick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Sets an override binding that performs a button click.

```lua
SetOverrideBindingClick(owner, isPriority, key, buttonName[, mouseClick])
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:561`):

```lua
SetOverrideBindingClick(GetHandleFrame(self), priority, key, name, button);
```

**Arguments**

- **owner**: Frame - The frame this binding "belongs" to; this can later be used to clear all override bindings belonging to a particular frame.
- **isPriority**: `boolean` - true if this is a priority binding, false otherwise. Both types of override bindings take precedence over normal bindings.
- **key**: `string` - Binding to bind the command to. For example, "Q", "ALT-Q", "ALT-CTRL-SHIFT-Q", "BUTTON5"
- **buttonName**: `string` - Name of the button widget this binding should fire a click event for.
- **mouseClick**: `string` - Mouse button name argument passed to the OnClick handlers.

**Details**

- Override bindings take precedence over the normal `SetBinding` bindings. Priority override bindings take precedence over non-priority override bindings.
- Override bindings are never saved, and will be wiped by an interface reload.
- You cannot use this function to clear an override binding; use `SetOverrideBinding` instead.

## SetOverrideBindingItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Creates an override binding that uses an item when triggered.

```lua
SetOverrideBindingItem(owner, isPriority, key, item)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:595`):

```lua
SetOverrideBindingItem(GetHandleFrame(self), priority, key, item);
```

**Arguments**

- **owner**: Frame - The frame this binding "belongs" to; this can later be used to clear all override bindings belonging to a particular frame.
- **isPriority**: `boolean` - true if this is a priority binding, false otherwise. Both types of override bindings take precedence over normal bindings.
- **key**: `string` - Binding to bind the command to. For example, "Q", "ALT-Q", "ALT-CTRL-SHIFT-Q", "BUTTON5"
- **item**: `string` - Name or item link of the item to use when binding is triggered.

**Details**

- Override bindings take precedence over the normal `SetBinding` bindings. Priority override bindings take precedence over non-priority override bindings.
- Override bindings are never saved, and will be wiped by an interface reload.
- You cannot use this function to clear an override binding; use `SetOverrideBinding` instead.

## SetOverrideBindingMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Creates an override binding that runs a macro.

```lua
SetOverrideBindingMacro(owner, isPriority, key, macro)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:587`):

```lua
SetOverrideBindingMacro(GetHandleFrame(self), priority, key, macro);
```

**Arguments**

- **owner**: Frame - The frame this binding "belongs" to; this can later be used to clear all override bindings belonging to a particular frame.
- **isPriority**: `boolean` - true if this is a priority binding, false otherwise. Both types of override bindings take precedence over normal bindings.
- **key**: `string` - Binding to bind the command to. For example, "Q", "ALT-Q", "ALT-CTRL-SHIFT-Q", "BUTTON5"
- **macro**: `string` - Name or index of the macro to run.

**Details**

- Override bindings take precedence over the normal `SetBinding` bindings. Priority override bindings take precedence over non-priority override bindings.
- Override bindings are never saved, and will be wiped by an interface reload.
- You cannot use this function to clear an override binding; use `SetOverrideBinding` instead.

## SetOverrideBindingSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Creates an override binding that casts a spell

```lua
SetOverrideBindingSpell(owner, isPriority, key, spell)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:577`):

```lua
SetOverrideBindingSpell(GetHandleFrame(self), priority, key, spell);
```

**Arguments**

- **owner**: Frame - The frame this binding "belongs" to; this can later be used to clear all override bindings belonging to a particular frame.
- **isPriority**: `boolean` - true if this is a priority binding, false otherwise. Both types of override bindings take precedence over normal bindings.
- **key**: `string` - Binding to bind the command to. For example, "Q", "ALT-Q", "ALT-CTRL-SHIFT-Q", "BUTTON5"
- **spell**: `string` - Name of the spell you want to cast when this binding is triggered.

**Details**

- Override bindings take precedence over the normal `SetBinding` bindings. Priority override bindings take precedence over non-priority override bindings.
- Override bindings are never saved, and will be wiped by an interface reload.
- You cannot use this function to clear an override binding; use `SetOverrideBinding` instead.

## SetPetStablePaperdoll

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

__NOTOC__
Sets the paperdoll model in the pet stable to a new player model.

```lua
SetPetStablePaperdoll(modelObject)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:31`):

```lua
SetPetStablePaperdoll(PetStableModel);
```

**Arguments**

- **modelObject**: PlayerModel - The model of the pet to display.

**Returns**

None

**Details**

This method does not cause the model to be shown. The model still needs its Show() method called afterward.

## SetPortraitToTexture

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-09-24

Applies a circular mask to a texture, making it resemble a portrait.

```lua
SetPortraitToTexture(texture, path)
```

**Arguments**

- **texture**: `Texture`
- **path**: `string`

**Patch changes**

Patch 10.2.0: The `texture` parameter must now be a texture object. Previously, it could be a string that named a global texture object.

## SetPrimaryTalentTree

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2020-01-08

Sets your primary talent tree.

```lua
SetPrimaryTalentTree(talentTabId)
```

**Arguments**

- **talentTabId**: Number - tab to make your primary tree.

**Patch changes**

- Patch 5.0.4: Removed.

## SetPVP

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Sets the player's PvP flag.

```lua
SetPVP(flag)
```

**Arguments**

- **flag**: `number`

**Details**

- `TogglePVP()` is equivalent to `SetPVP(not GetPVPDesired())`
- This setting is different from war mode.

## SetPVPRoles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sets which roles the player is willing to perform in PvP battlegrounds.

```lua
SetPVPRoles(tank, healer, dps)
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/PVPHelper.lua:295`):

```lua
SetPVPRoles(PVPRoleCheckPopup.TankIcon.checkButton:GetChecked(),
```

**Arguments**

- **tank**: `boolean` - true if the player is willing to tank, false otherwise.
- **healer**: `boolean` - true if the player is willing to heal, false otherwise.
- **dps**: `boolean` - true if the player is willing to deal damage, false otherwise.

**Triggers events**

- `PVP_ROLE_UPDATE`

**Patch changes**

Patch 5.3.0: Added.

## SetRaidSubgroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Move a raid member from his current subgroup into a different (non-full) subgroup.
----
- ***Arguments***
*index = ID of raidmember (1 ... MAX_RAID_MEMBERS)*
*subgroup = raid subgroup number (1 ... 8)*
----
- ***Example***
Move raid member with ID=25 into group 3
----
- ***Description***
(As of 3.1, this no longer accurate. Raid indices now reorder themselves every time the raid layout changes.) 
  Regarding the corrispondance of raid indecies to players.  Let C be the list of players in a raid ordered by their raid index.  It appears that after any series of changes is made to the raid, at the end all players from C still in the raid will retain their original ordering (even if they left and rejoined the raid), with new members existing at any index 0<i<=40.
----

```lua
SetRaidSubgroup(index, subgroup)
SetRaidSubgroup(25, 3);
```

Blizzard UI call (Forever, `Blizzard_RaidUI/Mainline/Blizzard_RaidUI.lua:607`):

```lua
SetRaidSubgroup(raidButton:GetID(), TARGET_RAID_SLOT:GetParent():GetID());
```

## SetSelectedArtifact

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-29

__NOTOC__
Sets the selected artifact to an archaeology race.

```lua
SetSelectedArtifact(raceIndex)
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:599`):

```lua
SetSelectedArtifact(RaceID, ArtifactID);
```

**Arguments**

- **raceIndex**: int - Index of the race to select.

## SetSelectedAuctionItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Selects a specific item in the auction house
----
- ***Arguments***
(String type, Number index)
- **type**: One of the following:
    - **"list"**: An item up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: An item the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: An item the player has up for auction, the "Auctions" tab in the dialog.
- **index**: The index of the item in the list to retrieve info from (normally 1-50, inclusive)

```lua
SetSelectedAuctionItem(type, index)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:506`):

```lua
SetSelectedAuctionItem("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame));
```

## SetSelectedSkill

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Selects a skill line in the skill window.

```lua
SetSelectedSkill(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:12`):

```lua
SetSelectedSkill(0);
```

**Arguments**

- **index**: `number` - The index of a line in the skills window. Does nothing when used on a header.

**Patch changes**

Patch 4.0.1: Removed.

## SetSpecialization

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Selects a specialization.

```lua
SetSpecialization(specIndex [, isPet])
```

Blizzard UI call (Era, `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:70`):

```lua
SetSpecialization(self.data.previewSpec, self.data.isPet);
```

**Arguments**

- **specIndex**: `number` - Index of the specialization to select, ascending from 1.
- **isPet**: `boolean?` - if true, set the select a specialization for the player's pet, otherwise, select a specialization for the player.

**Details**

- Fails silently if you/your pet already have selected a specialization.

**Patch changes**

Patch 5.0.4: Added.

## SetSuperTrackedQuestID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Changes the quest ID actively being tracked. Replaces `SetSuperTrackedQuestID`.

```lua
C_SuperTrack.SetSuperTrackedQuestID(questID)
```

Blizzard UI call (Era, `Blizzard_SharedMapDataProviders/WorldQuestDataProvider.lua:420`):

```lua
SetSuperTrackedQuestID(self.questID);
```

**Arguments**

- **questID**: `number`

**Patch changes**

Patch 9.0.1: Added.

## SetTaxiMap

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Sets the texture to use for the taxi map.

```lua
SetTaxiMap(texture)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Shared/TaxiFrame.lua:51`):

```lua
SetTaxiMap(self.InsetBg);
```

**Arguments**

- **texture**: `string` - The path to the texture to use for the taxi map.

**Returns**

nil

## SetTradeSkillInvSlotFilter

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Set the inventory slot type filter.
----
- ***Arguments***
 Number slotIndex, Boolean onOff, Boolean exclusive
- **slotIndex**: The index of the specific slot
- **onOff**: On = true, Off = false
- **exclusive(Optional)**: Sets if the slot is the only slot to be selected. If not set it's handled as Off. On = true, Off = false
----
- ***Returns***
 nil
----
- ***Example***
Sets the filter to select slotIndex 3 and 5. First slotIndex have to be exclusive enabled.

```lua
SetTradeSkillInvSlotFilter(slotIndex, onOff{, exclusive} )
SetTradeSkillInvSlotFilter(3, 1, 1);
SetTradeSkillInvSlotFilter(5, 1);
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:96`):

```lua
SetTradeSkillInvSlotFilter(filterIndex, filtered, 1);
```

## SetTradeSkillItemLevelFilter

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Sets a filter on the open recipe list window based on minimum level to use.

```lua
nil = SetTradeSkillItemLevelFilter(minLevel, maxLevel)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:642`):

```lua
SetTradeSkillItemLevelFilter(minLevel, maxLevel);
```

**Arguments**

- **minLevel**: `number` - minimum level to pass filter
- **maxLevel**: `number` - maximum level to pass filter

**Details**

Opening a new tradeskill window resets the filter to 0, 0. Closing and re-opening the same tradeskill's window does not reset the filter.
- **minLevel**
 0 removes the lower end of the filter.
 -1 seems to do nothing.
 1 for Inscription filters out inks, and all First Aid skills.
- **maxLevel**
 0 removes the higher end of the filter.
 -1 seems to filter everything out.

## SetTradeSkillSubClassFilter

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Sets the subclass filter.

```lua
SetTradeSkillSubClassFilter(slotIndex, onOff{, exclusive})
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:110`):

```lua
SetTradeSkillSubClassFilter(0);
```

**Arguments**

- **slotIndex**: The index of the specific slot
- **onOff**: On = 1, Off = 0
- **exclusive(Optional)**: Sets if the slot is the only slot to be selected. If not set it's handled as Off. On = 1, Off = 0

**Patch changes**

Patch 5.0.4: Removed.

## SetTrainerServiceTypeFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

__NOTOC__
Sets the status of a skill filter in the trainer window.

```lua
SetTrainerServiceTypeFilter(type, status [, exclusive])
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:235`):

```lua
SetTrainerServiceTypeFilter(filter, not IsSelected(filter));
```

**Arguments**

- **type**: `string` - filter to set the status for:
*"available" (can learn)
*"unavailable" (can't learn)
*"used" (already known)
- **status**: Flag - 1 to show, 0 to hide items matching the specified filter. (Note that this is likely a bug as GetTrainerServiceTypeFilter returns a boolean now.)
- **exclusive**: ? - ?

**Patch changes**

Patch 6.0.2: Gained "exclusive" return.

## SetTurnEnabled

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
SetTurnEnabled()
```

**Patch changes**

Patch 8.2.0: Added.

## SetupFullscreenScale

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Sizes a frame to take up the entire screen regardless of screen resolution.

```lua
SetupFullscreenScale(frame)
```

**Arguments**

- **frame**: The frame to manipulate.

**Patch changes**

Patch 1.12: Added. Replaces `SetupWorldMapScale()`

## SetView

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Sets the camera to a predefined camera position (1-5).

```lua
SetView(viewIndex)
```

**Arguments**

- **viewIndex**: `number` - The view index (1-5) to return to (1 is always first person, and cannot be saved with SaveView)

**Details**

- If SaveView has not previously been used on the view index, then your camera will be set to a preset position and angle.
- The first view index defaults to first person.
- The last position loaded is stored in the CVar cameraView.

## SetWatchedFactionIndex

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Watches a faction in the reputation window.

```lua
SetWatchedFactionIndex(index)
```

**Arguments**

- **index**: `number` - The index of the faction to watch, ascending from 1; out-of-range values will clear the watched faction.

**Patch changes**

Patch 1.10.0: Added.

## ShiftQuestWatches

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-26

Exchanges the order of two watched quests.

```lua
ShiftQuestWatches(id1, id2)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1515`):

```lua
ShiftQuestWatches(GetQuestWatchIndex(questLogIndex), GetQuestWatchIndex(VISIBLE_WATCHES[indexEnd]));
```

**Arguments**

- **id1, id2**: Number - Indices of the quest watches (ascending from 1 to the number of currently watched quests) to exchange positions of.

**Patch changes**

- Patch 6.0.2: Removed.
- Patch 3.3.3: Added.

## ShowQuestComplete

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-31

Shows the completion dialog for a complete, auto-completable quest.

```lua
ShowQuestComplete(questID)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AutoQuestPopUpTracker.lua:69`):

```lua
ShowQuestComplete(questID);
```

**Arguments**

- **questID**: `number` - id of the quest which is complete and auto-completable.

**Details**

- Auto-completable quests can be turned in anywhere in the world, instead of requiring interaction with a specific NPC.

**Triggers events**

- `QUEST_COMPLETE`, when completion/reward information is available.

**Patch changes**

Patch 4.0.1: Added.

## ShowRepairCursor

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

__NOTOC__
Puts the cursor in repair mode.

```lua
ShowRepairCursor()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:1149`):

```lua
ShowRepairCursor();
```

**Arguments**

none

**Returns**

nil

## SignPetition

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Signs the currently viewed petition.

```lua
SignPetition()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:2912`):

```lua
SignPetition();
```

## SocketItemToArtifact

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-29

__NOTOC__
Adds a keystone to the selected archaeology artifact.

```lua
keystoneAdded = SocketItemToArtifact()
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:714`):

```lua
SocketItemToArtifact();
```

**Returns**

- **keystoneAdded**: `boolean` - True if the keystone is successfully added.

## SortAuctionItems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Sorts the auction house display. Deprecated around Patch 2.0, see `SortAuctionSetSort()` which is almost functionally the same.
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
    - **"buyout"**: An item the player has up for auction, the "Auctions" tab in the dialog.  This is normally not shown as a separate sortable column (but is enabled with the AuctionSort adddon).
----
- ***Example***
- ***Result***
The results on the "Browse" tab are sorted by bid.
----
- ***Details***
 There is no way to specifically set the direction of the sort.  It reverses the previous direction.  See also: IsAuctionSortReversed(type, sort)

```lua
SortAuctionItems(type, sort)
SortAuctionItems("list", "bid");
```

## SortAuctionSetSort

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Sets the column by which the auction house sorts query results. This applies after the next search query or call to SortAuctionApplySort(type)

```lua
SortAuctionSetSort(type, column, reverse)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:557`):

```lua
SortAuctionSetSort(sortTable, sort, not row.reverse);
```

**Arguments**

- **type**: `string` -  One of the following:
*"list" - For items up for purchase, the "Browse" tab.
*"bidder" - For items the player has bid on, the "Bids" tab.
*"owner" - For items the player has posted, the "Auctions" tab.
- **column**: `string` -  One of the following:
*"quality" - The rarity of the item.
*"level" - The minimum required level (if any). Only applies to "list" and "bidder" type views.
*"status" - When the type is "list" this is the seller's name. For the "owner" type it is the high bidder's name.
*"duration" - The amount of time left in the auction.
*"bid" - The current bid amount for an auction.
*"name" - The name of the item. This is a hidden column.
*"buyout" - Buyout for the auction. This is a hidden column.
*"unitprice" - Per-item (not per-stack) buyout price. This is a hidden and undocumented column.
- **reverse**: `boolean` - Should the sort order be reversed.

## SortGuildRoster

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Sorts the guild roster on a certain column.
----
<dl><dt>*Arguments*<dt></dl>
<dl><dd>**sort** The column for sorting. Chose from: {"name", "rank", "note", "online", "zone", "level",  "class"}<dd></dl>
----
<dl><dt>*Returns*<dt></dl>
<dl><dd>Nothing.<dd></dl>
----
<dl><dt>*Example*<dt></dl>
<pre>SortGuildRoster( "level" );</pre>
<hr />

## SortQuestWatches

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Sorts watched quests by proximity to the player character.

```lua
changed = SortQuestWatches()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:392`):

```lua
if ( SortQuestWatches() ) then
```

**Returns**

- **changed**: `boolean` - true if any change to the order of watched quests was made, false otherwise.

**Patch changes**

- 
- 
-

## SpellCanTargetUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the spell awaiting target selection can be cast on the unit.

```lua
canTarget = SpellCanTargetUnit(unitId)
```

**Arguments**

- **unitId**: `string` (UnitId) - The unit to check.

**Returns**

- **canTarget**: `boolean` - Whether the spell can target the given unit.

**Details**

This will check for range, but not for LOS.

## SpellGetVisibilityInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Checks if the spell should be visible, depending on spellId and raid combat status

```lua
hasCustom, alwaysShowMine, showForMySpec = SpellGetVisibilityInfo(spellId, visType)
```

**Arguments**

- **spellId**: `number` - The ID of the spell to check
- **visType**: `string` - either "RAID_INCOMBAT" if in combat, "RAID_OUTOFCOMBAT" otherwise

**Returns**

- **hasCustom**: `boolean` - whether the spell visibility should be customized, if false it means always display
- **alwaysShowMine**: `boolean` - whether to show the spell if cast by the player/player's pet/vehicle (e.g. the Paladin Forbearance debuff)
- **showForMySpec**: `boolean` - whether to show the spell for the current specialization of the player

**Details**

- This is used by Blizzard's compact frame until 8.2.5, for whether it should be shown in the raid UI.

## SpellIsTargeting

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if a spell is about to be cast and is waiting for the player to select a target.

```lua
isTargeting = SpellIsTargeting()
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Mainline/Blizzard_CompactRaidFrameManager.lua:384`):

```lua
local shouldBeActive = isFocused and SpellIsTargeting();
```

**Returns**

- **isTargeting**: `boolean` - 1 if a spell is about to be cast, waiting for the player to select a target; nil otherwise.

## SpellStopCasting

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Stops the current spellcast.

```lua
stopped = SpellStopCasting()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:392`):

```lua
SpellStopCasting();
```

**Returns**

- **stopped**: `boolean` - 1 if a spell was being cast, nil otherwise.

**Patch changes**

Patch 2.0.1: Protected.

## SpellStopTargeting

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Cancels the spell awaiting target selection.

```lua
SpellStopTargeting()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:398`):

```lua
SpellStopTargeting();
```

**Details**

- Also cancels some types of weapon buffs when they ask for confirmation.  For example, if you attempt to apply a poison to a weapon that already has a poison, the game will ask you to confirm the replacement.  You can accept the replacement with ReplaceEnchant() or cancel the replacement with SpellStopTargeting().

**Patch changes**

Patch 2.0.1: Protected.

## SpellTargetUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Casts the spell awaiting target selection on the unit.

```lua
SpellTargetUnit(unitId)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/SecureTemplates.lua:512`):

```lua
SpellTargetUnit(unit);
```

**Arguments**

- **unitId**: `string` : UnitId - The unit you wish to cast the spell on.

**Patch changes**

Patch 2.0.1: Protected.

## StartAuction

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Starts the auction you have created in the Create Auction panel.
The item is that which has been put into the AuctionSellItemButton. That's the slot in the 'create auction' panel. 
The minBid and buyoutPrice are in copper. However I cant figure out how to go below 1 silver. So putting in
'50' or '10' or '1' will always make the auction do '1 silver'. But '102' will make it do '1 silver 2 copper'.  
runTime may be one of the following:  1, 2, 3  for 12, 24, and 48 hours.
Examples:
Play with it yourself: 
- Go to auction house
- Right click on auctioneer
- Click on the 'auction' tab
- Drag an item to the slot in the 'Create Auction' panel
- Type the following into chat window:
- This should create an auction starting at 1 silver, buyout at 1 silver 50 copper, with auction time of 12 hours.
- It should say 'Auction Created' in the chat window. 
- Now if you go to browse the auctions, your items should show up.

```lua
StartAuction(minBid, buyoutPrice, runTime, stackSize, numStacks)
StartAuction(1,1,1)         - Start at 1 silver, buyout 1 silver, time 12 hours
StartAuction(1,10,1)        - Start at 1 silver, buyout 1 silver, time 12 hours
StartAuction(1,100,1)       - Start at 1 silver, buyout 1 silver, time 12 hours
StartAuction(1,1000,1)      - Start at 1 silver, buyout 10 silver, time 12 hours
StartAuction(1,10000,2)     - Start at 1 silver, buyout 1 gold, time 24 hours
StartAuction(101,150,3)     - Start at 1 silver 1 copper, buyout at 1 silver 50 copper, time 48 hours
/script StartAuction(1,150,1)
```

**Details**

- As of Patch 4.0, StartAuction() requires a hardware event.  This change does not show up in any patch documentation.

## StartDuel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Challenges the specified player to a duel.

```lua
StartDuel(unit)
StartDuel(name [, exactMatch])
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:654`):

```lua
StartDuel(msg)
```

**Details**

- `StartDuel("player")` is an apparent special case, creating a mouse cursor to select someone else to duel against.

**Patch changes**

Patch 1.0.0: Added `StartDuel()` and `StartDuelUnit()`.

## StopMusic

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Stops the currently playing music.

```lua
StopMusic()
```

**Details**

This does **not** affect the built-in zone music, only music files that are played with PlayMusic.

Before Patch 2.2, this function would fade the currently playing music out.  After Patch 2.2, it stops it immediately without a fade.

## StopSound

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Stops playing the specified sound.

```lua
StopSound(soundHandle [, fadeoutTime])
```

Blizzard UI call (Forever, `Blizzard_AnimaDiversionUI/Blizzard_AnimaDiversionUI.lua:225`):

```lua
StopSound(self.gemsFullSoundHandle);
```

**Arguments**

- **soundHandle**: `number` - Playing sound handle, as returned by `PlaySound` or `PlaySoundFile`.
- **fadeoutTime**: `number?` - In milliseconds.

**Patch changes**

Patch 5.0.4: Added.

## StopTradeSkillRepeat

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-25

Stops the trade skill creation queue (e.g., when the user presses `Create All` or specifies a number of crafts in a profession tab).

```lua
StopTradeSkillRepeat()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:207`):

```lua
StopTradeSkillRepeat();
```

**Details**

This function will **not** interrupt the current cast. It will stop the queue once the current cast finishes.

## StrafeLeftStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player begins strafing left at the specified time.

```lua
StrafeLeftStart(startTime)
```

**Arguments**

- **startTime**: Begin strafing left at this time.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## StrafeLeftStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops strafing left at the specified time.

```lua
StrafeLeftStop(startTime)
```

**Arguments**

- **stopTime**: Stop strafing left at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## StrafeRightStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player begins strafing right at the specified time.

```lua
StrafeRightStart(startTime)
```

**Arguments**

- **startTime**: `number` - Begin strafing right at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## StrafeRightStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops strafing right at the specified time.

```lua
StrafeRightStop(startTime)
```

**Arguments**

- **stopTime**: Stop strafing right at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## SummonRandomCritter

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-01-28

No longer does anything.

```lua
SummonRandomCritter()
```

**Details**

- This function is part of the companions API that was deprecated for battle-pets with the introduction of the Pet Journal. Calling it will result in `UI_ERROR_MESSAGE` being fired.
- Use `C_PetJournal.SummonRandomPet` instead.

**Patch changes**

Patch 5.0.4: No longer functional; fires `UI_ERROR_MESSAGE` instead of summoning a random companion.
Patch 3.3.3: Added.

## SwapRaidSubgroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Swaps two raid members into different groups.

```lua
SwapRaidSubgroup(index1, index2)
```

Blizzard UI call (Forever, `Blizzard_RaidUI/Mainline/Blizzard_RaidUI.lua:601`):

```lua
SwapRaidSubgroup(raidButton:GetID(), button:GetID());
```

**Arguments**

- **index1**: `number` - ID of first raid member (1 to `MAX_RAID_MEMBERS`)
- **index2**: `number` - ID of second raid member (1 to `MAX_RAID_MEMBERS`)

**Patch changes**

Patch 4.0.1: Protected.

