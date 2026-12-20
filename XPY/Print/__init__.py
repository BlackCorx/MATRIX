#!/usr/bin/env python
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [M]                                             ┃
# __doc__
"""
    # [XPY/Print/__init__.py]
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
    import builtins
except ImportError as EX:
    print(f"\033[91m[{AM}] ImportError: {EX}\033[0m")
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
__author__  = XPY__author__
__version__ = XPY__version__
#endregion [M]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [D]                                             ┃
Print = builtins.print
CODES = {
    "Black"            : "\033[30m",
    "Red"              : "\033[31m",
    "Green"            : "\033[32m",
    "Yellow"           : "\033[33m",
    "Blue"             : "\033[34m",
    "Magenta"          : "\033[35m",
    "Cyan"             : "\033[36m",
    "White"            : "\033[37m",
    "Gray"             : "\033[90m",
    "Grey"             : "\033[90m",
    "RedBright"        : "\033[91m",
    "GreenBright"      : "\033[92m",
    "YellowBright"     : "\033[93m",
    "BlueBright"       : "\033[94m",
    "MagentaBright"    : "\033[95m",
    "CyanBright"       : "\033[96m",
    "WhiteBright"      : "\033[97m",
    "BlackBackground"  : "\033[40m",
    "RedBackground"    : "\033[41m",
    "GreenBackground"  : "\033[42m",
    "YellowBackground" : "\033[43m",
    "BlueBackground"   : "\033[44m",
    "MagentaBackground": "\033[45m",
    "CyanBackground"   : "\033[46m",
    "WhiteBackground"  : "\033[47m",
    "Bold"             : "\033[1m",
    "Dim"              : "\033[2m",
    "Italic"           : "\033[3m",
    "Underline"        : "\033[4m",
    "Blink"            : "\033[5m",
    "Reverse"          : "\033[7m",
    "Hidden"           : "\033[8m",
    "Strike"           : "\033[9m",
}
RESET = "\033[0m"
#endregion [D]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [B]                                             ┃
class Print_:
    def __init__(self,
        Color: str = "White"
    ):
        self.Color = Color

    def __call__(self,
        I
    ):
        try:
            ...
        except:
            print(I)
#endregion [B]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [F]                                             ┃
#endregion [F]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [X]                                             ┃
def X(I):
    """
        # [Print.X()]
    """

    print(I)
#endregion [X]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛