# SimpleCheckboxAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleCheckboxAPI
- **Source file(s):** `SimpleCheckboxAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetChecked](#objgetchecked) | ✓ | ✓ | ✓ | ✓ |
| [GetCheckedTexture](#objgetcheckedtexture) | ✓ | ✓ | ✓ | ✓ |
| [GetDisabledCheckedTexture](#objgetdisabledcheckedtexture) | ✓ | ✓ | ✓ | ✓ |
| [SetChecked](#objsetchecked) | ✓ | ✓ | ✓ | ✓ |
| [SetCheckedTexture](#objsetcheckedtexture) | ✓ | ✓ | ✓ | ✓ |
| [SetDisabledCheckedTexture](#objsetdisabledcheckedtexture) | ✓ | ✓ | ✓ | ✓ |

### GetChecked

**Versions:** all flavors `[RETM]`

```lua
checked = obj:GetChecked()
```

| Return | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

### GetCheckedTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetCheckedTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### GetDisabledCheckedTexture

**Versions:** all flavors `[RETM]`

```lua
texture = obj:GetDisabledCheckedTexture()
```

| Return | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |

### SetChecked

**Versions:** all flavors `[RETM]`

```lua
obj:SetChecked(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCheckedTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetCheckedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetDisabledCheckedTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetDisabledCheckedTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`
