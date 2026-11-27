# Wowpedia notes: J

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## JoinChannelByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Joins the specified chat channel.

```lua
type, name = JoinChannelByName(channelName [, password, frameID, hasVoice])
```

**Arguments**

- **channelName**: `string` - The name of the channel to join. You can't use the "-" character in channelName.
- **password**: `string?` - The channel password, nil if none.
- **frameID**: `number?` - The chat frame ID number to add the channel to. Use Frame:GetID() to retrieve it for chat frame objects.
- **hasVoice**: `boolean` - Enable voice chat for this channel.

**Returns**

- **type**: `number` - The type of channel. 0 for a undefined channel, 1 for the zone General channel,  etc
- **name**: `string?` - The name of the channel.

## JoinPermanentChannel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Joins the specified chat channel; the channel will be rejoined after relogging.
Joins the channel with the specified name. A player can be in a maximum of 10 chat channels. In opposite to API_JoinTemporaryChannel the channel will be re-joined after relogging.

```lua
type, name = JoinPermanentChannel(channelName [, password, frameID, hasVoice])
```

Blizzard UI call (Forever, `Blizzard_Channels/Classic/ChannelFrame.lua:387`):

```lua
local zoneChannel, channelName = JoinPermanentChannel(name, password, DEFAULT_CHAT_FRAME:GetID(), 1);
```

**Arguments**

(copy/paste from API_JoinChannelByName)

- **channelName**: `string` - The name of the channel to join. You can't use the "-" character in channelName (patch 1.9)
- **password**: `string?` - The channel password, nil if none.
- **frameID**: `number?` - The chat frame ID number to add the channel to. Use Frame:GetID() to retrieve it for chat frame objects.
- **hasVoice**: `number?` - (1/nil) Enable voice chat for this channel.

**Returns**

- **type**: `number` - The type of channel. 0 for a undefined channel, 1 for the zone General channel,  etc
- **name**: `string` - The name of the channel (Ohklus: seems to be nil for most channels).

## JoinSkirmish

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Queue for a arena either solo or as a group.

```lua
JoinSkirmish(arenaID, joinAsGroup)
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:844`):

```lua
JoinSkirmish(HonorFrame.BonusFrame.selectedButton.arenaID);
```

**Arguments**

- **arenaID**: `number`
- **joinAsGroup**: `boolean?`

**Details**

Value arenaIDs:
- 4 = 2vs2
- 5 = 3vs3

## JoinTemporaryChannel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Joins the specified chat channel; the channel will be left on logout.
Joins the channel with the specified name. A player can be in a maximum of 10 chat channels. In opposite to API_JoinPermanentChannel the channel will be left at logout.

```lua
type, name = JoinTemporaryChannel(channelName [, password, frameID, hasVoice])
```

**Arguments**

(copy/paste from API_JoinChannelByName)

- **channelName**: `string` - The name of the channel to join. You can't use the "-" character in channelName (patch 1.9)
- **password**: `string?` - The channel password, nil if none.
- **frameID**: `number?` - The chat frame ID number to add the channel to. Use Frame:GetID() to retrieve it for chat frame objects.
- **hasVoice**: `number` - (1/nil) Enable voice chat for this channel.

**Returns**

- **type**: `number` - The type of channel. 0 for a undefined channel, 1 for the zone General channel,  etc
- **name**: `string` - The name of the channel (Ohklus: seems to be nil for most channels).

## JumpOrAscendStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Makes the character jump or swim/fly upwards.

```lua
JumpOrAscendStart()
```

**Details**

- This function is called when the jump key is pushed down.

