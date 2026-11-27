# C_IncomingSummon

- **Present in:** all flavors
- **Namespace:** `C_IncomingSummon` (functions are called as `C_IncomingSummon.Name(...)`)
- **Blizzard system name(s):** IncomingSummon
- **Source file(s):** `IncomingSummonDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HasIncomingSummon](#c_incomingsummonhasincomingsummon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IncomingSummonStatus](#c_incomingsummonincomingsummonstatus) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_IncomingSummon.HasIncomingSummon

**Versions:** all flavors `[FRETM]`

```lua
summon = C_IncomingSummon.HasIncomingSummon(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `summon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_IncomingSummon.IncomingSummonStatus

**Versions:** all flavors `[FRETM]`

```lua
status = C_IncomingSummon.IncomingSummonStatus(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `status` | [`SummonStatus`](#summonstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### SummonStatus

Lua: `Enum.SummonStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Pending` | 1 |
| `Accepted` | 2 |
| `Declined` | 3 |
