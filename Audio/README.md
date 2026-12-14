# الصوت: تعليق صوتي، تنضيف، وتفريغ

## الملفات

| الملف | بيعمل إيه | الأداة |
|---|---|---|
| `tts_piper.py` | تعليق صوتي من نص | Piper |
| `transcribe.py` | تفريغ الصوت لنص + ترجمة SRT + وقت كل كلمة | faster-whisper |
| `clean_audio.py` | تنضيف النويز وتظبيط مستوى الصوت للنشر | FFmpeg |
| `requirements.txt` | المكتبات المطلوبة | |

## الترتيب اللي بنشتغل بيه

```bash
# 1) تعليق صوتي
python3 tts_piper.py --text-file ../scripts/اسم-الفكرة.txt --voice voices/ar_XX.onnx --out out/voice.wav

# 2) تنضيف وتظبيط المستوى
python3 clean_audio.py --input out/voice.wav --out out/voice_clean.wav

# 3) تفريغ + ترجمة (بأوقات دقيقة)
python3 transcribe.py --input out/voice_clean.wav --language ar --model small
```

## ليه بنعمل التنضيف قبل التفريغ؟

لأن النويز بيخلي Whisper يغلط في الكلمات. صوت نضيف = ترجمة أنضف.

## مستوى الصوت

بنستخدم `loudnorm` على -14 LUFS، وده المستوى اللي يوتيوب والريلز بيتعاملوا معاه
كويس. أعلى من كده بيخلي الفيديو يتقص، وأوطى بيبقى ضعيف على الموبايل.

## عن الأصوات العربية

Piper بيدعم لغات كتير. أول مرة نحتاج تعليق صوتي عربي، بنتأكد من الصوت المتاح
على المشروع، وننزّله مرة واحدة في `voices/`. بعد كده بيبقى ثابت ومجاني للأبد.
