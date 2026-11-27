# Wowpedia notes: T

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## TakeInboxItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Takes the attached item from the mailbox message.

```lua
TakeInboxItem(index, itemIndex)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1175`):

```lua
TakeInboxItem(InboxFrame.openMailID, index);
```

**Arguments**

- index**

- the index of the mailbox message you want to take the item attachment from.

  - itemIndex**

- The index of the item to take (1-ATTACHMENTS_MAX_RECEIVE(16))

**Returns**

Always returns nil.  (note: please confirm)  As the request is done to the server asynchronously and might fail, then if knowing whether the action was successful is important, you will need to check afterward that it was.

**Details**

Sends a request to the server to take an item attachment from a mail message.  Note that this is only a request to the server, and the action might fail.  Possible reasons for failure include that the users bags are full, that they already have the maximum number of the item they are allowed to have (eg, a unique item), or that a prior TakeInboxItem() request is still being processed by the server.  There may be other reasons for failure.Would attempt to take the attachment from the first message in the Inbox and place it in the next available container slot.

## TakeInboxMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Take the attached money from the mailbox message at index.

```lua
TakeInboxMoney(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1650`):

```lua
TakeInboxMoney(self.mailIndex);
```

**Arguments**

- **index**: `number` - a number representing a message in the inbox

## TakeTaxiNode

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Travels to the specified flight path node.

```lua
TakeTaxiNode(index)
```

Blizzard UI call (Forever, `Blizzard_FlightMap/FM_FlightPathDataProvider.lua:236`):

```lua
TakeTaxiNode(self.taxiNodeData.slotIndex);
```

**Arguments**

- **index**: `number` - Taxi node index to begin travelling to, ascending from 1 to `NumTaxiNodes()`.

## TaxiGetDestX

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the horizontal position of the destination node of a given route to the destination.

```lua
local dX = TaxiGetDestX(destinationIndex, routeIndex)
```

**Arguments**

(destinationIndex, routeIndex)

- **destinationIndex**: `number` - The final destination taxi node.
- **routeIndex**: `number` - The index of the route to get the source from.

**Returns**

- **dX**: `number` - The horizontal position of the destination node for the route.

## TaxiGetDestY

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the vertical position of the destination node of a given route to the destination.

```lua
local dY = TaxiGetDestY(destinationIndex, routeIndex)
```

**Arguments**

- **destinationIndex**: `number` - The final destination taxi node.
- **routeIndex**: `number` - The index of the route to get the source from.

**Returns**

- **dY**: `number` - The vertical position of the destination node for the route.

## TaxiGetSrcX

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the horizontal position of the source node of a given route to the destination.

```lua
local sX = TaxiGetSrcX(destinationIndex, routeIndex)
```

**Arguments**

(destinationIndex, routeIndex)

- **destinationIndex**: `number` - The final destination taxi node.
- **routeIndex**: `number` - The index of the route to get the source from.

**Returns**

- **sX**: `number` - The horizontal position of the source node.

## TaxiGetSrcY

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the vertical position of the source node of a given route to the destination.

```lua
local sY = TaxiGetSrcY(destinationIndex, routeIndex)
```

**Arguments**

(destinationIndex, routeIndex)

- **destinationIndex**: `number` - The final destination taxi node.
- **routeIndex**: `number` - The index of the route to get the source from.

**Returns**

- **sY**: `number` - The vertical position of the source node.

## TaxiNodeCost

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the cost of the flight path in copper.

```lua
cost = TaxiNodeCost(slot)
```

Blizzard UI call (Forever, `Blizzard_FlightMap/FM_FlightPathDataProvider.lua:250`):

```lua
local cost = TaxiNodeCost(self.taxiNodeData.slotIndex);
```

**Arguments**

- **slot**: `number` - 1 ascending to `NumTaxiNodes()`, out of bound numbers triggers lua error.

**Returns**

- **cost**: `number` - returns the cost in copper, 0 if destination is undiscovered, free or current node.

**Details**

- Taxi information is only available while the taxi map is open -- between the TAXIMAP_OPENED and TAXIMAP_CLOSED events.
- "invalid taxi node slot" is an error triggered by out-of-bound slot (0 or NumTaxiNodes() < slot) or if there is no taxi map open.
- For some reason, this returns the original cost of the given slot, not taking into account any reductions you get due to faction. -pircio

## TaxiNodeGetType

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the type of a flight path node.

```lua
type = TaxiNodeGetType(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Shared/TaxiFrame.lua:66`):

```lua
local type = TaxiNodeGetType(index);
```

**Arguments**

- **index**: `number` - Taxi map node index, ascending from 1 to `NumTaxiNodes()`.

**Returns**

- **type**: `string` - "CURRENT" for the player's current position, "REACHABLE" for nodes that can be travelled to, "DISTANT" for nodes that can't be travelled to, and "NONE" if the index is out of bounds.

**Details**

- Taxi information is only available while the taxi map is open -- between the `TAXIMAP_OPENED` and `TAXIMAP_CLOSED` events.

## TaxiNodeName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the name of a flight path node.

```lua
name = TaxiNodeName(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Shared/TaxiFrame.lua:138`):

```lua
GameTooltip:AddLine(TaxiNodeName(index), nil, nil, nil, true);
```

**Arguments**

- **index**: `number` - Index of the taxi map node, ascending from 1 to `NumTaxiNodes()`

**Returns**

- **name**: `string` - name of the specified flight point, or "INVALID" if the index is out of bounds.

**Details**

- Taxi information is only available while the taxi map is open -- between the `TAXIMAP_OPENED` and `TAXIMAP_CLOSED` events.

## TaxiNodePosition

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-05-19

Returns the position of a flight point on the taxi map.

```lua
x,y = TaxiNodePosition(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Shared/TaxiFrame.lua:71`):

```lua
local x, y = TaxiNodePosition(button:GetID());
```

**Arguments**

- index**

- index of a flight point between 1 and NumTaxiNodes()

**Returns**

- x**

- Horizontal coordinate of the taxi note (as a proportion of the taxi map's width; 0 = left edge, 1 = right edge)

  - y**

- Vertical coordinate of the taxi note (as a proportion of the taxi map's width; 0 = bottom edge, 1 = top edge)

----
- ***Example***
 local x,y = TaxiNodePosition(1);

## ToggleAutoRun

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Turns auto-run on or off.

```lua
ToggleAutoRun()
```

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.10.0: Now requires a hardware event.

## ToggleGlyphFilter

**Versions:** MoP `[----M]` · Wowpedia page edited 2020-04-04

__NOTOC__
Toggles the state of a glyph filter

```lua
ToggleGlyphFilter(filter)
```

Blizzard UI call (Era, `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:76`):

```lua
ToggleGlyphFilter(filter);
```

**Arguments**

- **filter**: Integer - Glyph filter index ( 1 = Primal, 2 = Major, 4 = Minor, 8 = Known, 16 = Unknown )

**Returns**

- **nil**

## TogglePVP

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Toggles the player's PvP flag on or off.

```lua
TogglePVP()
```

**Details**

- `TogglePVP()` is equivalent to `SetPVP(not GetPVPDesired())`
- This setting is different from war mode.

## ToggleRun

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Toggle between running and walking.

```lua
ToggleRun(theTime)
```

**Arguments**

- **theTime**: Toggle between running and walking at the specified time, per `GetTime` * 1000.

**Patch changes**

Patch 2.0.1: Protected.

## TurnLeftStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Turns the player left at the specified time.

```lua
TurnLeftStart(startTime)
```

**Arguments**

- **startTime**: `number` - Begin turning left at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## TurnLeftStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops turning left at the specified time.

```lua
TurnLeftStop(stopTime)
```

**Arguments**

- **stopTime**: Stop turning left at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## TurnOrActionStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Starts a "right click" in the 3D game world.

```lua
TurnOrActionStart()
```

**Details**

- This function is called when right clicking in the 3D world.
- Calling this function clears the "mouseover" unit.
- When used alone, puts you into a "mouseturn" mode until TurnOrActionStop is called.
- IMPORTANT: The normal restrictions regarding hardware event initiations still apply to anything this function might do.

**Patch changes**

Patch 2.0.1: Protected.

## TurnOrActionStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Stops a "right click" in the 3D game world.

```lua
TurnOrActionStop()
```

**Details**

- This function is called when right clicking in the 3D world. Most usefull it can initiate attack on the selected unit if no move occurs.
- When used alone, can cancel a "mouseturn" started by a call to TurnOrActionStart.
- IMPORTANT: The normal restrictions regarding hardware event initiations still apply to anything this function might do.

**Patch changes**

Patch 2.0.1: Protected.

## TurnRightStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Turns the player right at the specified time.

```lua
TurnRightStart(startTime)
```

**Arguments**

- **startTime**: `number` - Begin turning right at this time, per `GetTime` * 1000

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## TurnRightStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops turning right at the specified time.

```lua
TurnRightStop(startTime)
```

**Arguments**

- **stopTime**: Stop turning right at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

