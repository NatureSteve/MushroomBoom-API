# SimpleAnimRadialProgressAPI

- **Present in:** Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimRadialProgressAPI
- **Source file(s):** `SimpleAnimRadialProgressAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetFromPercent](#objgetfrompercent) | ✓ | · | · | · |
| [GetToPercent](#objgettopercent) | ✓ | · | · | · |
| [SetFromPercent](#objsetfrompercent) | ✓ | · | · | · |
| [SetToPercent](#objsettopercent) | ✓ | · | · | · |

### GetFromPercent

**Versions:** Retail `[R---]`

```lua
percent = obj:GetFromPercent()
```

| Return | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

### GetToPercent

**Versions:** Retail `[R---]`

```lua
percent = obj:GetToPercent()
```

| Return | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

### SetFromPercent

**Versions:** Retail `[R---]`

```lua
obj:SetFromPercent(percent)
```

| Argument | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetToPercent

**Versions:** Retail `[R---]`

```lua
obj:SetToPercent(percent)
```

| Argument | Type | Notes |
|---|---|---|
| `percent` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
