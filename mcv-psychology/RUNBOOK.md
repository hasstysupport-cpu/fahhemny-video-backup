# إنتاج وجدولة الشورتات

## الملفات

- CHANNEL.md يحدد أسلوب القناة ومواعيدها.
- episodes/ لملفات الحلقات الجديدة، وexamples/demo.json مثال للتجربة فقط.
- scripts/prepare.py يستدعي Gemini عبر curl ويحضّر الصوت وتوقيت المشاهد.
- src/index.tsx يرسم الفيديو في Remotion.
- vendor/youtube-agent-skill/ نسخة MIT من https://github.com/Jakeschincariol/youtube-agent-skill مع الترخيص. اقرأ مهارات yt-script وyt-package وyt-seo وyt-retention حسب الحاجة. أدواتها محلية ولا تنشر إلى يوتيوب.

## دورة الإنتاج

1. راجع CHANNEL.md وحالة YouTube Studio. اختر موضوعين غير مكررين وابحث عن مصادر موثوقة.
2. استخدم yt-script لصياغة الخطاف والسرد، وyt-package للعنوان والصورة، وyt-seo للوصف. يمكن تشغيل أدوات Python الموجودة في مجلد المهارات.
3. أنشئ ملف JSON مستقلًا لكل حلقة داخل episodes/، وفق examples/demo.json. الحقول المطلوبة title وdescription وsources (روابط حقيقية) وscenes (3–8 مشاهد). كل مشهد فيه headline وtext ويمكن إضافة visual بقيمة phone أو memory أو clock أو choice أو habit أو question.
4. ارفع كل ملف في **تعديل منفصل** إلى main لتشغيل GitHub Actions تلقائيًا. ينتج workflow باسم MCV psychology render ملف short.mp4 وmetadata.json في Actions Artifacts. لا تضع مفتاح API في الملفات.
5. راقب نجاح التشغيل، وحمّل الناتج وافحص الصوت والصورة والنص والتزامن. توقيت النصوص تقديري حسب طول المشاهد، وقد يحتاج مراجعة. ارفع الفيديو المكتمل إلى قناة يوتيوب المحددة في CHANNEL.md وجدوله. تجنّب تكرار الرفع بعد أي إعادة محاولة.
6. راجع YouTube Studio وأبلغ محمود بالرابط والموعد الفعلي. عند الفشل سجّل السبب ولا تدّع النشر.

## تشغيل محلي

يلزم Node 22 وPython 3 وcurl. من مجلد mcv-psychology شغّل npm ci، ثم اضبط GEMINI_API_KEY في البيئة المحلية بطريقة آمنة. انسخ الخط project_files/fonts/IBMPlexSansArabic-Bold.ttf من جذر المستودع إلى public/font.ttf بعد إنشاء public، ثم شغّل python3 scripts/prepare.py examples/demo.json وnpm run render. يحفظ الفيديو في out/short.mp4.

## ملاحظات التشغيل

تشغيل GitHub Actions يجهز الفيديو ويحفظه كملف مؤقت لمدة 7 أيام. الرفع والجدولة يقوم بهما وكيل المهمة من جلسة YouTube Studio المصرح بها. لا يوجد OAuth ليوتيوب داخل المستودع. إذا لزم تكامل API مستقل، خزّن بياناته في Secrets فقط وراجع الصلاحيات قبل استخدامه. لا تنشر حلقات examples.

## استخدام تسجيل جاهز
عند وجود تسجيل نهائي في `short for YouTube/audio/YYYY-MM-DD-N/narration-algieba.wav`، ضع اسم المجلد في recording وبصمة الملف في wavSha256. لا تُطلب خدمة الصوت عندئذ، ويتوقف التحضير عند اختلاف البصمة. راجع توقيت SRT بالسماع وأضف داخل كل مشهد lines، وهي أزواج من وقت البداية بالثواني من أول التسجيل والنص المطابق. يبدأ المشهد الأول من صفر. اضبط visual على الرسم المطلوب. تدعم الحلقات القديمة المسار السابق.
