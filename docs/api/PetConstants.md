# PetConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PetConstants
- **Source file(s):** `PetConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PetActionFeedback

Lua: `Enum.PetActionFeedback`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `Dead` | 1 |
| `InvalidTarget` | 2 |
| `FriendlyTarget` | 3 |
| `NoPath` | 4 |

### PetActionbuttonType

Lua: `Enum.PetActionbuttonType`

*Enumeration* · **Versions:** Forever, Era, TBC, MoP `[F-ETM]`

**In Forever:**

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

**In Era, TBC, MoP:**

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
| `Max` | 18 |
| `VehicleAction` | 19 |

### PetConsts

*Constants* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Type | Value |
|---|---|---|
| `PETNUMBER_INVALIDSLOT` | `number` | `-1` |
| `MAX_SUMMONABLE_PETS` | `number` | `25` |
| `PETNUMBER_INVALIDPET` | `number` | `0` |
| `PETNUMBER_PENDINGPET` | `number` | `-1` |

### PetConsts_Camelot

*Constants* · **Versions:** Forever `[F----]`

| Name | Type | Value |
|---|---|---|
| `PET_XP_LEVEL_MODIFIER` | `number` | `0.25` |
| `NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` | `number` | `1` |
| `MAX_SUMMONABLE_HUNTER_PETS` | `number` | `Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_STABLE_SLOTS` | `number` | `2` |
| `EXTRA_PET_STABLE_SLOT` | `number` | `Constants.PetConsts.PETNUMBER_INVALIDSLOT` |
| `STABLED_PETS_FIRST_SLOT_INDEX` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_HUNTER_PETS` |
| `NUM_PET_SLOTS_HUNTER` | `number` | `Constants.PetConsts.MAX_STABLE_SLOTS + Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_NUM_PET_SLOTS` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `DEFAULT_PET_PERSONALITY` | `number` | `1` |

### PetConsts_PostCata

*Constants* · **Versions:** MoP `[----M]`

| Name | Type | Value |
|---|---|---|
| `NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` | `number` | `5` |
| `MAX_SUMMONABLE_HUNTER_PETS` | `number` | `Constants.PetConsts_PostCata.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_STABLE_SLOTS` | `number` | `200` |
| `EXTRA_PET_STABLE_SLOT` | `number` | `Constants.PetConsts_PostCata.MAX_SUMMONABLE_HUNTER_PETS` |
| `STABLED_PETS_FIRST_SLOT_INDEX` | `number` | `Constants.PetConsts_PostCata.EXTRA_PET_STABLE_SLOT` |
| `NUM_PET_SLOTS_HUNTER` | `number` | `Constants.PetConsts_PostCata.MAX_STABLE_SLOTS + Constants.PetConsts_PostCata.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `NUM_PET_SLOTS_DEATHKNIGHT` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `DEATHKNIGHT_PET_CREATURE_ID` | `number` | `26125` |
| `NUM_PET_SLOTS_MAGE` | `number` | `1` |
| `NUM_PET_SLOTS_WARLOCK` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `MAX_NUM_PET_SLOTS` | `number` | `Constants.PetConsts_PostCata.NUM_PET_SLOTS_HUNTER` |
| `PET_MAX_LEVEL_DIFFERENCE` | `number` | `0` |

### PetConsts_PreWrath

*Constants* · **Versions:** Era, TBC `[--ET-]`

| Name | Type | Value |
|---|---|---|
| `NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` | `number` | `1` |
| `MAX_SUMMONABLE_HUNTER_PETS` | `number` | `Constants.PetConsts_PreWrath.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_STABLE_SLOTS` | `number` | `2` |
| `EXTRA_PET_STABLE_SLOT` | `number` | `Constants.PetConsts.PETNUMBER_INVALIDSLOT` |
| `STABLED_PETS_FIRST_SLOT_INDEX` | `number` | `Constants.PetConsts_PreWrath.MAX_SUMMONABLE_HUNTER_PETS` |
| `NUM_PET_SLOTS_HUNTER` | `number` | `Constants.PetConsts_PreWrath.MAX_STABLE_SLOTS + Constants.PetConsts_PreWrath.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `NUM_PET_SLOTS_DEATHKNIGHT` | `number` | `0` |
| `DEATHKNIGHT_PET_CREATURE_ID` | `number` | `0` |
| `NUM_PET_SLOTS_MAGE` | `number` | `1` |
| `NUM_PET_SLOTS_WARLOCK` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `MAX_NUM_PET_SLOTS` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_PETS` |
| `PET_MAX_LEVEL_DIFFERENCE` | `number` | `70` |

### PetConsts_Retail

*Constants* · **Versions:** Retail `[-R---]`

| Name | Type | Value |
|---|---|---|
| `PET_XP_LEVEL_MODIFIER` | `number` | `0.05` |
| `NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` | `number` | `5` |
| `MAX_SUMMONABLE_HUNTER_PETS` | `number` | `Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_STABLE_SLOTS` | `number` | `200` |
| `EXTRA_PET_STABLE_SLOT` | `number` | `Constants.PetConsts.MAX_SUMMONABLE_HUNTER_PETS` |
| `STABLED_PETS_FIRST_SLOT_INDEX` | `number` | `Constants.PetConsts.EXTRA_PET_STABLE_SLOT` |
| `NUM_PET_SLOTS_HUNTER` | `number` | `Constants.PetConsts.MAX_STABLE_SLOTS + Constants.PetConsts.NUM_PET_SLOTS_THAT_NEED_LEARNED_SPELL` |
| `MAX_NUM_PET_SLOTS` | `number` | `Constants.PetConsts.NUM_PET_SLOTS_HUNTER` |
| `DEFAULT_PET_PERSONALITY` | `number` | `0` |

### PetMode

Lua: `Enum.PetMode`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Passive` | 0 |
| `Defensive` | 1 |
| `Aggressive` | 2 |
| `Assist` | 3 |

### PetOrders

Lua: `Enum.PetOrders`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Wait` | 0 |
| `Follow` | 1 |
| `Attack` | 2 |
| `Dismiss` | 3 |
| `MoveTo` | 4 |

### PetOverride

Lua: `Enum.PetOverride`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `AICombatControl` | 1 |
| `AICombatPassive` | 2 |
| `OwnerMounted` | 4 |

### Pettameresult

Lua: `Enum.Pettameresult`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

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

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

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

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Renameable` | 1 |
| `Dismissable` | 2 |
| `RecentlyTamed` | 4 |
| `Stampede` | 8 |
| `ExtraPet` | 16 |
