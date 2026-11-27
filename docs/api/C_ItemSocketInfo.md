# C_ItemSocketInfo

- **Present in:** all flavors
- **Namespace:** `C_ItemSocketInfo` (functions are called as `C_ItemSocketInfo.Name(...)`)
- **Blizzard system name(s):** ItemSocketInfo
- **Source file(s):** `ItemSocketInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptSockets](#c_itemsocketinfoacceptsockets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClickSocketButton](#c_itemsocketinfoclicksocketbutton) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseSocketInfo](#c_itemsocketinfoclosesocketinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CompleteSocketing](#c_itemsocketinfocompletesocketing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrUIType](#c_itemsocketinfogetcurruitype) | ✓ | ✓ | · | · | · |
| [GetExistingSocketInfo](#c_itemsocketinfogetexistingsocketinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetExistingSocketLink](#c_itemsocketinfogetexistingsocketlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNewSocketInfo](#c_itemsocketinfogetnewsocketinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNewSocketLink](#c_itemsocketinfogetnewsocketlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumSockets](#c_itemsocketinfogetnumsockets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSocketItemBoundTradeable](#c_itemsocketinfogetsocketitemboundtradeable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSocketItemInfo](#c_itemsocketinfogetsocketiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSocketItemRefundable](#c_itemsocketinfogetsocketitemrefundable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSocketTypes](#c_itemsocketinfogetsockettypes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasBoundGemProposed](#c_itemsocketinfohasboundgemproposed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsArtifactRelicItem](#c_itemsocketinfoisartifactrelicitem) | ✓ | ✓ | · | · | · |

### C_ItemSocketInfo.AcceptSockets

**Versions:** all flavors `[FRETM]`

```lua
C_ItemSocketInfo.AcceptSockets()
```

### C_ItemSocketInfo.ClickSocketButton

**Versions:** all flavors `[FRETM]`

```lua
C_ItemSocketInfo.ClickSocketButton(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.CloseSocketInfo

**Versions:** all flavors `[FRETM]`

```lua
C_ItemSocketInfo.CloseSocketInfo()
```

### C_ItemSocketInfo.CompleteSocketing

**Versions:** all flavors `[FRETM]`

```lua
C_ItemSocketInfo.CompleteSocketing()
```

### C_ItemSocketInfo.GetCurrUIType

**Versions:** Forever, Retail `[FR---]`

```lua
uiType = C_ItemSocketInfo.GetCurrUIType()
```

| Return | Type | Notes |
|---|---|---|
| `uiType` | [`ItemSocketInfoUIType`](#itemsocketinfouitype) |  |

### C_ItemSocketInfo.GetExistingSocketInfo

**Versions:** all flavors `[FRETM]`

```lua
name, icon, gemMatchesSocket = C_ItemSocketInfo.GetExistingSocketInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `icon` | `fileID?` |  |
| `gemMatchesSocket` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetExistingSocketLink

**Versions:** all flavors `[FRETM]`

```lua
existingSocketLink = C_ItemSocketInfo.GetExistingSocketLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `existingSocketLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNewSocketInfo

**Versions:** all flavors `[FRETM]`

```lua
name, icon, gemMatchesSocket = C_ItemSocketInfo.GetNewSocketInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `icon` | `fileID?` |  |
| `gemMatchesSocket` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNewSocketLink

**Versions:** all flavors `[FRETM]`

```lua
newSocketLink = C_ItemSocketInfo.GetNewSocketLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `newSocketLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.GetNumSockets

**Versions:** all flavors `[FRETM]`

```lua
numSockets = C_ItemSocketInfo.GetNumSockets()
```

| Return | Type | Notes |
|---|---|---|
| `numSockets` | `number` |  |

### C_ItemSocketInfo.GetSocketItemBoundTradeable

**Versions:** all flavors `[FRETM]`

```lua
socketItemTradeable = C_ItemSocketInfo.GetSocketItemBoundTradeable()
```

| Return | Type | Notes |
|---|---|---|
| `socketItemTradeable` | `bool` |  |

### C_ItemSocketInfo.GetSocketItemInfo

**Versions:** all flavors `[FRETM]`

```lua
name, icon, quality = C_ItemSocketInfo.GetSocketItemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `icon` | `fileID?` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

### C_ItemSocketInfo.GetSocketItemRefundable

**Versions:** all flavors `[FRETM]`

```lua
socketItemRefundable = C_ItemSocketInfo.GetSocketItemRefundable()
```

| Return | Type | Notes |
|---|---|---|
| `socketItemRefundable` | `bool` |  |

### C_ItemSocketInfo.GetSocketTypes

**Versions:** all flavors `[FRETM]`

```lua
socketType = C_ItemSocketInfo.GetSocketTypes(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `socketType` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemSocketInfo.HasBoundGemProposed

**Versions:** all flavors `[FRETM]`

```lua
hasBoundGemProposed = C_ItemSocketInfo.HasBoundGemProposed()
```

| Return | Type | Notes |
|---|---|---|
| `hasBoundGemProposed` | `bool` |  |

### C_ItemSocketInfo.IsArtifactRelicItem

**Versions:** Forever, Retail `[FR---]`

```lua
isArtifactRelicItem = C_ItemSocketInfo.IsArtifactRelicItem(info)
```

| Argument | Type | Notes |
|---|---|---|
| `info` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isArtifactRelicItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SOCKET_INFO_ACCEPT](#socket_info_accept) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_BIND_CONFIRM](#socket_info_bind_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_CLOSE](#socket_info_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_FAILURE](#socket_info_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_REFUNDABLE_CONFIRM](#socket_info_refundable_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_SUCCESS](#socket_info_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE](#socket_info_ui_event_registration_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SOCKET_INFO_UPDATE](#socket_info_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SOCKET_INFO_ACCEPT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_BIND_CONFIRM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_FAILURE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_REFUNDABLE_CONFIRM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_SUCCESS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SOCKET_INFO_UI_EVENT_REGISTRATION_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `uiType` | [`ItemSocketInfoUIType`](#itemsocketinfouitype) |  |

Flags: `SynchronousEvent`

### SOCKET_INFO_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ItemSocketInfoUIType

Lua: `Enum.ItemSocketInfoUIType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |

### SocketInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `icon` | `fileID?` |  |
| `gemMatchesSocket` | `bool` |  |

### SocketItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `icon` | `fileID?` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
