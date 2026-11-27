# SimpleScrollFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** SimpleScrollFrameAPI
- **Source file(s):** `SimpleScrollFrameAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetHorizontalScroll](#objgethorizontalscroll) | ✓ | ✓ | ✓ | ✓ |
| [GetHorizontalScrollRange](#objgethorizontalscrollrange) | ✓ | ✓ | ✓ | ✓ |
| [GetScrollChild](#objgetscrollchild) | ✓ | ✓ | ✓ | ✓ |
| [GetVerticalScroll](#objgetverticalscroll) | ✓ | ✓ | ✓ | ✓ |
| [GetVerticalScrollRange](#objgetverticalscrollrange) | ✓ | ✓ | ✓ | ✓ |
| [SetHorizontalScroll](#objsethorizontalscroll) | ✓ | ✓ | ✓ | ✓ |
| [SetScrollChild](#objsetscrollchild) | ✓ | ✓ | ✓ | ✓ |
| [SetVerticalScroll](#objsetverticalscroll) | ✓ | ✓ | ✓ | ✓ |
| [UpdateScrollChildRect](#objupdatescrollchildrect) | ✓ | ✓ | ✓ | ✓ |

### GetHorizontalScroll

**Versions:** all flavors `[RETM]`

```lua
offset = obj:GetHorizontalScroll()
```

| Return | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ScrollOffset']`

### GetHorizontalScrollRange

**Versions:** all flavors `[RETM]`

```lua
range = obj:GetHorizontalScrollRange()
```

| Return | Type | Notes |
|---|---|---|
| `range` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ScrollRange']`

### GetScrollChild

**Versions:** all flavors `[RETM]`

```lua
scrollChild = obj:GetScrollChild()
```

| Return | Type | Notes |
|---|---|---|
| `scrollChild` | `SimpleFrame` |  |

### GetVerticalScroll

**Versions:** all flavors `[RETM]`

```lua
offset = obj:GetVerticalScroll()
```

| Return | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ScrollOffset']`

### GetVerticalScrollRange

**Versions:** all flavors `[RETM]`

```lua
range = obj:GetVerticalScrollRange()
```

| Return | Type | Notes |
|---|---|---|
| `range` | `uiUnit` |  |

Flags: `SecretReturnsForAspect=['Enum.SecretAspect.ScrollRange']`

### SetHorizontalScroll

**Versions:** all flavors `[RETM]`

```lua
obj:SetHorizontalScroll(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.ScrollOffset']`, `SecretArguments=AllowedWhenUntainted`

### SetScrollChild

**Versions:** all flavors `[RETM]`

```lua
obj:SetScrollChild(scrollChild)
```

| Argument | Type | Notes |
|---|---|---|
| `scrollChild` | `SimpleFrame` |  |

Flags: `IsProtectedFunction`, `CheckAllowChangeParent`, `SecretArguments=AllowedWhenUntainted`

### SetVerticalScroll

**Versions:** all flavors `[RETM]`

```lua
obj:SetVerticalScroll(offset)
```

| Argument | Type | Notes |
|---|---|---|
| `offset` | `uiUnit` |  |

Flags: `IsProtectedFunction`, `SecretArgumentsAddAspect=['Enum.SecretAspect.ScrollOffset']`, `SecretArguments=AllowedWhenUntainted`

### UpdateScrollChildRect

**Versions:** all flavors `[RETM]`

```lua
obj:UpdateScrollChildRect()
```
