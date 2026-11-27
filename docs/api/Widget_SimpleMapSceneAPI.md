# SimpleMapSceneAPI

- **Present in:** Forever, Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleMapSceneAPI
- **Source file(s):** `SimpleMapSceneAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetMaxCharacterSlotCount](#objgetmaxcharacterslotcount) | ✓ | ✓ | · | · | · |
| [GetModelDrawLayer](#objgetmodeldrawlayer) | ✓ | ✓ | · | · | · |
| [GetViewInsets](#objgetviewinsets) | ✓ | ✓ | · | · | · |
| [SetModelDrawLayer](#objsetmodeldrawlayer) | ✓ | ✓ | · | · | · |
| [SetViewInsets](#objsetviewinsets) | ✓ | ✓ | · | · | · |

### GetMaxCharacterSlotCount

**Versions:** Forever, Retail `[FR---]`

```lua
maxCharacterSlotCount = obj:GetMaxCharacterSlotCount()
```

| Return | Type | Notes |
|---|---|---|
| `maxCharacterSlotCount` | `number` |  |

### GetModelDrawLayer

**Versions:** Forever, Retail `[FR---]`

```lua
layer, sublayer = obj:GetModelDrawLayer()
```

| Return | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |
| `sublayer` | `number` |  |

### GetViewInsets

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetModelDrawLayer(layer)
```

| Argument | Type | Notes |
|---|---|---|
| `layer` | `DrawLayer` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetViewInsets

**Versions:** Forever, Retail `[FR---]`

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
