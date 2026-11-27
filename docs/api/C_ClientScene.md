# C_ClientScene

- **Present in:** all flavors
- **Namespace:** `C_ClientScene` (functions are called as `C_ClientScene.Name(...)`)
- **Blizzard system name(s):** ClientScene
- **Source file(s):** `ClientSceneDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsSceneTypeActive](#c_clientsceneisscenetypeactive) | ✓ | ✓ | · | · | · |

### C_ClientScene.IsSceneTypeActive

**Versions:** Forever, Retail `[FR---]`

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

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CLIENT_SCENE_CLOSED](#client_scene_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CLIENT_SCENE_OPENED](#client_scene_opened) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CLIENT_SCENE_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CLIENT_SCENE_OPENED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `sceneType` | [`ClientSceneType`](#clientscenetype) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ClientSceneType

Lua: `Enum.ClientSceneType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DefaultSceneType` | 0 |
| `MinigameSceneType` | 1 |
