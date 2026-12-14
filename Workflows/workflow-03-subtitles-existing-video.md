# قالب 3: ترجمة على فيديو موجود

```bash
cd Video_Automation
python3 burn_subtitles.py --video in.mp4 --srt subs.srt --out out/subbed.mp4
```

## لو الفيديو أفقي وعايزه رأسي

```bash
python3 vertical_reframe.py --video in.mp4 --out out/vertical.mp4 --mode pad
python3 burn_subtitles.py --video out/vertical.mp4 --srt subs.srt --out out/final.mp4
```

الترتيب مهم: التحويل الأول، وبعدين الترجمة، عشان حجم الخط ومكانه يبقوا
مناسبين للإطار الرأسي.

## ضبط شكل الترجمة

- `--font-size 18`: مناسب لـ 1080x1920. لو النص طويل، خليه 16.
- `--margin-v 90`: المسافة من تحت. زوّدها لو فيه عناصر تحت في الفيديو.
- الخطوط: Arial موجود في أغلب الأجهزة. لو حابب خط عربي معين، نضيفه في
  الجهاز وبنكتب اسمه في `--font`.
