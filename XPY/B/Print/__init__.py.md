# [<](../../../README.md)/[XPY](../../_.md)/[B](../_.md)/[Print](_.md)/[\_\_init__.py](__init__.py)

## [>]
```python
#!/usr/bin/env python
# __doc__
"""---
    # [XPY.B.Print]
"""
try:
    ...
except ImportError as EX:
    print(f"\033[91m{AM} ImportError: {EX}\033[0m")

__author__ = "Sir. Doyle; Astartes of BlackCoreΔ"
__version__ = "D.__version__"
AM: str = f"{__file__[0].upper() + __file__[1:]}"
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
    "Bold"             : "\033[1m" ,
    "Dim"              : "\033[2m" ,
    "Italic"           : "\033[3m" ,
    "Underline"        : "\033[4m" ,
    "Blink"            : "\033[5m" ,
    "Reverse"          : "\033[7m" ,
    "Hidden"           : "\033[8m" ,
    "Strike"           : "\033[9m" ,
}
RESET = "\033[0m"
STYLES = {
    "Heavy":  dict(TL="┏", H="━", TR="┓", V="┃", BL="┗", BR="┛", ML="┣", MR="┫"),
    "Light":  dict(TL="┌", H="─", TR="┐", V="│", BL="└", BR="┘", ML="├", MR="┤"),
    "Double": dict(TL="╔", H="═", TR="╗", V="║", BL="╚", BR="╝", ML="╠", MR="╣"),
}


def Clear():
    import os
    os.system("cls" if os.name == "nt" else "clear")

#┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
class Box_:
    #┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
    """
        # [XPY.B.Print.Box_]

        ---
        ## [+]
        ```python
            from XPY.B.Print import Box_
        ```
        ---
        ## [>]
        ```python
            Box = Box_()
        ```
    """
    #┣━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━┫
    STYLES = {
        "Heavy":  dict(TL="┏", H="━", TR="┓", V="┃", BL="┗", BR="┛", ML="┣", MR="┫"),
        "Light":  dict(TL="┌", H="─", TR="┐", V="│", BL="└", BR="┘", ML="├", MR="┤"),
        "Double": dict(TL="╔", H="═", TR="╗", V="║", BL="╚", BR="╝", ML="╠", MR="╣"),
    }
    #┣━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━┫
    def __init__(self,
        Title: str = "",
        TitleColor: str = "White",

        Subtitle: str = "",
        SubtitleColor: str = "White",

        Type: str = "Heavy",

        Color: str = "White",

        EmptySpaceColor: str | None = None,

        Section: int = 1,

        LineWidth: int = 60,
    ):
        self.Title = Title
        self.TitleColor = TitleColor
        self.Subtitle = Subtitle
        self.SubtitleColor = SubtitleColor
        self.Type = Type
        self.Color = Color
        self.EmptySpaceColor = EmptySpaceColor
        self.Section = Section
        self.LineWidth = LineWidth
    #┣━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━┫
    @staticmethod
    def _Paint(
        text: str,
        *names
    ) -> str:
        Prefix = "".join(CODES.get(n, "") for n in names if n)
        return f"{Prefix}{text}{RESET}" if Prefix and text else text

    #┣━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━━ ━┫
    def __call__(self,
        Title = None,
        Subtitle = None,
        Section = None
    ):
        Title    = self.Title    if Title    is None else Title
        Subtitle = self.Subtitle if Subtitle is None else Subtitle
        Section  = self.Section  if Section  is None else Section


        S = STYLES.get(self.Type, self.STYLES["Heavy"])
        W = max(self.LineWidth, 6)
        inner = W - 2
        bg = self.EmptySpaceColor
        border = lambda t: self._Paint(t, self.Color)

        # ┏━━━━━━━━━━━━━━━━━━━━━┓
        top = border(S["TL"] + S["H"] * inner + S["TR"])
        # ┣━━━━━━━━━━━━━━━━━━━━━┫
        divider = border(S["ML"] + S["H"] * inner + S["MR"])
        # ┗━━━━━━━━━━━━━━━━━━━━━┛
        bottom = border(S["BL"] + S["H"] * inner + S["BR"])

        # ┃ [Title] Subtitle    ┃
        room = inner - 2
        title_txt = f"[{Title}]" if Title else ""
        title_txt = title_txt[:room]
        sep = " " if title_txt and Subtitle else ""
        sub_txt = Subtitle[: max(room - len(title_txt) - len(sep), 0)]
        pad = room - len(title_txt) - len(sep) - len(sub_txt)

        content = (
            border(S["V"])
            + self._Paint(" ", bg)
            + self._Paint(title_txt, self.TitleColor, bg)
            + self._Paint(sep, bg)
            + self._Paint(sub_txt, self.SubtitleColor, bg)
            + self._Paint(" " * pad + " ", bg)
            + border(S["V"])
        )

        # ┃                     ┃
        empty = border(S["V"]) + self._Paint(" " * inner, bg) + border(S["V"])

        has_content = bool(Title or Subtitle)
        body = [content] if has_content else [empty]

        if Section == 1:
            lines = [top, *body, bottom]
        elif Section == 2:
            lines = [top, *body]
        elif Section == 3:
            lines = [divider, *body]
        elif Section == 4:
            lines = [divider, *body, bottom]
        else:  # 0
            lines = [bottom]

        print("\n".join(lines))
    #┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
#┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛

if __name__ == "__main__":
    Box = Box_(Color="Cyan", TitleColor="YellowBright", SubtitleColor="Gray", LineWidth=100, EmptySpaceColor="GreenBackground")

    Box("XPY", "Meta Python", Section=2)            # abre
    Box("Config", "ajustes", Section=3)             # separador + sección
    Box("Fin", Section=4)                           # separador + contenido + cierre

    Box_(Type="Light", Color="Green")("Hola", "mundo")   # caja completa

```