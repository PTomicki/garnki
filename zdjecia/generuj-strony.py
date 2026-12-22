"""Generator sekcji galerii dla stron .dc.html.

Skanuje podfoldery `zdjecia/` i wstawia aktualną listę zdjęć do plików HTML
między znacznikami `<!-- auto:<nazwa> start -->` i `<!-- auto:<nazwa> end -->`.

Uruchom:  python generuj-strony.py

Wspierane sekcje (nazwa => plik HTML : obsługiwany układ):
  galeria        -> projekt/galeria.dc.html         (siatka miniatur z lightbox)
  pracownia      -> projekt/o-mnie.dc.html          (karuzela slajdów 4:5)
  wybrane        -> projekt/strona-glowna.dc.html   (karuzela slajdów 1:1)
  wystawa-1..3   -> projekt/o-mnie.dc.html          (galeria 3 miniatur)

Dodawanie nowych zdjęć: wrzuć plik .jpg / .jpeg / .png / .webp do odpowiedniego
folderu i uruchom skrypt. Tytuł slajdu/miniatury jest generowany z nazwy pliku
(kebab-case -> z dużej litery; „_" i „-" zamieniane na spację).
"""
from __future__ import annotations
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent              # .../zdjecia
PROJECT = ROOT.parent / "projekt"
EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def title_from_filename(stem: str) -> str:
    """'misa-zatoka' -> 'Misa zatoka'."""
    s = stem.replace("_", " ").replace("-", " ").strip()
    return s[:1].upper() + s[1:] if s else stem


def list_photos(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    files = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in EXTS]
    files.sort(key=lambda p: p.name.lower())
    return files


def src_for(folder_rel: str, filename: str) -> str:
    """Buduje ścieżkę src od strony /projekt/ do pliku w /zdjecia/..."""
    parts = [quote(part) for part in (folder_rel.split("/") + [filename]) if part]
    return "../zdjecia/" + "/".join(parts)


# ----- Generatory HTML poszczególnych układów -----

def gen_pracownia(files: list[Path]) -> str:
    lines = []
    for f in files:
        src = src_for("pracownia", f.name)
        title = title_from_filename(f.stem)
        lines.append(
            f'<figure class="slide" data-slide="1" style="flex: 0 0 38%; margin: 0; scroll-snap-align: center">'
            f'<div class="frame" style="border-radius: 3px; background: #EDE4D9">'
            f'<img src="{src}" alt="{title}" style="display: block; width: 100%; aspect-ratio: 4 / 5; box-sizing: border-box; object-fit: cover; object-position: 50% 50%">'
            f'</div>'
            f'<figcaption style="margin-top: 16px; font-size: 15px; line-height: 22px; color: #6B5E56">{title}</figcaption>'
            f'</figure>'
        )
    return "\n".join(lines)


def gen_wybrane(files: list[Path]) -> str:
    lines = []
    n = len(files)
    for i, f in enumerate(files):
        src = src_for("wybrane zdjęcia", f.name)
        title = title_from_filename(f.stem)
        lines.append(
            f'<figure class="slide work" data-slide="1" aria-label="Praca {i+1} z {n}" style="flex: 0 0 30%; margin: 0; scroll-snap-align: center">'
            f'<div class="frame top" style="border-radius: 3px; background: #f3ece2">'
            f'<img src="{src}" alt="{title}" style="display: block; width: 100%; aspect-ratio: 1 / 1; object-fit: cover">'
            f'</div>'
            f'<figcaption style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; margin-top: 20px; padding-top: 14px; border-top: 1px solid #e4d9cb">'
            f'<span><span style="display: block; font-family: Newsreader, Georgia, serif; font-size: 21px; line-height: 28px; color: #3b2b22">{title}</span></span>'
            f'</figcaption>'
            f'</figure>'
        )
    return "\n".join(lines)


def gen_galeria(files: list[Path]) -> str:
    lines = []
    for f in files:
        src = src_for("", f.name)
        title = title_from_filename(f.stem)
        lines.append(
            f'<figure style="margin: 0">'
            f'<button type="button" class="ph" aria-label="Powiększ zdjęcie: {title}">'
            f'<div class="frame" style="border-radius: 3px; background: #EDE4D9">'
            f'<img src="{src}" alt="{title}" style="display: block; width: 100%; aspect-ratio: 4 / 5; box-sizing: border-box; object-fit: cover; object-position: 50% 50%">'
            f'</div>'
            f'</button>'
            f'<figcaption style="margin-top: 20px">'
            f'<span style="display: block; font-family: Newsreader, Georgia, serif; font-size: 21px; line-height: 28px; color: #493C35">{title}</span>'
            f'</figcaption>'
            f'</figure>'
        )
    return "\n".join(lines)


def gen_wystawa(files: list[Path], folder_rel: str) -> str:
    lines = []
    for f in files:
        src = src_for(folder_rel, f.name)
        title = title_from_filename(f.stem)
        lines.append(
            f'<img src="{src}" alt="{title}" style="display: block; width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 3px">'
        )
    return "\n".join(lines)


# ----- Podmiana zawartości między znacznikami -----

MARKER_RE_TMPL = (
    r"(<!--\s*auto:{name}\s+start\s*-->)"
    r"(.*?)"
    r"(<!--\s*auto:{name}\s+end\s*-->)"
)


def replace_auto(html: str, name: str, new_body: str) -> tuple[str, bool]:
    pat = re.compile(MARKER_RE_TMPL.format(name=re.escape(name)), re.DOTALL)
    found = [False]

    def _sub(m):
        found[0] = True
        return m.group(1) + "\n" + new_body + "\n" + m.group(3)

    out = pat.sub(_sub, html)
    return out, found[0]


def update_file(path: Path, sections: dict[str, str]) -> None:
    text = path.read_text(encoding="utf-8")
    changed = False
    missing = []
    for name, body in sections.items():
        text, ok = replace_auto(text, name, body)
        if ok:
            changed = True
        else:
            missing.append(name)
    if missing:
        print(f"UWAGA [{path.name}] brak znaczników: {', '.join(missing)}")
    if changed:
        path.write_text(text, encoding="utf-8")
        print(f"zaktualizowano: {path.name}")
    else:
        print(f"bez zmian: {path.name}")


def main() -> int:
    # Zbiór zdjęć wg folderów
    pracownia = list_photos(ROOT / "pracownia")
    wybrane = list_photos(ROOT / "wybrane zdjęcia")
    galeria = list_photos(ROOT)                 # wszystkie zdjęcia w głównym folderze
    wystawy = {
        name: list_photos(ROOT / "wystawy" / name)
        for name in sorted((ROOT / "wystawy").iterdir(), key=lambda p: p.name.lower())
        if (ROOT / "wystawy").is_dir() and (ROOT / "wystawy" / name.name).is_dir()
    } if (ROOT / "wystawy").is_dir() else {}
    # Prostszy wariant: same nazwy folderów
    wystawy = {}
    wyst_root = ROOT / "wystawy"
    if wyst_root.is_dir():
        for sub in sorted(wyst_root.iterdir(), key=lambda p: p.name.lower()):
            if sub.is_dir():
                wystawy[sub.name] = list_photos(sub)

    print(f"skanowanie: {ROOT}")
    print(f"  pracownia: {len(pracownia)} zdjęć")
    print(f"  wybrane zdjęcia: {len(wybrane)} zdjęć")
    print(f"  galeria (root): {len(galeria)} zdjęć")
    for name, files in wystawy.items():
        print(f"  wystawy/{name}: {len(files)} zdjęć")

    # projekt/o-mnie.dc.html
    om_sections = {"pracownia": gen_pracownia(pracownia)}
    for name, files in wystawy.items():
        om_sections[name] = gen_wystawa(files, f"wystawy/{name}")
    update_file(PROJECT / "o-mnie.dc.html", om_sections)

    # projekt/strona-glowna.dc.html
    update_file(PROJECT / "strona-glowna.dc.html", {"wybrane": gen_wybrane(wybrane)})

    # projekt/galeria.dc.html
    update_file(PROJECT / "galeria.dc.html", {"galeria": gen_galeria(galeria)})

    return 0


if __name__ == "__main__":
    sys.exit(main())
