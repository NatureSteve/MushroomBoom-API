# FrameAPIFogOfWarFrame

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIFogOfWarFrame
- **Source file(s):** `FrameAPIFogOfWarFrameDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetFogOfWarBackgroundAtlas](#objgetfogofwarbackgroundatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogOfWarBackgroundTexture](#objgetfogofwarbackgroundtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogOfWarMaskAtlas](#objgetfogofwarmaskatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFogOfWarMaskTexture](#objgetfogofwarmasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaskScalar](#objgetmaskscalar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUiMapID](#objgetuimapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogOfWarBackgroundAtlas](#objsetfogofwarbackgroundatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogOfWarBackgroundTexture](#objsetfogofwarbackgroundtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogOfWarMaskAtlas](#objsetfogofwarmaskatlas) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFogOfWarMaskTexture](#objsetfogofwarmasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMaskScalar](#objsetmaskscalar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUiMapID](#objsetuimapid) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetFogOfWarBackgroundAtlas

**Versions:** all flavors `[FRETM]`

```lua
atlas = obj:GetFogOfWarBackgroundAtlas()
```

| Return | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### GetFogOfWarBackgroundTexture

**Versions:** all flavors `[FRETM]`

```lua
asset = obj:GetFogOfWarBackgroundTexture()
```

| Return | Type | Notes |
|---|---|---|
| `asset` | `FileAsset?` |  |

### GetFogOfWarMaskAtlas

**Versions:** all flavors `[FRETM]`

```lua
atlas = obj:GetFogOfWarMaskAtlas()
```

| Return | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### GetFogOfWarMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
asset = obj:GetFogOfWarMaskTexture()
```

| Return | Type | Notes |
|---|---|---|
| `asset` | `FileAsset?` |  |

### GetMaskScalar

**Versions:** all flavors `[FRETM]`

```lua
scalar = obj:GetMaskScalar()
```

| Return | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

### GetUiMapID

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = obj:GetUiMapID()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### SetFogOfWarBackgroundAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogOfWarBackgroundAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogOfWarBackgroundTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogOfWarBackgroundTexture(asset, horizontalTile, verticalTile)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |
| `horizontalTile` | `bool` |  |
| `verticalTile` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogOfWarMaskAtlas

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogOfWarMaskAtlas(atlas)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFogOfWarMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetFogOfWarMaskTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `FileAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMaskScalar

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaskScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUiMapID

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
