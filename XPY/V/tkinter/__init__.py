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
    import tkinter as _tkinter
    from tkinter import filedialog as _filedialog
except ImportError as EX:
    print(f"\033[91m[{AM}] ImportError: {EX}\033[0m")
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
__author__  = XPY__author__
__version__ = XPY__version__
#endregion [M]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [X]                                             ┃
def AskOpenFile():
    O = _filedialog.askopenfile()
    return O
#endregion [X]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛