# Wowpedia notes: K

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## KeyRingButtonIDToInvSlotID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Map a keyring button to an inventory slot button for use in inventory functions.

```lua
invSlot = KeyRingButtonIDToInvSlotID(buttonID)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/ContainerFrame_Shared.lua:1407`):

```lua
GameTooltip:SetInventoryItem("player", KeyRingButtonIDToInvSlotID(self:GetID()));
```

**Arguments**

- **buttonID**: `number` - key ring button ID.

**Returns**

- **invSlot**: `number` - an inventory slot ID.

**Patch changes**

====<font color="#4ec9b0">Retail</font>====
Patch 4.2.0: Removed.
Patch 1.11.0: Added.

====<font color="#4ec9b0">Classic</font>====
Patch 1.13.3: Added.

