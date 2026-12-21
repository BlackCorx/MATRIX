#!/usr/bin/env python
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [M]                                             ┃
# __doc__
"""
    # [XPY/V/tkinter/__init__.py]
"""
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
# __annotations__
AM: str = f"{__file__[0].upper() + __file__[1:]}"
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
# import
try:
    from __XPY__ import (
        XPY__author__,
        XPY__version__
    )
    from typing import IO, Iterable, Optional
    
    import tkinter as _tkinter
    from tkinter import Misc, Variable, filedialog as _filedialog
except ImportError as EX:
    print(f"\033[91m[{AM}] ImportError: {EX}\033[0m")
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
__author__  = XPY__author__
__version__ = XPY__version__
#endregion [M]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [X]                                             ┃
def AskOpenDirectory(
    *X,
    InitialDirectory,
    MustExist,
    Parent,
    Title

):
    """
        # [AskOpenDirectory()]
        ## Ask for a directory, and return the file name
    """
    return _filedialog.askdirectory(
        initialdir = InitialDirectory,
        mustexist  = MustExist,
        parent     = Parent,
        title      = Title
    )
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
def AskOpenFileName(
    DefaultExtension,
    FileTypes,
    InitialDirectory,
    InitialFile,
    Parent,
    Title,
    TypeVariable
):
    """
        # [AskOpenFileName()]
        ## Ask for a filename to open
    """
    return _filedialog.askopenfilename(
        defaultextension = DefaultExtension,
        filetypes        = FileTypes,
        initialdir       = InitialDirectory,
        initialfile      = InitialFile,
        parent           = Parent,
        title            = Title,
        typevariable     = TypeVariable
    )
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
def AskOpenFileNames(
    DefaultExtension,
    FileTypes,
    InitialDirectory,
    InitialFile,
    Parent,
    Title,
    TypeVariable
):
    """
        # [AskOpenFileNames()]
        ## Ask for multiple filenames to open. Returns a list of filenames or empty list if cancel button selected
    """
    return _filedialog.askopenfilenames(
        defaultextension = DefaultExtension,
        filetypes        = FileTypes,
        initialdir       = InitialDirectory,
        initialfile      = InitialFile,
        parent           = Parent,
        title            = Title,
        typevariable     = TypeVariable
    )
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
def AskSaveAsFile(
    Mode,
    ConfirmOverWrite,
    DefaultExtension,
    FileTypes,
    InitialDir,
    InitialFile,
    Parent,
    Title
):
    """
        # [AskSaveAsFile()]
        ## Ask for a filename to save as, and returned the opened file
    """
    return _filedialog.asksaveasfile(
        mode             = Mode,
        confirmoverwrite = ConfirmOverWrite,
        defaultextension = DefaultExtension,
        filetypes        = FileTypes,
        initialdir       = InitialDir,
        initialfile      = InitialFile,
        parent           = Parent,
        title            = Title
    )
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
def AskOpenFile(
    FileTypes       : Iterable[tuple[str, str]] = (("All files", "*.*"),),
    InitialDirectory: Optional[str]             = None,
    InitialFile     : Optional[str]             = None,
    Parent          : Optional[Misc]            = None,
    TypeVariable    : Optional[Variable]        = None,
    Mode            : str                       = "r",
    DefaultExtension: Optional[str]             = None,
    Title           : Optional[str]             = None,
) -> Optional[IO]:
    """
        # [AskOpenFile()]
        ## Ask for a filename to open, and returned the opened file

        ---
        ## [I]
        - `FileTypes`: <description, pattern> pairs
            - Example: (("Python", "*.py"),)
        - `InitialDirectory`: The initial folder for the dialog box
        - `InitialFile`: The preselected filename
        - `Parent`: The parent window for the dialog
        - `TypeVariable`: A Tk variable that receives the selected filter
        - `Mode`: The opening mode ("r", "rb", ...)
        - `DefaultExtension`: The extension to add if none is specified
        - `Title`: Window title

        ---
        ## [O]
        - Displays the "Open" dialog box and returns the opened file

        ---
        ## [->]
        - `None` if user cancels

        ---
        ## [+]
        ```python
            import IO
            import Iterable
            import Optional
        ```

        ---
        ## [!]
        - Returns `None` if the user cancels.
        - The caller is responsible for closing the file.
    """
    return _filedialog.askopenfile(
        mode                = Mode,
        defaultextension    = DefaultExtension,
        filetypes           = FileTypes,
        initialdir          = InitialDirectory,
        initialfile         = InitialFile,
        parent              = Parent,
        title               = Title,
        typevariable        = TypeVariable,
    )
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
if __name__ == "__main__":
    try:
        R=AskOpenFile()
        print(R)
    except Exception as EX:
        print(f"\033[91m{AM} {EX}\033[0m")
#endregion [X]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛