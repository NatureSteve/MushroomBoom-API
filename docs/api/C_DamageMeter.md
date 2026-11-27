# C_DamageMeter

- **Present in:** all flavors
- **Namespace:** `C_DamageMeter` (functions are called as `C_DamageMeter.Name(...)`)
- **Blizzard system name(s):** DamageMeter
- **Source file(s):** `DamageMeterDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAvailableCombatSessions](#c_damagemetergetavailablecombatsessions) | ✓ | ✓ | ✓ | ✓ |
| [GetCombatSessionFromID](#c_damagemetergetcombatsessionfromid) | ✓ | ✓ | ✓ | ✓ |
| [GetCombatSessionFromType](#c_damagemetergetcombatsessionfromtype) | ✓ | ✓ | ✓ | ✓ |
| [GetCombatSessionSourceFromID](#c_damagemetergetcombatsessionsourcefromid) | ✓ | ✓ | ✓ | ✓ |
| [GetCombatSessionSourceFromType](#c_damagemetergetcombatsessionsourcefromtype) | ✓ | ✓ | ✓ | ✓ |
| [GetSessionDurationSeconds](#c_damagemetergetsessiondurationseconds) | ✓ | ✓ | ✓ | ✓ |
| [IsDamageMeterAvailable](#c_damagemeterisdamagemeteravailable) | ✓ | ✓ | ✓ | ✓ |
| [ResetAllCombatSessions](#c_damagemeterresetallcombatsessions) | ✓ | ✓ | ✓ | ✓ |

### C_DamageMeter.GetAvailableCombatSessions

**Versions:** all flavors `[RETM]`

```lua
availableSessions = C_DamageMeter.GetAvailableCombatSessions()
```

> Returns a list of combat sessions currently being tracked.

| Return | Type | Notes |
|---|---|---|
| `availableSessions` | [`DamageMeterAvailableCombatSession[]`](#damagemeteravailablecombatsession) |  |

### C_DamageMeter.GetCombatSessionFromID

**Versions:** all flavors `[RETM]`

```lua
session = C_DamageMeter.GetCombatSessionFromID(sessionID, type)
```

> Returns the data for the player's combat session with the specified ID.

| Argument | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `type` | [`DamageMeterType`](DamageMeterConstants.md#damagemetertype) |  |

| Return | Type | Notes |
|---|---|---|
| `session` | [`DamageMeterCombatSession`](#damagemetercombatsession) |  |

Flags: `SecretWhenInCombat`, `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionFromType

**Versions:** all flavors `[RETM]`

```lua
session = C_DamageMeter.GetCombatSessionFromType(sessionType, type)
```

> Returns the data for the player's current combat session.

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](DamageMeterConstants.md#damagemetersessiontype) |  |
| `type` | [`DamageMeterType`](DamageMeterConstants.md#damagemetertype) |  |

| Return | Type | Notes |
|---|---|---|
| `session` | [`DamageMeterCombatSession`](#damagemetercombatsession) |  |

Flags: `SecretWhenInCombat`, `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionSourceFromID

**Versions:** all flavors `[RETM]`

```lua
sessionSource = C_DamageMeter.GetCombatSessionSourceFromID(sessionID, type, sourceGUID?, sourceCreatureID?)
```

> Returns the data for a single source (unit) in the player's current combat session with the specified ID.

| Argument | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `type` | [`DamageMeterType`](DamageMeterConstants.md#damagemetertype) |  |
| `sourceGUID` | `WOWGUID?` |  |
| `sourceCreatureID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `sessionSource` | [`DamageMeterCombatSessionSource`](#damagemetercombatsessionsource) |  |

Flags: `SecretWhenInCombat`, `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetCombatSessionSourceFromType

**Versions:** all flavors `[RETM]`

```lua
sessionSource = C_DamageMeter.GetCombatSessionSourceFromType(sessionType, type, sourceGUID?, sourceCreatureID?)
```

> Returns the data for a single source (unit) in the player's current combat session.

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](DamageMeterConstants.md#damagemetersessiontype) |  |
| `type` | [`DamageMeterType`](DamageMeterConstants.md#damagemetertype) |  |
| `sourceGUID` | `WOWGUID?` |  |
| `sourceCreatureID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `sessionSource` | [`DamageMeterCombatSessionSource`](#damagemetercombatsessionsource) |  |

Flags: `SecretWhenInCombat`, `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.GetSessionDurationSeconds

**Versions:** all flavors `[RETM]`

```lua
durationSeconds = C_DamageMeter.GetSessionDurationSeconds(sessionType)
```

> Returns the amount of time a combat session has lasted

| Argument | Type | Notes |
|---|---|---|
| `sessionType` | [`DamageMeterSessionType`](DamageMeterConstants.md#damagemetersessiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `durationSeconds` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DamageMeter.IsDamageMeterAvailable

**Versions:** all flavors `[RETM]`

```lua
isAvailable, failureReason = C_DamageMeter.IsDamageMeterAvailable()
```

> Returns whether the player can enable and use the Damage Meter.

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |

### C_DamageMeter.ResetAllCombatSessions

**Versions:** all flavors `[RETM]`

```lua
C_DamageMeter.ResetAllCombatSessions()
```

> Clears the data for all the player's combat sessions.

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [DAMAGE_METER_COMBAT_SESSION_UPDATED](#damage_meter_combat_session_updated) | ✓ | ✓ | ✓ | ✓ |
| [DAMAGE_METER_CURRENT_SESSION_UPDATED](#damage_meter_current_session_updated) | ✓ | ✓ | ✓ | ✓ |
| [DAMAGE_METER_RESET](#damage_meter_reset) | ✓ | ✓ | ✓ | ✓ |

### DAMAGE_METER_COMBAT_SESSION_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`DamageMeterType`](DamageMeterConstants.md#damagemetertype) |  |
| `sessionID` | `number` |  |

Flags: `UniqueEvent`

### DAMAGE_METER_CURRENT_SESSION_UPDATED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### DAMAGE_METER_RESET

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### DamageMeterAvailableCombatSession

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `sessionID` | `number` |  |
| `name` | `cstring` |  |
| `durationSeconds` | `number?` |  |

> Data for a combat session currently being tracked.
### DamageMeterCombatSession

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `combatSources` | [`DamageMeterCombatSource[]`](#damagemetercombatsource) |  |
| `maxAmount` | `number` | default `0` |
| `totalAmount` | `number` | default `0` |
| `durationSeconds` | `number?` |  |

> Aggregated data for all sources (units) in a damage meter combat session.
### DamageMeterCombatSessionSource

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `combatSpells` | [`DamageMeterCombatSpell[]`](#damagemetercombatspell) |  |
| `maxAmount` | `number` | default `0` |
| `totalAmount` | `number` | default `0` |

> Data for a single source (unit) in a combat session.
### DamageMeterCombatSource

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `sourceGUID` | `WOWGUID?` | ConditionalSecret |
| `sourceCreatureID` | `number?` |  |
| `name` | `cstring` | ConditionalSecret |
| `classFilename` | `cstring` | NeverSecret |
| `specIconID` | `fileID` | NeverSecret |
| `totalAmount` | `number` |  |
| `amountPerSecond` | `number` |  |
| `isLocalPlayer` | `bool` | NeverSecret |
| `deathRecapID` | `number` | NeverSecret |
| `deathTimeSeconds` | `number` |  |
| `classification` | `cstring` | NeverSecret |
| `sourceDisplayType` | [`DamageMeterSourceDisplayType`](DamageMeterConstants.md#damagemetersourcedisplaytype) |  |
| `factionGroup` | `cstring?` |  |

> Aggregated data for a single source (unit) in a damage meter combat session.
**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `sourceGUID` | `WOWGUID?` |  |
| `sourceCreatureID` | `number?` |  |
| `name` | `cstring` |  |
| `classFilename` | `cstring` |  |
| `specIconID` | `fileID` |  |
| `totalAmount` | `number` |  |
| `amountPerSecond` | `number` |  |
| `isLocalPlayer` | `bool` |  |
| `deathRecapID` | `number` |  |
| `deathTimeSeconds` | `number` |  |
| `classification` | `cstring` |  |
| `sourceDisplayType` | [`DamageMeterSourceDisplayType`](DamageMeterConstants.md#damagemetersourcedisplaytype) |  |
| `factionGroup` | `cstring?` |  |

> Aggregated data for a single source (unit) in a damage meter combat session.
### DamageMeterCombatSpell

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `totalAmount` | `number` |  |
| `amountPerSecond` | `number` |  |
| `creatureName` | `cstring` |  |
| `overkillAmount` | `number` |  |
| `isAvoidable` | `bool` |  |
| `isDeadly` | `bool` |  |
| `combatSpellDetails` | [`DamageMeterCombatSpellUnitDetails`](#damagemetercombatspellunitdetails) |  |

> Aggregated data for all spells of the same ID cast by a single source (unit) in a combat session.
### DamageMeterCombatSpellUnitDetails

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitClassFilename` | `cstring` | NeverSecret |
| `classification` | `cstring` | NeverSecret |
| `isPet` | `bool` |  |
| `isMob` | `bool` |  |
| `amount` | `number` |  |
| `specIconID` | `fileID` | NeverSecret |

> Amount for a single target for all casts of the same spellID by a single source (unit) in a combat session.
**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `unitName` | `cstring` |  |
| `unitClassFilename` | `cstring` |  |
| `classification` | `cstring` |  |
| `isPet` | `bool` |  |
| `isMob` | `bool` |  |
| `amount` | `number` |  |
| `specIconID` | `fileID` |  |

> Amount for a single target for all casts of the same spellID by a single source (unit) in a combat session.
