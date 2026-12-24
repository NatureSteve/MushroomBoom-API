# C_SocialRestrictions

- **Present in:** all flavors
- **Namespace:** `C_SocialRestrictions` (functions are called as `C_SocialRestrictions.Name(...)`)
- **Blizzard system name(s):** SocialRestrictions
- **Source file(s):** `SocialRestrictionsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcknowledgeAgeVerificationRestriction](#c_socialrestrictionsacknowledgeageverificationrestriction) | ✓ | ✓ | · | · | · |
| [AcknowledgeRegionalChatDisabled](#c_socialrestrictionsacknowledgeregionalchatdisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanReceiveChat](#c_socialrestrictionscanreceivechat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanSendChat](#c_socialrestrictionscansendchat) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAgeVerificationRestricted](#c_socialrestrictionsisageverificationrestricted) | ✓ | ✓ | · | · | · |
| [IsAgeVerificationRestrictedMinor](#c_socialrestrictionsisageverificationrestrictedminor) | ✓ | ✓ | · | · | · |
| [IsChatDisabled](#c_socialrestrictionsischatdisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFriendsDisabled](#c_socialrestrictionsisfriendsdisabled) | ✓ | ✓ | · | · | · |
| [IsMuted](#c_socialrestrictionsismuted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSilenced](#c_socialrestrictionsissilenced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSquelched](#c_socialrestrictionsissquelched) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetChatDisabled](#c_socialrestrictionssetchatdisabled) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_SocialRestrictions.AcknowledgeAgeVerificationRestriction

**Versions:** Forever, Retail `[FR---]`

```lua
C_SocialRestrictions.AcknowledgeAgeVerificationRestriction()
```

### C_SocialRestrictions.AcknowledgeRegionalChatDisabled

**Versions:** all flavors `[FRETM]`

```lua
C_SocialRestrictions.AcknowledgeRegionalChatDisabled()
```

### C_SocialRestrictions.CanReceiveChat

**Versions:** all flavors `[FRETM]`

```lua
canReceiveChat = C_SocialRestrictions.CanReceiveChat()
```

> Returns true if the player meets all conditions that allow them to receive chat messages.

| Return | Type | Notes |
|---|---|---|
| `canReceiveChat` | `bool` |  |

### C_SocialRestrictions.CanSendChat

**Versions:** all flavors `[FRETM]`

```lua
canSendChat = C_SocialRestrictions.CanSendChat()
```

> Returns true if the player meets all conditions that allow them to send chat messages.

| Return | Type | Notes |
|---|---|---|
| `canSendChat` | `bool` |  |

### C_SocialRestrictions.IsAgeVerificationRestricted

**Versions:** Forever, Retail `[FR---]`

```lua
restricted = C_SocialRestrictions.IsAgeVerificationRestricted()
```

> Returns true if the account is restricted by the Age Verification feature.

| Return | Type | Notes |
|---|---|---|
| `restricted` | `bool` |  |

### C_SocialRestrictions.IsAgeVerificationRestrictedMinor

**Versions:** Forever, Retail `[FR---]`

```lua
isMinor = C_SocialRestrictions.IsAgeVerificationRestrictedMinor()
```

> Returns true if the Age Verification restriction is because the account belongs to a minor, as opposed to an adult who has not yet verified their age.

| Return | Type | Notes |
|---|---|---|
| `isMinor` | `bool` |  |

Flags: `HasRestrictions`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_SocialRestrictions.IsChatDisabled

**Versions:** all flavors `[FRETM]`

```lua
disabled = C_SocialRestrictions.IsChatDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

### C_SocialRestrictions.IsFriendsDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
disabled = C_SocialRestrictions.IsFriendsDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

### C_SocialRestrictions.IsMuted

**Versions:** all flavors `[FRETM]`

```lua
isMuted = C_SocialRestrictions.IsMuted()
```

| Return | Type | Notes |
|---|---|---|
| `isMuted` | `bool` |  |

### C_SocialRestrictions.IsSilenced

**Versions:** all flavors `[FRETM]`

```lua
isSilenced = C_SocialRestrictions.IsSilenced()
```

| Return | Type | Notes |
|---|---|---|
| `isSilenced` | `bool` |  |

### C_SocialRestrictions.IsSquelched

**Versions:** all flavors `[FRETM]`

```lua
isSquelched = C_SocialRestrictions.IsSquelched()
```

| Return | Type | Notes |
|---|---|---|
| `isSquelched` | `bool` |  |

### C_SocialRestrictions.SetChatDisabled

**Versions:** all flavors `[FRETM]`

```lua
C_SocialRestrictions.SetChatDisabled(disabled)
```

| Argument | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ALERT_AGE_VERIFICATION_RESTRICTED](#alert_age_verification_restricted) | ✓ | ✓ | · | · | · |
| [ALERT_REGIONAL_CHAT_DISABLED](#alert_regional_chat_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_DISABLED_CHANGED](#chat_disabled_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHAT_DISABLED_CHANGE_FAILED](#chat_disabled_change_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ALERT_AGE_VERIFICATION_RESTRICTED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### ALERT_REGIONAL_CHAT_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHAT_DISABLED_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SynchronousEvent`

### CHAT_DISABLED_CHANGE_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `disabled` | `bool` |  |

Flags: `SynchronousEvent`
