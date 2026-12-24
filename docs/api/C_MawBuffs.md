# C_MawBuffs

- **Present in:** Retail
- **Namespace:** `C_MawBuffs` (functions are called as `C_MawBuffs.Name(...)`)
- **Blizzard system name(s):** MawBuffs
- **Source file(s):** `MawBuffsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetMawBuff](#c_mawbuffsgetmawbuff) | · | ✓ | · | · | · |
| [HasAnyMawBuffs](#c_mawbuffshasanymawbuffs) | · | ✓ | · | · | · |

### C_MawBuffs.GetMawBuff

**Versions:** Retail `[-R---]`

```lua
aura = C_MawBuffs.GetMawBuff(index)
```

> Returns the player's MAW buff at the given index, or nil if there is none.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `aura` | `AuraData?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MawBuffs.HasAnyMawBuffs

**Versions:** Retail `[-R---]`

```lua
hasAny = C_MawBuffs.HasAnyMawBuffs()
```

> Returns whether the player currently has any MAW buffs.

| Return | Type | Notes |
|---|---|---|
| `hasAny` | `bool` |  |
