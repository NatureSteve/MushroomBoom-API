# C_CurrencyInfo

- **Present in:** all flavors
- **Namespace:** `C_CurrencyInfo` (functions are called as `C_CurrencyInfo.Name(...)`)
- **Blizzard system name(s):** CurrencySystem
- **Source file(s):** `CurrencyInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanTransferCurrency](#c_currencyinfocantransfercurrency) | ✓ | ✓ | · | · | · |
| [DoesCurrentFilterRequireAccountCurrencyData](#c_currencyinfodoescurrentfilterrequireaccountcurrencydata) | ✓ | ✓ | · | · | · |
| [DoesWarModeBonusApply](#c_currencyinfodoeswarmodebonusapply) | ✓ | ✓ | · | · | · |
| [ExpandCurrencyList](#c_currencyinfoexpandcurrencylist) | ✓ | ✓ | · | · | · |
| [FetchCurrencyDataFromAccountCharacters](#c_currencyinfofetchcurrencydatafromaccountcharacters) | ✓ | ✓ | · | · | · |
| [FetchCurrencyTransferTransactions](#c_currencyinfofetchcurrencytransfertransactions) | ✓ | ✓ | · | · | · |
| [GetAzeriteCurrencyID](#c_currencyinfogetazeritecurrencyid) | ✓ | ✓ | · | · | · |
| [GetBackpackCurrencyInfo](#c_currencyinfogetbackpackcurrencyinfo) | ✓ | ✓ | · | · | · |
| [GetBasicCurrencyInfo](#c_currencyinfogetbasiccurrencyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCoinIcon](#c_currencyinfogetcoinicon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCoinText](#c_currencyinfogetcointext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCoinTextureString](#c_currencyinfogetcointexturestring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCostToTransferCurrency](#c_currencyinfogetcosttotransfercurrency) | ✓ | ✓ | · | · | · |
| [GetCurrencyContainerInfo](#c_currencyinfogetcurrencycontainerinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyDescription](#c_currencyinfogetcurrencydescription) | ✓ | ✓ | · | · | · |
| [GetCurrencyFilter](#c_currencyinfogetcurrencyfilter) | ✓ | ✓ | · | · | · |
| [GetCurrencyIDFromLink](#c_currencyinfogetcurrencyidfromlink) | ✓ | ✓ | · | · | · |
| [GetCurrencyInfo](#c_currencyinfogetcurrencyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyInfoFromLink](#c_currencyinfogetcurrencyinfofromlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyLink](#c_currencyinfogetcurrencylink) | ✓ | ✓ | · | · | · |
| [GetCurrencyListInfo](#c_currencyinfogetcurrencylistinfo) | ✓ | ✓ | · | · | · |
| [GetCurrencyListLink](#c_currencyinfogetcurrencylistlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyListSize](#c_currencyinfogetcurrencylistsize) | ✓ | ✓ | · | · | · |
| [GetDragonIslesSuppliesCurrencyID](#c_currencyinfogetdragonislessuppliescurrencyid) | ✓ | ✓ | · | · | · |
| [GetFactionGrantedByCurrency](#c_currencyinfogetfactiongrantedbycurrency) | ✓ | ✓ | · | · | · |
| [GetMaxTransferableAmountFromQuantity](#c_currencyinfogetmaxtransferableamountfromquantity) | ✓ | ✓ | · | · | · |
| [GetPlayerCurrencyCategoryInfo](#c_currencyinfogetplayercurrencycategoryinfo) | ✓ | ✓ | · | · | · |
| [GetVcBalanceForTalebound](#c_currencyinfogetvcbalancefortalebound) | · | ✓ | · | · | · |
| [GetWarResourcesCurrencyID](#c_currencyinfogetwarresourcescurrencyid) | ✓ | ✓ | · | · | · |
| [IsAccountCharacterCurrencyDataReady](#c_currencyinfoisaccountcharactercurrencydataready) | ✓ | ✓ | · | · | · |
| [IsAccountTransferableCurrency](#c_currencyinfoisaccounttransferablecurrency) | ✓ | ✓ | · | · | · |
| [IsAccountWideCurrency](#c_currencyinfoisaccountwidecurrency) | ✓ | ✓ | · | · | · |
| [IsCurrencyContainer](#c_currencyinfoiscurrencycontainer) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCurrencyTransferInProgress](#c_currencyinfoiscurrencytransferinprogress) | ✓ | ✓ | · | · | · |
| [IsCurrencyTransferTransactionDataReady](#c_currencyinfoiscurrencytransfertransactiondataready) | ✓ | ✓ | · | · | · |
| [PickupCurrency](#c_currencyinfopickupcurrency) | ✓ | ✓ | · | · | · |
| [PlayerHasMaxQuantity](#c_currencyinfoplayerhasmaxquantity) | ✓ | ✓ | · | · | · |
| [PlayerHasMaxWeeklyQuantity](#c_currencyinfoplayerhasmaxweeklyquantity) | ✓ | ✓ | · | · | · |
| [RequestCurrencyDataForAccountCharacters](#c_currencyinforequestcurrencydataforaccountcharacters) | ✓ | ✓ | · | · | · |
| [RequestCurrencyFromAccountCharacter](#c_currencyinforequestcurrencyfromaccountcharacter) | ✓ | ✓ | · | · | · |
| [SetCurrencyBackpack](#c_currencyinfosetcurrencybackpack) | ✓ | ✓ | · | · | · |
| [SetCurrencyBackpackByID](#c_currencyinfosetcurrencybackpackbyid) | ✓ | ✓ | · | · | · |
| [SetCurrencyFilter](#c_currencyinfosetcurrencyfilter) | ✓ | ✓ | · | · | · |
| [SetCurrencyUnused](#c_currencyinfosetcurrencyunused) | ✓ | ✓ | · | · | · |

### C_CurrencyInfo.CanTransferCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
canTransferCurrency, failureReason = C_CurrencyInfo.CanTransferCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canTransferCurrency` | `bool` |  |
| `failureReason` | [`AccountCurrencyTransferResult?`](CurrencyConstants.md#accountcurrencytransferresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData

**Versions:** Forever, Retail `[FR---]`

```lua
doesCurrentFilterRequireAccountCurrencyData = C_CurrencyInfo.DoesCurrentFilterRequireAccountCurrencyData()
```

| Return | Type | Notes |
|---|---|---|
| `doesCurrentFilterRequireAccountCurrencyData` | `bool` |  |

### C_CurrencyInfo.DoesWarModeBonusApply

**Versions:** Forever, Retail `[FR---]`

```lua
warModeApplies, limitOncePerTooltip = C_CurrencyInfo.DoesWarModeBonusApply(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `warModeApplies` | `bool?` |  |
| `limitOncePerTooltip` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.ExpandCurrencyList

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.ExpandCurrencyList(index, expand)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `expand` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters

**Versions:** Forever, Retail `[FR---]`

```lua
accountCurrencyData = C_CurrencyInfo.FetchCurrencyDataFromAccountCharacters(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `accountCurrencyData` | [`CharacterCurrencyData[]`](#charactercurrencydata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.FetchCurrencyTransferTransactions

**Versions:** Forever, Retail `[FR---]`

```lua
currencyTransferTransactions = C_CurrencyInfo.FetchCurrencyTransferTransactions()
```

| Return | Type | Notes |
|---|---|---|
| `currencyTransferTransactions` | [`CurrencyTransferTransaction[]`](#currencytransfertransaction) |  |

### C_CurrencyInfo.GetAzeriteCurrencyID

**Versions:** Forever, Retail `[FR---]`

```lua
azeriteCurrencyID = C_CurrencyInfo.GetAzeriteCurrencyID()
```

| Return | Type | Notes |
|---|---|---|
| `azeriteCurrencyID` | `number` |  |

### C_CurrencyInfo.GetBackpackCurrencyInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_CurrencyInfo.GetBackpackCurrencyInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`BackpackCurrencyInfo`](#backpackcurrencyinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetBasicCurrencyInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_CurrencyInfo.GetBasicCurrencyInfo(currencyType, quantity?)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantity` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CurrencyDisplayInfo`](#currencydisplayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinIcon

**Versions:** all flavors `[FRETM]`

```lua
result = C_CurrencyInfo.GetCoinIcon(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `fileID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinText

**Versions:** all flavors `[FRETM]`

```lua
result = C_CurrencyInfo.GetCoinText(amount, separator)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |
| `separator` | `cstring` | default `, ` |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCoinTextureString

**Versions:** all flavors `[FRETM]`

```lua
result = C_CurrencyInfo.GetCoinTextureString(amount, fontHeight)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |
| `fontHeight` | `number` | default `14` |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCostToTransferCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
totalQuantityConsumed = C_CurrencyInfo.GetCostToTransferCurrency(currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `totalQuantityConsumed` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyContainerInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_CurrencyInfo.GetCurrencyContainerInfo(currencyType, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `quantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CurrencyDisplayInfo`](#currencydisplayinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyDescription

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_CurrencyInfo.GetCurrencyDescription(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyFilter

**Versions:** Forever, Retail `[FR---]`

```lua
filterType = C_CurrencyInfo.GetCurrencyFilter()
```

| Return | Type | Notes |
|---|---|---|
| `filterType` | [`CurrencyFilterType`](CurrencyConstants.md#currencyfiltertype) |  |

### C_CurrencyInfo.GetCurrencyIDFromLink

**Versions:** Forever, Retail `[FR---]`

```lua
currencyID = C_CurrencyInfo.GetCurrencyIDFromLink(currencyLink)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyLink` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_CurrencyInfo.GetCurrencyInfo(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyInfoFromLink

**Versions:** all flavors `[FRETM]`

```lua
info = C_CurrencyInfo.GetCurrencyInfoFromLink(link)
```

| Argument | Type | Notes |
|---|---|---|
| `link` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyLink

**Versions:** Forever, Retail `[FR---]`

```lua
link = C_CurrencyInfo.GetCurrencyLink(type, amount?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |
| `amount` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_CurrencyInfo.GetCurrencyListInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CurrencyInfo`](#currencyinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListLink

**Versions:** all flavors `[FRETM]`

```lua
link = C_CurrencyInfo.GetCurrencyListLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetCurrencyListSize

**Versions:** Forever, Retail `[FR---]`

```lua
currencyListSize = C_CurrencyInfo.GetCurrencyListSize()
```

| Return | Type | Notes |
|---|---|---|
| `currencyListSize` | `number` |  |

### C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID

**Versions:** Forever, Retail `[FR---]`

```lua
dragonIslesSuppliesCurrencyID = C_CurrencyInfo.GetDragonIslesSuppliesCurrencyID()
```

| Return | Type | Notes |
|---|---|---|
| `dragonIslesSuppliesCurrencyID` | `number` |  |

### C_CurrencyInfo.GetFactionGrantedByCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
factionID = C_CurrencyInfo.GetFactionGrantedByCurrency(currencyID)
```

> Gets the faction ID for currency that is immediately converted into reputation with that faction instead.

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `factionID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetMaxTransferableAmountFromQuantity

**Versions:** Forever, Retail `[FR---]`

```lua
maxTransferableAmount = C_CurrencyInfo.GetMaxTransferableAmountFromQuantity(currencyID, requestedQuantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `requestedQuantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `maxTransferableAmount` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetPlayerCurrencyCategoryInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_CurrencyInfo.GetPlayerCurrencyCategoryInfo(categoryID, includeAccountWide)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `includeAccountWide` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `info` | [`PlayerCurrencyCategoryInfo`](#playercurrencycategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.GetVcBalanceForTalebound

**Versions:** Retail `[-R---]`

```lua
balance = C_CurrencyInfo.GetVcBalanceForTalebound()
```

| Return | Type | Notes |
|---|---|---|
| `balance` | `number` |  |

Flags: `HasRestrictions`

### C_CurrencyInfo.GetWarResourcesCurrencyID

**Versions:** Forever, Retail `[FR---]`

```lua
warResourceCurrencyID = C_CurrencyInfo.GetWarResourcesCurrencyID()
```

| Return | Type | Notes |
|---|---|---|
| `warResourceCurrencyID` | `number` |  |

### C_CurrencyInfo.IsAccountCharacterCurrencyDataReady

**Versions:** Forever, Retail `[FR---]`

```lua
isReady = C_CurrencyInfo.IsAccountCharacterCurrencyDataReady()
```

| Return | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### C_CurrencyInfo.IsAccountTransferableCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
isAccountTransferableCurrency = C_CurrencyInfo.IsAccountTransferableCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAccountTransferableCurrency` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsAccountWideCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
isAccountWideCurrency = C_CurrencyInfo.IsAccountWideCurrency(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAccountWideCurrency` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsCurrencyContainer

**Versions:** all flavors `[FRETM]`

```lua
isCurrencyContainer = C_CurrencyInfo.IsCurrencyContainer(currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCurrencyContainer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.IsCurrencyTransferInProgress

**Versions:** Forever, Retail `[FR---]`

```lua
currencyTransferInProgress = C_CurrencyInfo.IsCurrencyTransferInProgress()
```

| Return | Type | Notes |
|---|---|---|
| `currencyTransferInProgress` | `bool` |  |

### C_CurrencyInfo.IsCurrencyTransferTransactionDataReady

**Versions:** Forever, Retail `[FR---]`

```lua
isReady = C_CurrencyInfo.IsCurrencyTransferTransactionDataReady()
```

| Return | Type | Notes |
|---|---|---|
| `isReady` | `bool` |  |

### C_CurrencyInfo.PickupCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.PickupCurrency(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.PlayerHasMaxQuantity

**Versions:** Forever, Retail `[FR---]`

```lua
hasMaxQuantity = C_CurrencyInfo.PlayerHasMaxQuantity(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasMaxQuantity` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.PlayerHasMaxWeeklyQuantity

**Versions:** Forever, Retail `[FR---]`

```lua
hasMaxWeeklyQuantity = C_CurrencyInfo.PlayerHasMaxWeeklyQuantity(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasMaxWeeklyQuantity` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.RequestCurrencyDataForAccountCharacters

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.RequestCurrencyDataForAccountCharacters()
```

### C_CurrencyInfo.RequestCurrencyFromAccountCharacter

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.RequestCurrencyFromAccountCharacter(sourceCharacterGUID, currencyID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceCharacterGUID` | `WOWGUID` |  |
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CurrencyInfo.SetCurrencyBackpack

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.SetCurrencyBackpack(index, backpack)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `backpack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyBackpackByID

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.SetCurrencyBackpackByID(currencyType, backpack)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |
| `backpack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CurrencyInfo.SetCurrencyFilter

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.SetCurrencyFilter(filterType)
```

| Argument | Type | Notes |
|---|---|---|
| `filterType` | [`CurrencyFilterType`](CurrencyConstants.md#currencyfiltertype) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_CurrencyInfo.SetCurrencyUnused

**Versions:** Forever, Retail `[FR---]`

```lua
C_CurrencyInfo.SetCurrencyUnused(index, unused)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `unused` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED](#account_character_currency_data_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ACCOUNT_MONEY](#account_money) | ✓ | ✓ | · | · | · |
| [CURRENCY_DISPLAY_UPDATE](#currency_display_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CURRENCY_TRANSFER_FAILED](#currency_transfer_failed) | ✓ | ✓ | · | · | · |
| [CURRENCY_TRANSFER_INITIATED](#currency_transfer_initiated) | ✓ | ✓ | · | · | · |
| [CURRENCY_TRANSFER_LOG_UPDATE](#currency_transfer_log_update) | ✓ | ✓ | · | · | · |
| [CURRENCY_TRANSFER_SUCCESS](#currency_transfer_success) | ✓ | ✓ | · | · | · |
| [PLAYER_MONEY](#player_money) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACCOUNT_CHARACTER_CURRENCY_DATA_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ACCOUNT_MONEY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CURRENCY_DISPLAY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `currencyType` | `number?` |  |
| `quantity` | `number?` |  |
| `quantityChange` | `number?` |  |
| `quantityGainSource` | `number?` |  |
| `destroyReason` | `number?` |  |

Flags: `SynchronousEvent`

### CURRENCY_TRANSFER_FAILED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `failureReason` | [`AccountCurrencyTransferResult`](CurrencyConstants.md#accountcurrencytransferresult) |  |

Flags: `SynchronousEvent`

### CURRENCY_TRANSFER_INITIATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CURRENCY_TRANSFER_LOG_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CURRENCY_TRANSFER_SUCCESS

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_MONEY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### BackpackCurrencyInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `quantity` | `number` |  |
| `iconFileID` | `fileID` |  |
| `currencyTypesID` | `number` |  |

### CharacterCurrencyData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `characterGUID` | `WOWGUID` |  |
| `characterName` | `string` |  |
| `fullCharacterName` | `string` |  |
| `currencyID` | `number` |  |
| `quantity` | `number` |  |

### CurrencyDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `icon` | `number` |  |
| `quality` | `number` |  |
| `displayAmount` | `number` |  |
| `actualAmount` | `number` |  |

### CurrencyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `currencyID` | `number` |  |
| `isHeader` | `bool` |  |
| `isHeaderExpanded` | `bool` |  |
| `currencyListDepth` | `number` |  |
| `isTypeUnused` | `bool` |  |
| `isShowInBackpack` | `bool` |  |
| `quantity` | `number` |  |
| `trackedQuantity` | `number` |  |
| `iconFileID` | `fileID` |  |
| `maxQuantity` | `number` |  |
| `canEarnPerWeek` | `bool` |  |
| `quantityEarnedThisWeek` | `number` |  |
| `isTradeable` | `bool` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
| `maxWeeklyQuantity` | `number` |  |
| `totalEarned` | `number` |  |
| `discovered` | `bool` |  |
| `useTotalEarnedForMaxQty` | `bool` |  |
| `isAccountWide` | `bool` |  |
| `isAccountTransferable` | `bool` |  |
| `transferPercentage` | `number?` |  |
| `rechargingCycleDurationMS` | `number` |  |
| `rechargingAmountPerCycle` | `number` |  |

### CurrencyTransferTransaction

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `sourceCharacterGUID` | `WOWGUID` |  |
| `sourceCharacterName` | `string` | default `` |
| `fullSourceCharacterName` | `string` | default `` |
| `destinationCharacterGUID` | `WOWGUID` |  |
| `destinationCharacterName` | `string` | default `` |
| `fullDestinationCharacterName` | `string` | default `` |
| `currencyType` | `number` |  |
| `quantityTransferred` | `number` |  |
| `totalQuantityConsumed` | `number` |  |
| `timestamp` | `time_t` |  |

### PlayerCurrencyCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `categoryName` | `cstring` |  |
| `currencyTypes` | `number[]` |  |
| `childCategories` | `number[]` |  |
