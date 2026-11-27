# C_RemixArtifactUI

- **Present in:** all flavors
- **Namespace:** `C_RemixArtifactUI` (functions are called as `C_RemixArtifactUI.Name(...)`)
- **Blizzard system name(s):** RemixArtifactUI
- **Source file(s):** `RemixArtifactUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearRemixArtifactItem](#c_remixartifactuiclearremixartifactitem) | ✓ | ✓ | · | · | · |
| [GetAppearanceInfoByID](#c_remixartifactuigetappearanceinfobyid) | ✓ | ✓ | · | · | · |
| [GetArtifactArtInfo](#c_remixartifactuigetartifactartinfo) | ✓ | ✓ | · | · | · |
| [GetArtifactItemInfo](#c_remixartifactuigetartifactiteminfo) | ✓ | ✓ | · | · | · |
| [GetCurrArtifactItemID](#c_remixartifactuigetcurrartifactitemid) | ✓ | ✓ | · | · | · |
| [GetCurrItemSpecIndex](#c_remixartifactuigetcurritemspecindex) | ✓ | ✓ | · | · | · |
| [GetCurrTraitTreeID](#c_remixartifactuigetcurrtraittreeid) | ✓ | ✓ | · | · | · |
| [ItemInSlotIsRemixArtifact](#c_remixartifactuiiteminslotisremixartifact) | ✓ | ✓ | · | · | · |

### C_RemixArtifactUI.ClearRemixArtifactItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_RemixArtifactUI.ClearRemixArtifactItem()
```

### C_RemixArtifactUI.GetAppearanceInfoByID

**Versions:** Forever, Retail `[FR---]`

```lua
uiCameraID, altHandUICameraID = C_RemixArtifactUI.GetAppearanceInfoByID(artifactAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `artifactAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |
| `altHandUICameraID` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_RemixArtifactUI.GetArtifactArtInfo

**Versions:** Forever, Retail `[FR---]`

```lua
artifactArtInfo = C_RemixArtifactUI.GetArtifactArtInfo()
```

| Return | Type | Notes |
|---|---|---|
| `artifactArtInfo` | [`RemixArtifactArtInfo`](#remixartifactartinfo) |  |

Flags: `MayReturnNothing`

### C_RemixArtifactUI.GetArtifactItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
itemID, altItemID, artifactAppearanceID, appearanceModID, itemAppearanceID, altItemAppearanceID, altOnTop = C_RemixArtifactUI.GetArtifactItemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |

Flags: `MayReturnNothing`

### C_RemixArtifactUI.GetCurrArtifactItemID

**Versions:** Forever, Retail `[FR---]`

```lua
reqitemID = C_RemixArtifactUI.GetCurrArtifactItemID()
```

| Return | Type | Notes |
|---|---|---|
| `reqitemID` | `number?` |  |

### C_RemixArtifactUI.GetCurrItemSpecIndex

**Versions:** Forever, Retail `[FR---]`

```lua
specIndex = C_RemixArtifactUI.GetCurrItemSpecIndex()
```

| Return | Type | Notes |
|---|---|---|
| `specIndex` | `luaIndex?` |  |

### C_RemixArtifactUI.GetCurrTraitTreeID

**Versions:** Forever, Retail `[FR---]`

```lua
traitTreeID = C_RemixArtifactUI.GetCurrTraitTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `traitTreeID` | `number?` |  |

### C_RemixArtifactUI.ItemInSlotIsRemixArtifact

**Versions:** Forever, Retail `[FR---]`

```lua
isRemixArtifact = C_RemixArtifactUI.ItemInSlotIsRemixArtifact(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isRemixArtifact` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [REMIX_ARTIFACT_ITEM_SPECS_LOADED](#remix_artifact_item_specs_loaded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REMIX_ARTIFACT_UPDATE](#remix_artifact_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### REMIX_ARTIFACT_ITEM_SPECS_LOADED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### REMIX_ARTIFACT_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### RemixArtifactAppearanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `uiCameraID` | `number` |  |
| `altHandUICameraID` | `number?` |  |

### RemixArtifactArtInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `titleName` | `string` |  |
| `uiModelSceneID` | `number` |  |
| `spellVisualKitID` | `number` |  |

### RemixArtifactInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `altItemID` | `number?` |  |
| `artifactAppearanceID` | `number` |  |
| `appearanceModID` | `number` |  |
| `itemAppearanceID` | `number?` |  |
| `altItemAppearanceID` | `number?` |  |
| `altOnTop` | `bool` |  |
