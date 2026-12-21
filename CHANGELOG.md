# PrettyReMark Changelog

## [1.25] - 2026-12-21
- Taskbar and title-bar icons now scale with the Windows display scale (no more tiny icon at 250%)
- Program icon file now holds nine sizes (16 to 256 pixels) instead of three

## [1.24] - 2026-10-16
- Changed: inline code background in dark mode is more visible (opacity raised from 20% to 30%)
- Added: right-click menu on sidebar items to load a file in external editor
- Added: EditorPath setting in settings.json (defaults to Notepad) for the “Edit in...” menu item

## [1.23] - 2026-10-14
- Move repository to GitHub from GitLab

## [1.22] - 2026-10-14
- Add "Page n of k" to each currently-displayed document

## [1.21] - 2026-10-09
- Recognize when a loaded file has been removed, and close its window

## [1.20] - 2026-10-05
- modify Inno Setup config file to handle redistributable file for WebView2
- modify Inno Setup to *not* display the "restart" dialog after installing WebView2

## [1.19] - 2026-10-03
- In-page #anchor links now work, so table-of-contents links jump to their sections. Headings get GitHub-style ids.
- New Back button (↩) in the status bar returns you to where you were before the last link jump; clicking it again bounces forward. Alt+Left does the same. 
- The zoom slider now has a tooltip.
- The status bar is larger and uses the sidebar colors.
- Back button no longer resets (i.e., disables) after scrolling at destination

## [1.18] - 2026-09-26
- add tweak to fix incorrect Unicode "Em-dash" characters

## [1.17] - 2026-09-23
- Files in sidebar can now be drag-and-dropped to new positions in the list
- Tab bar is re-positioned to show the current active file

## [1.16] - 2026-09-22
- fixing documents and images
- Modify tab bar colors to use sidebar color options

## [1.15] - 2026-09-22
- Changed default state of `show tab bar` option from `disabled` to `enabled`

## [1.14] - 2026-09-18
- Fixed: find/F3 navigation not scrolling to matches (broken by CSS zoom on #content-area) 
- Fixed: find not **reaching** matches inside collapsed [details] sections (now auto-expanded on jump, matching native find-in-page behavior).
- Fixed: unlabeled fenced blocks getting syntax highlighting

## [1.13] - 2026-09-16
- Update Inno Setup file to use configurable destination folder

## [1.12] - 2026-09-14
- Adding debug options
- begin work on `winget` distribution

## [1.11] - 2026-09-14
- running `roslynator` on `Program.cs` and resolving warnings
- added option to enable/disable tabs, default: disable
- modified `settings.json` to have each element on a separate line
- modify Makefile to allow recovery from release with pending commits
- modify Makefile to block `release` and `update` with pending commits

## [1.10] - 2026-09-10
- deal with `mailto:` links
- Make a global change to hand *all* unknown extensions to Windows' handlers
- set program to pop to top of window stack when loading a new `.md` file

## [1.09] - 2026-09-09
- Add tooltips to sidebar entries 
- Make width of sidebar resizeable and persistent
- Modify the build rule to manually regenerate AppVersion.cs from VERSION in CHANGELOG.md

## [1.08] - 2026-09-09
- convert rebuild.cmd to Makefile
- prepare for first release

## [1.07] - 2026-09-09
- Create installer via Inno Setup 7
- Update documents

## [1.06] - 2026-09-08
- renaming program to PrettyReMark, in preperation for distributing it

## [1.05] - 2026-09-08
- final code and layout tweaking

## [1.04] - 2026-09-08
- update documents (including README.md, LICENSE.txt)
- added colors and options to Options dialog

## [1.03] - 2026-09-07
- Implement Options dialog and menu link
- Make program recall current display position in *each* file, across document changes 
  as well as program restarts.

## [1.02] - 2026-09-07
- added version number to About dialog (see `AppVersion.cs`)
- moved main text colors to `colors.json`
- save/restore size/position of dialog

## [1.01] - 2026-09-07
- forked project into my workspace
- added fix for displaying inline images and opening html files in appropriate programs
- added `rebuild.cmd` script to rebuild the project

## [1.00] - 2026-03-07
- original release
