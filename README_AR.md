# تشغيل التعدين على Heroku - afdaa

هذه النسخة لا تحتاج Heroku Config Vars إذا وضعت عنوان المحفظة داخل الملفات قبل النشر.

## أين أضع عنوان المحفظة؟

افتح ملف:

```bash
config.env
```

ثم غيّر هذا السطر:

```bash
XMR_WALLET="PUT_YOUR_XMR_RECEIVE_ADDRESS_HERE"
```

إلى عنوان محفظتك من زر Receive / استلام:

```bash
XMR_WALLET="عنوان_XMR_الخاص_بك"
```

يمكنك أيضًا وضع العنوان فقط داخل ملف:

```bash
wallet.txt
```

لكن الأفضل استخدام `config.env`.

## ملفات مهمة

- `Procfile`: يجعل Heroku يشغل worker.
- `requirements.txt`: يجعل Heroku يتعرف على التطبيق كتطبيق Python.
- `run_miner.py`: يقرأ `config.env` أو `wallet.txt` ثم يشغل XMRig.
- `config.env`: مكان عنوان المحفظة والـ pool واسم العامل.
- `wallet.txt`: خيار بديل لعنوان المحفظة فقط.

## بعد النشر

من Heroku Dashboard:

1. افتح تطبيق `afdaa`.
2. ادخل إلى Resources.
3. تأكد أن `worker` يعمل.
4. افتح More → View logs.
5. إذا ظهرت كلمة `accepted` فهذا يعني أن التعدين يعمل.

لا تضع كلمات الاسترداد أو المفتاح الخاص في أي ملف. ضع عنوان الاستلام XMR فقط.
