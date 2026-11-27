# FrameAPIModelSceneFrameActor

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIModelSceneFrameActor
- **Source file(s):** `FrameAPIModelSceneFrameActorDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AttachToMount](#objattachtomount) | ✓ | ✓ | ✓ | ✓ |
| [CalculateMountScale](#objcalculatemountscale) | ✓ | ✓ | ✓ | ✓ |
| [DetachFromMount](#objdetachfrommount) | ✓ | ✓ | ✓ | ✓ |
| [Dress](#objdress) | ✓ | ✓ | ✓ | ✓ |
| [DressPlayerSlot](#objdressplayerslot) | ✓ | ✓ | ✓ | ✓ |
| [GetAutoDress](#objgetautodress) | ✓ | ✓ | ✓ | ✓ |
| [GetItemTransmogInfo](#objgetitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ |
| [GetItemTransmogInfoList](#objgetitemtransmoginfolist) | ✓ | ✓ | ✓ | ✓ |
| [GetObeyHideInTransmogFlag](#objgetobeyhideintransmogflag) | ✓ | ✓ | ✓ | ✓ |
| [GetPaused](#objgetpaused) | ✓ | ✓ | ✓ | ✓ |
| [GetSheathed](#objgetsheathed) | ✓ | ✓ | ✓ | ✓ |
| [GetUseTransmogChoices](#objgetusetransmogchoices) | ✓ | ✓ | ✓ | ✓ |
| [GetUseTransmogSkin](#objgetusetransmogskin) | ✓ | ✓ | ✓ | ✓ |
| [IsGeoReady](#objisgeoready) | ✓ | ✓ | ✓ | ✓ |
| [IsSlotAllowed](#objisslotallowed) | ✓ | ✓ | ✓ | ✓ |
| [IsSlotVisible](#objisslotvisible) | ✓ | ✓ | ✓ | ✓ |
| [ReleaseFrontEndCharacterDisplays](#objreleasefrontendcharacterdisplays) | ✓ | · | · | · |
| [ResetNextHandSlot](#objresetnexthandslot) | ✓ | ✓ | ✓ | ✓ |
| [SetAutoDress](#objsetautodress) | ✓ | ✓ | ✓ | ✓ |
| [SetFrontEndLobbyModelFromDefaultCharacterDisplay](#objsetfrontendlobbymodelfromdefaultcharacterdisplay) | ✓ | · | · | · |
| [SetItemTransmogInfo](#objsetitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ |
| [SetModelByHyperlink](#objsetmodelbyhyperlink) | ✓ | · | · | · |
| [SetObeyHideInTransmogFlag](#objsetobeyhideintransmogflag) | ✓ | ✓ | ✓ | ✓ |
| [SetPaused](#objsetpaused) | ✓ | ✓ | ✓ | ✓ |
| [SetSheathed](#objsetsheathed) | ✓ | ✓ | ✓ | ✓ |
| [SetSheathedCategory](#objsetsheathedcategory) | ✓ | ✓ | ✓ | ✓ |
| [SetUseTransmogChoices](#objsetusetransmogchoices) | ✓ | ✓ | ✓ | ✓ |
| [SetUseTransmogSkin](#objsetusetransmogskin) | ✓ | ✓ | ✓ | ✓ |
| [Undress](#objundress) | ✓ | ✓ | ✓ | ✓ |
| [UndressSlot](#objundressslot) | ✓ | ✓ | ✓ | ✓ |
| [UseUnitSheatheCategory](#objuseunitsheathecategory) | ✓ | ✓ | ✓ | ✓ |

### AttachToMount

**Versions:** all flavors `[RETM]`

```lua
success = obj:AttachToMount(rider, animation, spellKitVisualID?)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |
| `animation` | `AnimationDataEnum` |  |
| `spellKitVisualID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### CalculateMountScale

**Versions:** all flavors `[RETM]`

```lua
scale = obj:CalculateMountScale(rider)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |

| Return | Type | Notes |
|---|---|---|
| `scale` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### DetachFromMount

**Versions:** all flavors `[RETM]`

```lua
success = obj:DetachFromMount(rider)
```

| Argument | Type | Notes |
|---|---|---|
| `rider` | `ModelSceneFrameActor` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Dress

**Versions:** all flavors `[RETM]`

```lua
obj:Dress()
```

### DressPlayerSlot

**Versions:** all flavors `[RETM]`

```lua
obj:DressPlayerSlot(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAutoDress

**Versions:** all flavors `[RETM]`

```lua
autoDress = obj:GetAutoDress()
```

| Return | Type | Notes |
|---|---|---|
| `autoDress` | `bool` |  |

### GetItemTransmogInfo

**Versions:** all flavors `[RETM]`

```lua
itemTransmogInfo = obj:GetItemTransmogInfo(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo (ItemTransmogInfoMixin)?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetItemTransmogInfoList

**Versions:** all flavors `[RETM]`

```lua
infoList = obj:GetItemTransmogInfoList()
```

| Return | Type | Notes |
|---|---|---|
| `infoList` | `ItemTransmogInfo[]` |  |

### GetObeyHideInTransmogFlag

**Versions:** all flavors `[RETM]`

```lua
obey = obj:GetObeyHideInTransmogFlag()
```

| Return | Type | Notes |
|---|---|---|
| `obey` | `bool` |  |

### GetPaused

**Versions:** all flavors `[RETM]`

```lua
paused, globalPaused = obj:GetPaused()
```

| Return | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `globalPaused` | `bool` |  |

### GetSheathed

**Versions:** all flavors `[RETM]`

```lua
sheathed = obj:GetSheathed()
```

| Return | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |

### GetUseTransmogChoices

**Versions:** all flavors `[RETM]`

```lua
use = obj:GetUseTransmogChoices()
```

| Return | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

### GetUseTransmogSkin

**Versions:** all flavors `[RETM]`

```lua
use = obj:GetUseTransmogSkin()
```

| Return | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

### IsGeoReady

**Versions:** all flavors `[RETM]`

```lua
isReady = obj:IsGeoReady()
```

| Return | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### IsSlotAllowed

**Versions:** all flavors `[RETM]`

```lua
allowed = obj:IsSlotAllowed(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### IsSlotVisible

**Versions:** all flavors `[RETM]`

```lua
visible = obj:IsSlotVisible(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ReleaseFrontEndCharacterDisplays

**Versions:** Retail `[R---]`

```lua
success = obj:ReleaseFrontEndCharacterDisplays()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

### ResetNextHandSlot

**Versions:** all flavors `[RETM]`

```lua
obj:ResetNextHandSlot()
```

### SetAutoDress

**Versions:** all flavors `[RETM]`

```lua
obj:SetAutoDress(autoDress)
```

| Argument | Type | Notes |
|---|---|---|
| `autoDress` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFrontEndLobbyModelFromDefaultCharacterDisplay

**Versions:** Retail `[R---]`

```lua
success = obj:SetFrontEndLobbyModelFromDefaultCharacterDisplay(characterIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `characterIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetItemTransmogInfo

**Versions:** all flavors `[RETM]`

```lua
result = obj:SetItemTransmogInfo(transmogInfo, inventorySlots?, ignoreChildItems)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogInfo` | `ItemTransmogInfo (ItemTransmogInfoMixin)` |  |
| `inventorySlots` | `number?` |  |
| `ignoreChildItems` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason`](UIModelInfoShared.md#itemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetModelByHyperlink

**Versions:** Retail `[R---]`

```lua
success = obj:SetModelByHyperlink(link)
```

| Argument | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetObeyHideInTransmogFlag

**Versions:** all flavors `[RETM]`

```lua
obj:SetObeyHideInTransmogFlag(obey)
```

| Argument | Type | Notes |
|---|---|---|
| `obey` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetPaused

**Versions:** all flavors `[RETM]`

```lua
obj:SetPaused(paused, affectsGlobalPause)
```

| Argument | Type | Notes |
|---|---|---|
| `paused` | `bool` |  |
| `affectsGlobalPause` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSheathed

**Versions:** all flavors `[RETM]`

```lua
obj:SetSheathed(sheathed, hidden)
```

| Argument | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |
| `hidden` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSheathedCategory

**Versions:** all flavors `[RETM]`

```lua
obj:SetSheathedCategory(inventorySlots, category)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |
| `category` | [`TransmogOutfitSlotOptionSheatheCategory`](TransmogOutfitConstants.md#transmogoutfitslotoptionsheathecategory) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseTransmogChoices

**Versions:** all flavors `[RETM]`

```lua
obj:SetUseTransmogChoices(use)
```

| Argument | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseTransmogSkin

**Versions:** all flavors `[RETM]`

```lua
obj:SetUseTransmogSkin(use)
```

| Argument | Type | Notes |
|---|---|---|
| `use` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### Undress

**Versions:** all flavors `[RETM]`

```lua
obj:Undress(includeWeapons)
```

| Argument | Type | Notes |
|---|---|---|
| `includeWeapons` | `bool` | default `True` |

Flags: `SecretArguments=AllowedWhenUntainted`

### UndressSlot

**Versions:** all flavors `[RETM]`

```lua
obj:UndressSlot(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### UseUnitSheatheCategory

**Versions:** all flavors `[RETM]`

```lua
obj:UseUnitSheatheCategory(useCategory)
```

| Argument | Type | Notes |
|---|---|---|
| `useCategory` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
