# قالب 2: تعليق صوتي وترجمة بس

بيتستخدم لما يكون عندنا فيديو مصوّر بالفعل، وعايزين صوت وترجمة بس.

---

```bash
cd Audio

# 1) تعليق صوتي
python3 tts_piper.py --text-file ../scripts/<الفكرة>.txt --voice voices/<الصوت>.onnx --out out/voice.wav

# 2) تنضيف
python3 clean_audio.py --input out/voice.wav --out out/voice_clean.wav

# 3) تفريغ + ترجمة
python3 transcribe.py --input out/voice_clean.wav --language ar --model small --words
```

## ملاحظات

- `--words` بيطلع ملف JSON فيه وقت كل كلمة. بنستخدمه لما نحتاج ترجمة كلمة كلمة
  (زي الفيديوهات اللي فيها كلام سريع).
- لو الترجمة مش متزامنة مع فيديو قديم، استخدم `ffsubsync`:
  ```bash
  ffsubsync video.mp4 -i subs.srt -o subs_synced.srt
  ```
- لو الملف اللي عندك تسجيل بصوتك، مش تعليق آلي، تخطّى الخطوة 1 واستخدم تسجيلك
  من الخطوة 2 على طول.
