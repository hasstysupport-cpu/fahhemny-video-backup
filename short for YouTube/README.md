# Short for YouTube

مشروع قناة ليش؟ MCV. الحلقة المنشورة بعنوان «فتحت جوّالك ونسيت ليش؟» على https://youtu.be/Zuj-rfG6Fq4.

- video/MCV-Lesh-01.mp4 نسخة مضغوطة من الشورت المنشور، مدتها 66 ثانية. النسخة الأصلية محفوظة في ملفات المستخدم باسم MCV-Lesh-01.mp4.
- source/MCV-Lesh-Kit.zip حزمة الحلقة الأصلية، وفيها السكريبت والترجمة والصور وبيانات النشر. لا تحتوي على مشروع مونتاج أو كود Remotion الأصلي للحلقة.
- project/drafts/ السيناريوهان اللاحقان بصيغة JSON مع المراجع.
- project/CHANNEL.md وproject/RUNBOOK.md تعليمات وهوية القناة.
- project/src وproject/scripts كود إنتاج الحلقات اللاحقة. لا تمثل السورس الأصلي للحلقة المنشورة.
- project/vendor/youtube-agent-skill مهارات يوتيوب وترخيصها.
- workflow-reference.yml نسخة مرجعية من workflow. الملف الفعلي الذي يشغّل GitHub Actions موجود في /.github/workflows/mcv-psychology-render.yml ويستخدم مجلد /mcv-psychology في جذر المستودع.

المستودع عام. لا تضع مفاتيح API أو بيانات تسجيل الدخول ضمن الملفات.

## الصوت (audio/)

- الصوت بيتعمل تلقائيًا. أي ملف سيناريو جديد يوصل في `project/drafts/` أو `drafts/` أو `scenarios/` بيشغّل workflow «Lesh narration» (`.github/workflows/lesh-narration.yml`)، بيعمل التعليق بنفس إعدادات `project/scripts/prepare.py` — Gemini 3.8 Flash TTS، صوت Algieba، 24 kHz mono WAV، طلب واحد للحلقة — وبيحفظ في `audio/<اسم ملف السيناريو>/` ثلاث ملفات: `narration-algieba.wav` و`narration.txt` و`narration.srt`، وبيرفعهم لوحده. لو الصوت موجود بالفعل بيتخطاه من غير ما يستهلك كوتة.
- `audio/2026-12-18-1/` — «ليش تعلق أغنية في راسك طول اليوم؟» — 52.02 ثانية، 13 جملة في الترجمة.
- `audio/2026-12-18-2/` — «ليش نتذكر المواقف المحرجة قبل النوم؟» — 49.29 ثانية، 16 جملة.
- الترجمة موقوتة على السكتات الحقيقية في الصوت، فهي تقديرية ومش مطابقة كلمة بكلمة.
- الكود اللي بيعمل الصوت والترجمة: `scripts/narrate.py`.
