# C_Calendar

- **Present in:** all flavors
- **Namespace:** `C_Calendar` (functions are called as `C_Calendar.Name(...)`)
- **Blizzard system name(s):** Calendar
- **Source file(s):** `CalendarDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddEvent](#c_calendaraddevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AreNamesReady](#c_calendararenamesready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanAddEvent](#c_calendarcanaddevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanSendInvite](#c_calendarcansendinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseEvent](#c_calendarcloseevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventCanComplain](#c_calendarcontextmenueventcancomplain) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventCanEdit](#c_calendarcontextmenueventcanedit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventCanRemove](#c_calendarcontextmenueventcanremove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventClipboard](#c_calendarcontextmenueventclipboard) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventCopy](#c_calendarcontextmenueventcopy) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventGetCalendarType](#c_calendarcontextmenueventgetcalendartype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventPaste](#c_calendarcontextmenueventpaste) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventRemove](#c_calendarcontextmenueventremove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuEventSignUp](#c_calendarcontextmenueventsignup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuGetEventIndex](#c_calendarcontextmenugeteventindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuInviteAvailable](#c_calendarcontextmenuinviteavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuInviteDecline](#c_calendarcontextmenuinvitedecline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuInviteRemove](#c_calendarcontextmenuinviteremove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuInviteTentative](#c_calendarcontextmenuinvitetentative) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContextMenuSelectEvent](#c_calendarcontextmenuselectevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateCommunitySignUpEvent](#c_calendarcreatecommunitysignupevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateGuildAnnouncementEvent](#c_calendarcreateguildannouncementevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateGuildSignUpEvent](#c_calendarcreateguildsignupevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreatePlayerEvent](#c_calendarcreateplayerevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventAvailable](#c_calendareventavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventCanEdit](#c_calendareventcanedit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventClearAutoApprove](#c_calendareventclearautoapprove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventClearLocked](#c_calendareventclearlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventClearModerator](#c_calendareventclearmoderator) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventDecline](#c_calendareventdecline) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetCalendarType](#c_calendareventgetcalendartype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetClubId](#c_calendareventgetclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetInvite](#c_calendareventgetinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetInviteResponseTime](#c_calendareventgetinviteresponsetime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetInviteSortCriterion](#c_calendareventgetinvitesortcriterion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetSelectedInvite](#c_calendareventgetselectedinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetStatusOptions](#c_calendareventgetstatusoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetTextures](#c_calendareventgettextures) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetTypes](#c_calendareventgettypes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventGetTypesDisplayOrdered](#c_calendareventgettypesdisplayordered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventHasPendingInvite](#c_calendareventhaspendinginvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventHaveSettingsChanged](#c_calendareventhavesettingschanged) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventInvite](#c_calendareventinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventRemoveInvite](#c_calendareventremoveinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventRemoveInviteByGuid](#c_calendareventremoveinvitebyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSelectInvite](#c_calendareventselectinvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetAutoApprove](#c_calendareventsetautoapprove) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetClubId](#c_calendareventsetclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetDate](#c_calendareventsetdate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetDescription](#c_calendareventsetdescription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetInviteStatus](#c_calendareventsetinvitestatus) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetLocked](#c_calendareventsetlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetModerator](#c_calendareventsetmoderator) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetTextureID](#c_calendareventsettextureid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetTime](#c_calendareventsettime) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetTitle](#c_calendareventsettitle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSetType](#c_calendareventsettype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSignUp](#c_calendareventsignup) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventSortInvites](#c_calendareventsortinvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EventTentative](#c_calendareventtentative) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClubCalendarEvents](#c_calendargetclubcalendarevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDayEvent](#c_calendargetdayevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDefaultGuildFilter](#c_calendargetdefaultguildfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventIndex](#c_calendargeteventindex) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventIndexInfo](#c_calendargeteventindexinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventInfo](#c_calendargeteventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFirstPendingInvite](#c_calendargetfirstpendinginvite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildEventInfo](#c_calendargetguildeventinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGuildEventSelectionInfo](#c_calendargetguildeventselectioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHolidayInfo](#c_calendargetholidayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxCreateDate](#c_calendargetmaxcreatedate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMinDate](#c_calendargetmindate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMonthInfo](#c_calendargetmonthinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextClubId](#c_calendargetnextclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDayEvents](#c_calendargetnumdayevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumGuildEvents](#c_calendargetnumguildevents) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumInvites](#c_calendargetnuminvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumPendingInvites](#c_calendargetnumpendinginvites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRaidInfo](#c_calendargetraidinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsActionPending](#c_calendarisactionpending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEventOpen](#c_calendariseventopen) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MassInviteCommunity](#c_calendarmassinvitecommunity) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MassInviteGuild](#c_calendarmassinviteguild) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenCalendar](#c_calendaropencalendar) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenEvent](#c_calendaropenevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveEvent](#c_calendarremoveevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAbsMonth](#c_calendarsetabsmonth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetMonth](#c_calendarsetmonth) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetNextClubId](#c_calendarsetnextclubid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateEvent](#c_calendarupdateevent) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Calendar.AddEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.AddEvent()
```

Flags: `HasRestrictions`

### C_Calendar.AreNamesReady

**Versions:** all flavors `[FRETM]`

```lua
ready = C_Calendar.AreNamesReady()
```

| Return | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

### C_Calendar.CanAddEvent

**Versions:** all flavors `[FRETM]`

```lua
canAddEvent = C_Calendar.CanAddEvent()
```

| Return | Type | Notes |
|---|---|---|
| `canAddEvent` | `bool` |  |

### C_Calendar.CanSendInvite

**Versions:** all flavors `[FRETM]`

```lua
canSendInvite = C_Calendar.CanSendInvite()
```

| Return | Type | Notes |
|---|---|---|
| `canSendInvite` | `bool` |  |

### C_Calendar.CloseEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.CloseEvent()
```

### C_Calendar.ContextMenuEventCanComplain

**Versions:** all flavors `[FRETM]`

```lua
canComplain = C_Calendar.ContextMenuEventCanComplain(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canComplain` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventCanEdit

**Versions:** all flavors `[FRETM]`

```lua
canEdit = C_Calendar.ContextMenuEventCanEdit(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventCanRemove

**Versions:** all flavors `[FRETM]`

```lua
canRemove = C_Calendar.ContextMenuEventCanRemove(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canRemove` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventClipboard

**Versions:** all flavors `[FRETM]`

```lua
exists = C_Calendar.ContextMenuEventClipboard()
```

| Return | Type | Notes |
|---|---|---|
| `exists` | `bool` |  |

### C_Calendar.ContextMenuEventCopy

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuEventCopy()
```

### C_Calendar.ContextMenuEventGetCalendarType

**Versions:** all flavors `[FRETM]`

```lua
calendarType = C_Calendar.ContextMenuEventGetCalendarType()
```

| Return | Type | Notes |
|---|---|---|
| `calendarType` | `string?` |  |

### C_Calendar.ContextMenuEventPaste

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuEventPaste(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.ContextMenuEventRemove

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuEventRemove()
```

### C_Calendar.ContextMenuEventSignUp

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuEventSignUp()
```

### C_Calendar.ContextMenuGetEventIndex

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.ContextMenuGetEventIndex()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.ContextMenuInviteAvailable

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuInviteAvailable()
```

### C_Calendar.ContextMenuInviteDecline

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuInviteDecline()
```

### C_Calendar.ContextMenuInviteRemove

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuInviteRemove()
```

### C_Calendar.ContextMenuInviteTentative

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuInviteTentative()
```

### C_Calendar.ContextMenuSelectEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.ContextMenuSelectEvent(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.CreateCommunitySignUpEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.CreateCommunitySignUpEvent()
```

### C_Calendar.CreateGuildAnnouncementEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.CreateGuildAnnouncementEvent()
```

### C_Calendar.CreateGuildSignUpEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.CreateGuildSignUpEvent()
```

### C_Calendar.CreatePlayerEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.CreatePlayerEvent()
```

### C_Calendar.EventAvailable

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventAvailable()
```

### C_Calendar.EventCanEdit

**Versions:** all flavors `[FRETM]`

```lua
canEdit = C_Calendar.EventCanEdit()
```

| Return | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |

### C_Calendar.EventClearAutoApprove

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventClearAutoApprove()
```

### C_Calendar.EventClearLocked

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventClearLocked()
```

### C_Calendar.EventClearModerator

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventClearModerator(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventDecline

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventDecline()
```

### C_Calendar.EventGetCalendarType

**Versions:** all flavors `[FRETM]`

```lua
calendarType = C_Calendar.EventGetCalendarType()
```

| Return | Type | Notes |
|---|---|---|
| `calendarType` | `string?` |  |

### C_Calendar.EventGetClubId

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.EventGetClubId()
```

| Return | Type | Notes |
|---|---|---|
| `info` | `ClubId?` |  |

### C_Calendar.EventGetInvite

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.EventGetInvite(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventInviteInfo`](#calendareventinviteinfo) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetInviteResponseTime

**Versions:** all flavors `[FRETM]`

```lua
time = C_Calendar.EventGetInviteResponseTime(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `time` | [`CalendarTime`](Time.md#calendartime) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetInviteSortCriterion

**Versions:** all flavors `[FRETM]`

```lua
criterion, reverse = C_Calendar.EventGetInviteSortCriterion()
```

| Return | Type | Notes |
|---|---|---|
| `criterion` | `string` |  |
| `reverse` | `bool` |  |

### C_Calendar.EventGetSelectedInvite

**Versions:** all flavors `[FRETM]`

```lua
inviteIndex = C_Calendar.EventGetSelectedInvite()
```

| Return | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex?` |  |

### C_Calendar.EventGetStatusOptions

**Versions:** all flavors `[FRETM]`

```lua
options = C_Calendar.EventGetStatusOptions(eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `options` | [`CalendarEventStatusOption[]`](#calendareventstatusoption) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetTextures

**Versions:** all flavors `[FRETM]`

```lua
textures = C_Calendar.EventGetTextures(eventType)
```

| Argument | Type | Notes |
|---|---|---|
| `eventType` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |

| Return | Type | Notes |
|---|---|---|
| `textures` | [`CalendarEventTextureInfo[]`](#calendareventtextureinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventGetTypes

**Versions:** all flavors `[FRETM]`

```lua
types = C_Calendar.EventGetTypes()
```

| Return | Type | Notes |
|---|---|---|
| `types` | `string[]` |  |

### C_Calendar.EventGetTypesDisplayOrdered

**Versions:** all flavors `[FRETM]`

```lua
infos = C_Calendar.EventGetTypesDisplayOrdered()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`CalendarEventTypeDisplayInfo[]`](#calendareventtypedisplayinfo) |  |

### C_Calendar.EventHasPendingInvite

**Versions:** all flavors `[FRETM]`

```lua
hasPendingInvite = C_Calendar.EventHasPendingInvite()
```

| Return | Type | Notes |
|---|---|---|
| `hasPendingInvite` | `bool` |  |

### C_Calendar.EventHaveSettingsChanged

**Versions:** all flavors `[FRETM]`

```lua
haveSettingsChanged = C_Calendar.EventHaveSettingsChanged()
```

| Return | Type | Notes |
|---|---|---|
| `haveSettingsChanged` | `bool` |  |

### C_Calendar.EventInvite

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventInvite(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventRemoveInvite

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventRemoveInvite(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventRemoveInviteByGuid

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventRemoveInviteByGuid(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSelectInvite

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSelectInvite(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetAutoApprove

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetAutoApprove()
```

### C_Calendar.EventSetClubId

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetClubId(clubId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetDate

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetDate(month, monthDay, year)
```

| Argument | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `monthDay` | `luaIndex` |  |
| `year` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetDescription

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetDescription(description)
```

| Argument | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetInviteStatus

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetInviteStatus(eventIndex, status)
```

| Argument | Type | Notes |
|---|---|---|
| `eventIndex` | `luaIndex` |  |
| `status` | [`CalendarStatus`](CalendarConstants.md#calendarstatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetLocked

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetLocked()
```

### C_Calendar.EventSetModerator

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetModerator(inviteIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inviteIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTextureID

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetTextureID(textureIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `textureIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTime

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetTime(hour, minute)
```

| Argument | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetTitle

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetTitle(title)
```

| Argument | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSetType

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSetType(typeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `typeIndex` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventSignUp

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSignUp()
```

### C_Calendar.EventSortInvites

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventSortInvites(criterion, reverse)
```

| Argument | Type | Notes |
|---|---|---|
| `criterion` | `cstring` |  |
| `reverse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.EventTentative

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.EventTentative()
```

### C_Calendar.GetClubCalendarEvents

**Versions:** all flavors `[FRETM]`

```lua
events = C_Calendar.GetClubCalendarEvents(clubId, startTime, endTime)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `startTime` | [`CalendarTime`](Time.md#calendartime) |  |
| `endTime` | [`CalendarTime`](Time.md#calendartime) |  |

| Return | Type | Notes |
|---|---|---|
| `events` | [`CalendarDayEvent[]`](#calendardayevent) |  |

Flags: `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetDayEvent

**Versions:** all flavors `[FRETM]`

```lua
event = C_Calendar.GetDayEvent(monthOffset, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `monthOffset` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `event` | [`CalendarDayEvent`](#calendardayevent) |  |

Flags: `MayReturnNothing`, `SecretInChatMessagingLockdown`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetDefaultGuildFilter

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetDefaultGuildFilter()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarGuildFilterInfo`](#calendarguildfilterinfo) |  |

### C_Calendar.GetEventIndex

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetEventIndex()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.GetEventIndexInfo

**Versions:** all flavors `[FRETM]`

```lua
eventIndexInfo = C_Calendar.GetEventIndexInfo(eventID, monthOffset?, monthDay?)
```

| Argument | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `monthOffset` | `number?` |  |
| `monthDay` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `eventIndexInfo` | [`CalendarEventIndexInfo?`](#calendareventindexinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetEventInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetEventInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventInfo`](#calendareventinfo) |  |

Flags: `MayReturnNothing`

### C_Calendar.GetFirstPendingInvite

**Versions:** all flavors `[FRETM]`

```lua
firstPendingInvite = C_Calendar.GetFirstPendingInvite(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `firstPendingInvite` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetGuildEventInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetGuildEventInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarGuildEventInfo`](#calendarguildeventinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetGuildEventSelectionInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetGuildEventSelectionInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarEventIndexInfo`](#calendareventindexinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetHolidayInfo

**Versions:** all flavors `[FRETM]`

```lua
event = C_Calendar.GetHolidayInfo(monthOffset, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `monthOffset` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `event` | [`CalendarHolidayInfo`](#calendarholidayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetMaxCreateDate

**Versions:** all flavors `[FRETM]`

```lua
maxCreateDate = C_Calendar.GetMaxCreateDate()
```

| Return | Type | Notes |
|---|---|---|
| `maxCreateDate` | [`CalendarTime`](Time.md#calendartime) |  |

### C_Calendar.GetMinDate

**Versions:** all flavors `[FRETM]`

```lua
minDate = C_Calendar.GetMinDate()
```

| Return | Type | Notes |
|---|---|---|
| `minDate` | [`CalendarTime`](Time.md#calendartime) |  |

### C_Calendar.GetMonthInfo

**Versions:** all flavors `[FRETM]`

```lua
monthInfo = C_Calendar.GetMonthInfo(offsetMonths)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `monthInfo` | [`CalendarMonthInfo`](#calendarmonthinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetNextClubId

**Versions:** all flavors `[FRETM]`

```lua
clubId = C_Calendar.GetNextClubId()
```

| Return | Type | Notes |
|---|---|---|
| `clubId` | `ClubId?` |  |

### C_Calendar.GetNumDayEvents

**Versions:** all flavors `[FRETM]`

```lua
numDayEvents = C_Calendar.GetNumDayEvents(offsetMonths, monthDay)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `numDayEvents` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.GetNumGuildEvents

**Versions:** all flavors `[FRETM]`

```lua
numGuildEvents = C_Calendar.GetNumGuildEvents()
```

| Return | Type | Notes |
|---|---|---|
| `numGuildEvents` | `number` |  |

### C_Calendar.GetNumInvites

**Versions:** all flavors `[FRETM]`

```lua
num = C_Calendar.GetNumInvites()
```

| Return | Type | Notes |
|---|---|---|
| `num` | `number` |  |

### C_Calendar.GetNumPendingInvites

**Versions:** all flavors `[FRETM]`

```lua
num = C_Calendar.GetNumPendingInvites()
```

| Return | Type | Notes |
|---|---|---|
| `num` | `number` |  |

### C_Calendar.GetRaidInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Calendar.GetRaidInfo(offsetMonths, monthDay, eventIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CalendarRaidInfo`](#calendarraidinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Calendar.IsActionPending

**Versions:** all flavors `[FRETM]`

```lua
actionPending = C_Calendar.IsActionPending()
```

| Return | Type | Notes |
|---|---|---|
| `actionPending` | `bool` |  |

### C_Calendar.IsEventOpen

**Versions:** all flavors `[FRETM]`

```lua
isOpen = C_Calendar.IsEventOpen()
```

| Return | Type | Notes |
|---|---|---|
| `isOpen` | `bool` |  |

### C_Calendar.MassInviteCommunity

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.MassInviteCommunity(clubId, minLevel, maxLevel, maxRankOrder?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxRankOrder` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.MassInviteGuild

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.MassInviteGuild(minLevel, maxLevel, maxRankOrder)
```

| Argument | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxRankOrder` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.OpenCalendar

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.OpenCalendar()
```

### C_Calendar.OpenEvent

**Versions:** all flavors `[FRETM]`

```lua
success = C_Calendar.OpenEvent(offsetMonths, monthDay, index)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.RemoveEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.RemoveEvent()
```

### C_Calendar.SetAbsMonth

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.SetAbsMonth(month, year)
```

| Argument | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `year` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.SetMonth

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.SetMonth(offsetMonths)
```

| Argument | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.SetNextClubId

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.SetNextClubId(clubId?)
```

| Argument | Type | Notes |
|---|---|---|
| `clubId` | `ClubId?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Calendar.UpdateEvent

**Versions:** all flavors `[FRETM]`

```lua
C_Calendar.UpdateEvent()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CALENDAR_ACTION_PENDING](#calendar_action_pending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_CLOSE_EVENT](#calendar_close_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_EVENT_ALARM](#calendar_event_alarm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_NEW_EVENT](#calendar_new_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_OPEN_EVENT](#calendar_open_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_ERROR](#calendar_update_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_ERROR_WITH_COUNT](#calendar_update_error_with_count) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME](#calendar_update_error_with_player_name) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_EVENT](#calendar_update_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_EVENT_LIST](#calendar_update_event_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_GUILD_EVENTS](#calendar_update_guild_events) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_INVITE_LIST](#calendar_update_invite_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CALENDAR_UPDATE_PENDING_INVITES](#calendar_update_pending_invites) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CALENDAR_ACTION_PENDING

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `pending` | `bool` |  |

Flags: `SynchronousEvent`

### CALENDAR_CLOSE_EVENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CALENDAR_EVENT_ALARM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |

Flags: `SynchronousEvent`

### CALENDAR_NEW_EVENT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isCopy` | `bool` |  |

Flags: `SynchronousEvent`

### CALENDAR_OPEN_EVENT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `calendarType` | `cstring` |  |

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_ERROR_WITH_COUNT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |
| `count` | `number` |  |

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_ERROR_WITH_PLAYER_NAME

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `errorReason` | `cstring` |  |
| `playerName` | `cstring` |  |

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_EVENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_EVENT_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### CALENDAR_UPDATE_GUILD_EVENTS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_INVITE_LIST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasCompleteList` | `bool?` |  |

Flags: `SynchronousEvent`

### CALENDAR_UPDATE_PENDING_INVITES

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CalendarDayEvent

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `title` | `string` |  |
| `isCustomTitle` | `bool` |  |
| `startTime` | [`CalendarTime`](Time.md#calendartime) |  |
| `endTime` | [`CalendarTime`](Time.md#calendartime) |  |
| `calendarType` | `cstring` |  |
| `sequenceType` | `cstring` |  |
| `eventType` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |
| `iconTexture` | `fileID?` |  |
| `modStatus` | `cstring` |  |
| `inviteStatus` | [`CalendarStatus`](CalendarConstants.md#calendarstatus) |  |
| `invitedBy` | `string` |  |
| `difficulty` | `number` |  |
| `inviteType` | [`CalendarInviteType`](CalendarConstants.md#calendarinvitetype) |  |
| `sequenceIndex` | `luaIndex` |  |
| `numSequenceDays` | `number` |  |
| `difficultyName` | `cstring` |  |
| `dontDisplayBanner` | `bool` |  |
| `dontDisplayEnd` | `bool` |  |
| `clubID` | `ClubId` |  |
| `isLocked` | `bool` |  |

### CalendarEventIndexInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `offsetMonths` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `eventIndex` | `luaIndex` |  |

### CalendarEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `description` | `string` |  |
| `creator` | `string?` |  |
| `eventType` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |
| `repeatOption` | [`CalendarEventRepeatOptions`](CalendarConstants.md#calendareventrepeatoptions) |  |
| `maxSize` | `number` |  |
| `textureIndex` | `luaIndex?` |  |
| `time` | [`CalendarTime`](Time.md#calendartime) |  |
| `lockoutTime` | [`CalendarTime`](Time.md#calendartime) |  |
| `isLocked` | `bool` |  |
| `isAutoApprove` | `bool` |  |
| `hasPendingInvite` | `bool` |  |
| `inviteStatus` | [`CalendarStatus?`](CalendarConstants.md#calendarstatus) |  |
| `inviteType` | [`CalendarInviteType?`](CalendarConstants.md#calendarinvitetype) |  |
| `calendarType` | `string` |  |
| `communityName` | `string?` |  |

### CalendarEventInviteInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `level` | `number` |  |
| `className` | `string?` |  |
| `classFilename` | `string?` |  |
| `inviteStatus` | [`CalendarStatus?`](CalendarConstants.md#calendarstatus) |  |
| `modStatus` | `string?` |  |
| `inviteIsMine` | `bool` |  |
| `type` | [`CalendarInviteType`](CalendarConstants.md#calendarinvitetype) |  |
| `notes` | `string` |  |
| `classID` | `number?` |  |
| `guid` | `WOWGUID` |  |

### CalendarEventStatusOption

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `status` | [`CalendarStatus`](CalendarConstants.md#calendarstatus) |  |
| `statusString` | `string` |  |

### CalendarEventTextureInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `iconTexture` | `fileID` |  |
| `expansionLevel` | `number` |  |
| `difficultyId` | `number?` |  |
| `mapId` | `number?` |  |
| `isLfr` | `bool?` |  |

### CalendarEventTypeDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `displayString` | `string` |  |
| `eventType` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |

### CalendarGuildEventInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `eventID` | `CalendarEventID` |  |
| `year` | `number` |  |
| `month` | `luaIndex` |  |
| `monthDay` | `luaIndex` |  |
| `weekday` | `luaIndex` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |
| `eventType` | [`CalendarEventType`](CalendarConstants.md#calendareventtype) |  |
| `title` | `string` |  |
| `calendarType` | `string` |  |
| `texture` | `fileID` |  |
| `inviteStatus` | [`CalendarStatus`](CalendarConstants.md#calendarstatus) |  |
| `clubID` | `ClubId` |  |

### CalendarGuildFilterInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `rank` | `number` |  |

### CalendarHolidayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `texture` | `fileID` |  |
| `startTime` | [`CalendarTime?`](Time.md#calendartime) |  |
| `endTime` | [`CalendarTime?`](Time.md#calendartime) |  |

### CalendarMonthInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `month` | `luaIndex` |  |
| `year` | `number` |  |
| `numDays` | `number` |  |
| `firstWeekday` | `luaIndex` |  |

### CalendarRaidInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `calendarType` | `string` |  |
| `raidID` | `number` |  |
| `time` | [`CalendarTime`](Time.md#calendartime) |  |
| `difficulty` | `number` |  |
| `difficultyName` | `string?` |  |
