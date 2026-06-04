# -*- coding: utf-8 -*-
"""
Create a PowerPoint presentation (PPTX) based on the images available in assets/sprites.

Requirements (install once):
  pip install python-pptx Pillow

Run:
  python tools/create_pptx.py

It will generate: docs/presentation/THE-GAME_Images.pptx
"""
from __future__ import annotations
import os
import re
from pathlib import Path
from typing import List, Tuple

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from PIL import Image

# Project root discovery (this script lives in tools/)
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
SPRITES_DIR = PROJECT_ROOT / 'assets' / 'sprites'
OUTPUT_DIR = PROJECT_ROOT / 'docs' / 'presentation'
OUTPUT_PATH = OUTPUT_DIR / 'THE-GAME_Images.pptx'

SLIDE_W_IN = 13.333  # 1280x720 at 96 dpi ~ 16:9
SLIDE_H_IN = 7.5

# Prefer these names first for ordering
WEIGHTS = {
    'pagina_inicio': 10,
    'seleccion_personajes': 20,
    'seleccion_auto': 30,
    'tipos_autos': 40,
    'hud': 50,
    'hud1': 50,
    'sprites_imagenes': 60,
    'mapa_mejorado': 70,
    'mapa': 80,
    'pantalla_victoria': 90,
    'pantalla_derrota': 100,
    'marco_trabajo': 110,
}

IMG_EXTS = {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}


def find_images(folder: Path) -> List[Path]:
    if not folder.exists():
        return []
    imgs = []
    for p in folder.iterdir():
        if p.is_file() and p.suffix.lower() in IMG_EXTS:
            imgs.append(p)
    return imgs


def short_name(p: Path) -> str:
    return p.stem


def weight_for(p: Path) -> Tuple[int, str]:
    n = short_name(p)
    # try exact key, else any prefix match
    if n in WEIGHTS:
        return (WEIGHTS[n], n)
    for k in WEIGHTS:
        if n.startswith(k):
            return (WEIGHTS[k], n)
    return (1000, n)


def human_title(n: str) -> str:
    # Convert underscores to spaces and capitalize
    t = re.sub(r'[_\-]+', ' ', n)
    t = t.strip()
    return t[:1].upper() + t[1:]


def add_full_contain(prs: Presentation, slide, img_path: Path, slide_w_in: float, slide_h_in: float):
    # Compute contain-fit size with Pillow
    with Image.open(img_path) as im:
        iw, ih = im.size
    slide_ratio = slide_w_in / slide_h_in
    img_ratio = iw / float(ih)
    if img_ratio >= slide_ratio:
        # image wider than slide: full width
        w_in = slide_w_in
        h_in = w_in / img_ratio
        left_in = 0.0
        top_in = (slide_h_in - h_in) / 2.0
    else:
        # image taller than slide: full height
        h_in = slide_h_in
        w_in = h_in * img_ratio
        top_in = 0.0
        left_in = (slide_w_in - w_in) / 2.0

    pic = slide.shapes.add_picture(str(img_path), Inches(left_in), Inches(top_in), width=Inches(w_in), height=Inches(h_in))
    return pic


def add_title_box(slide, text: str):
    # Add a small title box at bottom-left
    left = Inches(0.4)
    top = Inches(6.7)
    width = Inches(8.0)
    height = Inches(0.8)
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    p.alignment = PP_ALIGN.LEFT
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    # subtle dark background
    fill = box.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(0x10, 0x12, 0x1A)
    box.line.color.rgb = RGBColor(0x00, 0xCC, 0xFF)


def main():
    imgs = find_images(SPRITES_DIR)
    if not imgs:
        raise SystemExit(f"No images found in {SPRITES_DIR}")

    # Sort images by custom weight then name
    imgs.sort(key=lambda p: weight_for(p))

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)

    # Title slide if we have a cover
    cover = None
    for p in imgs:
        if short_name(p).startswith('pagina_inicio'):
            cover = p
            break
    if cover is not None:
        slide_layout = prs.slide_layouts[6]  # blank
        slide = prs.slides.add_slide(slide_layout)
        add_full_contain(prs, slide, cover, SLIDE_W_IN, SLIDE_H_IN)
        add_title_box(slide, 'The Game: Origins — Visual Overview')

    # Add the rest (skipping cover once if present)
    for p in imgs:
        if cover is not None and p == cover:
            continue
        slide_layout = prs.slide_layouts[6]
        slide = prs.slides.add_slide(slide_layout)
        add_full_contain(prs, slide, p, SLIDE_W_IN, SLIDE_H_IN)
        add_title_box(slide, human_title(short_name(p)))

    prs.save(str(OUTPUT_PATH))
    print(f"OK: created {OUTPUT_PATH}")


if __name__ == '__main__':
    main()
