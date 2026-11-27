# ExpansionInfo

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ExpansionInfo
- **Source file(s):** `ExpansionInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClassicExpansionAtLeast](#classicexpansionatleast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClassicExpansionAtMost](#classicexpansionatmost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClassicExpansionLevel](#getclassicexpansionlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ClassicExpansionAtLeast

**Versions:** all flavors `[FRETM]`

```lua
isAtLeast = ClassicExpansionAtLeast(expansionLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAtLeast` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ClassicExpansionAtMost

**Versions:** all flavors `[FRETM]`

```lua
isAtMost = ClassicExpansionAtMost(expansionLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAtMost` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetClassicExpansionLevel

**Versions:** all flavors `[FRETM]`

```lua
expansionLevel = GetClassicExpansionLevel()
```

| Return | Type | Notes |
|---|---|---|
| `expansionLevel` | `number` |  |
