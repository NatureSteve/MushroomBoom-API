# C_CovenantPreview

- **Present in:** Forever, Retail
- **Namespace:** `C_CovenantPreview` (functions are called as `C_CovenantPreview.Name(...)`)
- **Blizzard system name(s):** CovenantPreview
- **Source file(s):** `CovenantPreviewDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseFromUI](#c_covenantpreviewclosefromui) | ✓ | ✓ | · | · | · |
| [GetCovenantInfoForPlayerChoiceResponseID](#c_covenantpreviewgetcovenantinfoforplayerchoiceresponseid) | ✓ | ✓ | · | · | · |

### C_CovenantPreview.CloseFromUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_CovenantPreview.CloseFromUI()
```

### C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID

**Versions:** Forever, Retail `[FR---]`

```lua
previewInfo = C_CovenantPreview.GetCovenantInfoForPlayerChoiceResponseID(playerChoiceResponseID)
```

| Argument | Type | Notes |
|---|---|---|
| `playerChoiceResponseID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `previewInfo` | [`CovenantPreviewInfo`](#covenantpreviewinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [COVENANT_PREVIEW_CLOSE](#covenant_preview_close) | ✓ | ✓ | · | · | · |
| [COVENANT_PREVIEW_OPEN](#covenant_preview_open) | ✓ | ✓ | · | · | · |

### COVENANT_PREVIEW_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### COVENANT_PREVIEW_OPEN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `previewInfo` | [`CovenantPreviewInfo`](#covenantpreviewinfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CovenantAbilityInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `type` | [`CovenantAbilityType`](CovenantsConstants.md#covenantabilitytype) |  |

### CovenantFeatureInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `texture` | `number` |  |

### CovenantPreviewInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `transmogSetID` | `number` |  |
| `mountID` | `number` |  |
| `covenantName` | `string` |  |
| `covenantZone` | `string` |  |
| `description` | `string` |  |
| `covenantCrest` | `textureAtlas` |  |
| `covenantAbilities` | [`CovenantAbilityInfo[]`](#covenantabilityinfo) |  |
| `fromPlayerChoice` | `bool` |  |
| `covenantSoulbinds` | [`CovenantSoulbindInfo[]`](#covenantsoulbindinfo) |  |
| `featureInfo` | [`CovenantFeatureInfo`](#covenantfeatureinfo) |  |

### CovenantSoulbindInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `uiTextureKit` | `textureKit` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `sortOrder` | `number` |  |
