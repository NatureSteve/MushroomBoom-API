# FrameAPINamePlate

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPINamePlate
- **Source file(s):** `FrameAPINamePlateDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanChangeHitTestPoints](#objcanchangehittestpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearAllHitTestPoints](#objclearallhittestpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHitTestPoints](#objgethittestpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllHitTestPoints](#objsetallhittestpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHitTestPoints](#objsethittestpoints) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetStackingBoundsFrame](#objsetstackingboundsframe) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CanChangeHitTestPoints

**Versions:** all flavors `[FRETM]`

```lua
canChangeHitTestPoints = obj:CanChangeHitTestPoints()
```

> Returns true if this nameplate permits changes to its hit-test points. Updates are normally blocked for tainted code during combat, except on the tick a unit is first assigned or when untainted code updates hit-test points on the same tick.

| Return | Type | Notes |
|---|---|---|
| `canChangeHitTestPoints` | `bool` |  |

### ClearAllHitTestPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearAllHitTestPoints()
```

> Clears the anchor points that determine where the mouse interacts with the nameplate.

Flags: `RequiresCanChangeHitTestPoints`

### GetHitTestPoints

**Versions:** all flavors `[FRETM]`

```lua
anchors = obj:GetHitTestPoints()
```

> Returns the anchor points that determine where the mouse interacts with the nameplate.

| Return | Type | Notes |
|---|---|---|
| `anchors` | [`AnchorBinding[]`](UIShared.md#anchorbinding) |  |

### SetAllHitTestPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAllHitTestPoints(relativeTo)
```

> Sets the anchor points that determine where the mouse interacts with the nameplate to fully encompass the target region.

| Argument | Type | Notes |
|---|---|---|
| `relativeTo` | `ScriptRegion` |  |

Flags: `RequiresCanChangeHitTestPoints`, `SecretArguments=AllowedWhenUntainted`

### SetHitTestPoints

**Versions:** all flavors `[FRETM]`

```lua
obj:SetHitTestPoints(anchors)
```

> Sets the anchor points that determine where the mouse interacts with the nameplate.

| Argument | Type | Notes |
|---|---|---|
| `anchors` | [`AnchorBinding[]`](UIShared.md#anchorbinding) | List of anchor points to use for hit testing. All existing points will be cleared. |

Flags: `RequiresCanChangeHitTestPoints`, `SecretArguments=AllowedWhenUntainted`

### SetStackingBoundsFrame

**Versions:** all flavors `[FRETM]`

```lua
obj:SetStackingBoundsFrame(frame)
```

| Argument | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresCanChangeHitTestPoints` | Precondition | Error | ✓ | ✓ | ✓ | ✓ | ✓ |
