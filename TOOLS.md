# جدول الأدوات

كل أداة هنا اتأكدت من وجودها ورخصتها وتاريخ آخر تحديث ليها من GitHub API
يوم **14 ديسمبر 2026**. الأرقام دي مش تقديرات.

الرخص: MIT / Apache-2.0 / GPL / BSD / MPL / Unlicense كلها رخص مفتوحة المصدر
بتسمح بالاستخدام التجاري. أي أداة رخصتها مختلفة أو فيها قيد، مكتوب جنبها بصراحة.

---

## 1) الأفكار والبحث والسكريبت (`Scripts/`)

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | الرابط |
|---|---|---|---|---|
| Ollama | بيشغّل موديلات لغوية على جهازك (كتابة سكريبت، أفكار، بحث). مجاني بالكامل، من غير إنترنت | MIT | 2026-12-13 | https://github.com/ollama/ollama |
| Trafilatura | بيسحب نص المقالات من صفحات الويب بشكل نظيف للبحث | Apache-2.0 | 2026-12-10 | https://github.com/adbar/trafilatura |
| SearXNG | محرك بحث تجميعي تشغّله بنفسك (اختياري، محتاج سيرفر) | AGPL-3.0 | 2026-12-12 | https://github.com/searxng/searxng |

## 2) الصوت (`Audio/`)

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | الرابط |
|---|---|---|---|---|
| faster-whisper | تفريغ الصوت لنص بأوقات دقيقة (نسخة أسرع من Whisper) | MIT | 2026-11-25 | https://github.com/SYSTRAN/faster-whisper |
| Whisper (الأصلي) | نفس الفكرة، المرجع الأصلي من OpenAI | MIT | 2026-08-31 | https://github.com/openai/whisper |
| whisper.cpp | نفس Whisper بس بلغة C++، بيشتغل على أجهزة ضعيفة | MIT | 2026-12-11 | https://github.com/ggml-org/whisper.cpp |
| WhisperX | تفريغ + وقت لكل كلمة + تحديد مين بيتكلم | BSD-2-Clause | 2026-11-21 | https://github.com/m-bain/whisperX |
| Piper | تعليق صوتي محلي سريع، من غير إنترنت ولا حساب | GPL-3.0 | 2026-12-13 | https://github.com/OHF-Voice/piper1-gpl |
| Kokoro | تعليق صوتي بجودة عالية (إنجليزي أساساً) | Apache-2.0 | 2025-08-06 | https://github.com/hexgrad/kokoro |
| DeepFilterNet | تخفيف نويز قوي للصوت | MIT / Apache-2.0 | 2026-11-06 | https://github.com/Rikorose/DeepFilterNet |
| Demucs | فصل الغنا عن الموسيقى، أو الكلام عن النويز | MIT | 2024-04-24 | https://github.com/facebookresearch/demucs |
| pyannote-audio | تحديد مين بيتكلم امتى (للمقابلات) | MIT | 2026-12-03 | https://github.com/pyannote/pyannote-audio |

ملاحظات بصراحة:
- **Demucs** مستودعه متوقف عن التحديث (آخر تحديث 2024) لكنه لسه شغال ورخصته MIT.
- **Coqui TTS** مستودع قوي (MPL-2.0) بس الشركة قفلت والشغل عليه بطيء، فمش معتمدين عليه كأساس.
- **Piper**: المشروع الأصلي `rhasspy/piper` بقى مؤرشف، والنسخة اللي بنستخدمها هي `OHF-Voice/piper1-gpl` وهي النشطة. أصواته بتغطي لغات كتير، وأول ما نحتاج صوت عربي هنتأكد من المتاح ونحفظه في `voices/`.
- **Kokoro** جودته عالية، بس دعمه للعربي مش مضمون. بنستخدمه للإنجليزي.

## 3) الصور (`Visuals/`)

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | الرابط |
|---|---|---|---|---|
| FLUX.1-schnell | توليد صور بجودة عالية على جهازك | Apache-2.0 | 2025-07-31 | https://github.com/black-forest-labs/flux |
| diffusers | المكتبة اللي بتشغّل موديلات الصور والفيديو | Apache-2.0 | 2026-12-14 | https://github.com/huggingface/diffusers |
| ComfyUI | واجهة رسومية لسير عمل توليد الصور | GPL-3.0 | 2026-12-14 | https://github.com/Comfy-Org/ComfyUI |
| Stable Diffusion WebUI | واجهة معروفة لتوليد الصور | AGPL-3.0 | 2026-03-02 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| rembg | شيل خلفية الصور بدقة | MIT | 2026-12-04 | https://github.com/danielgatis/rembg |
| Real-ESRGAN | تكبير الصور من غير ما تبهت | BSD-3-Clause | 2024-08-06 | https://github.com/xinntao/Real-ESRGAN |
| Upscayl | نفس فكرة التكبير بواجهة رسومية سهلة | AGPL-3.0 | 2026-12-12 | https://github.com/upscayl/upscayl |
| IOPaint | مسح عناصر من الصورة وإصلاح مكانها | Apache-2.0 | 2025-04-29 | https://github.com/Sanster/IOPaint |
| Pillow | قص وتكبير وضغط الصور برمجياً | MIT-CMU | 2026-12-14 | https://github.com/python-pillow/Pillow |
| ImageMagick | معالجة صور دفعة واحدة من سطر الأوامر | ImageMagick License | 2026-12-14 | https://github.com/ImageMagick/ImageMagick |

ملاحظات بصراحة:
- **Real-ESRGAN** آخر تحديث 2024 لكنه لسه أفضل حل مجاني للتكبير.
- **IOPaint** مستودعه مؤرشف (2025) لكنه شغال ورخصته Apache-2.0.
- **مهم:** مش كل موديلات الصور رخصتها مفتوحة. FLUX.1-schnell آمن تجارياً. موديلات
  SDXL من Stability ليها رخصة مختلفة (OpenRAIL) فيها قيود، فبنستخدمها بحذر
  ومش بنعتمد عليها في الشغل التجاري.

## 4) الفيديو (`Video_Automation/`)

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | الرابط |
|---|---|---|---|---|
| FFmpeg | محرك الفيديو الأساسي: قص، دمج، ترجمة، تحويل، ضغط | LGPL-2.1+ / GPL | 2026-12-14 | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج برمجي بـ Python (طبقات، حركة، نصوص) | MIT | 2026-08-26 | https://github.com/Zulko/moviepy |
| auto-editor | بيقص الأجزاء الساكنة أوتوماتيك من الفيديو | Unlicense | 2026-12-13 | https://github.com/WyattBlue/auto-editor |
| pysubs2 | تعديل ملفات الترجمة برمجياً | MIT | 2026-11-10 | https://github.com/tkarabela/pysubs2 |
| ffsubsync | تظبيط توقيت الترجمة مع الصوت أوتوماتيك | MIT | 2026-07-24 | https://github.com/smacke/ffsubsync |
| yt-dlp | تنزيل مواد مرجعية من الإنترنت (لو مسموح بيهم) | Unlicense | 2026-12-13 | https://github.com/yt-dlp/yt-dlp |

ملاحظة: **FFmpeg** رخصته LGPL في الأساس. بعض النسخ المبنية بتطلع GPL بسبب
مكونات إضافية. الاتنين مجانيين ومفتوحين، والفرق بيأثر على طريقة التوزيع بس.

---

## إزاي بنقرأ الجدول ده في مشروع جديد

بنبدأ من هنا. لو الأداة موجودة، بنستخدمها. لو مش موجودة، بنبحث عن الجديدة
ونضيفها للجدول بنفس الطريقة (اسم + رابط + رخصة + تاريخ). كده البحث مش بيتكرر.
