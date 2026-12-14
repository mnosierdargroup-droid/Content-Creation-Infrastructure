#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
remove_bg.py - شيل خلفية الصور دفعة واحدة (rembg).

مفيد جداً في الشغل بتاعنا: نقص اللوجو أو المنتج من خلفيته ونحطه على أبيض
أو على خلفية الفيديو، من غير ما نغيّر شكل اللوجو نفسه.

قبل أول استخدام:
    pip install "rembg[cli]" pillow

الاستخدام:
    python3 remove_bg.py --input-dir images/ --outdir out/
    python3 remove_bg.py --input logo.png --outdir out/ --alpha-matte
"""

import argparse
import os
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="شيل خلفية الصور.")
    p.add_argument("--input", help="صورة واحدة")
    p.add_argument("--input-dir", help="مجلد صور")
    p.add_argument("--outdir", default="out")
    p.add_argument("--model", default="isnet-general-use",
                   help="u2net / isnet-general-use / isnet-anime ...")
    p.add_argument("--alpha-matte", action="store_true",
                   help="حواف أنضف للشعر والتفاصيل (أبطأ شوية)")
    args = p.parse_args()

    if not args.input and not args.input_dir:
        sys.exit("حدد --input أو --input-dir")

    try:
        from rembg import remove, new_session
    except ImportError:
        sys.exit('محتاج تثبيت المكتبة مرة واحدة:\n    pip install "rembg[cli]" pillow')

    from PIL import Image

    os.makedirs(args.outdir, exist_ok=True)
    session = new_session(args.model)

    if args.input:
        files = [args.input]
    else:
        exts = (".png", ".jpg", ".jpeg", ".webp")
        files = [os.path.join(args.input_dir, f)
                 for f in sorted(os.listdir(args.input_dir))
                 if f.lower().endswith(exts)]

    if not files:
        sys.exit("مفيش صور في المسار ده.")

    for path in files:
        name = os.path.splitext(os.path.basename(path))[0]
        out_path = os.path.join(args.outdir, name + "_nobg.png")
        print(f"بشيل خلفية: {os.path.basename(path)}")
        with Image.open(path) as img:
            result = remove(
                img.convert("RGBA"),
                session=session,
                alpha_matting=args.alpha_matte,
                alpha_matting_foreground_threshold=240,
                alpha_matting_background_threshold=10,
                alpha_matting_erode_size=10,
            )
            result.save(out_path)

    print(f"خلصنا. الملفات في: {args.outdir}")


if __name__ == "__main__":
    main()
