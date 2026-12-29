Last updated: 2026-12-05

# مكتبة openwakeword للغة APL

مكتبة openwakeword للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openwakeword`.

## التثبيت

```
عمار مكتبة تحميل openwakeword
```

أو من داخل مشروعك:

```apl
استورد openwakeword
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openwakeword`، فلازم تكون متسطبة:

```
pip install openwakeword
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينواكيورد_جلب_بريترينيد_موديل_باثس` | `openwakeword.get_pretrained_model_paths` | دالة |
| `وبينواكيورد_فاد_VAD` | `openwakeword.vad.VAD` | دالة |
| `وبينواكيورد_فاد_VAD_بريديكت` | `openwakeword.vad.VAD.predict` | دالة |
| `وبينواكيورد_فاد_VAD_ريسيت_ستاتيس` | `openwakeword.vad.VAD.reset_states` | دالة |
| `وبينواكيورد_كوستوم_فيريفير_موديل_ترين_فيريفير_موديل` | `openwakeword.custom_verifier_model.train_verifier_model` | دالة |
| `وبينواكيورد_كوستوم_فيريفير_موديل_ترين_كوستوم_فيريفير` | `openwakeword.custom_verifier_model.train_custom_verifier` | دالة |
| `وبينواكيورد_كوستوم_فيريفير_موديل_جلب_ريفيرينك_كليب_فيتوريس` | `openwakeword.custom_verifier_model.get_reference_clip_features` | دالة |
| `وبينواكيورد_كوستوم_فيريفير_موديل_سطّح_فيتوريس` | `openwakeword.custom_verifier_model.flatten_features` | دالة |
| `وبينواكيورد_موديل_موديل` | `openwakeword.model.Model` | دالة |
| `وبينواكيورد_موديل_موديل_بريديكت` | `openwakeword.model.Model.predict` | دالة |
| `وبينواكيورد_موديل_موديل_بريديكت_كليب` | `openwakeword.model.Model.predict_clip` | دالة |
| `وبينواكيورد_موديل_موديل_جلب_بارينت_موديل_فروم_لابيل` | `openwakeword.model.Model.get_parent_model_from_label` | دالة |
| `وبينواكيورد_موديل_موديل_ريسيت` | `openwakeword.model.Model.reset` | دالة |
| `وبينواكيورد_ميتريكس_جلب_خطأ_بوسيتيفيس` | `openwakeword.metrics.get_false_positives` | دالة |
| `وبينواكيورد_ميتريكس_جينيرات_روك_كورف_تبرس` | `openwakeword.metrics.generate_roc_curve_tprs` | دالة |
| `وبينواكيورد_ميتريكس_جينيرات_روك_كورف_فبرس` | `openwakeword.metrics.generate_roc_curve_fprs` | دالة |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس` | `openwakeword.utils.AudioFeatures` | دالة |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_فيتوريس` | `openwakeword.utils.AudioFeatures.get_features` | دالة |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_جلب_يمبيدينج_شاب` | `openwakeword.utils.AudioFeatures.get_embedding_shape` | دالة |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_ريسيت` | `openwakeword.utils.AudioFeatures.reset` | دالة |
| `وبينواكيورد_وتيلس_اوديو_فيتوريس_يمبيد_كليبس` | `openwakeword.utils.AudioFeatures.embed_clips` | دالة |
| `وبينواكيورد_وتيلس_بولك_بريديكت` | `openwakeword.utils.bulk_predict` | دالة |
| `وبينواكيورد_وتيلس_دونلود_ملف` | `openwakeword.utils.download_file` | دالة |
| `وبينواكيورد_وتيلس_دونلود_موديلس` | `openwakeword.utils.download_models` | دالة |
| `وبينواكيورد_وتيلس_ري_ارج` | `openwakeword.utils.re_arg` | دالة |
| `وبينواكيورد_وتيلس_كومبوت_فيتوريس_فروم_جينيراتور` | `openwakeword.utils.compute_features_from_generator` | دالة |
