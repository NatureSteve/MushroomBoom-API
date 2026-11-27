# C_GMTicketInfo

- **Present in:** all flavors
- **Namespace:** `C_GMTicketInfo` (functions are called as `C_GMTicketInfo.Name(...)`)
- **Blizzard system name(s):** GMTicketInfo
- **Source file(s):** `GMTicketInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GM_PLAYER_INFO](#gm_player_info) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_RESTORATION_BUTTON_STATUS](#item_restoration_button_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PETITION_CLOSED](#petition_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PETITION_SHOW](#petition_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_REPORT_SUBMITTED](#player_report_submitted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUICK_TICKET_SYSTEM_STATUS](#quick_ticket_system_status) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUICK_TICKET_THROTTLE_CHANGED](#quick_ticket_throttle_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_WEB_TICKET](#update_web_ticket) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GM_PLAYER_INFO

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `info` | `cstring` |  |

Flags: `SynchronousEvent`

### ITEM_RESTORATION_BUTTON_STATUS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PETITION_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PETITION_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_REPORT_SUBMITTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `invitedByGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### QUICK_TICKET_SYSTEM_STATUS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUICK_TICKET_THROTTLE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_WEB_TICKET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasTicket` | `bool` |  |
| `numTickets` | `number?` |  |
| `ticketStatus` | `number?` |  |
| `caseIndex` | `number?` |  |
| `waitTimeMinutes` | `number?` |  |
| `waitMessage` | `cstring?` |  |
| `caseTitle` | `cstring?` |  |
| `caseDescription` | `cstring?` |  |

Flags: `SynchronousEvent`
