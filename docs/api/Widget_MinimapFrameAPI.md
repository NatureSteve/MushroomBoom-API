# MinimapFrameAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** MinimapFrameAPI
- **Source file(s):** `MinimapFrameAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetPingPosition](#objgetpingposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetZoom](#objgetzoom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetZoomLevels](#objgetzoomlevels) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PingLocation](#objpinglocation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetArchBlobInsideAlpha](#objsetarchblobinsidealpha) | ✓ | ✓ | · | · | · |
| [SetArchBlobInsideTexture](#objsetarchblobinsidetexture) | ✓ | ✓ | · | · | · |
| [SetArchBlobOutsideAlpha](#objsetarchbloboutsidealpha) | ✓ | ✓ | · | · | · |
| [SetArchBlobOutsideTexture](#objsetarchbloboutsidetexture) | ✓ | ✓ | · | · | · |
| [SetArchBlobRingAlpha](#objsetarchblobringalpha) | ✓ | ✓ | · | · | · |
| [SetArchBlobRingScalar](#objsetarchblobringscalar) | ✓ | ✓ | · | · | · |
| [SetArchBlobRingTexture](#objsetarchblobringtexture) | ✓ | ✓ | · | · | · |
| [SetBlipTexture](#objsetbliptexture) | · | · | ✓ | ✓ | ✓ |
| [SetCorpsePOIArrowTexture](#objsetcorpsepoiarrowtexture) | · | · | ✓ | ✓ | ✓ |
| [SetIconScale](#objseticonscale) | ✓ | ✓ | · | · | · |
| [SetIconTexture](#objseticontexture) | · | · | ✓ | ✓ | ✓ |
| [SetMaskTexture](#objsetmasktexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPOIArrowTexture](#objsetpoiarrowtexture) | · | · | ✓ | ✓ | ✓ |
| [SetPlayerTexture](#objsetplayertexture) | · | · | ✓ | ✓ | ✓ |
| [SetQuestBlobInsideAlpha](#objsetquestblobinsidealpha) | ✓ | ✓ | · | · | · |
| [SetQuestBlobInsideTexture](#objsetquestblobinsidetexture) | ✓ | ✓ | · | · | · |
| [SetQuestBlobOutsideAlpha](#objsetquestbloboutsidealpha) | ✓ | ✓ | · | · | · |
| [SetQuestBlobOutsideTexture](#objsetquestbloboutsidetexture) | ✓ | ✓ | · | · | · |
| [SetQuestBlobRingAlpha](#objsetquestblobringalpha) | ✓ | ✓ | · | · | · |
| [SetQuestBlobRingScalar](#objsetquestblobringscalar) | ✓ | ✓ | · | · | · |
| [SetQuestBlobRingTexture](#objsetquestblobringtexture) | ✓ | ✓ | · | · | · |
| [SetStaticPOIArrowTexture](#objsetstaticpoiarrowtexture) | · | · | ✓ | ✓ | ✓ |
| [SetTaskBlobInsideAlpha](#objsettaskblobinsidealpha) | ✓ | ✓ | · | · | · |
| [SetTaskBlobInsideTexture](#objsettaskblobinsidetexture) | ✓ | ✓ | · | · | · |
| [SetTaskBlobOutsideAlpha](#objsettaskbloboutsidealpha) | ✓ | ✓ | · | · | · |
| [SetTaskBlobOutsideTexture](#objsettaskbloboutsidetexture) | ✓ | ✓ | · | · | · |
| [SetTaskBlobRingAlpha](#objsettaskblobringalpha) | ✓ | ✓ | · | · | · |
| [SetTaskBlobRingScalar](#objsettaskblobringscalar) | ✓ | ✓ | · | · | · |
| [SetTaskBlobRingTexture](#objsettaskblobringtexture) | ✓ | ✓ | · | · | · |
| [SetUsingSoftCursor](#objsetusingsoftcursor) | ✓ | ✓ | · | · | · |
| [SetZoom](#objsetzoom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateBlips](#objupdateblips) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateMouseoverAtPoint](#objupdatemouseoveratpoint) | ✓ | · | · | · | · |

### GetPingPosition

**Versions:** all flavors `[FRETM]`

```lua
positionX, positionY = obj:GetPingPosition()
```

| Return | Type | Notes |
|---|---|---|
| `positionX` | `number` |  |
| `positionY` | `number` |  |

### GetZoom

**Versions:** all flavors `[FRETM]`

```lua
zoomFactor = obj:GetZoom()
```

| Return | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

### GetZoomLevels

**Versions:** all flavors `[FRETM]`

```lua
zoomLevels = obj:GetZoomLevels()
```

| Return | Type | Notes |
|---|---|---|
| `zoomLevels` | `number` |  |

### PingLocation

**Versions:** all flavors `[FRETM]`

```lua
obj:PingLocation(locationX, locationY)
```

| Argument | Type | Notes |
|---|---|---|
| `locationX` | `number` |  |
| `locationY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobInsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobInsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobOutsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobOutsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingScalar

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetArchBlobRingTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetArchBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBlipTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetBlipTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetCorpsePOIArrowTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetCorpsePOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetIconScale

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetIconScale(scale)
```

| Argument | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetIconTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetIconTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetMaskTexture

**Versions:** all flavors `[FRETM]`

```lua
obj:SetMaskTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPOIArrowTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetPOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetPlayerTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetPlayerTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetQuestBlobInsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobInsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobOutsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobOutsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingScalar

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetQuestBlobRingTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetQuestBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStaticPOIArrowTexture

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
obj:SetStaticPOIArrowTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

### SetTaskBlobInsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobInsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobInsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobInsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobOutsideAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobOutsideAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobOutsideTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobOutsideTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingAlpha

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobRingAlpha(alpha)
```

| Argument | Type | Notes |
|---|---|---|
| `alpha` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingScalar

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobRingScalar(scalar)
```

| Argument | Type | Notes |
|---|---|---|
| `scalar` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetTaskBlobRingTexture

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetTaskBlobRingTexture(asset)
```

| Argument | Type | Notes |
|---|---|---|
| `asset` | `TextureAsset` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUsingSoftCursor

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SetUsingSoftCursor(usingSoftCursor)
```

| Argument | Type | Notes |
|---|---|---|
| `usingSoftCursor` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetZoom

**Versions:** all flavors `[FRETM]`

```lua
obj:SetZoom(zoomFactor)
```

| Argument | Type | Notes |
|---|---|---|
| `zoomFactor` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UpdateBlips

**Versions:** all flavors `[FRETM]`

```lua
obj:UpdateBlips()
```

### UpdateMouseoverAtPoint

**Versions:** Forever `[F----]`

```lua
obj:UpdateMouseoverAtPoint(pointX, pointY)
```

| Argument | Type | Notes |
|---|---|---|
| `pointX` | `number` |  |
| `pointY` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
