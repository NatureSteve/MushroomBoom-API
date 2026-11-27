# C_DateAndTime

- **Present in:** all flavors
- **Namespace:** `C_DateAndTime` (functions are called as `C_DateAndTime.Name(...)`)
- **Blizzard system name(s):** DateAndTime
- **Source file(s):** `DateAndTimeDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AdjustTimeByDays](#c_dateandtimeadjusttimebydays) | ✓ | ✓ | ✓ | ✓ |
| [AdjustTimeByMinutes](#c_dateandtimeadjusttimebyminutes) | ✓ | ✓ | ✓ | ✓ |
| [AdjustTimeByMonths](#c_dateandtimeadjusttimebymonths) | ✓ | · | · | · |
| [CompareCalendarTime](#c_dateandtimecomparecalendartime) | ✓ | ✓ | ✓ | ✓ |
| [GetCalendarTimeFromEpoch](#c_dateandtimegetcalendartimefromepoch) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentCalendarTime](#c_dateandtimegetcurrentcalendartime) | ✓ | ✓ | ✓ | ✓ |
| [GetSecondsUntilDailyReset](#c_dateandtimegetsecondsuntildailyreset) | ✓ | ✓ | ✓ | ✓ |
| [GetSecondsUntilWeeklyReset](#c_dateandtimegetsecondsuntilweeklyreset) | ✓ | ✓ | ✓ | ✓ |
| [GetServerTimeLocal](#c_dateandtimegetservertimelocal) | ✓ | ✓ | ✓ | ✓ |
| [GetWeeklyResetStartTime](#c_dateandtimegetweeklyresetstarttime) | ✓ | · | · | · |

### C_DateAndTime.AdjustTimeByDays

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** Retail `[R---]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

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

**Versions:** all flavors `[RETM]`

```lua
date = C_DateAndTime.GetCurrentCalendarTime()
```

| Return | Type | Notes |
|---|---|---|
| `date` | [`CalendarTime`](Time.md#calendartime) |  |

### C_DateAndTime.GetSecondsUntilDailyReset

**Versions:** all flavors `[RETM]`

```lua
seconds = C_DateAndTime.GetSecondsUntilDailyReset()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetSecondsUntilWeeklyReset

**Versions:** all flavors `[RETM]`

```lua
seconds = C_DateAndTime.GetSecondsUntilWeeklyReset()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

### C_DateAndTime.GetServerTimeLocal

**Versions:** all flavors `[RETM]`

```lua
serverTimeLocal = C_DateAndTime.GetServerTimeLocal()
```

| Return | Type | Notes |
|---|---|---|
| `serverTimeLocal` | `time_t` |  |

### C_DateAndTime.GetWeeklyResetStartTime

**Versions:** Retail `[R---]`

```lua
seconds = C_DateAndTime.GetWeeklyResetStartTime()
```

| Return | Type | Notes |
|---|---|---|
| `seconds` | `time_t` |  |

## Types (enums, structures, constants)

### TimeEventFlag

Lua: `Enum.TimeEventFlag`

*Enumeration* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Name | Value |
|---|---|
| `GlueScreenShortcut` | 1 |
| `WeeklyReset` | 2 |
| `GlobalLaunch` | 4 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `GlueScreenShortcut` | 1 |
