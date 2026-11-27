# SimpleVectorGraphicsAPI

- **Present in:** Forever, Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleVectorGraphicsAPI
- **Source file(s):** `SimpleVectorGraphicsAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearSVG](#objclearsvg) | ✓ | ✓ | · | · | · |
| [GetSVGFileID](#objgetsvgfileid) | ✓ | ✓ | · | · | · |
| [HasSVG](#objhassvg) | ✓ | ✓ | · | · | · |
| [SetSVG](#objsetsvg) | ✓ | ✓ | · | · | · |

### ClearSVG

**Versions:** Forever, Retail `[FR---]`

```lua
obj:ClearSVG()
```

### GetSVGFileID

**Versions:** Forever, Retail `[FR---]`

```lua
svgFile = obj:GetSVGFileID()
```

| Return | Type | Notes |
|---|---|---|
| `svgFile` | `fileID` |  |

### HasSVG

**Versions:** Forever, Retail `[FR---]`

```lua
hasSVG = obj:HasSVG()
```

| Return | Type | Notes |
|---|---|---|
| `hasSVG` | `bool` |  |

### SetSVG

**Versions:** Forever, Retail `[FR---]`

```lua
success = obj:SetSVG(svgAsset)
```

| Argument | Type | Notes |
|---|---|---|
| `svgAsset` | `FileAsset` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
