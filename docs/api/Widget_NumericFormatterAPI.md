# NumericFormatterAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** NumericFormatterAPI
- **Source file(s):** `NumericFormatterAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FormatNumber](#objformatnumber) | ✓ | ✓ | ✓ | ✓ | ✓ |

### FormatNumber

**Versions:** all flavors `[FRETM]`

```lua
formatted = obj:FormatNumber(number)
```

| Argument | Type | Notes |
|---|---|---|
| `number` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `formatted` | `string` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`
