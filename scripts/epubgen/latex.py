"""Tiny LaTeX-math -> XHTML converter for the subset used in the book.

Kobo/e-ink firmware has no usable MathML or MathJax, so formulas are converted to
styled Unicode text with ``<sub>``/``<sup>``, stacked fractions and over-bars.
Unknown commands are dropped (their braces content is kept) rather than raising.
"""

from __future__ import annotations

from html import escape

SYMBOLS = {
    "times": "×", "div": "÷", "cdot": "·", "pm": "±", "mp": "∓", "ge": "≥", "geq": "≥",
    "le": "≤", "leq": "≤", "ne": "≠", "neq": "≠", "approx": "≈", "sim": "∼", "ll": "≪",
    "gg": "≫", "to": "→", "rightarrow": "→", "leftarrow": "←", "implies": "⟹",
    "Rightarrow": "⇒", "leftrightarrow": "↔", "infty": "∞", "sum": "∑", "prod": "∏",
    "in": "∈", "circ": "∘", "ell": "ℓ", "dots": "…", "ldots": "…", "cdots": "⋯",
    "sigma": "σ", "mu": "μ", "alpha": "α", "beta": "β", "delta": "δ", "Delta": "Δ",
    "lambda": "λ", "theta": "θ", "pi": "π", "rho": "ρ", "epsilon": "ε", "phi": "φ",
    "lfloor": "⌊", "rfloor": "⌋", "lceil": "⌈", "rceil": "⌉", "sqrt": "√",
    "%": "%", "$": "$", "&": "&", "#": "#", "_": "_", "{": "{", "}": "}",
    "qquad": "\u2003\u2003", "quad": "\u2003", ",": "\u2009", ";": "\u2005", ":": "\u2005",
    "!": "", " ": " ", "|": "‖", "max": "max", "min": "min", "log": "log", "ln": "ln",
    "lim": "lim", "exp": "exp",
}
FUNCS = {"max", "min", "log", "ln", "lim", "exp"}
DROP = {"left", "right", "Big", "big", "Bigg", "bigg", "displaystyle", "limits", "nolimits"}
STYLE_TAGS = {
    "mathbf": ("<b>", "</b>"), "boldsymbol": ("<b>", "</b>"), "textbf": ("<b>", "</b>"),
    "mathrm": ("", ""), "mathit": ("<i>", "</i>"), "textit": ("<i>", "</i>"),
}


class _Parser:
    def __init__(self, src: str) -> None:
        self.s = src
        self.i = 0

    def eof(self) -> bool:
        return self.i >= len(self.s)

    def group(self) -> str:
        """Parse one argument: a {...} group or a single token."""
        while not self.eof() and self.s[self.i] == " ":
            self.i += 1
        if self.eof():
            return ""
        if self.s[self.i] == "{":
            self.i += 1
            depth, start = 1, self.i
            while not self.eof() and depth:
                ch = self.s[self.i]
                if ch == "\\":
                    self.i += 1
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                self.i += 1
            return self.s[start : self.i - 1]
        if self.s[self.i] == "\\":
            j = self.i + 1
            while j < len(self.s) and self.s[j].isalpha():
                j += 1
            if j == self.i + 1:
                j += 1
            tok = self.s[self.i : j]
            self.i = j
            return tok
        tok = self.s[self.i]
        self.i += 1
        return tok

    def run(self, italic: bool = True) -> str:
        out: list[str] = []
        while not self.eof():
            ch = self.s[self.i]
            if ch == "\\":
                self.i += 1
                j = self.i
                while j < len(self.s) and self.s[j].isalpha():
                    j += 1
                name = self.s[self.i : j] if j > self.i else self.s[self.i : self.i + 1]
                self.i = j if j > self.i else self.i + 1
                out.append(self._command(name))
            elif ch == "{":
                out.append(convert_fragment(self.group(), italic))
            elif ch in "^_":
                self.i += 1
                tag = "sup" if ch == "^" else "sub"
                out.append(f"<{tag}>{convert_fragment(self.group(), False)}</{tag}>")
            elif ch == "~":
                self.i += 1
                out.append("\u00a0")
            elif ch.isalpha():
                j = self.i
                while j < len(self.s) and self.s[j].isalpha():
                    j += 1
                word = self.s[self.i : j]
                self.i = j
                out.append(f"<i>{escape(word)}</i>" if italic and len(word) == 1 else escape(word))
            elif ch == "-":
                self.i += 1
                out.append("−")
            else:
                self.i += 1
                out.append(escape(ch))
        return "".join(out)

    def _command(self, name: str) -> str:
        if name == "frac" or name == "dfrac":
            num, den = self.group(), self.group()
            return (
                '<span class="frac"><span class="num">'
                f"{convert_fragment(num)}</span><span class=\"den\">{convert_fragment(den)}</span></span>"
            )
        if name == "text" or name == "mathrm" or name == "operatorname":
            return escape(_plain(self.group()))
        if name in STYLE_TAGS:
            a, b = STYLE_TAGS[name]
            return f"{a}{convert_fragment(self.group(), name == 'mathit')}{b}"
        if name == "overline" or name == "bar":
            return f'<span class="over">{convert_fragment(self.group())}</span>'
        if name == "sqrt":
            return f"√<span class=\"over\">{convert_fragment(self.group())}</span>"
        if name in DROP:
            # \left( / \Big[ : keep the delimiter that follows.
            return ""
        if name in SYMBOLS:
            return escape(SYMBOLS[name])
        return ""


def _plain(src: str) -> str:
    """Flatten a \\text{...} body (may contain escapes like \\$ and \\%)."""
    out, i = [], 0
    while i < len(src):
        ch = src[i]
        if ch == "\\" and i + 1 < len(src):
            nxt = src[i + 1]
            out.append(SYMBOLS.get(nxt, nxt) if not nxt.isalpha() else "")
            i += 2
        elif ch in "{}":
            i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def convert_fragment(src: str, italic: bool = True) -> str:
    return _Parser(src).run(italic)


def latex_to_html(src: str, display: bool = False) -> str:
    """Convert a LaTeX math string into an inline XHTML fragment."""
    body = convert_fragment(src.strip())
    cls = "math display" if display else "math"
    return f'<span class="{cls}">{body}</span>'
