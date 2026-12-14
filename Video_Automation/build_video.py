#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_video.py - يبني فيديو كامل من صور + تعليق صوتي + ترجمة، بـ FFmpeg.

ده العمود الفقري بتاع المونتاج البرمجي: كل فيديو عندنا = صور مرتبة،
تعليق صوتي، وموسيقى، وترجمة. السكريبت بيجمعهم بترتيب وأبعاد ثابتة.

مميزاته:
    - أبعاد ثابتة (1080x1920 للريلز، أو 1920x1080).
    - الصور بتتحط في نص الإطار بخلفية بيضا، من غير قطع ولا تمطيط.
    - الترجمة بتتحرق على الفيديو لو موجودة.
    - كل حاجة FFmpeg، مفيش أي مكتبة Python غريبة.

الاستخدام:
    python3 build_video.py --images imgs/ --audio out/voice.wav --out final.mp4
    python3 build_video.py --images imgs/ --audio out/voice.wav --srt out/voice.srt --size 1080x1920
"""

import argparse
import os
import re
import shutil
import subprocess
import sys

EXTS = (".png", ".jpg", ".jpeg", ".webp", ".bmp")


def need(cmd: str) -> str:
    path = shutil.which(cmd)
    if path is None:
        sys.exit(f"محتاج {cmd} مثبت على الجهاز. نزّله من https://ffmpeg.org/download.html")
    return path


def media_duration(path: str) -> float:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", path],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    try:
        return float(res.stdout.decode().strip())
    except ValueError:
        sys.exit(f"مقدرتش أقرأ مدة الملف: {path}")


def escape_for_filter(path: str) -> str:
    """FFmpeg بيعتبر : و \ و ' رموز خاصة داخل الفلاتر، لازم نهربها."""
    path = path.replace("\\", "/")
    return re.sub(r"([:,'\[\]])", r"\\\1", path)


def main() -> None:
    p = argparse.ArgumentParser(description="بناء فيديو من صور وصوت وترجمة.")
    p.add_argument("--images", required=True, help="مجلد الصور (بترتيب الاسم)")
    p.add_argument("--audio", help="التعليق الصوتي أو الموسيقى")
    p.add_argument("--srt", help="ملف الترجمة (اختياري)")
    p.add_argument("--out", default="out/final.mp4")
    p.add_argument("--size", default="1080x1920", help="العرضxالارتفاع")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--bg", default="white", help="لون الخلفية (اسم أو كود hex)")
    p.add_argument("--seconds-per-image", type=float, default=None,
                   help="مدة كل صورة. لو مش محدد، بنقسم مدة الصوت على عدد الصور")
    p.add_argument("--crf", type=int, default=20)
    p.add_argument("--font-px", type=int, default=64, help="حجم الترجمة بالبكسل")
    p.add_argument("--margin-px", type=int, default=200, help="بعد الترجمة عن تحت بالبكسل")
    args = p.parse_args()

    need("ffmpeg")
    need("ffprobe")

    if not os.path.isdir(args.images):
        sys.exit(f"المجلد مش موجود: {args.images}")
    files = [os.path.join(args.images, f) for f in sorted(os.listdir(args.images))
             if f.lower().endswith(EXTS)]
    if not files:
        sys.exit("مفيش صور في المجلد ده.")

    width, height = (int(x) for x in args.size.lower().split("x"))

    if args.seconds_per_image:
        per = args.seconds_per_image
    elif args.audio:
        per = max(media_duration(args.audio) / len(files), 0.5)
    else:
        per = 3.0

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)

    cmd = ["ffmpeg", "-y"]
    for img in files:
        cmd += ["-loop", "1", "-t", f"{per:.3f}", "-i", img]
    audio_index = None
    if args.audio:
        audio_index = len(files)
        cmd += ["-i", args.audio]

    # كل صورة: تتظبط جوه الإطار مع الحفاظ على النسبة، وخلفية لونها --bg
    parts, labels = [], []
    for i in range(len(files)):
        parts.append(
            f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color={args.bg},"
            f"setsar=1,fps={args.fps},format=yuv420p[v{i}]"
        )
        labels.append(f"[v{i}]")
    parts.append("".join(labels) + f"concat=n={len(files)}:v=1:a=0[vcat]")

    video_out = "[vcat]"
    if args.srt:
        if not os.path.exists(args.srt):
            sys.exit(f"ملف الترجمة مش موجود: {args.srt}")
        # ملف SRT مالهوش أبعاد، فـ libass بيفترض ارتفاع 288 وحدة.
        font_units = max(6, round(args.font_px * 288 / height))
        margin_units = max(0, round(args.margin_px * 288 / height))
        style = (
            f"FontName=Arial,FontSize={font_units},PrimaryColour=&H00FFFFFF,"
            "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,"
            f"Alignment=2,MarginV={margin_units}"
        )
        parts.append(
            f"[vcat]subtitles='{escape_for_filter(args.srt)}':force_style='{style}'[vsub]"
        )
        video_out = "[vsub]"

    filter_complex = ";".join(parts)
    cmd += ["-filter_complex", filter_complex, "-map", video_out]
    if audio_index is not None:
        cmd += ["-map", f"{audio_index}:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", args.out]

    print(f"ببني الفيديو ({len(files)} صورة، {per:.2f} ثانية لكل صورة) ...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        sys.exit("FFmpeg فشل:\n" + res.stderr.decode("utf-8", "ignore")[-1500:])

    print(f"الفيديو جاهز: {args.out} ({media_duration(args.out):.1f} ثانية)")


if __name__ == "__main__":
    main()
