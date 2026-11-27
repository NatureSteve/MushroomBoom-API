# Font

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Font
- **Source file(s):** `FontDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateFontFamily](#createfontfamily) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFontInfo](#getfontinfo) | ✓ | ✓ | · | · | · |
| [GetFonts](#getfonts) | ✓ | ✓ | · | · | · |

### CreateFontFamily

**Versions:** all flavors `[FRETM]`

```lua
fontFamily = CreateFontFamily(name, members)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `members` | [`CreateFontFamilyMemberInfo[]`](#createfontfamilymemberinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `fontFamily` | `SimpleFont` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFontInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = GetFontInfo(fontObject)
```

| Argument | Type | Notes |
|---|---|---|
| `fontObject` | `SimpleFont` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`FontScriptInfo?`](#fontscriptinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFonts

**Versions:** Forever, Retail `[FR---]`

```lua
fontNames = GetFonts()
```

| Return | Type | Notes |
|---|---|---|
| `fontNames` | `cstring[]` |  |

## Types (enums, structures, constants)

### CreateFontFamilyMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `alphabet` | `FontAlphabet` |  |
| `file` | `cstring` |  |
| `height` | `uiFontHeight` |  |
| `flags` | `TBFFlags` |  |

### FontScriptInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |
| `height` | `number` |  |
| `outline` | `string` |  |
| `shadow` | [`FontScriptShadowInfo?`](#fontscriptshadowinfo) |  |
| `fontObject` | `SimpleFont` |  |
| `canBeUserScaled` | `bool` |  |

### FontScriptShadowInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `color` | `colorRGBA (ColorMixin)` |  |
| `x` | `number` |  |
| `y` | `number` |  |
