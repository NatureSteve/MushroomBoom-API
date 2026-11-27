# AbbreviateConfigAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** AbbreviateConfigAPI
- **Source file(s):** `AbbreviateConfigAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAbbreviateNumberData](#objgetabbreviatenumberdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAbbreviateNumberData](#objsetabbreviatenumberdata) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetAbbreviateNumberData

**Versions:** all flavors `[FRETM]`

```lua
data = obj:GetAbbreviateNumberData()
```

| Return | Type | Notes |
|---|---|---|
| `data` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

### SetAbbreviateNumberData

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAbbreviateNumberData(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | [`NumberAbbreviationBreakpoint[]`](LocalizationShared.md#numberabbreviationbreakpoint) |  |

Flags: `RequiresRestrictedAbbreviationBreakpoints`, `SecretArguments=NotAllowed`
