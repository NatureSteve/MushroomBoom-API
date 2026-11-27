# Wowpedia notes: U

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## UninviteUnit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Removes a player from the group if you're the leader, or initiates a vote to kick.

```lua
UninviteUnit(name [, reason])
```

**Arguments**

- **name**: `string` - Name of the player to remove from group. When removing cross-server players, it is important to include the server name: "Ygramul-Emerald Dream".
- **reason**: `string?` - Used when initiating a kick vote against the player.

**Details**

- If you're in a Dungeon Finder group and call UninviteUnit without providing a reason, the `VOTE_KICK_REASON_NEEDED` event will fire to notify you that a reason is required to initiate a kick vote.

**Patch changes**

- The first argument to this function was changed from "unit" to "name" in Patch 3.0.8.
- The reason argument was added in Patch 3.3.3; previously, kick votes did not require a reason.

## UnitAttackBothHands

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns information about the unit's melee attacks.

```lua
mainBase, mainMod, offBase, offMod = UnitAttackBothHands(unit)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/TBC/PaperDollFrame.lua:766`):

```lua
local mainHandAttackBase, mainHandAttackMod, offHandAttackBase, offHandAttackMod = UnitAttackBothHands(unit);
```

**Arguments**

- **unit**: `string` : UnitId - Tested with `"player"` and `"target"`.

**Returns**

- **mainBase**: `number` - The unit's base main hand weapon skill (not rating).
- **mainMod**: `number` - Any modifier to the unit's main hand weapon skill (not rating).
- **offBase**: `number` - The unit's base offhand weapon skill (not rating)(equal to unarmed weapon skill if unit doesn't dual wield).
- **offMod**: `number` - Any modifier to the unit's offhand weapon skill (not rating).

## UnitAura

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-19

Returns the buffs/debuffs for the unit.

```lua
= UnitAura  (unit, index [, filter])
= UnitBuff  (unit, index [, filter])
= UnitDebuff(unit, index [, filter])
```

**Arguments**

- **unit**: `string` : UnitId
- **index**: `number` - Index of an aura to query.
- **filter**: `string?` - A list of filters, separated by pipe chars or spaces. Otherwise defaults to "HELPFUL".

**Returns**

Returns `nil` when there is no aura for that index or when the aura doesn't pass the filter.

**Details**

- UnitBuff() will ignore any HARMFUL filter, and vice versa UnitDebuff() will ignore any HELPFUL filter.
- Filters can be mutually exclusive, e.g. `"HELPFUL|HARMFUL"` will always return nothing.
- On retail a unit can have an unlimited amount of buffs/debuffs.
*  The debuff limit is at 16 for Classic Era and 40 for BCC.

**Patch changes**

Patch 9.0.1: Added `MAW` filter.
Patch 8.0.1: Removed querying by name, and removed `rank` return value.
Patch 7.0.3: Added `nameplateShowAll` and `timeMod`; `shouldConsolidate` changed to `nameplateShowPersonal`.
Patch 5.1.0: `isCastByPlayer` moved from #17 to #14 after `isBossDebuff` so that the `value[1-n]` are at the end and can expand beyond 3 returns.
Patch 4.2.0: Re-added the return values `canApplyAura` and `isBossDebuff`, and added return values `value[1-3]`.
Patch 4.0.1: Removed the return values `canApplyAura` and `isBossDebuff`.
Patch 3.3.0: Added `shouldConsolidate` and `spellId`.
Patch 3.1.0: Changed `isMine` to `unitCaster`. It is now possible for addons to retrieve the unitId that cast the buff/debuff.
Patch 3.0.2: Added `UnitDebuff()` and `UnitBuff()`

## UnitBuff

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-19

Returns the buffs/debuffs for the unit.

```lua
= UnitAura  (unit, index [, filter])
= UnitBuff  (unit, index [, filter])
= UnitDebuff(unit, index [, filter])
```

**Arguments**

- **unit**: `string` : UnitId
- **index**: `number` - Index of an aura to query.
- **filter**: `string?` - A list of filters, separated by pipe chars or spaces. Otherwise defaults to "HELPFUL".

**Returns**

Returns `nil` when there is no aura for that index or when the aura doesn't pass the filter.

**Details**

- UnitBuff() will ignore any HARMFUL filter, and vice versa UnitDebuff() will ignore any HELPFUL filter.
- Filters can be mutually exclusive, e.g. `"HELPFUL|HARMFUL"` will always return nothing.
- On retail a unit can have an unlimited amount of buffs/debuffs.
*  The debuff limit is at 16 for Classic Era and 40 for BCC.

**Patch changes**

Patch 9.0.1: Added `MAW` filter.
Patch 8.0.1: Removed querying by name, and removed `rank` return value.
Patch 7.0.3: Added `nameplateShowAll` and `timeMod`; `shouldConsolidate` changed to `nameplateShowPersonal`.
Patch 5.1.0: `isCastByPlayer` moved from #17 to #14 after `isBossDebuff` so that the `value[1-n]` are at the end and can expand beyond 3 returns.
Patch 4.2.0: Re-added the return values `canApplyAura` and `isBossDebuff`, and added return values `value[1-3]`.
Patch 4.0.1: Removed the return values `canApplyAura` and `isBossDebuff`.
Patch 3.3.0: Added `shouldConsolidate` and `spellId`.
Patch 3.1.0: Changed `isMine` to `unitCaster`. It is now possible for addons to retrieve the unitId that cast the buff/debuff.
Patch 3.0.2: Added `UnitDebuff()` and `UnitBuff()`

## UnitCharacterPoints

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the number of unspent talent points of the player.

```lua
talentPoints = UnitCharacterPoints(unit)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:539`):

```lua
local cp1, cp2 = UnitCharacterPoints("player");
```

**Arguments**

- **unit**: `string` : UnitId - Only works on the player unit.

**Returns**

- **talentPoints**: `number` - The quantity of unspent talent points the unit has available.

**Patch changes**

Patch 4.0.1: Removed. The `emptyProfessions` return was replaced by `GetProfessions()`

## UnitDebuff

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-19

Returns the buffs/debuffs for the unit.

```lua
= UnitAura  (unit, index [, filter])
= UnitBuff  (unit, index [, filter])
= UnitDebuff(unit, index [, filter])
```

**Arguments**

- **unit**: `string` : UnitId
- **index**: `number` - Index of an aura to query.
- **filter**: `string?` - A list of filters, separated by pipe chars or spaces. Otherwise defaults to "HELPFUL".

**Returns**

Returns `nil` when there is no aura for that index or when the aura doesn't pass the filter.

**Details**

- UnitBuff() will ignore any HARMFUL filter, and vice versa UnitDebuff() will ignore any HELPFUL filter.
- Filters can be mutually exclusive, e.g. `"HELPFUL|HARMFUL"` will always return nothing.
- On retail a unit can have an unlimited amount of buffs/debuffs.
*  The debuff limit is at 16 for Classic Era and 40 for BCC.

**Patch changes**

Patch 9.0.1: Added `MAW` filter.
Patch 8.0.1: Removed querying by name, and removed `rank` return value.
Patch 7.0.3: Added `nameplateShowAll` and `timeMod`; `shouldConsolidate` changed to `nameplateShowPersonal`.
Patch 5.1.0: `isCastByPlayer` moved from #17 to #14 after `isBossDebuff` so that the `value[1-n]` are at the end and can expand beyond 3 returns.
Patch 4.2.0: Re-added the return values `canApplyAura` and `isBossDebuff`, and added return values `value[1-3]`.
Patch 4.0.1: Removed the return values `canApplyAura` and `isBossDebuff`.
Patch 3.3.0: Added `shouldConsolidate` and `spellId`.
Patch 3.1.0: Changed `isMine` to `unitCaster`. It is now possible for addons to retrieve the unitId that cast the buff/debuff.
Patch 3.0.2: Added `UnitDebuff()` and `UnitBuff()`

## UnitDefense

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns the defense of the unit without armor, and defense value of their armor.
For NPCs and pets, it will return a baseDefense value, though armorDefense will be 0.
For other player targets than "player", it will return 0 for baseDefense and 0 for armorDefense.
----
- ***Arguments***
- **unit**: `string` : UnitId - Only `"player"` is supported
----
- ***Returns***
baseDefense, armorDefense
- **baseDefense**: `number` - The unit's defense without armor. Includes the warrior talent Anticipation.
- **armorDefense**: `number` - The defense gained from the unit's armor.
----
- ***Example***
- ***Result***
----
- ***Description***
 Returns the defense statistics of the player.

```lua
baseDefense, armorDefense = UnitDefense(unit);
local  baseDefense, armorDefense = UnitDefense("player");
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/TBC/PaperDollFrame.lua:561`):

```lua
local base, modifier = UnitDefense(unit);
```

## UnitHasIncomingResurrection

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the unit is currently being resurrected.

```lua
isBeingResurrected = UnitHasIncomingResurrection(unitID or UnitName)
```

Blizzard UI call (Forever, `Blizzard_UnitFrame/Shared/CompactUnitFrame.lua:1473`):

```lua
if frame.optionTable.displayIncomingResurrect and UnitHasIncomingResurrection(frame.unit) then
```

**Arguments**

- **unitID**: `string` - either the unitID ("player", "target", "party3", etc) or unit's name ("Bob" or "Bob-Llane")

**Returns**

- **isBeingResurrected**: `boolean` - Returns true if the unit is being resurrected by any means, be it spell, item, or some other method. Returns nil/false otherwise.

**Details**

- This returns nil/false if the cast is completed and the unit has not yet accepted the resurrection. It is only true if the cast is in progress and the cast is some method of resurrection.

**Patch changes**

Patch 4.2.0: Added.

## UnitHasLFGDeserter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-07

Returns whether the unit is currently unable to use the dungeon finder due to leaving a group prematurely.

```lua
isDeserter = UnitHasLFGDeserter(unit)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/RaidFinder.lua:507`):

```lua
if ( UnitHasLFGDeserter(tokenPrefix..i) and not UnitIsUnit(tokenPrefix..i, "player") ) then
```

**Arguments**

- **unit**: `string` : UnitId - the unit that would assist (e.g., "player" or "target")

**Returns**

- **isDeserter**: `boolean` - true if the unit is currently an LFG deserter (and hence unable to use the dungeon finder), false otherwise.

**Patch changes**

- Added in Patch 3.3.3.

## UnitHasLFGRandomCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-07

Returns whether the unit is currently under the effects of the random dungeon cooldown.

```lua
hasRandomCooldown = UnitHasLFGRandomCooldown(unit)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:527`):

```lua
elseif ( UnitHasLFGRandomCooldown("party"..i) ) then
```

**Arguments**

- **unit**: `string` : UnitId - the unit that would assist (e.g., "player" or "target")

**Returns**

- **hasRandomCooldown**: `boolean` - true if the unit is currently unable to queue for random dungeons due to the random cooldown, false otherwise.

**Details**

- Players may also be prevented from using the dungeon finder entirely, as part of the dungeon finder deserter effect. Use `UnitHasLFGDeserter`("unit") to query that.

**Patch changes**

- Added in Patch 3.3.3

## UnitInPhase

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns if a unit is in the same phase.

```lua
inPhase = UnitInPhase(unit)
```

**Arguments**

- **unit**: `string` : UnitId

**Returns**

- **inPhase**: `boolean`

**Patch changes**

Patch 9.0.1: Replaced with `UnitPhaseReason()`
Patch 4.0.1: Added as `UnitInPhase()`

## UnitIsCivilian

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Determine whether a unit is a civilian (low level enemy faction NPC that counts as a dishonorable kill).

```lua
isCivilian = UnitIsCivilian(unit)
```

Blizzard UI call (Era, `Blizzard_UnitFrame/Classic/TargetFrame.lua:413`):

```lua
if ( UnitIsCivilian("target") ) then
```

**Arguments**

- **unit**: `string` - Only works on enemy faction NPCs.

**Returns**

- **isCivilian**: `boolean`

**Patch changes**

Patch 2.3.0: Removed. Dishonorable kills were removed from the Honor system.
Patch 1.6.0: Added.

## UnitPVPRank

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the specified unit's PvP rank ID.

```lua
rankID = UnitPVPRank(unit)
```

**Arguments**

- **unit**: `string`

**Returns**

- **rankID**: `number` - Starts at 5 (not at 1) for the first rank. Returns 0 if the unit has no rank. Can be used in `GetPVPRankInfo()` for rank information.

**Patch changes**

Patch 5.4.0: Removed.
Patch 1.4.0: Added.

## UnitRangedAttack

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns the unit's ranged attack and modifier.

```lua
base, modifier = UnitRangedAttack(unit)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Cata/PaperDollFrame.lua:1341`):

```lua
local rangedAttackBase, rangedAttackMod = UnitRangedAttack(unit);
```

**Arguments**

- **unit**: `string` : UnitId - Likely only works for `"player"` and `"pet"`

**Returns**

- **base**: `number` - The unit's base ranged attack number (0 if no ranged weapon is equipped)
- **modifier**: `number` - The total effect of all modifiers (positive and negative) to ranged attack.

## UnmuteSoundFile

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Unmutes a sound file.

```lua
UnmuteSoundFile(soundFile or fileDataID)
```

**Arguments**

- **soundFile**: `string` - File path to an addon sound.
- **or fileDataID**: `number` - FileDataID of a game sound.

**Patch changes**

Patch 8.2.0: Added. (Build 30948 Jun 27 2019)

## UseAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-24

Perform the action in the specified action slot.

```lua
UseAction(slot [, checkCursor, onSelf])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/SecureTemplates.lua:357`):

```lua
UseAction(action, unit, button, isKeyPress);
```

**Arguments**

- **slot**: `number` - The action action slot to use.
- **checkCursor**: Flag *(optional)* - Can be 0, 1, or nil. Appears to indicate whether the action button was clicked (1) or used via hotkey (0); probably involved in placing skills/items in the action bar after they've been picked up.  I can confirm this.  If you pass 0 for checkCursor, it will use the action regardless of whether another item/skill is on the cursor.  If you pass 1 for checkCursor, it will replace the spell/action on the slot with the new one.
- **onSelf**: Flag *(optional)* - Can be 0, 1, or nil. If present and 1, then the action is performed on the player, not the target.  If "true" is passed instead of 1, Blizzard produces a Lua error.

**Patch changes**

Patch 2.0.1: Protected.

## UseInventoryItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Use an item in a specific inventory slot.

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/PaperDollFrame.lua:2145`):

```lua
UseInventoryItem(self:GetID());
```

**Arguments**

- **slotID**: The inventory slot ID

You can get the slot ID by using GetInventorySlotInfo(slot)

## UseItemByName

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Uses the specified item.

```lua
UseItemByName(name[, target])
```

**Arguments**

- **name**: `string` - name of the item to use.
- **target**: `string?` : UnitId - The unit to use the item on, defaults to "target" for items that can be used on others.

**Patch changes**

Patch 2.0.1: Protected.

## UseToy

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Use a toy in player's toybox.

```lua
UseToy(itemId)
```

Blizzard UI call (Forever, `Blizzard_Collections/Classic/Blizzard_ToyBox.lua:166`):

```lua
UseToy(self.itemID);
```

**Arguments**

- **itemId**: `number` - itemId of a toy.

## UseToyByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Use a toy in player's toybox.

```lua
UseToyByName(name)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/SlashCommandsOverrides.lua:31`):

```lua
UseToyByName(toyName)
```

**Arguments**

- **name**: `string` - (localized?) name of a toy.

