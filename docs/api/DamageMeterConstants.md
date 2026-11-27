# DamageMeterConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DamageMeterConstants
- **Source file(s):** `DamageMeterConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### DamageMeterCombineSessionType

Lua: `Enum.DamageMeterCombineSessionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `ChallengeMode` | 1 |
| `Arena` | 2 |
| `ArenaMultiRound` | 3 |

### DamageMeterOverrideType

Lua: `Enum.DamageMeterOverrideType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Ignore` | 0 |
| `AllowFriendlyFire` | 1 |
| `RedirectSourceToOwner` | 2 |
| `RedirectSourceToAuraCaster` | 3 |
| `IgnoreForAbsorbSpell` | 4 |

### DamageMeterSessionType

Lua: `Enum.DamageMeterSessionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Overall` | 0 |
| `Current` | 1 |
| `Expired` | 2 |

### DamageMeterSourceDisplayType

Lua: `Enum.DamageMeterSourceDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Ally` | 1 |
| `Enemy` | 2 |

### DamageMeterSpellDetailsDisplayType

Lua: `Enum.DamageMeterSpellDetailsDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `SpellCasted` | 0 |
| `UnitSpecificSpellCasted` | 1 |
| `SpellAffected` | 2 |
| `Deaths` | 3 |
| `EnemyDamageTaken` | 4 |

### DamageMeterStorageType

Lua: `Enum.DamageMeterStorageType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Damage` | 0 |
| `HealingAndAbsorbs` | 1 |
| `Absorbs` | 2 |
| `Interrupts` | 3 |
| `Dispels` | 4 |
| `DamageTaken` | 5 |
| `AvoidableDamageTaken` | 6 |
| `Deaths` | 7 |
| `EnemyDamageTaken` | 8 |

### DamageMeterType

Lua: `Enum.DamageMeterType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DamageDone` | 0 |
| `Dps` | 1 |
| `HealingDone` | 2 |
| `Hps` | 3 |
| `Absorbs` | 4 |
| `Interrupts` | 5 |
| `Dispels` | 6 |
| `DamageTaken` | 7 |
| `AvoidableDamageTaken` | 8 |
| `Deaths` | 9 |
| `EnemyDamageTaken` | 10 |
