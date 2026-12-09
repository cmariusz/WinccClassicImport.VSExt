# Changelog

## [1.0.0] - 2026-12-09

- First release.
- License terms (EULA) 1.0, Terms of Sale 1.0 and Privacy Policy 1.0 - the final texts (they replace the drafts): the
  subscription and the day pass, the free trial, moving a license, the license check-in, the automated block, the
  data the extension processes and what AI assistants you connect receive.
- Import Tags from TIA (`wincc_import_tia_tags`): the members of an anonymous `Struct` of a data block (declared in the
  block, not a PLC data type) and of an Array of Struct are imported like those of a PLC data type - flat
  `<DB>_<path>_<member>` with their own addresses, nested structures included; before, they were skipped as
  "data type 30 is not supported". With `structures` an anonymous structure stays flat (it has no type name); inside a
  PLC data type it is flattened into that structure type.
- Import Tags from TIA: the result tells whether the connection only allows a secure PLC connection, whether it has the
  PLC certificate and whether the export carries one. A secure connection without the certificate (Runtime shows it
  "Disconnected") is a warning in the Problems panel and `wincc_get_problems`, with the steps in Tag Management
  (AS Symbols > Load from file) - WinCC V8.1 offers no interface to adopt the certificate from the add-on.
- Import Tags from TIA: the call may take up to 30 minutes (before: 10) - reading a large export with WinCC's importer
  alone took almost 9 minutes (98,000 rows).
- Alarm Logging: the single alarm files (`ClassNN.csv`) have a `Priority` column (0-16) - imported from WinCC and
  exported to it (empty or missing = WinCC's priority stays). The priority is not in the configuration interface the
  other columns use; it is written through Alarm Logging after them, and the alarm is compared before and after.
- Alarm Logging: `MessageClasses.csv` has one column per acknowledgment setting of a class - `AckCameIn`, `AckWentOut`,
  `Flashing`, `FlashFirstOnly`, `WithoutWentOut` (1 / 0, next to the whole `AckPhilosophy`); an empty cell keeps the
  value of WinCC (before, an empty color became black and an empty `AckPhilosophy` 0). Classes and types are still
  created in Alarm Logging; WinCC has no flash colors to set.
- Check File (`wincc_check_file`) checks the CSV files of Alarm Logging (single alarms, message classes, message groups)
  and the tag files: columns, duplicate numbers / names, classes and types of Alarm Logging, trigger tags and their bits,
  priorities, text lengths, connections, structure types, values. The export runs the check first and refuses a file
  with errors; Check File is in the context menu of `.csv` files.
- Screens: a Dynamic Dialog written by hand is created in WinCC. The screen XML takes the expression from `<Source>`,
  `tag=`, `expression=` or `<Expression>` (a tag without quotes is quoted), the result type from `result=` (number or
  `analog` / `bool` / `bit` / `direct`) or from its elements, `<Range upTo=…>` / `<Range other="true">` / `<Other>` as well
  as `<Range to=…>` / `<Else>`, and `cycle="1 s"` for the tags of the expression. What cannot be written is said
  precisely by `wincc_check_file` and the export (no expression, a result type that does not fit, a range without a
  number, an expression WinCC refuses) instead of "CreateDynamicDialog returned nothing".
- Screens: the import no longer lists the "every other value" of an analog Dynamic Dialog once more as a range - an
  imported dialog exported back is the same dialog (files of earlier versions are read correctly).
- Screens: the columns of an AlarmControl follow the file - `MessageColumn` / `HitlistColumn` elements are moved (by
  name), added and removed; the fixed list `MessageBlock` (column headers `MessageBlockCaption`, `MessageBlockSelected`)
  is matched by name and needs only the blocks that change. Lists of other controls move an element of the same name
  instead of renaming another one.
- Tag dynamics take a cycle as text as well (`cycle="1 s"`).
- Screens in folders of the Graphics Designer are referred to with their folder (`Process\PanelA`,
  `Popups\FP_Cv.pdl` - Runtime shows nothing for the name alone): `wincc_check_file` warns about a screen named
  without its folder or in a wrong folder in a picture window's `PictureName`, a property value `….pdl` and the VB / C
  scripts (`BaseScreenName`, `OpenPicture`, `SetPictureName`, literals `….pdl`) and gives the right name; a screen of no
  folder of the project is an error. The workspace instructions said "by name in every folder" - corrected, with
  examples for VBS, C, properties and the start screen; faceplate types stay referred to by name.
- Outlines (`<screen>.outline.json`): the screens a screen refers to with their folder, also those its VB scripts name;
  `ReferenceProblems` lists the references that do not work. Screens saved by the Graphics Designer V8.1 Upd (record
  schema 07 00 21 03) were read without objects - they are read now.
- Workspace instructions: copy-ready XML for Dynamic Dialogs (analog, Real limits, bool, bit, Visible) and the columns
  of an AlarmControl.
