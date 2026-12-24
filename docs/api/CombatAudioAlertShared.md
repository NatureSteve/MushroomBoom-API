# CombatAudioAlertShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CombatAudioAlertShared
- **Source file(s):** `CombatAudioAlertSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CombatAudioAlertCastState

Lua: `Enum.CombatAudioAlertCastState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Off` | 0 |
| `OnCastStart` | 1 |
| `OnCastEnd` | 2 |

### CombatAudioAlertCategory

Lua: `Enum.CombatAudioAlertCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `General` | 0 |
| `PlayerHealth` | 1 |
| `TargetHealth` | 2 |
| `PlayerCast` | 3 |
| `TargetCast` | 4 |
| `PlayerResource1` | 5 |
| `PlayerResource2` | 6 |
| `PartyHealth` | 7 |
| `PlayerDebuffs` | 8 |
| `PlayerHealthPulse` | 9 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `General` | 0 |
| `PlayerHealth` | 1 |
| `TargetHealth` | 2 |
| `PlayerCast` | 3 |
| `TargetCast` | 4 |
| `PlayerResource1` | 5 |
| `PlayerResource2` | 6 |
| `PartyHealth` | 7 |
| `PlayerDebuffs` | 8 |

### CombatAudioAlertDebuffSelfAlertValues

Lua: `Enum.CombatAudioAlertDebuffSelfAlertValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Off` | 0 |
| `DispelType` | 1 |

### CombatAudioAlertPartyPercentValues

Lua: `Enum.CombatAudioAlertPartyPercentValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Off` | 0 |
| `Under100Percent` | 1 |
| `Under90Percent` | 2 |
| `Under80Percent` | 3 |
| `Under70Percent` | 4 |
| `Under60Percent` | 5 |
| `Under50Percent` | 6 |
| `Under40Percent` | 7 |
| `Under30Percent` | 8 |
| `Under20Percent` | 9 |
| `Under10Percent` | 10 |

### CombatAudioAlertPercentValues

Lua: `Enum.CombatAudioAlertPercentValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Off` | 0 |
| `Every10Percent` | 1 |
| `Every20Percent` | 2 |
| `Every30Percent` | 3 |
| `Every40Percent` | 4 |
| `Every50Percent` | 5 |

### CombatAudioAlertPlayerCastFormatValues

Lua: `Enum.CombatAudioAlertPlayerCastFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CastingSpellname` | 0 |
| `CastSpellname` | 1 |
| `Casting` | 2 |
| `Cast` | 3 |
| `Spellname` | 4 |

### CombatAudioAlertPlayerDebuffFormatValues

Lua: `Enum.CombatAudioAlertPlayerDebuffFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Full` | 0 |
| `NoSpellname` | 1 |

### CombatAudioAlertPlayerHealthFormatValues

Lua: `Enum.CombatAudioAlertPlayerHealthFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `HealthFull` | 0 |
| `HealthNoPercent` | 1 |
| `HealthNoPercentDiv10` | 2 |
| `NoHealthFull` | 3 |
| `NoHealthNoPercent` | 4 |
| `NoHealthNoPercentDiv10` | 5 |

### CombatAudioAlertPlayerResourceFormatValues

Lua: `Enum.CombatAudioAlertPlayerResourceFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ResourceFull` | 0 |
| `ResourceNoPercent` | 1 |
| `ResourceNoPercentDiv10` | 2 |
| `NoResourceFull` | 3 |
| `NoResourceNoPercent` | 4 |
| `NoResourceNoPercentDiv10` | 5 |

### CombatAudioAlertPulsePercentValues

Lua: `Enum.CombatAudioAlertPulsePercentValues`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Name | Value |
|---|---|
| `Off` | 0 |
| `Under90Percent` | 1 |
| `Under80Percent` | 2 |
| `Under70Percent` | 3 |
| `Under60Percent` | 4 |
| `Under50Percent` | 5 |
| `Under40Percent` | 6 |
| `Under30Percent` | 7 |
| `Under20Percent` | 8 |
| `Under10Percent` | 9 |

**In Retail:**

| Name | Value |
|---|---|
| `Off` | 0 |
| `Under90Percent` | 1 |
| `Under80Percent` | 2 |
| `Under70Percent` | 3 |
| `Under60Percent` | 4 |
| `Under50Percent` | 5 |
| `Under40Percent` | 6 |
| `Under30Percent` | 7 |
| `Under20Percent` | 8 |
| `Under10Percent` | 9 |
| `AlwaysOn` | 10 |

### CombatAudioAlertSayIfTargetedType

Lua: `Enum.CombatAudioAlertSayIfTargetedType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Aggro` | 1 |
| `Targeted` | 2 |
| `TargetedBy` | 3 |

### CombatAudioAlertSpecSetting

Lua: `Enum.CombatAudioAlertSpecSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Resource1Percent` | 0 |
| `Resource1Format` | 1 |
| `Resource1Voice` | 2 |
| `Resource1Volume` | 3 |
| `Resource2Percent` | 4 |
| `Resource2Format` | 5 |
| `Resource2Voice` | 6 |
| `Resource2Volume` | 7 |
| `SayIfTargeted` | 8 |

### CombatAudioAlertTargetCastFormatValues

Lua: `Enum.CombatAudioAlertTargetCastFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TargetCastingSpellname` | 0 |
| `TargetCastSpellname` | 1 |
| `CastingSpellname` | 2 |
| `CastSpellname` | 3 |
| `Casting` | 4 |
| `Cast` | 5 |
| `Spellname` | 6 |

### CombatAudioAlertTargetDeathBehavior

Lua: `Enum.CombatAudioAlertTargetDeathBehavior`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `SayTargetDead` | 1 |

### CombatAudioAlertTargetHealthFormatValues

Lua: `Enum.CombatAudioAlertTargetHealthFormatValues`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NoHealthFull` | 0 |
| `NoHealthNoPercent` | 1 |
| `NoHealthNoPercentDiv10` | 2 |
| `HealthFull` | 3 |
| `HealthNoPercent` | 4 |
| `HealthNoPercentDiv10` | 5 |
| `TargetFull` | 6 |
| `TargetNoPercent` | 7 |
| `TargetNoPercentDiv10` | 8 |

### CombatAudioAlertThrottle

Lua: `Enum.CombatAudioAlertThrottle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Sample` | 0 |
| `PlayerHealth` | 1 |
| `TargetHealth` | 2 |
| `PlayerCast` | 3 |
| `TargetCast` | 4 |
| `PlayerResource1` | 5 |
| `PlayerResource2` | 6 |
| `PlayerHealthSamePercent` | 7 |
| `TargetHealthSamePercent` | 8 |
| `PlayerResource1SamePercent` | 9 |
| `PlayerResource2SamePercent` | 10 |

### CombatAudioAlertType

Lua: `Enum.CombatAudioAlertType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Health` | 0 |
| `Cast` | 1 |

### CombatAudioAlertUnit

Lua: `Enum.CombatAudioAlertUnit`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Player` | 0 |
| `Target` | 1 |
