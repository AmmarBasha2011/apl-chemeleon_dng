"""مولّد تلقائياً — مكتبة chemeleon_dng لـ APL.

مكتبة chemeleon_dng للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chemeleon_dng، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHEMELEON_DNG_FUNCS = {
    "تشيميليون_دنج_أساس_مودول_أساس_مودول": "chemeleon_dng.base_module.BaseModule",
    "تشيميليون_دنج_أساس_مودول_أساس_مودول_ترينينج_ستيب": "chemeleon_dng.base_module.BaseModule.training_step",
    "تشيميليون_دنج_أساس_مودول_أساس_مودول_فاليداتيون_ستيب": "chemeleon_dng.base_module.BaseModule.validation_step",
    "تشيميليون_دنج_أساس_مودول_أساس_مودول_كالكولات_لوس": "chemeleon_dng.base_module.BaseModule.calculate_loss",
    "تشيميليون_دنج_أساس_مودول_أساس_مودول_كونفيجور_وبتيميزيرس": "chemeleon_dng.base_module.BaseModule.configure_optimizers",
    "تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_باتش_إلى_اتومس_قائمة": "chemeleon_dng.dataset.dataset_util.batch_to_atoms_list",
    "تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_باتش_إلى_ستروكتور_قائمة": "chemeleon_dng.dataset.dataset_util.batch_to_structure_list",
    "تشيميليون_دنج_داتاسيت_داتاسيت_وتيل_بمج_ستروكتور_إلى_بيج_بيانات": "chemeleon_dng.dataset.dataset_util.pmg_structure_to_pyg_data",
    "تشيميليون_دنج_داتاسيت_مب_داتاسيت_MP_داتاسيت": "chemeleon_dng.dataset.mp_dataset.MPDataset",
    "تشيميليون_دنج_داتامودول_بيانات_مودول": "chemeleon_dng.datamodule.DataModule",
    "تشيميليون_دنج_داتامودول_بيانات_مودول_ترين_داتالودير": "chemeleon_dng.datamodule.DataModule.train_dataloader",
    "تشيميليون_دنج_داتامودول_بيانات_مودول_تيست_داتالودير": "chemeleon_dng.datamodule.DataModule.test_dataloader",
    "تشيميليون_دنج_داتامودول_بيانات_مودول_سيتوب": "chemeleon_dng.datamodule.DataModule.setup",
    "تشيميليون_دنج_داتامودول_بيانات_مودول_فال_داتالودير": "chemeleon_dng.datamodule.DataModule.val_dataloader",
    "تشيميليون_دنج_دونلود_وتيل_جلب_تشيكبوينت_مسار": "chemeleon_dng.download_util.get_checkpoint_path",
    "تشيميليون_دنج_دونلود_وتيل_دونلود_ملف": "chemeleon_dng.download_util.download_file",
    "تشيميليون_دنج_دونلود_وتيل_يكستراكت_تار_جز": "chemeleon_dng.download_util.extract_tar_gz",
    "تشيميليون_دنج_دونلود_وتيل_ينسور_تشيكبوينتس_دونلوديد": "chemeleon_dng.download_util.ensure_checkpoints_downloaded",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_جلب_ناميد_بيتا_ستشيدول": "chemeleon_dng.diffusion.diffusion_scheduler.get_named_beta_schedule",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_ريسيبروكال_بيتا_ستشيدول": "chemeleon_dng.diffusion.diffusion_scheduler.reciprocal_beta_schedule",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_كوسين_بيتا_ستشيدول": "chemeleon_dng.diffusion.diffusion_scheduler.cosine_beta_schedule",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_ستشيدولير_ونيفورم_عينة_ت": "chemeleon_dng.diffusion.diffusion_scheduler.uniform_sample_t",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول": "chemeleon_dng.diffusion.diffusion_module.DiffusionModule",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_ب_عينة": "chemeleon_dng.diffusion.diffusion_module.DiffusionModule.p_sample",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_تاسك": "chemeleon_dng.diffusion.diffusion_module.DiffusionModuleTask",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_عينة": "chemeleon_dng.diffusion.diffusion_module.DiffusionModule.sample",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_ق_عينة": "chemeleon_dng.diffusion.diffusion_module.DiffusionModule.q_sample",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_مودول_كالكولات_لوس": "chemeleon_dng.diffusion.diffusion_module.DiffusionModule.calculate_loss",
    "تشيميليون_دنج_ديفوسيون_ديفوسيون_مودول_ديفوسيون_نوع": "chemeleon_dng.diffusion.diffusion_module.DiffusionType",
    "تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس": "chemeleon_dng.diffusion.models.base.DiffusionModelBase",
    "تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس_ب_عينة": "chemeleon_dng.diffusion.models.base.DiffusionModelBase.p_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_أساس_ديفوسيون_موديل_أساس_ق_عينة": "chemeleon_dng.diffusion.models.base.DiffusionModelBase.q_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM": "chemeleon_dng.diffusion.models.d3pm.D3PM",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ب_عينة": "chemeleon_dng.diffusion.models.d3pm.D3PM.p_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ترينينج_لوس": "chemeleon_dng.diffusion.models.d3pm.D3PM.training_loss",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_جلب_ابسوربينج_ترانسيتيون_مات": "chemeleon_dng.diffusion.models.d3pm.D3PM.get_absorbing_transition_mat",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_عند": "chemeleon_dng.diffusion.models.d3pm.D3PM.at",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ق_بوستيريور_لوجيتس": "chemeleon_dng.diffusion.models.d3pm.D3PM.q_posterior_logits",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_ق_عينة": "chemeleon_dng.diffusion.models.d3pm.D3PM.q_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_د_3_بم_D3PM_كاتيجوريكال_كل_لوجيتس": "chemeleon_dng.diffusion.models.d3pm.D3PM.categorical_kl_logits",
    "تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM": "chemeleon_dng.diffusion.models.ddpm.DDPM",
    "تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ب_عينة": "chemeleon_dng.diffusion.models.ddpm.DDPM.p_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ب_متوسط_اند_فار": "chemeleon_dng.diffusion.models.ddpm.DDPM.p_mean_and_var",
    "تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ترينينج_لوس": "chemeleon_dng.diffusion.models.ddpm.DDPM.training_loss",
    "تشيميليون_دنج_ديفوسيون_موديلس_دبم_DDPM_ق_عينة": "chemeleon_dng.diffusion.models.ddpm.DDPM.q_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM": "chemeleon_dng.diffusion.models.dsm.DSM",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ب_عينة": "chemeleon_dng.diffusion.models.dsm.DSM.p_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ب_متوسط_اند_فار": "chemeleon_dng.diffusion.models.dsm.DSM.p_mean_and_var",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ترينينج_لوس": "chemeleon_dng.diffusion.models.dsm.DSM.training_loss",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_DSM_ق_عينة": "chemeleon_dng.diffusion.models.dsm.DSM.q_sample",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_ب_ورابيد_نورمال": "chemeleon_dng.diffusion.models.dsm.p_wrapped_normal",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_جلب_سيجما_نورم": "chemeleon_dng.diffusion.models.dsm.get_sigma_norm",
    "تشيميليون_دنج_ديفوسيون_موديلس_دسم_د_سجل_ب_ورابيد_نورمال": "chemeleon_dng.diffusion.models.dsm.d_log_p_wrapped_normal",
    "تشيميليون_دنج_ستشيما_تراجيكتوري": "chemeleon_dng.schema.Trajectory",
    "تشيميليون_دنج_ستشيما_تراجيكتوري_جلب_اتومس": "chemeleon_dng.schema.Trajectory.get_atoms",
    "تشيميليون_دنج_ستشيما_تراجيكتوري_جلب_تراجيكتوري": "chemeleon_dng.schema.Trajectory.get_trajectory",
    "تشيميليون_دنج_ستشيما_كريستال_باتش": "chemeleon_dng.schema.CrystalBatch",
    "تشيميليون_دنج_سكاتير_سكاتير_ستد": "chemeleon_dng.scatter.scatter_std",
    "تشيميليون_دنج_سكاتير_سكاتير_متوسط": "chemeleon_dng.scatter.scatter_mean",
    "تشيميليون_دنج_سكاتير_سكاتير_مجموع": "chemeleon_dng.scatter.scatter_sum",
    "تشيميليون_دنج_سكريبت_وتيل_إنشاء_ديفوسيون_مودول": "chemeleon_dng.script_util.create_diffusion_module",
    "تشيميليون_دنج_سكريبت_وتيل_إنشاء_رينفورك_مودول": "chemeleon_dng.script_util.create_reinforce_module",
    "تشيميليون_دنج_سكريبت_وتيل_إنشاء_موديل": "chemeleon_dng.script_util.create_model",
    "تشيميليون_دنج_عينة_عينة": "chemeleon_dng.sample.sample",
    "تشيميليون_دنج_عينة_عينة_دنج": "chemeleon_dng.sample.sample_dng",
    "تشيميليون_دنج_عينة_عينة_كسب": "chemeleon_dng.sample.sample_csp",
    "تشيميليون_دنج_عينة_مين": "chemeleon_dng.sample.main",
    "تشيميليون_دنج_كسبنيت_CSP_لير": "chemeleon_dng.cspnet.CSPLayer",
    "تشيميليون_دنج_كسبنيت_CSP_لير_فوروارد": "chemeleon_dng.cspnet.CSPLayer.forward",
    "تشيميليون_دنج_كسبنيت_CSP_لير_نود_موديل": "chemeleon_dng.cspnet.CSPLayer.node_model",
    "تشيميليون_دنج_كسبنيت_CSP_لير_يدج_موديل": "chemeleon_dng.cspnet.CSPLayer.edge_model",
    "تشيميليون_دنج_كسبنيت_CSP_نيت": "chemeleon_dng.cspnet.CSPNet",
    "تشيميليون_دنج_كسبنيت_CSP_نيت_تاسك": "chemeleon_dng.cspnet.CSPNetTask",
    "تشيميليون_دنج_كسبنيت_CSP_نيت_جين_يدجيس": "chemeleon_dng.cspnet.CSPNet.gen_edges",
    "تشيميليون_دنج_كسبنيت_CSP_نيت_فوروارد": "chemeleon_dng.cspnet.CSPNet.forward",
    "تشيميليون_دنج_كسبنيت_سينوسويدال_وقت_يمبيدينجس": "chemeleon_dng.cspnet.SinusoidalTimeEmbeddings",
    "تشيميليون_دنج_كسبنيت_سينوسويدال_وقت_يمبيدينجس_فوروارد": "chemeleon_dng.cspnet.SinusoidalTimeEmbeddings.forward",
    "تشيميليون_دنج_كسبنيت_سينوسويدس_يمبيدينج": "chemeleon_dng.cspnet.SinusoidsEmbedding",
    "تشيميليون_دنج_كسبنيت_سينوسويدس_يمبيدينج_فوروارد": "chemeleon_dng.cspnet.SinusoidsEmbedding.forward",
    "تشيميليون_دنج_كسبنيت_فيلم_لير": "chemeleon_dng.cspnet.FilmLayer",
    "تشيميليون_دنج_كسبنيت_فيلم_لير_فوروارد": "chemeleon_dng.cspnet.FilmLayer.forward",
}

CHEMELEON_DNG_CONSTS = {
    "تشيميليون_دنج_دونلود_وتيل_فيجشار_URL": "chemeleon_dng.download_util.FIGSHARE_URL",
}

IMPORT_MODULES = ['chemeleon_dng', 'chemeleon_dng.base_module', 'chemeleon_dng.cspnet', 'chemeleon_dng.datamodule', 'chemeleon_dng.dataset.dataset_util', 'chemeleon_dng.dataset.mp_dataset', 'chemeleon_dng.diffusion.diffusion_module', 'chemeleon_dng.diffusion.diffusion_scheduler', 'chemeleon_dng.diffusion.models.base', 'chemeleon_dng.diffusion.models.d3pm', 'chemeleon_dng.diffusion.models.ddpm', 'chemeleon_dng.diffusion.models.dsm', 'chemeleon_dng.download_util', 'chemeleon_dng.sample', 'chemeleon_dng.scatter', 'chemeleon_dng.schema', 'chemeleon_dng.script_util']
IMPORT_CHECK = r"(?<![\w.])(?:chemeleon_dng)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHEMELEON_DNG_HELP = [
    "# chemeleon_dng - مكتبة chemeleon_dng للغة APL",
]

_CHEMELEON_DNG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chemeleon_dng_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHEMELEON_DNG_CONSTS:
        return CHEMELEON_DNG_CONSTS[word]
    if word in CHEMELEON_DNG_FUNCS:
        return CHEMELEON_DNG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHEMELEON_DNG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHEMELEON_DNG_TOKEN.sub(_chemeleon_dng_replace, text)
