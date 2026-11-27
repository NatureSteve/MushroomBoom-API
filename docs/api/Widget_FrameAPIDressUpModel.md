# FrameAPIDressUpModel

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** FrameAPIDressUpModel
- **Source file(s):** `FrameAPIDressUpModelDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Dress](#objdress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAutoDress](#objgetautodress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemModifiedAppearanceID](#objgetitemmodifiedappearanceid) | · | · | ✓ | ✓ | ✓ |
| [GetItemTransmogInfo](#objgetitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemTransmogInfoList](#objgetitemtransmoginfolist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetObeyHideInTransmogFlag](#objgetobeyhideintransmogflag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSheathed](#objgetsheathed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpellItemEnchantmentID](#objgetspellitemenchantmentid) | · | · | ✓ | ✓ | ✓ |
| [GetUseTransmogChoices](#objgetusetransmogchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUseTransmogSkin](#objgetusetransmogskin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGeoReady](#objisgeoready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSlotAllowed](#objisslotallowed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSlotVisible](#objisslotvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAutoDress](#objsetautodress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetItemTransmogInfo](#objsetitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetObeyHideInTransmogFlag](#objsetobeyhideintransmogflag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSheathed](#objsetsheathed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseTransmogChoices](#objsetusetransmogchoices) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUseTransmogSkin](#objsetusetransmogskin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryOn](#objtryon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Undress](#objundress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UndressSlot](#objundressslot) | ✓ | ✓ | ✓ | ✓ | ✓ |

### Dress

**Versions:** all flavors `[FRETM]`

```lua
obj:Dress()
```

### GetAutoDress

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:GetAutoDress()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### GetItemModifiedAppearanceID

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
itemModAppearanceID = obj:GetItemModifiedAppearanceID(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `itemModAppearanceID` | `number` |  |

### GetItemTransmogInfo

**Versions:** all flavors `[FRETM]`

```lua
itemTransmogInfo = obj:GetItemTransmogInfo(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo (ItemTransmogInfoMixin)` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### GetItemTransmogInfoList

**Versions:** all flavors `[FRETM]`

```lua
infoList = obj:GetItemTransmogInfoList()
```

| Return | Type | Notes |
|---|---|---|
| `infoList` | `ItemTransmogInfo[]` |  |

### GetObeyHideInTransmogFlag

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:GetObeyHideInTransmogFlag()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### GetSheathed

**Versions:** all flavors `[FRETM]`

```lua
sheathed = obj:GetSheathed()
```

| Return | Type | Notes |
|---|---|---|
| `sheathed` | `bool` |  |

### GetSpellItemEnchantmentID

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
spellItemEnchantID = obj:GetSpellItemEnchantmentID(invSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `invSlot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `spellItemEnchantID` | `number` |  |

### GetUseTransmogChoices

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:GetUseTransmogChoices()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### GetUseTransmogSkin

**Versions:** all flavors `[FRETM]`

```lua
enabled = obj:GetUseTransmogSkin()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### IsGeoReady

**Versions:** all flavors `[FRETM]`

```lua
ready = obj:IsGeoReady()
```

| Return | Type | Notes |
|---|---|---|
| `ready` | `bool` |  |

### IsSlotAllowed

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
allowed = obj:IsSlotAllowed(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
allowed = obj:IsSlotAllowed(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `allowed` | `bool` |  |

### IsSlotVisible

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
visible = obj:IsSlotVisible(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
visible = obj:IsSlotVisible(inventorySlots)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlots` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `visible` | `bool` |  |

### SetAutoDress

**Versions:** all flavors `[FRETM]`

```lua
obj:SetAutoDress(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetItemTransmogInfo

**Versions:** all flavors `[FRETM]`

```lua
result = obj:SetItemTransmogInfo(itemTransmogInfo, inventorySlot?, ignoreChildItems)
```

| Argument | Type | Notes |
|---|---|---|
| `itemTransmogInfo` | `ItemTransmogInfo (ItemTransmogInfoMixin)` |  |
| `inventorySlot` | `luaIndex?` |  |
| `ignoreChildItems` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason`](UIModelInfoShared.md#itemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetObeyHideInTransmogFlag

**Versions:** all flavors `[FRETM]`

```lua
obj:SetObeyHideInTransmogFlag(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSheathed

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
obj:SetSheathed(sheathed, hideWeapons)
```

| Argument | Type | Notes |
|---|---|---|
| `sheathed` | `bool` | default `False` |
| `hideWeapons` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:SetSheathed(sheathed)
```

| Argument | Type | Notes |
|---|---|---|
| `sheathed` | `bool` | default `False` |

### SetUseTransmogChoices

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseTransmogChoices(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUseTransmogSkin

**Versions:** all flavors `[FRETM]`

```lua
obj:SetUseTransmogSkin(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### TryOn

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
result = obj:TryOn(linkOrItemModifiedAppearanceID, handSlotName?, spellEnchantID?)
```

| Argument | Type | Notes |
|---|---|---|
| `linkOrItemModifiedAppearanceID` | `IDOrLink` |  |
| `handSlotName` | `cstring?` |  |
| `spellEnchantID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ItemTryOnReason?`](UIModelInfoShared.md#itemtryonreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
obj:TryOn(linkOrItemModifiedAppearanceID, handSlotName?, spellEnchantID?)
```

| Argument | Type | Notes |
|---|---|---|
| `linkOrItemModifiedAppearanceID` | `IDOrLink` |  |
| `handSlotName` | `cstring?` |  |
| `spellEnchantID` | `number?` |  |

### Undress

**Versions:** all flavors `[FRETM]`

```lua
obj:Undress()
```

### UndressSlot

**Versions:** all flavors `[FRETM]`

```lua
obj:UndressSlot(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
