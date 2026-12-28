# مركز المحتوى — أداة إدارة السوشيال ميديا والمحتوى

> **الحالة:** تصميم أولي (الإصدار الأول) مستني مراجعة وموافقة أحمد. مفيش تنفيذ ولا نشر معتمد لحد دلوقتي.
>
> **Status:** Initial design (v1), awaiting Ahmed's review and approval. No implementation or deployment has been approved.

**مركز المحتوى** (اسم مؤقت) أداة واحدة شاملة لإدارة السوشيال ميديا والمحتوى **لأكتر من براند**، زي **نمدار** و**توتي ستور** وعملاء تانيين. بتغطي دورة الشغل كلها: البراندات والحسابات، التخطيط والتقويم، إنتاج المحتوى وتكييفه لكل منصة، المراجعة والاعتماد والجدولة، التعليقات والرسائل، والتحليلات.

**إنتاج المحتوى وحدة واحدة جوه الأداة، مش الأداة كلها.** التصميم الأول («مصنع البروبجاندا») كان مناسب لمهمة فيديو واحدة بشخصيات، فاتحفظ هنا كوحدة إنتاج محتوى متقدمة مؤجّلة (شوف [الوحدة اللاحقة](#الوحدة-اللاحقة-إنتاج-المحتوى-المتقدم-مصنع-البروبجاندا)).

---

## الفكرة العامة

- **مستخدم واحد في النسخة الأولى:** أحمد، وهو اللي بيعتمد أي نشر أو رد أو تعديل حساب أو إجراء إعلاني.
- **عزل صارم بين البراندات:** كل براند ليه لون وشارة ثابتين، وحساباته ومكتبته وكتالوجه وخطته ورسائله وتحليلاته منفصلة. الانتقال لبراند تاني باختيار صريح بس.
- **كل حاجة مسودة لحد موافقة أحمد:** منشور، رد، رسالة، تعديل بيانات حساب، أو إجراء إعلاني.
- **مكان شغل واحد:** لوحة اليوم بتفتح أي عنصر في لوحة جانبية من غير تنقل بين صفحات كتير.
- **من غير مبالغة في الإمكانيات:** كل إجراء مكتوب جنبه طريقته (واجهة رسمية / بمساعدة المتصفح / خطوة يدوية)، والحالة «منشور» ما بتظهرش غير بعد التأكد.
- **واجهة عربية RTL** مع دعم إنجليزي، على الديسكتوب والموبايل.

## الوحدات

| # | الوحدة | في النسخة الأولى | الشاشة |
|---|---|---|---|
| ٠١ | لوحة اليوم | نظرة لكل البراندات: مستني اعتماد، مجدول النهارده، رسائل محتاجة رد، تنبيهات | [الشاشة](design/screens/01-today-dashboard-v1.png) |
| ٠٢ | البراندات والحسابات وصحتها | بطاقة البراند، الحسابات بمعرّفاتها الرسمية، فحص الحسابات واقتراح التعديل كمسودة | [الشاشة](design/screens/02-brands-accounts-v3.png) |
| ٠٣ | خطة المحتوى والتقويم | تقويم أسبوعي بألوان البراندات، الحملات، جلسة تجهيز الأسبوع، أفكار مرتبة | [الشاشة](design/screens/03-content-plan-calendar-v1.png) |
| ٠٤ | إنتاج المحتوى وتكييفه | طلب ← ملخص ← خطافات وأغلفة ← تصميم ← تكييف لكل منصة ← فحص | [الشاشة](design/screens/04-production-adaptation-v3.png) |
| ٠٥ | المراجعة والاعتماد والجدولة | معاينة لكل منصة، قائمة الإيقاف، عرض الهوية اللي هتنشر، الجدولة، الإصدارات | [الشاشة](design/screens/05-review-approval-scheduling-v1.png) |
| ٠٦ | صندوق الوارد | تعليقات ورسائل فيسبوك وإنستجرام وواتساب بيزنس، تصنيف، ردود مقترحة كمسودات | [الشاشة](design/screens/06-inbox-v1.png) |
| ٠٧ | التحليلات | مؤشرات لكل براند، أفضل وأسوأ المنشورات، تقرير أسبوعي | [الشاشة](design/screens/07-analytics-v1.png) |
| — | مكتبة الوسائط · الكتالوج والعروض · الإعلانات · سجل النشاط | موجودة في القائمة الجانبية، وشاشاتها لسه محتاجة تصميم في الجولة الجاية | — |

**المنصات في النسخة الأولى:** نشر وجدولة على فيسبوك وإنستجرام بعد الاعتماد، وواتساب بيزنس للرسائل كمسودات. تيك توك ويوتيوب ولينكدإن: تجهيز وتصدير، والنشر يدوي.

## الوركفلو

الدورة الكاملة: **التخطيط ← الإنتاج ← التكييف لكل منصة ← المراجعة (قائمة الإيقاف) ← اعتماد أحمد ← الجدولة والنشر ← التأكد والتسجيل ← التحليلات**، ونتائج التحليلات بترجع أفكار للأسبوع الجاي.

حالات المحتوى: فكرة ← مسودة ← جاهز للمراجعة ← معتمد ← مجدول ← منشور (أو فشل). أي تعديل بعد الاعتماد بيرجّع المحتوى لاعتماد تاني، والمرفوض بيفضل محفوظ من غير حذف.

![مخطط وركفلو مركز المحتوى](design/workflow-social-media-tool-v1.png)

التفاصيل: [وركفلو العمل (Markdown)](docs/workflow-social-media-tool-v1.md) · [وركفلو العمل (PDF)](docs/workflow-social-media-tool-v1.pdf)

## شاشات التصميم

### ٠١ — لوحة اليوم
![لوحة اليوم](design/screens/01-today-dashboard-v1.png)

### ٠٢ — البراندات والحسابات
![البراندات والحسابات](design/screens/02-brands-accounts-v3.png)

### ٠٣ — خطة المحتوى والتقويم
![خطة المحتوى والتقويم](design/screens/03-content-plan-calendar-v1.png)

### ٠٤ — إنتاج المحتوى وتكييفه لكل منصة
![إنتاج المحتوى وتكييفه لكل منصة](design/screens/04-production-adaptation-v3.png)

### ٠٥ — المراجعة والاعتماد والجدولة
![المراجعة والاعتماد والجدولة](design/screens/05-review-approval-scheduling-v1.png)

### ٠٦ — صندوق الوارد
![صندوق الوارد](design/screens/06-inbox-v1.png)

### ٠٧ — التحليلات
![التحليلات](design/screens/07-analytics-v1.png)

كل البيانات اللي في الشاشات وهمية، والحسابات والمعرّفات تجريبية.

## ملفات التصميم والمستندات

| الملف | الوصف |
|---|---|
| [docs/requirements-v1.md](docs/requirements-v1.md) | مستند الاحتياجات |
| [docs/PRD-social-media-tool-v1.md](docs/PRD-social-media-tool-v1.md) · [PDF](docs/PRD-social-media-tool-v1.pdf) | وثيقة متطلبات المنتج (PRD) |
| [docs/workflow-social-media-tool-v1.md](docs/workflow-social-media-tool-v1.md) · [PDF](docs/workflow-social-media-tool-v1.pdf) | وركفلو العمل |
| [design/workflow-social-media-tool-v1.png](design/workflow-social-media-tool-v1.png) | مخطط الوركفلو |
| [design/screens/](design/screens/) | صور الشاشات السبع النهائية |
| [design/src/](design/src/) | ملفات التصميم القابلة للتعديل (HTML/CSS) وسكريبتات التوليد |
| [docs/STATUS.md](docs/STATUS.md) | الحالة الحالية والخطوات الجاية والتسليم بين الإيجنتس |
| [CHANGELOG.md](CHANGELOG.md) | سجل التغييرات |
| [AGENTS.md](AGENTS.md) | تعليمات أي إيجنت أو مساهم يشتغل على الريبو |

### ملفات التصميم القابلة للتعديل

- الشاشات: [01-today.html](design/src/01-today.html) · [02-brands-v3.html](design/src/02-brands-v3.html) · [03-plan.html](design/src/03-plan.html) · [04-produce-v3.html](design/src/04-produce-v3.html) · [05-review.html](design/src/05-review.html) · [06-inbox.html](design/src/06-inbox.html) · [07-analytics.html](design/src/07-analytics.html)
- الأنماط: [base.css](design/src/base.css) وملفات `s1.css` … `s7.css` لكل شاشة، وأجزاء المحتوى `b1.html` … `b7.html`.
- المستندات: [prd.html](design/src/prd.html) · [workflow.html](design/src/workflow.html) · [workflow-diagram.html](design/src/workflow-diagram.html) · [PRD-social-media-tool-v1.print.md](design/src/PRD-social-media-tool-v1.print.md)
- السكريبتات: [shell.py](design/src/shell.py) (تجميع صفحة شاشة) · [md2pdf.py](design/src/md2pdf.py) (تحويل Markdown لصفحة طباعة PDF)

لفتح أي شاشة: افتح ملف الـHTML في المتصفح. الخط المستخدم **Cairo**؛ لو مش متسطّب على جهازك هيظهر خط بديل.

## الوحدة اللاحقة: إنتاج المحتوى المتقدم (مصنع البروبجاندا)

تصميم سابق لإنتاج الصور وتصميم الأماكن والفيديو (احترافي أو عادي أو بشخصيات ثابتة) والصوت، مع شيتات شخصيات ثابتة، ودمج المنتجات والموكابات، وتعديل السيناريو، وصور مرجعية للأماكن، وستوري بورد (PDF أو صور أو معاينة حركة). أحمد قرر إنه مناسب لمهمة الفيديو دي، وإن الأداة المطلوبة أشمل لإدارة السوشيال ميديا، فالوحدة دي **مؤجّلة** ومقترحة كوحدة إنتاج متقدمة جوه مركز المحتوى.

| الملف | الوصف |
|---|---|
| [modules/content-production/](modules/content-production/) | فولدر الوحدة |
| [01-new-request-v1.png](modules/content-production/screens/01-new-request-v1.png) | إنشاء طلب جديد |
| [02-characters-locations-v1.png](modules/content-production/screens/02-characters-locations-v1.png) | الشخصيات والأماكن المرجعية |
| [03-scenario-storyboard-v1.png](modules/content-production/screens/03-scenario-storyboard-v1.png) | السيناريو والستوري بورد |
| [04-final-production-v1.png](modules/content-production/screens/04-final-production-v1.png) | الإنتاج النهائي بالفيديو والصوت |
| [workflow-propaganda-factory-v1.png](modules/content-production/workflow-propaganda-factory-v1.png) | مخطط سير العمل |
| [PRD (Markdown)](modules/content-production/docs/PRD-propaganda-factory-v1.md) · [PRD (PDF)](modules/content-production/docs/PRD-propaganda-factory-v1.pdf) | وثيقة متطلبات الوحدة |
| [سير العمل (Markdown)](modules/content-production/docs/workflow-propaganda-factory-v1.md) · [سير العمل (PDF)](modules/content-production/docs/workflow-propaganda-factory-v1.pdf) | سير عمل الوحدة |
| [src/](modules/content-production/src/) · [assets/](modules/content-production/assets/) | ملفات التصميم القابلة للتعديل والصور المستخدمة فيها |

![إنشاء طلب جديد](modules/content-production/screens/01-new-request-v1.png)

## الخطوات الجاية

1. مراجعة أحمد للتصميم والـPRD والوركفلو، والرد على الأسئلة المفتوحة في آخر الـPRD.
2. تصميم شاشات مكتبة الوسائط والكتالوج والإعلانات وسجل النشاط.
3. بعد موافقة أحمد بس: خطة تنفيذ، ويُقترح تقسيمها على مرحلتين لأن نطاق النسخة الأولى واسع.

التفاصيل في [docs/STATUS.md](docs/STATUS.md).

## لأي إيجنت أو مساهم

اقرأ [AGENTS.md](AGENTS.md) قبل أي شغل. باختصار: اشتغل على branch وافتح Pull Request، وحدّث الريبو (README والصور والمستندات وCHANGELOG وSTATUS) بعد ما تخلص. الدمج في `main` محتاج موافقة أحمد.

---

## English summary

**Content Hub** (temporary name «مركز المحتوى») is a planned all-in-one tool for managing social media and social media content across multiple brands. It covers brands and accounts, content planning and calendar, content production and per-platform adaptation, review, approval and scheduling, comments and messages, and analytics. Content production is one module inside the tool. Every brand is strictly isolated, and every post, reply, account change or ad action stays a draft until Ahmed approves it.

This repository holds the **initial design**: seven Arabic screens, a workflow diagram, the requirements document, the PRD and the workflow, plus editable HTML/CSS sources. An earlier content-production design is kept under `modules/content-production/` as a deferred advanced module. **Current status:** awaiting Ahmed's review and approval; nothing has been implemented or deployed.

Any agent working here must follow [AGENTS.md](AGENTS.md): work on a branch, open a pull request, and update the docs before finishing. Merging into `main` requires Ahmed's approval.
