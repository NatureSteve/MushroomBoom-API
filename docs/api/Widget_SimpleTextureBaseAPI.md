# SimpleTextureBaseAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleTextureBaseAPI
- **Source file(s):** `SimpleTextureBaseAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearRadialProgressBar](#objclearradialprogressbar) | ✓ | · | · | · |
| [ClearSVG](#objclearsvg) | ✓ | · | · | · |
| [ClearTextureSlice](#objcleartextureslice) | ✓ | ✓ | ✓ | ✓ |
| [ClearVertexOffsets](#objclearvertexoffsets) | ✓ | ✓ | ✓ | ✓ |
| [GetAtlas](#objgetatlas) | ✓ | ✓ | ✓ | ✓ |
| [GetBlendMode](#objgetblendmode) | ✓ | ✓ | ✓ | ✓ |
| [GetDesaturation](#objgetdesaturation) | ✓ | ✓ | ✓ | ✓ |
| [GetHorizTile](#objgethoriztile) | ✓ | ✓ | ✓ | ✓ |
| [GetRadialProgressBarEndOffset](#objgetradialprogressbarendoffset) | ✓ | · | · | · |
| [GetRadialProgressBarFeather](#objgetradialprogressbarfeather) | ✓ | · | · | · |
| [GetRadialProgressBarPercent](#objgetradialprogressbarpercent) | ✓ | · | · | · |
| [GetRadialProgressBarReverse](#objgetradialprogressbarreverse) | ✓ | · | · | · |
| [GetRadialProgressBarStartOffset](#objgetradialprogressbarstartoffset) | ✓ | · | · | · |
| [GetRotation](#objgetrotation) | ✓ | ✓ | ✓ | ✓ |
| [GetTexCoord](#objgettexcoord) | ✓ | ✓ | ✓ | ✓ |
| [GetTexelSnappingBias](#objgettexelsnappingbias) | ✓ | ✓ | ✓ | ✓ |
| [GetTexture](#objgettexture) | ✓ | ✓ | ✓ | ✓ |
| [GetTextureFileID](#objgettexturefileid) | ✓ | ✓ | ✓ | ✓ |
| [GetTextureFilePath](#objgettexturefilepath) | ✓ | ✓ | ✓ | ✓ |
| [GetTextureSliceMargins](#objgettextureslicemargins) | ✓ | ✓ | ✓ | ✓ |
| [GetTextureSliceMode](#objgettextureslicemode) | ✓ | ✓ | ✓ | ✓ |
| [GetVertTile](#objgetverttile) | ✓ | ✓ | ✓ | ✓ |
| [GetVertexOffset](#objgetvertexoffset) | ✓ | ✓ | ✓ | ✓ |
| [IsBlockingLoadRequested](#objisblockingloadrequested) | ✓ | ✓ | ✓ | ✓ |
| [IsDesaturated](#objisdesaturated) | ✓ | ✓ | ✓ | ✓ |
| [IsSnappingToPixelGrid](#objissnappingtopixelgrid) | ✓ | ✓ | ✓ | ✓ |
| [ResetTexCoord](#objresettexcoord) | ✓ | ✓ | ✓ | ✓ |
| [SetAtlas](#objsetatlas) | ✓ | ✓ | ✓ | ✓ |
| [SetBlendMode](#objsetblendmode) | ✓ | ✓ | ✓ | ✓ |
| [SetBlockingLoadsRequested](#objsetblockingloadsrequested) | ✓ | ✓ | ✓ | ✓ |
| [SetColorTexture](#objsetcolortexture) | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturated](#objsetdesaturated) | ✓ | ✓ | ✓ | ✓ |
| [SetDesaturation](#objsetdesaturation) | ✓ | ✓ | ✓ | ✓ |
| [SetGradient](#objsetgradient) | ✓ | ✓ | ✓ | ✓ |
| [SetHorizTile](#objsethoriztile) | ✓ | ✓ | ✓ | ✓ |
| [SetMask](#objsetmask) | ✓ | ✓ | ✓ | ✓ |
| [SetRadialProgressBarEndOffset](#objsetradialprogressbarendoffset) | ✓ | · | · | · |
| [SetRadialProgressBarFeather](#objsetradialprogressbarfeather) | ✓ | · | · | · |
| [SetRadialProgressBarPercent](#objsetradialprogressbarpercent) | ✓ | · | · | · |
| [SetRadialProgressBarReverse](#objsetradialprogressbarreverse) | ✓ | · | · | · |
| [SetRadialProgressBarStartOffset](#objsetradialprogressbarstartoffset) | ✓ | · | · | · |
| [SetRotation](#objsetrotation) | ✓ | ✓ | ✓ | ✓ |
| [SetSVG](#objsetsvg) | ✓ | · | · | · |
| [SetSnapToPixelGrid](#objsetsnaptopixelgrid) | ✓ | ✓ | ✓ | ✓ |
| [SetSpriteSheetCell](#objsetspritesheetcell) | ✓ | ✓ | ✓ | ✓ |
| [SetTexCoord](#objsettexcoord) | ✓ | ✓ | ✓ | ✓ |
| [SetTexelSnappingBias](#objsettexelsnappingbias) | ✓ | ✓ | ✓ | ✓ |
| [SetTexture](#objsettexture) | ✓ | ✓ | ✓ | ✓ |
| [SetTextureSliceMargins](#objsettextureslicemargins) | ✓ | ✓ | ✓ | ✓ |
| [SetTextureSliceMode](#objsettextureslicemode) | ✓ | ✓ | ✓ | ✓ |
| [SetVertTile](#objsetverttile) | ✓ | ✓ | ✓ | ✓ |
| [SetVertexOffset](#objsetvertexoffset) | ✓ | ✓ | ✓ | ✓ |

### ClearRadialProgressBar

**Versions:** Retail `[R---]`

```lua
obj:ClearRadialProgressBar()
```

> Disable radial progress bar rendering and restore standard texture display.

### ClearSVG

**Versions:** Retail `[R---]`

```lua
obj:ClearSVG()
```

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.SetTexture'}]`

### ClearTextureSlice

**Versions:** all flavors `[RETM]`

```lua
obj:ClearTextureSlice()
```

> Disable shader based nineslice texture rendering. Since SetAtlas will automatically load slice data for the atlas from the DB, can be useful if you want to disable nineslice after setting an atlas.

### ClearVertexOffsets

**Versions:** all flavors `[RETM]`

```lua
obj:ClearVertexOffsets()
```

### GetAtlas

**Versions:** all flavors `[RETM]`

```lua
atlas = obj:GetAtlas()
```

| Return | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |

### GetBlendMode

**Versions:** all flavors `[RETM]`

```lua
blendMode = obj:GetBlendMode()
```

| Return | Type | Notes |
|---|---|---|
| `blendMode` | `BlendMode` |  |

### GetDesaturation

**Versions:** all flavors `[RETM]`

```lua
desaturation = obj:GetDesaturation()
```

| Return | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Desaturation']`

### GetHorizTile

**Versions:** all flavors `[RETM]`

```lua
tiling = obj:GetHorizTile()
```

| Return | Type | Notes |
|---|---|---|
| `tiling` | `bool` |  |

### GetRadialProgressBarEndOffset

**Versions:** Retail `[R---]`

```lua
offset = obj:GetRadialProgressBarEndOffset()
```

> Returns the end angle offset of the radial progress bar as a normalized value (0 to 1).

| Return | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

### GetRadialProgressBarFeather

**Versions:** Retail `[R---]`

```lua
feather = obj:GetRadialProgressBarFeather()
```

> Returns the feather/blur amount applied to the radial progress bar edge.

| Return | Type | Notes |
|---|---|---|
| `feather` | `normalizedValue` |  |

### GetRadialProgressBarPercent

**Versions:** Retail `[R---]`

```lua
percent = obj:GetRadialProgressBarPercent()
```

> Returns the fill percentage of the radial progress bar (0 to 1).

| Return | Type | Notes |
|---|---|---|
| `percent` | `normalizedValue` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.RadialProgress']`

### GetRadialProgressBarReverse

**Versions:** Retail `[R---]`

```lua
reverse = obj:GetRadialProgressBarReverse()
```

> Returns whether the radial progress bar fills in reverse (counterclockwise) direction.

| Return | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

### GetRadialProgressBarStartOffset

**Versions:** Retail `[R---]`

```lua
offset = obj:GetRadialProgressBarStartOffset()
```

> Returns the start angle offset of the radial progress bar as a normalized value (0 to 1).

| Return | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

### GetRotation

**Versions:** all flavors `[RETM]`

```lua
radians, normalizedRotationPoint = obj:GetRotation()
```

| Return | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `normalizedRotationPoint` | `vector2 (Vector2DMixin)` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.Rotation']`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryRotation'}]`

### GetTexCoord

**Versions:** all flavors `[RETM]`

```lua
ulX, ulY, llX, llY, urX, urY, lrX, lrY = obj:GetTexCoord()
```

| Return | Type | Notes |
|---|---|---|
| `ulX` | `number` |  |
| `ulY` | `number` |  |
| `llX` | `number` |  |
| `llY` | `number` |  |
| `urX` | `number` |  |
| `urY` | `number` |  |
| `lrX` | `number` |  |
| `lrY` | `number` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.TexCoords']`

### GetTexelSnappingBias

**Versions:** all flavors `[RETM]`

```lua
bias = obj:GetTexelSnappingBias()
```

| Return | Type | Notes |
|---|---|---|
| `bias` | `normalizedValue` |  |

### GetTexture

**Versions:** all flavors `[RETM]`

```lua
textureFile = obj:GetTexture()
```

| Return | Type | Notes |
|---|---|---|
| `textureFile` | `cstring?` |  |

### GetTextureFileID

**Versions:** all flavors `[RETM]`

```lua
textureFile = obj:GetTextureFileID()
```

| Return | Type | Notes |
|---|---|---|
| `textureFile` | `fileID` |  |

### GetTextureFilePath

**Versions:** all flavors `[RETM]`

```lua
textureFile = obj:GetTextureFilePath()
```

| Return | Type | Notes |
|---|---|---|
| `textureFile` | `cstring?` |  |

### GetTextureSliceMargins

**Versions:** all flavors `[RETM]`

```lua
left, top, right, bottom = obj:GetTextureSliceMargins()
```

| Return | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `top` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |

Flags: `MayReturnNothing`

### GetTextureSliceMode

**Versions:** all flavors `[RETM]`

```lua
sliceMode = obj:GetTextureSliceMode()
```

| Return | Type | Notes |
|---|---|---|
| `sliceMode` | [`UITextureSliceMode`](UITextureConstants.md#uitextureslicemode) |  |

Flags: `MayReturnNothing`

### GetVertTile

**Versions:** all flavors `[RETM]`

```lua
tiling = obj:GetVertTile()
```

| Return | Type | Notes |
|---|---|---|
| `tiling` | `bool` |  |

### GetVertexOffset

**Versions:** all flavors `[RETM]`

```lua
offsetX, offsetY = obj:GetVertexOffset(vertexIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `vertexIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### IsBlockingLoadRequested

**Versions:** all flavors `[RETM]`

```lua
blocking = obj:IsBlockingLoadRequested()
```

| Return | Type | Notes |
|---|---|---|
| `blocking` | `bool` |  |

### IsDesaturated

**Versions:** all flavors `[RETM]`

```lua
desaturated = obj:IsDesaturated()
```

| Return | Type | Notes |
|---|---|---|
| `desaturated` | `bool` |  |

Flags: `RequiresScriptObjectDesaturationAccess`, `SecretReturnsForAspect=['Enum.SecretAspect.Desaturation']`

### IsSnappingToPixelGrid

**Versions:** all flavors `[RETM]`

```lua
snap = obj:IsSnappingToPixelGrid()
```

| Return | Type | Notes |
|---|---|---|
| `snap` | `bool` |  |

### ResetTexCoord

**Versions:** all flavors `[RETM]`

```lua
obj:ResetTexCoord()
```

### SetAtlas

**Versions:** all flavors `[RETM]`

```lua
obj:SetAtlas(atlas, useAtlasSize, filterMode?, resetTexCoords?, wrapModeHorizontal?, wrapModeVertical?)
```

| Argument | Type | Notes |
|---|---|---|
| `atlas` | `textureAtlas` |  |
| `useAtlasSize` | `bool` | default `False`; NeverSecret |
| `filterMode` | `FilterMode?` | NeverSecret |
| `resetTexCoords` | `bool?` | NeverSecret |
| `wrapModeHorizontal` | `cstring?` | NeverSecret |
| `wrapModeVertical` | `cstring?` | NeverSecret |

Flags: `SecretArguments=AllowedWhenTainted`

### SetBlendMode

**Versions:** all flavors `[RETM]`

```lua
obj:SetBlendMode(blendMode)
```

| Argument | Type | Notes |
|---|---|---|
| `blendMode` | `BlendMode` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBlockingLoadsRequested

**Versions:** all flavors `[RETM]`

```lua
obj:SetBlockingLoadsRequested(blocking)
```

| Argument | Type | Notes |
|---|---|---|
| `blocking` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetColorTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetColorTexture(colorR, colorG, colorB, a?)
```

| Argument | Type | Notes |
|---|---|---|
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `a` | `SingleColorValue?` |  |

Flags: `SecretArguments=AllowedWhenTainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.SetTexture'}]`

### SetDesaturated

**Versions:** all flavors `[RETM]`

```lua
obj:SetDesaturated(desaturated)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturated` | `bool` | default `False` |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Desaturation']`, `SecretArguments=AllowedWhenTainted`

### SetDesaturation

**Versions:** all flavors `[RETM]`

```lua
obj:SetDesaturation(desaturation)
```

| Argument | Type | Notes |
|---|---|---|
| `desaturation` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Desaturation']`, `SecretArguments=AllowedWhenTainted`

### SetGradient

**Versions:** all flavors `[RETM]`

```lua
obj:SetGradient(orientation, minColor, maxColor)
```

| Argument | Type | Notes |
|---|---|---|
| `orientation` | `Orientation` |  |
| `minColor` | `colorRGBA (ColorMixin)` |  |
| `maxColor` | `colorRGBA (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetHorizTile

**Versions:** all flavors `[RETM]`

```lua
obj:SetHorizTile(tiling)
```

| Argument | Type | Notes |
|---|---|---|
| `tiling` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetMask

**Versions:** all flavors `[RETM]`

```lua
obj:SetMask(file)
```

| Argument | Type | Notes |
|---|---|---|
| `file` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRadialProgressBarEndOffset

**Versions:** Retail `[R---]`

```lua
obj:SetRadialProgressBarEndOffset(offset)
```

> Sets the end angle offset of the radial progress bar as a normalized value (0 to 1).

| Argument | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRadialProgressBarFeather

**Versions:** Retail `[R---]`

```lua
obj:SetRadialProgressBarFeather(feather)
```

> Sets the feather/blur amount applied to the radial progress bar edge (higher = more gradual falloff).

| Argument | Type | Notes |
|---|---|---|
| `feather` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRadialProgressBarPercent

**Versions:** Retail `[R---]`

```lua
obj:SetRadialProgressBarPercent(percent)
```

> Sets the fill percentage of the radial progress bar (0 to 1).

| Argument | Type | Notes |
|---|---|---|
| `percent` | `normalizedValue` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.RadialProgress']`, `SecretArguments=AllowedWhenTainted`

### SetRadialProgressBarReverse

**Versions:** Retail `[R---]`

```lua
obj:SetRadialProgressBarReverse(reverse)
```

> Sets whether the radial progress bar fills in reverse (counterclockwise) direction.

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRadialProgressBarStartOffset

**Versions:** Retail `[R---]`

```lua
obj:SetRadialProgressBarStartOffset(offset)
```

> Sets the start angle offset of the radial progress bar as a normalized value (0 to 1), where 0 is at the bottom.

| Argument | Type | Notes |
|---|---|---|
| `offset` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetRotation

**Versions:** all flavors `[RETM]`

```lua
obj:SetRotation(radians, normalizedRotationPoint?)
```

| Argument | Type | Notes |
|---|---|---|
| `radians` | `number` |  |
| `normalizedRotationPoint` | `vector2 (Vector2DMixin)?` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.Rotation']`, `SecretArguments=AllowedWhenTainted`

### SetSVG

**Versions:** Retail `[R---]`

```lua
success = obj:SetSVG(svgAsset)
```

| Argument | Type | Notes |
|---|---|---|
| `svgAsset` | `FileAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.SetTexture'}]`

### SetSnapToPixelGrid

**Versions:** all flavors `[RETM]`

```lua
obj:SetSnapToPixelGrid(snap)
```

| Argument | Type | Notes |
|---|---|---|
| `snap` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSpriteSheetCell

**Versions:** all flavors `[RETM]`

```lua
obj:SetSpriteSheetCell(cell, numRows, numColumns, cellWidth?, cellHeight?)
```

| Argument | Type | Notes |
|---|---|---|
| `cell` | `luaIndex` | ConditionalSecret |
| `numRows` | `number` | NeverSecret |
| `numColumns` | `number` | NeverSecret |
| `cellWidth` | `number?` | NeverSecret |
| `cellHeight` | `number?` | NeverSecret |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.TexCoords']`, `SecretArguments=AllowedWhenTainted`

### SetTexCoord

**Versions:** all flavors `[RETM]`

```lua
obj:SetTexCoord(left, right, bottom, top)
```

| Argument | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |
| `top` | `number` |  |

Flags: `SecretArgumentsAddAspect=['Enum.SecretAspect.TexCoords']`, `SecretArguments=AllowedWhenTainted`

### SetTexelSnappingBias

**Versions:** all flavors `[RETM]`

```lua
obj:SetTexelSnappingBias(bias)
```

| Argument | Type | Notes |
|---|---|---|
| `bias` | `normalizedValue` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTexture

**Versions:** all flavors `[RETM]`

```lua
success = obj:SetTexture(textureAsset?, wrapModeHorizontal?, wrapModeVertical?, filterMode?)
```

| Argument | Type | Notes |
|---|---|---|
| `textureAsset` | `cstring?` |  |
| `wrapModeHorizontal` | `cstring?` |  |
| `wrapModeVertical` | `cstring?` |  |
| `filterMode` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### SetTextureSliceMargins

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextureSliceMargins(left, top, right, bottom)
```

> Enables nineslice texture rendering using the specified pixel margins. Preferred over legacy nineslice approach that uses 9 separate textures.

| Argument | Type | Notes |
|---|---|---|
| `left` | `number` |  |
| `top` | `number` |  |
| `right` | `number` |  |
| `bottom` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTextureSliceMode

**Versions:** all flavors `[RETM]`

```lua
obj:SetTextureSliceMode(sliceMode)
```

> Controls whether the center and sides are Stretched or Tiled when using nineslice texture rendering. Defaults to Stretched.

| Argument | Type | Notes |
|---|---|---|
| `sliceMode` | [`UITextureSliceMode`](UITextureConstants.md#uitextureslicemode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetVertTile

**Versions:** all flavors `[RETM]`

```lua
obj:SetVertTile(tiling)
```

| Argument | Type | Notes |
|---|---|---|
| `tiling` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetVertexOffset

**Versions:** all flavors `[RETM]`

```lua
obj:SetVertexOffset(vertexIndex, offsetX, offsetY)
```

| Argument | Type | Notes |
|---|---|---|
| `vertexIndex` | `luaIndex` |  |
| `offsetX` | `uiUnit` |  |
| `offsetY` | `uiUnit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
