# SimpleControlPointAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleControlPointAPI
- **Source file(s):** `SimpleControlPointAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetOffset](#objgetoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOrder](#objgetorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOffset](#objsetoffset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOrder](#objsetorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetParent](#objsetparent) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetOffset

**Versions:** all flavors `[FRETM]`

```lua
offsetX, offsetY = obj:GetOffset()
```

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

### GetOrder

**Versions:** all flavors `[FRETM]`

```lua
order = obj:GetOrder()
```

| Return | Type | Notes |
|---|---|---|
| `order` | `number` |  |

### SetOffset

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOffset(offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetOrder

**Versions:** all flavors `[FRETM]`

```lua
obj:SetOrder(order)
```

| Argument | Type | Notes |
|---|---|---|
| `order` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetParent

**Versions:** all flavors `[FRETM]`

```lua
obj:SetParent(parent, order?)
```

| Argument | Type | Notes |
|---|---|---|
| `parent` | `SimplePathAnim` |  |
| `order` | `number?` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`
