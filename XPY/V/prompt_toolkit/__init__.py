#!/usr/bin/env python
#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
#region    [M]                                             ┃
# __doc__
"""
    # [XPY/V/prompt_toolkit/__init__.py]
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
    ...
except ImportError as EX:
    print(f"\033[91m[{AM}] ImportError: {EX}\033[0m")
#┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫
__author__  = XPY__author__
__version__ = XPY__version__
#endregion [M]                                             ┃
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛