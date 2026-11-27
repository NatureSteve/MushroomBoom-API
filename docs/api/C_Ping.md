# C_Ping

- **Present in:** all flavors
- **Namespace:** `C_Ping` (functions are called as `C_Ping.Name(...)`)
- **Blizzard system name(s):** PingManager
- **Source file(s):** `PingManagerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCooldownInfo](#c_pinggetcooldowninfo) | ✓ | · | · | · |
| [GetDefaultPingOptions](#c_pinggetdefaultpingoptions) | ✓ | · | · | · |
| [GetTextureKitForType](#c_pinggettexturekitfortype) | ✓ | · | · | · |
| [IsPingSystemEnabled](#c_pingispingsystemenabled) | ✓ | ✓ | ✓ | ✓ |
| [SendMacroPing](#c_pingsendmacroping) | ✓ | · | · | · |
| [TogglePingListener](#c_pingtogglepinglistener) | ✓ | · | · | · |

### C_Ping.GetCooldownInfo

**Versions:** Retail `[R---]`

```lua
cooldownInfo = C_Ping.GetCooldownInfo()
```

| Return | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`PingCooldownInfo`](PingManagerShared.md#pingcooldowninfo) |  |

### C_Ping.GetDefaultPingOptions

**Versions:** Retail `[R---]`

```lua
pingTypes = C_Ping.GetDefaultPingOptions()
```

| Return | Type | Notes |
|---|---|---|
| `pingTypes` | [`PingTypeInfo[]`](#pingtypeinfo) |  |

### C_Ping.GetTextureKitForType

**Versions:** Retail `[R---]`

```lua
uiTextureKitID = C_Ping.GetTextureKitForType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType`](PingConstants.md#pingsubjecttype) |  |

| Return | Type | Notes |
|---|---|---|
| `uiTextureKitID` | `textureKit` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Ping.IsPingSystemEnabled

**Versions:** all flavors `[RETM]`

```lua
isEnabled = C_Ping.IsPingSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Ping.SendMacroPing

**Versions:** Retail `[R---]`

```lua
C_Ping.SendMacroPing(macroInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `macroInfo` | [`PingMacroInfo`](PingManagerShared.md#pingmacroinfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Ping.TogglePingListener

**Versions:** Retail `[R---]`

```lua
C_Ping.TogglePingListener(down)
```

| Argument | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [PING_SYSTEM_ERROR](#ping_system_error) | ✓ | · | · | · |

### PING_SYSTEM_ERROR

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `error` | `cstring` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PingTypeInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `orderIndex` | `number` |  |
| `type` | [`PingSubjectType`](PingConstants.md#pingsubjecttype) |  |
| `uiTextureKitID` | `textureKit` |  |
