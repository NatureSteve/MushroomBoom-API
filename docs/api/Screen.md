# Screen

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Screen
- **Source file(s):** `ScreenDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetDefaultScale](#getdefaultscale) | ✓ | · | · | · |
| [GetPhysicalScreenSize](#getphysicalscreensize) | ✓ | · | · | · |
| [GetScreenDPIScale](#getscreendpiscale) | ✓ | · | · | · |
| [GetScreenHeight](#getscreenheight) | ✓ | · | · | · |
| [GetScreenWidth](#getscreenwidth) | ✓ | · | · | · |

### GetDefaultScale

**Versions:** Retail `[R---]`

```lua
scale = GetDefaultScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetPhysicalScreenSize

**Versions:** Retail `[R---]`

```lua
sizeX, sizeY = GetPhysicalScreenSize()
```

| Return | Type | Notes |
|---|---|---|
| `sizeX` | `number` |  |
| `sizeY` | `number` |  |

### GetScreenDPIScale

**Versions:** Retail `[R---]`

```lua
scale = GetScreenDPIScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetScreenHeight

**Versions:** Retail `[R---]`

```lua
height = GetScreenHeight()
```

| Return | Type | Notes |
|---|---|---|
| `height` | `number` |  |

### GetScreenWidth

**Versions:** Retail `[R---]`

```lua
width = GetScreenWidth()
```

| Return | Type | Notes |
|---|---|---|
| `width` | `number` |  |
