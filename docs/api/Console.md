# Console

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Console
- **Source file(s):** `ConsoleDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CalculateStringEditDistance](#calculatestringeditdistance) | ✓ | ✓ | · | · | · |
| [ConsoleEcho](#consoleecho) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleExec](#consoleexec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleGetAllCommands](#consolegetallcommands) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleGetColorFromType](#consolegetcolorfromtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleGetFontHeight](#consolegetfontheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleIsActive](#consoleisactive) | ✓ | ✓ | · | · | · |
| [ConsolePrintAllMatchingCommands](#consoleprintallmatchingcommands) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConsoleSetFontHeight](#consolesetfontheight) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetConsoleKey](#setconsolekey) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CalculateStringEditDistance

**Versions:** Forever, Retail `[FR---]`

```lua
distance = CalculateStringEditDistance(firstString, secondString)
```

| Argument | Type | Notes |
|---|---|---|
| `firstString` | `stringView` |  |
| `secondString` | `stringView` |  |

| Return | Type | Notes |
|---|---|---|
| `distance` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ConsoleEcho

**Versions:** all flavors `[FRETM]`

```lua
result = ConsoleEcho(command, addToHistory, prefix?)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `addToHistory` | `bool` | default `False` |
| `prefix` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ConsoleExec

**Versions:** all flavors `[FRETM]`

```lua
result = ConsoleExec(command, addToHistory)
```

| Argument | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `addToHistory` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ConsoleGetAllCommands

**Versions:** all flavors `[FRETM]`

```lua
commands = ConsoleGetAllCommands()
```

| Return | Type | Notes |
|---|---|---|
| `commands` | [`ConsoleCommandInfo[]`](#consolecommandinfo) |  |

### ConsoleGetColorFromType

**Versions:** all flavors `[FRETM]`

```lua
color = ConsoleGetColorFromType(colorType)
```

| Argument | Type | Notes |
|---|---|---|
| `colorType` | [`ConsoleColorType`](#consolecolortype) |  |

| Return | Type | Notes |
|---|---|---|
| `color` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ConsoleGetFontHeight

**Versions:** all flavors `[FRETM]`

```lua
fontHeightInPixels = ConsoleGetFontHeight()
```

| Return | Type | Notes |
|---|---|---|
| `fontHeightInPixels` | `number` |  |

### ConsoleIsActive

**Versions:** Forever, Retail `[FR---]`

```lua
consoleIsActive = ConsoleIsActive()
```

| Return | Type | Notes |
|---|---|---|
| `consoleIsActive` | `bool` |  |

### ConsolePrintAllMatchingCommands

**Versions:** all flavors `[FRETM]`

```lua
ConsolePrintAllMatchingCommands(partialCommandText)
```

| Argument | Type | Notes |
|---|---|---|
| `partialCommandText` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ConsoleSetFontHeight

**Versions:** all flavors `[FRETM]`

```lua
ConsoleSetFontHeight(fontHeightInPixels)
```

| Argument | Type | Notes |
|---|---|---|
| `fontHeightInPixels` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetConsoleKey

**Versions:** all flavors `[FRETM]`

```lua
SetConsoleKey(keystring)
```

| Argument | Type | Notes |
|---|---|---|
| `keystring` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CONSOLE_CLEAR](#console_clear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONSOLE_COLORS_CHANGED](#console_colors_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONSOLE_FONT_SIZE_CHANGED](#console_font_size_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONSOLE_LOG](#console_log) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONSOLE_MESSAGE](#console_message) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CVAR_UPDATE](#cvar_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOGGLE_CONSOLE](#toggle_console) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CONSOLE_CLEAR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### CONSOLE_COLORS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### CONSOLE_FONT_SIZE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### CONSOLE_LOG

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |

Flags: `SynchronousEvent`

### CONSOLE_MESSAGE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `message` | `cstring` |  |
| `colorType` | `number` |  |

Flags: `SynchronousEvent`

### CVAR_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `eventName` | `cstring` |  |
| `value` | `cstring` |  |

Flags: `SynchronousEvent`

### TOGGLE_CONSOLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `showConsole` | `bool?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ConsoleCategory

Lua: `Enum.ConsoleCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Debug` | 0 |
| `Graphics` | 1 |
| `Console` | 2 |
| `Combat` | 3 |
| `Game` | 4 |
| `Default` | 5 |
| `Net` | 6 |
| `Sound` | 7 |
| `Gm` | 8 |
| `Reveal` | 9 |
| `None` | 10 |

### ConsoleColorType

Lua: `Enum.ConsoleColorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DefaultColor` | 0 |
| `InputColor` | 1 |
| `EchoColor` | 2 |
| `ErrorColor` | 3 |
| `WarningColor` | 4 |
| `GlobalColor` | 5 |
| `AdminColor` | 6 |
| `HighlightColor` | 7 |
| `BackgroundColor` | 8 |
| `ClickbufferColor` | 9 |
| `PrivateColor` | 10 |
| `DefaultGreen` | 11 |

### ConsoleCommandInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `command` | `cstring` |  |
| `help` | `cstring` |  |
| `category` | [`ConsoleCategory`](#consolecategory) |  |
| `commandType` | [`ConsoleCommandType`](#consolecommandtype) |  |
| `scriptContents` | `cstring` |  |
| `scriptParameters` | `cstring` |  |

### ConsoleCommandType

Lua: `Enum.ConsoleCommandType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Cvar` | 0 |
| `Command` | 1 |
| `Macro` | 2 |
| `Script` | 3 |
