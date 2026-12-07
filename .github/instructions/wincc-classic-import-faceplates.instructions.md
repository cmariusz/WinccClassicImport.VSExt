---
applyTo: "**/*.fpt,**/*_fpview.xml,**/*.interface.json"
description: "WinCC Classic Import - WinCC faceplate types (.fpt): structure, how to edit them and how to create new ones"
---
<!-- cmsoft:managed wincc-classic-import - Prepare Workspace of WinCC Classic Import updates this file; delete this line to keep your own version -->
# WinCC faceplate types (.fpt)

A faceplate type is a reusable block (an icon of a valve, a pump, an analog value...) that screens use as
**instances** (`HMIFaceplateObject` in the screen XML, `FaceplateType="<type>.fpt"`, its interface properties as
properties of the instance). The type itself is `GraCS\<type>.fpt` of the WinCC project; the import copies it to
`Graphics Designer/[<folder>/]<type>.fpt` - in the workspace folder of its folder of the Graphics Designer (binary - never
edit it as text). Instances refer to a type by its name, whatever folder it is in.

WinCC lets no automation open a `.fpt`. WinCC Classic Import edits the file itself - tool `wincc_faceplate`
(argument `action`), or the menu of a faceplate type in the Project view and of its files in the Explorer (PRO):

| `action` | Menu | What it does |
|---|---|---|
| `info` | Faceplate: Show Info | type name and GUID, size, interface properties and their links, internal tags, triggers, VBS procedures, objects, **warnings** |
| `export-interface` | Faceplate: Edit Interface (JSON) | writes `<type>.interface.json` next to the `.fpt` |
| `import-interface` (`filePath` = that JSON) | Faceplate: Write Interface to WinCC | writes the interface and the internal tags into the type |
| `edit-content` | Faceplate: Edit Content as Screen | the objects, properties, dynamics and scripts of the type as the screen `<type>_fpview`: writes `Graphics Designer/<type>_fpview.xml` |
| `write-content` (`filePath` = that XML) | Faceplate: Write Content to WinCC | applies the XML, writes the content back into the type, deletes the view screen |
| `new` (`faceplate` = source, `name` = new type) | Faceplate: New Type from This... | a new type with its own name and type GUID |

## Rules

- **Work on a copy of the WinCC project.** Every write keeps a copy of the type in `.wincc/backups/faceplates/`.
- **Close the type in the Graphics Designer** before a write - the add-on refuses a file that is open there. While any
  `.fpt` is open in the Graphics Designer, WinCC also refuses to create faceplate instances.
- **Never copy a `.fpt` to get a new type** - a copied file keeps the name and GUID of its source inside (`info` warns).
  Use `new`.
- **Never export `<type>_fpview.xml` with `wincc_export_file`** - `write-content` does that and writes the type.
- Keep the interface consistent with the objects: every link names an object of the type. `info`, `write-content` and
  `import-interface` warn about links to objects that do not exist. Renaming an object breaks its links - rename the
  link in the interface JSON too.
- Renaming or removing an interface property breaks the value that instances on screens set for it - update the
  instances (screen XML) as well.
- After every change: `info` (no warnings), then check the type in the Graphics Designer (open it, *Edit > Configure
  faceplate type*) and an instance on a test screen.
- `write-content` checks the view first, as an export does (`winccClassicImport.checkBeforeExport`): the Graphics
  Designer saves a VB script it cannot compile as an **empty** procedure. Fix every error of the check; the host also
  refuses a write in which a script of the XML came back empty - the type stays unchanged.
- An event removed from the XML is removed from the type (the add-on drops the VBS procedures no object calls - the
  Graphics Designer keeps them in the module).

## Edit the content of a type (objects, colors, texts, scripts)

1. `wincc_faceplate` `action: "edit-content"`, `faceplate: "<type>"` - writes `Graphics Designer/<type>_fpview.xml` (and the
   screen `<type>_fpview` in GraCS).
2. Edit the XML like any screen XML (objects, properties, `<Dynamic>`, `<Event>` VBS / C actions). The Graphics
   Designer keeps the type's triggers and VBS module up to date itself.
3. `wincc_faceplate` `action: "write-content"`, `filePath: "<...>/Graphics Designer/<type>_fpview.xml"` - the view is applied,
   written back into the type and deleted (in WinCC and in the workspace).

Coordinates are relative to the type (0,0 = top left); the type's size is `width` / `height` of `info`.

## Edit the interface (properties of the instances) and the internal tags

`export-interface` writes:

```json
{
  "Type": "@MyValve", "TypeGuid": "{...}",
  "Properties": [
    { "Name": "PV", "Guid": "{...}", "Links": [ { "Object": "Value", "Property": "OutputValue" } ] },
    { "Name": "FrameColor", "Links": [ { "Object": "Frame", "Property": "BorderColor" } ] }
  ],
  "InternalTags": [
    { "Name": "byStatus", "Type": 2, "VarType": 16, "StartValueHex": "00", "Text": "", "Links": [] }
  ]
}
```

- A property links to one or more `object.property` of the type; its value goes to all of them. The property names are
  those of WinCC (as in the screen XML: `OutputValue`, `BackColor`, `Visible`, `Text`, ...).
- A new property needs no `Guid` (one is generated); keep the `Guid` of existing properties - instances use it.
- Property names: letters, digits, `_`.
- Internal tags (the type's own tags, *Edit faceplate tags* in the Graphics Designer): `VarType` is the VARIANT type of
  the start value (seen: 11 = bool with `Type` 1, 16 = 8-bit with `Type` 2), `StartValueHex` its bytes (little
  endian); `Links`: `object.property` driven by the tag (seen: `Mode` 3). Only these combinations are known - copy an
  existing tag of the same kind and check the result in the Graphics Designer.

## Create a new type

1. `wincc_faceplate` `action: "new"`, `faceplate: "<the closest type>"`, `name: "<NewType>"` (WinCC has no empty
   template a tool can create).
2. Change its content (above): delete what you do not need, add objects, write the scripts.
3. Write its interface (above).
4. Use it: an `HMIFaceplateObject` with `FaceplateType="<NewType>.fpt"` in a screen XML, then its interface properties.

## Faceplates in Runtime (verified on WinCC V8.1)

- **A VB script of the type sees only the type.** An event of an object inside the type runs with `Item` = that
  object, `HMIRuntime.Tags` works, but `Item.Parent`, `HMIRuntime.Screens` and `HMIRuntime.ActiveScreen` fail. Whatever
  acts on the screen around the instance (open a popup, change a picture window) belongs to an event of the
  **instance** on the screen: `<Events><Event name="OnClick">` of the `HMIFaceplateObject` in the screen XML - there
  `Item` is the instance and `Item.Parent` the screen.
- A script of the screen cannot read the interface properties of an instance (`Item.Properties("<property>")` fails):
  write the value (e.g. the structure tag of the instance) into the script of each instance.
- Runtime loads the faceplate types when it starts: after `write-content` / `import-interface` deactivate and activate
  Runtime. A changed screen is loaded again when it is selected again.
- With `GlobalColorScheme` = true (the default of new objects) the colors come from the design of the project and
  `BackColor` is ignored - a green and a grey lamp look the same. Set `GlobalColorScheme` to `false` on every object
  whose color carries information (lamps, states).
- Runtime calls the event procedures through the configuration of the objects, not by the names of the VBS procedures.

## LED faceplate that opens a popup (station) of its structure

A small faceplate per structure (an LED + the name of the structure); a click opens one popup screen that shows the
members of that structure. One popup serves every structure of the same type: it uses **relative tags** and the
picture window that shows it sets the structure with its `TagPrefix`.

1. **Faceplate type** (content + interface): the LED (two circles, the upper one `Visible` from the interface property
   `Sts`; `GlobalColorScheme` false), a text linked to `Title`; no scripts in the type.
2. **Popup screen** `<Type>_Popup.xml`: objects whose dynamics use the **members** of the structure without a prefix
   (`TestBool_Sts`, `TestInt` ...). `wincc_check_file` reports them as relative tags (info), not as missing tags.
3. **Screen with the instances**: a picture window (`HMIPictureWindow`, e.g. `FP_Popup`: `Visible` false, `Caption`,
   `CloseButton`, `OnTop`, `AdaptSize` true) and per instance an `OnClick` VBS:

   ```vb
   ' TagPrefix before PictureName: the screen is loaded with the prefix
   Dim pw
   Set pw = Item.Parent.ScreenItems("FP_Popup")
   pw.Visible = False
   pw.TagPrefix = "TestDB_TestStr1."
   pw.PictureName = "TestHMI_Popup.pdl"
   pw.CaptionText = "TestStr1"
   pw.Visible = True
   ```
4. **Commands of the popup** (bool): the HMI only **sets** the command bit, the PLC executes it and **resets** it after
   reading (e.g. `IF Cmd THEN Sts := NOT Sts; Cmd := FALSE; END_IF;`). A button script in the popup:

   ```vb
   Dim t
   Set t = HMIRuntime.Tags("TestBool_Cmd")      ' relative: completed by the TagPrefix of the window
   t.Write 1
   If t.LastError <> 0 Then                     ' else name the member in full
       Dim prefix
       prefix = ""
       On Error Resume Next
       prefix = Item.Parent.Parent.TagPrefix
       On Error GoTo 0
       HMIRuntime.Tags(prefix & "TestBool_Cmd").Write 1
   End If
   ```
5. Export: faceplate (`write-content`, `import-interface`), popup and screen (`wincc_export_file`), then restart Runtime.

## Outline of screens and faceplate types (`<name>.outline.json`)

With the setting `winccClassicImport.screenOutline` (on by default) every import of screens / faceplate types writes
`<name>.outline.json` next to the `.pdl` / `.fpt`: objects (type, position, size, group), their texts, the project
tags they use, the screens and faceplate types they refer to, the VBS scripts - read from the file in milliseconds.
Use it to find things (which screens use a tag, where a faceplate type is used) and to understand a screen; edit
through the screen XML (`wincc_import_item` on the screen writes it) - the outline is never exported.

## What a .fpt contains (for analysis)

An OLE compound file. Streams:

| Stream | Content |
|---|---|
| `Contents` | the objects - the same format as a screen's `Contents` (MFC archive: per object class GUID, name, rectangle, record length, properties) |
| `Events` | the VBS module (UTF-16 XML); procedures `<EncodedType>_<object>_<property>_OnPropertyChanged` (`_` -> `X005F`, `@` -> `X0040`) |
| `DynamicsStream` | the triggers: property-change scripts and internal-tag links per `object.property` |
| `FaceplateTypeInfo` | type name and type GUID |
| `PublicisedProps` | the interface properties and their links |
| `InternalTags` | the internal tags |
| `PublicisedEvents`, `PublicisedTags`, `InternalTextLists`, `InternalGraphicLists` | interface events, interface tags, text / graphic lists (empty in the known types - not supported) |
| `PublicisedPopupScreen` | the popup screen setting (kept) |
| `FPTVersionAndHistory` | version history of the type (WinCC maintains it, kept) |
| `\005SummaryInformation`, `\005DocumentSummaryInformation` | preview picture, document properties |
| `apc` (storage) | VBA project of the type (not editable) |

Not verified: C actions in types (VBS is - also in Runtime, see *Faceplates in Runtime*).
