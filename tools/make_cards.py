"""Generates the project cards in assets/ (light + dark). Edit CARDS, then run:
    python3 tools/make_cards.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(bg="#F6F8FA", line="#D0D7DE", muted="#59636E", text="#1F2328", accent="#D9531E"),
    "dark": dict(bg="#161B22", line="#30363D", muted="#8B949E", text="#E6EDF3", accent="#FF7A45"),
}

# (file key, label, title, two description lines, pills)
CARDS = [
    ("nustorbit", "FULL-STACK · PRODUCTIVITY", "NUST Orbit", ("Classes, marks and deadlines,", "synced from Qalam and the LMS."), ["Next.js", "Postgres", "Playwright"]),
    ("taraqqi", "SOFTCOM '27 · SOCIAL IMPACT", "Taraqqi-e-Niswan", ("Urdu-first jobs and wage tracking", "for home-based women workers."), ["React Native", "Supabase"]),
    ("codebasegpt", "AI · DEVELOPER TOOLS", "CodeBaseGPT", ("Explore a codebase; answers cite", "the exact file and line."), ["Next.js", "pgvector", "Tree-sitter"]),
    ("shopflow", "WEB · PLATFORM", "ShopFlow", ("A deployed marketplace with an", "AI-assisted customer inbox."), ["Django", "Next.js", "Stripe"]),
    ("sportsgala", "FRONT-END · EVENTS", "SEECS Sports Gala", ("Registrations, payment proofs", "and an organizer dashboard."), ["Next.js", "Supabase"]),
    ("library", "DESKTOP · C++", "Library System", ("Role-based library management", "with atomic file persistence."), ["C++", "Qt", "Tests"]),
]


def card(i, label, title, lines, pills, c):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="210" viewBox="0 0 480 210"><title>{escape(title)}</title>',
        f'<rect x="1" y="1" width="478" height="208" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"></rect>',
        f'<text x="28" y="42" font-family="{MONO}" font-size="11.5" letter-spacing="2" fill="{c["muted"]}"><tspan fill="{c["accent"]}">{i:02d}</tspan>  /  {escape(label)}</text>',
        f'<text x="452" y="43" text-anchor="end" font-family="{MONO}" font-size="16" fill="{c["muted"]}">↗</text>',
        f'<text x="28" y="90" font-family="{SANS}" font-size="27" font-weight="700" letter-spacing="-0.5" fill="{c["text"]}">{escape(title)}</text>',
    ]
    for n, line in enumerate(lines):
        out.append(f'<text x="28" y="{122 + 21 * n}" font-family="{SANS}" font-size="15" fill="{c["muted"]}">{escape(line)}</text>')
    x = 28.5
    for p in pills:
        w = round(len(p) * 7.2 + 22, 1)
        out.append(f'<rect x="{x}" y="166.5" width="{w}" height="24" rx="12" fill="none" stroke="{c["line"]}"></rect>'
                   f'<text x="{round(x + w / 2, 1)}" y="183" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{c["text"]}">{escape(p)}</text>')
        x = round(x + w + 8, 1)
    return "\n".join(out) + "</svg>\n"


def main():
    assets = Path(__file__).resolve().parent.parent / "assets"
    for i, (key, label, title, lines, pills) in enumerate(CARDS, 1):
        for theme, colors in THEMES.items():
            (assets / f"project-{key}-{theme}.svg").write_text(card(i, label, title, lines, pills, colors), encoding="utf-8")
            print("wrote", f"project-{key}-{theme}.svg")


if __name__ == "__main__":
    main()
