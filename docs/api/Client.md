# Client

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Client
- **Source file(s):** `ClientDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FlashClientIcon](#flashclienticon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBillingTimeRested](#getbillingtimerested) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFileIDFromPath](#getfileidfrompath) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFramerate](#getframerate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCpuBound](#iscpubound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlatformIsHandheld](#platformishandheld) | ✓ | ✓ | · | · | · |
| [ReportBug](#reportbug) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReportSuggestion](#reportsuggestion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RestartGx](#restartgx) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Screenshot](#screenshot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UIReload](#uireload) | ✓ | ✓ | · | · | · |
| [UpdateWindow](#updatewindow) | ✓ | ✓ | ✓ | ✓ | ✓ |

### FlashClientIcon

**Versions:** all flavors `[FRETM]`

```lua
FlashClientIcon(briefly)
```

| Argument | Type | Notes |
|---|---|---|
| `briefly` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetBillingTimeRested

**Versions:** all flavors `[FRETM]`

```lua
billingTimeRested = GetBillingTimeRested()
```

| Return | Type | Notes |
|---|---|---|
| `billingTimeRested` | `number` |  |

### GetFileIDFromPath

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

```lua
framerate = GetFramerate()
```

| Return | Type | Notes |
|---|---|---|
| `framerate` | `number` |  |

### IsCpuBound

**Versions:** all flavors `[FRETM]`

```lua
isCpuBound = IsCpuBound()
```

| Return | Type | Notes |
|---|---|---|
| `isCpuBound` | `bool?` |  |

### PlatformIsHandheld

**Versions:** Forever, Retail `[FR---]`

```lua
isHandheld = PlatformIsHandheld()
```

| Return | Type | Notes |
|---|---|---|
| `isHandheld` | `bool` |  |

### ReportBug

**Versions:** all flavors `[FRETM]`

```lua
ReportBug(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ReportSuggestion

**Versions:** all flavors `[FRETM]`

```lua
ReportSuggestion(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### RestartGx

**Versions:** all flavors `[FRETM]`

```lua
RestartGx()
```

### Screenshot

**Versions:** all flavors `[FRETM]`

```lua
Screenshot()
```

### UIReload

**Versions:** Forever, Retail `[FR---]`

```lua
UIReload()
```

### UpdateWindow

**Versions:** all flavors `[FRETM]`

```lua
UpdateWindow()
```
