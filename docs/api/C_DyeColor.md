# C_DyeColor

- **Present in:** all flavors
- **Namespace:** `C_DyeColor` (functions are called as `C_DyeColor.Name(...)`)
- **Blizzard system name(s):** DyeColorInfo
- **Source file(s):** `DyeColorInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllDyeColorCategories](#c_dyecolorgetalldyecolorcategories) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllDyeColors](#c_dyecolorgetalldyecolors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDyeColorCategoryInfo](#c_dyecolorgetdyecolorcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDyeColorForItem](#c_dyecolorgetdyecolorforitem) | · | · | ✓ | ✓ | ✓ |
| [GetDyeColorForItemLocation](#c_dyecolorgetdyecolorforitemlocation) | · | · | ✓ | ✓ | ✓ |
| [GetDyeColorInfo](#c_dyecolorgetdyecolorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDyeColorsForItem](#c_dyecolorgetdyecolorsforitem) | ✓ | ✓ | · | · | · |
| [GetDyeColorsForItemLocation](#c_dyecolorgetdyecolorsforitemlocation) | ✓ | ✓ | · | · | · |
| [GetDyeColorsInCategory](#c_dyecolorgetdyecolorsincategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDyeColorOwned](#c_dyecolorisdyecolorowned) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_DyeColor.GetAllDyeColorCategories

**Versions:** all flavors `[FRETM]`

```lua
dyeColorCategoryIDs = C_DyeColor.GetAllDyeColorCategories()
```

| Return | Type | Notes |
|---|---|---|
| `dyeColorCategoryIDs` | `number[]` |  |

### C_DyeColor.GetAllDyeColors

**Versions:** all flavors `[FRETM]`

```lua
dyeColorIDs = C_DyeColor.GetAllDyeColors(ownedColorsOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedColorsOnly` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
dyeColorCategoryInfo = C_DyeColor.GetDyeColorCategoryInfo(dyeColorCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorCategoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorCategoryInfo` | [`DyeColorCategoryDisplayInfo?`](DyeColorInfoShared.md#dyecolorcategorydisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorForItem

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
dyeColorID = C_DyeColor.GetDyeColorForItem(itemLinkOrID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrID` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorID` | `number?` |  |

### C_DyeColor.GetDyeColorForItemLocation

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
dyeColorID = C_DyeColor.GetDyeColorForItemLocation(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorID` | `number?` |  |

### C_DyeColor.GetDyeColorInfo

**Versions:** all flavors `[FRETM]`

```lua
dyeColorInfo = C_DyeColor.GetDyeColorInfo(dyeColorID)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorInfo` | [`DyeColorDisplayInfo?`](DyeColorInfoShared.md#dyecolordisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsForItem

**Versions:** Forever, Retail `[FR---]`

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsForItem(itemLinkOrID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLinkOrID` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsForItemLocation

**Versions:** Forever, Retail `[FR---]`

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsForItemLocation(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.GetDyeColorsInCategory

**Versions:** all flavors `[FRETM]`

```lua
dyeColorIDs = C_DyeColor.GetDyeColorsInCategory(dyeColorCategory, ownedColorsOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `dyeColorCategory` | `number` |  |
| `ownedColorsOnly` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `dyeColorIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DyeColor.IsDyeColorOwned

**Versions:** all flavors `[FRETM]`

```lua
isOwned = C_DyeColor.IsDyeColorOwned(dyeColorID)
```

> True if the player owns any of the consumable item used to apply the specified dye

| Argument | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isOwned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DYE_COLOR_CATEGORY_UPDATED](#dye_color_category_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DYE_COLOR_UPDATED](#dye_color_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DYE_COLOR_CATEGORY_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `dyeColorCategoryID` | `number` |  |

Flags: `SynchronousEvent`

### DYE_COLOR_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |

Flags: `SynchronousEvent`
