# ConnectionScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ConnectionScript
- **Source file(s):** `ConnectionDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelLogout](#cancellogout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ForceLogout](#forcelogout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ForceQuit](#forcequit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNativeRealmID](#getnativerealmid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNetIpTypes](#getnetiptypes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNetStats](#getnetstats) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProtocolTypes](#getprotocoltypes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRealmID](#getrealmid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRealmName](#getrealmname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsOnTournamentRealm](#isontournamentrealm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Logout](#logout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Quit](#quit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectedRealmName](#selectedrealmname) | ✓ | ✓ | · | · | · |

### CancelLogout

**Versions:** all flavors `[FRETM]`

```lua
CancelLogout()
```

### ForceLogout

**Versions:** all flavors `[FRETM]`

```lua
ForceLogout()
```

### ForceQuit

**Versions:** all flavors `[FRETM]`

```lua
ForceQuit()
```

### GetNativeRealmID

**Versions:** all flavors `[FRETM]`

```lua
nativeRealmID = GetNativeRealmID()
```

| Return | Type | Notes |
|---|---|---|
| `nativeRealmID` | `number` |  |

### GetNetIpTypes

**Versions:** all flavors `[FRETM]`

```lua
ipTypes, ... = GetNetIpTypes()
```

| Return | Type | Notes |
|---|---|---|
| `ipTypes` | `ConnectionIptype` | stride 1 |

### GetNetStats

**Versions:** all flavors `[FRETM]`

```lua
in, out, latencyList, ... = GetNetStats()
```

| Return | Type | Notes |
|---|---|---|
| `in` | `number` |  |
| `out` | `number` |  |
| `latencyList` | `number` | stride 1 |

### GetProtocolTypes

**Versions:** all flavors `[FRETM]`

```lua
protocolTypes, ... = GetProtocolTypes()
```

| Return | Type | Notes |
|---|---|---|
| `protocolTypes` | `ConnectionProtocol` | stride 1 |

### GetRealmID

**Versions:** all flavors `[FRETM]`

```lua
realmID = GetRealmID()
```

| Return | Type | Notes |
|---|---|---|
| `realmID` | `number` |  |

### GetRealmName

**Versions:** all flavors `[FRETM]`

```lua
realmName = GetRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `realmName` | `cstring` |  |

### IsOnTournamentRealm

**Versions:** all flavors `[FRETM]`

```lua
result = IsOnTournamentRealm()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### Logout

**Versions:** all flavors `[FRETM]`

```lua
Logout()
```

### Quit

**Versions:** all flavors `[FRETM]`

```lua
Quit()
```

### SelectedRealmName

**Versions:** Forever, Retail `[FR---]`

```lua
selectedRealmName = SelectedRealmName()
```

| Return | Type | Notes |
|---|---|---|
| `selectedRealmName` | `cstring` |  |
