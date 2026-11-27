# C_UIActionHandler

- **Present in:** all flavors
- **Namespace:** `C_UIActionHandler` (functions are called as `C_UIActionHandler.Name(...)`)
- **Blizzard system name(s):** UIActionHandlerSystem
- **Source file(s):** `UIActionDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HANDLE_UI_ACTION](#handle_ui_action) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HANDLE_UI_ACTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `actionType` | [`UIActionType`](UIActionConstants.md#uiactiontype) |  |

Flags: `UniqueEvent`
