# [<](../../README.md)/[XPY](../_.md)/[Print](_.md)/[\_\_init__.py](__init__.py)

## >
### V0
```python
class Print_:
    """
        # [XPY.Print.Print_]
        Enable/Disable `print()`
    """
    def __init__(self,
        X: bool = True
    ):
        self.X = X


    def ON(self):
        self.X = True

    def OFF(self):
        self.X = False

    def NOT(self):
        self.X = not self.X

    def Return(self):
        return self.X

    def Silence(self):
        return _D(self, False)

    def Active(self):
        return _D(self, True)

    def PatchBuiltins(self):
        builtins.print = self

    def UnpatchBuiltins(self):
        builtins.print = print

    def __call__(self, *X, **Z):
        if self.X:
            print(*X, **Z)


class _D:
    def __init__(self,
        Object,
        Status
    ):
        self.Object, self.Status = Object, Status

    def __enter__(self):
        self.Previous = self.Object.X
        self.Object.X = self.Status

    def __exit__(self, *X):
        self.Object.X = self.Previous

Print = Print_(True)

class Box_:
    """
        # [XPY.Print.Box_]
        Print colored boxes in the console

        ## [!]
        - Use `Print()`
            - Responds to Print.OFF() and Print.Silence() commands
    """
    STYLES = {
        "Heavy":  dict(TL="┏", H="━", TR="┓", V="┃", BL="┗", BR="┛", ML="┣", MR="┫"),
        "Light":  dict(TL="┌", H="─", TR="┐", V="│", BL="└", BR="┘", ML="├", MR="┤"),
        "Double": dict(TL="╔", H="═", TR="╗", V="║", BL="╚", BR="╝", ML="╠", MR="╣"),
    }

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

    @staticmethod
    def _Paint(
        I: str,
        *X
    ) -> str:
        Prefix = "".join(CODES.get(N, "") for N in X if N)
        return f"{Prefix}{I}{RESET}" if Prefix and I else I

    def __call__(self,
        Title = None,
        Subtitle = None,
        Section = None
    ):
        Title    = self.Title    if Title    is None else Title
        Subtitle = self.Subtitle if Subtitle is None else Subtitle
        Section  = self.Section  if Section  is None else Section

        S = self.STYLES.get(self.Type, self.STYLES["Heavy"])
        W = max(self.LineWidth, 6)
        Inner = W - 2
        BG = self.EmptySpaceColor
        Border = lambda t: self._Paint(t, self.Color)

        # ┏━━━━━━━━━━━━━━━━━━━━━┓
        Top = Border(S["TL"] + S["H"] * Inner + S["TR"])
        # ┣━━━━━━━━━━━━━━━━━━━━━┫
        Divider = Border(S["ML"] + S["H"] * Inner + S["MR"])
        # ┗━━━━━━━━━━━━━━━━━━━━━┛
        Bottom = Border(S["BL"] + S["H"] * Inner + S["BR"])
        # ┃ [Title] Subtitle    ┃
        Room = Inner - 2
        TitleText = f"[{Title}]" if Title else ""
        TitleText = TitleText[:Room]
        Separator = " " if TitleText and Subtitle else ""
        SubtitleText = Subtitle[: max(Room - len(TitleText) - len(Separator), 0)]
        Padding = Room - len(TitleText) - len(Separator) - len(SubtitleText)

        Content = (
            Border(S["V"])
            + self._Paint(" ", BG)
            + self._Paint(TitleText, self.TitleColor, BG)
            + self._Paint(Separator, BG)
            + self._Paint(SubtitleText, self.SubtitleColor, BG)
            + self._Paint(" " * Padding + " ", BG)
            + Border(S["V"])
        )
        # ┃                     ┃
        Empty = Border(S["V"]) + self._Paint(" " * Inner, BG) + Border(S["V"])
        HasContent = bool(Title or Subtitle)
        Body = [Content] if HasContent else [Empty]

        if Section == 1:
            Lines = [Top, *Body, Bottom]
        elif Section == 2:
            Lines = [Top, *Body]
        elif Section == 3:
            Lines = [Divider, *Body]
        elif Section == 4:
            Lines = [Divider, *Body, Bottom]
        else:  # 0
            Lines = [Bottom]

        Print("\n".join(Lines))
def Clear():
    import os
    os.system("cls" if os.name == "nt" else "clear")
def X(I):
    Print(I)
```