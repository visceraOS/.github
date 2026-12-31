<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/banner.svg"><img src="assets/banner.svg" alt="nu11void: written in Blood, Void to the core. Beside the name stands the sign, a hood of blood in cells with a lit zero where the face would be." width="100%"></picture></p>

<h3 align="center">A Linux distribution on <a href="https://voidlinux.org">Void</a>, with a desktop written in <a href="https://github.com/anomalyco/blood">Blood</a>.</h3>

<p align="center">
  <a href="#the-parts"><b>Parts</b></a> ·
  <a href="#nu11de-the-desktop"><b>Desktop</b></a> ·
  <a href="#apps"><b>Apps</b></a> ·
  <a href="#hardware"><b>Hardware</b></a> ·
  <a href="#measured"><b>Measured</b></a> ·
  <a href="#defib"><b>Rollback</b></a> ·
  <a href="#where-it-stands"><b>Status</b></a>
</p>

| **Light** | **Quiet** | **Whole** |
|:--|:--|:--|
| The compositor holds 50 terminals in 30 MB, and the bar runs on one thread. | A desktop at rest sleeps until something happens. | Compositor, shell, lock screen, toolkit and apps are written in one language. |

> [!NOTE]
> nu11void is pre-alpha. The desktop and its apps run in our tests on virtual screens, many of them on Void with its own packages, but not yet on a real computer. Test images with an installer exist, and have only run in a virtual machine; none is published yet.

## The parts

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/parts.svg"><img src="assets/parts.svg" alt="The parts of nu11void as stacked plates: nu11.ux, nu11.sh, nu11.wire, nu11.wm, nu11.gate and nu11.os work; linux-nu11void is planned; Void Linux is the base" width="100%"></picture></p>

| Part | What it does | State |
|:--|:--|:--|
| **nu11.ux** | draws our windows: text, colours, icons, input, and a top bar in the colours of each app | works |
| **nu11.sh** | the shell: bar, dock, launcher, notifications, widgets, settings | works |
| **nu11.wire** | the protocol between shell, compositor and your scripts | works |
| **nu11.wm** | the Wayland compositor, on a canvas without edges, drawn with Vulkan or on the CPU | works |
| **nu11.gate** | the lock screen, and the login screen; when the lock crashes, the screen stays black and locked | works |
| **nu11.os** | the system tool: update, repair, roll back | works |
| **linux-nu11void** | two tuned kernels, one for any x86-64 and one for Zen 4 and 5 | the recipe is written, not built yet |
| **Void Linux** | glibc, runit and xbps | base |

## nu11.de, the desktop

**nu11.de** is nu11.wm, nu11.sh and nu11.gate together, made for mouse and keyboard.

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/canvas.svg"><img src="assets/canvas.svg" alt="nu11.wm: windows on a canvas without edges, joined in groups, while the screen moves and zooms over them" width="100%"></picture></p>

- **Your screen is a view.** Pan and zoom over a plane that never ends, and save places as bookmarks.
- **Windows that hold together.** They snap into groups that move, resize and maximize as one.
- **Tiles when you want them.** A focus strip puts the windows of a monitor into one endless row or column, a group can tile itself, and desk mode snaps windows to the edges. One key ends each, and the canvas is as it was.
- **Suspend a window.** Its app ends and its picture stays where it was. A click starts the app again.
- **Your apps.** Wayland apps run as they are, X11 apps through [xwayland-satellite](https://github.com/Supreeeme/xwayland-satellite).

| | |
|:--|:--|
| <img src="assets/widgets.png" width="480" alt="nu11.sh: the bar and desktop widgets with calendars, a clock, a note and graphs"> | <img src="assets/settings.png" width="480" alt="nu11.sh: the settings window on the page for the dock, in a blue theme"> |
| **Widgets** that live on the desktop | **Settings** that apply while you drag |

<sub>Real screenshots of the Blood desktop on a virtual screen, with sample data.</sub>

## Apps

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/apps.svg"><img src="assets/apps.svg" alt="Six programs: autopsy for files and disks, optics for pictures, scrape for screenshots, films and text, tokenbleed as a meter for coding agents, endlessvein for walls made of characters, suture for web sites" width="100%"></picture></p>

- **autopsy** is the file manager. It measures the whole disk, finds duplicates, opens drives and servers, and lets other programs choose files.
- **optics** shows, turns and crops pictures, and keeps in memory only what the window shows.
- **scrape** cuts pictures out of the screen, records it, picks colours, and reads text and QR codes.
- **tokenbleed** reads the logs of 49 coding tools, such as Claude Code and Codex, on your machine and says what they cost. It sends nothing, unless you turn on Limits, which asks Claude or Codex how much of your plan is left.
- **endlessvein** draws walls of characters that go on for ever. nu11.wm lays them on the canvas, and they move while you see them.
- **suture** is the toolkit for our web sites: pages written in Blood, built into finished files.
- **slopai**, small language models that run at home, is planned.

## Hardware

nu11void is for Void Linux alone, with glibc, runit and native Wayland. It is meant for every x86-64 processor and every graphics card.

| | How it is meant to run | Tried so far |
|:--|:--|:--|
| **Processor** | one build for every x86-64, and more for Zen 4 and 5 where they measure faster | the build for every x86-64; gains on Zen are not measured |
| **Graphics card** | Vulkan 1.3 on AMD, Intel and NVIDIA, with an eye on the RTX 50 series | only a Vulkan driver that runs on the CPU |
| **No graphics card** | the CPU draws the same picture | yes |
| **Monitors** | several at once, each with its own scale, HDR and a rate that follows the game | several and scaled ones on virtual screens; HDR and variable rates on no real monitor |

## Measured

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/numbers.svg"><img src="assets/numbers.svg" alt="Memory of the compositor, Rust then Blood: empty 114 and 8 MB, 10 terminals 130 and 15, 25 terminals 141 and 23, 50 terminals 155 and 30. No wakeups at rest." width="100%"></picture></p>

The Rust side is the desktop of [xcyOS](https://github.com/xcyOS), where these ideas come from. It is more complete, and it draws with a GPU that the test machine only imitates, so read this as a first sign and not as a verdict. nu11.wm drew on the CPU for these figures. Measured on 28 December 2026.

## Defib

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/defib.svg"><img src="assets/defib.svg" alt="A snapshot, an update, two failed boots, then defib starts the last good snapshot" width="100%"></picture></p>

**nu11.os** takes a btrfs snapshot before each update. If two boots fail, **defib** starts the last good snapshot by itself. This works on an installed Void in a virtual machine; no real computer has tried it, and the test images come without nu11.os. **coldpack**, a kernel of Void's own that waits in the boot menu, is planned.

## Where it stands

| Works today | Next | Later |
|:--|:--|:--|
| the canvas, groups, tiling, bookmarks, session restore, blur | a run on real computers and graphics cards | coldpack |
| bar, dock, launcher, notifications, tray, widgets, settings, 36 themes | HDR and variable rates on real monitors | signed packages, published |
| Wi-Fi, Bluetooth, sound and power popups | a first build of the kernels | an image for everybody |
| lock and login screen, file manager, picture viewer, screenshots | nu11.os in the image | slopai |
| several monitors, sharp drawing on scaled screens, moving walls | | |
| nu11.os and defib | | |

The repositories will open here as the parts are ready.

## Standing on

[Void Linux](https://voidlinux.org) ·
[Blood](https://github.com/anomalyco/blood) ·
[artery](https://github.com/codebam/artery) ·
[driftwm](https://github.com/malbiruk/driftwm)

<sub>nu11void is an independent Linux® distribution based on Void Linux. It is not affiliated with, sponsored by or endorsed by the Void Linux project. Linux® is the registered trademark of Linus Torvalds in the U.S. and other countries.</sub>
