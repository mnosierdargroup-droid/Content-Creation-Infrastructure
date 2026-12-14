#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
clean_audio.py - تنضيف الصوت وتظبيط مستواه قبل المونتاج (بـ FFmpeg).

اللي بيعمله بالترتيب:
    1. قطع الترددات الواطية (دوشة/هدير) والعالية (صفير).
    2. تخفيف النويز (afftdn).
    3. تظبيط المستوى لمستوى النشر (loudnorm -14 LUFS، مناسب ليوتيوب والريلز).
    4. تحويل لـ wav 48kHz mono، وهو الأنسب للمونتاج.

الاستخدام:
    python3 clean_audio.py --input raw.m4a --out out/voice_clean.wav
    python3 clean_audio.py --input raw.m4a --out out/music.wav --no-voice
"""

import argparse
import os
import shutil
import subprocess
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="تنضيف وتظبيط الصوت.")
    p.add_argument("--input", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--no-voice", action="store_true",
                   help="لو الملف موسيقى أو مؤثرات، استخدم فلاتر أخف")
    p.add_argument("--lufs", default="-14", help="مستوى الصوت النهائي")
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg مثبت على الجهاز: https://ffmpeg.org/download.html")
    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)

    if args.no_voice:
        filters = f"loudnorm=I={args.lufs}:TP=-1.5:LRA=11"
    else:
        filters = ",".join([
            "highpass=f=80",
            "lowpass=f=15000",
            "afftdn=nf=-25",
            f"loudnorm=I={args.lufs}:TP=-1.5:LRA=11",
        ])

    cmd = ["ffmpeg", "-y", "-i", args.input, "-af", filters,
           "-ar", "48000", "-ac", "1", args.out]
    print("بننضف الصوت ...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        sys.exit("FFmpeg فشل:\n" + res.stderr.decode("utf-8", "ignore")[-600:])
    print(f"جاهز: {args.out}")


if __name__ == "__main__":
    main()
