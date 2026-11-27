# C_HouseEditor

- **Present in:** all flavors
- **Namespace:** `C_HouseEditor` (functions are called as `C_HouseEditor.Name(...)`)
- **Blizzard system name(s):** HouseEditorUI
- **Source file(s):** `HouseEditorUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActivateHouseEditorMode](#c_houseeditoractivatehouseeditormode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnterHouseEditor](#c_houseeditorenterhouseeditor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveHouseEditorMode](#c_houseeditorgetactivehouseeditormode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseEditorAvailability](#c_houseeditorgethouseeditoravailability) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseEditorModeAvailability](#c_houseeditorgethouseeditormodeavailability) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHouseEditorPlayerType](#c_houseeditorgethouseeditorplayertype) | ✓ | ✓ | · | · | · |
| [IsHouseEditorActive](#c_houseeditorishouseeditoractive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseEditorModeActive](#c_houseeditorishouseeditormodeactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseEditorStatusAvailable](#c_houseeditorishouseeditorstatusavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LeaveHouseEditor](#c_houseeditorleavehouseeditor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HouseEditor.ActivateHouseEditorMode

**Versions:** all flavors `[FRETM]`

```lua
result = C_HouseEditor.ActivateHouseEditorMode(editMode)
```

> Attempts switch the House Editor to a specific House Editor mode

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) | The initial result of the attempt to activate the mode; If Success, mode is either already active, or we've succesfully started making required requests to server; Listen for MODE_CHANGED or MODE_CHANGE_FAILURE events for ultimate end result after server calls |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.EnterHouseEditor

**Versions:** all flavors `[FRETM]`

```lua
result = C_HouseEditor.EnterHouseEditor()
```

> Attempts to open the House Editor to the default House Editor mode

| Return | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) | The initial result of the attempt to open the Editor; If Success, Editor is either already active, or we've succesfully started making required requests to server; Listen for MODE_CHANGED or MODE_CHANGE_FAILURE events for ultimate end result after server calls |

### C_HouseEditor.GetActiveHouseEditorMode

**Versions:** all flavors `[FRETM]`

```lua
editMode = C_HouseEditor.GetActiveHouseEditorMode()
```

| Return | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

### C_HouseEditor.GetHouseEditorAvailability

**Versions:** all flavors `[FRETM]`

```lua
result = C_HouseEditor.GetHouseEditorAvailability()
```

> Returns the availability state of the House Editor overall

| Return | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

### C_HouseEditor.GetHouseEditorModeAvailability

**Versions:** all flavors `[FRETM]`

```lua
result = C_HouseEditor.GetHouseEditorModeAvailability(editMode)
```

> Returns the availability of a specific House Editor mode

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.GetHouseEditorPlayerType

**Versions:** Forever, Retail `[FR---]`

```lua
playerType = C_HouseEditor.GetHouseEditorPlayerType()
```

| Return | Type | Notes |
|---|---|---|
| `playerType` | [`HouseEditorPlayerType`](#houseeditorplayertype) |  |

### C_HouseEditor.IsHouseEditorActive

**Versions:** all flavors `[FRETM]`

```lua
isEditorActive = C_HouseEditor.IsHouseEditorActive()
```

> Returns whether the House Editor is active, in any mode

| Return | Type | Notes |
|---|---|---|
| `isEditorActive` | `bool` |  |

### C_HouseEditor.IsHouseEditorModeActive

**Versions:** all flavors `[FRETM]`

```lua
isModeActive = C_HouseEditor.IsHouseEditorModeActive(editMode)
```

> Returns whether the specific House Editor mode is active

| Argument | Type | Notes |
|---|---|---|
| `editMode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

| Return | Type | Notes |
|---|---|---|
| `isModeActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HouseEditor.IsHouseEditorStatusAvailable

**Versions:** all flavors `[FRETM]`

```lua
editorStatusAvailable = C_HouseEditor.IsHouseEditorStatusAvailable()
```

> Returns true if the HouseEditor currently able process mode availability and switching; May be false if not in a house or plot, or while waiting to get house settings back from the server

| Return | Type | Notes |
|---|---|---|
| `editorStatusAvailable` | `bool` |  |

### C_HouseEditor.LeaveHouseEditor

**Versions:** all flavors `[FRETM]`

```lua
C_HouseEditor.LeaveHouseEditor()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSE_EDITOR_AVAILABILITY_CHANGED](#house_editor_availability_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_EDITOR_MODE_CHANGED](#house_editor_mode_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_EDITOR_MODE_CHANGE_FAILURE](#house_editor_mode_change_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSE_EDITOR_AVAILABILITY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSE_EDITOR_MODE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `currentEditMode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

Flags: `SynchronousEvent`

### HOUSE_EDITOR_MODE_CHANGE_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HouseEditorPlayerType

Lua: `Enum.HouseEditorPlayerType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Owner` | 1 |
| `Visitor` | 2 |
