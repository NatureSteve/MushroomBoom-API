# C_PingSecure

- **Present in:** all flavors
- **Namespace:** `C_PingSecure` (functions are called as `C_PingSecure.Name(...)`)
- **Blizzard system name(s):** PingManagerSecure
- **Source file(s):** `PingManagerSecureDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearHitTestPingInfo](#c_pingsecureclearhittestpinginfo) | ◦ | ◦ | · | · | · |
| [CreateFrame](#c_pingsecurecreateframe) | ◦ | ◦ | · | · | · |
| [DisplayError](#c_pingsecuredisplayerror) | ◦ | ◦ | · | · | · |
| [GetTargetPingReceiver](#c_pingsecuregettargetpingreceiver) | ◦ | ◦ | · | · | · |
| [SendHitTestPing](#c_pingsecuresendhittestping) | ◦ | ◦ | · | · | · |
| [SendPlayerItemPing](#c_pingsecuresendplayeritemping) | ◦ | ◦ | · | · | · |
| [SendPlayerSpellCategoryPing](#c_pingsecuresendplayerspellcategoryping) | ◦ | ◦ | · | · | · |
| [SendPlayerSpellPing](#c_pingsecuresendplayerspellping) | ◦ | ◦ | · | · | · |
| [SendUnitPing](#c_pingsecuresendunitping) | ◦ | ◦ | · | · | · |
| [SetHitTestPingTarget](#c_pingsecuresethittestpingtarget) | ◦ | ◦ | · | · | · |
| [SetHitTestTargetAndSendPing](#c_pingsecuresethittesttargetandsendping) | ◦ | ◦ | · | · | · |
| [SetPendingPingOffScreenCallback](#c_pingsecuresetpendingpingoffscreencallback) | ◦ | ◦ | · | · | · |
| [SetPingCooldownStartedCallback](#c_pingsecuresetpingcooldownstartedcallback) | ◦ | ◦ | · | · | · |
| [SetPingPinFrameAddedCallback](#c_pingsecuresetpingpinframeaddedcallback) | ◦ | ◦ | · | · | · |
| [SetPingPinFrameRemovedCallback](#c_pingsecuresetpingpinframeremovedcallback) | ◦ | ◦ | · | · | · |
| [SetPingPinFrameScreenClampStateUpdatedCallback](#c_pingsecuresetpingpinframescreenclampstateupdatedcallback) | ◦ | ◦ | · | · | · |
| [SetPingRadialWheelCreatedCallback](#c_pingsecuresetpingradialwheelcreatedcallback) | ◦ | ◦ | · | · | · |
| [SetSendMacroPingCallback](#c_pingsecuresetsendmacropingcallback) | ◦ | ◦ | · | · | · |
| [SetTogglePingListenerCallback](#c_pingsecuresettogglepinglistenercallback) | ◦ | ◦ | · | · | · |

### C_PingSecure.ClearHitTestPingInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.ClearHitTestPingInfo()
```

Flags: `HasRestrictions`

### C_PingSecure.CreateFrame

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.CreateFrame()
```

Flags: `HasRestrictions`

### C_PingSecure.DisplayError

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.DisplayError(error)
```

| Argument | Type | Notes |
|---|---|---|
| `error` | `cstring` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.GetTargetPingReceiver

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
frame = C_PingSecure.GetTargetPingReceiver(mousePosX, mousePosY)
```

| Argument | Type | Notes |
|---|---|---|
| `mousePosX` | `number` |  |
| `mousePosY` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `frame` | `ScriptRegion` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SendHitTestPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SendHitTestPing(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType?`](PingConstants.md#pingsubjecttype) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SendPlayerItemPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SendPlayerItemPing(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SendPlayerSpellCategoryPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SendPlayerSpellCategoryPing(spellCategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellCategoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SendPlayerSpellPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SendPlayerSpellPing(spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SendUnitPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SendUnitPing(target, type?, isPlayerResource?)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `WOWGUID` |  |
| `type` | [`PingSubjectType?`](PingConstants.md#pingsubjecttype) |  |
| `isPlayerResource` | `bool?` | Player unit frame contextual pings have the optional ability to call out the player's health and in some cases mana. This field does nothing for non player pings. |

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetHitTestPingTarget

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
state = C_PingSecure.SetHitTestPingTarget(mousePosX, mousePosY, forcePointPing?)
```

| Argument | Type | Notes |
|---|---|---|
| `mousePosX` | `number` |  |
| `mousePosY` | `number` |  |
| `forcePointPing` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | [`PingSetTargetState`](PingConstants.md#pingsettargetstate) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetHitTestTargetAndSendPing

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
result = C_PingSecure.SetHitTestTargetAndSendPing()
```

| Return | Type | Notes |
|---|---|---|
| `result` | [`SendPingResult`](#sendpingresult) |  |

Flags: `HasRestrictions`

### C_PingSecure.SetPendingPingOffScreenCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPendingPingOffScreenCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PendingPingOffScreenCallback`](#pendingpingoffscreencallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetPingCooldownStartedCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPingCooldownStartedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingCooldownStartedCallback`](#pingcooldownstartedcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetPingPinFrameAddedCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPingPinFrameAddedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameAddedCallback`](#pingpinframeaddedcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetPingPinFrameRemovedCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPingPinFrameRemovedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameRemovedCallback`](#pingpinframeremovedcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPingPinFrameScreenClampStateUpdatedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingPinFrameScreenClampStateUpdatedCallback`](#pingpinframescreenclampstateupdatedcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetPingRadialWheelCreatedCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetPingRadialWheelCreatedCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`PingRadialWheelCreatedCallback`](#pingradialwheelcreatedcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetSendMacroPingCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetSendMacroPingCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`SendMacroPingCallback`](#sendmacropingcallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_PingSecure.SetTogglePingListenerCallback

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_PingSecure.SetTogglePingListenerCallback(cb)
```

| Argument | Type | Notes |
|---|---|---|
| `cb` | [`TogglePingListenerCallback`](#togglepinglistenercallback) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [UNIT_PING_PIN_ADDED](#unit_ping_pin_added) | ✓ | ✓ | · | · | · |
| [UNIT_PING_PIN_REMOVED](#unit_ping_pin_removed) | ✓ | ✓ | · | · | · |

### UNIT_PING_PIN_ADDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |
| `uiTextureKit` | `textureKit` |  |

Flags: `SynchronousEvent`, `HasRestrictions`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` is refused.**

### UNIT_PING_PIN_REMOVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

Flags: `SynchronousEvent`, `HasRestrictions`

**Addon test, Forever 1.60.1 (71346): `RegisterEvent` is refused.**

## Types (enums, structures, constants)

### PendingPingOffScreenCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function()
```

### PingActionCooldownUIInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `durationMs` | `number` | default `0` |
| `remainingMs` | `number` | default `0` |

### PingActionUIInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` | default `0` |
| `itemID` | `number` | default `0` |
| `textureFileDataID` | `number` | default `0` |
| `cooldownInfo` | [`PingActionCooldownUIInfo?`](#pingactioncooldownuiinfo) |  |
| `spellCategoryID` | `number` | default `0` |

### PingCooldownStartedCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(info: PingCooldownInfo)
```

### PingPinFrameAddedCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(region: ScriptRegion, uiTextureKit: textureKit, isWorldPoint: bool, actionInfo: PingActionUIInfo?)
```

### PingPinFrameRemovedCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(region: ScriptRegion)
```

### PingPinFrameScreenClampStateUpdatedCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(region: ScriptRegion, state: bool)
```

### PingRadialWheelCreatedCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(region: ScriptRegion)
```

### SendMacroPingCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(macroInfo: PingMacroInfo)
```

### SendPingResult

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType?`](PingConstants.md#pingsubjecttype) |  |
| `result` | [`PingResult`](PingConstants.md#pingresult) |  |

### TogglePingListenerCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(down: bool)
```
