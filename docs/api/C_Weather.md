# C_Weather

- **Present in:** Retail
- **Namespace:** `C_Weather` (functions are called as `C_Weather.Name(...)`)
- **Blizzard system name(s):** WeatherScript
- **Source file(s):** `WeatherScriptDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCurrentWeather](#c_weathergetcurrentweather) | ✓ | · | · | · |

### C_Weather.GetCurrentWeather

**Versions:** Retail `[R---]`

```lua
info = C_Weather.GetCurrentWeather()
```

> C_Weather the outlook is favorable.

| Return | Type | Notes |
|---|---|---|
| `info` | [`WeatherInfo`](#weatherinfo) |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [WEATHER_CHANGED](#weather_changed) | ✓ | · | · | · |

### WEATHER_CHANGED

**Versions:** Retail `[R---]`

No payload.

> The weather has taken a turn.
Flags: `UniqueEvent`

## Types (enums, structures, constants)

### WeatherInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`WeatherType`](WeatherConstants.md#weathertype) | default `Clear` |
| `intensity` | `number` |  |
