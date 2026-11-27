# C_SplashScreen

- **Present in:** Forever, Retail
- **Namespace:** `C_SplashScreen` (functions are called as `C_SplashScreen.Name(...)`)
- **Blizzard system name(s):** SplashScreen
- **Source file(s):** `SplashScreenDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcknowledgeSplash](#c_splashscreenacknowledgesplash) | ✓ | ✓ | · | · | · |
| [CanViewSplashScreen](#c_splashscreencanviewsplashscreen) | ✓ | ✓ | · | · | · |
| [RequestLatestSplashScreen](#c_splashscreenrequestlatestsplashscreen) | ✓ | ✓ | · | · | · |
| [SendSplashScreenActionLaunchedTelem](#c_splashscreensendsplashscreenactionlaunchedtelem) | ✓ | ✓ | · | · | · |
| [SendSplashScreenCloseTelem](#c_splashscreensendsplashscreenclosetelem) | ✓ | ✓ | · | · | · |

### C_SplashScreen.AcknowledgeSplash

**Versions:** Forever, Retail `[FR---]`

```lua
C_SplashScreen.AcknowledgeSplash()
```

### C_SplashScreen.CanViewSplashScreen

**Versions:** Forever, Retail `[FR---]`

```lua
canView = C_SplashScreen.CanViewSplashScreen()
```

| Return | Type | Notes |
|---|---|---|
| `canView` | `bool` |  |

### C_SplashScreen.RequestLatestSplashScreen

**Versions:** Forever, Retail `[FR---]`

```lua
C_SplashScreen.RequestLatestSplashScreen(fromGameMenu)
```

| Argument | Type | Notes |
|---|---|---|
| `fromGameMenu` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_SplashScreen.SendSplashScreenActionLaunchedTelem

**Versions:** Forever, Retail `[FR---]`

```lua
C_SplashScreen.SendSplashScreenActionLaunchedTelem()
```

Flags: `HasRestrictions`

### C_SplashScreen.SendSplashScreenCloseTelem

**Versions:** Forever, Retail `[FR---]`

```lua
C_SplashScreen.SendSplashScreenCloseTelem()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [OPEN_SPLASH_SCREEN](#open_splash_screen) | ✓ | ✓ | · | · | · |

### OPEN_SPLASH_SCREEN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `info` | [`SplashScreenInfo?`](#splashscreeninfo) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### SplashScreenInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `textureKit` | `textureKit` |  |
| `minDisplayCharLevel` | `number` |  |
| `minQuestDisplayLevel` | `number` |  |
| `soundKitID` | `number` |  |
| `allianceQuestID` | `number?` |  |
| `hordeQuestID` | `number?` |  |
| `header` | `string` |  |
| `topLeftFeatureTitle` | `string` |  |
| `topLeftFeatureDesc` | `string` |  |
| `bottomLeftFeatureTitle` | `string` |  |
| `bottomLeftFeatureDesc` | `string` |  |
| `rightFeatureTitle` | `string` |  |
| `rightFeatureDesc` | `string` |  |
| `shouldShowQuest` | `bool` |  |
| `screenType` | [`SplashScreenType`](SplashScreenConstants.md#splashscreentype) |  |
| `gameMenuRequest` | `bool` |  |
