# Wowpedia notes: N

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## NeutralPlayerSelectFaction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Allows a Pandaren to choose a faction.

```lua
NeutralPlayerSelectFaction(factionIndex)
```

**Arguments**

- **factionIndex**: `number` - 1 to choose the Horde, 2 to choose the Alliance.

**Details**

- Available to neutral Pandaren characters after completing the Wandering Isle storyline.
- `SHOW_FACTION_SELECT_UI` indicates that a faction choice can be made.

**Patch changes**

Patch 5.0.4: Added.

## NumTaxiNodes

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of flight paths on the taxi map.

```lua
numNodes = NumTaxiNodes()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Shared/TaxiFrame.lua:54`):

```lua
local num_nodes = NumTaxiNodes();
```

**Returns**

- **numNodes**: `number` - total number of flight points on the currently open taxi map; 0 if the taxi map is not open.

**Details**

- Taxi information is only available while the taxi map is open -- between the `TAXIMAP_OPENED` and `TAXIMAP_CLOSED` events.

