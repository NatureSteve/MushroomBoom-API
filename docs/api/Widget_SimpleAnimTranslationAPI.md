# SimpleAnimTranslationAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimTranslationAPI
- **Source file(s):** `SimpleAnimTranslationAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetOffset](#objgetoffset) | ✓ | ✓ | ✓ | ✓ |
| [SetOffset](#objsetoffset) | ✓ | ✓ | ✓ | ✓ |

### GetOffset

**Versions:** all flavors `[RETM]`

```lua
offsetX, offsetY = obj:GetOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### SetOffset

**Versions:** all flavors `[RETM]`

```lua
obj:SetOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
