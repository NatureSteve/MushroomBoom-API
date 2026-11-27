# Wowpedia notes: M

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## MouselookStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Enters mouse look mode; alters the character's movement/facing direction.

```lua
MouselookStart()
```

## MouselookStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Exits mouse look mode.

```lua
MouselookStop()
```

## MoveBackwardStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player begins moving backward at the specified time.

```lua
MoveBackwardStart(startTime)
```

**Arguments**

- **startTime**: `number` - Begin moving backward at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## MoveBackwardStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops moving backward at the specified time.

```lua
MoveBackwardStop(startTime)
```

**Arguments**

- **stopTime**: `number` - Stop moving backward at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## MoveForwardStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player begins moving forward at the specified time.

```lua
MoveForwardStart(startTime)
```

**Arguments**

- **startTime**: `number` - Begin moving forward at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## MoveForwardStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

The player stops moving forward at the specified time.

```lua
MoveForwardStop(startTime)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/DestinyFrame.lua:3`):

```lua
MoveForwardStop();	-- in case the player was moving, need to check if it'll work in blizzcon build
```

**Arguments**

- **stopTime**: Stop moving forward at this time, per `GetTime` * 1000.

**Details**

- As of 1.6, the time parameter seems to be ignored, and this function needs to be called as the result of a button press.

**Patch changes**

Patch 2.0.1: Protected.
Patch 1.6.0: Now requires a hardware event.

## MoveViewDownStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Starts rotating the camera downward.

```lua
MoveViewDownStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin rotating.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraPitchMoveSpeed', which is in degrees/second.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character or interacting with the camera.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you rotate both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewDownStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Stops rotating the camera downward.

```lua
MoveViewDownStop()
```

**Details**

Equivalent to MoveViewDownStart(0).

## MoveViewInStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Begins zooming the camera in.

```lua
MoveViewInStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin zooming.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraZoomSpeed', which is in increments/second. A zoom increment appears to be about a yard from the character.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character, but is canceled by using the mousewheel to zoom.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you zoom both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewInStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Stops zooming the camera in.

```lua
MoveViewInStop()
```

**Details**

Equivalent to MoveViewInStart(0).

## MoveViewLeftStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Starts rotating the camera to the left.

```lua
MoveViewLeftStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin rotating.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraYawMoveSpeed', which is in degrees/second.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character or interacting with the camera.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you rotate both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewLeftStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Stops rotating the camera to the left.

```lua
MoveViewLeftStop()
```

**Details**

Equivalent to MoveViewLeftStart(0).

## MoveViewOutStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Begins zooming the camera out.

```lua
MoveViewOutStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin zooming.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraZoomSpeed', which is in increments/second. A zoom increment appears to be about a yard from the character.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character, but is canceled by using the mousewheel to zoom.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you zoom both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewOutStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Stops zooming the camera out.

```lua
MoveViewOutStop()
```

**Details**

- Equivalent to MoveViewOutStart(0).

## MoveViewRightStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Starts rotating the camera to the right.

```lua
MoveViewRightStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin rotating.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraYawMoveSpeed', which is in degrees/second.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character or interacting with the camera.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you rotate both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewRightStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Stops rotating the camera to the right.

```lua
MoveViewRightStop()
```

**Arguments**

None

**Returns**

Nothing

**Details**

Equivalent to MoveViewRightStart(0).

## MoveViewUpStart

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Starts rotating the camera upward.

```lua
MoveViewUpStart(speed)
```

**Arguments**

- **speed**: `number` - Speed at which to begin rotating.

**Returns**

Nothing

**Details**

*Speed is a multiplier on the CVar 'cameraPitchMoveSpeed', which is in degrees/second.
*If speed is omitted, it is assumed to be 1.0.
*Negative numbers go the opposite way, a speed of 0.0 will stop it.
*This is not canceled by moving your character or interacting with the camera.
*Applying a negative speed is not the same as using the other function to go the opposite way, both vectors are applied simultaneously. If you rotate both ways equally, it will appear to stop, but the rotations are still being applied, though canceling each other.

## MoveViewUpStop

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Stops rotating the camera upward.

```lua
MoveViewUpStop()
```

**Arguments**

None

**Returns**

Nothing

**Details**

Equivalent to MoveViewUpStart(0).

## MuteSoundFile

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-10-29

Mutes a sound file.

```lua
MuteSoundFile(sound)
```

**Arguments**

- **sound**: `number,string` - FileID of a game sound or file path to an addon sound.

==Example==
Plays the [Sound/Spells/LevelUp.ogg](https://wow.tools/files/#search=Spells/LevelUp.ogg) sound
 /run PlaySoundFile(569593)
Mutes it, the sound won't play
 /run MuteSoundFile(569593); PlaySoundFile(569593) 
Unmutes it and plays it
 /run UnmuteSoundFile(569593); PlaySoundFile(569593)

**Details**

- Muted sound settings only persist through relogging and /reload. They have to be muted again after restarting the game client.
- This works on all internal game sounds, addon sounds and sounds played manually by `PlaySoundFile()`
- There is no API to replace sound files.

**Patch changes**

Patch 8.2.0: Added. (Build 30948 Jun 27 2019)

