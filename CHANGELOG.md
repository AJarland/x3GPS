# Changelog

What is new, changed and fixed in each release of x3GPS. The release workflow publishes a
version's section here as that release's notes, so add the section before pushing the release
branch.

## 0.3.0

### New

- **Route arrows on the road.** While you drive, the game's own race chevrons lie along the route
  to your waypoint, on the road and following its slope, so you can follow the route without
  watching the minimap. They fade as you reach them and after ten seconds standing still.
- Five new menu rows for them: on or off, colour (ten, Blue to start with), spacing (3 to 10 m),
  distance (50 to 600 m) and pulse. With the pulse off the arrows lie still.

### Fixed

- **Clashes with other mods that hook `PLAYER_PED_ID`.** x3GPS no longer detours that native.
  With PandaMart loaded, one mod blocked the other or the game crashed with a stack overflow;
  the same detour is what made the rotating-quicksave mod refuse to start. Thanks to
  @zenaura-eng (#5).

### Changed

- **Less work on the game's thread.** Settings are kept in memory and `x3gps.ini` is read again
  only after it was written. Before, the file was opened and parsed about twenty times a second.
  A change in the menu or by hand still takes effect within half a second.
- `x3gps.log` now says once a minute what x3GPS costs each tick, and how much of that is the
  arrows.

### Good to know

- The arrows follow your own waypoint's route only, not a mission's or a race's.
- **Vodka 0.7.0 and later** reads mods from the `mods` folder beside `vodka.exe`, not from
  `%LOCALAPPDATA%\larp\mods`. If x3GPS stopped loading after a Vodka update, move `x3GPS.dll` and
  `x3gps.ini` there.
- How the game's chevrons work was learnt from [Route Arrows](https://github.com/SpysyWeeb/route-arrows)
  by SpysyWeeb (MIT). x3GPS's arrows are its own code and need no script hook.
