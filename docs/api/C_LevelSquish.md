# C_LevelSquish

- **Present in:** Forever, Retail
- **Namespace:** `C_LevelSquish` (functions are called as `C_LevelSquish.Name(...)`)
- **Blizzard system name(s):** LevelSquish
- **Source file(s):** `LevelSquishDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ConvertFollowerLevel](#c_levelsquishconvertfollowerlevel) | ✓ | ✓ | · | · | · |
| [ConvertPlayerLevel](#c_levelsquishconvertplayerlevel) | ✓ | ✓ | · | · | · |

### C_LevelSquish.ConvertFollowerLevel

**Versions:** Forever, Retail `[FR---]`

```lua
squishedLevel = C_LevelSquish.ConvertFollowerLevel(level, maxFollowerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `maxFollowerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `squishedLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LevelSquish.ConvertPlayerLevel

**Versions:** Forever, Retail `[FR---]`

```lua
squishedLevel = C_LevelSquish.ConvertPlayerLevel(level)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `squishedLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
