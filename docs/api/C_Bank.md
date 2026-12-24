# C_Bank

- **Present in:** all flavors
- **Namespace:** `C_Bank` (functions are called as `C_Bank.Name(...)`)
- **Blizzard system name(s):** Bank
- **Source file(s):** `BankDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreAnyBankTypesViewable](#c_bankareanybanktypesviewable) | ✓ | ✓ | · | · | · |
| [AutoDepositItemsIntoBank](#c_bankautodeposititemsintobank) | ✓ | ✓ | · | · | · |
| [BankBagTypeAndIDToInvSlot](#c_bankbankbagtypeandidtoinvslot) | ✓ | ✓ | · | · | · |
| [CanDepositMoney](#c_bankcandepositmoney) | ✓ | ✓ | · | · | · |
| [CanPurchaseBankTab](#c_bankcanpurchasebanktab) | ✓ | ✓ | · | · | · |
| [CanUseBank](#c_bankcanusebank) | ✓ | ✓ | · | · | · |
| [CanViewBank](#c_bankcanviewbank) | ✓ | ✓ | · | · | · |
| [CanWithdrawMoney](#c_bankcanwithdrawmoney) | ✓ | ✓ | · | · | · |
| [CloseBankFrame](#c_bankclosebankframe) | ✓ | ✓ | · | · | · |
| [DepositMoney](#c_bankdepositmoney) | ✓ | ✓ | · | · | · |
| [DoesBankTypeSupportAutoDeposit](#c_bankdoesbanktypesupportautodeposit) | ✓ | ✓ | · | · | · |
| [DoesBankTypeSupportMoneyTransfer](#c_bankdoesbanktypesupportmoneytransfer) | ✓ | ✓ | · | · | · |
| [FetchBankLockedReason](#c_bankfetchbanklockedreason) | ✓ | ✓ | · | · | · |
| [FetchDepositedMoney](#c_bankfetchdepositedmoney) | ✓ | ✓ | · | · | · |
| [FetchMaxNumBankTabs](#c_bankfetchmaxnumbanktabs) | ✓ | ✓ | · | · | · |
| [FetchNextPurchasableBankTabData](#c_bankfetchnextpurchasablebanktabdata) | ✓ | ✓ | · | · | · |
| [FetchNumPurchasedBankTabs](#c_bankfetchnumpurchasedbanktabs) | ✓ | ✓ | · | · | · |
| [FetchPurchasedBankTabData](#c_bankfetchpurchasedbanktabdata) | ✓ | ✓ | · | · | · |
| [FetchPurchasedBankTabIDs](#c_bankfetchpurchasedbanktabids) | ✓ | ✓ | · | · | · |
| [FetchViewableBankTypes](#c_bankfetchviewablebanktypes) | ✓ | ✓ | · | · | · |
| [HasMaxBankTabs](#c_bankhasmaxbanktabs) | ✓ | ✓ | · | · | · |
| [IsItemAllowedInBankType](#c_bankisitemallowedinbanktype) | ✓ | ✓ | · | · | · |
| [PurchaseBankTab](#c_bankpurchasebanktab) | ✓ | ✓ | · | · | · |
| [ShouldUsePlayerBagsInBank](#c_bankshoulduseplayerbagsinbank) | ✓ | ✓ | · | · | · |
| [UpdateBankTabSettings](#c_bankupdatebanktabsettings) | ✓ | ✓ | · | · | · |
| [WithdrawMoney](#c_bankwithdrawmoney) | ✓ | ✓ | · | · | · |

### C_Bank.AreAnyBankTypesViewable

**Versions:** Forever, Retail `[FR---]`

```lua
areAnyBankTypesViewable = C_Bank.AreAnyBankTypesViewable()
```

| Return | Type | Notes |
|---|---|---|
| `areAnyBankTypesViewable` | `bool` |  |

### C_Bank.AutoDepositItemsIntoBank

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.AutoDepositItemsIntoBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.BankBagTypeAndIDToInvSlot

**Versions:** Forever, Retail `[FR---]`

```lua
slot = C_Bank.BankBagTypeAndIDToInvSlot(bankType, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `slot` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanDepositMoney

**Versions:** Forever, Retail `[FR---]`

```lua
canDepositMoney = C_Bank.CanDepositMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `canDepositMoney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanPurchaseBankTab

**Versions:** Forever, Retail `[FR---]`

```lua
canPurchaseBankTab = C_Bank.CanPurchaseBankTab(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `canPurchaseBankTab` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanUseBank

**Versions:** Forever, Retail `[FR---]`

```lua
canUseBank = C_Bank.CanUseBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `canUseBank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanViewBank

**Versions:** Forever, Retail `[FR---]`

```lua
canViewBank = C_Bank.CanViewBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `canViewBank` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CanWithdrawMoney

**Versions:** Forever, Retail `[FR---]`

```lua
canWithdrawMoney = C_Bank.CanWithdrawMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `canWithdrawMoney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.CloseBankFrame

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.CloseBankFrame()
```

### C_Bank.DepositMoney

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.DepositMoney(bankType, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.DoesBankTypeSupportAutoDeposit

**Versions:** Forever, Retail `[FR---]`

```lua
doesBankTypeSupportAutoDeposit = C_Bank.DoesBankTypeSupportAutoDeposit(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `doesBankTypeSupportAutoDeposit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.DoesBankTypeSupportMoneyTransfer

**Versions:** Forever, Retail `[FR---]`

```lua
doesBankTypeSupportMoneyTransfer = C_Bank.DoesBankTypeSupportMoneyTransfer(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `doesBankTypeSupportMoneyTransfer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchBankLockedReason

**Versions:** Forever, Retail `[FR---]`

```lua
reason = C_Bank.FetchBankLockedReason(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `reason` | [`BankLockedReason?`](#banklockedreason) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchDepositedMoney

**Versions:** Forever, Retail `[FR---]`

```lua
amount = C_Bank.FetchDepositedMoney(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchMaxNumBankTabs

**Versions:** Forever, Retail `[FR---]`

```lua
numPurchasedBankTabs = C_Bank.FetchMaxNumBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `numPurchasedBankTabs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchNextPurchasableBankTabData

**Versions:** Forever, Retail `[FR---]`

```lua
nextPurchasableTabData = C_Bank.FetchNextPurchasableBankTabData(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `nextPurchasableTabData` | [`PurchasableBankTabData?`](#purchasablebanktabdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchNumPurchasedBankTabs

**Versions:** Forever, Retail `[FR---]`

```lua
numPurchasedBankTabs = C_Bank.FetchNumPurchasedBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `numPurchasedBankTabs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchPurchasedBankTabData

**Versions:** Forever, Retail `[FR---]`

```lua
purchasedBankTabData = C_Bank.FetchPurchasedBankTabData(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `purchasedBankTabData` | [`BankTabData[]`](#banktabdata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchPurchasedBankTabIDs

**Versions:** Forever, Retail `[FR---]`

```lua
purchasedBankTabIDs = C_Bank.FetchPurchasedBankTabIDs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `purchasedBankTabIDs` | [`BagIndex[]`](BagIndexConstants.md#bagindex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.FetchViewableBankTypes

**Versions:** Forever, Retail `[FR---]`

```lua
viewableBankTypes = C_Bank.FetchViewableBankTypes()
```

| Return | Type | Notes |
|---|---|---|
| `viewableBankTypes` | [`BankType[]`](ItemConstants.md#banktype) |  |

### C_Bank.HasMaxBankTabs

**Versions:** Forever, Retail `[FR---]`

```lua
hasMaxBankTabs = C_Bank.HasMaxBankTabs(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

| Return | Type | Notes |
|---|---|---|
| `hasMaxBankTabs` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.IsItemAllowedInBankType

**Versions:** Forever, Retail `[FR---]`

```lua
isItemAllowedInBankType = C_Bank.IsItemAllowedInBankType(bankType, itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemAllowedInBankType` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.PurchaseBankTab

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.PurchaseBankTab(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Bank.ShouldUsePlayerBagsInBank

**Versions:** Forever, Retail `[FR---]`

```lua
shouldUsePlayerBagsInBank = C_Bank.ShouldUsePlayerBagsInBank()
```

| Return | Type | Notes |
|---|---|---|
| `shouldUsePlayerBagsInBank` | `bool` |  |

### C_Bank.UpdateBankTabSettings

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.UpdateBankTabSettings(bankType, tabID, tabName, tabIcon, depositFlags)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `tabID` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `tabName` | `cstring` |  |
| `tabIcon` | `cstring` |  |
| `depositFlags` | [`BagSlotFlags`](BagConstants.md#bagslotflags) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Bank.WithdrawMoney

**Versions:** Forever, Retail `[FR---]`

```lua
C_Bank.WithdrawMoney(bankType, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `amount` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BANKFRAME_CLOSED](#bankframe_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BANKFRAME_OPENED](#bankframe_opened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BANK_BAG_SLOT_FLAGS_UPDATED](#bank_bag_slot_flags_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BANK_TABS_CHANGED](#bank_tabs_changed) | ✓ | ✓ | · | · | · |
| [BANK_TAB_SETTINGS_UPDATED](#bank_tab_settings_updated) | ✓ | ✓ | · | · | · |
| [PLAYERBANKBAGSLOTS_CHANGED](#playerbankbagslots_changed) | · | · | ✓ | ✓ | ✓ |
| [PLAYERBANKSLOTS_CHANGED](#playerbankslots_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED](#player_account_bank_tab_slots_changed) | ✓ | ✓ | · | · | · |

### BANKFRAME_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BANKFRAME_OPENED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BANK_BAG_SLOT_FLAGS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### BANK_TABS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

Flags: `SynchronousEvent`

### BANK_TAB_SETTINGS_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

Flags: `SynchronousEvent`

### PLAYERBANKBAGSLOTS_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### PLAYERBANKSLOTS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_ACCOUNT_BANK_TAB_SLOTS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### BankLockedReason

Lua: `Enum.BankLockedReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `NoAccountInventoryLock` | 1 |
| `BankDisabled` | 2 |
| `BankConversionFailed` | 3 |

### BankTabData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `depositFlags` | [`BagSlotFlags`](BagConstants.md#bagslotflags) |  |
| `tabCleanupConfirmation` | `cstring` |  |
| `tabNameEditBoxHeader` | `cstring` |  |

### PurchasableBankTabData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `tabCost` | `BigUInteger` |  |
| `canAfford` | `bool` |  |
| `purchasePromptTitle` | `cstring` |  |
| `purchasePromptBody` | `cstring` |  |
| `purchasePromptConfirmation` | `cstring` |  |
