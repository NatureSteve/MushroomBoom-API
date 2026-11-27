# Streaming

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Streaming
- **Source file(s):** `StreamingDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAvailableBandwidth](#getavailablebandwidth) | ✓ | ✓ | ✓ | ✓ |
| [GetBackgroundLoadingStatus](#getbackgroundloadingstatus) | ✓ | ✓ | ✓ | ✓ |
| [GetDownloadedPercentage](#getdownloadedpercentage) | ✓ | ✓ | ✓ | ✓ |
| [GetFileStreamingStatus](#getfilestreamingstatus) | ✓ | ✓ | ✓ | ✓ |

### GetAvailableBandwidth

**Versions:** all flavors `[RETM]`

```lua
result = GetAvailableBandwidth()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetBackgroundLoadingStatus

**Versions:** all flavors `[RETM]`

```lua
result = GetBackgroundLoadingStatus()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetDownloadedPercentage

**Versions:** all flavors `[RETM]`

```lua
result = GetDownloadedPercentage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### GetFileStreamingStatus

**Versions:** all flavors `[RETM]`

```lua
result = GetFileStreamingStatus()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |
