#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vertical_reframe.py - تحويل فيديو أفقي لرأسي 9:16 من غير قطع المحتوى.

في شغلنا ده مهم جداً: الشجرة واللوجوهات لازم تفضل كاملة.
عشان كده الوضع الافتراضي هو "حشو" (pad): الفيديو كله يتحط في نص إطار رأسي،
وفوقه وتحت خلفية بيضا. مفيش أي قطع من الجناب.

لو عايز "قص" (crop) بياخد نص الإطار بس:
    python3 vertical_reframe.py --video in.mp4 --out out/v.mp4 --mode crop

الاستخدام:
    python3 vertical_reframe.py --video in.mp4 --out out/vertical.mp4
"""

import argparse
import os
import shutil
import subprocess
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="تحويل فيديو لـ 9:16.")
    p.add_argument("--video", required=True)
    p.add_argument("--out", default="out/vertical.mp4")
    p.add_argument("--mode", choices=["pad", "crop", "blur"], default="pad")
    p.add_argument("--bg", default="white")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--crf", type=int, default=20)
    args = p.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("محتاج FFmpeg مثبت.")
    if not os.path.exists(args.video):
        sys.exit(f"الملف مش موجود: {args.video}")

    w, h = (int(x) for x in args.size.lower().split("x"))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)

    if args.mode == "pad":
        vf = (f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
              f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color={args.bg},setsar=1")
        cmd = ["ffmpeg", "-y", "-i", args.video, "-vf", vf,
               "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
               "-c:a", "copy", "-movflags", "+faststart", args.out]
    elif args.mode == "crop":
        vf = (f"scale={w}:{h}:force_original_aspect_ratio=increase,"
              f"crop={w}:{h},setsar=1")
        cmd = ["ffmpeg", "-y", "-i", args.video, "-vf", vf,
               "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
               "-c:a", "copy", "-movflags", "+faststart", args.out]
    else:  # blur: خلفية مموّهة من نفس الفيديو، والفيديو الأصلي كامل في النص
        vf = (
            f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,"
            f"crop={w}:{h},gblur=sigma=30[bg];"
            f"[0:v]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1"
        )
        cmd = ["ffmpeg", "-y", "-i", args.video, "-filter_complex", vf,
               "-c:v", "libx264", "-crf", str(args.crf), "-preset", "medium",
               "-c:a", "copy", "-movflags", "+faststart", args.out]

    print(f"بحوّل الفيديو ({args.mode}) ...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        sys.exit("FFmpeg فشل:\n" + res.stderr.decode("utf-8", "ignore")[-1200:])
    print(f"جاهز: {args.out}")


if __name__ == "__main__":
    main()
