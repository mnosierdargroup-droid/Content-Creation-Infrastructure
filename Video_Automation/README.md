# الفيديو: مونتاج برمجي، ترجمة، وإخراج

## الملفات

| الملف | بيعمل إيه | الأداة |
|---|---|---|
| `build_video.py` | يبني فيديو كامل من صور + صوت + ترجمة | FFmpeg |
| `burn_subtitles.py` | يحط الترجمة على فيديو موجود | FFmpeg |
| `vertical_reframe.py` | يحوّل فيديو أفقي لرأسي 9:16 من غير قطع المحتوى | FFmpeg |
| `moviepy_timeline.py` | مونتاج بطبقات وحركة ونصوص | MoviePy |
| `requirements.txt` | المكتبات المطلوبة | |

## أهم قرار في المجلد ده

الوضع الافتراضي في `build_video.py` و `vertical_reframe.py` هو **الحشو (pad)**:
الفيديو أو الصورة بتتحط في نص الإطار بخلفية بيضا، والنسبة بتتحفظ زي ما هي.
يعني **مفيش قطع من الجناب**. لو عايزين قص، فيه `--mode crop` بصراحة.

السبب: في شغل زي شجرة العملاء، القطع بيوّدي لخسارة لوجوهات، وده مرفوض.

## الأمر الجاهز

```bash
# فيديو كامل 9:16
python3 build_video.py --images imgs/ --audio out/voice_clean.wav --srt out/voice_clean.srt --out out/final.mp4 --size 1080x1920

# ترجمة على فيديو موجود
python3 burn_subtitles.py --video in.mp4 --srt out/voice.srt --out out/subbed.mp4

# تحويل لأبعاد الريلز
python3 vertical_reframe.py --video in.mp4 --out out/vertical.mp4
```

## قبل التسليم

نفتح الفيديو ونشوفه بعيننا، ونشوف كام إطار من الأجزاء المهمة (أول ثانية،
النص، آخر إطار). "الأمر نجح" مش دليل إن الفيديو سليم.
