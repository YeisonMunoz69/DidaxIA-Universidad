"""Genera cuatro SVG desde la raíz con «python docs/figuras/generar.py».

Requiere fontTools y TeX Gyre Pagella. Con TeX Live se usa kpsewhich.
También se puede indicar el directorio de los OTF con --fuentes RUTA.
Los trazados conservan la tipografía del documento en el navegador.
"""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
from shutil import which
from subprocess import check_output

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent
PALETTE = (("#E7EAF0", "#2B467B"), ("#FFEED3", "#805619"), ("#E7F2DF", "#1B5C28"))
BLUE = PALETTE[0][1]
NEUTRAL = "#4F5B6E"

# Síntesis del turno en adaptadores/entrantes/http/composicion.py y
# dominio/orquestador.py. El retorno requiere otro mensaje del estudiante.
CONTENT = {
    "es": (
        "Cómo se prepara una respuesta",
        ("El siguiente mensaje retoma", "el ejercicio pendiente"),
        [
            ("La pregunta", "Svelte + FastAPI", "El tutor identifica el ejercicio", "en curso y el paso que", "propone el estudiante."),
            ("La ayuda", "Python + pgvector", "Si hace falta, busca un pasaje.", "Revisa el intento y elige", "cómo orientar al estudiante."),
            ("La respuesta", "SymPy + Python", "Comprueba las operaciones", "que admite y registra si el", "ejercicio sigue abierto."),
        ],
    ),
    "en": (
        "How the tutor prepares a reply",
        ("The next message picks up", "the unfinished exercise"),
        [
            ("Question", "Svelte + FastAPI", "The tutor identifies the", "current exercise and the", "step the student proposes."),
            ("Guidance", "Python + pgvector", "It looks up a passage if", "needed, checks the attempt", "and chooses how to help."),
            ("Reply", "SymPy + Python", "It checks the operations it", "supports and records whether", "the exercise is still open."),
        ],
    ),
}


def pagella(style, directory):
    name = f"texgyrepagella-{style}.otf"
    if directory:
        path = directory / name
    elif which("kpsewhich"):
        path = Path(check_output(["kpsewhich", name], text=True).strip())
    else:
        raise SystemExit("Indique la ubicación de TeX Gyre Pagella con --fuentes RUTA.")
    font = TTFont(path)
    if font["name"].getDebugName(6) != f"TeXGyrePagella-{style.title()}":
        raise ValueError(f"Se esperaba TeX Gyre Pagella en {path}")
    return font


class Lettering:
    """Reutiliza cada contorno una vez por variante y carácter en el SVG."""

    def __init__(self, fonts):
        self.fonts = fonts
        self.defs = {}

    def line(self, x, y, text, style, size, ink, max_width):
        font = self.fonts[style]
        cmap, glyphs = font.getBestCmap(), font.getGlyphSet()
        scale = size / font["head"].unitsPerEm
        run, advance = [], 0
        for char in text:
            name = cmap[ord(char)]
            if char != " ":
                key = f"{style[0]}{ord(char)}"
                if key not in self.defs:
                    pen = SVGPathPen(glyphs)
                    glyphs[name].draw(pen)
                    self.defs[key] = f'<path id="{key}" d="{pen.getCommands()}"/>'
                run.append(f'<use xlink:href="#{key}" x="{advance}"/>')
            advance += font["hmtx"][name][0]
        width = advance * scale
        if width > max_width:
            raise ValueError(f"{text} ({width:.1f} > {max_width})")
        transform = f"translate({x - width / 2:.3f} {y}) scale({scale} {-scale})"
        return (f'<g aria-label="{escape(text)}" fill="{ink}" transform="{transform}">'
                + "".join(run) + "</g>")


def arrow(path, x, y, angle, loop=False):
    ink = BLUE if loop else NEUTRAL
    style = 'stroke-width="1.9" stroke-dasharray="7 5"' if loop else 'stroke-width="1.4"'
    return (f'<path d="{path}" stroke="{ink}" fill="none" {style}/>\n'
            f'<path d="M0 0L-9 -3.6V3.6Z" transform="translate({x} {y}) rotate({angle})" fill="{ink}"/>')


def diagram(lang, mobile, fonts):
    title, loop, nodes = CONTENT[lang]
    w, h = (392, 770) if mobile else (1088, 282)
    lettering = Lettering(fonts)
    line = lettering.line
    parts = [f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>']
    for i, (head, tech, *body) in enumerate(nodes):
        tint, ink = PALETTE[i]
        x, y = (18, 18 + 238 * i) if mobile else (19 + 366 * i, 20)
        parts += [
            f'<g transform="translate({x} {y})">',
            f'<rect width="318" height="49" fill="{tint}"/>',
            f'<rect width="318" height="194" fill="none" stroke="{ink}" stroke-width="1.2"/>',
            f'<path d="M0 49H318" stroke="{ink}" stroke-width="1"/>',
            line(159, 33, f"{i + 1}. {head}", "bold", 24, ink, 290),
            *[line(159, 81 + j * 26, text, "regular", 20, "#000000", 290)
              for j, text in enumerate(body)],
            line(159, 171, tech, "italic", 18, ink, 290),
            "</g>",
        ]
        if i < 2:
            if mobile:
                parts.append(arrow(f"M177 {y+194}v36", 177, y+237, 90))
            else:
                parts.append(arrow(f"M{x+318} 117h40", x+365, 117, 0))
    if mobile:
        parts += [
            arrow("M37 688V729H365V115H345", 337, 115, 180, loop=True),
            '<rect x="72" y="704" width="258" height="51" fill="#FFFFFF"/>',
            line(201, 723, loop[0], "bold", 17, BLUE, 249),
            line(201, 745, loop[1], "bold", 17, BLUE, 249),
        ]
    else:
        parts += [
            arrow("M910 214V248H178V223", 178, 215, -90, loop=True),
            '<rect x="308" y="232" width="472" height="32" fill="#FFFFFF"/>',
            line(544, 254, " ".join(loop), "bold", 18, BLUE, 458),
        ]
    description = " ".join(f"{head}. {' '.join(body)} {tech}." for head, tech, *body in nodes)
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"',
        f' viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="title desc" xml:lang="{lang}">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(description)} {escape(" ".join(loop))}.</desc>',
        "<defs>", *lettering.defs.values(), "</defs>", *parts, "</svg>", "",
    ])


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fuentes", type=Path, help="Directorio con los OTF de TeX Gyre Pagella")
    args = parser.parse_args()
    fonts = {style: pagella(style, args.fuentes) for style in ("regular", "italic", "bold")}
    for language in CONTENT:
        for small in (False, True):
            target = OUT / f"turno.{language}{'.movil' if small else ''}.svg"
            target.write_bytes(diagram(language, small, fonts).encode("utf-8"))
