# ZoneScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ZoneScript
- **Source file(s):** `ZoneScriptDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAreaText](#getareatext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinimapZoneText](#getminimapzonetext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRealZoneText](#getrealzonetext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSubZoneText](#getsubzonetext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetZoneText](#getzonetext) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetAreaText

**Versions:** all flavors `[FRETM]`

```lua
text = GetAreaText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

### GetMinimapZoneText

**Versions:** all flavors `[FRETM]`

```lua
text = GetMinimapZoneText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

### GetRealZoneText

**Versions:** all flavors `[FRETM]`

```lua
text = GetRealZoneText(mapID?)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetSubZoneText

**Versions:** all flavors `[FRETM]`

```lua
text = GetSubZoneText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

### GetZoneText

**Versions:** all flavors `[FRETM]`

```lua
text = GetZoneText()
```

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |
