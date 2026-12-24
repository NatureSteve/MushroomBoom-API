# C_Ping

- **Present in:** all flavors
- **Namespace:** `C_Ping` (functions are called as `C_Ping.Name(...)`)
- **Blizzard system name(s):** PingManager
- **Source file(s):** `PingManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCooldownInfo](#c_pinggetcooldowninfo) | ✓ | ✓ | · | · | · |
| [GetDefaultPingOptions](#c_pinggetdefaultpingoptions) | ✓ | ✓ | · | · | · |
| [GetTextureKitForType](#c_pinggettexturekitfortype) | ✓ | ✓ | · | · | · |
| [IsPingSystemEnabled](#c_pingispingsystemenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendMacroPing](#c_pingsendmacroping) | ✓ | ✓ | · | · | · |
| [TogglePingListener](#c_pingtogglepinglistener) | ✓ | ✓ | · | · | · |

### C_Ping.GetCooldownInfo

**Versions:** Forever, Retail `[FR---]`

```lua
cooldownInfo = C_Ping.GetCooldownInfo()
```

| Return | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`PingCooldownInfo`](PingManagerShared.md#pingcooldowninfo) |  |

### C_Ping.GetDefaultPingOptions

**Versions:** Forever, Retail `[FR---]`

```lua
pingTypes = C_Ping.GetDefaultPingOptions()
```

| Return | Type | Notes |
|---|---|---|
| `pingTypes` | [`PingTypeInfo[]`](#pingtypeinfo) |  |

### C_Ping.GetTextureKitForType

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_Ping.IsPingSystemEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Ping.SendMacroPing

**Versions:** Forever, Retail `[FR---]`

```lua
C_Ping.SendMacroPing(macroInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `macroInfo` | [`PingMacroInfo`](PingManagerShared.md#pingmacroinfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_Ping.TogglePingListener

**Versions:** Forever, Retail `[FR---]`

```lua
C_Ping.TogglePingListener(down)
```

| Argument | Type | Notes |
|---|---|---|
| `down` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PING_SYSTEM_ERROR](#ping_system_error) | ✓ | ✓ | · | · | · |

### PING_SYSTEM_ERROR

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `error` | `cstring` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PingTypeInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `orderIndex` | `number` |  |
| `type` | [`PingSubjectType`](PingConstants.md#pingsubjecttype) |  |
| `uiTextureKitID` | `textureKit` |  |
