#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
upscale.py - تكبير الصور من غير ما تبهت (Real-ESRGAN، وبديل بسيط لو مش متاح).

ليه محتاجينه؟ لأن اللوجوهات والصور الصغيرة لو كبّرناها بالطريقة العادية
بتطلع "مبكسلة" وده بيكسر شكل الشغل.

الطريقة الأولى (الأفضل): برنامج realesrgan-ncnn-vulkan يكون على الجهاز.
    نزّله من صفحة Real-ESRGAN (نسخة ncnn-vulkan) وحطه في الـ PATH.

الطريقة البديلة: Pillow بجودة LANCZOS. مش ذكاء اصطناعي، بس نضيفة وآمنة.

الاستخدام:
    python3 upscale.py --input logo.png --out out/logo_4x.png --scale 4
"""

import argparse
import os
import shutil
import subprocess
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="تكبير الصور.")
    p.add_argument("--input", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--scale", type=int, default=4, choices=[2, 3, 4])
    p.add_argument("--force-basic", action="store_true",
                   help="استخدم Pillow حتى لو Real-ESRGAN موجود")
    args = p.parse_args()

    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")
    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)

    exe = shutil.which("realesrgan-ncnn-vulkan")
    if exe and not args.force_basic:
        cmd = [exe, "-i", args.input, "-o", args.out, "-s", str(args.scale)]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode == 0:
            print(f"جاهز بـ Real-ESRGAN: {args.out}")
            return
        print("[تنبيه] Real-ESRGAN فشل، هنكمل بـ Pillow.")

    try:
        from PIL import Image
    except ImportError:
        sys.exit("محتاج: pip install pillow")

    with Image.open(args.input) as img:
        img = img.convert("RGBA")
        new_size = (img.width * args.scale, img.height * args.scale)
        img.resize(new_size, Image.LANCZOS).save(args.out)
    print(f"جاهز بـ Pillow ({args.scale}x): {args.out}")


if __name__ == "__main__":
    main()
