# SimpleMapSceneAPI

- **Present in:** Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleMapSceneAPI
- **Source file(s):** `SimpleMapSceneAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetMaxCharacterSlotCount](#objgetmaxcharacterslotcount) | ✓ | · | · | · |
| [GetModelDrawLayer](#objgetmodeldrawlayer) | ✓ | · | · | · |
| [GetViewInsets](#objgetviewinsets) | ✓ | · | · | · |
| [SetModelDrawLayer](#objsetmodeldrawlayer) | ✓ | · | · | · |
| [SetViewInsets](#objsetviewinsets) | ✓ | · | · | · |

### GetMaxCharacterSlotCount

**Versions:** Retail `[R---]`

```lua
maxCharacterSlotCount = obj:GetMaxCharacterSlotCount()
```

| Return | Type | Notes |
|---|---|---|
| `maxCharacterSlotCount` | `number` |  |

### GetModelDrawLayer

**Versions:** Retail `[R---]`

```lua
layer, sublayer = obj:GetModelDrawLayer()
```

| Return | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### GetViewInsets

**Versions:** Retail `[R---]`

```lua
left, right, top, bottom = obj:GetViewInsets()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

### SetModelDrawLayer

**Versions:** Retail `[R---]`

```lua
obj:SetModelDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetViewInsets

**Versions:** Retail `[R---]`

```lua
obj:SetViewInsets(left, right, top, bottom)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `uiUnit` |  |
| `right` | `uiUnit` |  |
| `top` | `uiUnit` |  |
| `bottom` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
