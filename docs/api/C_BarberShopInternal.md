# C_BarberShopInternal

- **Present in:** all flavors
- **Namespace:** `C_BarberShopInternal` (functions are called as `C_BarberShopInternal.Name(...)`)
- **Blizzard system name(s):** BarberShop
- **Source file(s):** `BarberShopInternalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SetQAMode](#c_barbershopinternalsetqamode) | ◦ | ◦ | ◦ | ◦ | ◦ |

### C_BarberShopInternal.SetQAMode

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_BarberShopInternal.SetQAMode(qaModeEnabled)
```

| Argument | Type | Notes |
|---|---|---|
| `qaModeEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
