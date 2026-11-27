# Build

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Build
- **Source file(s):** `BuildDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetBuildInfo](#getbuildinfo) | ✓ | · | · | · |
| [GetBuildOption](#getbuildoption) | ✓ | ✓ | ✓ | ✓ |
| [Is64BitClient](#is64bitclient) | ✓ | · | · | · |
| [IsBetaBuild](#isbetabuild) | ✓ | ✓ | ✓ | ✓ |
| [IsDebugBuild](#isdebugbuild) | ✓ | ✓ | ✓ | ✓ |
| [IsLinuxClient](#islinuxclient) | ✓ | · | · | · |
| [IsMacClient](#ismacclient) | ✓ | · | · | · |
| [IsPublicBuild](#ispublicbuild) | ✓ | · | · | · |
| [IsPublicTestClient](#ispublictestclient) | ✓ | ✓ | ✓ | ✓ |
| [IsTestBuild](#istestbuild) | ✓ | · | · | · |
| [IsWindowsClient](#iswindowsclient) | ✓ | · | · | · |
| [SupportsClipCursor](#supportsclipcursor) | ✓ | · | · | · |

### GetBuildInfo

**Versions:** Retail `[R---]`

```lua
buildVersion, buildNumber, buildDate, interfaceVersion, localizedVersion, buildInfo = GetBuildInfo()
```

| Return | Type | Notes |
|---|---|---|
| `buildVersion` | `cstring` |  |
| `buildNumber` | `cstring` |  |
| `buildDate` | `cstring` |  |
| `interfaceVersion` | `number` |  |
| `localizedVersion` | `cstring` |  |
| `buildInfo` | `string` |  |

### GetBuildOption

**Versions:** all flavors `[RETM]`

```lua
isSet = GetBuildOption(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isSet` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Is64BitClient

**Versions:** Retail `[R---]`

```lua
is64Bit = Is64BitClient()
```

| Return | Type | Notes |
|---|---|---|
| `is64Bit` | `bool` |  |

### IsBetaBuild

**Versions:** all flavors `[RETM]`

```lua
isBetaBuild = IsBetaBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isBetaBuild` | `bool` |  |

### IsDebugBuild

**Versions:** all flavors `[RETM]`

```lua
isDebugBuild = IsDebugBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isDebugBuild` | `bool` |  |

### IsLinuxClient

**Versions:** Retail `[R---]`

```lua
isLinux = IsLinuxClient()
```

| Return | Type | Notes |
|---|---|---|
| `isLinux` | `bool` |  |

### IsMacClient

**Versions:** Retail `[R---]`

```lua
isMac = IsMacClient()
```

| Return | Type | Notes |
|---|---|---|
| `isMac` | `bool` |  |

### IsPublicBuild

**Versions:** Retail `[R---]`

```lua
isPublicBuild = IsPublicBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isPublicBuild` | `bool` |  |

### IsPublicTestClient

**Versions:** all flavors `[RETM]`

```lua
isPublicTestClient = IsPublicTestClient()
```

> Reflects the state of the OnlyBetaAndPTR TOC directive

| Return | Type | Notes |
|---|---|---|
| `isPublicTestClient` | `bool` |  |

### IsTestBuild

**Versions:** Retail `[R---]`

```lua
isTestBuild = IsTestBuild()
```

| Return | Type | Notes |
|---|---|---|
| `isTestBuild` | `bool` |  |

### IsWindowsClient

**Versions:** Retail `[R---]`

```lua
isWindows = IsWindowsClient()
```

| Return | Type | Notes |
|---|---|---|
| `isWindows` | `bool` |  |

### SupportsClipCursor

**Versions:** Retail `[R---]`

```lua
supportsClipCursor = SupportsClipCursor()
```

| Return | Type | Notes |
|---|---|---|
| `supportsClipCursor` | `bool` |  |
