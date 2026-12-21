# Replica بالعربي

<div dir="rtl">

إحدى عشرة مهارة مجانية لـ Claude تحلّل أي تطبيق يعجبك، وتساعدك على بناء نسختك الخاصة منه، وإضافة الحلول التي يتمناها المستخدمون.

نسخة عربية من إعداد [Academy for People](https://www.academyforpeople.com/)، مبنية على مشروع [replica-skill](https://github.com/Jakeschincariol/replica-skill) للمطوّر Jake Schincariol.

**ما أضفناه في النسخة العربية:**

- تشغيل المهارات بعبارات عربية، مثل: "حلّل هذا التطبيق".
- الرد باللغة العربية الفصحى.
- إرشادات للتطبيقات العربية ذات الاتجاه من اليمين إلى اليسار (RTL).
- هذا الشرح باللغة العربية.

## التثبيت

الصق النص الآتي في Claude Code:

</div>

```
https://github.com/AcademyForPeople/replica-arabic

install skill
```

<div dir="rtl">

أو ثبّتها بوصفها إضافة (plugin):

</div>

```
/plugin marketplace add AcademyForPeople/replica-arabic
/plugin install replica-arabic@replica-arabic
```

<div dir="rtl">

عند التثبيت بهذه الطريقة تُكتب الأوامر على هذا النحو: `/replica-arabic:replica-recon`

إن لم يكن لديك Claude Code، فانسخ محتوى ملف `SKILL.md` لأي مهارة والصقه في بداية المحادثة. ستعمل المهارة، لكن من دون أدوات Python.

تحتاج الأدوات إلى Python 3.8 أو أحدث، ولا تحتاج إلى أي مكتبات إضافية.

## المهارات بالترتيب

| # | الأمر | الوظيفة |
| --- | --- | --- |
| 1 | `/replica-recon` | يحلّل التطبيق: الشاشات ومسارات الاستخدام والمكوّنات والبيانات |
| 2 | `/replica-architect` | يخطّط التقنيات وقاعدة البيانات وواجهة البرمجة API |
| 3 | `/replica-design` | يبني نظام التصميم: الألوان والخطوط والمسافات والمكوّنات |
| 4 | `/replica-build` | يبني التطبيق شاشةً بعد شاشة |
| 5 | `/replica-backend` | تسجيل الدخول وقاعدة البيانات والدفع والربط مع الخدمات |
| 6 | `/replica-test` | يختبر جميع مسارات الاستخدام ويكشف الأخطاء |
| 7 | `/replica-diff` | يقارن نسختك بالأصل ويعطيك نسبة التطابق وقائمة النواقص |
| 8 | `/replica-entrepreneur` | يقرأ تقييمات حقيقية ويرتّب ما يزعج المستخدمين وكيفية حلّه |
| 9 | `/replica-brand` | اسم وهوية خاصان بك، مع التأكد من عدم بقاء أي أثر من الأصل |
| 10 | `/replica-launch` | صفحة الهبوط والتسعير ووصف المتجر |
| 11 | `/replica-deploy` | ينشر المشروع على نطاقك الخاص |

تقرأ كل مهارة نتائج المهارة السابقة من مجلد `replica/` في مشروعك، ويمكنك أيضًا تشغيل أي مهارة منفردة.

**نصيحة:** ابدأ بالأمر `/replica-entrepreneur` على التطبيق الذي تفكر فيه، لتعرف إن كانت الفكرة تستحق التنفيذ.

## تنبيهات مهمة

- تعيد السكيل بناء **الوظائف وطريقة الاستخدام**، ولا تنسخ الكود أو الشعار أو النصوص أو المحتوى.
- تقرأ الصفحات العامة وحسابك الشخصي فقط.
- يجب أن يكون لمشروعك اسم وهوية خاصان به قبل النشر.
- لا يوجد ضمان لنسخة مطابقة تمامًا، فالنتيجة تعتمد على مدى تعقيد التطبيق.
- إن كنت تنوي بيع المشروع، فراجع العلامات التجارية وشروط الاستخدام، واستشر مختصًا قانونيًا.

## الحقوق والرخصة

الفكرة والمهارات الأصلية: [Jake Schincariol](https://opusjake.ai). النسخة العربية: Academy for People.

الرخصة MIT: يمكنك استخدام المشروع وتعديله ومشاركته، بشرط الإبقاء على ملف `LICENSE`.

</div>

## English

Arabic edition of [replica-skill](https://github.com/Jakeschincariol/replica-skill) by Jake Schincariol, maintained by Academy for People. It adds Arabic triggers, replies in Modern Standard Arabic, right-to-left guidance and this README. The method and the Python tools are unchanged from the original, which holds the full English documentation. MIT licensed.
