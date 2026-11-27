# ParentalControls

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ParentalControls
- **Source file(s):** `ParentalControlsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetSecondsUntilParentalControlsKick](#getsecondsuntilparentalcontrolskick) | ✓ | ✓ | · | · | · |

### GetSecondsUntilParentalControlsKick

**Versions:** Forever, Retail `[FR---]`

```lua
remaining = GetSecondsUntilParentalControlsKick()
```

| Return | Type | Notes |
|---|---|---|
| `remaining` | `number?` |  |
