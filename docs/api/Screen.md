# Screen

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Screen
- **Source file(s):** `ScreenDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetDefaultScale](#getdefaultscale) | ✓ | ✓ | · | · | · |
| [GetPhysicalScreenSize](#getphysicalscreensize) | ✓ | ✓ | · | · | · |
| [GetScreenDPIScale](#getscreendpiscale) | ✓ | ✓ | · | · | · |
| [GetScreenHeight](#getscreenheight) | ✓ | ✓ | · | · | · |
| [GetScreenWidth](#getscreenwidth) | ✓ | ✓ | · | · | · |

### GetDefaultScale

**Versions:** Forever, Retail `[FR---]`

```lua
scale = GetDefaultScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetPhysicalScreenSize

**Versions:** Forever, Retail `[FR---]`

```lua
sizeX, sizeY = GetPhysicalScreenSize()
```

| Return | Type | Notes |
|---|---|---|
| `sizeX` | `number` |  |
| `sizeY` | `number` |  |

### GetScreenDPIScale

**Versions:** Forever, Retail `[FR---]`

```lua
scale = GetScreenDPIScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetScreenHeight

**Versions:** Forever, Retail `[FR---]`

```lua
height = GetScreenHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### GetScreenWidth

**Versions:** Forever, Retail `[FR---]`

```lua
width = GetScreenWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `number` |  |
