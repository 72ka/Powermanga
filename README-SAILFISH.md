# Powermanga for Sailfish OS / Commodore Callback 8020

A Sailfish port/packaging of **Powermanga** (SDL2), the vertical arcade shoot
'em up by TLK Games (Bruno Ethvignot). Upstream: https://github.com/brunonymous/Powermanga
— GPL-3.0; this port stays GPL-3.0 and keeps the original credits (see `COPYING`,
`AUTHORS`, `README`).

## What this adds to upstream
- `rpm/harbour-powermanga.spec` — builds with CMake + **SDL2** (`POWERMANGA_SDL2`),
  sound off for now (`USE_SDLMIXER=OFF`), installs the binary as
  `harbour-powermanga` and the game data under `/usr/share/games/powermanga/`.
- `src/powermanga.h`: default `PREFIX` set to `/usr` so the installed binary finds
  its data there (it looks in `PREFIX + /share/games/powermanga/`).
- `harbour-powermanga.desktop`, `icons/`, and a GitHub Actions workflow that
  builds the aarch64 RPM in the Sailfish SDK and uploads it as a **build
  artifact** (Actions → `powermanga-rpm`).

## Status — milestone 1 (get it running)
Goal: it builds for aarch64, installs, launches and plays with the default
controls. **Cannot be built/tested here** (no Sailfish SDK), so the CI build +
on-device testing drive it. Known next steps:

- **M2 — orientation:** make the SDL2 view scale to the screen in both portrait
  and landscape (`SDL_RenderSetLogicalSize` / letterbox, rotate for landscape) —
  in `src/display_sdl2.c`.
- **M3 — keypad:** map the Callback's hardware keys to the controls (move, fire,
  pause/menu) — in `src/display_sdl2.c` / `src/command.c`.
- **Sound:** turn `USE_SDLMIXER` on once SDL2_mixer is confirmed on the device;
  then also install `sounds/`.

## Build locally (Sailfish SDK)
```
mb2 -t <SailfishOS-5.x-aarch64> build
```

## Licence
GPL-3.0-or-later (same as upstream). See `COPYING`.
