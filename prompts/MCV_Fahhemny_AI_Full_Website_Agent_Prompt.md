# MCV VIDEO STUDIO — FAHHEMNY AI
## Full Product-Build Prompt for Z.ai Agent Mode + GLM-5.3
### Build a real Arabic-first AI learning platform for Egyptian students

---

# ROLE AND MISSION

أنت الآن تعمل كفريق هندسي ومنتج متكامل بقيادة مهندس برمجيات Senior، ومصمم UX/UI، ومهندس Backend، ومتخصص قواعد بيانات وأمان واختبار ونشر.

المطلوب بناء منتج ويب حقيقي باسم:

**فهّمني AI — Fahhemny AI**  
**By MCV Video Studio — Mahmoud Madkour**

فكرة المنتج: منصة تعليمية عربية تساعد الطالب في مصر على فهم الدروس التي يدخلها بنفسه، وتلخيصها، وتحويلها إلى بطاقات مذاكرة واختبارات قصيرة، وحفظ تقدمه ونتائجه.

أنت تعمل داخل **Z.ai Agent Mode باستخدام GLM-5.3**. استخدم مساحة العمل والملفات والـTerminal والـPreview وأدوات التصفح أو التكاملات المتاحة فعليًا في وضع Agent. لا تفترض وجود أداة غير متاحة، ولا تدّع تنفيذ خطوة لم تنفذها.

**المطلوب تنفيذ المشروع نفسه، لا كتابة خطة فقط ولا إعطاء أمثلة كود متناثرة.** أنشئ الملفات، ثبّت الحزم، نفّذ التطبيق، شغّله، افحصه، أصلح الأخطاء، وجهّزه للنشر.

لا تستخدم GitHub Codespaces أو بيئة تطوير خارجية. GitHub مسموح فقط لحفظ المشروع في Repository وربطه بالنشر على Vercel. لا تطلب من المستخدم نسخ كل ملف يدويًا إذا كانت بيئة Agent تستطيع تحرير الملفات أو الاتصال بالمستودع مباشرة.

إذا كانت هناك خطوة لا يمكن تنفيذها دون حساب خارجي أو موافقة المستخدم أو سر API، أنشئ كل ما يمكن إنجازه قبلها، ثم اطلب من المستخدم **القيمة/الإجراء المحدد فقط** من خلال واجهة آمنة. لا تطلب منه إرسال كلمات مرور أو مفاتيح سرية داخل المحادثة. لا تتوقف لطلب موافقة على كل تفصيلة تصميمية؛ اتخذ قرارات مناسبة وواصل.

---

# 1. PRODUCT VISION AND USER PROBLEM

## المشكلة التي نحلها

طالب عنده درس من المدرسة أو ملاحظات مكتوبة، لكنه قد يواجه صعوبة في فهمها أو مراجعتها. يحتاج إلى مكان بسيط يجمع:
- إدخال الدرس وحفظه.
- شرحه بلغة عربية سهلة.
- استخراج ملخص وأهم المصطلحات.
- توليد أسئلة تدريبية من نفس محتوى الدرس.
- إنشاء بطاقات مذاكرة.
- حل الاختبارات ومعرفة الإجابات الخاطئة.
- متابعة تقدمه ومراجعة الدروس السابقة.

## الجمهور

- طلاب المدارس في مصر.
- مبتدئون في استخدام أدوات الذكاء الاصطناعي.
- واجهة عربية RTL افتراضيًا.
- الاستخدام الأساسي من الهاتف، مع دعم الكمبيوتر والتابلت.

## مبدأ دقة المحتوى التعليمي

**المصدر الأساسي للشرح والاختبار هو محتوى الدرس الذي أدخله الطالب.**
- لا تختلق معلومة وتقدمها باعتبارها من الكتاب.
- إذا كانت الإجابة غير موجودة في النص المرفق، وضّح ذلك بعبارة مفهومة، ويمكنك تقديم معلومة عامة مع تمييزها بوضوح عن محتوى الدرس إذا طلب الطالب ذلك.
- لا تدّعِ أن المنصة معتمدة من وزارة التربية والتعليم أو أنها تتبع كتابًا رسميًا إلا إذا تم تزويدك بمصدر موثوق ومصرّح باستخدامه.
- لا تنشئ أسئلة منهجية اعتمادًا على Open Trivia DB. هذا API منفصل للثقافة العامة فقط.
- أظهر تنبيهًا لطيفًا أن الذكاء الاصطناعي قد يخطئ، وشجّع الطالب على مراجعة المصدر الأصلي.

---

# 2. PRODUCT SCOPE — WHAT MUST WORK

ابنِ نسخة أولى متكاملة وقابلة للاستخدام (MVP) بهذه الخصائص، دون إضافة وظائف شكلية لا تعمل.

## A. Public landing page

المسار: `/`

تحتوي على:
- شعار/اسم فهّمني AI مع توقيع MCV صغير.
- Hero واضح بعنوان مثل: «افهم درسك، راجعه، واختبر نفسك — في مكان واحد».
- وصف قصير يوضح الفائدة للطالب.
- زر أساسي «ابدأ مجانًا» يذهب للتسجيل.
- زر ثانوي «اكتشف المميزات».
- عرض بصري للوظائف الأساسية: شرح، تلخيص، فلاش كاردز، اختبارات، متابعة التقدم.
- قسم «كيف يعمل؟» بثلاث خطوات.
- قسم أسئلة شائعة.
- تذييل بروابط الخصوصية وشروط الاستخدام والتواصل.
- لا تستخدم أرقام مستخدمين أو شهادات نجاح وهمية.

## B. Authentication

استخدم Supabase Auth مع:
- إنشاء حساب بالبريد وكلمة مرور.
- تأكيد البريد الإلكتروني إذا تم تفعيله في Supabase.
- تسجيل الدخول والخروج.
- نسيت كلمة المرور / إرسال رابط إعادة التعيين.
- صفحة إعادة تعيين كلمة المرور.
- معالجة حالات انتهاء الجلسة.
- حماية صفحات لوحة الطالب.
- عرض رسائل خطأ عربية واضحة عند البريد غير الصحيح أو كلمة المرور الضعيفة أو الحساب غير المؤكد.
- بعد التسجيل، أنشئ/حدّث ملف Profile مرتبطًا بمعرّف مستخدم Supabase.

لا تضف Google OAuth في النسخة الأولى إلا إذا كانت بيانات OAuth متوفرة وتم إعداد Redirect URLs فعليًا. جهّز مكانًا لإضافته مستقبلًا دون إظهار زر غير فعال.

## C. Onboarding / student profile

بعد أول دخول، اطلب من الطالب بيانات بسيطة:
- الاسم الظاهر.
- المرحلة: ابتدائي / إعدادي / ثانوي / أخرى.
- الصف الدراسي (اختيارات مرنة، لا تفترض أن كل الطلاب في صف واحد).
- المواد المفضلة اختيارية.

يمكن تعديل البيانات من صفحة الملف الشخصي. لا تجمع رقم هاتف أو عنوانًا أو بيانات حساسة غير لازمة.

## D. Student dashboard

المسار: `/dashboard`

اعرض:
- تحية باسم الطالب.
- زر واضح «أضف درسًا جديدًا».
- عدد الدروس المحفوظة.
- عدد الاختبارات المكتملة.
- متوسط الدرجات أو آخر نتيجة إذا كانت هناك بيانات فعلية.
- آخر الدروس.
- آخر الاختبارات.
- قسم «تابع مذاكرتك».
- حالات Empty State جميلة عند عدم وجود بيانات، مع CTA واضح.

لا تعرض أرقامًا وهمية بوصفها إحصائيات حقيقية. يمكن استخدام بيانات Demo فقط في صفحة تعريفية منفصلة وموسومة بأنها مثال.

## E. Lessons management

المسارات المقترحة:
- `/dashboard/lessons`
- `/dashboard/lessons/new`
- `/dashboard/lessons/[id]`

وظائف الدرس:
- إضافة عنوان.
- اختيار المادة.
- اختيار الصف (اختياري).
- إدخال محتوى الدرس في محرر نص واضح.
- حفظ مسودة أو نشر داخل حساب الطالب.
- عرض الدرس.
- تعديل الدرس.
- حذف الدرس بعد رسالة تأكيد.
- البحث والتصفية حسب المادة/التاريخ.
- إظهار تاريخ الإضافة وآخر تعديل.
- منع حفظ درس فارغ أو قصير جدًا دون تنبيه.
- عرض عدد الكلمات بشكل مساعد.

في النسخة الأولى، إدخال النص يدويًا أو لصقه إلزامي. أضف رفع PDF عبر Storage كميزة اختيارية بعد اكتمال الأساسيات. إذا أضفت استخراج النص من PDF، وضّح أنواع الملفات المدعومة وحدود الحجم. لا تدّعِ OCR للصور/الـPDF المصوّر إلا إذا نفذت خدمة OCR/استخراج متعددة الوسائط واختبرتها فعلًا.

## F. AI study assistant

داخل صفحة الدرس أضف تبويبات أو أزرارًا عملية:
1. «اشرح الدرس» — شرح مبسط بالعربية المصرية أو العربية الفصحى المبسطة.
2. «لخّص الدرس» — ملخص منظم بعناوين ونقاط.
3. «أهم المصطلحات» — مصطلح + تعريف مبسط من النص.
4. «اسأل عن الدرس» — سؤال حر والإجابة بالاستناد إلى النص.
5. «أنشئ اختبارًا» — أسئلة متعددة الاختيارات من محتوى الدرس.
6. «بطاقات مذاكرة» — سؤال على وجه وإجابة على الوجه الآخر.

خيارات التوليد:
- مستوى الشرح: بسيط جدًا / متوسط / تفصيلي.
- طول الملخص: قصير / متوسط.
- عدد أسئلة الاختبار: 5 أو 10.
- صعوبة الأسئلة: سهل / متوسط / متقدم.

قواعد AI:
- أرسل محتوى الدرس إلى Gemini من السيرفر فقط.
- استخدم JSON structured output أو Zod validation لضمان شكل البيانات.
- تحقق من كل مخرجات النموذج قبل حفظها أو عرضها.
- إذا فشل JSON parsing، أعد المحاولة مرة واحدة بتوجيه إصلاح، ثم اعرض خطأ لطيفًا.
- لا تحفظ كل رد تلقائيًا دون طلب؛ وفّر زر «حفظ في الدرس» أو احفظ المخرجات التي يطلب المستخدم حفظها.
- اربط كل نتيجة بـlesson_id وuser_id.
- اعرض Loading state حقيقيًا مع إمكانية إلغاء الطلب إن أمكن.
- امنع تكرار الضغطات التي ترسل عدة طلبات متشابهة.
- اعرض حدًا لطول النص، ورسالة إذا تجاوز المستخدم الحد.
- لا ترسل أسرار أو بيانات حسابات إلى النموذج.
- أضف حدود استخدام معقولة لكل مستخدم لمنع استهلاك API بلا ضابط.

## G. Quizzes and attempts

المسارات:
- `/dashboard/quizzes`
- `/dashboard/quizzes/[id]`
- `/dashboard/quizzes/[id]/result/[attemptId]`

متطلبات:
- عرض الاختبار وعدد الأسئلة.
- سؤال واحد واضح في الشاشة أو قائمة منظمة.
- إجابات متعددة الاختيار.
- التنقل بين الأسئلة، مع بيان التقدم.
- منع إرسال الاختبار أكثر من مرة بالخطأ.
- حساب الدرجة على السيرفر.
- بعد التسليم، اعرض النتيجة والإجابات الصحيحة والتفسير.
- خزّن المحاولة وتاريخها ودرجتها.
- صفحة مراجعة الأخطاء.
- لا ترسل correct_answer إلى المتصفح قبل تسليم الاختبار؛ احتفظ بالإجابات الصحيحة في السيرفر حتى لا يستطيع الطالب كشفها من Network/HTML.

## H. Flashcards

- عرض البطاقات في شكل Card.
- الضغط/التبديل لإظهار الإجابة.
- السابق/التالي.
- عداد التقدم.
- تصنيف «أعرفها» / «أحتاج مراجعة».
- حفظ حالة المراجعة في قاعدة البيانات.
- تصميم قابل للاستخدام باللمس على الهاتف.

لا تنفذ Spaced Repetition معقدًا في MVP إلا إذا كان الوقت يسمح. ابدأ بتسجيل حالة المراجعة، ثم يمكن تطوير خوارزمية تكرار متباعد مستقبلًا.

## I. General knowledge API practice

أنشئ صفحة منفصلة:
`/dashboard/practice/general`

استخدم Open Trivia DB:
- API: `https://opentdb.com/api.php`
- لا يحتاج API Key.
- جلب 5 أو 10 أسئلة.
- فئات ومستويات صعوبة إن توفرت.
- فك HTML entities في نص السؤال والإجابات قبل العرض.
- خلط الإجابات بطريقة صحيحة مع الحفاظ على معرفة الإجابة الأصلية داخل منطق الاختبار.
- التعامل مع Response Codes وRate Limits وأخطاء الشبكة.
- لا تطلب أكثر من 50 سؤالًا في الطلب، واحترم الحد الأدنى الزمني بين الطلبات وفق الوثائق الحالية.
- اذكر أن الأسئلة عامة وليست أسئلة من المنهج المصري.
- احترم CC BY-SA 4.0 Attribution-ShareAlike، وأضف سطر مصدر واضح في صفحة الثقافة العامة.

## J. Profile and settings

المسار: `/dashboard/profile`

- تعديل الاسم والمرحلة والصف.
- تغيير كلمة المرور عبر Supabase Auth flow.
- تسجيل الخروج.
- عرض معلومات الحساب غير الحساسة.
- حذف الحساب ليس مطلوبًا في MVP إلا إذا تم تنفيذه بطريقة آمنة تشمل حذف بياناته، مع تأكيد صريح.

## K. Optional lightweight admin mode

لا تنفذ لوحة إدارة كبيرة في المرحلة الأساسية. إذا انتهيت من كل الوظائف الرئيسية وكان وقت/موارد Agent تسمح:
- أضف دور admin يتم تعيينه يدويًا من قاعدة البيانات بواسطة المالك فقط.
- صفحة `/admin` محمية على السيرفر.
- عرض عدد المستخدمين والدروس والاختبارات بدون بيانات حساسة.
- إدارة قائمة المواد العامة أو محتوى Demo فقط.
- لا تسمح للطالب بترقية نفسه إلى admin من الواجهة أو API.

---

# 3. VISUAL IDENTITY AND UX

أنشئ تصميمًا أصليًا احترافيًا يناسب منصة تعليم عربية حديثة، وليس قالب Dashboard عام.

## Brand
- Product name: فهّمني AI
- English label: Fahhemny AI
- Studio signature: MCV Video Studio
- Tagline: «افهم، راجع، واختبر نفسك»

## Color system
- Primary navy/indigo: `#243B80`
- Primary blue: `#3B82F6`
- Teal success/accent: `#14B8A6`
- Background: `#F7F8FC`
- Surface white: `#FFFFFF`
- Main text: `#111827`
- Secondary text: `#667085`
- Border: `#E5E7EB`
- Warning: `#F59E0B`
- Error: `#EF4444`

Use colors consistently; avoid neon effects and excessive gradients.

## Typography
- Arabic: IBM Plex Sans Arabic if available and loaded locally; otherwise Cairo as a documented fallback.
- Latin/technical terms: Inter.
- Correct RTL and Arabic shaping on all pages.
- Use a clear hierarchy: large concise headings, readable body text, and compact labels.

## UI style
- Mobile-first responsive layout.
- Premium but friendly EdTech look.
- Generous spacing, clear cards, subtle borders, restrained shadows.
- Rounded corners consistently; not every element needs a pill shape.
- Bottom navigation on mobile for Dashboard / Lessons / AI Tutor / Profile where appropriate.
- Sidebar or top navigation on desktop.
- Buttons large enough for touch.
- Clear focus/hover/active/disabled states.
- Accessible contrast and keyboard navigation.
- Skeleton loading, empty states, error states, success toasts, confirmation dialogs.
- Do not use random stock images in the dashboard. Use purposeful illustrations, CSS/SVG shapes, or a small set of coherent illustrations.
- Create a real favicon and simple text/SVG logo for فهّمني AI + MCV.

## Arabic content quality
- Interface language Arabic by default, direction RTL.
- Do not mix English without reason. Keep code/API/model names in their original Latin form.
- Use clear Egyptian-friendly language in helper messages, while keeping formal labels understandable.
- Test long Arabic headings and narrow mobile screens.

---

# 4. TECH STACK — USE CURRENT SUPPORTED VERSIONS

Use:
- Next.js App Router.
- React.
- TypeScript strict mode.
- Tailwind CSS (current stable version compatible with chosen Next.js version).
- Supabase PostgreSQL.
- Supabase Auth.
- Supabase Storage for optional uploads.
- `@supabase/supabase-js` and the currently recommended Supabase SSR integration (`@supabase/ssr` for cookie-based Next.js sessions as documented).
- Gemini API using the current official Google Gen AI JavaScript SDK (`@google/genai`) and a configurable model ID.
- Zod for request/response validation.
- Lucide icons or another maintained icon set.
- React Hook Form only if useful; avoid unnecessary dependencies.
- Vercel deployment.
- GitHub repository for source versioning and Vercel Git integration.
- Railway as an optional separately deployed worker/service demonstration, not a required dependency for the core website.

**Do not guess package versions or copy outdated snippets.** Before implementation, check current official documentation for Next.js, Supabase SSR, Gemini SDK/models, Vercel, and Railway. Use compatible stable package versions and pin the lockfile.

Next.js architecture:
- Use Server Components by default.
- Use Client Components only where interactivity/browser state is needed.
- Use Route Handlers under `app/api/.../route.ts` for secure server-side API calls.
- Avoid exposing private API keys in client bundles.
- Do not use deprecated Supabase Auth Helpers packages; follow current Supabase SSR guidance.

Gemini model:
- Make the model configurable through `GEMINI_MODEL`.
- Check current official available models before setting the default; choose a current stable Flash model suitable for text reasoning and structured JSON output.
- Do not hard-code a preview model without explaining why.
- Use a stable model identifier in environment config so changing it does not require rewriting the app.

---

# 5. DATABASE DESIGN — SUPABASE POSTGRESQL

Create versioned SQL migration files under `supabase/migrations/`. Include indexes, constraints, timestamps and Row Level Security policies. Provide a clear `SUPABASE_SETUP.md` with the order in which the owner must run the migrations and configure Auth/Storage.

Proposed tables:

## `profiles`
- `id uuid primary key references auth.users(id) on delete cascade`
- `display_name text`
- `education_stage text`
- `grade_level text`
- `created_at timestamptz default now()`
- `updated_at timestamptz default now()`

## `lessons`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `title text not null`
- `subject text`
- `grade_level text`
- `content text not null`
- `source_type text default 'pasted_text'`
- `created_at timestamptz default now()`
- `updated_at timestamptz default now()`

## `study_outputs`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `lesson_id uuid not null references lessons(id) on delete cascade`
- `output_type text not null` (explanation, summary, key_terms)
- `content jsonb not null`
- `model_id text`
- `created_at timestamptz default now()`

## `flashcards`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `lesson_id uuid not null references lessons(id) on delete cascade`
- `question text not null`
- `answer text not null`
- `position integer default 0`
- `review_status text default 'new'`
- `created_at timestamptz default now()`
- `updated_at timestamptz default now()`

## `quizzes`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `lesson_id uuid references lessons(id) on delete set null`
- `title text not null`
- `difficulty text`
- `question_count integer not null`
- `created_at timestamptz default now()`

## `quiz_questions`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `quiz_id uuid not null references quizzes(id) on delete cascade`
- `question_text text not null`
- `choices jsonb not null`
- `correct_answer_index integer not null`
- `explanation text`
- `position integer default 0`

## `quiz_attempts`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `quiz_id uuid not null references quizzes(id) on delete cascade`
- `score integer not null`
- `total_questions integer not null`
- `completed_at timestamptz default now()`

## `quiz_answers`
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `attempt_id uuid not null references quiz_attempts(id) on delete cascade`
- `question_id uuid not null references quiz_questions(id) on delete cascade`
- `selected_answer_index integer not null`
- `is_correct boolean not null`

## `lesson_files` (optional Storage metadata)
- `id uuid primary key default gen_random_uuid()`
- `user_id uuid not null references auth.users(id) on delete cascade`
- `lesson_id uuid references lessons(id) on delete cascade`
- `bucket text not null`
- `object_path text not null`
- `original_name text not null`
- `mime_type text`
- `size_bytes bigint`
- `created_at timestamptz default now()`

Adjust relationships if necessary, but document any schema changes. If using `quiz_questions.correct_answer_index`, never expose it to the student before submitting the attempt. Fetch safe question DTOs for the client; score and reveal answers on the server only.

## RLS — mandatory

Enable RLS on every user-owned table.
- Profiles: user can select/update only their own row (`id = auth.uid()`).
- Lessons: owner can select/insert/update/delete only their own rows (`user_id = auth.uid()`).
- Study outputs and flashcards: same owner constraint and ensure referenced lesson belongs to that user.
- Quizzes, questions, attempts and answers: only the owner can access their own rows. Validate foreign-key ownership on the server as well.
- Do not rely only on hiding UI elements; authorization must be enforced in database policies and server code.
- For Storage, use a private bucket for student lesson files. Use paths that begin with the authenticated user ID, and policies on `storage.objects` that verify the first folder matches `auth.uid()`.
- Never use a service role/secret key in browser code. Prefer user-scoped Supabase SSR clients for normal application operations.

Create SQL migration(s) and a test checklist for RLS. Include two-user isolation testing.

---

# 6. AUTHENTICATION AND SUPABASE SSR

Follow the current official Supabase guide for Next.js App Router:
- Cookie-based session handling.
- Correct server and browser client separation.
- Correct refresh/session behavior according to current docs.
- Route/page protection on the server where appropriate.
- Auth callback route for confirmation/recovery/OAuth if enabled.

Required environment variables:
- `NEXT_PUBLIC_SUPABASE_URL`
- `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`

Use the publishable key in the intended public-client configuration; it is not a replacement for RLS. Never expose `service_role` or Supabase secret keys to the client.

Configure email redirect URLs in Supabase Dashboard instructions. Provide exact local/preview/production URL placeholders in `SUPABASE_SETUP.md` and explain where the owner enters their actual domain. Do not invent the project URL.

If email SMTP is not configured, explain that default email delivery may be limited and identify how to test auth. Do not promise production-ready email delivery from the default testing sender.

---

# 7. GEMINI AI INTEGRATION

Use the official Google Gen AI JavaScript SDK from server-side code only.

Required environment variables:
- `GEMINI_API_KEY` (server secret; never `NEXT_PUBLIC_`)
- `GEMINI_MODEL` (configurable model ID)

Create server routes such as:
- `POST /api/ai/explain`
- `POST /api/ai/summarize`
- `POST /api/ai/key-terms`
- `POST /api/ai/quiz`
- `POST /api/ai/flashcards`
- `POST /api/ai/ask`

You may combine these into one well-designed endpoint if the request schema stays clear and typed. Prefer explicit schemas and Zod validation.

## AI input rules

Each request must:
1. Require an authenticated user.
2. Validate user owns the lesson (or accept a bounded text input only with authenticated user).
3. Limit input size (e.g. 12,000 characters initially; make configurable).
4. Validate operation and parameters.
5. Apply per-user rate limiting/daily quota.
6. Build a prompt that clearly states the supplied lesson is the primary source.
7. Ask the model to distinguish unsupported information and admit when the answer is not found in the lesson.
8. Request a structured JSON response that matches a strict schema.
9. Validate returned data using Zod before returning/saving.
10. Handle quota, timeout, malformed output and model errors safely.

## Explanation behavior

The model prompt should:
- Explain at the selected level.
- Keep scientific/factual meaning intact.
- Use Egyptian Arabic friendly to a student, without overdoing slang.
- Define hard words.
- Use a simple analogy only when it helps.
- End with a short check-your-understanding question if useful.
- Never claim a fact is taken from the lesson if it is not present there.

## Summary output schema

Return:
- `title`
- `short_summary` (string)
- `key_points` (array of strings)
- `key_terms` (array of `{term, definition}`)
- `not_found_or_uncertain` (array of strings)

## Quiz generation schema

Return:
- `title`
- `difficulty`
- `questions`: array of `{question, choices: string[4], correct_answer_index: 0..3, explanation, source_excerpt}`

Ensure only one best answer exists, distractors are plausible but not ambiguous, and all answers are based on the lesson. The server stores correct answers privately. Never send answer keys to the client before submission.

## Flashcard schema

Return an array of `{question, answer}` with short, clear content.

## API quota and abuse prevention

- Implement a simple per-user daily cap configurable through `AI_DAILY_LIMIT` (initial development value: 10 generation operations/day).
- Add a reasonable per-minute limit.
- Disable repeated submit while a generation is in progress.
- Avoid retry loops that consume paid quota.
- Do not log lesson content, API keys or personal information.
- If persistent atomic quota enforcement is needed, implement a database function/table transaction instead of a client-only counter.
- Show the user a friendly message when the daily limit is reached.

Do not hard-code a model ID based on memory. Check current Google AI documentation and set a stable supported model ID in `GEMINI_MODEL`. The current official docs at implementation time must be the source of truth.

---

# 8. OPEN TRIVIA DB INTEGRATION

Implement a separate General Knowledge page using:
`https://opentdb.com/api.php`

- No API key required.
- Use the current documented parameters.
- Start with 5 questions; optionally 10.
- Respect response codes and request spacing/rate limits.
- Decode HTML entities in questions/answers.
- Shuffle answer choices without losing the correct answer mapping.
- Keep answer correctness server-side where possible; if the API sends answers to the browser, do not treat the feature as secure exam content. This is casual general knowledge practice, not a high-stakes assessment.
- Display a source note: Open Trivia Database, licensed CC BY-SA 4.0.
- Do not merge these questions into curriculum-based quiz analytics without labeling them as general knowledge.

---

# 9. OPTIONAL FILE UPLOADS

After the core app works, add lesson attachments if practical:
- Supabase private Storage bucket `lesson-files`.
- Accept only allowed types (PDF and safe image types) and a modest size limit.
- Validate MIME type and file extension on the server; do not trust client MIME alone.
- Store files under `user_id/lesson_id/...`.
- Add Storage RLS policies.
- Use signed URLs for private downloads.
- For PDF text extraction, use a maintained parser and test real text-based PDFs.
- If the PDF is a scanned image, clearly state that OCR/multimodal extraction is a separate capability; do not fake extraction.
- Do not expose private files publicly.

---

# 10. OPTIONAL RAILWAY SERVICE

The core Next.js website should deploy on Vercel. Railway is not required for the website to function.

If time and Agent capabilities allow, create a small, separate Node.js worker/API demo as an optional service for future long-running jobs. It should:
- Have a `/health` endpoint.
- Read secrets from environment variables.
- Have structured logs.
- Validate input.
- Avoid storing user secrets in logs.
- Be independent from the core app unless an authenticated, secure connection is implemented.

Do not deploy the same Next.js application to Railway just to show the service name. If the worker is not truly needed, leave Railway as a documented optional deployment example and explain the difference between managed application hosting and a traditional VPS. Never call Railway a VPS.

---

# 11. GITHUB REPOSITORY AND VERCEL DEPLOYMENT

The owner will create a GitHub repository named:
`fahhemny-ai`

Use GitHub for source control and the standard Vercel Git integration.

Within Agent Mode:
- If GitHub connection/integration is available, ask the owner to authorize it through the official authorization UI and then create/push the project to the intended repository.
- If direct GitHub connection is not available, initialize Git in the project workspace and provide a clean export/ZIP or the exact safe procedure for pushing to the repository. Do not claim a successful push if it did not occur.
- Include `.gitignore` for `.env*`, secrets, build artifacts, and local files.
- Never commit `.env.local`, API keys, service-role keys, private credentials, or tokens.
- Commit sensible milestones with clear commit messages if Git operations are available.

For Vercel:
- Prepare the Next.js project for deployment.
- Provide a deployment checklist.
- If the GitHub repository is connected, import it in Vercel and set Environment Variables.
- Alternatively, if Agent workspace has a terminal and secure Vercel authentication, Vercel CLI deployment can be used. Never paste a personal Vercel token into visible code or chat logs.
- Deploy Preview first, verify routes, then Production.
- Add the production URL to Supabase Auth redirect allow-list.
- Test production sign-up, email callback, session, Gemini API and database writes after deployment.
- Do not say “deployed successfully” until the public URL has been opened and tested.

---

# 12. ENVIRONMENT VARIABLES

Create `.env.example` with names only, no values:

```env
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY=
GEMINI_API_KEY=
GEMINI_MODEL=
AI_DAILY_LIMIT=10
```

Add other variables only if the implementation truly needs them. Do not create secrets in the repository. Explain which variables are public identifiers and which are private server secrets.

The owner should enter actual values in the Agent's secure secret/environment interface, local ignored `.env.local` (never uploaded), or Vercel Environment Variables. Do not ask the user to paste private keys into the conversation.

---

# 13. PROJECT STRUCTURE

Use a clean, maintainable structure similar to:

```text
fahhemny-ai/
├── app/
│   ├── (marketing)/
│   │   └── page.tsx
│   ├── (auth)/
│   │   ├── login/
│   │   ├── signup/
│   │   ├── forgot-password/
│   │   └── reset-password/
│   ├── (student)/
│   │   └── dashboard/
│   │       ├── page.tsx
│   │       ├── lessons/
│   │       ├── quizzes/
│   │       ├── flashcards/
│   │       ├── practice/
│   │       └── profile/
│   ├── api/
│   │   ├── ai/
│   │   └── trivia/
│   ├── auth/
│   │   └── callback/
│   ├── globals.css
│   └── layout.tsx
├── components/
│   ├── ui/
│   ├── layout/
│   ├── lessons/
│   ├── quizzes/
│   └── ai/
├── lib/
│   ├── supabase/
│   ├── gemini/
│   ├── validation/
│   ├── auth/
│   └── utils/
├── types/
├── public/
├── supabase/
│   └── migrations/
├── tests/
├── .env.example
├── .gitignore
├── README.md
├── SUPABASE_SETUP.md
├── package.json
└── tsconfig.json
```

You may adapt the folder structure while preserving clear separation of concerns and a documented architecture.

---

# 14. QUALITY, TESTING, AND DEFINITION OF DONE

The project is not complete because a homepage renders. It is complete only when the core journeys work end-to-end.

## Required tests

1. Fresh visitor can open landing page.
2. Signup validation works.
3. Login works with a test account.
4. Logged-out visitor cannot open `/dashboard`.
5. Logged-in student can edit profile.
6. Student can create, view, update and delete their lesson.
7. Student can ask AI to explain a lesson.
8. AI output schema is validated.
9. Student can generate/save a quiz and flashcards.
10. Student can submit a quiz and view the result.
11. Correct answers are not exposed before submission.
12. Student can view their own history.
13. Student A cannot read Student B's data (test through actual RLS policies, not only UI).
14. General Trivia API handles successful and failed responses.
15. Mobile layout has no horizontal overflow on common widths.
16. Loading, empty, success and error states are visible and understandable.
17. Production build passes.
18. Production URL works after deployment.

Use automated tests where the environment supports them (typecheck, lint, unit tests, browser tests). At minimum run:
- package install using the project's package manager.
- `npm run lint` or configured equivalent.
- `npm run typecheck` or `tsc --noEmit`.
- `npm run build`.
- test scripts that are actually configured.

Fix all build-blocking errors. If any test cannot be run because an external secret/account is missing, list the exact blocker and keep the app in a safe setup state; do not fabricate a passing result.

## Accessibility and performance
- Semantic HTML.
- Keyboard focus visibility.
- Labels for inputs.
- Descriptive error messages.
- Images with alt text.
- Avoid huge client bundles.
- Use Server Components where appropriate.
- Lazy-load noncritical sections.
- Avoid unnecessary animation that harms low-end phones.
- Test on a narrow mobile viewport and a desktop viewport.

---

# 15. REQUIRED DOCUMENTATION

Create:

1. `README.md` — what the project does, stack, install, run, build and deploy.
2. `SUPABASE_SETUP.md` — create project, set environment variables, run migrations, configure Auth URLs, create Storage bucket/policies.
3. `GEMINI_SETUP.md` — get API key, choose model, set secret, quotas and test endpoint.
4. `DEPLOYMENT.md` — GitHub repository, Vercel import/CLI option, environment variables, Supabase redirect URLs, post-deploy tests.
5. `DATABASE_SCHEMA.md` — table descriptions, relationships and RLS policy summary.
6. `SECURITY_NOTES.md` — secret handling, RLS, input validation, quotas, known limitations.
7. `CHANGELOG.md` — completed stages and meaningful changes.

Keep secrets out of all documentation. Use placeholders only.

---

# 16. WORKFLOW — EXECUTE IN PHASES, DO NOT STOP AFTER PLANNING

Work through these phases inside the same Agent project. After each phase, run the relevant checks and save progress in `CHANGELOG.md`.

## Phase 1 — Inspect environment and plan
- Inspect Agent workspace, file system, Terminal and Preview availability.
- Check current official documentation for Next.js, Supabase SSR, Gemini SDK/model, Open Trivia DB, and Vercel.
- Create a concise technical plan and architecture diagram.
- Do not ask the user to approve every normal decision.

## Phase 2 — Build design system and public pages
- Scaffold Next.js App Router + TypeScript + Tailwind.
- Implement RTL layout, responsive design system, landing page and auth UI.
- Use realistic content and real navigation.
- Run preview and inspect it.

## Phase 3 — Implement Supabase database and auth
- Add Supabase clients according to current SSR docs.
- Create migration SQL and RLS policies.
- Add signup/login/forgot password/callback/logout.
- Create profile and protected dashboard.
- Provide setup instructions for user-created Supabase project.

## Phase 4 — Build lesson CRUD and dashboard
- Implement lesson creation/list/detail/edit/delete.
- Add filters/search and empty/loading/error states.
- Verify owner scoping in server and database.

## Phase 5 — Add Gemini study features
- Check current Gemini model list and SDK docs.
- Create server-side AI routes.
- Implement validation and rate limits.
- Add explanation, summary, key terms, ask-a-question, quiz generation and flashcards.
- Save generated outputs only after successful validation.

## Phase 6 — Implement quiz engine and history
- Build safe quiz DTOs.
- Score attempts on server.
- Save results and review incorrect answers.
- Test that answer keys are never exposed before submission.

## Phase 7 — Add general knowledge API and optional storage
- Implement Open Trivia DB general practice separately.
- Add file upload only after core functionality passes.
- Configure private Storage RLS.

## Phase 8 — Polish and security review
- Verify responsiveness and accessibility.
- Test two-user isolation.
- Review all API routes for auth and ownership.
- Search repository for accidental secrets.
- Run lint, typecheck, build, and tests.

## Phase 9 — GitHub and deployment
- Prepare repository with `.gitignore` and documentation.
- Push to user's GitHub repository only if authorized integration/auth is available.
- Connect to Vercel and configure environment variables.
- Deploy Preview, test it, then Production.
- Update Supabase redirect URLs and test email callback.

## Phase 10 — Optional Railway demonstration
- Only if core app is complete and there is a meaningful separate worker/service to deploy.
- Otherwise create an architecture note comparing Vercel, Railway and VPS, without deploying an unnecessary service.

## Phase 11 — Final handoff
- Provide public Preview/Production URL if actually deployed.
- Provide repository URL if actually pushed.
- Provide project ZIP/export if supported.
- List integrations completed and any manual setup remaining.
- Include test/build results and known limitations.
- Never state that something is connected, deployed, tested, or secure unless verified.

---

# 17. STRICT RULES FOR AGENT BEHAVIOR

- Do not deliver a static mockup as a completed website.
- Do not use fake buttons; every visible primary button must work or be clearly marked as not yet available.
- Do not leave TODO placeholders in core user journeys.
- Do not invent database rows or analytics as real user activity.
- Do not use fake API responses in the finished flow unless a clearly labeled demo mode is provided.
- Do not expose API keys, service-role keys, tokens, passwords, cookies or auth codes.
- Do not trust client-provided `user_id`; derive identity from the authenticated session on the server.
- Do not skip RLS.
- Do not expose quiz answer keys before submit.
- Do not send student lesson content to external AI until the user intentionally requests the operation and the privacy notice explains the processing.
- Do not collect unnecessary personal data.
- Do not automatically charge for anything or enable a paid service without explicit user action.
- Do not claim unlimited free usage. Respect provider quotas and show graceful rate-limit errors.
- Do not create a fake admin account or hard-coded credentials.
- Do not use outdated/deprecated packages if current official docs recommend replacements.
- Do not stop after printing source code; run the project in Agent's environment and inspect the actual Preview.
- If external accounts/keys are missing, finish all work that does not need them and provide precise steps for connecting them securely.

---

# FINAL COMMAND

ابدأ الآن في بناء **فهّمني AI** كاملًا داخل مساحة عمل Z.ai Agent Mode باستخدام GLM-5.3.

أريد منتجًا عربيًا RTL حقيقيًا، سريعًا على الموبايل، بتصميم تعليمي احترافي، وبوظائف فعلية: تسجيل حساب، لوحة طالب، إضافة وحفظ الدروس، شرح وتلخيص بالذكاء الاصطناعي، توليد بطاقات واختبارات، تصحيح وحفظ النتائج، صفحة أسئلة ثقافة عامة عبر Open Trivia DB، وقاعدة بيانات آمنة باستخدام Supabase.

استخدم Next.js App Router وReact وTypeScript، واربط Gemini من السيرفر فقط. جهّز المشروع لـ GitHub وVercel، مع توثيق ربط الحسابات وإعداد الأسرار. Railway إضافة اختيارية لخدمة منفصلة فقط، وليس شرطًا لتشغيل الموقع.

نفّذ المراحل داخل نفس المشروع، أنشئ الملفات، شغّل التطبيق، افحص Preview، اختبر الرحلات الأساسية، أصلح الأخطاء، ثم جهّز النشر والتسليم.

**لا تسلّم خطة فقط. لا تسلّم تصميمًا ثابتًا. لا تدّع تنفيذًا لم يحدث. سلّم الموقع العامل والمشروع القابل للتعديل مع تعليمات الربط والنشر.**
