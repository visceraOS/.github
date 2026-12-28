<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/banner.svg"><img src="assets/banner.svg" alt="visceraOS: written in Blood, Void to the bone. A heart drawn in characters beats beside the name." width="100%"></picture></p>

<h3 align="center">A Linux distribution on <a href="https://voidlinux.org">Void</a>, with a desktop written in <a href="https://github.com/anomalyco/blood">Blood</a>.</h3>

<p align="center">
  <a href="#anatomy"><b>Anatomy</b></a> ·
  <a href="#marrow-the-desktop"><b>Desktop</b></a> ·
  <a href="#vital-signs"><b>Vital signs</b></a> ·
  <a href="#defib"><b>Rollback</b></a> ·
  <a href="#where-it-stands"><b>Status</b></a>
</p>

| **Light** | **Quiet** | **Whole** |
|:--|:--|:--|
| The compositor holds 50 terminals in 27 MB, and the bar runs on one thread. | A desktop at rest sleeps until something happens. | Compositor, shell and toolkit are one tree in one language. |

> [!NOTE]
> visceraOS is pre-alpha. The desktop runs in our tests on virtual screens. There is no image to install yet.

## Anatomy

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/anatomy.svg"><img src="assets/anatomy.svg" alt="The parts of visceraOS as stacked plates: dermis, ichor, bloodwire and gridvein work; clotgate, siphon and linux-overdose are planned; Void Linux is the base" width="100%"></picture></p>

| Part | What it does | State |
|:--|:--|:--|
| **dermis** | draws our windows: text, colours, icons, input | works |
| **ichor** | the shell: bar, dock, launcher, notifications, widgets, settings | works |
| **bloodwire** | the protocol between shell, compositor and your scripts | works |
| **gridvein** | the Wayland compositor, on a canvas without edges | works |
| **clotgate** | the lock screen | planned |
| **siphon** | the system tool: update, repair, roll back | planned |
| **linux-overdose** | two tuned kernels, one for any x86-64 and one for Zen 4 and 5 | planned |
| **Void Linux** | glibc, runit and xbps | base |

## Marrow, the desktop

**Marrow** is gridvein and ichor together, and later clotgate.

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/canvas.svg"><img src="assets/canvas.svg" alt="gridvein: windows on a canvas without edges, joined in groups, while the screen moves and zooms over them" width="100%"></picture></p>

- **Your screen is a view.** Pan, zoom and pinch over a plane that never ends, and save places as bookmarks.
- **Windows that hold together.** They snap into groups that move, resize and maximize as one.
- **Suspend a window.** Its app ends and its picture stays where it was. A click starts the app again.
- **Your apps.** Wayland apps run as they are, X11 apps through [xwayland-satellite](https://github.com/Supreeeme/xwayland-satellite).

| | |
|:--|:--|
| <img src="assets/widgets.png" width="480" alt="ichor: the bar and desktop widgets with calendars, a clock, a note and graphs"> | <img src="assets/settings.png" width="480" alt="ichor: the settings window on the page for the dock, in a blue theme"> |
| **Widgets** that live on the desktop | **Settings** that apply while you drag |

<sub>Real screenshots of the Blood desktop on a virtual screen, with sample data.</sub>

## Vital signs

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/vitals.svg"><img src="assets/vitals.svg" alt="Memory of the compositor, Rust then Blood: empty 92 and 8 MB, 10 terminals 105 and 14, 25 terminals 117 and 23, 50 terminals 139 and 27. No wakeups at rest." width="100%"></picture></p>

The Rust side is the desktop of [xcyOS](https://github.com/xcyOS), where these ideas come from. It is more complete, and it draws with a GPU that the test machine only imitates, so read this as a first sign and not as a verdict. Measured on 28 December 2026.

## Defib

<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/still/defib.svg"><img src="assets/defib.svg" alt="Planned: a snapshot, an update, two failed boots, then defib starts the last good snapshot" width="100%"></picture></p>

This is the plan, not a feature yet. **siphon** takes a btrfs snapshot before each update. If two boots fail, **defib** starts the last good snapshot by itself. **coldpack**, a kernel of Void's own, waits in the boot menu.

## Where it stands

| Works today | Next | Later |
|:--|:--|:--|
| the canvas, groups, bookmarks, session restore | blur and drawing with the GPU | clotgate, siphon and defib |
| bar, dock, launcher, notifications, tray, widgets, settings | several monitors | the kernels and signed packages |
| Wi-Fi, Bluetooth, sound and power popups | a run on real computers | an image to install |

The repositories will open here as the parts are ready.

## Standing on

[Void Linux](https://voidlinux.org) ·
[Blood](https://github.com/anomalyco/blood) ·
[artery](https://github.com/codebam/artery) ·
[driftwm](https://github.com/malbiruk/driftwm)

<sub>visceraOS is an independent Linux® distribution based on Void Linux. It is not affiliated with, sponsored by or endorsed by the Void Linux project. Linux® is the registered trademark of Linus Torvalds in the U.S. and other countries.</sub>
