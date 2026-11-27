# Wowpedia notes: P

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## pcallwithenv

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Calls a function in protected mode with a temporarily replaced function environment.

```lua
ok, ... = pcallwithenv(func, env, ...)
```

**Arguments**

- **func**: `string` - The function to be called.
- **env**: `table` - A custom environment table to apply to the function prior to calling.
- **...**: Variable - Arguments to supply to the function.

**Returns**

- **ok**: `boolean` - True if the function was called without error.
- **...**: Variable - Either a singular error value or all of the return values of the called function.

**Details**

- This function will temporarily replace the existing environment on the supplied function before the call, and will restore the original environment after the call has completed.
- This function will raise an error if the function to be called has an existing environment whose metatable has an __environment field set.
- If this function is called insecurely and the supplied function is a Lua function, the supplied function will be irrevocably tainted. This will result in all future calls to the function tainting execution.

**Patch changes**

- Patch 10.1.0: Added.

## PetAbandon

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Permanently abandons your pet.

```lua
PetAbandon()
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:745`):

```lua
PetAbandon();
```

**Details**

Opposed to abandoning via pet portrait menu, THERE IS NO CONFIRMATION before abandoning the pet.
Use with caution.

## PetAggressiveMode

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Switches your pet to aggressive mode; does nothing.

```lua
PetAggressiveMode()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:710`):

```lua
PetAggressiveMode();
```

**Details**

- Set your pet in aggressive mode. Requires a button press.

**Patch changes**

Patch 4.2.0: Aggressive replaced by Assist mode; this function remains, but performs no action.

## PetAssistMode

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Set your pet to Assist mode.

```lua
PetAssistMode()
```

**Details**

- When in Assist mode, pet will attack its master's target.

**Patch changes**

Patch 4.2.0: Added; Assist mode replaces Aggressive mode.

## PetAttack

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Instruct your pet to attack your target.

```lua
PetAttack()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:667`):

```lua
PetAttack(target);
```

**Patch changes**

Patch 2.0.1: Protected; requires a hardware event.

## PetCanBeAbandoned

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the pet can be abandoned.

```lua
canAbandon = PetCanBeAbandoned()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:746`):

```lua
if ( PetCanBeAbandoned() ) then
```

**Returns**

- **canAbandon**: `boolean` - `true` if the player's pet can be abandoned.

## PetCanBeRenamed

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the pet can be renamed.

```lua
canRename = PetCanBeRenamed()
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:1164`):

```lua
return PetCanBeAbandoned() and PetCanBeRenamed();
```

**Returns**

- **canRename**: `boolean` - `true` if the player's pet can be renamed.

## PetDefensiveAssistMode

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-01-28

Needs summary.

```lua
PetDefensiveAssistMode()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:704`):

```lua
PetDefensiveAssistMode();
```

**Patch changes**

Patch 8.3.0: Added.

## PetDefensiveMode

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Set your pet in defensive mode.

```lua
PetDefensiveMode()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:698`):

```lua
PetDefensiveMode();
```

**Patch changes**

Patch 2.0.1: Protected, requires a hardware event.

## PetDismiss

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-02-06

Dismiss your pet.

```lua
PetDismiss()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:749`):

```lua
PetDismiss();
```

## PetFollow

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Instruct your pet to follow you.

```lua
PetFollow()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:673`):

```lua
PetFollow();
```

**Patch changes**

Patch 2.0.1: Protected, requires a hardware event.

## PetHasActionBar

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Determine if player has a pet with an action bar.

```lua
hasActionBar = PetHasActionBar()
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/PetActionBar.lua:64`):

```lua
if ( PetHasActionBar() ) then
```

**Arguments**

()

**Returns**

hasActionBar

- **hasActionBar**: Flag - nil if the player has no pet (or the pet has no action bar), 1 if a pet action bar should be shown.
----
__NOTOC__

## PetPassiveMode

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Set your pet into passive mode.

```lua
PetPassiveMode()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:692`):

```lua
PetPassiveMode();
```

**Patch changes**

Patch 2.0.1: Protected, requires a hardware event.

## PetRename

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Renames your pet.

```lua
PetRename(name)
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/Classic/GameDialogDefs.lua:281`):

```lua
PetRename(data);
```

**Arguments**

- **name**: `string` - The new name of the pet

**Details**

Only hunters and frost mages can rename their pets.
 Each pet can be renamed once. Using this function when the pet has already been renamed results in an error message.

## PetStopAttack

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Stops the pet from attacking.

```lua
PetStopAttack()
```

**Details**

- This function is not called by FrameXML, and is only effective if called by addons while not in combat.

**Patch changes**

Patch 2.0.1: Fails silently if called from a tainted execution path during combat lockdown.

## PetWait

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Instruct your pet to remain still.

```lua
PetWait()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:686`):

```lua
PetWait();
```

**Patch changes**

Patch 2.0.1: Protected, requires a hardware event.

## PickupAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Places an action onto the cursor.

```lua
PickupAction(actionSlot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/ActionButton.lua:1433`):

```lua
PickupAction(self.action, ignoreActionRemoval);
```

**Arguments**

(actionSlot)

- **actionSlot**: `number` - The action slot to pick the action up from.

**Returns**

*nil*

**Details**

If the slot is empty, nothing happens, otherwise the action from the slot is placed on the cursor, and the slot is filled with whatever action was currently being drag-and-dropped (The slot is emptied if the cursor was empty).

 If you wish to empty the cursor without putting the item into another slot, try ClearCursor.

__NOTOC__

## PickupBagFromSlot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Picks up the bag from the specified slot, placing it in the cursor.

```lua
PickupBagFromSlot(slot)
```

Blizzard UI call (Forever, `Blizzard_MainMenuBarBagButtons/Shared/MainMenuBarBagButtons.lua:90`):

```lua
PickupBagFromSlot(self:GetID());
```

**Arguments**

- **slot**: InventorySlotID - the slot containing the bag.

**Details**

- Valid slot numbers are 20-23, numbered from left to right starting after the backpack.
- inventoryID ,the result of ContainerIDtoInventoryID(BagID), can help to compute the slot number and bag numbers can be viewed in the InventorySlotID page.

## PickupCompanion

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Places a mount onto the cursor.

```lua
PickupCompanion(type, index)
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/SecureHandlers.lua:155`):

```lua
PickupCompanion(target, detail)
```

**Arguments**

- **type**: `string` - companion type, either "MOUNT" or "CRITTER".
- **index**: `number` - index of the companion of the specified type to place on the cursor, ascending from 1.

**Details**

- You should only use this function to pick up *mounts*; for critters, this function has been superseded by `C_PetJournal.PickupPet`, and instead places an unusable spell on the cursor.

**Patch changes**

Patch 5.0.4: "CRITTER" pick-up broken.
Patch 3.0.2: Added.

## PickupCurrency

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Picks up a currency to the cursor.

```lua
PickupCurrency(type)
```

**Arguments**

- **type**: `number`

## PickupInventoryItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Picks up / interacts with an equipment slot.
----
- ***Arguments***
- **slotId**: `number` - the slot ID of the worn inventory slot.
----
- ***Details***
If the cursor is empty, then it will attempt to pick up the item in the slotId.
If the cursor has an item, then it will attempt to equip the item to the slotId and place the previous slotId item (if any) where the item on cursor orginated.
If the cursor is in repair or spell-casting mode, it will attempt the action on the slotId.
You can use GetInventorySlotInfo to get the slotId:

|  |  |
|---|---|
| GetInventorySlotInfo() | slotId |
| AmmoSlot | 0 |
| HeadSlot | 1 |
| NeckSlot | 2 |
| ShoulderSlot | 3 |
| ShirtSlot | 4 |
| ChestSlot | 5 |
| WaistSlot | 6 |
| LegsSlot | 7 |
| FeetSlot | 8 |
| WristSlot | 9 |
| HandsSlot | 10 |
| Finger0Slot | 11 |
| Finger1Slot | 12 |
| Trinket0Slot | 13 |
| Trinket1Slot | 14 |
| BackSlot | 15 |
| MainHandSlot | 16 |
| SecondaryHandSlot | 17 |
| RangedSlot | 18 |
| TabardSlot | 19 |
| Bag0Slot | 20 |
| Bag1Slot | 21 |
| Bag2Slot | 22 |
| Bag3Slot | 23 |

----
- ***Example***
The above attempts a main hand/off-hand weapon swap. It will pick up the weapon from the main hand and then pick up the weapon from the off-hand, attempting to equip the main hand weapon to off-hand and sending the off-hand to main hand if possible.

```lua
PickupInventoryItem(slotId)
/script PickupInventoryItem(GetInventorySlotInfo("MainHandSlot"))
/script PickupInventoryItem(GetInventorySlotInfo("SecondaryHandSlot"))
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/PaperDollFrame.lua:2129`):

```lua
PickupInventoryItem(self:GetID());
```

## PickupItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Place the item on the cursor.

```lua
PickupItem(itemID or itemString or itemName or itemLink)
```

**Arguments**

(itemId or "itemString" or "itemName" or "itemLink")

- **itemId**: `number` - The numeric ID of the item. ie. 12345
- **itemString**: `string` - The full item ID in string format, e.g. "item:12345:0:0:0:0:0:0:0".
Also supports partial itemStrings, by filling up any missing ":x" value with ":0", e.g. "item:12345:0:0:0"
- **itemName**: `string` - The Name of the Item, ex: "Hearthstone"
The item must have been equiped, in your bags or in your bank once in this session for this to work.
- **itemLink**: `string` - The itemLink, when Shift-Clicking items.

## PickupMacro

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Places a macro onto the cursor.

```lua
PickupMacro(index or name)
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroUI.lua:42`):

```lua
PickupMacro(actualIndex);
```

**Arguments**

- **index**: `number` - The position of the macro in the macro window, from left to right and top to bottom. Slots 1-120 are used for general macros, and 121-138 for character-specific macros.
- **name**: `string` - The name of the macro, case insensitive.

## PickupMerchantItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Places a merchant item onto the cursor. If the cursor already has an item, it will be sold.
Interesting thing is this function can be used to drop an item to the merchant as well. This will happen if the cursor already holds an item from player's bag:
As of patch 2.3 using this function to sell stacks of items does not work, instead it fails silently.  Selling unstacked items work, so unstacking and selling items one by one is an alternative.
Blizzard is aware of this issue: [http://forums.worldofwarcraft.com/thread.html?topicId=2855994059#12](http://forums.worldofwarcraft.com/thread.html?topicId=2855994059#12)

```lua
PickupMerchantItem(index)
PickupContainerItem(bag, slot)
PickupMerchantItem(0)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:688`):

```lua
PickupMerchantItem(self:GetID());
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory.

## PickupPetAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Places a pet action onto the cursor.

```lua
PickupPetAction(petActionSlot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/PetActionBar.lua:227`):

```lua
PickupPetAction(self:GetID());
```

**Arguments**

- **petActionSlot**: `number` - The pet action slot to pick the action up from (1-10).

**Details**

- If the slot is empty, nothing happens, otherwise the action from the slot is placed on the cursor, and the slot is filled with whatever action was currently being drag-and-dropped (The slot is emptied if the cursor was empty).

## PickupPetSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Picks up a Combat Pet spell.

```lua
PickupPetSpell(spellID)
```

**Arguments**

- **spellID**: `number`

thumb|255px|Used in PlayerTalentFrame

**Details**

- The usage error mentions a nonexisting function `Usage: PickupPetActionByID(spellID)`

## PickupSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Places a spell onto the cursor.

```lua
PickupSpell(spellID)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:84`):

```lua
PickupSpell(spellID/name) = C_Spell.PickupSpell(spellIdentifier)
```

**Arguments**

- **spellID**: `number` - spell ID of the spell to pick up.

**Details**

- This function will put a spell on mouse cursor.

**Patch changes**

Patch 4.0.1: This function now takes a single `spellID` argument. The previous `(slot, "book")` version is available as `PickupSpellBookItem`.

## PickupSpellBookItem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Picks up a skill from spellbook so that it can subsequently be placed on an action bar.

```lua
PickupSpellBookItem(spellName or index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:85`):

```lua
PickupSpellBookItem(index, bookType) = C_SpellBook.PickupSpellBookItem(index, spellBank)
```

**Arguments**

- **spellName**: `string` - The name of the spell you want to query
or
- **index**: `number` - Spellbook slot index to pick up the spell from.
- **bookType**: `string` - Spell book type; one of the following global constants:
* BOOKTYPE_SPELL ("spell")
* BOOKTYPE_PROFESSION ("professions")
* BOOKTYPE_PET ("pet")

**Patch changes**

Patch 4.0.1: Added. Replaces some `PickupSpell()` functionality.

## PickupStablePet

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

Attaches a pet in your stable to your cursor.

```lua
PickupStablePet(index)
```

**Arguments**

- index**

- **1** for the pet in the slot on the left, and 2 for the pet in the slot on the right.

## PickupTradeMoney

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Places an amount of money from the player's trade offer onto the cursor.

```lua
PickupTradeMoney(copper)
```

**Arguments**

- **copper**: `number` - amount of money, in copper, to pick up.

## PlaceAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Places an action onto into the specified action slot.

```lua
PlaceAction(actionSlot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/ActionButton.lua:1442`):

```lua
PlaceAction(self.action);
```

**Arguments**

- **actionSlot**: `number` - The action slot to place the action into.

**Details**

If the cursor is empty, nothing happens, otherwise the action from the cursor is placed in the slot. If the slot was empty then the cursor becomes empty, otherwise the action from the slot is picked up and placed onto the cursor.

 If an action is placed on the cursor use API_PutItemInBackpack to remove the action from the cursor without placing it in an action slot

 IMPORTANT: You can crash your client if you send an invalid slot number.

## PlaceAuctionBid

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Place a bid on the selected auction item.
----
- ***Arguments***
(string type)
- **type**: One of the following:
    - **"list"**: Items up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: Items the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: Items the player has up for auction, the "Auctions" tab in the dialog.
- **index**: The index of the item in the list to bid on (normally 1-50, inclusive)
- **bid**: The amount of money to bid in copper.
----
It is important to know that this function can only be successfully called after a hardware event, e.g. mouse click on a prompt since patch 2.0.

```lua
PlaceAuctionBid(type, index, bid)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:173`):

```lua
PlaceAuctionBid(AuctionFrame.type, GetSelectedAuctionItem(AuctionFrame.type), AuctionFrame.buyoutPrice);
```

## PlayerHasToy

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Determines if player has a specific toy in their toybox

```lua
hasToy = PlayerHasToy(itemId)
```

Blizzard UI call (Forever, `Blizzard_Collections/Classic/Blizzard_ToyBox.lua:169`):

```lua
if (PlayerHasToy(self.itemID)) then
```

**Arguments**

- **itemId**: `number` - itemId of a toy.

**Returns**

Returns true if player has itemId in their toybox, false if not.

## PlayMusic

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Plays the specified sound file on loop to the "Music" sound channel.

```lua
willPlay = PlayMusic(musicfile or fileDataID)
```

**Arguments**

- **musicfile**: `string` - Path to a custom .ogg or .mp3 file from an addon. The file must exist prior to logging in to WoW.
- **or fileDataID**: `number` - FileDataID of the sound file.

**Returns**

- **willPlay**: `boolean` - Seems to always return true even for invalid file paths or FileDataIDs.

**Details**

- If any of the built-in music is playing when you call this function (e.g. Stormwind background music), it will fade out.
- The playback loops until it is stopped with `StopMusic()`, when the user interface is reloaded, or upon logout. Playing a different sound file will also cause the current song to stop playing. It cannot be paused.
- OggVorbis (.ogg) files are supported since World of Warcraft uses the [FMOD](https://www.fmod.com/) sound engine.
- You can find a full list here: https://wow.tools/files/#search=sound/music

**Patch changes**

Patch 8.2.0: Dropped support for internal file paths and accepts FileDataIDs.
Patch 7.1.0: Should once again work correctly. A bug was introduced in Patch 7.0.3 that caused it to be non-functional.
Patch 6.0.3: Should now work correctly and be able to play MP3s once more.

## PlaySound

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-11-04

Plays the specified sound by SoundKitID.

```lua
willPlay, soundHandle = PlaySound(soundKitID [, channel, forceNoDuplicates, runFinishCallback])
```

Blizzard UI call (Forever, `Blizzard_AnimaDiversionUI/Blizzard_AnimaDiversionUI.lua:249`):

```lua
local _, soundHandle = PlaySound(self.covenantData.animaGemsFullSoundKit);
```

**Arguments**

- **soundKitID**: `number` - Sound Kit ID in [SoundKitEntry.db2](https://wow.tools/dbc/?dbc=soundkitentry). Sounds used in FrameXML are defined in the [SOUNDKIT](https://github.com/Gethe/wow-ui-source/blob/live/Interface/SharedXML/SoundKitConstants.lua) table.
- **channel**: `string? default=SFX` - The sound channel.

| Channel | Toggle CVar | Volume CVar[|
|---|---|---|
| <font color="#71d5ff">`Master`</font> |  |  |
| `Music` |  |  |
| `SFX` (Effects) |  |  |
| `Ambience` | style="padding-right: 1em" /  |  |
| `Dialog` |  |  |
| `Talking Head`[https://github.com/Gethe/wow-ui-source/blob/9.0.5/AddOns/Blizzard_TalkingHeadUI/Blizzard_TalkingHeadUI.lua#L199](https://github.com/Gethe/wow-ui-source/blob/10.0.0/Interface/SharedXML/SettingDefinitions/Audio.lua#L432-L449]) |  |  |

thumb|619px|right|Volume sliders in the interface options
- **forceNoDuplicates**: `boolean? default=true` - Allows duplicate sounds if false.
- **runFinishCallback**: `boolean? default=false` - Fires `SOUNDKIT_FINISHED` when the sound has finished playing, arg1 will be `soundHandle`.

**Returns**

- **willPlay**: `boolean` - true if the sound will be played, nil otherwise (prevented by a muted sound channel, for instance).
- **soundHandle**: `number` - identifier for the queued playback.

**Details**

- Sound Kit IDs are used to play a set of random sounds. For example the [human female NPC greeting](https://wow.tools/dbc/?dbc=soundkitentry#colFilter%5B1%5D=exact%3A5980) sound kit refers to 5 different sounds.

```lua
/run PlaySound(5980)

-- will play one of these sounds
/run PlaySoundFile(552133) -- sound/creature/humanfemalestandardnpc/humanfemalestandardnpcgreeting01.ogg
/run PlaySoundFile(552141) -- sound/creature/humanfemalestandardnpc/humanfemalestandardnpcgreeting02.ogg
/run PlaySoundFile(552137) -- sound/creature/humanfemalestandardnpc/humanfemalestandardnpcgreeting03.ogg
/run PlaySoundFile(552142) -- sound/creature/humanfemalestandardnpc/humanfemalestandardnpcgreeting04.ogg
/run PlaySoundFile(552144) -- sound/creature/humanfemalestandardnpc/humanfemalestandardnpcgreeting05.ogg
```

**Patch changes**

Patch 7.3.0: Changed. String-based input is not allowed. SoundKitID should be given while calling *PlaySound()*. This change is more like a replacement for `PlaySoundKitID`.
Patch 7.0.3: Added fourth argument, `runFinishCallback`.
Patch 5.0.4: Added `willPlay` and `soundHandle` return values.

## PlaySoundFile

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-11-04

Plays the specified sound by FileDataID or addon file path.

```lua
willPlay, soundHandle = PlaySoundFile(sound [, channel])
```

Blizzard UI call (Era, `Blizzard_PrivateAurasUI/Blizzard_PrivateAurasUI.lua:1194`):

```lua
PlaySoundFile(sound.soundFileName or sound.soundFileID, sound.outputChannel);
```

**Arguments**

- **sound**: `number,string` - Either a FileDataID, or the path to a sound file from an addon.
* The file must exist prior to logging in or reloading. Both .ogg and .mp3 formats are accepted. 
- **channel**: `string? default=SFX` - The sound channel.

**Returns**

- **willPlay**: `boolean` - true if the sound will be played, nil otherwise (prevented by a muted sound channel, for instance).
- **soundHandle**: `number` - identifier for the queued playback.

**Patch changes**

Patch 8.2.0: Updated to accept FileDataIDs due to the removal of file paths.[https://github.com/Stanzilla/WoWUIBugs/issues/7]

## PostAuction

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Starts the auction you have created in the Create Auction panel.

```lua
PostAuction(minBid, buyoutPrice, runTime, stackSize, numStacks)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:2319`):

```lua
if PostAuction(...) then
```

**Arguments**

- **minBid**: `number` - The minimum bid price for this auction in copper.
- **buyoutPrice**: `number` - The buyout price for this auction in copper.
- **runTime**: `number` - The duration for which the auction should be posted. See details for more information.
- **stackSize**: `number` - The size of each stack to be posted.
- **numStacks**: `number` - The number of stacks to post.

**Details**

- Values that may be supplied for the `runTime` parameter can be found in the table below.

| Value | Duration |
|---|---|
| 1 | 12 hours |
| 2 | 24 hours |
| 3 | 48 hours |

**Patch changes**

Patch 1.13.2: Added. Replaces `StartAuction()`

## ProcessExceptionClient

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Generates textual error logs for any current Lua error.

```lua
ProcessExceptionClient(description)
```

Blizzard UI call (Forever, `Blizzard_ScriptErrors/Blizzard_ScriptErrors.lua:97`):

```lua
ProcessExceptionClient(string.format("%s\nLocals: %s", errorMessage or "", locals or ""), errorMessage, framesToSkip);
```

**Arguments**

- **description**: `string` - The description of the error being processed.

**Details**

- This function is invoked by the default global error handler to trigger the generation of textual error logs when a Lua error occurs in a secure execution path.
- The `luaErrorExceptions` console variable must be enabled for this function to have any effect.

**Patch changes**

Patch 10.0.0: Added `description` parameter.
Patch 9.0.1: Added.

## PromoteToLeader

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Promotes a unit to group leader.

```lua
PromoteToLeader(unitId or playerName)
```

**Arguments**

- **unitId**: UnitId - The unit to promote.
- **playername**: PlayerName - The full name of the player to promote.

## PutItemInBackpack

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Places the item on the cursor into the player's backpack.

```lua
PutItemInBackpack()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/EquipmentManager.lua:170`):

```lua
PutItemInBackpack();
```

**Details**

- If there is already a partial stack of the item in the backpack, it will attempt to stack them together

## PutItemInBag

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Places the item on the cursor into the specified bag slot.

```lua
PutItemInBag(slotId)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:372`):

```lua
local hadItem = PutItemInBag(inventoryID);
```

**Arguments**

- **slotId**: `number` - Inventory slot id containing the bag in which you wish to put the item. Values 20 to 23 correspond to the player's bag slots, right-to-left from the first bag after the backpack.

**Details**

- Puts the item on the cursor into the specified bag slot on the main bar, if it's a bag. Otherwise, attempts to place the item inside the bag in that slot. Note that to place an item in the backpack, you must use PutItemInBackpack.

