# مكتبة chemeleon_dng للغة APL

مكتبة chemeleon_dng للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chemeleon_dng`.

## التثبيت

```
عمار مكتبة تحميل chemeleon_dng
```

أو من داخل مشروعك:

```apl
استورد chemeleon_dng
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chemeleon_dng`، فلازم تكون متسطبة:

```
pip install chemeleon-dng
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 81، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشيميليون_دنج_أساس_مودول_أساس_مودول` | `chemeleon_dng.base_module.BaseModule` | دالة |
| `تشيميليون_دنج_أساس_مودول_أساس_مودول_ترينينج_ستيب` | `chemeleon_dng.base_module.BaseModule.training_step` | دالة |
| `تشيميليون_دنج_أساس_مودول_أساس_مودول_فاليداتيون_ستيب` | `chemeleon_dng.base_module.BaseModule.validation_step` | دالة |
| `تشيميليون_دنج_أساس_مودول_أساس_مودول_كالكولات_لوس` | `chemeleon_dng.base_module.BaseModule.calculate_loss` | دالة |
| `تشيميليون_دنج_أساس_مودول_أساس_مودول_كونفيجور_وبتيميزيرس` | `chemeleon_dng.base_module.BaseModule.configure_optimizers` | دالة |
| `تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_باتش_إلى_اتومس_قائمة` | `chemeleon_dng.dataset.dataset_util.batch_to_atoms_list` | دالة |
| `تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_باتش_إلى_ستروكتور_قائمة` | `chemeleon_dng.dataset.dataset_util.batch_to_structure_list` | دالة |
| `تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_بمج_ستروكتور_إلى_بيج_بيانات` | `chemeleon_dng.dataset.dataset_util.pmg_structure_to_pyg_data` | دالة |
| `تشيميليون_دنج_داتاسيت_مب_داتاسيت_MP_داتاسيت` | `chemeleon_dng.dataset.mp_dataset.MPDataset` | دالة |
| `تشيميليون_دنج_داتامودول_بيانات_مودول` | `chemeleon_dng.datamodule.DataModule` | دالة |
| `تشيميليون_دنج_داتامودول_بيانات_مودول_ترين_داتالودير` | `chemeleon_dng.datamodule.DataModule.train_dataloader` | دالة |
| `تشيميليون_دنج_داتامودول_بيانات_مودول_تيست_داتالودير` | `chemeleon_dng.datamodule.DataModule.test_dataloader` | دالة |
| `تشيميليون_دنج_داتامودول_بيانات_مودول_سيتوب` | `chemeleon_dng.datamodule.DataModule.setup` | دالة |
| `تشيميليون_دنج_داتامودول_بيانات_مودول_فال_داتالودير` | `chemeleon_dng.datamodule.DataModule.val_dataloader` | دالة |
| `تشيميليون_دنج_دونلود_وتيل_جلب_تشيكبوينت_مسار` | `chemeleon_dng.download_util.get_checkpoint_path` | دالة |
| `تشيميليون_دنج_دونلود_وتيل_دونلود_ملف` | `chemeleon_dng.download_util.download_file` | دالة |
| `تشيميليون_دنج_دونلود_وتيل_يكستراكت_تار_جز` | `chemeleon_dng.download_util.extract_tar_gz` | دالة |
| `تشيميليون_دنج_دونلود_وتيل_ينسور_تشيكبوينتس_دونلوديد` | `chemeleon_dng.download_util.ensure_checkpoints_downloaded` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_جلب_ناميد_بيتا_ستشيدول` | `chemeleon_dng.diffusion.diffusion_scheduler.get_named_beta_schedule` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_ريسيبروكال_بيتا_ستشيدول` | `chemeleon_dng.diffusion.diffusion_scheduler.reciprocal_beta_schedule` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_كوسين_بيتا_ستشيدول` | `chemeleon_dng.diffusion.diffusion_scheduler.cosine_beta_schedule` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_ونيفورم_عينة_ت` | `chemeleon_dng.diffusion.diffusion_scheduler.uniform_sample_t` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModule` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_ب_عينة` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModule.p_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_تاسك` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModuleTask` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_عينة` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModule.sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_ق_عينة` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModule.q_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_كالكولات_لوس` | `chemeleon_dng.diffusion.diffusion_module.DiffusionModule.calculate_loss` | دالة |
| `تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_نوع` | `chemeleon_dng.diffusion.diffusion_module.DiffusionType` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس` | `chemeleon_dng.diffusion.models.base.DiffusionModelBase` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس_ب_عينة` | `chemeleon_dng.diffusion.models.base.DiffusionModelBase.p_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس_ق_عينة` | `chemeleon_dng.diffusion.models.base.DiffusionModelBase.q_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM` | `chemeleon_dng.diffusion.models.d3pm.D3PM` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ب_عينة` | `chemeleon_dng.diffusion.models.d3pm.D3PM.p_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ترينينج_لوس` | `chemeleon_dng.diffusion.models.d3pm.D3PM.training_loss` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_جلب_ابسوربينج_ترانسيتيون_مات` | `chemeleon_dng.diffusion.models.d3pm.D3PM.get_absorbing_transition_mat` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_عند` | `chemeleon_dng.diffusion.models.d3pm.D3PM.at` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ق_بوستيريور_لوجيتس` | `chemeleon_dng.diffusion.models.d3pm.D3PM.q_posterior_logits` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ق_عينة` | `chemeleon_dng.diffusion.models.d3pm.D3PM.q_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_كاتيجوريكال_كل_لوجيتس` | `chemeleon_dng.diffusion.models.d3pm.D3PM.categorical_kl_logits` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM` | `chemeleon_dng.diffusion.models.ddpm.DDPM` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ب_عينة` | `chemeleon_dng.diffusion.models.ddpm.DDPM.p_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ب_متوسط_اند_فار` | `chemeleon_dng.diffusion.models.ddpm.DDPM.p_mean_and_var` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ترينينج_لوس` | `chemeleon_dng.diffusion.models.ddpm.DDPM.training_loss` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ق_عينة` | `chemeleon_dng.diffusion.models.ddpm.DDPM.q_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM` | `chemeleon_dng.diffusion.models.dsm.DSM` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ب_عينة` | `chemeleon_dng.diffusion.models.dsm.DSM.p_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ب_متوسط_اند_فار` | `chemeleon_dng.diffusion.models.dsm.DSM.p_mean_and_var` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ترينينج_لوس` | `chemeleon_dng.diffusion.models.dsm.DSM.training_loss` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ق_عينة` | `chemeleon_dng.diffusion.models.dsm.DSM.q_sample` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_ب_ورابيد_نورمال` | `chemeleon_dng.diffusion.models.dsm.p_wrapped_normal` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_جلب_سيجما_نورم` | `chemeleon_dng.diffusion.models.dsm.get_sigma_norm` | دالة |
| `تشيميليون_دنج_ديفوسيون_موديلس_دسم_د_سجل_ب_ورابيد_نورمال` | `chemeleon_dng.diffusion.models.dsm.d_log_p_wrapped_normal` | دالة |
| `تشيميليون_دنج_ستشيما_تراجيكتوري` | `chemeleon_dng.schema.Trajectory` | دالة |
| `تشيميليون_دنج_ستشيما_تراجيكتوري_جلب_اتومس` | `chemeleon_dng.schema.Trajectory.get_atoms` | دالة |
| `تشيميليون_دنج_ستشيما_تراجيكتوري_جلب_تراجيكتوري` | `chemeleon_dng.schema.Trajectory.get_trajectory` | دالة |
| `تشيميليون_دنج_ستشيما_كريستال_باتش` | `chemeleon_dng.schema.CrystalBatch` | دالة |
| `تشيميليون_دنج_سكاتير_سكاتير_ستد` | `chemeleon_dng.scatter.scatter_std` | دالة |
| `تشيميليون_دنج_سكاتير_سكاتير_متوسط` | `chemeleon_dng.scatter.scatter_mean` | دالة |
| `تشيميليون_دنج_سكاتير_سكاتير_مجموع` | `chemeleon_dng.scatter.scatter_sum` | دالة |
| `تشيميليون_دنج_سكريبت_وتيل_إنشاء_ديفوسيون_مودول` | `chemeleon_dng.script_util.create_diffusion_module` | دالة |
| `تشيميليون_دنج_سكريبت_وتيل_إنشاء_رينفورك_مودول` | `chemeleon_dng.script_util.create_reinforce_module` | دالة |
| `تشيميليون_دنج_سكريبت_وتيل_إنشاء_موديل` | `chemeleon_dng.script_util.create_model` | دالة |
| `تشيميليون_دنج_عينة_عينة` | `chemeleon_dng.sample.sample` | دالة |
| `تشيميليون_دنج_عينة_عينة_دنج` | `chemeleon_dng.sample.sample_dng` | دالة |
| `تشيميليون_دنج_عينة_عينة_كسب` | `chemeleon_dng.sample.sample_csp` | دالة |
| `تشيميليون_دنج_عينة_مين` | `chemeleon_dng.sample.main` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_لير` | `chemeleon_dng.cspnet.CSPLayer` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_لير_فوروارد` | `chemeleon_dng.cspnet.CSPLayer.forward` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_لير_نود_موديل` | `chemeleon_dng.cspnet.CSPLayer.node_model` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_لير_يدج_موديل` | `chemeleon_dng.cspnet.CSPLayer.edge_model` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_نيت` | `chemeleon_dng.cspnet.CSPNet` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_نيت_تاسك` | `chemeleon_dng.cspnet.CSPNetTask` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_نيت_جين_يدجيس` | `chemeleon_dng.cspnet.CSPNet.gen_edges` | دالة |
| `تشيميليون_دنج_كسبنيت_CSP_نيت_فوروارد` | `chemeleon_dng.cspnet.CSPNet.forward` | دالة |
| `تشيميليون_دنج_كسبنيت_سينوسويدال_وقت_يمبيدينجس` | `chemeleon_dng.cspnet.SinusoidalTimeEmbeddings` | دالة |
| `تشيميليون_دنج_كسبنيت_سينوسويدال_وقت_يمبيدينجس_فوروارد` | `chemeleon_dng.cspnet.SinusoidalTimeEmbeddings.forward` | دالة |
| `تشيميليون_دنج_كسبنيت_سينوسويدس_يمبيدينج` | `chemeleon_dng.cspnet.SinusoidsEmbedding` | دالة |
| `تشيميليون_دنج_كسبنيت_سينوسويدس_يمبيدينج_فوروارد` | `chemeleon_dng.cspnet.SinusoidsEmbedding.forward` | دالة |
| `تشيميليون_دنج_كسبنيت_فيلم_لير` | `chemeleon_dng.cspnet.FilmLayer` | دالة |
| `تشيميليون_دنج_كسبنيت_فيلم_لير_فوروارد` | `chemeleon_dng.cspnet.FilmLayer.forward` | دالة |
| `تشيميليون_دنج_دونلود_وتيل_فيجشار_URL` | `chemeleon_dng.download_util.FIGSHARE_URL` | ثابت |
