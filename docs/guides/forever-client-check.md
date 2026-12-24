# WoW Forever docs checked against a client

Hand-written, 24 December 2026. The Forever docs come from published exports and dumps. This page records what a
real client file confirms. Source: `Wow.exe` from a local WoW Forever test client, **build 1.60.1 (71346)**, which
falls between the two builds the docs were generated from (71139 and 71619). The file was read, not run.

## Confirmed

- **Every name is there.** The names of all 6,906 Forever functions, 1,120 widget methods and 900 enumerations listed
  in this repo appear in the client, checked by the part after the last dot or colon. None is missing. That does not show that addons may call each one,
  because the client also contains names that only work on the login screen or in Blizzard's own code.
- **Signatures match.** The client has a usage line for 4,339 of the 6,340 functions and methods that Blizzard's export
  documents for Forever. In 4,265 of them the argument and return names are the same as in the export. Most of the rest
  only write a group as one item, such as `color` for `colorR, colorG, colorB`.

## Corrected or added

- **772 undocumented functions now have a first-party usage line.** Blizzard's export leaves these out, so the docs
  relied on wiki signatures. The line is in the *Source* column of [../globals/](../globals/INDEX.md), marked
  *Forever client*. 233 of them are listed in the client without a namespace and were matched by name, which the row says.
- **The wiki and client disagree on the number of arguments for 85 functions** whose full name is in the client.
  Often the wiki lists none at all. Examples where trusting the wiki would mislead:

  | Function | Client usage line | Difference |
  |---|---|---|
  | `SendMail` | `SendMail(target, subject, body[, replyMessageIndex])` | extra optional argument |
  | `UseAction` | `UseAction(slot, [, target] [, button] [, isKeyPress])` | second argument is a target, plus `isKeyPress` |
  | `GetAchievementNumCriteria` | `GetAchievementNumCriteria(achievementID [,countHidden])` | extra optional argument |
  | `SetBindingSpell` | `SetBindingSpell("KEY", "spellname"[, "context"])` | extra optional argument |
  | `GetSpecializationSpells` | `GetSpecializationSpells(specIndex[, isInspect[, isPet[, ignorePetOverrideSpec]]])` | extra optional argument |

- **`GetFunctionCPUUsage` takes arguments.** Blizzard's export lists none; the client says
  `GetFunctionCPUUsage(function[, includeSubroutines])`.
- **Functions that return a list are now shown with `...`**, such as `children, ... = obj:GetChildren()`. The export
  had this detail, but the signature line made it look like one value.
- **Callback events are now marked.** Nine events in the docs have no name in the client, among them `MINIMAP_PING` and
  `TOOLTIP_SHOW_ITEM_COMPARISON`. Blizzard's export flags all nine as callback events, and where Blizzard's UI
  listens to them it uses `RegisterEventCallback`. **Unverified:** what `RegisterEvent` does with them.

## Not settled by this client

- **Blank realm names and IDs, scrambled GUIDs.** The client file doesn't show what these functions return. The values
  also depend on the server, and this copy connects to a local one instead of Blizzard's. A normal result there would
  not disprove Blizzard's note.
- **Anything about 1.60.2**, including `C_Navigation` being closed to addons and addon messages on `SAY` and `YELL`.
  This client is 1.60.1.
- **What addons may call, and secret values.** These need a test in the running game.

## Repeating the check

After `tools/fetch_sources.sh`, run
`python3 -I tools/client_usage.py <Wow.exe> "<build>" /tmp/wow-sources .` and then the generator. The client is only
read. Its output, `data/client-usage.json`, is committed, so nobody needs the client to regenerate the docs.
