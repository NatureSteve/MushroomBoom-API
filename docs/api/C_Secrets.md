# C_Secrets

- **Present in:** all flavors
- **Namespace:** `C_Secrets` (functions are called as `C_Secrets.Name(...)`)
- **Blizzard system name(s):** SecretUtil
- **Source file(s):** `SecretPredicateAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanCompareUnitTokens](#c_secretscancompareunittokens) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerTypeSecrecy](#c_secretsgetpowertypesecrecy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellAuraSecrecy](#c_secretsgetspellaurasecrecy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellCastSecrecy](#c_secretsgetspellcastsecrecy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellCooldownSecrecy](#c_secretsgetspellcooldownsecrecy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasSecretRestrictions](#c_secretshassecretrestrictions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldActionCooldownBeSecret](#c_secretsshouldactioncooldownbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldAurasBeSecret](#c_secretsshouldaurasbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldCooldownsBeSecret](#c_secretsshouldcooldownsbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldSpellAuraBeSecret](#c_secretsshouldspellaurabesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldSpellBookItemCooldownBeSecret](#c_secretsshouldspellbookitemcooldownbesecret) | ✓ | ✓ | · | · | · |
| [ShouldSpellCooldownBeSecret](#c_secretsshouldspellcooldownbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldTotemSlotBeSecret](#c_secretsshouldtotemslotbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldTotemSpellBeSecret](#c_secretsshouldtotemspellbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitAuraIndexBeSecret](#c_secretsshouldunitauraindexbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitAuraInstanceBeSecret](#c_secretsshouldunitaurainstancebesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitAuraSlotBeSecret](#c_secretsshouldunitauraslotbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitComparisonBeSecret](#c_secretsshouldunitcomparisonbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitHealthMaxBeSecret](#c_secretsshouldunithealthmaxbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitIdentityBeSecret](#c_secretsshouldunitidentitybesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitPowerBeSecret](#c_secretsshouldunitpowerbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitPowerMaxBeSecret](#c_secretsshouldunitpowermaxbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitSpellCastBeSecret](#c_secretsshouldunitspellcastbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitSpellCastingBeSecret](#c_secretsshouldunitspellcastingbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitStatsBeSecret](#c_secretsshouldunitstatsbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitThreatStateBeSecret](#c_secretsshouldunitthreatstatebesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldUnitThreatValuesBeSecret](#c_secretsshouldunitthreatvaluesbesecret) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Secrets.CanCompareUnitTokens

**Versions:** all flavors `[FRETM]`

```lua
isUnitComparisonPermitted = C_Secrets.CanCompareUnitTokens(unit1, unit2)
```

> Returns true if queries to compare two input unit tokens are permitted. If this returns false, APIs guarded by the RequiresComparableUnitTokens predicate will fail.

| Argument | Type | Notes |
|---|---|---|
| `unit1` | `UnitToken` |  |
| `unit2` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitComparisonPermitted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetPowerTypeSecrecy

**Versions:** all flavors `[FRETM]`

```lua
secrecy = C_Secrets.GetPowerTypeSecrecy(powerType)
```

> Queries the base secrecy for a power type.

| Argument | Type | Notes |
|---|---|---|
| `powerType` | [`PowerType`](PowerTypeConstants.md#powertype) |  |

| Return | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](SecretWrapperConstants.md#secrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellAuraSecrecy

**Versions:** all flavors `[FRETM]`

```lua
secrecy = C_Secrets.GetSpellAuraSecrecy(spellIdentifier)
```

> Queries the base secrecy for a spell if queried as an aura.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](SecretWrapperConstants.md#secrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellCastSecrecy

**Versions:** all flavors `[FRETM]`

```lua
secrecy = C_Secrets.GetSpellCastSecrecy(spellIdentifier)
```

> Queries the base secrecy for a spell if queried as a cast.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](SecretWrapperConstants.md#secrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.GetSpellCooldownSecrecy

**Versions:** all flavors `[FRETM]`

```lua
secrecy = C_Secrets.GetSpellCooldownSecrecy(spellIdentifier)
```

> Queries the base secrecy for a spell if queried as a cooldown.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `secrecy` | [`SecrecyLevel`](SecretWrapperConstants.md#secrecylevel) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.HasSecretRestrictions

**Versions:** all flavors `[FRETM]`

```lua
hasSecretRestrictions = C_Secrets.HasSecretRestrictions()
```

> Returns true if this client build has secret value restrictions enabled. If false, all APIs that are tagged as potentially returning secrets will never do so.

| Return | Type | Notes |
|---|---|---|
| `hasSecretRestrictions` | `bool` |  |

### C_Secrets.ShouldActionCooldownBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isCooldownSecret = C_Secrets.ShouldActionCooldownBeSecret(actionID)
```

> Returns true if a given action bar slot ID will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldAurasBeSecret

**Versions:** all flavors `[FRETM]`

```lua
hasSecretAuras = C_Secrets.ShouldAurasBeSecret()
```

> Returns true if queries for aura data will generally produce secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretAuras` | `bool` |  |

### C_Secrets.ShouldCooldownsBeSecret

**Versions:** all flavors `[FRETM]`

```lua
hasSecretCooldowns = C_Secrets.ShouldCooldownsBeSecret()
```

> Returns true if queries for cooldown data will generally produce secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretCooldowns` | `bool` |  |

### C_Secrets.ShouldSpellAuraBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isAuraSecret = C_Secrets.ShouldSpellAuraBeSecret(spellIdentifier)
```

> Returns true if a given spell identifier would, if applied as an aura, produce secret values when queried.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldSpellBookItemCooldownBeSecret

**Versions:** Forever, Retail `[FR---]`

```lua
isCooldownSecret = C_Secrets.ShouldSpellBookItemCooldownBeSecret(spellBookItemSlotIndex, spellBookItemSpellBank)
```

> Returns true if a given spellbook item will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldSpellCooldownBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isCooldownSecret = C_Secrets.ShouldSpellCooldownBeSecret(spellIdentifier)
```

> Returns true if a given spell identifier will produce secret values for cooldowns if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isCooldownSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldTotemSlotBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isTotemSecret = C_Secrets.ShouldTotemSlotBeSecret(slot)
```

> Returns true if information about a totem slot will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isTotemSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldTotemSpellBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isTotemSecret = C_Secrets.ShouldTotemSpellBeSecret(spellID)
```

> Returns true if information about a spell when associated with a totem slot will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTotemSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraIndexBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraIndexBeSecret(unit, index, filter?)
```

> Returns true if a given aura index will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraInstanceBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraInstanceBeSecret(unit, auraInstanceID)
```

> Returns true if a given aura instance ID will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `auraInstanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitAuraSlotBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isAuraSecret = C_Secrets.ShouldUnitAuraSlotBeSecret(unit, slot)
```

> Returns true if a given aura slot ID will produce secret values if queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `slot` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAuraSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitComparisonBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitComparisonSecret = C_Secrets.ShouldUnitComparisonBeSecret(unit1, unit2)
```

> Returns true if queries that compare units will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit1` | `UnitToken` |  |
| `unit2` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitComparisonSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitHealthMaxBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitHealthMaxSecret = C_Secrets.ShouldUnitHealthMaxBeSecret(unit)
```

> Returns true if queries for maximum unit health will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitHealthMaxSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitIdentityBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitIdentitySecret = C_Secrets.ShouldUnitIdentityBeSecret(unit)
```

> Returns true if queries for unit identity (such as name or GUID) will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitIdentitySecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitPowerBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitPowerSecret = C_Secrets.ShouldUnitPowerBeSecret(unit, powerType?)
```

> Returns true if queries for unit power will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitPowerSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitPowerMaxBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitPowerMaxSecret = C_Secrets.ShouldUnitPowerMaxBeSecret(unit, powerType?)
```

> Returns true if queries for maximum unit power will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `powerType` | [`PowerType?`](PowerTypeConstants.md#powertype) |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitPowerMaxSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitSpellCastBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isSpellCastSecret = C_Secrets.ShouldUnitSpellCastBeSecret(unit, spellIdentifier)
```

> Returns true if queries for spell casting information for a unit would produce secret values when queried.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `spellIdentifier` | `SpellIdentifier` |  |

| Return | Type | Notes |
|---|---|---|
| `isSpellCastSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitSpellCastingBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isSpellCastingSecret = C_Secrets.ShouldUnitSpellCastingBeSecret(unit)
```

> Returns true if queries for spell casting information for a specific unit will generally produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isSpellCastingSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitStatsBeSecret

**Versions:** all flavors `[FRETM]`

```lua
hasSecretStats = C_Secrets.ShouldUnitStatsBeSecret()
```

> Returns true if queries for unit statistics will produce secret values.

| Return | Type | Notes |
|---|---|---|
| `hasSecretStats` | `bool` |  |

### C_Secrets.ShouldUnitThreatStateBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitThreatSecret = C_Secrets.ShouldUnitThreatStateBeSecret(unit, mobUnit?)
```

> Returns true if queries for unit threat status will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobUnit` | `UnitToken?` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitThreatSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Secrets.ShouldUnitThreatValuesBeSecret

**Versions:** all flavors `[FRETM]`

```lua
isUnitThreatSecret = C_Secrets.ShouldUnitThreatValuesBeSecret(unit, mobUnit)
```

> Returns true if queries for unit threat values will produce secret values.

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `mobUnit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnitThreatSecret` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
