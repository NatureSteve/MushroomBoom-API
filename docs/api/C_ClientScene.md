# C_ClientScene

- **Present in:** all flavors
- **Namespace:** `C_ClientScene` (functions are called as `C_ClientScene.Name(...)`)
- **Blizzard system name(s):** ClientScene
- **Source file(s):** `ClientSceneDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [IsSceneTypeActive](#c_clientsceneisscenetypeactive) | ✓ | · | · | · |

### C_ClientScene.IsSceneTypeActive

**Versions:** Retail `[R---]`

```lua
isPlaying = C_ClientScene.IsSceneTypeActive(desiredSceneType?)
```

| Argument | Type | Notes |
|---|---|---|
| `desiredSceneType` | [`ClientSceneType?`](#clientscenetype) |  |

| Return | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CLIENT_SCENE_CLOSED](#client_scene_closed) | ✓ | ✓ | ✓ | ✓ |
| [CLIENT_SCENE_OPENED](#client_scene_opened) | ✓ | ✓ | ✓ | ✓ |

### CLIENT_SCENE_CLOSED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### CLIENT_SCENE_OPENED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `sceneType` | [`ClientSceneType`](#clientscenetype) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ClientSceneType

Lua: `Enum.ClientSceneType`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `DefaultSceneType` | 0 |
| `MinigameSceneType` | 1 |
