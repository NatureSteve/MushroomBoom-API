# C_AnimaDiversion

- **Present in:** Forever, Retail
- **Namespace:** `C_AnimaDiversion` (functions are called as `C_AnimaDiversion.Name(...)`)
- **Blizzard system name(s):** AnimaDiversionInfo
- **Source file(s):** `AnimaDiversionUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseUI](#c_animadiversioncloseui) | ✓ | ✓ | · | · | · |
| [GetAnimaDiversionNodes](#c_animadiversiongetanimadiversionnodes) | ✓ | ✓ | · | · | · |
| [GetOriginPosition](#c_animadiversiongetoriginposition) | ✓ | ✓ | · | · | · |
| [GetReinforceProgress](#c_animadiversiongetreinforceprogress) | ✓ | ✓ | · | · | · |
| [GetTextureKit](#c_animadiversiongettexturekit) | ✓ | ✓ | · | · | · |
| [OpenAnimaDiversionUI](#c_animadiversionopenanimadiversionui) | ✓ | ✓ | · | · | · |
| [SelectAnimaNode](#c_animadiversionselectanimanode) | ✓ | ✓ | · | · | · |

### C_AnimaDiversion.CloseUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_AnimaDiversion.CloseUI()
```

### C_AnimaDiversion.GetAnimaDiversionNodes

**Versions:** Forever, Retail `[FR---]`

```lua
animaNodes = C_AnimaDiversion.GetAnimaDiversionNodes()
```

| Return | Type | Notes |
|---|---|---|
| `animaNodes` | [`AnimaDiversionNodeInfo[]`](#animadiversionnodeinfo) |  |

Flags: `MayReturnNothing`

### C_AnimaDiversion.GetOriginPosition

**Versions:** Forever, Retail `[FR---]`

```lua
normalizedPosition = C_AnimaDiversion.GetOriginPosition()
```

| Return | Type | Notes |
|---|---|---|
| `normalizedPosition` | `vector2 (Vector2DMixin)?` |  |

### C_AnimaDiversion.GetReinforceProgress

**Versions:** Forever, Retail `[FR---]`

```lua
progress = C_AnimaDiversion.GetReinforceProgress()
```

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

### C_AnimaDiversion.GetTextureKit

**Versions:** Forever, Retail `[FR---]`

```lua
textureKit = C_AnimaDiversion.GetTextureKit()
```

| Return | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |

### C_AnimaDiversion.OpenAnimaDiversionUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_AnimaDiversion.OpenAnimaDiversionUI()
```

### C_AnimaDiversion.SelectAnimaNode

**Versions:** Forever, Retail `[FR---]`

```lua
C_AnimaDiversion.SelectAnimaNode(talentID, temporary)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `temporary` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ANIMA_DIVERSION_CLOSE](#anima_diversion_close) | ✓ | ✓ | · | · | · |
| [ANIMA_DIVERSION_OPEN](#anima_diversion_open) | ✓ | ✓ | · | · | · |
| [ANIMA_DIVERSION_TALENT_UPDATED](#anima_diversion_talent_updated) | ✓ | ✓ | · | · | · |

### ANIMA_DIVERSION_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ANIMA_DIVERSION_OPEN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`AnimaDiversionFrameInfo`](#animadiversionframeinfo) |  |

Flags: `SynchronousEvent`

### ANIMA_DIVERSION_TALENT_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AnimaDiversionCostInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

### AnimaDiversionFrameInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `title` | `string` |  |
| `mapID` | `number` |  |

### AnimaDiversionNodeInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unavailable` | 0 |
| `Available` | 1 |
| `SelectedTemporary` | 2 |
| `SelectedPermanent` | 3 |
| `Cooldown` | 4 |
