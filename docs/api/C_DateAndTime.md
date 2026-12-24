# C_DateAndTime

- **Present in:** all flavors
- **Namespace:** `C_DateAndTime` (functions are called as `C_DateAndTime.Name(...)`)
- **Blizzard system name(s):** DateAndTime
- **Source file(s):** `DateAndTimeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AdjustTimeByDays](#c_dateandtimeadjusttimebydays) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AdjustTimeByMinutes](#c_dateandtimeadjusttimebyminutes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AdjustTimeByMonths](#c_dateandtimeadjusttimebymonths) | ✓ | ✓ | · | · | · |
| [CompareCalendarTime](#c_dateandtimecomparecalendartime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCalendarTimeFromEpoch](#c_dateandtimegetcalendartimefromepoch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentCalendarTime](#c_dateandtimegetcurrentcalendartime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSecondsUntilDailyReset](#c_dateandtimegetsecondsuntildailyreset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSecondsUntilWeeklyReset](#c_dateandtimegetsecondsuntilweeklyreset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetServerTimeLocal](#c_dateandtimegetservertimelocal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWeeklyResetStartTime](#c_dateandtimegetweeklyresetstarttime) | ✓ | ✓ | · | · | · |
| [IsDayTime](#c_dateandtimeisdaytime) | ✓ | ✓ | · | · | · |

### C_DateAndTime.AdjustTimeByDays

**Versions:** all flavors `[FRETM]`

```lua
newDate = C_DateAndTime.AdjustTimeByDays(date, days)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |
| `days` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](Time.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.AdjustTimeByMinutes

**Versions:** all flavors `[FRETM]`

```lua
newDate = C_DateAndTime.AdjustTimeByMinutes(date, minutes)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |
| `minutes` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](Time.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.AdjustTimeByMonths

**Versions:** Forever, Retail `[FR---]`

```lua
newDate = C_DateAndTime.AdjustTimeByMonths(date, months)
```

| Argument | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |
| `months` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `newDate` | [`CalendarTime`](Time.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.CompareCalendarTime

**Versions:** all flavors `[FRETM]`

```lua
comparison = C_DateAndTime.CompareCalendarTime(lhsCalendarTime, rhsCalendarTime)
```

| Argument | Type | Notes |
|---|---|---|
| `lhsCalendarTime` | [`CalendarTime`](Time.md#calendartime) |  |
| `rhsCalendarTime` | [`CalendarTime`](Time.md#calendartime) |  |

| Return | Type | Notes |
|---|---|---|
| `comparison` | `number` | -1 if rhsCalendarTime < lhsCalendarTime, 0 if rhsCalendarTime == lhsCalendarTime, 1 if rhsCalendarTime > lhsCalendarTime |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.GetCalendarTimeFromEpoch

**Versions:** all flavors `[FRETM]`

```lua
date = C_DateAndTime.GetCalendarTimeFromEpoch(epoch)
```

| Argument | Type | Notes |
|---|---|---|
| `epoch` | `BigUInteger` |  |

| Return | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DateAndTime.GetCurrentCalendarTime

**Versions:** all flavors `[FRETM]`

```lua
date = C_DateAndTime.GetCurrentCalendarTime()
```

| Return | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |

### C_DateAndTime.GetSecondsUntilDailyReset

**Versions:** all flavors `[FRETM]`

```lua
seconds = C_DateAndTime.GetSecondsUntilDailyReset()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetSecondsUntilWeeklyReset

**Versions:** all flavors `[FRETM]`

```lua
seconds = C_DateAndTime.GetSecondsUntilWeeklyReset()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetServerTimeLocal

**Versions:** all flavors `[FRETM]`

```lua
serverTimeLocal = C_DateAndTime.GetServerTimeLocal()
```

| Return | Type | Notes |
|---|---|---|
| `serverTimeLocal` | `time_t` |  |

### C_DateAndTime.GetWeeklyResetStartTime

**Versions:** Forever, Retail `[FR---]`

```lua
seconds = C_DateAndTime.GetWeeklyResetStartTime()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.IsDayTime

**Versions:** Forever, Retail `[FR---]`

```lua
isDayTime = C_DateAndTime.IsDayTime()
```

| Return | Type | Notes |
|---|---|---|
| `isDayTime` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DIEL_CYCLE_CHANGED](#diel_cycle_changed) | ✓ | ✓ | · | · | · |

### DIEL_CYCLE_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isDayTime` | `bool` |  |

> Signaled when the game time transitions between day and night.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### TimeEventFlag

Lua: `Enum.TimeEventFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `GlueScreenShortcut` | 1 |
| `WeeklyReset` | 2 |
| `GlobalLaunch` | 4 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `GlueScreenShortcut` | 1 |
