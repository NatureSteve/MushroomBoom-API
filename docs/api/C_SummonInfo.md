# C_SummonInfo

- **Present in:** all flavors
- **Namespace:** `C_SummonInfo` (functions are called as `C_SummonInfo.Name(...)`)
- **Blizzard system name(s):** SummonInfo
- **Source file(s):** `SummonInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelSummon](#c_summoninfocancelsummon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmSummon](#c_summoninfoconfirmsummon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSummonConfirmAreaName](#c_summoninfogetsummonconfirmareaname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSummonConfirmSummoner](#c_summoninfogetsummonconfirmsummoner) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSummonConfirmTimeLeft](#c_summoninfogetsummonconfirmtimeleft) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSummonReason](#c_summoninfogetsummonreason) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSummonSkippingStartExperience](#c_summoninfoissummonskippingstartexperience) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_SummonInfo.CancelSummon

**Versions:** all flavors `[FRETM]`

```lua
C_SummonInfo.CancelSummon()
```

### C_SummonInfo.ConfirmSummon

**Versions:** all flavors `[FRETM]`

```lua
C_SummonInfo.ConfirmSummon()
```

### C_SummonInfo.GetSummonConfirmAreaName

**Versions:** all flavors `[FRETM]`

```lua
areaName = C_SummonInfo.GetSummonConfirmAreaName()
```

| Return | Type | Notes |
|---|---|---|
| `areaName` | `string` |  |

### C_SummonInfo.GetSummonConfirmSummoner

**Versions:** all flavors `[FRETM]`

```lua
summoner = C_SummonInfo.GetSummonConfirmSummoner()
```

| Return | Type | Notes |
|---|---|---|
| `summoner` | `string?` |  |

### C_SummonInfo.GetSummonConfirmTimeLeft

**Versions:** all flavors `[FRETM]`

```lua
timeLeft = C_SummonInfo.GetSummonConfirmTimeLeft()
```

| Return | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |

### C_SummonInfo.GetSummonReason

**Versions:** all flavors `[FRETM]`

```lua
summonReason = C_SummonInfo.GetSummonReason()
```

| Return | Type | Notes |
|---|---|---|
| `summonReason` | `number` |  |

### C_SummonInfo.IsSummonSkippingStartExperience

**Versions:** all flavors `[FRETM]`

```lua
isSummonSkippingStartExperience = C_SummonInfo.IsSummonSkippingStartExperience()
```

| Return | Type | Notes |
|---|---|---|
| `isSummonSkippingStartExperience` | `bool` |  |
