# C_UIWidgetManager

- **Present in:** all flavors
- **Namespace:** `C_UIWidgetManager` (functions are called as `C_UIWidgetManager.Name(...)`)
- **Blizzard system name(s):** UIWidgetManager
- **Source file(s):** `UIWidgetManagerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllWidgetsBySetID](#c_uiwidgetmanagergetallwidgetsbysetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBelowMinimapWidgetSetID](#c_uiwidgetmanagergetbelowminimapwidgetsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBulletTextListWidgetVisualizationInfo](#c_uiwidgetmanagergetbullettextlistwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetButtonHeaderWidgetVisualizationInfo](#c_uiwidgetmanagergetbuttonheaderwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCaptureBarWidgetVisualizationInfo](#c_uiwidgetmanagergetcapturebarwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCaptureZoneVisualizationInfo](#c_uiwidgetmanagergetcapturezonevisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDiscreteProgressStepsVisualizationInfo](#c_uiwidgetmanagergetdiscreteprogressstepsvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDoubleIconAndTextWidgetVisualizationInfo](#c_uiwidgetmanagergetdoubleiconandtextwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDoubleStateIconRowVisualizationInfo](#c_uiwidgetmanagergetdoublestateiconrowvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDoubleStatusBarWidgetVisualizationInfo](#c_uiwidgetmanagergetdoublestatusbarwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFillUpFramesWidgetVisualizationInfo](#c_uiwidgetmanagergetfillupframeswidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHorizontalCurrenciesWidgetVisualizationInfo](#c_uiwidgetmanagergethorizontalcurrencieswidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIconAndTextWidgetVisualizationInfo](#c_uiwidgetmanagergeticonandtextwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIconTextAndBackgroundWidgetVisualizationInfo](#c_uiwidgetmanagergeticontextandbackgroundwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIconTextAndCurrenciesWidgetVisualizationInfo](#c_uiwidgetmanagergeticontextandcurrencieswidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemDisplayVisualizationInfo](#c_uiwidgetmanagergetitemdisplayvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapPinAnimationWidgetVisualizationInfo](#c_uiwidgetmanagergetmappinanimationwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetObjectiveTrackerWidgetSetID](#c_uiwidgetmanagergetobjectivetrackerwidgetsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPowerBarWidgetSetID](#c_uiwidgetmanagergetpowerbarwidgetsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPreyHuntProgressWidgetVisualizationInfo](#c_uiwidgetmanagergetpreyhuntprogresswidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo](#c_uiwidgetmanagergetscenarioheadercurrenciesandbackgroundwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioHeaderDelvesWidgetVisualizationInfo](#c_uiwidgetmanagergetscenarioheaderdelveswidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScenarioHeaderTimerWidgetVisualizationInfo](#c_uiwidgetmanagergetscenarioheadertimerwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpacerVisualizationInfo](#c_uiwidgetmanagergetspacervisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellDisplayVisualizationInfo](#c_uiwidgetmanagergetspelldisplayvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStackedResourceTrackerWidgetVisualizationInfo](#c_uiwidgetmanagergetstackedresourcetrackerwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStatusBarWidgetVisualizationInfo](#c_uiwidgetmanagergetstatusbarwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextColumnRowVisualizationInfo](#c_uiwidgetmanagergettextcolumnrowvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextWithStateWidgetVisualizationInfo](#c_uiwidgetmanagergettextwithstatewidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextWithSubtextWidgetVisualizationInfo](#c_uiwidgetmanagergettextwithsubtextwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextureAndTextRowVisualizationInfo](#c_uiwidgetmanagergettextureandtextrowvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextureAndTextVisualizationInfo](#c_uiwidgetmanagergettextureandtextvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTextureWithAnimationVisualizationInfo](#c_uiwidgetmanagergettexturewithanimationvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTopCenterWidgetSetID](#c_uiwidgetmanagergettopcenterwidgetsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTugOfWarWidgetVisualizationInfo](#c_uiwidgetmanagergettugofwarwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUnitPowerBarWidgetVisualizationInfo](#c_uiwidgetmanagergetunitpowerbarwidgetvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWidgetSetInfo](#c_uiwidgetmanagergetwidgetsetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetZoneControlVisualizationInfo](#c_uiwidgetmanagergetzonecontrolvisualizationinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RegisterUnitForWidgetUpdates](#c_uiwidgetmanagerregisterunitforwidgetupdates) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetProcessingUnit](#c_uiwidgetmanagersetprocessingunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetProcessingUnitGuid](#c_uiwidgetmanagersetprocessingunitguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnregisterUnitForWidgetUpdates](#c_uiwidgetmanagerunregisterunitforwidgetupdates) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_UIWidgetManager.GetAllWidgetsBySetID

**Versions:** all flavors `[FRETM]`

```lua
widgets = C_UIWidgetManager.GetAllWidgetsBySetID(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgets` | [`UIWidgetInfo[]`](#uiwidgetinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetBelowMinimapWidgetSetID

**Versions:** all flavors `[FRETM]`

```lua
setID = C_UIWidgetManager.GetBelowMinimapWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetBulletTextListWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`BulletTextListWidgetVisualizationInfo?`](#bullettextlistwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetButtonHeaderWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ButtonHeaderWidgetVisualizationInfo?`](#buttonheaderwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetCaptureBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`CaptureBarWidgetVisualizationInfo?`](#capturebarwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetCaptureZoneVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetCaptureZoneVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`CaptureZoneVisualizationInfo?`](#capturezonevisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetDiscreteProgressStepsVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DiscreteProgressStepsVisualizationInfo?`](#discreteprogressstepsvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetDoubleIconAndTextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleIconAndTextWidgetVisualizationInfo?`](#doubleiconandtextwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetDoubleStateIconRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleStateIconRowVisualizationInfo?`](#doublestateiconrowvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetDoubleStatusBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`DoubleStatusBarWidgetVisualizationInfo?`](#doublestatusbarwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetFillUpFramesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`FillUpFramesWidgetVisualizationInfo?`](#fillupframeswidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetHorizontalCurrenciesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`HorizontalCurrenciesWidgetVisualizationInfo?`](#horizontalcurrencieswidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetIconAndTextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconAndTextWidgetVisualizationInfo?`](#iconandtextwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetIconTextAndBackgroundWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconTextAndBackgroundWidgetVisualizationInfo?`](#icontextandbackgroundwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetIconTextAndCurrenciesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`IconTextAndCurrenciesWidgetVisualizationInfo?`](#icontextandcurrencieswidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetItemDisplayVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetItemDisplayVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ItemDisplayVisualizationInfo?`](#itemdisplayvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetMapPinAnimationWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`MapPinAnimationWidgetVisualizationInfo?`](#mappinanimationwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetObjectiveTrackerWidgetSetID

**Versions:** all flavors `[FRETM]`

```lua
setID = C_UIWidgetManager.GetObjectiveTrackerWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetPowerBarWidgetSetID

**Versions:** all flavors `[FRETM]`

```lua
setID = C_UIWidgetManager.GetPowerBarWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetPreyHuntProgressWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`PreyHuntProgressWidgetVisualizationInfo?`](#preyhuntprogresswidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo?`](#scenarioheadercurrenciesandbackgroundwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetScenarioHeaderDelvesWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderDelvesWidgetVisualizationInfo?`](#scenarioheaderdelveswidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetScenarioHeaderTimerWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ScenarioHeaderTimerWidgetVisualizationInfo?`](#scenarioheadertimerwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetSpacerVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetSpacerVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`SpacerVisualizationInfo?`](#spacervisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetSpellDisplayVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetSpellDisplayVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`SpellDisplayVisualizationInfo?`](#spelldisplayvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetStackedResourceTrackerWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`StackedResourceTrackerWidgetVisualizationInfo?`](#stackedresourcetrackerwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetStatusBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`StatusBarWidgetVisualizationInfo?`](#statusbarwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextColumnRowVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextColumnRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextColumnRowVisualizationInfo?`](#textcolumnrowvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextWithStateWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextWithStateWidgetVisualizationInfo?`](#textwithstatewidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextWithSubtextWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextWithSubtextWidgetVisualizationInfo?`](#textwithsubtextwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextureAndTextRowVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureAndTextRowVisualizationInfo?`](#textureandtextrowvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureAndTextVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextureAndTextVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureAndTextVisualizationInfo?`](#textureandtextvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTextureWithAnimationVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TextureWithAnimationVisualizationInfo?`](#texturewithanimationvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetTopCenterWidgetSetID

**Versions:** all flavors `[FRETM]`

```lua
setID = C_UIWidgetManager.GetTopCenterWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

### C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetTugOfWarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`TugOfWarWidgetVisualizationInfo?`](#tugofwarwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetUnitPowerBarWidgetVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`UnitPowerBarWidgetVisualizationInfo?`](#unitpowerbarwidgetvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetWidgetSetInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetSetInfo = C_UIWidgetManager.GetWidgetSetInfo(widgetSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetSetInfo` | [`UIWidgetSetInfo`](#uiwidgetsetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.GetZoneControlVisualizationInfo

**Versions:** all flavors `[FRETM]`

```lua
widgetInfo = C_UIWidgetManager.GetZoneControlVisualizationInfo(widgetID)
```

| Argument | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `widgetInfo` | [`ZoneControlVisualizationInfo?`](#zonecontrolvisualizationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.RegisterUnitForWidgetUpdates

**Versions:** all flavors `[FRETM]`

```lua
C_UIWidgetManager.RegisterUnitForWidgetUpdates(unitToken, isGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `isGuid` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.SetProcessingUnit

**Versions:** all flavors `[FRETM]`

```lua
C_UIWidgetManager.SetProcessingUnit(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.SetProcessingUnitGuid

**Versions:** all flavors `[FRETM]`

```lua
C_UIWidgetManager.SetProcessingUnitGuid(unit?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `WOWGUID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_UIWidgetManager.UnregisterUnitForWidgetUpdates

**Versions:** all flavors `[FRETM]`

```lua
C_UIWidgetManager.UnregisterUnitForWidgetUpdates(unitToken, isGuid)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `string` |  |
| `isGuid` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [UPDATE_ALL_UI_WIDGETS](#update_all_ui_widgets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_UI_WIDGET](#update_ui_widget) | ✓ | ✓ | ✓ | ✓ | ✓ |

### UPDATE_ALL_UI_WIDGETS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_UI_WIDGET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `widgetInfo` | [`UIWidgetInfo`](#uiwidgetinfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### BulletTextListWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `lines` | `string[]` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ButtonHeaderWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `headerText` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `buttons` | [`UIWidgetSpellButtonInfo[]`](#uiwidgetspellbuttoninfo) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### CaptureBarWidgetFillDirectionType

Lua: `Enum.CaptureBarWidgetFillDirectionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `RightToLeft` | 0 |
| `LeftToRight` | 1 |

### CaptureBarWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `barValue` | `number` |  |
| `barMinValue` | `number` |  |
| `barMaxValue` | `number` |  |
| `neutralZoneSize` | `number` |  |
| `neutralZoneCenter` | `number` |  |
| `tooltip` | `string` |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#widgetglowanimtype) |  |
| `fillDirectionType` | [`CaptureBarWidgetFillDirectionType`](#capturebarwidgetfilldirectiontype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### CaptureZoneVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `mode` | [`ZoneControlMode`](#zonecontrolmode) |  |
| `leadingEdgeType` | [`ZoneControlLeadingEdgeType`](#zonecontrolleadingedgetype) |  |
| `dangerFlashType` | [`ZoneControlDangerFlashType`](#zonecontroldangerflashtype) |  |
| `zoneInfo` | [`ZoneEntry`](#zoneentry) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DiscreteProgressStepsVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `tooltip` | `string` |  |
| `progressMin` | `number` |  |
| `progressMax` | `number` |  |
| `progressVal` | `number` |  |
| `numSteps` | `number` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleIconAndTextWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `label` | `string` |  |
| `leftText` | `string` |  |
| `leftTooltip` | `string` |  |
| `rightText` | `string` |  |
| `rightTooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleStateIconRowVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `leftIcons` | [`UIWidgetStateIconInfo[]`](#uiwidgetstateiconinfo) |  |
| `rightIcons` | [`UIWidgetStateIconInfo[]`](#uiwidgetstateiconinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### DoubleStatusBarWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `leftBarMin` | `number` |  |
| `leftBarMax` | `number` |  |
| `leftBarValue` | `number` |  |
| `leftBarTooltip` | `string` |  |
| `rightBarMin` | `number` |  |
| `rightBarMax` | `number` |  |
| `rightBarValue` | `number` |  |
| `rightBarTooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#statusbarvaluetexttype) |  |
| `text` | `string` |  |
| `leftBarTooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `rightBarTooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#uiwidgetmotiontype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### FillUpFramesWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `fillMin` | `number` |  |
| `fillMax` | `number` |  |
| `fillValue` | `number` |  |
| `numTotalFrames` | `number` |  |
| `numFullFrames` | `number` |  |
| `pulseFillingFrame` | `bool` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### HorizontalCurrenciesWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `currencies` | [`UIWidgetCurrencyInfo[]`](#uiwidgetcurrencyinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconAndTextShiftTextType

Lua: `Enum.IconAndTextShiftTextType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `ShiftText` | 1 |

### IconAndTextWidgetState

Lua: `Enum.IconAndTextWidgetState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `Shown` | 1 |
| `ShownWithDynamicIconFlashing` | 2 |
| `ShownWithDynamicIconNotFlashing` | 3 |

### IconAndTextWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `state` | [`IconAndTextWidgetState`](#iconandtextwidgetstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `dynamicTooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `shiftTextType` | [`IconAndTextShiftTextType`](#iconandtextshifttexttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconState

Lua: `Enum.IconState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `ShowState1` | 1 |
| `ShowState2` | 2 |

### IconTextAndBackgroundWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `text` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### IconTextAndCurrenciesWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `descriptionShownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `descriptionEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `text` | `string` |  |
| `description` | `string` |  |
| `currencies` | [`UIWidgetCurrencyInfo[]`](#uiwidgetcurrencyinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ItemDisplayTextDisplayStyle

Lua: `Enum.ItemDisplayTextDisplayStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `WorldQuestReward` | 0 |
| `ItemNameAndInfoText` | 1 |
| `ItemNameOnlyCentered` | 2 |
| `PlayerChoiceReward` | 3 |

### ItemDisplayTooltipEnabledType

Lua: `Enum.ItemDisplayTooltipEnabledType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Enabled` | 0 |
| `Disabled` | 1 |

### ItemDisplayVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `itemInfo` | [`UIWidgetItemInfo`](#uiwidgetiteminfo) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### MapPinAnimationType

Lua: `Enum.MapPinAnimationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Pulse` | 1 |

### MapPinAnimationWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `animType` | [`MapPinAnimationType`](#mappinanimationtype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### PreyHuntProgressState

Lua: `Enum.PreyHuntProgressState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Cold` | 0 |
| `Warm` | 1 |
| `Hot` | 2 |
| `Final` | 3 |

### PreyHuntProgressWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `progressState` | [`PreyHuntProgressState`](#preyhuntprogressstate) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderCurrenciesAndBackgroundWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `currencies` | [`UIWidgetCurrencyInfo[]`](#uiwidgetcurrencyinfo) |  |
| `headerText` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderDelvesWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `headerText` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `tierText` | `string` |  |
| `tierTooltipSpellID` | `number?` |  |
| `currencies` | [`UIWidgetCurrencyInfo[]`](#uiwidgetcurrencyinfo) |  |
| `spells` | [`UIWidgetSpellInfo[]`](#uiwidgetspellinfo) |  |
| `rewardInfo` | [`UIWidgetRewardInfo`](#uiwidgetrewardinfo) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ScenarioHeaderTimerWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `timerMin` | `number` |  |
| `timerMax` | `number` |  |
| `timerValue` | `number` |  |
| `headerText` | `string` |  |
| `timerTooltip` | `string` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### SpacerVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `widgetWidth` | `number` |  |
| `widgetHeight` | `number` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### SpellDisplayIconDisplayType

Lua: `Enum.SpellDisplayIconDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Buff` | 0 |
| `Debuff` | 1 |
| `Circular` | 2 |
| `NoBorder` | 3 |

### SpellDisplayTextShownStateType

Lua: `Enum.SpellDisplayTextShownStateType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Shown` | 0 |
| `Hidden` | 1 |

### SpellDisplayTint

Lua: `Enum.SpellDisplayTint`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Red` | 1 |

### SpellDisplayVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellInfo` | [`UIWidgetSpellInfo`](#uiwidgetspellinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### StackedResourceTrackerWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `resources` | [`UIWidgetCurrencyInfo[]`](#uiwidgetcurrencyinfo) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### StatusBarColorTintValue

Lua: `Enum.StatusBarColorTintValue`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Black` | 1 |
| `White` | 2 |
| `Red` | 3 |
| `Yellow` | 4 |
| `Orange` | 5 |
| `Purple` | 6 |
| `Green` | 7 |
| `Blue` | 8 |

### StatusBarOverrideBarTextShownType

Lua: `Enum.StatusBarOverrideBarTextShownType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Never` | 0 |
| `Always` | 1 |
| `OnlyOnMouseover` | 2 |
| `OnlyNotOnMouseover` | 3 |

### StatusBarValueTextType

Lua: `Enum.StatusBarValueTextType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `Percentage` | 1 |
| `Value` | 2 |
| `Time` | 3 |
| `TimeShowOneLevelOnly` | 4 |
| `ValueOverMax` | 5 |
| `ValueOverMaxNormalized` | 6 |

### StatusBarWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `barMin` | `number` |  |
| `barMax` | `number` |  |
| `barValue` | `number` |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#statusbarvaluetexttype) |  |
| `overrideBarText` | `string` |  |
| `overrideBarTextShownType` | [`StatusBarOverrideBarTextShownType`](#statusbaroverridebartextshowntype) |  |
| `colorTint` | [`StatusBarColorTintValue`](#statusbarcolortintvalue) |  |
| `partitionValues` | `number[]` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#uiwidgetmotiontype) |  |
| `barTextEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `barTextFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `barTextSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `textEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `textFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#widgetglowanimtype) |  |
| `showGlowState` | [`WidgetShowGlowState`](#widgetshowglowstate) |  |
| `fillMinOpacity` | [`WidgetOpacityType`](#widgetopacitytype) |  |
| `fillMaxOpacity` | [`WidgetOpacityType`](#widgetopacitytype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextColumnRowEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#widgettexthorizontalalignmenttype) |  |
| `columnWidth` | `number` |  |

### TextColumnRowVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `entries` | [`TextColumnRowEntryInfo[]`](#textcolumnrowentryinfo) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `bottomPadding` | `number` |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextWithStateWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `bottomPadding` | `number` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#widgettexthorizontalalignmenttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextWithSubtextWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `text` | `string` |  |
| `widgetWidth` | `number` |  |
| `tooltip` | `string` |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `fontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `hAlign` | [`WidgetTextHorizontalAlignmentType`](#widgettexthorizontalalignmenttype) |  |
| `subText` | `string` |  |
| `subTextSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `subTextFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `subTextHAlign` | [`WidgetTextHorizontalAlignmentType`](#widgettexthorizontalalignmenttype) |  |
| `subTextEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |
| `spacing` | `number` |  |

### TextureAndTextEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `tooltip` | `string` |  |

### TextureAndTextRowVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `entries` | [`TextureAndTextEntryInfo[]`](#textureandtextentryinfo) |  |
| `textSizeType` | [`UIWidgetTextureAndTextSizeType`](#uiwidgettextureandtextsizetype) |  |
| `groupAlignment` | [`UIWidgetHorizontalDirection`](UIWidgetManagerShared.md#uiwidgethorizontaldirection) |  |
| `fixedWidth` | `number?` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextureAndTextVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `textSizeType` | [`UIWidgetTextureAndTextSizeType`](#uiwidgettextureandtextsizetype) |  |
| `textFormatType` | [`UIWidgetTextFormatType`](#uiwidgettextformattype) |  |
| `updateAnimType` | [`UIWidgetUpdateAnimType`](#uiwidgetupdateanimtype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TextureWithAnimationVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### TugOfWarMarkerArrowShownState

Lua: `Enum.TugOfWarMarkerArrowShownState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Never` | 0 |
| `Always` | 1 |
| `FlashOnMove` | 2 |

### TugOfWarStyleValue

Lua: `Enum.TugOfWarStyleValue`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DefaultYellow` | 0 |
| `ArchaeologyBrown` | 1 |

### TugOfWarWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `minValue` | `number` |  |
| `maxValue` | `number` |  |
| `currentValue` | `number` |  |
| `neutralZoneCenter` | `number` |  |
| `neutralZoneSize` | `number` |  |
| `leftIconInfo` | [`UIWidgetIconInfo`](#uiwidgeticoninfo) |  |
| `rightIconInfo` | [`UIWidgetIconInfo`](#uiwidgeticoninfo) |  |
| `glowAnimType` | [`WidgetGlowAnimType`](#widgetglowanimtype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `neutralFillStyle` | [`TugOfWarStyleValue`](#tugofwarstylevalue) |  |
| `markerArrowShownState` | [`TugOfWarMarkerArrowShownState`](#tugofwarmarkerarrowshownstate) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### UIWidgetBlendModeType

Lua: `Enum.UIWidgetBlendModeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Opaque` | 0 |
| `Additive` | 1 |

### UIWidgetButtonEnabledState

Lua: `Enum.UIWidgetButtonEnabledState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Disabled` | 0 |
| `Enabled` | 1 |

### UIWidgetButtonIconType

Lua: `Enum.UIWidgetButtonIconType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Exit` | 0 |
| `Speak` | 1 |
| `Undo` | 2 |
| `Checkmark` | 3 |
| `RedX` | 4 |

### UIWidgetCurrencyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `fileID` |  |
| `leadingText` | `string` |  |
| `text` | `string` |  |
| `tooltip` | `string` |  |
| `isCurrencyMaxed` | `bool` |  |
| `textFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `textEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `iconSizeType` | [`WidgetIconSizeType`](#widgeticonsizetype) |  |
| `updateAnimType` | [`UIWidgetUpdateAnimType`](#uiwidgetupdateanimtype) |  |

### UIWidgetFontType

Lua: `Enum.UIWidgetFontType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Normal` | 0 |
| `Shadow` | 1 |
| `Outline` | 2 |

### UIWidgetIconInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `sourceType` | [`WidgetIconSourceType`](#widgeticonsourcetype) |  |
| `sourceID` | `number` |  |
| `sizeType` | [`WidgetIconSizeType`](#widgeticonsizetype) |  |
| `tooltip` | `string` |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |

### UIWidgetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `widgetID` | `number` |  |
| `widgetSetID` | `number` |  |
| `widgetType` | [`UIWidgetVisualizationType`](UIWidgetManagerShared.md#uiwidgetvisualizationtype) |  |
| `unitToken` | `string?` |  |

### UIWidgetItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `stackCount` | `number?` |  |
| `overrideItemName` | `string?` |  |
| `infoText` | `string?` |  |
| `overrideTooltip` | `string?` |  |
| `textDisplayStyle` | [`ItemDisplayTextDisplayStyle`](#itemdisplaytextdisplaystyle) |  |
| `tooltipEnabled` | `bool` |  |
| `iconSizeType` | [`WidgetIconSizeType`](#widgeticonsizetype) |  |
| `infoTextEnabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `showAsEarned` | `bool` |  |
| `itemNameTextFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `itemNameTextSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `infoTextFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `infoTextSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `itemNameCustomColor` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `itemNameCustomColorOverrideState` | [`UIWidgetOverrideState`](#uiwidgetoverridestate) |  |

### UIWidgetMotionType

Lua: `Enum.UIWidgetMotionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Instant` | 0 |
| `Smooth` | 1 |

### UIWidgetOverrideState

Lua: `Enum.UIWidgetOverrideState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Inactive` | 0 |
| `Active` | 1 |

### UIWidgetRewardInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`UIWidgetRewardShownState`](#uiwidgetrewardshownstate) |  |
| `earnedTooltip` | `string` |  |
| `unearnedTooltip` | `string` |  |

### UIWidgetRewardShownState

Lua: `Enum.UIWidgetRewardShownState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `ShownEarned` | 1 |
| `ShownUnearned` | 2 |

### UIWidgetSetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `layoutDirection` | [`UIWidgetSetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetsetlayoutdirection) |  |
| `verticalPadding` | `number` |  |

### UIWidgetSpellButtonCooldownType

Lua: `Enum.UIWidgetSpellButtonCooldownType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `HideCooldown` | 0 |
| `ShowCooldown` | 1 |
| `ShowCooldownAndDisableOnCooldown` | 2 |

### UIWidgetSpellButtonInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `tooltip` | `string` |  |
| `icon` | [`UIWidgetButtonIconType`](#uiwidgetbuttonicontype) |  |
| `enabledState` | [`UIWidgetButtonEnabledState`](#uiwidgetbuttonenabledstate) |  |
| `cooldownType` | [`UIWidgetSpellButtonCooldownType`](#uiwidgetspellbuttoncooldowntype) |  |

### UIWidgetSpellInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `enabledState` | [`WidgetEnabledState`](#widgetenabledstate) |  |
| `tooltip` | `string` |  |
| `text` | `string` |  |
| `stackDisplay` | `number` |  |
| `iconSizeType` | [`WidgetIconSizeType`](#widgeticonsizetype) |  |
| `iconDisplayType` | [`SpellDisplayIconDisplayType`](#spelldisplayicondisplaytype) |  |
| `textShownState` | [`SpellDisplayTextShownStateType`](#spelldisplaytextshownstatetype) |  |
| `borderColor` | [`SpellDisplayBorderColor`](UIWidgetManagerShared.md#spelldisplaybordercolor) |  |
| `textFontType` | [`UIWidgetFontType`](#uiwidgetfonttype) |  |
| `textSizeType` | [`UIWidgetTextSizeType`](#uiwidgettextsizetype) |  |
| `hAlignType` | [`WidgetTextHorizontalAlignmentType`](#widgettexthorizontalalignmenttype) |  |
| `tint` | [`SpellDisplayTint`](#spelldisplaytint) |  |
| `showGlowState` | [`WidgetShowGlowState`](#widgetshowglowstate) |  |
| `showAsEarned` | `bool` |  |

### UIWidgetStateIconInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconState` | [`IconState`](#iconstate) |  |
| `state1Tooltip` | `string` |  |
| `state2Tooltip` | `string` |  |

### UIWidgetTextFormatType

Lua: `Enum.UIWidgetTextFormatType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `TimeOneLevel` | 1 |
| `TimeTwoLevel` | 2 |
| `LeadingZeroesWithSixDigits` | 3 |

### UIWidgetTextSizeType

Lua: `Enum.UIWidgetTextSizeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Small12Pt` | 0 |
| `Medium16Pt` | 1 |
| `Large24Pt` | 2 |
| `Huge27Pt` | 3 |
| `Standard14Pt` | 4 |
| `Small10Pt` | 5 |
| `Small11Pt` | 6 |
| `Medium18Pt` | 7 |
| `Large20Pt` | 8 |

### UIWidgetTextTooltipPair

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `tooltip` | `string` |  |

### UIWidgetTextureAndTextSizeType

Lua: `Enum.UIWidgetTextureAndTextSizeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Small` | 0 |
| `Medium` | 1 |
| `Large` | 2 |
| `Huge` | 3 |
| `Standard` | 4 |
| `Medium2` | 5 |

### UIWidgetTooltipLocation

Lua: `Enum.UIWidgetTooltipLocation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `BottomLeft` | 1 |
| `Left` | 2 |
| `TopLeft` | 3 |
| `Top` | 4 |
| `TopRight` | 5 |
| `Right` | 6 |
| `BottomRight` | 7 |
| `Bottom` | 8 |

### UIWidgetUpdateAnimType

Lua: `Enum.UIWidgetUpdateAnimType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Flash` | 1 |
| `FlashAndAnimateNumber` | 2 |

### UnitPowerBarWidgetVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `barMin` | `number` |  |
| `barMax` | `number` |  |
| `barValue` | `number` |  |
| `tooltip` | `string` |  |
| `barValueTextType` | [`StatusBarValueTextType`](#statusbarvaluetexttype) |  |
| `overrideBarText` | `string` |  |
| `overrideBarTextShownType` | [`StatusBarOverrideBarTextShownType`](#statusbaroverridebartextshowntype) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `fillMotionType` | [`UIWidgetMotionType`](#uiwidgetmotiontype) |  |
| `flashBlendModeType` | [`UIWidgetBlendModeType`](#uiwidgetblendmodetype) |  |
| `sparkBlendModeType` | [`UIWidgetBlendModeType`](#uiwidgetblendmodetype) |  |
| `flashMomentType` | [`WidgetUnitPowerBarFlashMomentType`](#widgetunitpowerbarflashmomenttype) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### WidgetAnimationType

Lua: `Enum.WidgetAnimationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Fade` | 1 |

### WidgetCurrencyClass

Lua: `Enum.WidgetCurrencyClass`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Currency` | 0 |
| `Item` | 1 |

### WidgetEnabledState

Lua: `Enum.WidgetEnabledState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Disabled` | 0 |
| `Yellow` | 1 |
| `Red` | 2 |
| `White` | 3 |
| `Green` | 4 |
| `Artifact` | 5 |
| `Black` | 6 |
| `BrightBlue` | 7 |

### WidgetGlowAnimType

Lua: `Enum.WidgetGlowAnimType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Pulse` | 1 |

### WidgetIconSizeType

Lua: `Enum.WidgetIconSizeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Small` | 0 |
| `Medium` | 1 |
| `Large` | 2 |
| `Standard` | 3 |

### WidgetIconSourceType

Lua: `Enum.WidgetIconSourceType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Spell` | 0 |
| `Item` | 1 |

### WidgetOpacityType

Lua: `Enum.WidgetOpacityType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `OneHundred` | 0 |
| `Ninety` | 1 |
| `Eighty` | 2 |
| `Seventy` | 3 |
| `Sixty` | 4 |
| `Fifty` | 5 |
| `Forty` | 6 |
| `Thirty` | 7 |
| `Twenty` | 8 |
| `Ten` | 9 |
| `Zero` | 10 |

### WidgetShowGlowState

Lua: `Enum.WidgetShowGlowState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `HideGlow` | 0 |
| `ShowGlow` | 1 |

### WidgetShownState

Lua: `Enum.WidgetShownState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `Shown` | 1 |

### WidgetTextHorizontalAlignmentType

Lua: `Enum.WidgetTextHorizontalAlignmentType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Center` | 1 |
| `Right` | 2 |

### WidgetUnitPowerBarFlashMomentType

Lua: `Enum.WidgetUnitPowerBarFlashMomentType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FlashWhenMax` | 0 |
| `FlashWhenMin` | 1 |
| `NeverFlash` | 2 |

### ZoneControlActiveState

Lua: `Enum.ZoneControlActiveState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Inactive` | 0 |
| `Active` | 1 |

### ZoneControlDangerFlashType

Lua: `Enum.ZoneControlDangerFlashType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ShowOnGoodStates` | 0 |
| `ShowOnBadStates` | 1 |
| `ShowOnBoth` | 2 |
| `ShowOnNeither` | 3 |

### ZoneControlFillType

Lua: `Enum.ZoneControlFillType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `SingleFillClockwise` | 0 |
| `SingleFillCounterClockwise` | 1 |
| `DoubleFillClockwise` | 2 |
| `DoubleFillCounterClockwise` | 3 |

### ZoneControlLeadingEdgeType

Lua: `Enum.ZoneControlLeadingEdgeType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NoLeadingEdge` | 0 |
| `UseLeadingEdge` | 1 |

### ZoneControlMode

Lua: `Enum.ZoneControlMode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `BothStatesAreGood` | 0 |
| `State1IsGood` | 1 |
| `State2IsGood` | 2 |
| `NeitherStateIsGood` | 3 |

### ZoneControlState

Lua: `Enum.ZoneControlState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `State1` | 0 |
| `State2` | 1 |

### ZoneControlVisualizationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `shownState` | [`WidgetShownState`](#widgetshownstate) |  |
| `mode` | [`ZoneControlMode`](#zonecontrolmode) |  |
| `leadingEdgeType` | [`ZoneControlLeadingEdgeType`](#zonecontrolleadingedgetype) |  |
| `dangerFlashType` | [`ZoneControlDangerFlashType`](#zonecontroldangerflashtype) |  |
| `zoneEntries` | [`ZoneEntry[]`](#zoneentry) |  |
| `tooltipLoc` | [`UIWidgetTooltipLocation`](#uiwidgettooltiplocation) |  |
| `widgetSizeSetting` | `number` |  |
| `textureKit` | `textureKit` |  |
| `frameTextureKit` | `textureKit` |  |
| `hasTimer` | `bool` |  |
| `orderIndex` | `number` |  |
| `widgetTag` | `string` |  |
| `inAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `outAnimType` | [`WidgetAnimationType`](#widgetanimationtype) |  |
| `widgetScale` | [`UIWidgetScale`](UIWidgetManagerShared.md#uiwidgetscale) |  |
| `layoutDirection` | [`UIWidgetLayoutDirection`](UIWidgetManagerShared.md#uiwidgetlayoutdirection) |  |
| `modelSceneLayer` | [`UIWidgetModelSceneLayer`](UIWidgetManagerShared.md#uiwidgetmodelscenelayer) |  |
| `scriptedAnimationEffectID` | `number` |  |

### ZoneEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `state` | [`ZoneControlState`](#zonecontrolstate) |  |
| `activeState` | [`ZoneControlActiveState`](#zonecontrolactivestate) |  |
| `fillType` | [`ZoneControlFillType`](#zonecontrolfilltype) |  |
| `min` | `number` |  |
| `max` | `number` |  |
| `current` | `number` |  |
| `capturePoint` | `number` |  |
| `tooltip` | `string` |  |
