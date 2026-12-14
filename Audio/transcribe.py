#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
transcribe.py - تفريغ الصوت لنص + ملف ترجمة (SRT) بوقت كل جملة.

المحرك: faster-whisper (نسخة أسرع من Whisper بتاعة OpenAI، MIT).
بشتغل على جهازك، مجاني، ومن غير ما ترفع أي صوت لأي خدمة.

قبل أول استخدام:
    pip install faster-whisper

الاستخدام:
    python3 transcribe.py --input out/voice.wav --language ar
    python3 transcribe.py --input video.mp4 --model medium --words

المخرجات (في مجلد --outdir):
    <الاسم>.srt   ترجمة جاهزة للحرق على الفيديو
    <الاسم>.txt   النص الخام
    <الاسم>.json  الأوقات لكل كلمة (لو استخدمت --words)
"""

import argparse
import json
import os
import sys


def fmt_time(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    p = argparse.ArgumentParser(description="تفريغ صوت/فيديو لنص وترجمة.")
    p.add_argument("--input", required=True)
    p.add_argument("--language", default=None, help="ar / en ... (سيبه فاضي = كشف تلقائي)")
    p.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3")
    p.add_argument("--outdir", default="out")
    p.add_argument("--words", action="store_true", help="احفظ وقت كل كلمة")
    p.add_argument("--max-chars", type=int, default=42, help="أقصى طول سطر الترجمة")
    args = p.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("محتاج تثبيت المكتبة مرة واحدة:\n    pip install faster-whisper")

    if not os.path.exists(args.input):
        sys.exit(f"الملف مش موجود: {args.input}")

    os.makedirs(args.outdir, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.input))[0]

    print(f"بفرغ الصوت بموديل {args.model} ...")
    model = WhisperModel(args.model, device="auto", compute_type="int8")
    segments, info = model.transcribe(
        args.input,
        language=args.language,
        vad_filter=True,
        word_timestamps=args.words,
    )

    srt_lines, plain, words_all = [], [], []
    for i, seg in enumerate(segments, 1):
        text = seg.text.strip()
        if not text:
            continue
        srt_lines.append(
            f"{i}\n{fmt_time(seg.start)} --> {fmt_time(seg.end)}\n{text}\n"
        )
        plain.append(text)
        if args.words and getattr(seg, "words", None):
            for w in seg.words:
                words_all.append(
                    {"word": w.word, "start": round(w.start, 3),
                     "end": round(w.end, 3), "prob": round(getattr(w, "probability", 0.0), 3)}
                )

    srt_path = os.path.join(args.outdir, base + ".srt")
    txt_path = os.path.join(args.outdir, base + ".txt")
    with open(srt_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(srt_lines))
    with open(txt_path, "w", encoding="utf-8") as fh:
        fh.write(" ".join(plain) + "\n")

    if args.words:
        with open(os.path.join(args.outdir, base + ".json"), "w", encoding="utf-8") as fh:
            json.dump({"language": info.language, "words": words_all},
                      fh, ensure_ascii=False, indent=1)

    print(f"الترجمة: {srt_path}")
    print(f"النص: {txt_path}")
    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")


if __name__ == "__main__":
    main()
