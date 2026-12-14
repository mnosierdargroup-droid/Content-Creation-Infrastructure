#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
idea_brief.py - تحويل فكرة بسيطة إلى "بريف" منظم قبل كتابة السكريبت.

ليه بنعمل ده؟ لأن الفيديو الضعيف غالباً سببه إننا بدأنا نكتب قبل ما نحدد:
مين الجمهور، إيه الوعد اللي الفيديو بيديه، وإيه أول 3 ثواني اللي هتمسك الناس.

طريقة الاستخدام:
    python3 idea_brief.py --topic "أهم 5 أخطاء في تصميم واجهات" --audience "أصحاب شركات مقاولات" --seconds 45

المخرجات:
    briefs/<اسم-الفكرة>.md   (بريف جاهز نكتب منه السكريبت)

لو عندك Ollama مثبت وشغال، السكريبت بيستخدمه يكتب البريف بصياغة أحسن.
لو مش مثبت، بيطلع بريف فاضي منظم (قالب) تملاه أو أملاه أنا معاك.
بيشتغل بـ Python بس، من غير أي مكتبات خارجية.
"""

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import urllib.error
import urllib.request

SYSTEM_PROMPT = (
    "أنت كاتب محتوى عربي محترف. اكتب بريف فيديو قصير بلغة عربية بسيطة وواضحة، "
    "بدون حشو وبدون مبالغات تسويقية. التزم بالعناوين المطلوبة حرفياً."
)

TEMPLATE = """# بريف الفيديو

- **الفكرة:** {topic}
- **الجمهور:** {audience}
- **المدة المستهدفة:** {seconds} ثانية
- **المنصة:** {platform}
- **تاريخ الإنشاء:** {date}

## 1) الوعد في سطر واحد
(الفيديو ده بيساعد الجمهور يعمل إيه بالظبط؟)

## 2) وجع الجمهور
(المشكلة اللي هو حاسس بيها فعلاً قبل ما يشوف الفيديو)

## 3) أول 3 ثواني (الهوك)
(جملة أو مشهد يخلي الناس تفضل تتفرج. مفيش مقدمات ولا ترحيب)

## 4) النقاط الأساسية
1.
2.
3.

## 5) الإثبات
(إيه اللي يخلي كلامنا مصدق: رقم، مثال، شغل حقيقي، قبل/بعد)

## 6) الدعوة للخطوة (CTA)
(عايزه يعمل إيه بعد الفيديو؟)

## 7) شكل الصورة والصوت
- أسلوب بصري:
- نوع الموسيقى/الصوت:
- لغة الجسد أو حركة الكاميرا:
"""


def ollama_available() -> bool:
    """بنسأل Ollama نفسه إذا كان شغال، مش بنفترض."""
    if shutil.which("ollama") is None:
        return False
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3):
            return True
    except (urllib.error.URLError, OSError):
        return False


def ask_ollama(model: str, prompt: str, timeout: int = 240) -> str:
    """بنكلم Ollama على البورت المحلي. مفيش إنترنت ومفيش فلوس."""
    payload = json.dumps(
        {
            "model": model,
            "system": SYSTEM_PROMPT,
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
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8")).get("response", "").strip()


def safe_name(text: str) -> str:
    text = re.sub(r"[^\w\u0600-\u06FF\- ]+", "", text).strip()
    text = re.sub(r"\s+", "-", text)
    return text[:60] or "brief"


def main() -> None:
    p = argparse.ArgumentParser(description="توليد بريف فيديو منظم من فكرة.")
    p.add_argument("--topic", required=True, help="فكرة الفيديو")
    p.add_argument("--audience", default="جمهور عام", help="الجمهور المستهدف")
    p.add_argument("--seconds", type=int, default=45, help="مدة الفيديو بالثواني")
    p.add_argument("--platform", default="ريلز/تيك توك/شورتس", help="المنصة")
    p.add_argument("--outdir", default="briefs", help="مجلد المخرجات")
    p.add_argument("--model", default="llama3.1", help="موديل Ollama")
    p.add_argument("--no-llm", action="store_true", help="اطلع القالب الفاضي بس")
    args = p.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    path = os.path.join(args.outdir, safe_name(args.topic) + ".md")

    use_llm = (not args.no_llm) and ollama_available()
    if use_llm:
        prompt = (
            f"اكتب بريف فيديو بالمواصفات دي:\n"
            f"الفكرة: {args.topic}\n"
            f"الجمهور: {args.audience}\n"
            f"المدة: {args.seconds} ثانية\n"
            f"المنصة: {args.platform}\n\n"
            f"استخدم نفس العناوين الموجودة في القالب ده بالحرف:\n{TEMPLATE}"
        )
        try:
            text = ask_ollama(args.model, prompt)
            body = text or TEMPLATE.format(
                topic=args.topic, audience=args.audience, seconds=args.seconds,
                platform=args.platform, date=dt.date.today().isoformat(),
            )
        except Exception as exc:  # مفيش Ollama شغال؟ منكسرش الشغل
            print(f"[تنبيه] Ollama مقدرش يرد ({exc}). هنطلع القالب العادي.")
            body = TEMPLATE.format(
                topic=args.topic, audience=args.audience, seconds=args.seconds,
                platform=args.platform, date=dt.date.today().isoformat(),
            )
    else:
        body = TEMPLATE.format(
            topic=args.topic, audience=args.audience, seconds=args.seconds,
            platform=args.platform, date=dt.date.today().isoformat(),
        )
        if not args.no_llm:
            print("[تنبيه] Ollama مش شغال. هنطلع قالب منظم تملاه بنفسك.")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body + "\n")

    print(f"تم إنشاء البريف: {path}")


if __name__ == "__main__":
    main()
