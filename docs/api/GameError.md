# GameError

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GameError
- **Source file(s):** `GameErrorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetGameMessageInfo](#getgamemessageinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NotWhileDeadError](#notwhiledeaderror) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetGameMessageInfo

**Versions:** all flavors `[FRETM]`

```lua
errorName, soundKitID, voiceID = GetGameMessageInfo(gameErrorIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `gameErrorIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `errorName` | `cstring` |  |
| `soundKitID` | `number?` |  |
| `voiceID` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### NotWhileDeadError

**Versions:** all flavors `[FRETM]`

```lua
NotWhileDeadError()
```
