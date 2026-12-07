---
applyTo: "**/Graphics Designer/**,**/Global Script/**,**/Tag Management/**"
description: "WinCC Classic Import - a screen standard of WinCC classic built on picture windows: start screen, screen frame, naming (@ / @@ / none), navigation with picture windows and C functions, faceplate instances and their group displays"
---
<!-- cmsoft:managed wincc-classic-import - Prepare Workspace of WinCC Classic Import updates this file; delete this line to keep your own version -->
# WinCC screens and navigation — a frame of picture windows

How a WinCC V7.5 / V8.x (classic) project built on a screen standard of its own is often structured: a frame of
screens embedded in picture windows, navigation by C project functions that change `PictureName`, and faceplate
instances that open a **group display** ("stacyjka") of the device when clicked. Read this before you add or change
screens, navigation buttons, faceplate instances or group displays.

`<STD>` below stands for the prefix of the screen standard of the project (the frame screens, the faceplate types,
the C functions and their folder share it - see the start screen and `Graphics Designer/**/*.outline.json`). Check the project you
work on (`wincc_list_items`, the outline files) — names of windows, functions and properties may differ.

Navigation can also be designed with the OS Project Editor and the Picture Tree (the PCS 7 / OS way):
`wincc-classic-import-picture-tree.instructions.md`. Which one a project uses: the type of the component Picture Tree in
`wincc_list_devices` (`Navigation.Kind` in `Picture Tree/PictureTree.json`: `os-project-editor` or `custom`).

## 1. Screen frame (who embeds whom)

```
@<STD>_MAIN_2M.pdl  (START SCREEN, 3840 x 1080 = 2 monitors; @<STD>_MAIN_1M.pdl 1920 x 1080 for 1 monitor)
├── @DESK1 (picture window 0,0 1920x1080)    → @<STD>_DESK.pdl
└── @DESK2 (picture window 1920,0 1920x1080) → @<STD>_DESK.pdl          (1M: one window "Desk1")

@<STD>_DESK.pdl (1920 x 1080) — one monitor
├── @WND_HEAD     0,0     1920x150  → @<STD>_HEAD.pdl
│   ├── @AreaMainMenu1  0,0   1920x70 → @<STD>_TOP.pdl     (title, date/time, Previous / Next, logo)
│   └── @WND_BOTTOM     0,70  1920x80 → @<STD>_BOTTOM.pdl  (alarm line)
├── @WND_WORK     0,150   1930x830  → @<STD>_WORK.pdl
│   ├── @WND_DESK  0,0 1920x830 → the PROCESS SCREEN (changed by the navigation)
│   ├── @TOP01 … @TOP10  hidden, movable, OnTop windows for the group displays (faceplate popups)
│   └── WND_OP           hidden operation window
├── @AreaMainMenu 0,981   1920x50   → @Top_Banner.pdl              (main menu: plant areas, alarms, trends)
├── @AreaSubMenu  0,1028  1920x50   → @Sub_Banner_<Area>.pdl       (sub menu of the area, changed by the main menu)
├── @Language     hidden popup      → @Language.pdl
└── @GlobalScriptDiag  hidden application window (Global Script diagnostics; the logo in @<STD>_TOP shows it)
```

- The **start screen** is set in WinCC Explorer: Computer > Properties > Graphics Runtime > Start picture (the
  Graphics Designer list marks it "start picture"). Keep `@<STD>_MAIN_2M` (two monitors) or `@<STD>_MAIN_1M` (one).
- A **process screen** is 1920 x 830 (the size of `@WND_DESK`); a group display view 350 wide; banners 1920 x 50.
- Every screen runs once per monitor. The **monitor number** is the last digit of the window path (`@DESK1`,
  `@DESK2`) — `<STD>_GetScreen(lpszPictureName)` returns `'1'` or `'2'`; the second monitor is offset by 1920 px.
  Never rename `@DESK1` / `@DESK2` / `Desk1`.
- Scripts address screens by **window path**: `<parent screen>.<picture window>:<screen in it>`, e.g.
  `@<STD>_MAIN_2M.@DESK1:@<STD>_DESK.@WND_WORK:@<STD>_WORK`. The window names above are part of the standard — the C
  functions use them by name: never rename `@WND_HEAD`, `@WND_WORK`, `@WND_DESK`, `@TOP01…@TOP10`, `@AreaMainMenu`,
  `@AreaSubMenu`, `WND_VIEW`, `WND_NAV`, `WND_OVW`, `WND_OP`, `@Faceplate`.

## 2. Names — with `@`, with `@@`, without

| Name | What it is | Rule |
|---|---|---|
| `@<STD>_*.pdl` (`@<STD>_MAIN_2M`, `@<STD>_DESK`, `@<STD>_HEAD`, `@<STD>_TOP`, `@<STD>_BOTTOM`, `@<STD>_WORK`) | the frame of the standard | do not change per project except texts / colours |
| `@PG_<STD>_<TYPE>.pdl` + `@PG_<STD>_<TYPE>_<VIEW>.pdl` | group display of a device type and its views (`_OVERVIEW`, `_MENU`, `_STANDARD`, `_SETTING`, `_MAINTENANCE`, `_TREND`) | `<TYPE>` = the type of the faceplate (`AI`, `DI`, `M1S`, `VFD`, `PID`, `TOT`, `1S2P_VALVE`, `REG_VALVE`) |
| `@PG_<STD>_GENERIC_ALARM_RT/HI.pdl`, `@PG_<STD>_InputAnalog.pdl`, `@PG_<STD>_InputBool.pdl` | shared views and input dialogs of the group displays | |
| `@Top_Banner.pdl`, `@Sub_Banner_<Area>.pdl`, `@Sub_Banner_EMPTY.pdl`, `@Language.pdl`, `@ServersStates.pdl` | project navigation and service screens | one `@Sub_Banner_<Area>` per plant area |
| `@@*.pdl` (`@@<STD>_Typicals`, `@@Top_Banner`, `@@Sub_Banner`) | **templates / typicals** — never shown in runtime | copy from them: `@@<STD>_Typicals` holds one configured instance of every faceplate type, `@@Top_Banner` / `@@Sub_Banner` the empty banners |
| `<SITE>_<Area><Screen>.pdl` (no `@`) | **process screens** of the plant, e.g. `<SITE>_PumpStationOverview`, `<SITE>_Main_Alarms`, `<SITE>_Main_Trends` | 1920 x 830; the only screens the navigation shows in `@WND_DESK` |
| `@<STD>_<TYPE>_ICON_<variant>.fpt` | faceplate types (icons of the devices) | `@` = library of the standard |
| `<STD>_<Verb><Object>[_V<n>].fct` in `Library\<STD>\` | project functions (C) of the standard | no `@` — a C function name cannot have one; `_V1` = version: a changed behaviour gets `_V2`, the old one stays for existing calls |
| `<STD>_DEF.h`, `<STD>_CODEF.h` (colours), `<STD>_MASK.h` | headers of the functions | `#include "<STD>\<STD>_CODEF.h"` inside an action |
| `@<name>` internal tags (groups `Navigation`, `<STD>`) | navigation state and settings (section 5) | addressed as `@local::@<name>` (per client computer) |

`@` marks system / framework objects in WinCC (system tags start with `@` too); the standard uses it for everything
that is not a plant-specific process screen. Process screens and their tags never start with `@`.

## 3. Navigation (main menu → sub menu → process screen)

The buttons of the banners are **customized objects** with user properties; their `OnClick` is a C action that
reads the properties and calls the project functions:

| Banner | Button properties | `OnClick` |
|---|---|---|
| `@Top_Banner` (main menu) | `PictureName` = first process screen of the area, `MenuName` = `@Sub_Banner_<Area>` (or `@Sub_Banner_EMPTY`), `Title` | `<STD>_OpenHeadfield(lpszPictureName, MenuName, Title)` then `<STD>_OpenWorkfield(lpszPictureName, PictureName, Title)` |
| `@Sub_Banner_<Area>` (sub menu) | `PictureName` = process screen, `Title` | `<STD>_OpenWorkfield(lpszPictureName, PictureName, Title)` |

The `OnClick` C action of a banner button (keep it, change only the properties of the button):

```c
char* pszWorkPictureName = NULL;
char* pszHeadPictureName = NULL;
char* pszTitleName = NULL;
int iRet;
pszHeadPictureName = GetPropChar(lpszPictureName, lpszObjectName, "MenuName");    // main menu only
pszWorkPictureName = GetPropChar(lpszPictureName, lpszObjectName, "PictureName");
pszTitleName = GetPropChar(lpszPictureName, lpszObjectName, "Title");
iRet = <STD>_OpenHeadfield(lpszPictureName, pszHeadPictureName, pszTitleName);    // main menu only
iRet = <STD>_OpenWorkfield(lpszPictureName, pszWorkPictureName, pszTitleName);
```

What the functions do:

- `<STD>_OpenWorkfield(picture, newScreen, title)` — finds the desk of the monitor (`<root>:@<STD>_DESK.@WND_WORK:@<STD>_WORK`),
  hides all `@TOP01…@TOP10` (open group displays close), writes `@local::@ActualPicture<n>`,
  `@local::@ActualPictureTitle<n>`, `@local::@PictureEnableLeft<n>` / `Right<n>` and sets `PictureName` of
  `@WND_DESK` to the new screen.
- `<STD>_OpenHeadfield(picture, subMenu, title)` — writes `@local::@ActualHeadPicture<n>` and sets `PictureName` of
  `@AreaSubMenu` of the desk.
- `@<STD>_TOP` shows the title (`@ActualPictureTitle<n>`), keeps a history (`@local::@PreviousPicture<n>`,
  `@NextPicture<n>`, `@PreviousHeadPicture<n>`, `@NextCmd<n>` …) for its Previous / Next buttons.

### Add a process screen

1. Create `<SITE>_<Area><Screen>.pdl`, 1920 x 830 (copy an existing process screen of the area for the background and
   the layout).
2. Put the devices on it as faceplate instances (section 4).
3. In `@Sub_Banner_<Area>.pdl` use a free button (empty `PictureName`): set `PictureName` = the new screen (with
   `.PDL`), `Title` = the title shown in `@<STD>_TOP`, `Text` = the button text. Do not change its `OnClick`.
4. Export the screens (`wincc_check_file` first), compile Graphics Designer.

### Add a plant area

1. Copy `@@Sub_Banner.pdl` to `@Sub_Banner_<Area>.pdl` and fill its buttons (as above).
2. In `@Top_Banner.pdl` use a free button: `PictureName` = the first screen of the area, `MenuName` =
   `@Sub_Banner_<Area>.pdl`, `Title`, `Text`.
3. For an entry without a sub menu (alarms, trends) set `MenuName` = `@Sub_Banner_EMPTY`.

## 4. Faceplate instances and their group display ("stacyjka")

### The instance on a process screen

An `HMIFaceplateObject` (copy it from `@@<STD>_Typicals.pdl` — one configured instance per type):

| Property | Value |
|---|---|
| `FaceplateType` | `@<STD>_<TYPE>_ICON_<variant>.fpt` |
| `TagName` | the **structure tag** of the device, e.g. `PT_101` (structure type `AnMeas_HMI`) |
| `FPType` | `<STD> <TYPE> Control` — fixed per type, e.g. `<STD> AI Control`; it names the group display `@PG_<STD>_<TYPE>` |
| interface properties (`PV`, `Unit`, `dwStatus1`, `dwAlm1`, …) | tag dynamics with the **absolute** members: `PT_101.Sts_Val`, `PT_101.PV#Unit`, `PT_101.Sts_W1`, `PT_101.AlmStatus` |
| `TagVisible` | tag `@local::@ShowTagName` (shows the tag names on all screens) |
| `ToolTipText` | tag `<Tag>.ToolTip` |
| `PasswordLevel` | 18 (as the typicals) |
| event `OnClick` | C action `<STD>_OpenGroupDisplay_V1(lpszPictureName,lpszObjectName);` |

Name the instance after the device (`PT_101_HMI`). When you copy an instance, change `TagName` AND every tag
dynamic to the new device — a forgotten member shows the values of the old device.

### What a click does — `<STD>_OpenGroupDisplay_V1(picture, object)`

1. Reads `FPType` of the instance (`<STD> AI Control`) → the group display `@PG_<STD>_AI` (text between `<STD> ` and
   ` Control`).
2. Looks for the group display of the same device among the visible `@TOP01…@TOP10` of `@<STD>_WORK` (then it reopens it),
   otherwise takes the first hidden `@TOPxx`.
3. Moves the window to the mouse position (minus the position of `@WND_WORK`, minus 1920 on monitor 2), sets its
   `PictureName` = `@PG_<STD>_<TYPE>` and `Visible` = true.
4. Writes `TagName` and `FPType` (= `@PG_<STD>_<TYPE>`) into the hidden object `@Faceplate` of the group display.

The VBS `OnChange` of `Left` / `Top` / `Width` / `Height` of every `@TOPxx` keeps the window inside `@WND_DESK`.
At most 10 group displays are open at a time; a navigation (`<STD>_OpenWorkfield`) closes them all.

### The group display `@PG_<STD>_<TYPE>.pdl`

| Object | Role |
|---|---|
| `@Faceplate` (hidden customized object) | `TagName`, `FPType`, `CurrentUser` (tag `@CurrentUser`); `OnChange` of `TagName`: C `<STD>_UpdateGroupTagname_V1(lpszPictureName,lpszObjectName,value);` |
| `WND_OVW` (top, 60 high) | `@PG_<STD>_<TYPE>_OVERVIEW` — tag name, comment |
| `WND_NAV` (40 high) | `@PG_<STD>_<TYPE>_MENU` — the view buttons |
| `WND_VIEW` | the view: first `@PG_<STD>_<TYPE>_STANDARD` |
| `WND_OP` | hidden operation window |

`<STD>_UpdateGroupTagname_V1` sets **`TagPrefix` = the tag name on all four windows first**, then their `PictureName`,
writes the tag name into the caption of the `@TOPxx` window, sizes the windows to the view and splits the member
`<Tag>.Item` (`FP@<Tag>`) into the section / equipment texts.

The views therefore use **relative tags** — a leading `.` and the member: `.Sts_Val`, `.PV#Unit`,
`.Params_Hi_Value`, `.Cmd_W1`, triggers `.OP_ConfigAL`. With `TagPrefix` = `PT_101` the view shows
`PT_101.Sts_Val`. Never write an absolute device tag into a view of a group display.

The menu `@PG_<STD>_<TYPE>_MENU` has buttons `btnMenu<n>`; the `Text` of a button is the view name. Its `OnClick`
colours the buttons (`<STD>_CO_MENU_BLUE` / `<STD>_CO_MENU_GREY`) and calls
`<STD>_ChangeView_V1(lpszPictureName, lpszObjectName, <Text>)`, which loads `@PG_<STD>_<TYPE>_<Text>` into `WND_VIEW`
(`ALARM_RT` / `ALARM_HI` → `@PG_<STD>_GENERIC_ALARM_RT/HI`). Unused buttons are `btnMenuDisable<n>`.

Values are entered with `<STD>_OpenInputAnalog_V1` / `<STD>_OpenInputBool_V1` (dialogs `@PG_<STD>_InputAnalog` /
`@PG_<STD>_InputBool`, confirmed by `<STD>_InputAnalogOK_V1` / `<STD>_InputBoolOK_V1`, logged by `<STD>_OperationLog_V1`).

### Add a view to a group display

1. Create `@PG_<STD>_<TYPE>_<VIEW>.pdl` (copy `_STANDARD`; 350 wide), only relative tags.
2. In `@PG_<STD>_<TYPE>_MENU.pdl` turn a `btnMenuDisable<n>` into `btnMenu<n>` (copy an active button) with
   `Text` = `<VIEW>`.

### Add a device type

1. Structure type `<Type>_HMI` (Tag Management/Structure Types) with the members the PLC block provides (`Sts_W1`, `Sts_Val`,
   `Cmd_W1`, `AlmStatus`, `Comment`, `Item` …).
2. Faceplate type `@<STD>_<TYPE>_ICON_<variant>.fpt` from the closest one (`wincc_faceplate` `new`), its interface,
   `FPType` value `<STD> <TYPE> Control`.
3. Group display `@PG_<STD>_<TYPE>.pdl` with `_OVERVIEW`, `_MENU`, `_STANDARD` (and the other views) copied from the
   closest type; rename nothing inside them but the views' contents.
4. One configured instance in `@@<STD>_Typicals.pdl` for the next copies.

## 5. Navigation tags (internal, `@local::`)

| Tag (`<n>` = monitor 1 / 2) | Group | Meaning |
|---|---|---|
| `@ActualPicture<n>`, `@ActualPictureTitle<n>`, `@ActualHeadPicture<n>` | Navigation | screen, title and sub menu shown (start values = the first screen of the project) |
| `@PreviousPicture<n>`, `@NextPicture<n>`, `@Previous/NextHeadPicture<n>`, `@Previous/NextPictureTitle<n>`, `@NextCmd<n>` | Navigation | history of Previous / Next in `@<STD>_TOP` |
| `@PictureEnableLeft<n>`, `@PictureEnableRight<n>` | <STD> | Previous / Next enabled |
| `@ShowTagName`, `@Debug`, `@CurrentUser` | <STD> | show tag names on the instances, debug output of the functions, user name |

Set the start values of `@ActualPicture<n>` / `@ActualPictureTitle<n>` / `@ActualHeadPicture<n>` to the first screen
of the project (the screen `@WND_DESK` and `@AreaSubMenu` show at the start, too).

## 6. Rules for agents

- Never rename the frame screens, their picture windows or `@Faceplate`; never change the `<STD>_*` functions for one
  project — add a `_V<n+1>` function when the behaviour must change.
- New process screens are 1920 x 830, without `@`, with the site prefix; new framework screens get `@`; templates `@@`.
- A button of a banner is changed through its properties `PictureName` / `MenuName` / `Title` / `Text`, never by a new
  script. Names in `PictureName` carry `.PDL`.
- An instance's `FPType` must match an existing `@PG_<STD>_<TYPE>.pdl`; its `TagName` must be a structure tag of the
  matching structure type.
- Views of group displays use relative tags only (`.member`); process screens use absolute tags (`<Tag>.member`).
- Before an export: `wincc_check_file` (C actions compiled by WinCC, tags checked); after: compile Graphics Designer.
- Use `Graphics Designer/**/*.outline.json` to find where a screen, a faceplate type or a tag is used.
