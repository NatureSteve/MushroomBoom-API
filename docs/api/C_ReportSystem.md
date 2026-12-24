# C_ReportSystem

- **Present in:** all flavors
- **Namespace:** `C_ReportSystem` (functions are called as `C_ReportSystem.Name(...)`)
- **Blizzard system name(s):** ReportSystem
- **Source file(s):** `ReportSystemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanReportPlayer](#c_reportsystemcanreportplayer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanReportPlayerForLanguage](#c_reportsystemcanreportplayerforlanguage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMajorCategoriesForReportType](#c_reportsystemgetmajorcategoriesforreporttype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMajorCategoryString](#c_reportsystemgetmajorcategorystring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinorCategoriesForReportTypeAndMajorCategory](#c_reportsystemgetminorcategoriesforreporttypeandmajorcategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinorCategoryString](#c_reportsystemgetminorcategorystring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReportServerLag](#c_reportsystemreportserverlag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReportStuckInCombat](#c_reportsystemreportstuckincombat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequiresScreenshotForReportType](#c_reportsystemrequiresscreenshotforreporttype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SendReport](#c_reportsystemsendreport) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetScreenshotPreviewTexture](#c_reportsystemsetscreenshotpreviewtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TakeReportScreenshot](#c_reportsystemtakereportscreenshot) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ReportSystem.CanReportPlayer

**Versions:** all flavors `[FRETM]`

```lua
canReport = C_ReportSystem.CanReportPlayer(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canReport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.CanReportPlayerForLanguage

**Versions:** all flavors `[FRETM]`

```lua
canReport = C_ReportSystem.CanReportPlayerForLanguage(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canReport` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMajorCategoriesForReportType

**Versions:** all flavors `[FRETM]`

```lua
majorCategories = C_ReportSystem.GetMajorCategoriesForReportType(reportType)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](ReportSystemConstants.md#reporttype) |  |

| Return | Type | Notes |
|---|---|---|
| `majorCategories` | [`ReportMajorCategory[]`](ReportSystemConstants.md#reportmajorcategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMajorCategoryString

**Versions:** all flavors `[FRETM]`

```lua
majorCategoryString = C_ReportSystem.GetMajorCategoryString(majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `majorCategory` | [`ReportMajorCategory`](ReportSystemConstants.md#reportmajorcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `majorCategoryString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory

**Versions:** all flavors `[FRETM]`

```lua
minorCategories = C_ReportSystem.GetMinorCategoriesForReportTypeAndMajorCategory(reportType, majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](ReportSystemConstants.md#reporttype) |  |
| `majorCategory` | [`ReportMajorCategory`](ReportSystemConstants.md#reportmajorcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `minorCategories` | [`ReportMinorCategory[]`](ReportSystemConstants.md#reportminorcategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.GetMinorCategoryString

**Versions:** all flavors `[FRETM]`

```lua
minorCategoryString = C_ReportSystem.GetMinorCategoryString(minorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `minorCategory` | [`ReportMinorCategory`](ReportSystemConstants.md#reportminorcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `minorCategoryString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.ReportServerLag

**Versions:** all flavors `[FRETM]`

```lua
C_ReportSystem.ReportServerLag()
```

### C_ReportSystem.ReportStuckInCombat

**Versions:** all flavors `[FRETM]`

```lua
C_ReportSystem.ReportStuckInCombat()
```

### C_ReportSystem.RequiresScreenshotForReportType

**Versions:** all flavors `[FRETM]`

```lua
requiresScreenshot = C_ReportSystem.RequiresScreenshotForReportType(reportType, majorCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `reportType` | [`ReportType`](ReportSystemConstants.md#reporttype) |  |
| `majorCategory` | [`ReportMajorCategory`](ReportSystemConstants.md#reportmajorcategory) |  |

| Return | Type | Notes |
|---|---|---|
| `requiresScreenshot` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.SendReport

**Versions:** all flavors `[FRETM]`

```lua
C_ReportSystem.SendReport(reportInfo, playerLocation?)
```

> Not allowed to be called by addons

| Argument | Type | Notes |
|---|---|---|
| `reportInfo` | `ReportInfo (ReportInfoMixin)` |  |
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_ReportSystem.SetScreenshotPreviewTexture

**Versions:** all flavors `[FRETM]`

```lua
C_ReportSystem.SetScreenshotPreviewTexture(textureObject)
```

| Argument | Type | Notes |
|---|---|---|
| `textureObject` | `SimpleTexture` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ReportSystem.TakeReportScreenshot

**Versions:** all flavors `[FRETM]`

```lua
C_ReportSystem.TakeReportScreenshot()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [REPORT_PLAYER_RESULT](#report_player_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REPORT_SCREENSHOT_READY](#report_screenshot_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |

### REPORT_PLAYER_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`SendReportResult`](ReportSystemConstants.md#sendreportresult) |  |
| `reportType` | [`ReportType`](ReportSystemConstants.md#reporttype) |  |

Flags: `SynchronousEvent`

### REPORT_SCREENSHOT_READY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
