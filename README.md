Last updated: 2026-12-04

# مكتبة model2vec للغة APL

مكتبة model2vec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `model2vec`.

## التثبيت

```
عمار مكتبة تحميل model2vec
```

أو من داخل مشروعك:

```apl
استورد model2vec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `model2vec`، فلازم تكون متسطبة:

```
pip install model2vec
```

## الكلمات اللي بتضيفها

**150 عنصراً عربياً** (الدوال: 118، الثوابت: 32).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موديل_2_فيك_أساس_أساس_ستاتيك_موديل` | `model2vec.base.BaseStaticModel` | دالة |
| `موديل_2_فيك_أساس_أساس_ستاتيك_موديل_بوش_إلى_هوب` | `model2vec.base.BaseStaticModel.push_to_hub` | دالة |
| `موديل_2_فيك_أساس_أساس_ستاتيك_موديل_توكينيز` | `model2vec.base.BaseStaticModel.tokenize` | دالة |
| `موديل_2_فيك_أساس_أساس_ستاتيك_موديل_ساف_بريترينيد` | `model2vec.base.BaseStaticModel.save_pretrained` | دالة |
| `موديل_2_فيك_أنواع_أساس_ستاتيك_موديل_إعداد` | `model2vec.types.BaseStaticModelConfig` | دالة |
| `موديل_2_فيك_أنواع_سبارس_ستاتيك_موديل_إعداد` | `model2vec.types.SparseStaticModelConfig` | دالة |
| `موديل_2_فيك_أنواع_ستاتيك_موديل_إعداد` | `model2vec.types.StaticModelConfig` | دالة |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_حمّل_بريترينيد` | `model2vec.persistence.persistence.load_pretrained` | دالة |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_حمّل_فولدير` | `model2vec.persistence.persistence.load_folder` | دالة |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_ساف_بريترينيد` | `model2vec.persistence.persistence.save_pretrained` | دالة |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_ساف_فولدير` | `model2vec.persistence.persistence.save_folder` | دالة |
| `موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت` | `model2vec.persistence.datamodels.Layout` | دالة |
| `موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت_هل_فاليد` | `model2vec.persistence.datamodels.Layout.is_valid` | دالة |
| `موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت_ويث_بارينت` | `model2vec.persistence.datamodels.Layout.with_parent` | دالة |
| `موديل_2_فيك_بيرسيستينك_هف_بوش_فولدير_إلى_هوب` | `model2vec.persistence.hf.push_folder_to_hub` | دالة |
| `موديل_2_فيك_بيرسيستينك_هف_ميب_جلب_مخزّن_موديل_مسار` | `model2vec.persistence.hf.maybe_get_cached_model_path` | دالة |
| `موديل_2_فيك_بيرسيستينك_وتيلس_سيلينت_تقدم` | `model2vec.persistence.utils.SilentTqdm` | دالة |
| `موديل_2_فيك_ترين_أزواج_زوج_معلومات_NCE_لوس` | `model2vec.train.pairs.PairInfoNCELoss` | دالة |
| `موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي` | `model2vec.train.pairs.StaticModelForPairSimilarity` | دالة |
| `موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فروم_بريترينيد` | `model2vec.train.pairs.StaticModelForPairSimilarity.from_pretrained` | دالة |
| `موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فروم_ستاتيك_موديل` | `model2vec.train.pairs.StaticModelForPairSimilarity.from_static_model` | دالة |
| `موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فوروارد` | `model2vec.train.pairs.StaticModelForPairSimilarity.forward` | دالة |
| `موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فيت` | `model2vec.train.pairs.StaticModelForPairSimilarity.fit` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل` | `model2vec.train.base.BaseFinetuneable` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_إلى_بيبيلين` | `model2vec.train.base.BaseFinetuneable.to_pipeline` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_إلى_ستاتيك_موديل` | `model2vec.train.base.BaseFinetuneable.to_static_model` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_توكينيز` | `model2vec.train.base.BaseFinetuneable.tokenize` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فروم_بريترينيد` | `model2vec.train.base.BaseFinetuneable.from_pretrained` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فروم_ستاتيك_موديل` | `model2vec.train.base.BaseFinetuneable.from_static_model` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فوروارد` | `model2vec.train.base.BaseFinetuneable.forward` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_رأس` | `model2vec.train.base.BaseFinetuneable.construct_head` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_ويغتس` | `model2vec.train.base.BaseFinetuneable.construct_weights` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_يمبيدينجس` | `model2vec.train.base.BaseFinetuneable.construct_embeddings` | دالة |
| `موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_ينكود` | `model2vec.train.base.BaseFinetuneable.encode` | دالة |
| `موديل_2_فيك_ترين_ترينير_افتراضي_ميتريكس` | `model2vec.train.trainer.default_metrics` | دالة |
| `موديل_2_فيك_ترين_ترينير_ريسولف_ديفيك` | `model2vec.train.trainer.resolve_device` | دالة |
| `موديل_2_فيك_ترين_ترينير_شغّل_ترينينج_لوب` | `model2vec.train.trainer.run_training_loop` | دالة |
| `موديل_2_فيك_ترين_ترينير_يرلي_ستوبير` | `model2vec.train.trainer.EarlyStopper` | دالة |
| `موديل_2_فيك_ترين_ترينير_يرلي_ستوبير_ستيب` | `model2vec.train.trainer.EarlyStopper.step` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_اقرأ_لابيل_كولومن` | `model2vec.train.dataset.read_label_column` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_تكرار_كولومن` | `model2vec.train.dataset.iter_column` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_توكين_باتش` | `model2vec.train.dataset.TokenBatch` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_توكين_باتش_إلى` | `model2vec.train.dataset.TokenBatch.to` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_توكين_باتش_فروم_توكين_يدس` | `model2vec.train.dataset.TokenBatch.from_token_ids` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_توكين_باتش_فروم_لينجثس` | `model2vec.train.dataset.TokenBatch.from_lengths` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_جلب_فيكتور_ديمس_فروم_كولومن` | `model2vec.train.dataset.get_vector_dims_from_column` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_زوج_باتش` | `model2vec.train.dataset.PairBatch` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_زوج_باتش_إلى` | `model2vec.train.dataset.PairBatch.to` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_زوج_داتاسيت` | `model2vec.train.dataset.PairDataset` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_زوج_داتاسيت_كولات_فن` | `model2vec.train.dataset.PairDataset.collate_fn` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_ستراتيفي_ينديسيس` | `model2vec.train.dataset.stratify_indices` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_كولومن_روس` | `model2vec.train.dataset.ColumnRows` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_كولومن_نوع` | `model2vec.train.dataset.column_type` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_نص_داتاسيت` | `model2vec.train.dataset.TextDataset` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_نص_داتاسيت_كولات_فن` | `model2vec.train.dataset.TextDataset.collate_fn` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_يملك_ترانسفورم` | `model2vec.train.dataset.has_transform` | دالة |
| `موديل_2_فيك_ترين_داتاسيت_يملك_فقط_سترينجس` | `model2vec.train.dataset.has_only_strings` | دالة |
| `موديل_2_فيك_ترين_ريجريسيون_ستاتيك_موديل_فور_ريجريسيون` | `model2vec.train.regression.StaticModelForRegression` | دالة |
| `موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي` | `model2vec.train.similarity.StaticModelForSimilarity` | دالة |
| `موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فروم_بريترينيد` | `model2vec.train.similarity.StaticModelForSimilarity.from_pretrained` | دالة |
| `موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فروم_ستاتيك_موديل` | `model2vec.train.similarity.StaticModelForSimilarity.from_static_model` | دالة |
| `موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فيت` | `model2vec.train.similarity.StaticModelForSimilarity.fit` | دالة |
| `موديل_2_فيك_ترين_سيميلاريتي_كوسين_لوس` | `model2vec.train.similarity.CosineLoss` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_بيناري_فوكال_لوس` | `model2vec.train.classifier.BinaryFocalLoss` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_بيناري_فوكال_لوس_فوروارد` | `model2vec.train.classifier.BinaryFocalLoss.forward` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون` | `model2vec.train.classifier.StaticModelForClassification` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_بريديكت` | `model2vec.train.classifier.StaticModelForClassification.predict` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_بريديكت_بروبا` | `model2vec.train.classifier.StaticModelForClassification.predict_proba` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فروم_بريترينيد` | `model2vec.train.classifier.StaticModelForClassification.from_pretrained` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فروم_ستاتيك_موديل` | `model2vec.train.classifier.StaticModelForClassification.from_static_model` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فيت` | `model2vec.train.classifier.StaticModelForClassification.fit` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_كونستروكت_رأس` | `model2vec.train.classifier.StaticModelForClassification.construct_head` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_يفالوات` | `model2vec.train.classifier.StaticModelForClassification.evaluate` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_فوكال_لوس` | `model2vec.train.classifier.FocalLoss` | دالة |
| `موديل_2_فيك_ترين_كلاسيفير_فوكال_لوس_فوروارد` | `model2vec.train.classifier.FocalLoss.forward` | دالة |
| `موديل_2_فيك_ترين_وتيلس_إلى_بيبيلين` | `model2vec.train.utils.to_pipeline` | دالة |
| `موديل_2_فيك_ترين_وتيلس_سيد_يفيريثينج` | `model2vec.train.utils.seed_everything` | دالة |
| `موديل_2_فيك_ترين_وتيلس_قسّم_ينديسيس` | `model2vec.train.utils.split_indices` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل` | `model2vec.sparse.SparseStaticModel` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ساتورات` | `model2vec.sparse.SparseStaticModel.saturate` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ساف_بريترينيد` | `model2vec.sparse.SparseStaticModel.save_pretrained` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_فروم_بريترينيد` | `model2vec.sparse.SparseStaticModel.from_pretrained` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود` | `model2vec.sparse.SparseStaticModel.encode` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود_دوكومينت` | `model2vec.sparse.SparseStaticModel.encode_document` | دالة |
| `موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود_كويري` | `model2vec.sparse.SparseStaticModel.encode_query` | دالة |
| `موديل_2_فيك_فوكابولاري_كوانتيزاتيون_كوانتيز_فوكابولاري` | `model2vec.vocabulary_quantization.quantize_vocabulary` | دالة |
| `موديل_2_فيك_كوانتيزاتيون_D_نوع` | `model2vec.quantization.DType` | دالة |
| `موديل_2_فيك_كوانتيزاتيون_كوانتيز_اند_ريدوك_ديم` | `model2vec.quantization.quantize_and_reduce_dim` | دالة |
| `موديل_2_فيك_كوانتيزاتيون_كوانتيز_يمبيدينجس` | `model2vec.quantization.quantize_embeddings` | دالة |
| `موديل_2_فيك_موديل_ستاتيك_موديل` | `model2vec.model.StaticModel` | دالة |
| `موديل_2_فيك_موديل_ستاتيك_موديل_ساف_بريترينيد` | `model2vec.model.StaticModel.save_pretrained` | دالة |
| `موديل_2_فيك_موديل_ستاتيك_موديل_فروم_بريترينيد` | `model2vec.model.StaticModel.from_pretrained` | دالة |
| `موديل_2_فيك_موديل_ستاتيك_موديل_ينكود` | `model2vec.model.StaticModel.encode` | دالة |
| `موديل_2_فيك_موديل_ستاتيك_موديل_ينكود_اس_تسلسل` | `model2vec.model.StaticModel.encode_as_sequence` | دالة |
| `موديل_2_فيك_موديل_كوانتيز_موديل` | `model2vec.model.quantize_model` | دالة |
| `موديل_2_فيك_موديلكاردس_موديلكاردس_إنشاء_موديل_كارد` | `model2vec.modelcards.modelcards.create_model_card` | دالة |
| `موديل_2_فيك_موديلكاردس_موديلكاردس_جلب_ميتاداتا_فروم_ريدم` | `model2vec.modelcards.modelcards.get_metadata_from_readme` | دالة |
| `موديل_2_فيك_وتيلس_جلب_باكاج_يكستراس` | `model2vec.utils.get_package_extras` | دالة |
| `موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول` | `model2vec.utils.SafeOpenProtocol` | دالة |
| `موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_جلب_تينسور` | `model2vec.utils.SafeOpenProtocol.get_tensor` | دالة |
| `موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_مفاتيح` | `model2vec.utils.SafeOpenProtocol.keys` | دالة |
| `موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_ميتاداتا` | `model2vec.utils.SafeOpenProtocol.metadata` | دالة |
| `موديل_2_فيك_وتيلس_يمبورتابل` | `model2vec.utils.importable` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_MLP_رأس` | `model2vec.inference.mlp.MLPHead` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_بروبا` | `model2vec.inference.mlp.MLPHead.predict_proba` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_ريجريسيون` | `model2vec.inference.mlp.MLPHead.predict_regression` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_فهرس` | `model2vec.inference.mlp.MLPHead.predict_index` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون` | `model2vec.inference.mlp.Activation` | دالة |
| `موديل_2_فيك_ينفيرينك_ملب_لير` | `model2vec.inference.mlp.Layer` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين` | `model2vec.inference.model.StaticModelPipeline` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بريديكت` | `model2vec.inference.model.StaticModelPipeline.predict` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بريديكت_بروبا` | `model2vec.inference.model.StaticModelPipeline.predict_proba` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بوش_إلى_هوب` | `model2vec.inference.model.StaticModelPipeline.push_to_hub` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_ساف_بريترينيد` | `model2vec.inference.model.StaticModelPipeline.save_pretrained` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_فروم_بريترينيد` | `model2vec.inference.model.StaticModelPipeline.from_pretrained` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_يفالوات` | `model2vec.inference.model.StaticModelPipeline.evaluate` | دالة |
| `موديل_2_فيك_ينفيرينك_موديل_كونفيرت_ليجاسي_بيبيلين` | `model2vec.inference.model.convert_legacy_pipeline` | دالة |
| `موديل_2_فيك_ينفيرينك_يفالواتيون_يفالوات_سينجل_ور_مولتي_لابيل` | `model2vec.inference.evaluation.evaluate_single_or_multi_label` | دالة |
| `موديل_2_فيك_أساس_افتراضي_MAX_طول` | `model2vec.base.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_DATA_KEY` | `model2vec.persistence.persistence.SPARSE_DATA_KEY` | ثابت |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_SHAPE_KEY` | `model2vec.persistence.persistence.SPARSE_SHAPE_KEY` | ثابت |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_يندبتر_KEY` | `model2vec.persistence.persistence.SPARSE_INDPTR_KEY` | ثابت |
| `موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_ينديسيس_KEY` | `model2vec.persistence.persistence.SPARSE_INDICES_KEY` | ثابت |
| `موديل_2_فيك_بيرسيستينك_هف_HF_HUB_CACHE` | `model2vec.persistence.hf.HF_HUB_CACHE` | ثابت |
| `موديل_2_فيك_ترين_أزواج_MAX_فاليداتيون_SIZE` | `model2vec.train.pairs.MAX_VALIDATION_SIZE` | ثابت |
| `موديل_2_فيك_ترين_أزواج_افتراضي_MAX_طول` | `model2vec.train.pairs.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_ترين_أزواج_افتراضي_عشوائي_SEED` | `model2vec.train.pairs.DEFAULT_RANDOM_SEED` | ثابت |
| `موديل_2_فيك_ترين_أساس_MAX_فاليداتيون_SIZE` | `model2vec.train.base.MAX_VALIDATION_SIZE` | ثابت |
| `موديل_2_فيك_ترين_أساس_افتراضي_MAX_طول` | `model2vec.train.base.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_ترين_أساس_افتراضي_عشوائي_SEED` | `model2vec.train.base.DEFAULT_RANDOM_SEED` | ثابت |
| `موديل_2_فيك_ترين_داتاسيت_LABEL_كولومن` | `model2vec.train.dataset.LABEL_COLUMN` | ثابت |
| `موديل_2_فيك_ترين_داتاسيت_TEXT_A_كولومن` | `model2vec.train.dataset.TEXT_A_COLUMN` | ثابت |
| `موديل_2_فيك_ترين_داتاسيت_TEXT_B_كولومن` | `model2vec.train.dataset.TEXT_B_COLUMN` | ثابت |
| `موديل_2_فيك_ترين_داتاسيت_TEXT_كولومن` | `model2vec.train.dataset.TEXT_COLUMN` | ثابت |
| `موديل_2_فيك_ترين_سيميلاريتي_افتراضي_MAX_طول` | `model2vec.train.similarity.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_ترين_سيميلاريتي_افتراضي_عشوائي_SEED` | `model2vec.train.similarity.DEFAULT_RANDOM_SEED` | ثابت |
| `موديل_2_فيك_ترين_كلاسيفير_افتراضي_MAX_طول` | `model2vec.train.classifier.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_ترين_كلاسيفير_افتراضي_عشوائي_SEED` | `model2vec.train.classifier.DEFAULT_RANDOM_SEED` | ثابت |
| `موديل_2_فيك_ترين_وتيلس_MAX_فاليداتيون_SIZE` | `model2vec.train.utils.MAX_VALIDATION_SIZE` | ثابت |
| `موديل_2_فيك_ترين_وتيلس_TYPE_تشيكينج` | `model2vec.train.utils.TYPE_CHECKING` | ثابت |
| `موديل_2_فيك_ترين_وتيلس_افتراضي_عشوائي_SEED` | `model2vec.train.utils.DEFAULT_RANDOM_SEED` | ثابت |
| `موديل_2_فيك_سبارس_افتراضي_MAX_طول` | `model2vec.sparse.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_سبارس_سبارس_DATA_KEY` | `model2vec.sparse.SPARSE_DATA_KEY` | ثابت |
| `موديل_2_فيك_سبارس_سبارس_SHAPE_KEY` | `model2vec.sparse.SPARSE_SHAPE_KEY` | ثابت |
| `موديل_2_فيك_سبارس_سبارس_يندبتر_KEY` | `model2vec.sparse.SPARSE_INDPTR_KEY` | ثابت |
| `موديل_2_فيك_سبارس_سبارس_ينديسيس_KEY` | `model2vec.sparse.SPARSE_INDICES_KEY` | ثابت |
| `موديل_2_فيك_موديل_افتراضي_MAX_طول` | `model2vec.model.DEFAULT_MAX_LENGTH` | ثابت |
| `موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_سوفتماكس` | `model2vec.inference.mlp.Activation.SOFTMAX` | ثابت |
| `موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_سيجمويد` | `model2vec.inference.mlp.Activation.SIGMOID` | ثابت |
| `موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_يدينتيتي` | `model2vec.inference.mlp.Activation.IDENTITY` | ثابت |
