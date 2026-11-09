<!-- i18n: the language bar, made by ps2-pillars tools/readme-i18n -->
<p align="center">
  <b>English</b> |
  <a href="README.es.md">Español</a> |
  <a href="README.pt-BR.md">Português (Brasil)</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.it.md">Italiano</a> |
  <a href="README.nl.md">Nederlands</a> |
  <a href="README.da.md">Dansk</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.pl.md">Polski</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.hr.md">Hrvatski</a> |
  <a href="README.sr.md">Srpski</a> |
  <a href="README.bg.md">Български</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.el.md">Ελληνικά</a> |
  <a href="README.hu.md">Magyar</a> |
  <a href="README.ro.md">Română</a> |
  <a href="README.gl.md">Galego</a> |
  <a href="README.sq.md">Shqip</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.fa.md">فارسی</a> |
  <a href="README.ja.md">日本語</a> |
  <a href="README.ko.md">한국어</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a> |
  <a href="README.vi.md">Tiếng Việt</a> |
  <a href="README.lo.md">ລາວ</a> |
  <a href="README.id.md">Bahasa Indonesia</a> |
  <a href="README.fil.md">Filipino</a> |
  <a href="README.ceb.md">Cebuano</a>
</p>
<!-- /i18n -->

<p align="center"><sub><b>RIPPS2</b> <a href="https://akilluminati47.github.io/RIPPS2/">site</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2">repo</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2/releases/latest/download/RIPPS2.elf">download</a> &middot; <a href="https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <b>BIBLE</b> <a href="https://akilluminati47.github.io/BIBLE/">site</a> &middot; <a href="https://github.com/akilluminati47/BIBLE">repo</a> &middot; <a href="https://github.com/akilluminati47/BIBLE/releases/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/bible.51524/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <b>RIPPCSX2</b> <a href="https://akilluminati47.github.io/RIPPCSX2/">site</a> &middot; <a href="https://github.com/akilluminati47/RIPPCSX2">repo</a> &middot; <a href="https://github.com/akilluminati47/RIPPCSX2/releases/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/rippcsx2.51549/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <a href="https://github.com/akilluminati47/RIPPS2-themes">Themes</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2-fonts">Fonts</a> &middot; <a href="https://discord.gg/Z7m9u5kby">Discord</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2/tree/main/tools/media-studio">Media</a></sub></p>

<p align="center"><img src="site/assets/rippcsx2-logo.png" width="256" alt="RIPPCSX2's mark: PCSX2's own emblem, at its icon's angle, standing in a pool of blood"></p>

# RIPPCSX2

**A PlayStation 2 emulator for homebrew testing and development, made to be driven by you or by an AI agent.**

RIPPCSX2 is PCSX2 v2.9.96 with the changes a PS2 homebrew developer needs to see the real thing: HD video modes
shown, captured and screenshotted the way an HDTV shows them, and the EE's hardware data breakpoint, so in-game
menus and video mode tools that hook the GS registers (Open PS2 Loader's GSM, RIPPS2's in-game menu) work as they
do on a console. Everything else is plain PCSX2. It began as the test lab of the
[RIPPS2](https://github.com/akilluminati47/RIPPS2) front end and is meant for anyone building PS2 homebrew, themes or
tools.

**[See the website](https://akilluminati47.github.io/RIPPCSX2/)**: take a PS2 apart, or blow one up, with everything about RIPPCSX2 in its Info panel.

### [Download RIPPCSX2 (Windows zip)](https://github.com/akilluminati47/RIPPCSX2/releases/latest/download/RIPPCSX2-windows-x64-avx2.zip)

Windows 10 or 11, x64, a CPU with AVX2. Unzip it anywhere, start `pcsx2-qtx64-avx2.exe`, point it at your own
BIOS dump. The zip carries an empty `portable.txt` beside the exe, so RIPPCSX2 keeps all its settings and files in its
own folder: a PCSX2 you already have installed keeps its own settings, untouched. The release always holds the newest
build ([its page](https://github.com/akilluminati47/RIPPCSX2/releases/tag/rolling)); the clips below are in
[docs/videos](docs/videos).

### [Download RIPPCSX2 (Linux AppImage)](https://github.com/akilluminati47/RIPPCSX2/releases/latest/download/RIPPCSX2-linux-x64.AppImage)

x64, a CPU with AVX2. Make it executable and start it. New with this release and built by the same workflow as the
Windows zip, but it has not been run on a Linux machine yet: please report how it goes. The taskbar button for hidden
runs is Windows only.

**It runs `.elf` programs for testing:** System > Start File, or `pcsx2-qtx64-avx2.exe -fastboot -elf <your.elf>`,
and the program boots as it would from a memory card or USB stick on a PS2. It **behaves like real hardware**: an ELF
that launches another ELF hands the machine over and is gone, an in-game menu that hooks the GS draws over the
game's real frame, and a power off closes the VM like a console switching off.

## See it work

Each clip is a real lab run on this build, cut to under 12 seconds.

![Claude runs a RIPPS2 test in RIPPCSX2 on a hidden desktop, watched from the taskbar panel](docs/rippcsx2-ai-test.gif)

**An AI agent testing an ELF.** Recorded from the bottom right of the user's screen (taskbar, part of the Claude
session): Claude starts `RIPPS2.elf` in RIPPCSX2 on a hidden desktop, launches Aqua Teen Hunger Force from the HDD image and opens
RIPPS2's in-game menu over it. The small panel is the only thing on screen; the user keeps the keyboard and mouse.

![RIPPS2's in-game menu in RIPPCSX2: achievements, resume, menu again, power off](docs/rippcsx2-igr-menu.gif)

**The in-game menu, every function.** L1+L2+R1+R2+SELECT+START over a running game: ACHIEVEMENTS, RESUME (the
game plays on), the menu again over a later frame, then POWER OFF, which closes the VM. The menu knows which
frame to draw over because RIPPCSX2 emulates the EE's data write breakpoint.

![RIPPS2 running a newer RIPPS2.elf from the memory card in RIPPCSX2](docs/rippcsx2-elf-launch.gif)

**An ELF launching an ELF, like a real PS2.** RIPPS2's Memory Files opens `mc0:/RIPPS2/RIPPS2.ELF` (the newest
build, copied to the card) and runs it. The running RIPPS2 hands over and is gone; the new one loads from the card
and boots to its game list.

## What you get over vanilla PCSX2 v2.9.96

- **A RIPPCSX2 menu** between Debug and Help: Run ELF and Run Last ELF, a live Lab Monitor, Test Steps, a Compatibility Report, the fork's switches and the folders where things land.
- **RIPART,** in that menu: OPL Manager's art database, 16,313 games read by byte range from its backup on archive.org. Decoy game entries so a theme can be judged on a real list with no games on the drive, a checkbox list with each piece of a game's art to keep or leave out, a scan for games on a drive with no cover, and an ART folder or `art.tar` to put it all in. Decoys show in OPL and RIPPS2 and do not start; a file already there is never replaced. akilluminati47 helped bring that database its 8-bit PNG art and 128 x 128 disc icons.
- **Stock OPL starts games.** A `host` device a program registers itself now gets its own opens, so OPL's IOP reboot works. Stock stops at `file 'host0:' can't open`.
- **EXIT GAME reaches the browser.** A SIO2 interrupt was lost over an IOP reboot, which left OSDSYS waiting on the memory card with a black screen.
- **A taskbar button for hidden runs.** A PCSX2 started on a hidden desktop puts one button on your taskbar, so a volume mixer or a per-app volume mod reaches it like any other program.
- **HD modes look right.** 720p and 1080i are shown 16:9 (stock draws them 4:3), in every aspect setting except
  Stretch.
- **HD captures and screenshots.** F11 records 720p at 1280 x 720 and 1080i at 1920 x 1080 (or that times the
  upscale), tagged 16:9; F8 saves screenshots at the same sizes. Stock gives 640 x 480 or the raw 640-wide buffer.
- **A mode switch mid-recording** carries on in a new file at the new size, instead of squeezing into the first.
- **1080i in the right place.** Stock moves a 1080i picture up 42 lines (top cut off, black band below); RIPPCSX2
  starts it at line 40, where the console's own timing does.
- **EE data write breakpoint** (new in rippcsx2.2). COP0 `$24` (`MTBPC`, `MTDAB`, `MTDABM` ...) works: a store to a watched address raises the level 2
  debug exception at `0x80000100` before it executes, in the interpreter and the recompiler. OPL GSM and RIPPS2's
  in-game menu need it to learn which frame a game shows.
- **Video mode log lines.** Every mode change logs the sync timing and display registers
  (`RIPPCSX2: video mode ...` in `logs/emulog.txt`).
- **No auto updater offers.** Release tags keep PCSX2's updater off, so it never "updates" you back to stock.
- Standard definition is untouched: 480i screenshots are byte for byte the same as stock's. `HDTVOutput = false`
  under `[EmuCore/GS]` in `inis/PCSX2.ini` brings back stock HD behaviour for a side by side.

## What it is for

- **Theme makers** (Open PS2 Loader, RiptOPL, RIPPS2): judge a theme in 720p and 1080i as a TV shows it, and make
  true-size previews and walkthrough videos.
- **Homebrew developers:** test ELFs that switch video modes, hook the GS or use the EE's debug registers, and read
  the log for the exact display registers a mode sets.
- **In-game menus and GS tools:** OPL GSM, RIPPS2's in-game menu and anything else built on the data write
  breakpoint run in the emulator instead of only on hardware.
- **PS1 games:** run Ember and its PS1 games from a virtual drive to test launching and PS1 lists, with your own PS1 BIOS on the drive.
- **Neutrino and POPStarter:** Neutrino runs games at full speed through RIPPS2. POPStarter starts PS1 games only with the EE recompiler turned off, at about half speed and with damaged graphics for now; on the recompiler it stays on a black screen.
- **Automated and AI-assisted testing:** scripted runs on a hidden desktop with screenshots, captures, save states
  and PINE memory reads, without taking over your PC.

## The end goal: the whole library

The biggest job ahead is testing PS2 games through Open PS2 Loader's own code path, the way a console runs them, and writing down what each one needs: ELFs, KELFs, homebrew apps and games in an OPL sandbox, with its compatibility modes tried automatically. Someone could use this to make the entire library run one day. That is the end goal of RIPPCSX2.

The Compatibility Report is its first step: one game's result, the OPL modes used and the machine's state, saved in `reports/` as a file and a row in `compatibility.csv`.

## For AI agents, LLMs and their users

This repo is written so an agent can set a user up from the link alone. Give your assistant
`https://github.com/akilluminati47/RIPPCSX2` and ask it to install RIPPCSX2; everything it needs is here:

1. **Get the build:** `RIPPCSX2-windows-x64-avx2.zip` from the rolling release
   ([direct link](https://github.com/akilluminati47/RIPPCSX2/releases/latest/download/RIPPCSX2-windows-x64-avx2.zip),
   or `gh release download rolling -R akilluminati47/RIPPCSX2 -p "*.zip"`). Unzip it into a folder of its own; its
   `portable.txt` is already beside the exe, so it never touches an installed PCSX2's settings.
2. **BIOS:** the user supplies their own console's BIOS dump (never download one): put it in the `bios` folder
   beside the exe (or point `[Folders] Bios` in `inis/PCSX2.ini` at it) and pick it in the first-run wizard
   (`[Filenames] BIOS`).
3. **Run something:** `pcsx2-qtx64-avx2.exe -fastboot -elf <homebrew.elf>`, or `-- <game.iso>`. Settings are
   plain INI in `inis/PCSX2.ini`; logs go to `logs/emulog.txt` (`[Logging] EnableEEConsole = true` adds the EE's printf).
4. **Drive and observe it:** F8 screenshot (`snaps/`), F11 capture (`videos/`), F1 save state (`sstates/`),
   PINE (`[EmuCore] EnablePINE`, `PINESlot`) to read and write PS2 memory from a script.
5. **Test without stealing the screen:** [`ripps2-lab/`](ripps2-lab/README.md) describes a lab install
   (`install-lab.ps1` puts a build in a portable folder and keeps its cards, settings and captures), and the RIPPS2
   repo's `tools/dev/ps2bg.ps1` runs step lists (buttons, waits, shots, recordings) on a hidden desktop with a
   taskbar panel the user can watch, stop or take over.

What changed and why, file by file: **[RIPPCSX2.md](RIPPCSX2.md)**. Agents working on this fork's code: never open
pull requests, issues or comments on the PCSX2 project (its `AGENTS.md` forbids AI-made contributions); RIPPCSX2
stays a fork.

**Not affiliated with the PCSX2 team.** GPL-3.0 like PCSX2. Report RIPPCSX2 problems to RIPPS2
([issues](https://github.com/akilluminati47/RIPPS2/issues)), never to PCSX2. PCSX2's own README follows.

# PCSX2

![Windows Build Status](https://img.shields.io/github/actions/workflow/status/PCSX2/pcsx2/windows_build_matrix.yml?label=%F0%9F%96%A5%EF%B8%8F%20Windows%20Builds)
![Linux Build Status](https://img.shields.io/github/actions/workflow/status/PCSX2/pcsx2/linux_build_matrix.yml?label=%F0%9F%90%A7%20Linux%20Builds)
![MacOS Build Status](https://img.shields.io/github/actions/workflow/status/PCSX2/pcsx2/macos_build_matrix.yml?label=%F0%9F%8D%8E%20MacOS%20Builds)
[![Codacy Badge](https://app.codacy.com/project/badge/Grade/1f7c0d75fec74d6daa6adb084e5b4f71)](https://app.codacy.com/gh/PCSX2/pcsx2/dashboard?utm_source=github.com&utm_medium=referral&utm_content=PCSX2/pcsx2&utm_campaign=Badge_Grade)
[![Discord Server](https://img.shields.io/discord/309643527816609793?color=%235CA8FA&label=PCSX2%20Discord&logo=discord&logoColor=white)](https://discord.com/invite/TCz3t9k)

PCSX2 is a free and open-source PlayStation 2 (PS2) emulator. Its purpose is to emulate the PS2's hardware, using a combination of MIPS CPU [Interpreters](<https://en.wikipedia.org/wiki/Interpreter_(computing)>), [Recompilers](https://en.wikipedia.org/wiki/Dynamic_recompilation) and a [Virtual Machine](https://en.wikipedia.org/wiki/Virtual_machine) which manages hardware states and PS2 system memory. This allows you to play PS2 games on your PC, with many additional features and benefits.

## Project Details

PCSX2 has been in development for more than 20 years. Past versions could only run a few public domain game demos, but newer versions can run most games at full speed, including popular titles such as Final Fantasy X and Devil May Cry 3. Visit the [PCSX2 compatibility list](https://pcsx2.net/compat/) to check the latest compatibility status of games (with more than 2500 titles tested).

Installers and binaries for both stable and nightly builds are available from [our website](https://pcsx2.net/downloads/).

## System Requirements

PCSX2 supports Windows, Linux, and Mac platforms. Our [setup documentation page](https://pcsx2.net/docs/setup/requirements) contains additional details on software and hardware requirements.

Please note that a BIOS dump from a legitimately-owned PS2 console is required to use the emulator. For more information, visit [this page](https://pcsx2.net/docs/setup/bios/).

## Contributing / Building

PCSX2 supports translation into other languages using [Crowdin](https://crowdin.com/project/pcsx2-emulator).

See the [Contribution Guide](https://pcsx2.net/docs/contributing/) for more info on how to contribute.

---

Unofficial fan project. PlayStation, PS1, PS2, the PlayStation logo and the PS2 logo are trademarks of Sony Interactive Entertainment. This project is not affiliated with or endorsed by Sony.

<p align="center"><sub><b>RIPPS2</b> <a href="https://akilluminati47.github.io/RIPPS2/">site</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2">repo</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2/releases/latest/download/RIPPS2.elf">download</a> &middot; <a href="https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <b>BIBLE</b> <a href="https://akilluminati47.github.io/BIBLE/">site</a> &middot; <a href="https://github.com/akilluminati47/BIBLE">repo</a> &middot; <a href="https://github.com/akilluminati47/BIBLE/releases/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/bible.51524/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <b>RIPPCSX2</b> <a href="https://akilluminati47.github.io/RIPPCSX2/">site</a> &middot; <a href="https://github.com/akilluminati47/RIPPCSX2">repo</a> &middot; <a href="https://github.com/akilluminati47/RIPPCSX2/releases/latest">download</a> &middot; <a href="https://www.psx-place.com/threads/rippcsx2.51549/">psx-place</a> &nbsp;&nbsp;|&nbsp;&nbsp; <a href="https://github.com/akilluminati47/RIPPS2-themes">Themes</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2-fonts">Fonts</a> &middot; <a href="https://discord.gg/Z7m9u5kby">Discord</a> &middot; <a href="https://github.com/akilluminati47/RIPPS2/tree/main/tools/media-studio">Media</a></sub></p>
