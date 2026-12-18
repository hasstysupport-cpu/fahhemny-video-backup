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

- `audio/draft-1-earworm/` — تعليق المسودة الأولى «ليش تعلق أغنية في راسك طول اليوم؟»: `narration-algieba.wav` (52.02 ثانية)، `narration.txt` (نص التعليق كما قُرئ)، `narration.srt` (توقيت تقديري مبني على السكتات في الصوت، مش مطابق كلمة بكلمة).
- `audio/draft-2-embarrassing-moment/` — تعليق المسودة الثانية «ليش نتذكر المواقف المحرجة قبل النوم؟»: `narration-algieba.wav` (49.29 ثانية)، `narration.txt`، `narration.srt` بنفس الطريقة.
- الصوت: Gemini 3.8 Flash TTS بصوت Algieba، بنفس إعدادات `project/scripts/prepare.py` (24 kHz mono WAV، طلب واحد لكل حلقة).
