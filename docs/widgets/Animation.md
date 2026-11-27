# Animation

- **Present in:** all flavors
- **Inherits:** [Object](Object.md), [ScriptObject](ScriptObject.md)

| Method | Forever | Retail | Era | TBC | MoP | Signature |
|---|---|---|---|---|---|---|
| `GetDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | [`duration = Animation:GetDuration()`](../api/Widget_DurationTextBindingObjectAPI.md#getduration) |
| `GetElapsed` | ✓ | ✓ | ✓ | ✓ | ✓ | [`elapsedSec = Animation:GetElapsed()`](../api/Widget_SimpleAnimAPI.md#getelapsed) |
| `GetEndDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | [`delaySec = Animation:GetEndDelay()`](../api/Widget_SimpleAnimAPI.md#getenddelay) |
| `GetOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | [`order = Animation:GetOrder()`](../api/Widget_SimpleAnimAPI.md#getorder) |
| `GetProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | [`progress = Animation:GetProgress()`](../api/Widget_SimpleAnimAPI.md#getprogress) |
| `GetRegionParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`region = Animation:GetRegionParent()`](../api/Widget_SimpleAnimAPI.md#getregionparent) |
| `GetSmoothProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | [`progress = Animation:GetSmoothProgress()`](../api/Widget_SimpleAnimAPI.md#getsmoothprogress) |
| `GetSmoothing` | ✓ | ✓ | ✓ | ✓ | ✓ | [`weights = Animation:GetSmoothing()`](../api/Widget_SimpleAnimAPI.md#getsmoothing) |
| `GetStartDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | [`delaySec = Animation:GetStartDelay()`](../api/Widget_SimpleAnimAPI.md#getstartdelay) |
| `GetTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | [`target = Animation:GetTarget()`](../api/Widget_SimpleAnimAPI.md#gettarget) |
| `IsDelaying` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isDelaying = Animation:IsDelaying()`](../api/Widget_SimpleAnimAPI.md#isdelaying) |
| `IsDone` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isDone = Animation:IsDone()`](../api/Widget_SimpleAnimAPI.md#isdone) |
| `IsPaused` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isPaused = Animation:IsPaused()`](../api/Widget_FrameAPICooldown.md#ispaused) |
| `IsPlaying` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isPlaying = Animation:IsPlaying()`](../api/Widget_SimpleAnimAPI.md#isplaying) |
| `IsStopped` | ✓ | ✓ | ✓ | ✓ | ✓ | [`isStopped = Animation:IsStopped()`](../api/Widget_SimpleAnimAPI.md#isstopped) |
| `Pause` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:Pause()`](../api/Widget_FrameAPICooldown.md#pause) |
| `Play` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:Play()`](../api/Widget_SimpleAnimAPI.md#play) |
| `Restart` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:Restart()`](../api/Widget_SimpleAnimAPI.md#restart) |
| `SetChildKey` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Animation:SetChildKey(childKey)`](../api/Widget_SimpleAnimAPI.md#setchildkey) |
| `SetDuration` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetDuration(duration)`](../api/Widget_DurationTextBindingObjectAPI.md#setduration) |
| `SetEndDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetEndDelay(delaySec, recomputeGroupDuration)`](../api/Widget_SimpleAnimAPI.md#setenddelay) |
| `SetOrder` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetOrder(newOrder)`](../api/Widget_SimpleAnimAPI.md#setorder) |
| `SetParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetParent(parent, order?)`](../api/Widget_SimpleAnimAPI.md#setparent) |
| `SetPlaying` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetPlaying(play)`](../api/Widget_SimpleAnimAPI.md#setplaying) |
| `SetSmoothProgress` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetSmoothProgress(durationSec)`](../api/Widget_SimpleAnimAPI.md#setsmoothprogress) |
| `SetSmoothing` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetSmoothing(weights)`](../api/Widget_SimpleAnimAPI.md#setsmoothing) |
| `SetStartDelay` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:SetStartDelay(delaySec, recomputeGroupDuration)`](../api/Widget_SimpleAnimAPI.md#setstartdelay) |
| `SetTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Animation:SetTarget(target)`](../api/Widget_SimpleAnimAPI.md#settarget) |
| `SetTargetKey` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Animation:SetTargetKey(key)`](../api/Widget_SimpleAnimAPI.md#settargetkey) |
| `SetTargetName` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Animation:SetTargetName(name)`](../api/Widget_SimpleAnimAPI.md#settargetname) |
| `SetTargetParent` | ✓ | ✓ | ✓ | ✓ | ✓ | [`success = Animation:SetTargetParent()`](../api/Widget_SimpleAnimAPI.md#settargetparent) |
| `Stop` | ✓ | ✓ | ✓ | ✓ | ✓ | [`Animation:Stop()`](../api/Widget_SimpleAnimAPI.md#stop) |
