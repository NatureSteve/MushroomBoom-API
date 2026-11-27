# C_GlyphInfo

- **Present in:** all flavors
- **Namespace:** `C_GlyphInfo` (functions are called as `C_GlyphInfo.Name(...)`)
- **Blizzard system name(s):** GlyphInfo
- **Source file(s):** `GlyphInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetGlyphInfoByID](#c_glyphinfogetglyphinfobyid) | · | · | · | · | ✓ |
| [GetGlyphLink](#c_glyphinfogetglyphlink) | · | · | · | · | ✓ |

### C_GlyphInfo.GetGlyphInfoByID

**Versions:** MoP `[----M]`

```lua
name, glyphType, isKnown, icon, spellID, link = C_GlyphInfo.GetGlyphInfoByID(glyphID)
```

| Argument | Type | Notes |
|---|---|---|
| `glyphID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `glyphType` | `number` |  |
| `isKnown` | `bool` |  |
| `icon` | `number` |  |
| `spellID` | `number` |  |
| `link` | `string` |  |

Flags: `MayReturnNothing`

### C_GlyphInfo.GetGlyphLink

**Versions:** MoP `[----M]`

```lua
link = C_GlyphInfo.GetGlyphLink(glyphIndex, glyphID)
```

| Argument | Type | Notes |
|---|---|---|
| `glyphIndex` | `luaIndex` |  |
| `glyphID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `stringView` |  |

Flags: `MayReturnNothing`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVATE_GLYPH](#activate_glyph) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CANCEL_GLYPH_CAST](#cancel_glyph_cast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLYPH_ADDED](#glyph_added) | · | · | ✓ | ✓ | ✓ |
| [GLYPH_REMOVED](#glyph_removed) | · | · | ✓ | ✓ | ✓ |
| [GLYPH_UPDATED](#glyph_updated) | · | · | ✓ | ✓ | ✓ |
| [USE_GLYPH](#use_glyph) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACTIVATE_GLYPH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent`

### CANCEL_GLYPH_CAST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GLYPH_ADDED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `glyphSlot` | `number` |  |

Flags: `SynchronousEvent`

### GLYPH_REMOVED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `glyphSlot` | `number` |  |

Flags: `SynchronousEvent`

### GLYPH_UPDATED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `glyphSlot` | `number` |  |

Flags: `SynchronousEvent`

### USE_GLYPH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SynchronousEvent`
