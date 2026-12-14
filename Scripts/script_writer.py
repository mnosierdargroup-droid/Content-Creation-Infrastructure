#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
script_writer.py - كتابة سكريبت فيديو من البريف.

الفكرة: البريف (من idea_brief.py) هو اللي بيحدد الاتجاه، والسكريبت بيترجمه
لجمل تتقال بصوت عالي، مقسومة على ثواني، عشان نعرف نظبط الصوت والصورة بعدها.

طريقة الاستخدام:
    python3 script_writer.py --brief briefs/اسم-الفكرة.md --seconds 45

المخرجات:
    scripts/<اسم-الفكرة>.md    (سكريبت مقسوم: هوك / جسم / CTA + توقيت تقديري)
    scripts/<اسم-الفكرة>.txt   (نص خام للـ TTS من غير أي علامات)

بيشتغل بـ Python بس + Ollama (اختياري).
"""

import argparse
import os
import re
import shutil
import urllib.error
import urllib.request

WORDS_PER_SECOND_AR = 2.6  # متوسط قراءة عربية مريحة في التعليق الصوتي


def ollama_up() -> bool:
    if shutil.which("ollama") is None:
        return False
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3):
            return True
    except (urllib.error.URLError, OSError):
        return False


def generate(model: str, brief: str, seconds: int) -> str:
    import json

    prompt = (
        "اكتب سكريبت فيديو قصير بالعربي المبسط اعتماداً على البريف ده.\n"
        f"المدة المطلوبة: {seconds} ثانية (حوالي {int(seconds * WORDS_PER_SECOND_AR)} كلمة).\n"
        "القواعد:\n"
        "1. ابدأ بالهوك على طول، مفيش سلام ولا مقدمة.\n"
        "2. جمل قصيرة، كل جملة معنى واحد.\n"
        "3. مفيش كلام مبالغ فيه ولا وعود مبالغة.\n"
        "4. اقسم السكريبت لجدول: الوقت | النص | ملاحظة بصرية.\n\n"
        f"البريف:\n{brief}"
    )
    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.7},
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        "http://127.0.0.1:11434/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "").strip()


def clean_for_tts(markdown: str) -> str:
    """بنشيل الجداول والرموز، وبنسيب الكلام اللي يتقال بصوت عالي بس."""
    lines = []
    for line in markdown.splitlines():
        line = line.strip()
        if not line or line.startswith("|") or line.startswith("#"):
            continue
        line = re.sub(r"^[-*]\s+", "", line)
        line = re.sub(r"\*\*(.+?)\*\*", r"\1", line)
        if line:
            lines.append(line)
    return "\n".join(lines)


def main() -> None:
    p = argparse.ArgumentParser(description="كتابة سكريبت من بريف.")
    p.add_argument("--brief", required=True, help="مسار ملف البريف")
    p.add_argument("--seconds", type=int, default=45)
    p.add_argument("--model", default="llama3.1")
    p.add_argument("--outdir", default="scripts")
    args = p.parse_args()

    with open(args.brief, encoding="utf-8") as fh:
        brief = fh.read()

    if ollama_up():
        try:
            script = generate(args.model, brief, args.seconds)
        except Exception as exc:
            script = ""
            print(f"[تنبيه] Ollama مقدرش يكتب ({exc}).")
    else:
        script = ""
        print("[تنبيه] Ollama مش شغال.")

    if not script:
        script = (
            "# سكريبت (قالب)\n\n"
            "| الوقت | النص | ملاحظة بصرية |\n|---|---|---|\n"
            "| 0-3 ث | (الهوك: أول جملة تمسك المشاهد) | |\n"
            "| 3-10 ث | (المشكلة) | |\n"
            "| 10-30 ث | (النقاط الأساسية) | |\n"
            "| 30-40 ث | (الإثبات) | |\n"
            f"| 40-{args.seconds} ث | (الدعوة للخطوة) | |\n"
        )

    os.makedirs(args.outdir, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.brief))[0]
    md_path = os.path.join(args.outdir, base + ".md")
    txt_path = os.path.join(args.outdir, base + ".txt")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(script + "\n")
    with open(txt_path, "w", encoding="utf-8") as fh:
        fh.write(clean_for_tts(script) + "\n")

    print(f"السكريبت: {md_path}")
    print(f"النص للتعليق الصوتي: {txt_path}")


if __name__ == "__main__":
    main()
