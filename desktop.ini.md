# [<](README.md)/[desktop.ini](desktop.ini)

The `desktop.ini` file is a hidden configuration file that [Windows](https://www.microsoft.com/en-en/windows/) reads to customize how a folder looks and behaves in [File Explorer](https://support.microsoft.com/en-us/windows/experience/fileexplorer/file-explorer-in-windows) (icon, tooltip, localized name, view mode...)

## +

- The file must be placed **inside** the folder it customizes.
- The file needs the `Hidden` and `System` attributes.
- The folder needs the `System` (or `Read-only`) attribute, otherwise Explorer ignores the file.

```bat
    attrib +s +h desktop.ini
    attrib +s "Folder"
```
- If special characters are used, save the file as **UTF-16 LE with BOM** (or ANSI).
- Explorer caches icons and views. If changes don't show up, refresh (`F5`) or restart `explorer.exe`.

## >
```ini
[.ShellClassInfo]
IconResource=A:\X\MATRIX\D\desktop_ini\IconResource\X.ico,0
```
>`[.ShellCalssInfo]`: Appearance and basic behavior of the folder
>>`IconResource`: Icon of the folder: `path,index`. Accepts `.ico`, `.dll` or `.exe`; `index` selects the icon inside the file (`0` = first). Supports environment variables (`%SystemRoot%\system32\shell32.dll,4`)
>>
>>`InfoTip`: Text shown as a tooltip when hovering the folder
>>
>>`LocalizedResourceName`: Display name of the folder, loaded from a resource (`@file,-id`)
>>> `IconFile` + `IconIndex` is the legacy equivalent of `IconResource`.

```ini
[ViewState]
Mode=
Vid=
FolderType=Generic
```
>`[ViewState]`: How the folder contents are displayed
>>`Mode`: Legacy view mode. Usually left empty
>>
>>`Vid`: G.U.I.D identifying the view (icons, list, details...)
>>
>>`FolderType`: Folder template that defines the default view and columns
>>>`=Generic`: general-purpose folder (default)
>>>
>>>`=System`:
>>>
>>>`=Documents`: optimized for documents
>>>
>>>`=Pictures`: optimized for images
>>>
>>>`=Music`: optimized for audio
>>>
>>>`=Videos`: optimized for video