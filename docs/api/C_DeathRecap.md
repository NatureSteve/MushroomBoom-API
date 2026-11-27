# C_DeathRecap

- **Present in:** all flavors
- **Namespace:** `C_DeathRecap` (functions are called as `C_DeathRecap.Name(...)`)
- **Blizzard system name(s):** DeathRecap
- **Source file(s):** `DeathRecapDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetRecapEvents](#c_deathrecapgetrecapevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecapLink](#c_deathrecapgetrecaplink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecapMaxHealth](#c_deathrecapgetrecapmaxhealth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasRecapEvents](#c_deathrecaphasrecapevents) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_DeathRecap.GetRecapEvents

**Versions:** all flavors `[FRETM]`

```lua
events = C_DeathRecap.GetRecapEvents(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `events` | [`DeathRecapEventInfo[]`](#deathrecapeventinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.GetRecapLink

**Versions:** all flavors `[FRETM]`

```lua
link = C_DeathRecap.GetRecapLink(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.GetRecapMaxHealth

**Versions:** all flavors `[FRETM]`

```lua
maxHealth = C_DeathRecap.GetRecapMaxHealth(recapID?)
```

> Returns the max health for the unit that died in the provided death recap.

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `maxHealth` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DeathRecap.HasRecapEvents

**Versions:** all flavors `[FRETM]`

```lua
hasEvents = C_DeathRecap.HasRecapEvents(recapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasEvents` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### DeathRecapEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`
