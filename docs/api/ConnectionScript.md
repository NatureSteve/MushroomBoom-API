# ConnectionScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ConnectionScript
- **Source file(s):** `ConnectionDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CancelLogout](#cancellogout) | ✓ | ✓ | ✓ | ✓ |
| [ForceLogout](#forcelogout) | ✓ | ✓ | ✓ | ✓ |
| [ForceQuit](#forcequit) | ✓ | ✓ | ✓ | ✓ |
| [GetNativeRealmID](#getnativerealmid) | ✓ | ✓ | ✓ | ✓ |
| [GetNetIpTypes](#getnetiptypes) | ✓ | ✓ | ✓ | ✓ |
| [GetNetStats](#getnetstats) | ✓ | ✓ | ✓ | ✓ |
| [GetProtocolTypes](#getprotocoltypes) | ✓ | ✓ | ✓ | ✓ |
| [GetRealmID](#getrealmid) | ✓ | ✓ | ✓ | ✓ |
| [GetRealmName](#getrealmname) | ✓ | ✓ | ✓ | ✓ |
| [IsOnTournamentRealm](#isontournamentrealm) | ✓ | ✓ | ✓ | ✓ |
| [Logout](#logout) | ✓ | ✓ | ✓ | ✓ |
| [Quit](#quit) | ✓ | ✓ | ✓ | ✓ |
| [SelectedRealmName](#selectedrealmname) | ✓ | · | · | · |

### CancelLogout

**Versions:** all flavors `[RETM]`

```lua
CancelLogout()
```

### ForceLogout

**Versions:** all flavors `[RETM]`

```lua
ForceLogout()
```

### ForceQuit

**Versions:** all flavors `[RETM]`

```lua
ForceQuit()
```

### GetNativeRealmID

**Versions:** all flavors `[RETM]`

```lua
nativeRealmID = GetNativeRealmID()
```

| Return | Type | Notes |
|---|---|---|
| `nativeRealmID` | `number` |  |

### GetNetIpTypes

**Versions:** all flavors `[RETM]`

```lua
ipTypes = GetNetIpTypes()
```

| Return | Type | Notes |
|---|---|---|
| `ipTypes` | `ConnectionIptype` | stride 1 |

### GetNetStats

**Versions:** all flavors `[RETM]`

```lua
in, out, latencyList = GetNetStats()
```

| Return | Type | Notes |
|---|---|---|
| `in` | `number` |  |
| `out` | `number` |  |
| `latencyList` | `number` | stride 1 |

### GetProtocolTypes

**Versions:** all flavors `[RETM]`

```lua
protocolTypes = GetProtocolTypes()
```

| Return | Type | Notes |
|---|---|---|
| `protocolTypes` | `ConnectionProtocol` | stride 1 |

### GetRealmID

**Versions:** all flavors `[RETM]`

```lua
realmID = GetRealmID()
```

| Return | Type | Notes |
|---|---|---|
| `realmID` | `number` |  |

### GetRealmName

**Versions:** all flavors `[RETM]`

```lua
realmName = GetRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `realmName` | `cstring` |  |

### IsOnTournamentRealm

**Versions:** all flavors `[RETM]`

```lua
result = IsOnTournamentRealm()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### Logout

**Versions:** all flavors `[RETM]`

```lua
Logout()
```

### Quit

**Versions:** all flavors `[RETM]`

```lua
Quit()
```

### SelectedRealmName

**Versions:** Retail `[R---]`

```lua
selectedRealmName = SelectedRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `selectedRealmName` | `cstring` |  |
