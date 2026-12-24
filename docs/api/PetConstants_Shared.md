# PetConstants_Shared

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PetConstants_Shared
- **Source file(s):** `PetConstants_SharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PetActionFeedback

Lua: `Enum.PetActionFeedback`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `Dead` | 1 |
| `InvalidTarget` | 2 |
| `FriendlyTarget` | 3 |
| `NoPath` | 4 |

### PetActionbuttonType

Lua: `Enum.PetActionbuttonType`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Spell` | 1 |
| `Slot1Obsolete` | 2 |
| `Slot2Obsolete` | 3 |
| `Slot3Obsolete` | 4 |
| `Slot4Obsolete` | 5 |
| `Mode` | 6 |
| `Orders` | 7 |
| `Slot1` | 8 |
| `Slot2` | 9 |
| `Slot3` | 10 |
| `Slot4` | 11 |
| `Slot5` | 12 |
| `Slot6` | 13 |
| `Slot7` | 14 |
| `Slot8` | 15 |
| `Slot9` | 16 |
| `Slot10` | 17 |
| `Slot11` | 18 |
| `Slot12` | 19 |
| `Slot13` | 20 |
| `Slot14` | 21 |
| `Slot15` | 22 |
| `Slot16` | 23 |
| `Slot17` | 24 |
| `Slot18` | 25 |
| `Max` | 26 |
| `VehicleAction` | 27 |

### PetMode

Lua: `Enum.PetMode`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Passive` | 0 |
| `Defensive` | 1 |
| `Aggressive` | 2 |
| `Assist` | 3 |

### PetOrders

Lua: `Enum.PetOrders`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Wait` | 0 |
| `Follow` | 1 |
| `Attack` | 2 |
| `Dismiss` | 3 |
| `MoveTo` | 4 |

### PetOverride

Lua: `Enum.PetOverride`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AICombatControl` | 1 |
| `AICombatPassive` | 2 |
| `OwnerMounted` | 4 |

### Pettameresult

Lua: `Enum.Pettameresult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Ok` | 0 |
| `Invalidcreature` | 1 |
| `Toomany` | 2 |
| `Creaturealreadyowned` | 3 |
| `Nottameable` | 4 |
| `Anothersummonactive` | 5 |
| `Unitscanttame` | 6 |
| `Nopetavailable` | 7 |
| `Internalerror` | 8 |
| `Toohighlevel` | 9 |
| `Dead` | 10 |
| `Notdead` | 11 |
| `Cantcontrolexotic` | 12 |
| `Invalidslot` | 13 |
| `EliteToohighlevel` | 14 |
| `Numresults` | 15 |

### StableResult

Lua: `Enum.StableResult`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `MaxSlots` | 0 |
| `InsufficientFunds` | 1 |
| `NotStableMaster` | 2 |
| `InvalidSlot` | 3 |
| `NoPet` | 4 |
| `AlreadyStabled` | 5 |
| `AlreadySummoned` | 6 |
| `NotFound` | 7 |
| `StableSuccess` | 8 |
| `UnstableSuccess` | 9 |
| `ReviveSuccess` | 10 |
| `CantControlExotic` | 11 |
| `InternalError` | 12 |
| `CheckForLuaHack` | 13 |
| `BuySlotSuccess` | 14 |
| `FavoriteToggle` | 15 |
| `PetRenamed` | 16 |

### UnitMirrorPetFlags

Lua: `Enum.UnitMirrorPetFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Renameable` | 1 |
| `Dismissable` | 2 |
| `RecentlyTamed` | 4 |
| `Stampede` | 8 |
| `ExtraPet` | 16 |
