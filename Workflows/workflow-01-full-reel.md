# قالب 1: ريل كامل من فكرة لحد فيديو

الهدف: فيديو رأسي 30 لـ 60 ثانية، بصوت وترجمة، جاهز للنشر.
الوقت المتوقع: 20 لـ 30 دقيقة (أغلبه مراجعة).

---

## الخطوات

### 1. البريف
```bash
cd Scripts
python3 idea_brief.py --topic "<الفكرة>" --audience "<الجمهور>" --seconds 45
```
نتيجة: `briefs/<الفكرة>.md`

### 2. السكريبت
```bash
python3 script_writer.py --brief briefs/<الفكرة>.md --seconds 45
```
نتيجة: `scripts/<الفكرة>.md` (بالجدول) و `scripts/<الفكرة>.txt` (نص للصوت)

### 3. الصوت
```bash
cd ../Audio
python3 tts_piper.py --text-file ../scripts/<الفكرة>.txt --voice voices/<الصوت>.onnx --out out/voice.wav
python3 clean_audio.py --input out/voice.wav --out out/voice_clean.wav
```

### 4. الترجمة
```bash
python3 transcribe.py --input out/voice_clean.wav --language ar --model small
```
نتيجة: `out/voice_clean.srt`

### 5. الصور
- صور أصلية (لوجوهات، صور عميل) بتتحط في `imgs/` زي ما هي.
- خلفيات جديدة بس هي اللي بتتولّد:
```bash
cd ../Visuals
python3 make_image.py --prompt "<وصف الخلفية>" --out out/bg.png
```
- الترتيب في `imgs/` هو ترتيب الظهور، فالأسامي تبقى `01.png`, `02.png` ...

### 6. المونتاج
```bash
cd ../Video_Automation
python3 build_video.py --images ../imgs --audio ../Audio/out/voice_clean.wav --srt ../Audio/out/voice_clean.srt --out out/final.mp4 --size 1080x1920
```

### 7. المراجعة (إلزامية)
- نفتح الفيديو ونتفرج عليه كامل.
- نراجع 3 إطارات على الأقل: أول ثانية، وسط الفيديو، آخر إطار.
- نتأكد إن مفيش لوجو متقطع، ولا ترجمة فوق بعضها، ولا صوت مقطوع.

---

## قائمة تحقق قبل التسليم

- [ ] أول 3 ثواني فيها هوك، مفيش مقدمة
- [ ] الصوت مفهوم من غير سماعات
- [ ] الترجمة مظبوطة ومقروءة على الموبايل
- [ ] اللوجوهات الأصلية كاملة، مش متقطعة ولا معاد رسمها
- [ ] الأبعاد 1080x1920
- [ ] مدة الفيديو زي المتفق عليه (± 2 ثانية)
