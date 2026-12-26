<h1 align="center"><img src="assets/cover.png" alt="غلاف ليلي: كلمة TOPOUT مبنى من حديد، ورافعة تُنزل آخر جسر وعليه شجرة صغيرة"></h1>

<div dir="rtl">

**قل أي نظام تريد. يسألك الذكاء الاصطناعي أولاً، ويتفق معك على خطة، ثم يبنيه ويهاجمه ويسلمه لك وهو يعمل.** [English](README.md)

تكتب "سويلي نظام إدارة قسم"، فيسألك ستة أسئلة قصيرة على الأكثر: من يستخدمه، كم شخص بنفس اللحظة، ما ميزانية السيرفر. ومن أجوبتك يختار اللغة وقاعدة البيانات والمعمارية.

بعدها يسألك كيف يعمل كل جزء: الخطوات، وكيف تُحسب الدرجات أو الأسعار، وماذا يحدث عند الخطأ أو الإلغاء. ثم يبحث في GitHub و[skills.sh](https://skills.sh) عن أفضل مهارة لكل جزء صعب في مشروعك، مثل الدفع بالبطاقة أو الشاشات أو السيرفر. يبدأ بمهارات أصحاب الخدمة نفسها، ويقرأ كل مهارة قبل أن يقترحها عليك.

بعدها يكتب خطة كاملة بكلام واضح، فيها المهارات التي سيستعملها وما قرره هو بدلاً عنك. لا يكتب أي كود ولا يثبّت شيئاً حتى توافق عليها، وبعدها يثبّت هذه المهارات ويستعمل كل واحدة في جزئها. تُثبّت داخل مجلد المشروع فقط، وهي من كتابة أشخاص آخرين وتعمل بصلاحيات مساعدك، فقراءتها وفحصها يقللان الخطر ولا يلغيانه.

وفي النهاية يكتب لك ملف README يشرح كيف يعمل النظام من الداخل: المعمارية بالرسوم، والبيانات، والقواعد، ومكان كل جزء في الكود.

## تجربة حقيقية

طلبت من Claude Sonnet نظاماً لقسم هندسة الحاسوب، باللهجة العراقية، وهذا ما بناه بنسخة أقدم كانت تسأل جولة واحدة ولا تنتظر موافقتك على خطة:

<img src="assets/attendance-ar.png" alt="حضور الطالب على الهاتف مرسوم كإشارة رقمية" width="260">

رسم حضور الطالب كإشارة رقمية: فوق يعني حاضر، وتحت يعني غائب.

| | |
|---|---|
| وقت البناء | 19 دقيقة |
| الكلفة بأسعار الـ API | 2.52 دولار مع الأسئلة |
| محاولات اختراق شغّلتها بعده | 114، ولم تنجح واحدة |
| 200 مستخدم معاً على حاسبتي | صفر أخطاء |

الصورة والأرقام بعد أن صححت بعض عمله بيدي. وفات المحاولات الـ114 شيء: وجدت لاحقاً طريقاً ملتفاً يستعمل به دورٌ صلاحية دور آخر. أُغلق، وصارت المهارة تبحث عن مثله. وبناء ثانٍ، موقع محتوى ونتائج، استغرق 15 دقيقة وكلّف 2.09 دولار، واحتاج هو أيضاً إلى تصحيح: صلاحيات غير دقيقة، وقائمة واحدة لكل الأدوار. ما تعلمته من البناءين صار في القواعد والفحوصات. وبناء ثالث، موقع حجز لاستوديو تصوير، كان أول بناء يسأل عن التفاصيل وينتظر الموافقة على الخطة ويثبّت مهارة، وهي مهارة Stripe الرسمية. استغرق بعد الموافقة 21 دقيقة وكلّف 2.47 دولار، وجُرّب الدفع على محاكٍ وليس على Stripe نفسه. أما البحث في GitHub عن مهارة لكل جزء فأُضيف بعده، وجُرّب حتى مرحلة الخطة فقط. ولم تُجرّب خطوات رفع النظام على سيرفر Linux. البناءات الثلاثة على نموذج واحد، والأسماء في الصور مخترعة.

## ماذا يفحص

لا ينجح الفحص حتى يكون لكل خطر من هذه اختبار، أو سبب مكتوب يبيّن لماذا لا يحدث في نظامك:

- الوصول إلى سجلات الآخرين، والحقول المخفية في القوائم والتصدير، والحقول الزائدة في الطلب
- السكربتات المخزنة، والملفات المرفوعة، والتحويل إلى مواقع أخرى، والمعادلات في الملفات المصدّرة
- الإرسال المكرر، وبيع آخر قطعة مرتين، وتخطي الخطوات، والمبالغ الخاطئة، والطلبات الضخمة
- الجلسات بعد الخروج أو إيقاف الحساب أو تغيير كلمة المرور، وروابط الاستعادة
- رسائل الدفع المزورة، والتحديثات المباشرة التي تصل إلى غير صاحبها
- الطرق الملتفة إلى أهم الإجراءات، مثل إنشاء حساب يملك صلاحية ليست عندك

## التثبيت

تحتاج Python 3.8 أو أحدث، وتحتاج Node إذا أردت البحث عن مهارات جديدة.

**Claude Code**

</div>

```text
/plugin marketplace add smhndz/topout
/plugin install topout@topout
```

<div dir="rtl">

**Codex**

</div>

```bash
codex plugin marketplace add smhndz/topout
codex plugin add topout@topout
```

<div dir="rtl">

**Cursor**

</div>

```bash
git clone https://github.com/smhndz/topout "$HOME/.cursor/plugins/local/topout"
```

<div dir="rtl">

ثم أعد تحميل النافذة.

**Antigravity CLI**

</div>

```bash
agy plugin install https://github.com/smhndz/topout
```

<div dir="rtl">

**GitHub Copilot CLI**

</div>

```bash
copilot plugin marketplace add smhndz/topout
copilot plugin install topout@topout
```

<div dir="rtl">

**OpenCode 2**

</div>

```bash
opencode plugin add github:smhndz/topout
```

<div dir="rtl">

**OpenCode 1**  
في ملف `opencode.json`:

</div>

```json
{ "plugin": ["topout@git+https://github.com/smhndz/topout.git"] }
```

<div dir="rtl">

**Pi**

</div>

```bash
pi install git:github.com/smhndz/topout
```

<div dir="rtl">

**Gemini CLI**

</div>

```bash
gemini extensions install https://github.com/smhndz/topout
```

<div dir="rtl">

**Windsurf و Kimi Code وغيرها**

</div>

```bash
npx skills add smhndz/topout
```

<div dir="rtl">

بعدها اكتب ما تريد، مثل "سويلي نظام حجز لعيادة".

بناء نظام كامل جرّبته في Claude Code فقط. في Codex و Copilot CLI و Antigravity CLI و OpenCode و Pi و Gemini CLI تأكدت، على ويندوز، من أنها تُثبَّت وأن المساعد يراها. لم تُجرَّب في Cursor والبقية بعد.

عدم نجاح أي محاولة يخص ما جُرّب فقط، وليس شهادة أمان. إذا كان نظامك فيه أموال أو بيانات طبية، فليراجعه مختص. التفاصيل في [النسخة الإنكليزية](README.md)، ومصادر أفكار التصميم في [CREDITS.md](CREDITS.md). الرخصة MIT.

## من نفس المجموعة

<table>
  <tr>
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>تحفظ شروطك</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>تكشف الأخطاء المخفية</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unrush"><img src="https://raw.githubusercontent.com/smhndz/unrush/main/assets/cover.png" alt="unrush"></a><br><b>unrush</b><br>تجيب قبل أن تعدّل</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>تكتب بخط يدك</td>
  </tr>
</table>

إذا أفادتك topout، فالنجمة تساعد غيرك على إيجادها.

</div>
