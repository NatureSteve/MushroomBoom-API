# C_AutoLoot

- **Present in:** Forever, Retail
- **Namespace:** `C_AutoLoot` (functions are called as `C_AutoLoot.Name(...)`)
- **Blizzard system name(s):** AutoLoot
- **Source file(s):** `AutoLootDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SetUseAutoLootToggle](#c_autolootsetuseautoloottoggle) | ✓ | ✓ | · | · | · |

### C_AutoLoot.SetUseAutoLootToggle

**Versions:** Forever, Retail `[FR---]`

```lua
C_AutoLoot.SetUseAutoLootToggle(useAutoLootToggle)
```

| Argument | Type | Notes |
|---|---|---|
| `useAutoLootToggle` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
