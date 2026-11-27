# C_CovenantCallings

- **Present in:** Retail
- **Namespace:** `C_CovenantCallings` (functions are called as `C_CovenantCallings.Name(...)`)
- **Blizzard system name(s):** CovenantCallings
- **Source file(s):** `CovenantCallingsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreCallingsUnlocked](#c_covenantcallingsarecallingsunlocked) | ✓ | · | · | · |
| [RequestCallings](#c_covenantcallingsrequestcallings) | ✓ | · | · | · |

### C_CovenantCallings.AreCallingsUnlocked

**Versions:** Retail `[R---]`

```lua
unlocked = C_CovenantCallings.AreCallingsUnlocked()
```

| Return | Type | Notes |
|---|---|---|
| `unlocked` | `bool` |  |

### C_CovenantCallings.RequestCallings

**Versions:** Retail `[R---]`

```lua
C_CovenantCallings.RequestCallings()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [COVENANT_CALLINGS_UPDATED](#covenant_callings_updated) | ✓ | · | · | · |

### COVENANT_CALLINGS_UPDATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `callings` | [`BountyInfo[]`](BountyShared.md#bountyinfo) |  |

Flags: `SynchronousEvent`
