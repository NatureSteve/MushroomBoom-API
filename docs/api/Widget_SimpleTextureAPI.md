# SimpleTextureAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleTextureAPI
- **Source file(s):** `SimpleTextureAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddMaskTexture](#objaddmasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaskTexture](#objgetmasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumMaskTextures](#objgetnummasktextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveMaskTexture](#objremovemasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:AddMaskTexture(mask)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
mask = obj:GetMaskTexture(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### GetNumMaskTextures

**Versions:** all flavors `[FRETM]`

```lua
count = obj:GetNumMaskTextures()
```

| Return | Type | Notes |
|---|---|---|
| `count` | `size` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Hierarchy']`

### RemoveMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:RemoveMaskTexture(mask)
```

| Argument | Type | Notes |
|---|---|---|
| `mask` | `SimpleMaskTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
