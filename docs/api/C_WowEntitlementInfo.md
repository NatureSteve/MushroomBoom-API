# C_WowEntitlementInfo

- **Present in:** all flavors
- **Namespace:** `C_WowEntitlementInfo` (functions are called as `C_WowEntitlementInfo.Name(...)`)
- **Blizzard system name(s):** WowEntitlementInfo
- **Source file(s):** `WowEntitlementInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ENTITLEMENT_DELIVERED](#entitlement_delivered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAF_ENTITLEMENT_DELIVERED](#raf_entitlement_delivered) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ENTITLEMENT_DELIVERED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `entitlementType` | [`WoWEntitlementType`](#wowentitlementtype) |  |
| `textureID` | `number` |  |
| `name` | `string` |  |
| `payloadID` | `number?` |  |
| `showFancyToast` | `bool` |  |

Flags: `SynchronousEvent`

### RAF_ENTITLEMENT_DELIVERED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `entitlementType` | [`WoWEntitlementType`](#wowentitlementtype) |  |
| `textureID` | `number` |  |
| `name` | `string` |  |
| `payloadID` | `number?` |  |
| `showFancyToast` | `bool` |  |
| `rafVersion` | [`RecruitAFriendRewardsVersion`](RecruitAFriendShared.md#recruitafriendrewardsversion) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### WoWEntitlementType

Lua: `Enum.WoWEntitlementType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Item` | 0 |
| `Mount` | 1 |
| `Battlepet` | 2 |
| `Toy` | 3 |
| `Appearance` | 4 |
| `AppearanceSet` | 5 |
| `GameTime` | 6 |
| `Title` | 7 |
| `Illusion` | 8 |
| `Invalid` | 9 |
