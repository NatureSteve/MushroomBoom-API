# C_ChatBubbles

- **Present in:** all flavors
- **Namespace:** `C_ChatBubbles` (functions are called as `C_ChatBubbles.Name(...)`)
- **Blizzard system name(s):** ChatBubbles
- **Source file(s):** `ChatBubblesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllChatBubbles](#c_chatbubblesgetallchatbubbles) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ChatBubbles.GetAllChatBubbles

**Versions:** all flavors `[FRETM]`

```lua
chatBubbles = C_ChatBubbles.GetAllChatBubbles(includeForbidden)
```

| Argument | Type | Notes |
|---|---|---|
| `includeForbidden` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `chatBubbles` | `ChatBubbleFrame[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
