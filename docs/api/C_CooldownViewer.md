# C_CooldownViewer

- **Present in:** all flavors
- **Namespace:** `C_CooldownViewer` (functions are called as `C_CooldownViewer.Name(...)`)
- **Blizzard system name(s):** CooldownViewer
- **Source file(s):** `CooldownViewerDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCooldownViewerCategorySet](#c_cooldownviewergetcooldownviewercategoryset) | ✓ | ✓ | ✓ | ✓ |
| [GetCooldownViewerCooldownInfo](#c_cooldownviewergetcooldownviewercooldowninfo) | ✓ | ✓ | ✓ | ✓ |
| [GetGroupBuffItems](#c_cooldownviewergetgroupbuffitems) | ✓ | · | · | · |
| [GetLayoutData](#c_cooldownviewergetlayoutdata) | ✓ | ✓ | ✓ | ✓ |
| [GetValidAlertTypes](#c_cooldownviewergetvalidalerttypes) | ✓ | ✓ | ✓ | ✓ |
| [IsCooldownViewerAvailable](#c_cooldownvieweriscooldownvieweravailable) | ✓ | ✓ | ✓ | ✓ |
| [SetLayoutData](#c_cooldownviewersetlayoutdata) | ✓ | ✓ | ✓ | ✓ |

### C_CooldownViewer.GetCooldownViewerCategorySet

**Versions:** all flavors `[RETM]`

```lua
cooldownIDs = C_CooldownViewer.GetCooldownViewerCategorySet(category, allowUnlearned)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`CooldownViewerCategory`](CooldownViewerConstants.md#cooldownviewercategory) |  |
| `allowUnlearned` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `cooldownIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.GetCooldownViewerCooldownInfo

**Versions:** all flavors `[RETM]`

```lua
cooldownInfo = C_CooldownViewer.GetCooldownViewerCooldownInfo(cooldownID)
```

| Argument | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `cooldownInfo` | [`CooldownViewerCooldown`](#cooldownviewercooldown) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.GetGroupBuffItems

**Versions:** Retail `[R---]`

```lua
groupBuffItems = C_CooldownViewer.GetGroupBuffItems()
```

| Return | Type | Notes |
|---|---|---|
| `groupBuffItems` | [`GroupBuffItem[]`](#groupbuffitem) |  |

### C_CooldownViewer.GetLayoutData

**Versions:** all flavors `[RETM]`

```lua
data = C_CooldownViewer.GetLayoutData()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `cstring` |  |

### C_CooldownViewer.GetValidAlertTypes

**Versions:** all flavors `[RETM]`

```lua
validAlertTypes = C_CooldownViewer.GetValidAlertTypes(cooldownID)
```

| Argument | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `validAlertTypes` | [`CooldownViewerAlertEventType[]`](CooldownViewerConstants.md#cooldownvieweralerteventtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CooldownViewer.IsCooldownViewerAvailable

**Versions:** all flavors `[RETM]`

```lua
isAvailable, failureReason = C_CooldownViewer.IsCooldownViewerAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |
| `failureReason` | `string` |  |

### C_CooldownViewer.SetLayoutData

**Versions:** all flavors `[RETM]`

```lua
C_CooldownViewer.SetLayoutData(data)
```

| Argument | Type | Notes |
|---|---|---|
| `data` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [COOLDOWN_VIEWER_DATA_LOADED](#cooldown_viewer_data_loaded) | ✓ | ✓ | ✓ | ✓ |
| [COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED](#cooldown_viewer_spell_override_updated) | ✓ | ✓ | ✓ | ✓ |
| [COOLDOWN_VIEWER_TABLE_HOTFIXED](#cooldown_viewer_table_hotfixed) | ✓ | ✓ | ✓ | ✓ |

### COOLDOWN_VIEWER_DATA_LOADED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### COOLDOWN_VIEWER_SPELL_OVERRIDE_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `baseSpellID` | `number` | The base spell that is either being overridden or losing its override spell. |
| `overrideSpellID` | `number?` | The spell overriding the base spell. A nil value indicates that the override spell is being removed from the base spell. |

Flags: `SynchronousEvent`

### COOLDOWN_VIEWER_TABLE_HOTFIXED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CooldownViewerCooldown

*Structure* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |
| `spellID` | `number?` |  |
| `spellCategoryID` | `number?` |  |
| `overrideSpellID` | `number?` |  |
| `overrideTooltipSpellID` | `number?` |  |
| `equipSlot` | `luaIndex?` |  |
| `buffSlot` | `luaIndex?` |  |
| `linkedSpellIDs` | `number[]` |  |
| `selfAura` | `bool` |  |
| `hasAura` | `bool` |  |
| `charges` | `bool` |  |
| `isKnown` | `bool` |  |
| `isInvisible` | `bool` |  |
| `flags` | [`CooldownSetSpellFlags`](CooldownViewerConstants.md#cooldownsetspellflags) |  |
| `category` | [`CooldownViewerCategory`](CooldownViewerConstants.md#cooldownviewercategory) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `cooldownID` | `number` |  |
| `spellID` | `number` |  |
| `overrideSpellID` | `number?` |  |
| `overrideTooltipSpellID` | `number?` |  |
| `linkedSpellIDs` | `number[]` |  |
| `selfAura` | `bool` |  |
| `hasAura` | `bool` |  |
| `charges` | `bool` |  |
| `isKnown` | `bool` |  |
| `flags` | [`CooldownSetSpellFlags`](CooldownViewerConstants.md#cooldownsetspellflags) |  |
| `category` | [`CooldownViewerCategory`](CooldownViewerConstants.md#cooldownviewercategory) |  |

### GroupBuffItem

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `name` | `cstring` |  |
| `iconID` | `fileID` |  |
| `flags` | [`GroupBuffItemFlags`](CooldownViewerConstants.md#groupbuffitemflags) |  |
| `isKnown` | `bool` |  |
