# C_BehavioralMessaging

- **Present in:** all flavors
- **Namespace:** `C_BehavioralMessaging` (functions are called as `C_BehavioralMessaging.Name(...)`)
- **Blizzard system name(s):** BehavioralMessaging
- **Source file(s):** `BehavioralMessagingDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SendNotificationReceipt](#c_behavioralmessagingsendnotificationreceipt) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_BehavioralMessaging.SendNotificationReceipt

**Versions:** all flavors `[FRETM]`

```lua
C_BehavioralMessaging.SendNotificationReceipt(dbId, openTimeSeconds, readTimeSeconds)
```

| Argument | Type | Notes |
|---|---|---|
| `dbId` | `NotificationDbId` |  |
| `openTimeSeconds` | `number` |  |
| `readTimeSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BEHAVIORAL_NOTIFICATION](#behavioral_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BEHAVIORAL_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `notificationType` | `string` |  |
| `dbId` | `NotificationDbId` |  |

Flags: `SynchronousEvent`
