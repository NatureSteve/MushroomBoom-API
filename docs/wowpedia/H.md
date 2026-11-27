# Wowpedia notes: H

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## HasAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if an action slot is occupied.

```lua
hasAction = HasAction(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - ActionSlot : The tested action slot.

**Returns**

- **hasAction**: `boolean` - Flag
* true, if the slot contains an action
* false, if the slot is empty

## HasExtraActionBar

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether the player currently has an extra action bar/button.

```lua
hasBar = HasExtraActionBar()
```

**Returns**

- **hasBar**: `boolean` - 1 if the player currently has an extra action bar (button); nil otherwise.

**Details**

- This is equivalent to the [extrabar] macro conditional.

**Patch changes**

Patch 4.3.0: Added.

## HasInspectHonorData

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Determine if the inspected unit's honor data has been loaded.

```lua
hasData = HasInspectHonorData()
```

Blizzard UI call (Era, `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:17`):

```lua
if ( not HasInspectHonorData() ) then
```

**Returns**

- **hasData**: `boolean` - whether the currently inspected unit's honor data has been loaded.

**Patch changes**

Patch 8.1.5: Deprecated. [https://www.townlong-yak.com/framexml/8.1.5/Blizzard_Deprecated/Deprecated_8_1_5.lua#24]

## HasLFGRestrictions

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns whether the player is in a random party formed by the dungeon finder system.

```lua
isRestricted = HasLFGRestrictions()
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Mainline/Blizzard_CompactRaidFrameManager.lua:637`):

```lua
IsEnabled = function() return (isLeader or isAssist) and isInGroup and not HasLFGRestrictions() and not UnitInBattleground("player"); end,
```

**Returns**

- **isRestricted**: `boolean` - 1 if the current party is subject to LFG restrictions, nil otherwise.

**Details**

- Parties formed by the dungeon finder are restricted unless all 5 party members joined the dungeon finder as a party.
- The Party Leader of such parties is referred to as "Dungeon Guide" by the default UI, and may not alter the loot system or arbitrarily remove people from the party.

## HasPetSpells

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the number of available abilities for the player's combat pet.

```lua
hasPetSpells, petToken = HasPetSpells()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:95`):

```lua
local hasPetSpells, petToken = HasPetSpells();
```

**Returns**

- **numSpells**: `number` - The number of pet abilities available, or nil if you do not have a pet with a spell book.
- **petToken**: `string` - Pet type, can be "DEMON" or "PET".

## HasPetUI

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player currently has an active (hunter) pet out.

```lua
hasUI, isHunterPet = HasPetUI()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/PetHappiness.lua:58`):

```lua
local _hasPetUI, isHunterPet = HasPetUI();
```

**Returns**

- **hasUI**: `boolean` - `True` if the player has a pet User Interface, `False` if he does not.
- **isHunterPet**: `boolean` - `True` if the pet is a hunter pet, `False` if it is not.

## HasWandEquipped

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if a wand is equipped.

Blizzard UI call (Era, `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:1235`):

```lua
if ( HasWandEquipped() ) then
```

**Returns**

- **HasWandEquipped**: `boolean`

## HideRepairCursor

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Takes the cursor out of repair mode.

```lua
HideRepairCursor()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:1140`):

```lua
HideRepairCursor();
```

## hooksecurefunc

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Securely posthooks the specified function. The hook will be called with the same arguments after the original call is performed.

```lua
hooksecurefunc([table,] functionName, hookfunc)
```

Blizzard UI call (Forever, `Blizzard_Dispatcher/Blizzard_Dispatcher.lua:260`):

```lua
hooksecurefunc(functionOwner, functionName, function(...) self:OnSecureFunc(functionOwner, functionName, ...) end);
```

**Arguments**

- **table**: Optional Table - Table to hook the `functionName` key in; if omitted, defaults to the global table (`_G`).
- **functionName**: `string` - name of the function being hooked.
- **hookfunc**: `function` - your hook function.

**Details**

- This is the only safe way to hook functions that execute protected functionality.
- `hookfunc` is invoked after the original function, and receives the same parameters; return values from hookfunc are discarded. 
- After this function is used on a function, setfenv() throws an error when attempted on that function
- You cannot "unhook" a function that is hooked with this function except by a UI reload. Calling hooksecurefunc() multiple times only *adds* more hooks to be called.
- Also note that using hooksecurefunc() may not always produce the expected result. Keep in mind that it actually replaces the original function with a new one (the function reference changes). For example, if you try to hook the global function "MacroFrame_OnHide" (after the macro frame has been displayed), your function will not be called when the macro frame is closed. It's simply because in Blizzard_MacroUI.xml the OnHide function call is registered like this:
 <OnHide function="MacroFrame_OnHide"/>
 The function ID called when the frame is hidden is the former one, before you hooked "MacroFrame_OnHide". The workaround is to hook a function called by "MacroFrame_OnHide":
 hooksecurefunc(MacroPopupFrame, "Hide", MyFunction)
- If you want to securely hook a frame's script handler, use `Frame:HookScript`:
 MacroPopupFrame:HookScript("OnHide", MyFunction)

