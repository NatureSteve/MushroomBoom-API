# SimpleAnimTextureCoordTranslationAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimTextureCoordTranslationAPI
- **Source file(s):** `SimpleAnimTextureCoordTranslationAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetOffset](#objgetoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOffset](#objsetoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetOffset

**Versions:** all flavors `[FRETM]`

```lua
offsetU, offsetV = obj:GetOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetU` | `number` |  |
| `offsetV` | `number` |  |

### SetOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOffset(offsetU, offsetV)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetU` | `number` |  |
| `offsetV` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
