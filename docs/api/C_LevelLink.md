# C_LevelLink

- **Present in:** Forever, Retail
- **Namespace:** `C_LevelLink` (functions are called as `C_LevelLink.Name(...)`)
- **Blizzard system name(s):** LevelLink
- **Source file(s):** `LevelLinkDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsActionLocked](#c_levellinkisactionlocked) | ✓ | ✓ | · | · | · |
| [IsSpellLocked](#c_levellinkisspelllocked) | ✓ | ✓ | · | · | · |

### C_LevelLink.IsActionLocked

**Versions:** Forever, Retail `[FR---]`

```lua
isLocked = C_LevelLink.IsActionLocked(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LevelLink.IsSpellLocked

**Versions:** Forever, Retail `[FR---]`

```lua
isLocked = C_LevelLink.IsSpellLocked(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
