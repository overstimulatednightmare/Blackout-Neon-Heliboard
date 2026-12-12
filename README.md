# Blackout Neon — 28 HeliBoard OLED keyboard themes

**Pure black. Electric neon. Dark keycaps. No APK modifications, root, Shizuku or ADB required.**

![Theme previews](previews/HERO.png)

A collection of **28 custom color JSON themes** designed for [HeliBoard](https://github.com/HeliBorg/HeliBoard), including the user-requested **Cobalt UV merge (#3 + #9)**, **Ember Ash (#10)**, **Verdigris (#13)** and **Phantom Mercury (#15)**, plus **12 new palettes**.

> **Preview disclaimer:** The gallery is generated from actual JSON color values but is a conceptual mockup, **not an in-app screenshot**. HeliBoard JSON themes change colors; they do not create glow effects, change the keyboard layout, increase key width, or automatically apply key-size settings.

## Gallery

![All 28 palette mockups](previews/ALL-28-CONTACT-SHEET.png)

## Download / install

1. Download the desired `.json` from [`themes/`](themes/), or download the ZIP from GitHub Releases, and **extract it**.
2. Open **HeliBoard → Settings → Appearance → Colors**.
3. Select a **user-defined/custom color theme**, then open **Adjust colors**.
4. Tap the top-right **⋮ → Load** (or the import option in your HeliBoard build) and choose a single `.json` file.
5. Turn on **key borders** separately if you want clearly separated keys. Choose the same palette for day/night if needed.

See [HeliBoard's Appearance wiki](https://github.com/HeliBorg/HeliBoard/wiki/4.-Appearance) for your app version's exact controls.

## Bigger keys / fewer neighboring-key mistakes

**Appearance settings are separate from theme JSON imports.** An initial phone configuration to try:

| Setting | Portrait | Landscape |
|---|---:|---:|
| Keyboard height scale | 140% | 120% |
| Key gap scale | 75% | 70% |
| Bottom row scale | 115% | 100% |
| Bottom padding scale | 25% | 0% |
| Side padding scale | 0% | 0% |
| Keyboard font scale | 120% | same |
| Key hint font scale | 105% | same |

These values are starting points, not a proven accuracy improvement. More keyboard height increases **vertical** key size, not necessarily horizontal width. If key accuracy drops, undo one setting at a time. HeliBoard version/device may offer different options.

## All palettes

| No. | Theme | No. | Theme |
|---:|---|---:|---|
| 01 | [Cyan Reactor](themes/01-cyan-reactor.json) | 02 | [Toxic Circuit](themes/02-toxic-circuit.json) |
| 03 | [Cobalt Shock](themes/03-cobalt-shock.json) | 04 | [Blood Circuit](themes/04-blood-circuit.json) |
| 05 | [Inferno Engine](themes/05-inferno-engine.json) | 06 | [Spectral Teal](themes/06-spectral-teal.json) |
| 07 | [Radioactive Ice](themes/07-radioactive-ice.json) | 08 | [Acid Voltage](themes/08-acid-voltage.json) |
| 09 | [Uv Hazard](themes/09-uv-hazard.json) | 10 | [Ember Ash](themes/10-ember-ash.json) |
| 11 | [Arctic Steel](themes/11-arctic-steel.json) | 12 | [Redline Carbon](themes/12-redline-carbon.json) |
| 13 | [Verdigris](themes/13-verdigris.json) | 14 | [Nuclear Sunset](themes/14-nuclear-sunset.json) |
| 15 | [Phantom Mercury](themes/15-phantom-mercury.json) | 16 | [Cobalt Uv Merge](themes/16-cobalt-uv-merge.json) |
| 17 | [Ghost Terminal](themes/17-ghost-terminal.json) | 18 | [Blacklight Chrome](themes/18-blacklight-chrome.json) |
| 19 | [Viper Matrix](themes/19-viper-matrix.json) | 20 | [Rust Reactor](themes/20-rust-reactor.json) |
| 21 | [Blood Moon](themes/21-blood-moon.json) | 22 | [Iridium Storm](themes/22-iridium-storm.json) |
| 23 | [Crypt Signal](themes/23-crypt-signal.json) | 24 | [Abyssal Pulse](themes/24-abyssal-pulse.json) |
| 25 | [Feral Crimson](themes/25-feral-crimson.json) | 26 | [Glacial Toxic](themes/26-glacial-toxic.json) |
| 27 | [Deep Sea Static](themes/27-deep-sea-static.json) | 28 | [Ion Surge](themes/28-ion-surge.json) |

## What's included

- `themes/` — exactly 28 HeliBoard signed-ARGB JSON color schemes
- `previews/` — individual simulated keyboard visuals and complete contact sheet
- `RELEASE_NOTES.md` — ready-to-paste GitHub Release announcement
- `GITHUB_UPLOAD_GUIDE.md` — steps for publishing from a mobile browser
- `tools/verify_themes.py` — offline structural test, standard-library only
- `LICENSING.md` — guidance for choosing a license before publishing

## Status and limitations

**Checked:** all JSON files parse, contain the same 41 recognized color keys as previously prepared files and publicly shared HeliBoard samples, use Android signed 32-bit ARGB values, and set true black background/strip/navigation bar.

**Not tested:** actual imports, exact appearance, layout sizing or performance in HeliBoard on a device. The compatibility of future HeliBoard versions is not guaranteed. If colors are partly ignored, compare with a theme exported by your installed HeliBoard and adjust keys as necessary.

**Independent collection.** Not an official HeliBoard release or affiliated with the HeliBoard team. HeliBoard and any relevant trademarks belong to their owners.
