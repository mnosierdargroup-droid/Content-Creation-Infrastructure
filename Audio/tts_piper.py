#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tts_piper.py - تعليق صوتي مجاني بالكامل على جهازك (Piper).

Piper بيشتغل من غير إنترنت ومن غير أي حساب أو اشتراك، وده اللي يخلينا
نطلع تعليق صوتي بجودة ثابتة في كل مشروع.

قبل أول استخدام:
    pip install piper-tts
    # وبعدها نزّل صوت عربي مرة واحدة (.onnx + .onnx.json) وحطهم في مجلد voices/

الاستخدام:
    python3 tts_piper.py --text-file ../scripts/اسم-الفكرة.txt --voice voices/ar_JO-xxx.onnx --out out/voice.wav

ملاحظة: السكريبت بيقطع النص لجمل، عشان الصوت ميتوهش في النصوص الطويلة.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

MAX_CHARS = 600


def split_sentences(text: str):
    parts = re.split(r"(?<=[\.\!\؟\?])\s+|\n+", text.strip())
    chunks, cur = [], ""
    for part in parts:
        part = part.strip()
        if not part:
            continue
        if len(cur) + len(part) + 1 > MAX_CHARS and cur:
            chunks.append(cur)
            cur = part
        else:
            cur = (cur + " " + part).strip()
    if cur:
        chunks.append(cur)
    return chunks


def main() -> None:
    p = argparse.ArgumentParser(description="تحويل نص لصوت بـ Piper.")
    p.add_argument("--text-file", required=True)
    p.add_argument("--voice", required=True, help="مسار موديل الصوت .onnx")
    p.add_argument("--out", required=True, help="ملف الـ wav الناتج")
    p.add_argument("--length-scale", default="1.0", help="أكبر = كلام أبطأ")
    args = p.parse_args()

    exe = shutil.which("piper")
    if exe is None:
        sys.exit(
            "مفيش piper على الجهاز. ثبته مرة واحدة:\n"
            "    pip install piper-tts\n"
            "وبعدها نزّل موديل صوت عربي من صفحة المشروع."
        )
    if not os.path.exists(args.voice):
        sys.exit(f"ملف الصوت مش موجود: {args.voice}")

    with open(args.text_file, encoding="utf-8") as fh:
        text = fh.read()

    chunks = split_sentences(text)
    if not chunks:
        sys.exit("الملف فاضي.")

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    tmpdir = tempfile.mkdtemp(prefix="piper_")
    pieces = []
    for i, chunk in enumerate(chunks, 1):
        piece = os.path.join(tmpdir, f"part_{i:03d}.wav")
        cmd = [
            exe, "--model", args.voice, "--output_file", piece,
            "--length_scale", str(args.length_scale),
        ]
        print(f"[{i}/{len(chunks)}] {chunk[:50]}...")
        res = subprocess.run(cmd, input=chunk.encode("utf-8"),
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if res.returncode != 0:
            sys.exit("Piper فشل: " + res.stderr.decode("utf-8", "ignore")[:400])
        pieces.append(piece)

    # نلزق المقاطع في ملف واحد بـ ffmpeg (من غير إعادة ترميز)
    listfile = os.path.join(tmpdir, "list.txt")
    with open(listfile, "w", encoding="utf-8") as fh:
        for piece in pieces:
            fh.write(f"file '{piece}'\n")
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listfile,
           "-c", "copy", args.out]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        sys.exit("ffmpeg فشل في تجميع المقاطع: " +
                 res.stderr.decode("utf-8", "ignore")[-400:])

    print(f"الصوت جاهز: {args.out}")


if __name__ == "__main__":
    main()
