# C_NameUtil

- **Present in:** Forever, Retail
- **Namespace:** `C_NameUtil` (functions are called as `C_NameUtil.Name(...)`)
- **Blizzard system name(s):** NameUtil
- **Source file(s):** `NameUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ReplaceSurnameSeparatorWithLinkSeparator](#c_nameutilreplacesurnameseparatorwithlinkseparator) | ✓ | ✓ | · | · | · |

### C_NameUtil.ReplaceSurnameSeparatorWithLinkSeparator

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_NameUtil.ReplaceSurnameSeparatorWithLinkSeparator(fullName)
```

> Replaces the character surname separator with a link separator in a full name string.

| Argument | Type | Notes |
|---|---|---|
| `fullName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
