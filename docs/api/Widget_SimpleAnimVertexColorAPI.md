# SimpleAnimVertexColorAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimVertexColorAPI
- **Source file(s):** `SimpleAnimVertexColorAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetEndColor](#objgetendcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStartColor](#objgetstartcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetEndColor](#objsetendcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStartColor](#objsetstartcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetEndColor

**Versions:** all flavors `[FRETM]`

```lua
color = obj:GetEndColor()
```

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

### GetStartColor

**Versions:** all flavors `[FRETM]`

```lua
color = obj:GetStartColor()
```

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

### SetEndColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetEndColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### SetStartColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStartColor(color)
```

| Argument | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenTainted`
