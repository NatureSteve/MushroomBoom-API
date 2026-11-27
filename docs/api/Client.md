# Client

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Client
- **Source file(s):** `ClientDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [FlashClientIcon](#flashclienticon) | ✓ | ✓ | ✓ | ✓ |
| [GetBillingTimeRested](#getbillingtimerested) | ✓ | ✓ | ✓ | ✓ |
| [GetFileIDFromPath](#getfileidfrompath) | ✓ | ✓ | ✓ | ✓ |
| [GetFramerate](#getframerate) | ✓ | ✓ | ✓ | ✓ |
| [IsCpuBound](#iscpubound) | ✓ | ✓ | ✓ | ✓ |
| [ReportBug](#reportbug) | ✓ | ✓ | ✓ | ✓ |
| [ReportSuggestion](#reportsuggestion) | ✓ | ✓ | ✓ | ✓ |
| [RestartGx](#restartgx) | ✓ | ✓ | ✓ | ✓ |
| [Screenshot](#screenshot) | ✓ | ✓ | ✓ | ✓ |
| [UpdateWindow](#updatewindow) | ✓ | ✓ | ✓ | ✓ |

### FlashClientIcon

**Versions:** all flavors `[RETM]`

```lua
FlashClientIcon(briefly)
```

| Argument | Type | Notes |
|---|---|---|
| `briefly` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetBillingTimeRested

**Versions:** all flavors `[RETM]`

```lua
billingTimeRested = GetBillingTimeRested()
```

| Return | Type | Notes |
|---|---|---|
| `billingTimeRested` | `number` |  |

### GetFileIDFromPath

**Versions:** all flavors `[RETM]`

```lua
fileID = GetFileIDFromPath(filePath)
```

| Argument | Type | Notes |
|---|---|---|
| `filePath` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `fileID` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFramerate

**Versions:** all flavors `[RETM]`

```lua
framerate = GetFramerate()
```

| Return | Type | Notes |
|---|---|---|
| `framerate` | `number` |  |

### IsCpuBound

**Versions:** all flavors `[RETM]`

```lua
isCpuBound = IsCpuBound()
```

| Return | Type | Notes |
|---|---|---|
| `isCpuBound` | `bool?` |  |

### ReportBug

**Versions:** all flavors `[RETM]`

```lua
ReportBug(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ReportSuggestion

**Versions:** all flavors `[RETM]`

```lua
ReportSuggestion(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### RestartGx

**Versions:** all flavors `[RETM]`

```lua
RestartGx()
```

### Screenshot

**Versions:** all flavors `[RETM]`

```lua
Screenshot()
```

### UpdateWindow

**Versions:** all flavors `[RETM]`

```lua
UpdateWindow()
```
