# C_FrameManager

- **Present in:** Retail
- **Namespace:** `C_FrameManager` (functions are called as `C_FrameManager.Name(...)`)
- **Blizzard system name(s):** UIFrameManager
- **Source file(s):** `UIFrameManagerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetFrameVisibilityState](#c_framemanagergetframevisibilitystate) | ✓ | · | · | · |

### C_FrameManager.GetFrameVisibilityState

**Versions:** Retail `[R---]`

```lua
shouldShow = C_FrameManager.GetFrameVisibilityState(frameType)
```

| Argument | Type | Notes |
|---|---|---|
| `frameType` | [`UIFrameType`](#uiframetype) |  |

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [FRAME_MANAGER_UPDATE_ALL](#frame_manager_update_all) | ✓ | · | · | · |
| [FRAME_MANAGER_UPDATE_FRAME](#frame_manager_update_frame) | ✓ | · | · | · |

### FRAME_MANAGER_UPDATE_ALL

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### FRAME_MANAGER_UPDATE_FRAME

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`UIFrameType`](#uiframetype) |  |
| `show` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### UIFrameType

Lua: `Enum.UIFrameType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `JailersTowerBuffs` | 0 |
| `InterruptTutorial` | 1 |
