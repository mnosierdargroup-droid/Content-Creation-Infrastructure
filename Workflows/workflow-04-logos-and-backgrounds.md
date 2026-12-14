# قالب 4: تحضير اللوجوهات والخلفيات

ده القالب اللي بيحمي شكل الشغل: الأصول الأصلية بتتحرك زي ما هي.

---

## 1. شيل خلفية اللوجو
```bash
cd Visuals
python3 remove_bg.py --input logo.png --outdir out/ --alpha-matte
```
بيطلع `out/logo_nobg.png` بخلفية شفافة.

## 2. لو اللوجو صغير أو مش واضح
```bash
python3 upscale.py --input logo.png --out out/logo_4x.png --scale 4
```

## 3. خلفية جديدة (لو محتاجين)
```bash
python3 make_image.py --prompt "خلفية بيضا ناعمة بإضاءة استوديو، بدون أي نص أو لوجو" --out out/bg.png
```

## 4. تجميع اللوجو على الخلفية
```bash
python3 - <<'PY'
from PIL import Image
bg = Image.open("out/bg.png").convert("RGBA")
logo = Image.open("out/logo_nobg.png").convert("RGBA")
w = int(bg.width * 0.4)
logo = logo.resize((w, int(logo.height * w / logo.width)), Image.LANCZOS)
bg.alpha_composite(logo, ((bg.width - logo.width)//2, (bg.height - logo.height)//2))
bg.convert("RGB").save("out/composite.png")
PY
```

---

## قواعد ثابتة

1. اللوجو بيتاخد من ملفه الأصلي. مفيش توليد ولا إعادة رسم.
2. النص الرسمي بيتكتب بالخط الحقيقي، مش مولّد.
3. لو النتيجة فيها أي تشويه للحروف أو الشعار، نرفضها ونعيد من الملف الأصلي.
