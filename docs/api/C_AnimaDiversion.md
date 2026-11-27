# C_AnimaDiversion

- **Present in:** Retail
- **Namespace:** `C_AnimaDiversion` (functions are called as `C_AnimaDiversion.Name(...)`)
- **Blizzard system name(s):** AnimaDiversionInfo
- **Source file(s):** `AnimaDiversionUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CloseUI](#c_animadiversioncloseui) | ✓ | · | · | · |
| [GetAnimaDiversionNodes](#c_animadiversiongetanimadiversionnodes) | ✓ | · | · | · |
| [GetOriginPosition](#c_animadiversiongetoriginposition) | ✓ | · | · | · |
| [GetReinforceProgress](#c_animadiversiongetreinforceprogress) | ✓ | · | · | · |
| [GetTextureKit](#c_animadiversiongettexturekit) | ✓ | · | · | · |
| [OpenAnimaDiversionUI](#c_animadiversionopenanimadiversionui) | ✓ | · | · | · |
| [SelectAnimaNode](#c_animadiversionselectanimanode) | ✓ | · | · | · |

### C_AnimaDiversion.CloseUI

**Versions:** Retail `[R---]`

```lua
C_AnimaDiversion.CloseUI()
```

### C_AnimaDiversion.GetAnimaDiversionNodes

**Versions:** Retail `[R---]`

```lua
animaNodes = C_AnimaDiversion.GetAnimaDiversionNodes()
```

| Return | Type | Notes |
|---|---|---|
| `animaNodes` | [`AnimaDiversionNodeInfo[]`](#animadiversionnodeinfo) |  |

Flags: `MayReturnNothing`

### C_AnimaDiversion.GetOriginPosition

**Versions:** Retail `[R---]`

```lua
normalizedPosition = C_AnimaDiversion.GetOriginPosition()
```

| Return | Type | Notes |
|---|---|---|
| `normalizedPosition` | `vector2 (Vector2DMixin)?` |  |

### C_AnimaDiversion.GetReinforceProgress

**Versions:** Retail `[R---]`

```lua
progress = C_AnimaDiversion.GetReinforceProgress()
```

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

### C_AnimaDiversion.GetTextureKit

**Versions:** Retail `[R---]`

```lua
textureKit = C_AnimaDiversion.GetTextureKit()
```

| Return | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |

### C_AnimaDiversion.OpenAnimaDiversionUI

**Versions:** Retail `[R---]`

```lua
C_AnimaDiversion.OpenAnimaDiversionUI()
```

### C_AnimaDiversion.SelectAnimaNode

**Versions:** Retail `[R---]`

```lua
C_AnimaDiversion.SelectAnimaNode(talentID, temporary)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `temporary` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ANIMA_DIVERSION_CLOSE](#anima_diversion_close) | ✓ | · | · | · |
| [ANIMA_DIVERSION_OPEN](#anima_diversion_open) | ✓ | · | · | · |
| [ANIMA_DIVERSION_TALENT_UPDATED](#anima_diversion_talent_updated) | ✓ | · | · | · |

### ANIMA_DIVERSION_CLOSE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### ANIMA_DIVERSION_OPEN

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`AnimaDiversionFrameInfo`](#animadiversionframeinfo) |  |

Flags: `SynchronousEvent`

### ANIMA_DIVERSION_TALENT_UPDATED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AnimaDiversionCostInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

### AnimaDiversionFrameInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `title` | `string` |  |
| `mapID` | `number` |  |

### AnimaDiversionNodeInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `name` | `string` |  |
| `description` | `string` |  |
| `costs` | [`AnimaDiversionCostInfo[]`](#animadiversioncostinfo) |  |
| `currencyID` | `number` |  |
| `icon` | `number` |  |
| `normalizedPosition` | `vector2 (Vector2DMixin)` |  |
| `state` | [`AnimaDiversionNodeState`](#animadiversionnodestate) |  |

### AnimaDiversionNodeState

Lua: `Enum.AnimaDiversionNodeState`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Unavailable` | 0 |
| `Available` | 1 |
| `SelectedTemporary` | 2 |
| `SelectedPermanent` | 3 |
| `Cooldown` | 4 |
