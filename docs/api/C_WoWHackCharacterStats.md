# C_WoWHackCharacterStats

- **Present in:** Retail
- **Namespace:** `C_WoWHackCharacterStats` (functions are called as `C_WoWHackCharacterStats.Name(...)`)
- **Blizzard system name(s):** WoWHackCharacterStats
- **Source file(s):** `WoWHackCharacterStatsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddPendingStatPointsFromConfig](#c_wowhackcharacterstatsaddpendingstatpointsfromconfig) | · | ✓ | · | · | · |
| [ClearPendingStatPoints](#c_wowhackcharacterstatsclearpendingstatpoints) | · | ✓ | · | · | · |
| [GetStatPointsBySpellID](#c_wowhackcharacterstatsgetstatpointsbyspellid) | · | ✓ | · | · | · |
| [GetStatPointsChangeBySpellID](#c_wowhackcharacterstatsgetstatpointschangebyspellid) | · | ✓ | · | · | · |

### C_WoWHackCharacterStats.AddPendingStatPointsFromConfig

**Versions:** Retail `[-R---]`

```lua
C_WoWHackCharacterStats.AddPendingStatPointsFromConfig(configID)
```

> Call right after C_Traits.CommitConfig succeeds. Predicts stat point increases from the config's staged purchases until the server updates the stat auras.

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WoWHackCharacterStats.ClearPendingStatPoints

**Versions:** Retail `[-R---]`

```lua
C_WoWHackCharacterStats.ClearPendingStatPoints()
```

> Discards predicted stat point increases, e.g. when a trait commit fails.

### C_WoWHackCharacterStats.GetStatPointsBySpellID

**Versions:** Retail `[-R---]`

```lua
estimatedPoints = C_WoWHackCharacterStats.GetStatPointsBySpellID(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `estimatedPoints` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WoWHackCharacterStats.GetStatPointsChangeBySpellID

**Versions:** Retail `[-R---]`

```lua
estimatedPointsChange = C_WoWHackCharacterStats.GetStatPointsChangeBySpellID(statSpellID, increaseSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `statSpellID` | `number` |  |
| `increaseSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `estimatedPointsChange` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [WOW_HACK_STAT_POINTS_CHANGED](#wow_hack_stat_points_changed) | · | ✓ | · | · | · |

### WOW_HACK_STAT_POINTS_CHANGED

**Versions:** Retail `[-R---]`

No payload.

> Fires when the points on a WoWHack stat aura change. These auras are hidden from UNIT_AURA.
Flags: `UniqueEvent`
