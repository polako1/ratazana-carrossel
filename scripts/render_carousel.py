#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BRAND_CONFIG = ROOT / "brand" / "brand-config.json"
EDGE_BINARIES = [
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]
EDGE_PROFILE_DIR = ROOT / ".edge-render-profile"


def load_config() -> dict:
    return json.loads(BRAND_CONFIG.read_text(encoding="utf-8"))


def find_edge() -> Path:
    for path in EDGE_BINARIES:
        if path.exists():
            return path
    raise FileNotFoundError("Microsoft Edge não encontrado.")


def parse_slides(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    block = re.search(r"## Slides\s+(.*)$", text, re.S)
    if not block:
        return []
    chunks = re.split(r"\n(?=### Slide )", block.group(1).strip())
    slides = []
    for chunk in chunks:
        if not chunk.startswith("### Slide "):
            continue
        lines = chunk.splitlines()
        title = re.sub(r"^###\s+", "", lines[0]).strip()
        body = [line.strip() for line in lines[1:] if line.strip()]
        slides.append({"title": title, "paragraphs": body})
    return slides


def slug_dir(slug: str) -> Path:
    return ROOT / "carousels" / slug


def accent_text(text: str) -> str:
    terms = [
        "ansioso",
        "ansiedade",
        "rotina",
        "clareza",
        "estrutura",
        "próximo treino",
        "proximo treino",
    ]
    safe = html.escape(text)
    hits = 0
    for term in sorted(terms, key=len, reverse=True):
        if hits >= 2:
            break
        pattern = re.compile(rf"(?<![\w>])({re.escape(term)})(?![\w<])", re.I)

        def repl(match: re.Match[str]) -> str:
            nonlocal hits
            if hits >= 2:
                return match.group(0)
            hits += 1
            return f"<span class='accent'>{match.group(1)}</span>"

        safe = pattern.sub(repl, safe)
    return safe


def read_image(slug: str, index: int) -> str | None:
    assets = slug_dir(slug) / "assets"
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        candidate = assets / f"slide-{index:02d}{ext}"
        if candidate.exists():
            return candidate.resolve().as_uri()
    return None


def footer(config: dict, index: int, total: int) -> str:
    avatar_rel = config.get("avatar_path", "")
    avatar = (ROOT / avatar_rel).resolve().as_uri() if avatar_rel and (ROOT / avatar_rel).exists() else ""
    dots = "".join(
        f"<span class='dot{' active' if i == index else ''}'></span>"
        for i in range(1, total + 1)
    )
    avatar_style = f" style=\"background-image:url('{avatar}');\"" if avatar else ""
    return f"""
    <div class="footer">
      <div class="dots">{dots}</div>
      <div class="signature">
        <div class="avatar"{avatar_style}></div>
        <div class="sig-meta">
          <span class="sig-brand">{html.escape(config['brand_name'])}</span>
          <span class="sig-handle">{html.escape(config['handle'])}</span>
        </div>
      </div>
    </div>
    """


def render_slide(config: dict, slug: str, slide: dict, index: int, total: int) -> str:
    image_slots = set(config.get("image_slots", [1, 2, 4, 6]))
    image_uri = read_image(slug, index)
    accent = config["accent"]
    paper = config["paper"]
    ink = config["ink"]
    ink_soft = config["ink_soft"]
    brand_tag = config.get("hero_tag", "conteudo estrategico")

    body_class = "poster" if index in image_slots and image_uri else "editorial"
    lead = slide["paragraphs"][0] if slide["paragraphs"] else ""
    supporting = slide["paragraphs"][1:]
    support_html = "".join(f"<p>{accent_text(p)}</p>" for p in supporting)

    if body_class == "poster":
        content = f"""
        <div class="poster-bg" style="background-image:url('{image_uri}');"></div>
        <div class="poster-overlay"></div>
        <div class="poster-top"><span class="poster-tag">{brand_tag if index == 1 else f"slide {index:02d}"}</span></div>
        <div class="poster-copy">
          <h1>{accent_text(lead)}</h1>
          <div class="poster-support">{support_html}</div>
        </div>
        """
    else:
        title_tag = "Fechamento" if index == total else f"{index:02d}"
        content = f"""
        <div class="editorial-chip">{title_tag}</div>
        <div class="editorial-copy">
          <h2>{accent_text(lead)}</h2>
          <div class="editorial-support">{support_html}</div>
        </div>
        <div class="editorial-glow"></div>
        """

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Bebas+Neue&display=swap');
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      width: 1080px;
      height: 1350px;
      overflow: hidden;
      background:
        radial-gradient(circle at top left, rgba(233,242,58,.08), transparent 28%),
        radial-gradient(circle at bottom right, rgba(233,242,58,.06), transparent 24%),
        {paper};
      color: {ink};
      font-family: "Inter", sans-serif;
    }}
    .slide {{
      position: relative;
      width: 1080px;
      height: 1350px;
      padding: 20px;
    }}
    .frame {{
      position: relative;
      width: 100%;
      height: 100%;
      border-radius: 34px;
      overflow: hidden;
      border: 1px solid rgba(233,242,58,.08);
      background: rgba(255,255,255,.3);
    }}
    .poster-bg {{
      position: absolute;
      inset: 18px;
      border-radius: 18px;
      background-size: cover;
      background-position: center;
      background-repeat: no-repeat;
    }}
    .poster-overlay {{
      position: absolute;
      inset: 18px;
      border-radius: 18px;
      background: linear-gradient(180deg, rgba(8,8,11,.18) 0%, rgba(8,8,11,.42) 40%, rgba(8,8,11,.88) 100%);
    }}
    .poster-top {{
      position: absolute;
      top: 54px;
      left: 54px;
      z-index: 3;
    }}
    .poster-tag {{
      display: inline-flex;
      align-items: center;
      padding: 12px 18px;
      border-radius: 999px;
      background: rgba(17,17,19,.88);
      color: rgba(255,255,255,.92);
      font-size: 18px;
      font-weight: 700;
      letter-spacing: .06em;
      text-transform: uppercase;
    }}
    .poster-copy {{
      position: absolute;
      left: 54px;
      right: 54px;
      bottom: 120px;
      z-index: 3;
      max-width: 760px;
    }}
    .poster-copy h1 {{
      margin: 0;
      color: #f4f0e8;
      font-family: "Bebas Neue", sans-serif;
      font-size: 128px;
      line-height: .95;
      text-transform: uppercase;
    }}
    .poster-support p {{
      margin: 14px 0 0;
      color: rgba(244,240,232,.9);
      font-size: 24px;
      line-height: 1.22;
      max-width: 560px;
    }}
    .editorial-chip {{
      position: absolute;
      top: 56px;
      left: 56px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 78px;
      height: 50px;
      padding: 0 18px;
      border-radius: 999px;
      background: rgba(17,17,19,.92);
      color: {accent};
      font-size: 20px;
      font-weight: 800;
      letter-spacing: .05em;
      z-index: 2;
    }}
    .editorial-copy {{
      position: absolute;
      left: 56px;
      right: 56px;
      top: 430px;
      z-index: 2;
      max-width: 860px;
    }}
    .editorial-copy h2 {{
      margin: 0;
      font-size: 66px;
      line-height: 1.12;
      letter-spacing: -0.04em;
      font-weight: 800;
    }}
    .editorial-support p {{
      margin: 24px 0 0;
      font-size: 32px;
      line-height: 1.25;
      color: {ink_soft};
      max-width: 760px;
    }}
    .editorial-glow {{
      position: absolute;
      right: 18px;
      bottom: 18px;
      width: 240px;
      height: 240px;
      border-radius: 48px;
      transform: rotate(18deg);
      background: linear-gradient(180deg, rgba(233,242,58,.14), rgba(233,242,58,.04));
    }}
    .accent {{
      background: rgba(233,242,58,.34);
      padding: .02em .14em .04em;
      border-radius: .14em;
      box-decoration-break: clone;
      -webkit-box-decoration-break: clone;
      font-weight: 800;
    }}
    .footer {{
      position: absolute;
      left: 0;
      right: 0;
      bottom: 64px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
      z-index: 3;
    }}
    .dots {{
      display: flex;
      gap: 8px;
    }}
    .dot {{
      width: 8px;
      height: 8px;
      border-radius: 999px;
      background: rgba(21,21,21,.18);
    }}
    .dot.active {{
      width: 24px;
      background: {accent};
    }}
    .signature {{
      display: inline-flex;
      align-items: center;
      gap: 12px;
    }}
    .avatar {{
      width: 46px;
      height: 46px;
      border-radius: 999px;
      background: linear-gradient(135deg, #2a213d, #6244b4);
      background-size: cover;
      background-position: center;
      background-repeat: no-repeat;
      box-shadow: 0 8px 18px rgba(0,0,0,.16);
    }}
    .sig-meta {{
      display: flex;
      flex-direction: column;
      gap: 2px;
    }}
    .sig-brand {{
      font-size: 17px;
      font-weight: 800;
      color: {ink};
      line-height: 1.05;
    }}
    .sig-handle {{
      font-size: 16px;
      font-weight: 600;
      color: rgba(21,21,21,.7);
      line-height: 1.05;
    }}
  </style>
</head>
<body>
  <section class="slide">
    <div class="frame">
      {content}
      {footer(config, index, total)}
    </div>
  </section>
</body>
</html>
"""


def screenshot(html_path: Path, png_path: Path) -> None:
    edge = find_edge()
    EDGE_PROFILE_DIR.mkdir(exist_ok=True)
    cmd = [
        str(edge),
        "--headless=new",
        "--disable-gpu",
        "--disable-crash-reporter",
        "--no-first-run",
        f"--user-data-dir={EDGE_PROFILE_DIR}",
        "--window-size=1080,1350",
        f"--screenshot={png_path}",
        html_path.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True)


def render(slug: str) -> None:
    config = load_config()
    folder = slug_dir(slug)
    slides = parse_slides(folder / "carousel-text.md")
    output = folder / "output"
    output.mkdir(exist_ok=True)
    for index, slide in enumerate(slides, start=1):
      html_path = output / f"slide-{index:02d}.html"
      png_path = output / f"slide-{index:02d}.png"
      html_path.write_text(render_slide(config, slug, slide, index, len(slides)), encoding="utf-8")
      screenshot(html_path, png_path)
      print(f"Renderizado: {png_path}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slug", required=True)
    args = parser.parse_args()
    render(args.slug)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
