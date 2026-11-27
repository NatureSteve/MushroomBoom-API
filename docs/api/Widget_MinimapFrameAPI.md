# MinimapFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** MinimapFrameAPI
- **Source file(s):** `MinimapFrameAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetPingPosition](#objgetpingposition) | ✓ | ✓ | ✓ | ✓ |
| [GetZoom](#objgetzoom) | ✓ | ✓ | ✓ | ✓ |
| [GetZoomLevels](#objgetzoomlevels) | ✓ | ✓ | ✓ | ✓ |
| [PingLocation](#objpinglocation) | ✓ | ✓ | ✓ | ✓ |
| [SetArchBlobInsideAlpha](#objsetarchblobinsidealpha) | ✓ | · | · | · |
| [SetArchBlobInsideTexture](#objsetarchblobinsidetexture) | ✓ | · | · | · |
| [SetArchBlobOutsideAlpha](#objsetarchbloboutsidealpha) | ✓ | · | · | · |
| [SetArchBlobOutsideTexture](#objsetarchbloboutsidetexture) | ✓ | · | · | · |
| [SetArchBlobRingAlpha](#objsetarchblobringalpha) | ✓ | · | · | · |
| [SetArchBlobRingScalar](#objsetarchblobringscalar) | ✓ | · | · | · |
| [SetArchBlobRingTexture](#objsetarchblobringtexture) | ✓ | · | · | · |
| [SetBlipTexture](#objsetbliptexture) | · | ✓ | ✓ | ✓ |
| [SetCorpsePOIArrowTexture](#objsetcorpsepoiarrowtexture) | · | ✓ | ✓ | ✓ |
| [SetIconScale](#objseticonscale) | ✓ | · | · | · |
| [SetIconTexture](#objseticontexture) | · | ✓ | ✓ | ✓ |
| [SetMaskTexture](#objsetmasktexture) | ✓ | ✓ | ✓ | ✓ |
| [SetPOIArrowTexture](#objsetpoiarrowtexture) | · | ✓ | ✓ | ✓ |
| [SetPlayerTexture](#objsetplayertexture) | · | ✓ | ✓ | ✓ |
| [SetQuestBlobInsideAlpha](#objsetquestblobinsidealpha) | ✓ | · | · | · |
| [SetQuestBlobInsideTexture](#objsetquestblobinsidetexture) | ✓ | · | · | · |
| [SetQuestBlobOutsideAlpha](#objsetquestbloboutsidealpha) | ✓ | · | · | · |
| [SetQuestBlobOutsideTexture](#objsetquestbloboutsidetexture) | ✓ | · | · | · |
| [SetQuestBlobRingAlpha](#objsetquestblobringalpha) | ✓ | · | · | · |
| [SetQuestBlobRingScalar](#objsetquestblobringscalar) | ✓ | · | · | · |
| [SetQuestBlobRingTexture](#objsetquestblobringtexture) | ✓ | · | · | · |
| [SetStaticPOIArrowTexture](#objsetstaticpoiarrowtexture) | · | ✓ | ✓ | ✓ |
| [SetTaskBlobInsideAlpha](#objsettaskblobinsidealpha) | ✓ | · | · | · |
| [SetTaskBlobInsideTexture](#objsettaskblobinsidetexture) | ✓ | · | · | · |
| [SetTaskBlobOutsideAlpha](#objsettaskbloboutsidealpha) | ✓ | · | · | · |
| [SetTaskBlobOutsideTexture](#objsettaskbloboutsidetexture) | ✓ | · | · | · |
| [SetTaskBlobRingAlpha](#objsettaskblobringalpha) | ✓ | · | · | · |
| [SetTaskBlobRingScalar](#objsettaskblobringscalar) | ✓ | · | · | · |
| [SetTaskBlobRingTexture](#objsettaskblobringtexture) | ✓ | · | · | · |
| [SetZoom](#objsetzoom) | ✓ | ✓ | ✓ | ✓ |
| [UpdateBlips](#objupdateblips) | ✓ | ✓ | ✓ | ✓ |

### GetPingPosition

**Versions:** all flavors `[RETM]`

```lua
positionX, positionY = obj:GetPingPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |

### GetZoom

**Versions:** all flavors `[RETM]`

```lua
zoomFactor = obj:GetZoom()
```

| Return | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

### GetZoomLevels

**Versions:** all flavors `[RETM]`

```lua
zoomLevels = obj:GetZoomLevels()
```

| Return | Type | Notes |
|---|---|---|
| `zoomLevels` | `number` |  |

### PingLocation

**Versions:** all flavors `[RETM]`

```lua
obj:PingLocation(locationX, locationY)
```

| Argument | Type | Notes |
|---|---|---|
| `locationX` | `number` |  |
| `locationY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobInsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobInsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobOutsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobOutsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingScalar

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingTexture

**Versions:** Retail `[R---]`

```lua
obj:SetArchBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBlipTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetBlipTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetCorpsePOIArrowTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetCorpsePOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetIconScale

**Versions:** Retail `[R---]`

```lua
obj:SetIconScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIconTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetIconTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetMaskTexture

**Versions:** all flavors `[RETM]`

```lua
obj:SetMaskTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPOIArrowTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetPOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetPlayerTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetPlayerTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetQuestBlobInsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobInsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobOutsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobOutsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingScalar

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingTexture

**Versions:** Retail `[R---]`

```lua
obj:SetQuestBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStaticPOIArrowTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
obj:SetStaticPOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetTaskBlobInsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobInsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobOutsideAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobOutsideTexture

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingAlpha

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingScalar

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingTexture

**Versions:** Retail `[R---]`

```lua
obj:SetTaskBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetZoom

**Versions:** all flavors `[RETM]`

```lua
obj:SetZoom(zoomFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UpdateBlips

**Versions:** all flavors `[RETM]`

```lua
obj:UpdateBlips()
```
