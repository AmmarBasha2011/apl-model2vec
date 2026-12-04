"""مولّد تلقائياً — مكتبة model2vec لـ APL.

مكتبة model2vec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية model2vec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODEL2VEC_FUNCS = {
    "موديل_2_فيك_أساس_أساس_ستاتيك_موديل": "model2vec.base.BaseStaticModel",
    "موديل_2_فيك_أساس_أساس_ستاتيك_موديل_بوش_إلى_هوب": "model2vec.base.BaseStaticModel.push_to_hub",
    "موديل_2_فيك_أساس_أساس_ستاتيك_موديل_توكينيز": "model2vec.base.BaseStaticModel.tokenize",
    "موديل_2_فيك_أساس_أساس_ستاتيك_موديل_ساف_بريترينيد": "model2vec.base.BaseStaticModel.save_pretrained",
    "موديل_2_فيك_أنواع_أساس_ستاتيك_موديل_إعداد": "model2vec.types.BaseStaticModelConfig",
    "موديل_2_فيك_أنواع_سبارس_ستاتيك_موديل_إعداد": "model2vec.types.SparseStaticModelConfig",
    "موديل_2_فيك_أنواع_ستاتيك_موديل_إعداد": "model2vec.types.StaticModelConfig",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_حمّل_بريترينيد": "model2vec.persistence.persistence.load_pretrained",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_حمّل_فولدير": "model2vec.persistence.persistence.load_folder",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_ساف_بريترينيد": "model2vec.persistence.persistence.save_pretrained",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_ساف_فولدير": "model2vec.persistence.persistence.save_folder",
    "موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت": "model2vec.persistence.datamodels.Layout",
    "موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت_هل_فاليد": "model2vec.persistence.datamodels.Layout.is_valid",
    "موديل_2_فيك_بيرسيستينك_داتاموديلس_لياوت_ويث_بارينت": "model2vec.persistence.datamodels.Layout.with_parent",
    "موديل_2_فيك_بيرسيستينك_هف_بوش_فولدير_إلى_هوب": "model2vec.persistence.hf.push_folder_to_hub",
    "موديل_2_فيك_بيرسيستينك_هف_ميب_جلب_مخزّن_موديل_مسار": "model2vec.persistence.hf.maybe_get_cached_model_path",
    "موديل_2_فيك_بيرسيستينك_وتيلس_سيلينت_تقدم": "model2vec.persistence.utils.SilentTqdm",
    "موديل_2_فيك_ترين_أزواج_زوج_معلومات_NCE_لوس": "model2vec.train.pairs.PairInfoNCELoss",
    "موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي": "model2vec.train.pairs.StaticModelForPairSimilarity",
    "موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فروم_بريترينيد": "model2vec.train.pairs.StaticModelForPairSimilarity.from_pretrained",
    "موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فروم_ستاتيك_موديل": "model2vec.train.pairs.StaticModelForPairSimilarity.from_static_model",
    "موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فوروارد": "model2vec.train.pairs.StaticModelForPairSimilarity.forward",
    "موديل_2_فيك_ترين_أزواج_ستاتيك_موديل_فور_زوج_سيميلاريتي_فيت": "model2vec.train.pairs.StaticModelForPairSimilarity.fit",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل": "model2vec.train.base.BaseFinetuneable",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_إلى_بيبيلين": "model2vec.train.base.BaseFinetuneable.to_pipeline",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_إلى_ستاتيك_موديل": "model2vec.train.base.BaseFinetuneable.to_static_model",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_توكينيز": "model2vec.train.base.BaseFinetuneable.tokenize",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فروم_بريترينيد": "model2vec.train.base.BaseFinetuneable.from_pretrained",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فروم_ستاتيك_موديل": "model2vec.train.base.BaseFinetuneable.from_static_model",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_فوروارد": "model2vec.train.base.BaseFinetuneable.forward",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_رأس": "model2vec.train.base.BaseFinetuneable.construct_head",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_ويغتس": "model2vec.train.base.BaseFinetuneable.construct_weights",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_كونستروكت_يمبيدينجس": "model2vec.train.base.BaseFinetuneable.construct_embeddings",
    "موديل_2_فيك_ترين_أساس_أساس_فينيتونيبل_ينكود": "model2vec.train.base.BaseFinetuneable.encode",
    "موديل_2_فيك_ترين_ترينير_افتراضي_ميتريكس": "model2vec.train.trainer.default_metrics",
    "موديل_2_فيك_ترين_ترينير_ريسولف_ديفيك": "model2vec.train.trainer.resolve_device",
    "موديل_2_فيك_ترين_ترينير_شغّل_ترينينج_لوب": "model2vec.train.trainer.run_training_loop",
    "موديل_2_فيك_ترين_ترينير_يرلي_ستوبير": "model2vec.train.trainer.EarlyStopper",
    "موديل_2_فيك_ترين_ترينير_يرلي_ستوبير_ستيب": "model2vec.train.trainer.EarlyStopper.step",
    "موديل_2_فيك_ترين_داتاسيت_اقرأ_لابيل_كولومن": "model2vec.train.dataset.read_label_column",
    "موديل_2_فيك_ترين_داتاسيت_تكرار_كولومن": "model2vec.train.dataset.iter_column",
    "موديل_2_فيك_ترين_داتاسيت_توكين_باتش": "model2vec.train.dataset.TokenBatch",
    "موديل_2_فيك_ترين_داتاسيت_توكين_باتش_إلى": "model2vec.train.dataset.TokenBatch.to",
    "موديل_2_فيك_ترين_داتاسيت_توكين_باتش_فروم_توكين_يدس": "model2vec.train.dataset.TokenBatch.from_token_ids",
    "موديل_2_فيك_ترين_داتاسيت_توكين_باتش_فروم_لينجثس": "model2vec.train.dataset.TokenBatch.from_lengths",
    "موديل_2_فيك_ترين_داتاسيت_جلب_فيكتور_ديمس_فروم_كولومن": "model2vec.train.dataset.get_vector_dims_from_column",
    "موديل_2_فيك_ترين_داتاسيت_زوج_باتش": "model2vec.train.dataset.PairBatch",
    "موديل_2_فيك_ترين_داتاسيت_زوج_باتش_إلى": "model2vec.train.dataset.PairBatch.to",
    "موديل_2_فيك_ترين_داتاسيت_زوج_داتاسيت": "model2vec.train.dataset.PairDataset",
    "موديل_2_فيك_ترين_داتاسيت_زوج_داتاسيت_كولات_فن": "model2vec.train.dataset.PairDataset.collate_fn",
    "موديل_2_فيك_ترين_داتاسيت_ستراتيفي_ينديسيس": "model2vec.train.dataset.stratify_indices",
    "موديل_2_فيك_ترين_داتاسيت_كولومن_روس": "model2vec.train.dataset.ColumnRows",
    "موديل_2_فيك_ترين_داتاسيت_كولومن_نوع": "model2vec.train.dataset.column_type",
    "موديل_2_فيك_ترين_داتاسيت_نص_داتاسيت": "model2vec.train.dataset.TextDataset",
    "موديل_2_فيك_ترين_داتاسيت_نص_داتاسيت_كولات_فن": "model2vec.train.dataset.TextDataset.collate_fn",
    "موديل_2_فيك_ترين_داتاسيت_يملك_ترانسفورم": "model2vec.train.dataset.has_transform",
    "موديل_2_فيك_ترين_داتاسيت_يملك_فقط_سترينجس": "model2vec.train.dataset.has_only_strings",
    "موديل_2_فيك_ترين_ريجريسيون_ستاتيك_موديل_فور_ريجريسيون": "model2vec.train.regression.StaticModelForRegression",
    "موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي": "model2vec.train.similarity.StaticModelForSimilarity",
    "موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فروم_بريترينيد": "model2vec.train.similarity.StaticModelForSimilarity.from_pretrained",
    "موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فروم_ستاتيك_موديل": "model2vec.train.similarity.StaticModelForSimilarity.from_static_model",
    "موديل_2_فيك_ترين_سيميلاريتي_ستاتيك_موديل_فور_سيميلاريتي_فيت": "model2vec.train.similarity.StaticModelForSimilarity.fit",
    "موديل_2_فيك_ترين_سيميلاريتي_كوسين_لوس": "model2vec.train.similarity.CosineLoss",
    "موديل_2_فيك_ترين_كلاسيفير_بيناري_فوكال_لوس": "model2vec.train.classifier.BinaryFocalLoss",
    "موديل_2_فيك_ترين_كلاسيفير_بيناري_فوكال_لوس_فوروارد": "model2vec.train.classifier.BinaryFocalLoss.forward",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون": "model2vec.train.classifier.StaticModelForClassification",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_بريديكت": "model2vec.train.classifier.StaticModelForClassification.predict",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_بريديكت_بروبا": "model2vec.train.classifier.StaticModelForClassification.predict_proba",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فروم_بريترينيد": "model2vec.train.classifier.StaticModelForClassification.from_pretrained",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فروم_ستاتيك_موديل": "model2vec.train.classifier.StaticModelForClassification.from_static_model",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_فيت": "model2vec.train.classifier.StaticModelForClassification.fit",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_كونستروكت_رأس": "model2vec.train.classifier.StaticModelForClassification.construct_head",
    "موديل_2_فيك_ترين_كلاسيفير_ستاتيك_موديل_فور_كلاسيفيكاتيون_يفالوات": "model2vec.train.classifier.StaticModelForClassification.evaluate",
    "موديل_2_فيك_ترين_كلاسيفير_فوكال_لوس": "model2vec.train.classifier.FocalLoss",
    "موديل_2_فيك_ترين_كلاسيفير_فوكال_لوس_فوروارد": "model2vec.train.classifier.FocalLoss.forward",
    "موديل_2_فيك_ترين_وتيلس_إلى_بيبيلين": "model2vec.train.utils.to_pipeline",
    "موديل_2_فيك_ترين_وتيلس_سيد_يفيريثينج": "model2vec.train.utils.seed_everything",
    "موديل_2_فيك_ترين_وتيلس_قسّم_ينديسيس": "model2vec.train.utils.split_indices",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل": "model2vec.sparse.SparseStaticModel",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ساتورات": "model2vec.sparse.SparseStaticModel.saturate",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ساف_بريترينيد": "model2vec.sparse.SparseStaticModel.save_pretrained",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_فروم_بريترينيد": "model2vec.sparse.SparseStaticModel.from_pretrained",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود": "model2vec.sparse.SparseStaticModel.encode",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود_دوكومينت": "model2vec.sparse.SparseStaticModel.encode_document",
    "موديل_2_فيك_سبارس_سبارس_ستاتيك_موديل_ينكود_كويري": "model2vec.sparse.SparseStaticModel.encode_query",
    "موديل_2_فيك_فوكابولاري_كوانتيزاتيون_كوانتيز_فوكابولاري": "model2vec.vocabulary_quantization.quantize_vocabulary",
    "موديل_2_فيك_كوانتيزاتيون_D_نوع": "model2vec.quantization.DType",
    "موديل_2_فيك_كوانتيزاتيون_كوانتيز_اند_ريدوك_ديم": "model2vec.quantization.quantize_and_reduce_dim",
    "موديل_2_فيك_كوانتيزاتيون_كوانتيز_يمبيدينجس": "model2vec.quantization.quantize_embeddings",
    "موديل_2_فيك_موديل_ستاتيك_موديل": "model2vec.model.StaticModel",
    "موديل_2_فيك_موديل_ستاتيك_موديل_ساف_بريترينيد": "model2vec.model.StaticModel.save_pretrained",
    "موديل_2_فيك_موديل_ستاتيك_موديل_فروم_بريترينيد": "model2vec.model.StaticModel.from_pretrained",
    "موديل_2_فيك_موديل_ستاتيك_موديل_ينكود": "model2vec.model.StaticModel.encode",
    "موديل_2_فيك_موديل_ستاتيك_موديل_ينكود_اس_تسلسل": "model2vec.model.StaticModel.encode_as_sequence",
    "موديل_2_فيك_موديل_كوانتيز_موديل": "model2vec.model.quantize_model",
    "موديل_2_فيك_موديلكاردس_موديلكاردس_إنشاء_موديل_كارد": "model2vec.modelcards.modelcards.create_model_card",
    "موديل_2_فيك_موديلكاردس_موديلكاردس_جلب_ميتاداتا_فروم_ريدم": "model2vec.modelcards.modelcards.get_metadata_from_readme",
    "موديل_2_فيك_وتيلس_جلب_باكاج_يكستراس": "model2vec.utils.get_package_extras",
    "موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول": "model2vec.utils.SafeOpenProtocol",
    "موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_جلب_تينسور": "model2vec.utils.SafeOpenProtocol.get_tensor",
    "موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_مفاتيح": "model2vec.utils.SafeOpenProtocol.keys",
    "موديل_2_فيك_وتيلس_ساف_افتح_بروتوكول_ميتاداتا": "model2vec.utils.SafeOpenProtocol.metadata",
    "موديل_2_فيك_وتيلس_يمبورتابل": "model2vec.utils.importable",
    "موديل_2_فيك_ينفيرينك_ملب_MLP_رأس": "model2vec.inference.mlp.MLPHead",
    "موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_بروبا": "model2vec.inference.mlp.MLPHead.predict_proba",
    "موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_ريجريسيون": "model2vec.inference.mlp.MLPHead.predict_regression",
    "موديل_2_فيك_ينفيرينك_ملب_MLP_رأس_بريديكت_فهرس": "model2vec.inference.mlp.MLPHead.predict_index",
    "موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون": "model2vec.inference.mlp.Activation",
    "موديل_2_فيك_ينفيرينك_ملب_لير": "model2vec.inference.mlp.Layer",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين": "model2vec.inference.model.StaticModelPipeline",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بريديكت": "model2vec.inference.model.StaticModelPipeline.predict",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بريديكت_بروبا": "model2vec.inference.model.StaticModelPipeline.predict_proba",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_بوش_إلى_هوب": "model2vec.inference.model.StaticModelPipeline.push_to_hub",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_ساف_بريترينيد": "model2vec.inference.model.StaticModelPipeline.save_pretrained",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_فروم_بريترينيد": "model2vec.inference.model.StaticModelPipeline.from_pretrained",
    "موديل_2_فيك_ينفيرينك_موديل_ستاتيك_موديل_بيبيلين_يفالوات": "model2vec.inference.model.StaticModelPipeline.evaluate",
    "موديل_2_فيك_ينفيرينك_موديل_كونفيرت_ليجاسي_بيبيلين": "model2vec.inference.model.convert_legacy_pipeline",
    "موديل_2_فيك_ينفيرينك_يفالواتيون_يفالوات_سينجل_ور_مولتي_لابيل": "model2vec.inference.evaluation.evaluate_single_or_multi_label",
}

MODEL2VEC_CONSTS = {
    "موديل_2_فيك_أساس_افتراضي_MAX_طول": "model2vec.base.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_DATA_KEY": "model2vec.persistence.persistence.SPARSE_DATA_KEY",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_SHAPE_KEY": "model2vec.persistence.persistence.SPARSE_SHAPE_KEY",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_يندبتر_KEY": "model2vec.persistence.persistence.SPARSE_INDPTR_KEY",
    "موديل_2_فيك_بيرسيستينك_بيرسيستينك_سبارس_ينديسيس_KEY": "model2vec.persistence.persistence.SPARSE_INDICES_KEY",
    "موديل_2_فيك_بيرسيستينك_هف_HF_HUB_CACHE": "model2vec.persistence.hf.HF_HUB_CACHE",
    "موديل_2_فيك_ترين_أزواج_MAX_فاليداتيون_SIZE": "model2vec.train.pairs.MAX_VALIDATION_SIZE",
    "موديل_2_فيك_ترين_أزواج_افتراضي_MAX_طول": "model2vec.train.pairs.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_ترين_أزواج_افتراضي_عشوائي_SEED": "model2vec.train.pairs.DEFAULT_RANDOM_SEED",
    "موديل_2_فيك_ترين_أساس_MAX_فاليداتيون_SIZE": "model2vec.train.base.MAX_VALIDATION_SIZE",
    "موديل_2_فيك_ترين_أساس_افتراضي_MAX_طول": "model2vec.train.base.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_ترين_أساس_افتراضي_عشوائي_SEED": "model2vec.train.base.DEFAULT_RANDOM_SEED",
    "موديل_2_فيك_ترين_داتاسيت_LABEL_كولومن": "model2vec.train.dataset.LABEL_COLUMN",
    "موديل_2_فيك_ترين_داتاسيت_TEXT_A_كولومن": "model2vec.train.dataset.TEXT_A_COLUMN",
    "موديل_2_فيك_ترين_داتاسيت_TEXT_B_كولومن": "model2vec.train.dataset.TEXT_B_COLUMN",
    "موديل_2_فيك_ترين_داتاسيت_TEXT_كولومن": "model2vec.train.dataset.TEXT_COLUMN",
    "موديل_2_فيك_ترين_سيميلاريتي_افتراضي_MAX_طول": "model2vec.train.similarity.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_ترين_سيميلاريتي_افتراضي_عشوائي_SEED": "model2vec.train.similarity.DEFAULT_RANDOM_SEED",
    "موديل_2_فيك_ترين_كلاسيفير_افتراضي_MAX_طول": "model2vec.train.classifier.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_ترين_كلاسيفير_افتراضي_عشوائي_SEED": "model2vec.train.classifier.DEFAULT_RANDOM_SEED",
    "موديل_2_فيك_ترين_وتيلس_MAX_فاليداتيون_SIZE": "model2vec.train.utils.MAX_VALIDATION_SIZE",
    "موديل_2_فيك_ترين_وتيلس_TYPE_تشيكينج": "model2vec.train.utils.TYPE_CHECKING",
    "موديل_2_فيك_ترين_وتيلس_افتراضي_عشوائي_SEED": "model2vec.train.utils.DEFAULT_RANDOM_SEED",
    "موديل_2_فيك_سبارس_افتراضي_MAX_طول": "model2vec.sparse.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_سبارس_سبارس_DATA_KEY": "model2vec.sparse.SPARSE_DATA_KEY",
    "موديل_2_فيك_سبارس_سبارس_SHAPE_KEY": "model2vec.sparse.SPARSE_SHAPE_KEY",
    "موديل_2_فيك_سبارس_سبارس_يندبتر_KEY": "model2vec.sparse.SPARSE_INDPTR_KEY",
    "موديل_2_فيك_سبارس_سبارس_ينديسيس_KEY": "model2vec.sparse.SPARSE_INDICES_KEY",
    "موديل_2_فيك_موديل_افتراضي_MAX_طول": "model2vec.model.DEFAULT_MAX_LENGTH",
    "موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_سوفتماكس": "model2vec.inference.mlp.Activation.SOFTMAX",
    "موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_سيجمويد": "model2vec.inference.mlp.Activation.SIGMOID",
    "موديل_2_فيك_ينفيرينك_ملب_اكتيفاتيون_يدينتيتي": "model2vec.inference.mlp.Activation.IDENTITY",
}

IMPORT_MODULES = ['model2vec', 'model2vec.base', 'model2vec.inference.evaluation', 'model2vec.inference.mlp', 'model2vec.inference.model', 'model2vec.model', 'model2vec.modelcards.modelcards', 'model2vec.persistence.datamodels', 'model2vec.persistence.hf', 'model2vec.persistence.persistence', 'model2vec.persistence.utils', 'model2vec.quantization', 'model2vec.sparse', 'model2vec.train.base', 'model2vec.train.classifier', 'model2vec.train.dataset', 'model2vec.train.pairs', 'model2vec.train.regression', 'model2vec.train.similarity', 'model2vec.train.trainer', 'model2vec.train.utils', 'model2vec.types', 'model2vec.utils', 'model2vec.vocabulary_quantization']
IMPORT_CHECK = r"(?<![\w.])(?:model2vec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODEL2VEC_HELP = [
    "# model2vec - مكتبة model2vec للغة APL",
]

_MODEL2VEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _model2vec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODEL2VEC_CONSTS:
        return MODEL2VEC_CONSTS[word]
    if word in MODEL2VEC_FUNCS:
        return MODEL2VEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODEL2VEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODEL2VEC_TOKEN.sub(_model2vec_replace, text)
