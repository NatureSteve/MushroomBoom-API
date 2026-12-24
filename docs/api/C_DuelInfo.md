# C_DuelInfo

- **Present in:** all flavors
- **Namespace:** `C_DuelInfo` (functions are called as `C_DuelInfo.Name(...)`)
- **Blizzard system name(s):** DuelInfo
- **Source file(s):** `DuelInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetDuelerInfo](#c_duelinfogetduelerinfo) | · | ✓ | · | · | · |

### C_DuelInfo.GetDuelerInfo

**Versions:** Retail `[-R---]`

```lua
duelerGuid, realLevel = C_DuelInfo.GetDuelerInfo()
```

| Return | Type | Notes |
|---|---|---|
| `duelerGuid` | `WOWGUID` |  |
| `realLevel` | `number` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DUEL_FINISHED](#duel_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DUEL_INBOUNDS](#duel_inbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DUEL_OUTOFBOUNDS](#duel_outofbounds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DUEL_REQUESTED](#duel_requested) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DUEL_TO_THE_DEATH_REQUESTED](#duel_to_the_death_requested) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DUEL_FINISHED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DUEL_INBOUNDS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DUEL_OUTOFBOUNDS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DUEL_REQUESTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent`

### DUEL_TO_THE_DEATH_REQUESTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent`
