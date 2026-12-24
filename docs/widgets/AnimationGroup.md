# AnimationGroup

- **Present in:** all flavors
- **Inherits:** [Object](Object.md), [ScriptObject](ScriptObject.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `CreateAnimation` | ✓ | ✓ | ✓ | ✓ | ✓ | [`anim = AnimationGroup:CreateAnimation(animationType?, name?, templateName?)`](../api/Widget_SimpleAnimGroupAPI.md#createanimation) |
| `Finish` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:Finish()`](../api/Widget_SimpleAnimGroupAPI.md#finish) |
| `GetAnimationSpeedMultiplier` | ✓ | ✓ | ✓ | ✓ | ✓ | [`animationSpeedMultiplier = AnimationGroup:GetAnimationSpeedMultiplier()`](../api/Widget_SimpleAnimGroupAPI.md#getanimationspeedmultiplier) |
| `GetAnimations` | ✓ | ✓ | ✓ | ✓ | ✓ | [`anims, ... = AnimationGroup:GetAnimations()`](../api/Widget_SimpleAnimGroupAPI.md#getanimations) |
| `GetDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | [`duration = AnimationGroup:GetDuration()`](../api/Widget_DurationTextBindingObjectAPI.md#getduration) |
| `GetElapsed` | ✓ | ✓ | ✓ | ✓ | ✓ | [`elapsedSec = AnimationGroup:GetElapsed()`](../api/Widget_SimpleAnimAPI.md#getelapsed) |
| `GetLoopState` | ✓ | ✓ | ✓ | ✓ | ✓ | [`loopState = AnimationGroup:GetLoopState()`](../api/Widget_SimpleAnimGroupAPI.md#getloopstate) |
| `GetLooping` | ✓ | ✓ | ✓ | ✓ | ✓ | [`loopType = AnimationGroup:GetLooping()`](../api/Widget_SimpleAnimGroupAPI.md#getlooping) |
| `GetProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | [`progress = AnimationGroup:GetProgress()`](../api/Widget_SimpleAnimAPI.md#getprogress) |
| `IsDone` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isDone = AnimationGroup:IsDone()`](../api/Widget_SimpleAnimAPI.md#isdone) |
| `IsPaused` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isPaused = AnimationGroup:IsPaused()`](../api/Widget_FrameAPICooldown.md#ispaused) |
| `IsPendingFinish` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isPendingFinish = AnimationGroup:IsPendingFinish()`](../api/Widget_SimpleAnimGroupAPI.md#ispendingfinish) |
| `IsPlaying` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isPlaying = AnimationGroup:IsPlaying()`](../api/Widget_SimpleAnimAPI.md#isplaying) |
| `IsReverse` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isReverse = AnimationGroup:IsReverse()`](../api/Widget_SimpleAnimGroupAPI.md#isreverse) |
| `IsSetToFinalAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isSetToFinalAlpha = AnimationGroup:IsSetToFinalAlpha()`](../api/Widget_SimpleAnimGroupAPI.md#issettofinalalpha) |
| `Pause` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:Pause()`](../api/Widget_FrameAPICooldown.md#pause) |
| `Play` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:Play()`](../api/Widget_SimpleAnimAPI.md#play) |
| `RemoveAnimations` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:RemoveAnimations()`](../api/Widget_SimpleAnimGroupAPI.md#removeanimations) |
| `Restart` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:Restart()`](../api/Widget_SimpleAnimAPI.md#restart) |
| `SetAnimationSpeedMultiplier` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:SetAnimationSpeedMultiplier(animationSpeedMultiplier)`](../api/Widget_SimpleAnimGroupAPI.md#setanimationspeedmultiplier) |
| `SetLooping` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:SetLooping(loopType)`](../api/Widget_SimpleAnimGroupAPI.md#setlooping) |
| `SetPlaying` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:SetPlaying(play)`](../api/Widget_SimpleAnimAPI.md#setplaying) |
| `SetToFinalAlpha` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:SetToFinalAlpha(setToFinalAlpha)`](../api/Widget_SimpleAnimGroupAPI.md#settofinalalpha) |
| `Stop` | ✓ | ✓ | ✓ | ✓ | ✓ | [`AnimationGroup:Stop()`](../api/Widget_SimpleAnimAPI.md#stop) |
