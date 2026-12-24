# FrameAPIUnitPositionFrame

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIUnitPositionFrame
- **Source file(s):** `FrameAPIUnitPositionFrameDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddUnit](#objaddunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearUnits](#objclearunits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FinalizeUnits](#objfinalizeunits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMouseOverUnits](#objgetmouseoverunits) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerPingScale](#objgetplayerpingscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUiMapID](#objgetuimapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerPingScale](#objsetplayerpingscale) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlayerPingTexture](#objsetplayerpingtexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUiMapID](#objsetuimapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUnitColor](#objsetunitcolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartPlayerPing](#objstartplayerping) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StopPlayerPing](#objstopplayerping) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AddUnit

**Versions:** all flavors `[FRETM]`

```lua
obj:AddUnit(unitTokenString, asset, width?, height?, r?, g?, b?, a?, sublayer?, showFacing?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitTokenString` | `cstring` |  |
| `asset` | `TextureAssetDisk` |  |
| `width` | `uiUnit?` |  |
| `height` | `uiUnit?` |  |
| `r` | `number?` |  |
| `g` | `number?` |  |
| `b` | `number?` |  |
| `a` | `number?` |  |
| `sublayer` | `number?` |  |
| `showFacing` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ClearUnits

**Versions:** all flavors `[FRETM]`

```lua
obj:ClearUnits()
```

### FinalizeUnits

**Versions:** all flavors `[FRETM]`

```lua
obj:FinalizeUnits()
```

### GetMouseOverUnits

**Versions:** all flavors `[FRETM]`

```lua
units, ... = obj:GetMouseOverUnits()
```

| Return | Type | Notes |
|---|---|---|
| `units` | [`UnitTokenType`](UnitShared.md#unittokentype) | stride 1 |

### GetPlayerPingScale

**Versions:** all flavors `[FRETM]`

```lua
scale = obj:GetPlayerPingScale()
```

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

### GetUiMapID

**Versions:** all flavors `[FRETM]`

```lua
mapID = obj:GetUiMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### SetPlayerPingScale

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPlayerPingScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPlayerPingTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetPlayerPingTexture(textureType, asset, width, height)
```

| Argument | Type | Notes |
|---|---|---|
| `textureType` | [`PingTextureType`](SharedScriptObjectUnitPositionFrame.md#pingtexturetype) |  |
| `asset` | `FileAsset` |  |
| `width` | `uiUnit` | default `0` |
| `height` | `uiUnit` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUiMapID

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUiMapID(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUnitColor

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUnitColor(unit, colorR, colorG, colorB, colorA)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | [`UnitTokenType`](UnitShared.md#unittokentype) |  |
| `colorR` | `number` |  |
| `colorG` | `number` |  |
| `colorB` | `number` |  |
| `colorA` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### StartPlayerPing

**Versions:** all flavors `[FRETM]`

```lua
obj:StartPlayerPing(duration, fadeDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `duration` | `number` | default `0` |
| `fadeDuration` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### StopPlayerPing

**Versions:** all flavors `[FRETM]`

```lua
obj:StopPlayerPing()
```
