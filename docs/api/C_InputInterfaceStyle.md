# C_InputInterfaceStyle

- **Present in:** Forever, Retail
- **Namespace:** `C_InputInterfaceStyle` (functions are called as `C_InputInterfaceStyle.Name(...)`)
- **Blizzard system name(s):** InputInterfaceStyle
- **Source file(s):** `InputInterfaceStyleDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentStyle](#c_inputinterfacestylegetcurrentstyle) | ✓ | ✓ | · | · | · |

### C_InputInterfaceStyle.GetCurrentStyle

**Versions:** Forever, Retail `[FR---]`

```lua
style = C_InputInterfaceStyle.GetCurrentStyle()
```

| Return | Type | Notes |
|---|---|---|
| `style` | [`InputDeviceInterfaceType`](InputConstants.md#inputdeviceinterfacetype) |  |
