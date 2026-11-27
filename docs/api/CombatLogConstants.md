# CombatLogConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CombatLogConstants
- **Source file(s):** `CombatLogConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CombatLogMessageLimits

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `CombatLogDefaultMessageLimit` | `number` | `300` |
| `CombatLogMaximumMessageLimit` | `number` | `1000` |

### CombatLogObject

Lua: `Enum.CombatLogObject`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Empty` | 0 |
| `AffiliationMine` | 1 |
| `AffiliationParty` | 2 |
| `AffiliationRaid` | 4 |
| `AffiliationOutsider` | 8 |
| `ReactionFriendly` | 16 |
| `ReactionNeutral` | 32 |
| `ReactionHostile` | 64 |
| `ControlPlayer` | 256 |
| `ControlNpc` | 512 |
| `TypePlayer` | 1024 |
| `TypeNpc` | 2048 |
| `TypePet` | 4096 |
| `TypeGuardian` | 8192 |
| `TypeObject` | 16384 |
| `Target` | 65536 |
| `Focus` | 131072 |
| `Maintank` | 262144 |
| `Mainassist` | 524288 |
| `None` | 2147483648 |

### CombatLogObjectMasks

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `COMBATLOG_OBJECT_AFFILIATION_MASK` | `CombatLogObject` | `15` |
| `COMBATLOG_OBJECT_REACTION_MASK` | `CombatLogObject` | `240` |
| `COMBATLOG_OBJECT_CONTROL_MASK` | `CombatLogObject` | `768` |
| `COMBATLOG_OBJECT_TYPE_MASK` | `CombatLogObject` | `64512` |
| `COMBATLOG_OBJECT_SPECIAL_MASK` | `CombatLogObject` | `4294901760` |

### CombatLogObjectTarget

Lua: `Enum.CombatLogObjectTarget`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Raidtarget1` | 1 |
| `Raidtarget2` | 2 |
| `Raidtarget3` | 4 |
| `Raidtarget4` | 8 |
| `Raidtarget5` | 16 |
| `Raidtarget6` | 32 |
| `Raidtarget7` | 64 |
| `Raidtarget8` | 128 |
| `RaidNone` | 2147483648 |

### CombatLogObjectTargetMasks

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `COMBATLOG_OBJECT_RAID_TARGET_MASK` | `CombatLogObjectTarget` | `255` |
| `COMBATLOG_OBJECT_RAID_MASK` | `CombatLogObjectTarget` | `4294967295` |
