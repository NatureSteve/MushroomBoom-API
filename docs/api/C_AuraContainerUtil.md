# C_AuraContainerUtil

- **Present in:** Forever, Retail
- **Namespace:** `C_AuraContainerUtil` (functions are called as `C_AuraContainerUtil.Name(...)`)
- **Blizzard system name(s):** AuraContainerUtil
- **Source file(s):** `AuraContainerUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ProcessAuraTooltipBackdropOptions](#c_auracontainerutilprocessauratooltipbackdropoptions) | ✓ | ✓ | · | · | · |
| [ProcessAuraTooltipNineSliceOptions](#c_auracontainerutilprocessauratooltipninesliceoptions) | ✓ | ✓ | · | · | · |
| [ProcessAuraTooltipTextureSliceOptions](#c_auracontainerutilprocessauratooltiptexturesliceoptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonApplicationBarOptions](#c_auracontainerutilprocesscustomaurabuttonapplicationbaroptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonApplicationCountOptions](#c_auracontainerutilprocesscustomaurabuttonapplicationcountoptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonCasterNameOptions](#c_auracontainerutilprocesscustomaurabuttoncasternameoptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonDispelTypeTextOptions](#c_auracontainerutilprocesscustomaurabuttondispeltypetextoptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonDispelTypeTextureOptions](#c_auracontainerutilprocesscustomaurabuttondispeltypetextureoptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonDurationBarOptions](#c_auracontainerutilprocesscustomaurabuttondurationbaroptions) | ✓ | ✓ | · | · | · |
| [ProcessCustomAuraButtonDurationTextOptions](#c_auracontainerutilprocesscustomaurabuttondurationtextoptions) | ✓ | ✓ | · | · | · |

### C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipBackdropOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipBackdropOptions`](#auracontainertooltipbackdropoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipBackdropOptions`](#auracontainertooltipbackdropoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipNineSliceOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipNineSliceOptions`](#auracontainertooltipninesliceoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipNineSliceOptions`](#auracontainertooltipninesliceoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessAuraTooltipTextureSliceOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`AuraContainerTooltipTextureSliceOptions`](#auracontainertooltiptexturesliceoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`AuraContainerTooltipTextureSliceOptions`](#auracontainertooltiptexturesliceoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonApplicationBarOptions(options)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonApplicationBarOptions`](#customaurabuttonapplicationbaroptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonApplicationBarOptions`](#customaurabuttonapplicationbaroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonApplicationCountOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonApplicationCountOptions?`](#customaurabuttonapplicationcountoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonApplicationCountOptions`](#customaurabuttonapplicationcountoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonCasterNameOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonCasterNameOptions?`](#customaurabuttoncasternameoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonCasterNameOptions`](#customaurabuttoncasternameoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDispelTypeTextOptions?`](#customaurabuttondispeltypetextoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDispelTypeTextOptions`](#customaurabuttondispeltypetextoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDispelTypeTextureOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDispelTypeTextureOptions?`](#customaurabuttondispeltypetextureoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDispelTypeTextureOptions`](#customaurabuttondispeltypetextureoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDurationBarOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDurationBarOptions?`](#customaurabuttondurationbaroptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDurationBarOptions`](#customaurabuttondurationbaroptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_AuraContainerUtil.ProcessCustomAuraButtonDurationTextOptions(options?)
```

| Argument | Type | Notes |
|---|---|---|
| `options` | [`CustomAuraButtonDurationTextOptions?`](#customaurabuttondurationtextoptions) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CustomAuraButtonDurationTextOptions`](#customaurabuttondurationtextoptions) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### AuraContainerTooltipAnchorOffsets

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `0` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `0` |

### AuraContainerTooltipBackdropInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `bgFile` | `TextureAssetDisk?` | Optional background texture asset. |
| `edgeFile` | `TextureAssetDisk?` | Optional edge texture asset. |
| `edgeSize` | `number?` | Optional edge size. |
| `insets` | [`AuraContainerTooltipBackdropInsets?`](#auracontainertooltipbackdropinsets) | Optional backdrop insets. |
| `tile` | `bool?` | If true, tiles the background texture. |
| `tileEdge` | `bool?` | If true, tiles the edge texture. |
| `tileSize` | `number?` | Optional tile size used when tiling the background texture. |

### AuraContainerTooltipBackdropInsets

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `0` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `0` |

### AuraContainerTooltipBackdropOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `backdropInfo` | [`AuraContainerTooltipBackdropInfo`](#auracontainertooltipbackdropinfo) | Backdrop information used to construct the tooltip backdrop. |
| `borderColor` | `colorRGBA (ColorMixin)?` | Optional color applied to the backdrop border. |
| `centerColor` | `colorRGBA (ColorMixin)?` | Optional color applied to the backdrop background. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets?`](#auracontainertooltipanchoroffsets) | Optional offsets applied to the backdrop's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipNineSliceOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `layoutName` | `cstring` | Name of the NineSlice layout template to apply, such as 'TooltipDefaultLayout'. |
| `borderColor` | `colorRGBA (ColorMixin)?` | Optional color applied to the NineSlice border. |
| `centerColor` | `colorRGBA (ColorMixin)?` | Optional color applied to the NineSlice center region. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets?`](#auracontainertooltipanchoroffsets) | Optional offsets applied to the NineSlice's TOPLEFT and BOTTOMRIGHT anchor points. |

### AuraContainerTooltipTextureSliceOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `asset` | `TextureAssetDisk` | Texture asset (file path or atlas name) displayed by the slice. |
| `sliceMargins` | [`UITextureSliceMargins?`](UITextureConstants.md#uitextureslicemargins) | Optional texture slice margins. See Texture:SetTextureSliceMargins. |
| `sliceMode` | [`UITextureSliceMode?`](UITextureConstants.md#uitextureslicemode) | Optional texture slice mode. See Texture:SetTextureSliceMode. |
| `color` | `colorRGBA (ColorMixin)?` | Optional vertex color applied to the texture. |
| `anchorOffsets` | [`AuraContainerTooltipAnchorOffsets?`](#auracontainertooltipanchoroffsets) | Optional offsets applied to the slice's TOPLEFT and BOTTOMRIGHT anchor points. |
| `drawLayer` | `DrawLayer?` | Draw layer used when displaying the texture. |
| `drawLayerSublevel` | `number` | default `0`; Draw layer sublevel used when displaying the texture. |

### CustomAuraButtonApplicationBarOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `maxApplications` | `number` | The maximum number of aura applications represented by the bar. |
| `minApplications` | `number` | default `0`; The minimum number of aura applications represented by the bar. |
| `interpolation` | [`StatusBarInterpolation?`](SimpleStatusBarConstants.md#statusbarinterpolation) | Optional interpolation method used when updating the bar value. |

### CustomAuraButtonApplicationCountOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `formatter` | `NumericFormatter?` | Optional formatter used to display aura application counts. |

### CustomAuraButtonCasterNameOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `showRealmName` | `bool` | default `False`; If true, append realm names to the displayed string. |
| `useClassColors` | `bool` | default `False`; If true, apply class coloring to the text. |

### CustomAuraButtonDispelTypeTextOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `showWhenHarmful` | `bool` | default `True`; Shows the dispel type text for harmful auras. |
| `showWhenHelpful` | `bool` | default `False`; Shows the dispel type text for helpful auras. |
| `showWithoutDispelType` | `bool` | default `False`; Shows the dispel type text for auras that do not have a dispel type. |
| `customDispelTextMap` | `stringView[]?` | Optional map of dispel type names to custom texts. An empty key can be used for auras without a dispel type. |

### CustomAuraButtonDispelTypeTextureAsset

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `asset` | `TextureAssetDisk` | The texture file or atlas to use. |
| `useAtlasSize` | `bool` | default `False`; Resizes the texture to the atlas dimensions. Ignored when asset does not name an atlas. |
| `texCoords` | [`CustomAuraButtonDispelTypeTextureTexCoords?`](#customaurabuttondispeltypetexturetexcoords) | Optional texture coordinates used when asset does not name an atlas. |

### CustomAuraButtonDispelTypeTextureOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `showAlways` | `bool` | default `False`; Shows the dispel type texture always, ignoring all other criteria. |
| `showWhenHarmful` | `bool` | default `True`; Shows the dispel type texture for harmful auras. |
| `showWhenHelpful` | `bool` | default `False`; Shows the dispel type texture for helpful auras. |
| `showWithoutDispelType` | `bool` | default `False`; Shows the dispel type texture for auras that do not have a dispel type. |
| `stealableFilter` | [`CustomAuraButtonDispelTypeStealableFilter?`](AuraContainerShared.md#customaurabuttondispeltypestealablefilter) | Restricts display of the dispel type texture to either stealable or non-stealable auras. If omitted, the dispel type texture may be shown for both. |
| `style` | [`CustomAuraButtonDispelTypeTextureStyle`](AuraContainerShared.md#customaurabuttondispeltypetexturestyle) | default `BorderWithIcon`; The texture style to use. |
| `customDispelAssetMap` | [`CustomAuraButtonDispelTypeTextureAsset[]?`](#customaurabuttondispeltypetextureasset) | Optional map of dispel type names to custom texture assets. The "None" key represents auras without a dispel type. Only applies when using the CustomAsset style. |
| `customDispelColorMap` | `colorRGB[]?` | Optional map of dispel type names to custom vertex colors. The "None" key represents auras without a dispel type. |
| `customDispelColorCurve` | `LuaColorCurveObject?` | Optional curve used to determine vertex colors from the aura's dispel type. |

### CustomAuraButtonDispelTypeTextureTexCoords

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `left` | `number` | default `0` |
| `right` | `number` | default `1` |
| `top` | `number` | default `0` |
| `bottom` | `number` | default `1` |

### CustomAuraButtonDurationBarOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `interpolation` | [`StatusBarInterpolation?`](SimpleStatusBarConstants.md#statusbarinterpolation) | The interpolation method used when updating the duration bar. |
| `direction` | [`StatusBarTimerDirection?`](SimpleStatusBarConstants.md#statusbartimerdirection) | The direction in which the duration bar progresses. |

### CustomAuraButtonDurationTextOptions

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `binding` | `DurationTextBinding?` | Optional duration text binding to use. The binding is copied before being associated with the aura button. |
| `textFormatter` | `NumericFormatter?` | Optional formatter used to display remaining duration values. Ignored if textFormat is specified. |
| `textFormat` | [`DurationTextBindingFormatOptions?`](DurationTextBindingShared.md#durationtextbindingformatoptions) | Optional text format configuration applied to the duration text binding. Overrides textFormatter when specified. |
| `textColor` | [`DurationTextBindingColorOptions?`](DurationTextBindingShared.md#durationtextbindingcoloroptions) | Optional text color configuration applied to the duration text binding. |
