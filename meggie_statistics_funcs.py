"""مولّد تلقائياً — مكتبة meggie_statistics لـ APL.

مكتبة meggie_statistics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meggie_statistics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEGGIE_STATISTICS_FUNCS = {
    "ميجي_إحصاءات_اكتيونس_تفر_بيرموتاتيون_تيست_بيرموتاتيون_تيست": "meggie_statistics.actions.tfr_permutation_test.PermutationTest",
    "ميجي_إحصاءات_اكتيونس_تفر_بيرموتاتيون_تيست_بيرموتاتيون_تيست_شغّل": "meggie_statistics.actions.tfr_permutation_test.PermutationTest.run",
    "ميجي_إحصاءات_اكتيونس_تفر_بيرموتاتيون_تيست_بيرموتاتيون_تيست_هاندلير": "meggie_statistics.actions.tfr_permutation_test.PermutationTest.handler",
    "ميجي_إحصاءات_اكتيونس_تفر_بيرموتاتيون_تيست_كونترولير_تفر_شغّل_بيرموتاتيون_تيست": "meggie_statistics.actions.tfr_permutation_test.controller.tfr.run_permutation_test",
    "ميجي_إحصاءات_اكتيونس_سبيكتروم_بيرموتاتيون_تيست_بيرموتاتيون_تيست": "meggie_statistics.actions.spectrum_permutation_test.PermutationTest",
    "ميجي_إحصاءات_اكتيونس_سبيكتروم_بيرموتاتيون_تيست_بيرموتاتيون_تيست_شغّل": "meggie_statistics.actions.spectrum_permutation_test.PermutationTest.run",
    "ميجي_إحصاءات_اكتيونس_سبيكتروم_بيرموتاتيون_تيست_بيرموتاتيون_تيست_هاندلير": "meggie_statistics.actions.spectrum_permutation_test.PermutationTest.handler",
    "ميجي_إحصاءات_اكتيونس_سبيكتروم_بيرموتاتيون_تيست_كونترولير_سبيكتروم_شغّل_بيرموتاتيون_تيست": "meggie_statistics.actions.spectrum_permutation_test.controller.spectrum.run_permutation_test",
    "ميجي_إحصاءات_اكتيونس_يفوكيد_بيرموتاتيون_تيست_بيرموتاتيون_تيست": "meggie_statistics.actions.evoked_permutation_test.PermutationTest",
    "ميجي_إحصاءات_اكتيونس_يفوكيد_بيرموتاتيون_تيست_بيرموتاتيون_تيست_شغّل": "meggie_statistics.actions.evoked_permutation_test.PermutationTest.run",
    "ميجي_إحصاءات_اكتيونس_يفوكيد_بيرموتاتيون_تيست_بيرموتاتيون_تيست_هاندلير": "meggie_statistics.actions.evoked_permutation_test.PermutationTest.handler",
    "ميجي_إحصاءات_اكتيونس_يفوكيد_بيرموتاتيون_تيست_كونترولير_يفوكيد_شغّل_بيرموتاتيون_تيست": "meggie_statistics.actions.evoked_permutation_test.controller.evoked.run_permutation_test",
    "ميجي_إحصاءات_وتيليتيس_إحصاءات_بلوت_بيرموتاتيون_ريسولتس": "meggie_statistics.utilities.stats.plot_permutation_results",
    "ميجي_إحصاءات_وتيليتيس_إحصاءات_ريبورت_بيرموتاتيون_ريسولتس": "meggie_statistics.utilities.stats.report_permutation_results",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_مين_بيرموتاتيون_تيست_ديالوج": "meggie_statistics.utilities.dialogs.permutationTestDialogMain.PermutationTestDialog",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_مين_بيرموتاتيون_تيست_ديالوج_اكسيبت": "meggie_statistics.utilities.dialogs.permutationTestDialogMain.PermutationTestDialog.accept",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_مين_بيرموتاتيون_تيست_ديالوج_عند_بوش_بوتون_جراوبس_كليكيد": "meggie_statistics.utilities.dialogs.permutationTestDialogMain.PermutationTestDialog.on_pushButtonGroups_clicked",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_وي_وي_بيرموتاتيون_تيست_ديالوج": "meggie_statistics.utilities.dialogs.permutationTestDialogUi.Ui_permutationTestDialog",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_وي_وي_بيرموتاتيون_تيست_ديالوج_ريترانسلات_وي": "meggie_statistics.utilities.dialogs.permutationTestDialogUi.Ui_permutationTestDialog.retranslateUi",
    "ميجي_إحصاءات_وتيليتيس_ديالوجس_بيرموتاتيون_تيست_ديالوج_وي_وي_بيرموتاتيون_تيست_ديالوج_سيتوب_وي": "meggie_statistics.utilities.dialogs.permutationTestDialogUi.Ui_permutationTestDialog.setupUi",
}

MEGGIE_STATISTICS_CONSTS = {
}

IMPORT_MODULES = ['meggie_statistics', 'meggie_statistics.actions.evoked_permutation_test', 'meggie_statistics.actions.evoked_permutation_test.controller.evoked', 'meggie_statistics.actions.spectrum_permutation_test', 'meggie_statistics.actions.spectrum_permutation_test.controller.spectrum', 'meggie_statistics.actions.tfr_permutation_test', 'meggie_statistics.actions.tfr_permutation_test.controller.tfr', 'meggie_statistics.utilities.dialogs.permutationTestDialogMain', 'meggie_statistics.utilities.dialogs.permutationTestDialogUi', 'meggie_statistics.utilities.stats']
IMPORT_CHECK = r"(?<![\w.])(?:meggie_statistics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEGGIE_STATISTICS_HELP = [
    "# meggie_statistics - مكتبة meggie_statistics للغة APL",
]

_MEGGIE_STATISTICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meggie_statistics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEGGIE_STATISTICS_CONSTS:
        return MEGGIE_STATISTICS_CONSTS[word]
    if word in MEGGIE_STATISTICS_FUNCS:
        return MEGGIE_STATISTICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEGGIE_STATISTICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEGGIE_STATISTICS_TOKEN.sub(_meggie_statistics_replace, text)
