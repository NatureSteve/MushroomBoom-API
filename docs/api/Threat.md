# Threat

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Threat
- **Source file(s):** `ThreatDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetThreatStatusColor](#getthreatstatuscolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsThreatWarningEnabled](#isthreatwarningenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetThreatStatusColor

**Versions:** all flavors `[FRETM]`

```lua
colorR, colorG, colorB = GetThreatStatusColor(gameErrorIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gameErrorIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsThreatWarningEnabled

**Versions:** all flavors `[FRETM]`

```lua
result = IsThreatWarningEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
