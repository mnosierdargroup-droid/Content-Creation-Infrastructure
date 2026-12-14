#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
moviepy_timeline.py - مونتاج برمجي بطبقات (MoviePy).

FFmpeg بيجمع صور ورا بعضها، لكن MoviePy بيسمح بطبقات فوق بعضها:
خلفية + لوجو ثابت + نص متحرك + صوت، وكل حاجة ليها وقت بداية ونهاية.

النسخة دي مكتوبة لواجهة MoviePy 2.x (اللي فيها with_duration بدل set_duration).
لو النسخة عندك 1.x، هتلاقي رسالة واضحة تطلب الترقية.

قبل أول استخدام:
    pip install "moviepy>=2.0" pillow

الاستخدام:
    python3 moviepy_timeline.py --bg bg.png --logo logo.png --audio voice.wav --out out/final.mp4
"""

import argparse
import os
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="مونتاج بطبقات بـ MoviePy.")
    p.add_argument("--bg", required=True, help="صورة الخلفية")
    p.add_argument("--logo", help="لوجو شفاف يتحط فوق")
    p.add_argument("--audio", help="الصوت")
    p.add_argument("--text", help="نص يظهر في آخر الفيديو")
    p.add_argument("--out", default="out/moviepy.mp4")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--duration", type=float, default=10.0)
    p.add_argument("--fps", type=int, default=30)
    args = p.parse_args()

    try:
        import moviepy
        from moviepy import (AudioFileClip, CompositeVideoClip, ImageClip,
                             TextClip)
    except ImportError:
        sys.exit('محتاج: pip install "moviepy>=2.0" pillow')

    if not hasattr(ImageClip, "with_duration"):
        sys.exit(
            f"نسخة MoviePy عندك {getattr(moviepy, '__version__', '؟')} قديمة.\n"
            'ارفعها: pip install -U "moviepy>=2.0"'
        )

    width, height = (int(x) for x in args.size.lower().split("x"))
    for path in filter(None, [args.bg, args.logo, args.audio]):
        if not os.path.exists(path):
            sys.exit(f"الملف مش موجود: {path}")

    audio = AudioFileClip(args.audio) if args.audio else None
    duration = audio.duration if audio else args.duration

    base = (ImageClip(args.bg)
            .with_duration(duration)
            .resized((width, height)))

    layers = [base]

    if args.logo:
        logo = ImageClip(args.logo).with_duration(duration)
        target_w = int(width * 0.35)
        logo = logo.resized(width=target_w)
        logo = logo.with_position(("center", int(height * 0.15)))
        layers.append(logo)

    if args.text:
        txt = (TextClip(text=args.text, font_size=64, color="black",
                        font="Arial", size=(int(width * 0.8), None),
                        method="caption")
               .with_duration(max(duration - 2, 1))
               .with_start(min(2, duration / 3))
               .with_position(("center", int(height * 0.8))))
        layers.append(txt)

    final = CompositeVideoClip(layers, size=(width, height)).with_duration(duration)
    if audio:
        final = final.with_audio(audio)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    final.write_videofile(
        args.out, fps=args.fps, codec="libx264", audio_codec="aac",
        preset="medium", ffmpeg_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    print(f"جاهز: {args.out}")


if __name__ == "__main__":
    main()
