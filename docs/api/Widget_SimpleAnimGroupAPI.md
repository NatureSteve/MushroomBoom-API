# SimpleAnimGroupAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleAnimGroupAPI
- **Source file(s):** `SimpleAnimGroupAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CreateAnimation](#objcreateanimation) | ✓ | ✓ | ✓ | ✓ |
| [Finish](#objfinish) | ✓ | ✓ | ✓ | ✓ |
| [GetAnimationSpeedMultiplier](#objgetanimationspeedmultiplier) | ✓ | ✓ | ✓ | ✓ |
| [GetAnimations](#objgetanimations) | ✓ | ✓ | ✓ | ✓ |
| [GetDuration](#objgetduration) | ✓ | ✓ | ✓ | ✓ |
| [GetElapsed](#objgetelapsed) | ✓ | ✓ | ✓ | ✓ |
| [GetLoopState](#objgetloopstate) | ✓ | ✓ | ✓ | ✓ |
| [GetLooping](#objgetlooping) | ✓ | ✓ | ✓ | ✓ |
| [GetProgress](#objgetprogress) | ✓ | ✓ | ✓ | ✓ |
| [GetScript](#objgetscript) | ✓ | ✓ | ✓ | ✓ |
| [HasScript](#objhasscript) | ✓ | ✓ | ✓ | ✓ |
| [HookScript](#objhookscript) | ✓ | ✓ | ✓ | ✓ |
| [IsDone](#objisdone) | ✓ | ✓ | ✓ | ✓ |
| [IsPaused](#objispaused) | ✓ | ✓ | ✓ | ✓ |
| [IsPendingFinish](#objispendingfinish) | ✓ | ✓ | ✓ | ✓ |
| [IsPlaying](#objisplaying) | ✓ | ✓ | ✓ | ✓ |
| [IsReverse](#objisreverse) | ✓ | ✓ | ✓ | ✓ |
| [IsSetToFinalAlpha](#objissettofinalalpha) | ✓ | ✓ | ✓ | ✓ |
| [Pause](#objpause) | ✓ | ✓ | ✓ | ✓ |
| [Play](#objplay) | ✓ | ✓ | ✓ | ✓ |
| [RemoveAnimations](#objremoveanimations) | ✓ | ✓ | ✓ | ✓ |
| [Restart](#objrestart) | ✓ | ✓ | ✓ | ✓ |
| [SetAnimationSpeedMultiplier](#objsetanimationspeedmultiplier) | ✓ | ✓ | ✓ | ✓ |
| [SetLooping](#objsetlooping) | ✓ | ✓ | ✓ | ✓ |
| [SetPlaying](#objsetplaying) | ✓ | ✓ | ✓ | ✓ |
| [SetScript](#objsetscript) | ✓ | ✓ | ✓ | ✓ |
| [SetToFinalAlpha](#objsettofinalalpha) | ✓ | ✓ | ✓ | ✓ |
| [Stop](#objstop) | ✓ | ✓ | ✓ | ✓ |

### CreateAnimation

**Versions:** all flavors `[RETM]`

```lua
anim = obj:CreateAnimation(animationType?, name?, templateName?)
```

| Argument | Type | Notes |
|---|---|---|
| `animationType` | `cstring?` |  |
| `name` | `cstring?` |  |
| `templateName` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `anim` | `SimpleAnim` |  |

Flags: `SecretArguments=NotAllowed`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.AddAnimations'}]`

### Finish

**Versions:** all flavors `[RETM]`

```lua
obj:Finish()
```

### GetAnimationSpeedMultiplier

**Versions:** all flavors `[RETM]`

```lua
animationSpeedMultiplier = obj:GetAnimationSpeedMultiplier()
```

| Return | Type | Notes |
|---|---|---|
| `animationSpeedMultiplier` | `number` |  |

### GetAnimations

**Versions:** all flavors `[RETM]`

```lua
anims = obj:GetAnimations()
```

| Return | Type | Notes |
|---|---|---|
| `anims` | `SimpleAnim` | stride 1 |

### GetDuration

**Versions:** all flavors `[RETM]`

```lua
durationSec = obj:GetDuration()
```

| Return | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |

### GetElapsed

**Versions:** all flavors `[RETM]`

```lua
elapsedSec = obj:GetElapsed()
```

| Return | Type | Notes |
|---|---|---|
| `elapsedSec` | `number` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetLoopState

**Versions:** all flavors `[RETM]`

```lua
loopState = obj:GetLoopState()
```

| Return | Type | Notes |
|---|---|---|
| `loopState` | `cstring` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetLooping

**Versions:** all flavors `[RETM]`

```lua
loopType = obj:GetLooping()
```

| Return | Type | Notes |
|---|---|---|
| `loopType` | `LoopType` |  |

### GetProgress

**Versions:** all flavors `[RETM]`

```lua
progress = obj:GetProgress()
```

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### GetScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
script = obj:GetScript(scriptTypeName, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `script` | `LuaFunctionReference` |  |

Flags: `RequiresSupportedScript`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
script = obj:GetScript(scriptTypeName, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `bindingType` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `script` | `luaFunction` |  |

### HasScript

**Versions:** all flavors `[RETM]`

```lua
hasScript = obj:HasScript(scriptName)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptName` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `hasScript` | `bool` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ObjectType']`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### HookScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
success = obj:HookScript(scriptTypeName, script, bindingType)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference` |  |
| `bindingType` | [`ScriptBindingType`](SimpleFrameScriptObjectConstants.md#scriptbindingtype) | default `Extrinsic` |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:HookScript(scriptTypeName, script, bindingType?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction` |  |
| `bindingType` | `number?` |  |

### IsDone

**Versions:** all flavors `[RETM]`

```lua
isDone = obj:IsDone()
```

| Return | Type | Notes |
|---|---|---|
| `isDone` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsPaused

**Versions:** all flavors `[RETM]`

```lua
isPaused = obj:IsPaused()
```

| Return | Type | Notes |
|---|---|---|
| `isPaused` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsPendingFinish

**Versions:** all flavors `[RETM]`

```lua
isPendingFinish = obj:IsPendingFinish()
```

| Return | Type | Notes |
|---|---|---|
| `isPendingFinish` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsPlaying

**Versions:** all flavors `[RETM]`

```lua
isPlaying = obj:IsPlaying()
```

| Return | Type | Notes |
|---|---|---|
| `isPlaying` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsReverse

**Versions:** all flavors `[RETM]`

```lua
isReverse = obj:IsReverse()
```

| Return | Type | Notes |
|---|---|---|
| `isReverse` | `bool` |  |

Flags: `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.QueryAnimationProgress'}]`

### IsSetToFinalAlpha

**Versions:** all flavors `[RETM]`

```lua
isSetToFinalAlpha = obj:IsSetToFinalAlpha()
```

| Return | Type | Notes |
|---|---|---|
| `isSetToFinalAlpha` | `bool` |  |

### Pause

**Versions:** all flavors `[RETM]`

```lua
obj:Pause()
```

### Play

**Versions:** all flavors `[RETM]`

```lua
obj:Play(reverse, offset)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |
| `offset` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### RemoveAnimations

**Versions:** all flavors `[RETM]`

```lua
obj:RemoveAnimations()
```

### Restart

**Versions:** all flavors `[RETM]`

```lua
obj:Restart(reverse, offset)
```

| Argument | Type | Notes |
|---|---|---|
| `reverse` | `bool` | default `False` |
| `offset` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAnimationSpeedMultiplier

**Versions:** all flavors `[RETM]`

```lua
obj:SetAnimationSpeedMultiplier(animationSpeedMultiplier)
```

| Argument | Type | Notes |
|---|---|---|
| `animationSpeedMultiplier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetLooping

**Versions:** all flavors `[RETM]`

```lua
obj:SetLooping(loopType)
```

| Argument | Type | Notes |
|---|---|---|
| `loopType` | `LoopType` |  |

Flags: `SecretArguments=NotAllowed`

### SetPlaying

**Versions:** all flavors `[RETM]`

```lua
obj:SetPlaying(play)
```

| Argument | Type | Notes |
|---|---|---|
| `play` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetScript

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `ScriptTypeName` |  |
| `script` | `LuaFunctionReference?` |  |

Flags: `RequiresAssignableScript`, `SecretArguments=AllowedWhenUntainted`, `ChecksForbiddenAspects=[{'Argument': 'self', 'Aspect': 'Enum.ForbiddenAspect.ScriptBindings'}]`

**Signature in Era, TBC, MoP:**

```lua
obj:SetScript(scriptTypeName, script?)
```

| Argument | Type | Notes |
|---|---|---|
| `scriptTypeName` | `cstring` |  |
| `script` | `luaFunction?` |  |

### SetToFinalAlpha

**Versions:** all flavors `[RETM]`

```lua
obj:SetToFinalAlpha(setToFinalAlpha)
```

| Argument | Type | Notes |
|---|---|---|
| `setToFinalAlpha` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Stop

**Versions:** all flavors `[RETM]`

```lua
obj:Stop()
```
