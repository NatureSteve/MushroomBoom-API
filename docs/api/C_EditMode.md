# C_EditMode

- **Present in:** all flavors
- **Namespace:** `C_EditMode` (functions are called as `C_EditMode.Name(...)`)
- **Blizzard system name(s):** EditModeManager
- **Source file(s):** `EditModeManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ConvertLayoutInfoToString](#c_editmodeconvertlayoutinfotostring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConvertStringToLayoutInfo](#c_editmodeconvertstringtolayoutinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAccountSettings](#c_editmodegetaccountsettings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEditModeDefaultLayout](#c_editmodegeteditmodedefaultlayout) | ✓ | ✓ | · | · | · |
| [GetLayouts](#c_editmodegetlayouts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidLayoutName](#c_editmodeisvalidlayoutname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnEditModeExit](#c_editmodeoneditmodeexit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnLayoutAdded](#c_editmodeonlayoutadded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnLayoutDeleted](#c_editmodeonlayoutdeleted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SaveLayouts](#c_editmodesavelayouts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAccountSetting](#c_editmodesetaccountsetting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetActiveLayout](#c_editmodesetactivelayout) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EditMode.ConvertLayoutInfoToString

**Versions:** all flavors `[FRETM]`

```lua
layoutInfoAsString = C_EditMode.ConvertLayoutInfoToString(layoutInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayoutInfo`](#editmodelayoutinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `layoutInfoAsString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.ConvertStringToLayoutInfo

**Versions:** all flavors `[FRETM]`

```lua
layoutInfo = C_EditMode.ConvertStringToLayoutInfo(layoutInfoAsString)
```

| Argument | Type | Notes |
|---|---|---|
| `layoutInfoAsString` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayoutInfo`](#editmodelayoutinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_EditMode.GetAccountSettings

**Versions:** all flavors `[FRETM]`

```lua
accountSettings = C_EditMode.GetAccountSettings()
```

| Return | Type | Notes |
|---|---|---|
| `accountSettings` | [`EditModeSettingInfo[]`](#editmodesettinginfo) |  |

### C_EditMode.GetEditModeDefaultLayout

**Versions:** Forever, Retail `[FR---]`

```lua
defaultLayout = C_EditMode.GetEditModeDefaultLayout()
```

| Return | Type | Notes |
|---|---|---|
| `defaultLayout` | `number` |  |

### C_EditMode.GetLayouts

**Versions:** all flavors `[FRETM]`

```lua
layoutInfo = C_EditMode.GetLayouts()
```

| Return | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayouts`](#editmodelayouts) |  |

### C_EditMode.IsValidLayoutName

**Versions:** all flavors `[FRETM]`

```lua
isApproved = C_EditMode.IsValidLayoutName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.OnEditModeExit

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.OnEditModeExit()
```

### C_EditMode.OnLayoutAdded

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.OnLayoutAdded(addedLayoutIndex, activateNewLayout, isLayoutImported)
```

| Argument | Type | Notes |
|---|---|---|
| `addedLayoutIndex` | `luaIndex` |  |
| `activateNewLayout` | `bool` |  |
| `isLayoutImported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.OnLayoutDeleted

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.OnLayoutDeleted(deletedLayoutIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `deletedLayoutIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SaveLayouts

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.SaveLayouts(saveInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `saveInfo` | [`EditModeLayouts`](#editmodelayouts) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SetAccountSetting

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.SetAccountSetting(setting, value)
```

| Argument | Type | Notes |
|---|---|---|
| `setting` | [`EditModeAccountSetting`](EditModeManagerConstants.md#editmodeaccountsetting) |  |
| `value` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_EditMode.SetActiveLayout

**Versions:** all flavors `[FRETM]`

```lua
C_EditMode.SetActiveLayout(activeLayout)
```

| Argument | Type | Notes |
|---|---|---|
| `activeLayout` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [EDIT_MODE_LAYOUTS_UPDATED](#edit_mode_layouts_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### EDIT_MODE_LAYOUTS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `layoutInfo` | [`EditModeLayouts`](#editmodelayouts) |  |
| `reconcileLayouts` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EditModeAnchorInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `point` | `FramePoint` |  |
| `relativeTo` | `string` |  |
| `relativePoint` | `FramePoint` |  |
| `offsetX` | `number` |  |
| `offsetY` | `number` |  |

### EditModeLayoutInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `layoutName` | `string` |  |
| `layoutType` | [`EditModeLayoutType`](EditModeManagerConstants.md#editmodelayouttype) |  |
| `interfaceStyle` | [`InputDeviceInterfaceType?`](InputConstants.md#inputdeviceinterfacetype) |  |
| `systems` | [`EditModeSystemInfo[]`](#editmodesysteminfo) |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `layoutName` | `string` |  |
| `layoutType` | [`EditModeLayoutType`](EditModeManagerConstants.md#editmodelayouttype) |  |
| `systems` | [`EditModeSystemInfo[]`](#editmodesysteminfo) |  |

### EditModeLayouts

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `layouts` | [`EditModeLayoutInfo[]`](#editmodelayoutinfo) |  |
| `activeLayout` | `luaIndex` |  |

### EditModeSettingInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `setting` | `number` |  |
| `value` | `number` |  |

### EditModeSystemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `system` | [`EditModeSystem`](EditModeManagerConstants.md#editmodesystem) |  |
| `systemIndex` | `luaIndex?` |  |
| `anchorInfo` | [`EditModeAnchorInfo`](#editmodeanchorinfo) |  |
| `anchorInfo2` | [`EditModeAnchorInfo?`](#editmodeanchorinfo) |  |
| `settings` | [`EditModeSettingInfo[]`](#editmodesettinginfo) |  |
| `isInDefaultPosition` | `bool` |  |
