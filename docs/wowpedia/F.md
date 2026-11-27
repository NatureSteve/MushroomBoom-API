# Wowpedia notes: F

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## FactionToggleAtWar

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Toggles the At War status for a faction.

```lua
FactionToggleAtWar(rowIndex)
```

**Arguments**

- **rowIndex**: `number` - The row index of the faction to toggle the At War status for. The row must have a true canToggleAtWar value (From GetFactionInfo)

**Details**

The UPDATE_FACTION event will be fired after the change.

## FillLocalizedClassList

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Fills a table with localized male or female class names.

```lua
tbl = FillLocalizedClassList(tbl [, isFemale])
```

Blizzard UI call (Forever, `Blizzard_FrameXMLBase/Cata/Constants.lua:64`):

```lua
FillLocalizedClassList(LOCALIZED_CLASS_NAMES_MALE, false);
```

**Arguments**

- **classTable**: `table` - The table you want to be filled with the data.
- **isFemale**: `boolean?` - If the table should be filled with female class names.

**Returns**

- **classTable**: `table` - The same table argument you passed.

## FindBaseSpellByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
baseSpellID = FindBaseSpellByID(spellID)
```

**Arguments**

- **spellID**: `number`

**Returns**

- **baseSpellID**: `number`

**Patch changes**

Patch 8.0.1: Added.

## FindSpellOverrideByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
overrideSpellID = FindSpellOverrideByID(spellID)
```

**Arguments**

- **spellID**: `number`

**Returns**

- **overrideSpellID**: `number`

**Patch changes**

Patch 8.0.1: Added.

## FlipCameraYaw

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Rotates the camera around the Z-axis.

```lua
FlipCameraYaw(angle)
```

Blizzard UI call (Forever, `Blizzard_GamepadTargeting/TargetLogic.lua:60`):

```lua
FlipCameraYaw(180);
```

**Arguments**

- **angle**: `number`

**Details**

- Rotates the camera about the Z-axis by the angle amount specified in degrees.

## FlyoutHasSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns whether a flyout contains a specific spell.

```lua
hasSpell = FlyoutHasSpell(flyoutID, spellID)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/ActionButton.lua:1045`):

```lua
elseif (actionType == "flyout" and FlyoutHasSpell(id, arg1)) then
```

**Arguments**

- **flyoutID**: `number` - flyout ID (as returned by `GetSpellBookItemInfo` or `GetActionInfo`).
- **spellID**: `number` - spell ID.

**Returns**

- **hasSpell**: `boolean` - true if the flyout contains the specified spell, false otherwise.

**Patch changes**

Patch 5.1.0: Added.

## forceinsecure

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Taints the current execution path.

```lua
forceinsecure()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:841`):

```lua
forceinsecure();
```

**Patch changes**

Patch 3.0.2: Added.

