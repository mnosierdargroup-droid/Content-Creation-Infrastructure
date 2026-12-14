#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
burn_subtitles.py - حرق الترجمة على فيديو موجود (FFmpeg).

الترجمة هي أكبر سبب إن الناس تكمل الفيديو من غير صوت.
السكريبت ده بياخد فيديو + ملف SRT ويطلع فيديو الترجمة جواه، بستايل ثابت.

الاستخدام:
    python3 burn_subtitles.py --video in.mp4 --srt out/voice.srt --out out/subbed.mp4
"""

import argparse
import os
import re
import shutil
import subprocess
import sys


def escape_for_filter(path: str) -> str:
    path = path.replace("\\", "/")
    return re.sub(r"([:,'\[\]])", r"\\\1", path)


def video_height(path: str) -> int:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=height", "-of", "default=nw=1:nk=1", path],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    try:
        return int(res.stdout.decode().strip().splitlines()[0])
    except (ValueError, IndexError):
        return 1920


def main() -> None:
    p = argparse.ArgumentParser(description="حرق الترجمة على فيديو.")
    p.add_argument("--video", required=True)
    p.add_argument("--srt", required=True)
    p.add_argument("--out", default="out/subbed.mp4")
    p.add_argument("--font", default="Arial")
    p.add_argument("--font-px", type=int, default=64, help="حجم الخط بالبكسل على الفيديو الحقيقي")
    p.add_argument("--margin-px", type=int, default=200, help="بعد الترجمة عن تحت بالبكسل")
    p.add_argument("--crf", type=int, default=20)
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg مثبت.")
    for path in (args.video, args.srt):
        if not os.path.exists(path):
            sys.exit(f"الملف مش موجود: {path}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)

    # ملفات SRT مالهاش أبعاد، فـ libass بيفترض ارتفاع 288 وحدة.
    # عشان كده بنحوّل البكسل اللي إحنا عايزينه لوحدات الملف.
    height = video_height(args.video)
    font_units = max(6, round(args.font_px * 288 / height))
    margin_units = max(0, round(args.margin_px * 288 / height))

    style = (
        f"FontName={args.font},FontSize={font_units},"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
        f"BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV={margin_units}"
    )
    vf = f"subtitles='{escape_for_filter(args.srt)}':force_style='{style}'"
    cmd = ["ffmpeg", "-y", "-i", args.video, "-vf", vf,
           "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
           "-c:a", "copy", "-movflags", "+faststart", args.out]

    print("بحط الترجمة ...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        sys.exit("FFmpeg فشل:\n" + res.stderr.decode("utf-8", "ignore")[-1200:])
    print(f"جاهز: {args.out}")


if __name__ == "__main__":
    main()
