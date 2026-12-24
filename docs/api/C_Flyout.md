# C_Flyout

- **Present in:** Forever, Retail
- **Namespace:** `C_Flyout` (functions are called as `C_Flyout.Name(...)`)
- **Blizzard system name(s):** Flyout
- **Source file(s):** `FlyoutDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FlyoutHasSpell](#c_flyoutflyouthasspell) | ✓ | ✓ | · | · | · |
| [GetFlyoutID](#c_flyoutgetflyoutid) | ✓ | ✓ | · | · | · |
| [GetFlyoutInfo](#c_flyoutgetflyoutinfo) | ✓ | ✓ | · | · | · |
| [GetFlyoutSlotInfo](#c_flyoutgetflyoutslotinfo) | ✓ | ✓ | · | · | · |
| [GetFlyoutTexture](#c_flyoutgetflyouttexture) | ✓ | ✓ | · | · | · |
| [GetNumFlyouts](#c_flyoutgetnumflyouts) | ✓ | ✓ | · | · | · |

### C_Flyout.FlyoutHasSpell

**Versions:** Forever, Retail `[FR---]`

```lua
hasSpell = C_Flyout.FlyoutHasSpell(flyoutID, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSpell` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutID

**Versions:** Forever, Retail `[FR---]`

```lua
flyoutID = C_Flyout.GetFlyoutID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_Flyout.GetFlyoutInfo(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`FlyoutInfo`](#flyoutinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutSlotInfo

**Versions:** Forever, Retail `[FR---]`

```lua
slotInfo = C_Flyout.GetFlyoutSlotInfo(flyoutID, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `slotInfo` | [`FlyoutSlotInfo`](#flyoutslotinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetFlyoutTexture

**Versions:** Forever, Retail `[FR---]`

```lua
textureID = C_Flyout.GetFlyoutTexture(flyoutID)
```

| Argument | Type | Notes |
|---|---|---|
| `flyoutID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `textureID` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_Flyout.GetNumFlyouts

**Versions:** Forever, Retail `[FR---]`

```lua
numFlyouts = C_Flyout.GetNumFlyouts()
```

| Return | Type | Notes |
|---|---|---|
| `numFlyouts` | `number` |  |

## Types (enums, structures, constants)

### FlyoutInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `numSlots` | `number` |  |
| `isKnown` | `bool` |  |

### FlyoutSlotInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `overrideSpellID` | `number` |  |
| `isKnown` | `bool` |  |
| `name` | `string?` |  |
| `specID` | `number?` |  |
