"""مولّد تلقائياً — مكتبة pyvcd لـ APL.

مكتبة vcd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vcd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYVCD_FUNCS = {
    "فكد_جتكو_GTKW_ساف": "vcd.gtkw.GTKWSave",
    "فكد_جتكو_GTKW_ساف_باتيرن_تراك": "vcd.gtkw.GTKWSave.pattern_trace",
    "فكد_جتكو_GTKW_ساف_بداية_جمّع": "vcd.gtkw.GTKWSave.begin_group",
    "فكد_جتكو_GTKW_ساف_بلانك": "vcd.gtkw.GTKWSave.blank",
    "فكد_جتكو_GTKW_ساف_بوس": "vcd.gtkw.GTKWSave.pos",
    "فكد_جتكو_GTKW_ساف_تراك": "vcd.gtkw.GTKWSave.trace",
    "فكد_جتكو_GTKW_ساف_تراك_بيت": "vcd.gtkw.GTKWSave.trace_bit",
    "فكد_جتكو_GTKW_ساف_تراك_بيتس": "vcd.gtkw.GTKWSave.trace_bits",
    "فكد_جتكو_GTKW_ساف_تراك_كومبينيد": "vcd.gtkw.GTKWSave.trace_combined",
    "فكد_جتكو_GTKW_ساف_تريوبين": "vcd.gtkw.GTKWSave.treeopen",
    "فكد_جتكو_GTKW_ساف_تيميستارت": "vcd.gtkw.GTKWSave.timestart",
    "فكد_جتكو_GTKW_ساف_جمّع": "vcd.gtkw.GTKWSave.group",
    "فكد_جتكو_GTKW_ساف_حجم": "vcd.gtkw.GTKWSave.size",
    "فكد_جتكو_GTKW_ساف_دومبفيل": "vcd.gtkw.GTKWSave.dumpfile",
    "فكد_جتكو_GTKW_ساف_دومبفيل_حجم": "vcd.gtkw.GTKWSave.dumpfile_size",
    "فكد_جتكو_GTKW_ساف_دومبفيل_متيم": "vcd.gtkw.GTKWSave.dumpfile_mtime",
    "فكد_جتكو_GTKW_ساف_زوم_ماركيرس": "vcd.gtkw.GTKWSave.zoom_markers",
    "فكد_جتكو_GTKW_ساف_سافيفيل": "vcd.gtkw.GTKWSave.savefile",
    "فكد_جتكو_GTKW_ساف_ست_يكسبانديد": "vcd.gtkw.GTKWSave.sst_expanded",
    "فكد_جتكو_GTKW_ساف_سيجنالس_ويدث": "vcd.gtkw.GTKWSave.signals_width",
    "فكد_جتكو_GTKW_ساف_كومينت": "vcd.gtkw.GTKWSave.comment",
    "فكد_جتكو_GTKW_ساف_نهاية_جمّع": "vcd.gtkw.GTKWSave.end_group",
    "فكد_جتكو_GTKW_علم": "vcd.gtkw.GTKWFlag",
    "فكد_جتكو_GTKW_كولور": "vcd.gtkw.GTKWColor",
    "فكد_جتكو_ديكود_أعلام": "vcd.gtkw.decode_flags",
    "فكد_جتكو_سباون_جتكواف_ينتيراكتيف": "vcd.gtkw.spawn_gtkwave_interactive",
    "فكد_جتكو_ماك_ترجمة_صفّي": "vcd.gtkw.make_translation_filter",
    "فكد_ريدير_VCD_بارس_خطأ": "vcd.reader.VCDParseError",
    "فكد_ريدير_توكين": "vcd.reader.Token",
    "فكد_ريدير_توكين_كيند": "vcd.reader.TokenKind",
    "فكد_ريدير_توكينيز": "vcd.reader.tokenize",
    "فكد_ريدير_ريل_تشانج": "vcd.reader.RealChange",
    "فكد_ريدير_سبان": "vcd.reader.Span",
    "فكد_ريدير_سكالار_تشانج": "vcd.reader.ScalarChange",
    "فكد_ريدير_سكوب_ديكل": "vcd.reader.ScopeDecl",
    "فكد_ريدير_فار_ديكل": "vcd.reader.VarDecl",
    "فكد_ريدير_فيكتور_تشانج": "vcd.reader.VectorChange",
    "فكد_ريدير_لوكاتيون": "vcd.reader.Location",
    "فكد_ريدير_نص_تشانج": "vcd.reader.StringChange",
    "فكد_كومون_تيميسكال": "vcd.common.Timescale",
    "فكد_كومون_تيميسكال_فروم_نص": "vcd.common.Timescale.from_str",
    "فكد_كومون_تيميسكال_ماجنيتود": "vcd.common.TimescaleMagnitude",
    "فكد_كومون_تيميسكال_ونيت": "vcd.common.TimescaleUnit",
    "فكد_كومون_سكوب_نوع": "vcd.common.ScopeType",
    "فكد_كومون_فار_نوع": "vcd.common.VarType",
    "فكد_وريتير_VCD_فاس_خطأ": "vcd.writer.VCDPhaseError",
    "فكد_وريتير_VCD_وريتير": "vcd.writer.VCDWriter",
    "فكد_وريتير_VCD_وريتير_أغلق": "vcd.writer.VCDWriter.close",
    "فكد_وريتير_VCD_وريتير_تشانج": "vcd.writer.VCDWriter.change",
    "فكد_وريتير_VCD_وريتير_ريجيستير_الياس": "vcd.writer.VCDWriter.register_alias",
    "فكد_وريتير_VCD_وريتير_ريجيستير_فار": "vcd.writer.VCDWriter.register_var",
    "فكد_وريتير_VCD_وريتير_ضبط_سكوب_نوع": "vcd.writer.VCDWriter.set_scope_type",
    "فكد_وريتير_VCD_وريتير_فرّغ_عند": "vcd.writer.VCDWriter.dump_on",
    "فكد_وريتير_VCD_وريتير_فرّغ_وف": "vcd.writer.VCDWriter.dump_off",
    "فكد_وريتير_VCD_وريتير_فلوش": "vcd.writer.VCDWriter.flush",
    "فكد_وريتير_ريل_فاريابل": "vcd.writer.RealVariable",
    "فكد_وريتير_ريل_فاريابل_فورمات_قيمة": "vcd.writer.RealVariable.format_value",
    "فكد_وريتير_سكالار_فاريابل": "vcd.writer.ScalarVariable",
    "فكد_وريتير_سكالار_فاريابل_فرّغ_وف": "vcd.writer.ScalarVariable.dump_off",
    "فكد_وريتير_سكالار_فاريابل_فورمات_قيمة": "vcd.writer.ScalarVariable.format_value",
    "فكد_وريتير_فاريابل": "vcd.writer.Variable",
    "فكد_وريتير_فاريابل_فرّغ": "vcd.writer.Variable.dump",
    "فكد_وريتير_فاريابل_فرّغ_وف": "vcd.writer.Variable.dump_off",
    "فكد_وريتير_فاريابل_فورمات_قيمة": "vcd.writer.Variable.format_value",
    "فكد_وريتير_فيكتور_فاريابل": "vcd.writer.VectorVariable",
    "فكد_وريتير_فيكتور_فاريابل_فرّغ_وف": "vcd.writer.VectorVariable.dump_off",
    "فكد_وريتير_فيكتور_فاريابل_فورمات_قيمة": "vcd.writer.VectorVariable.format_value",
    "فكد_وريتير_كومباوند_فيكتور_فاريابل": "vcd.writer.CompoundVectorVariable",
    "فكد_وريتير_كومباوند_فيكتور_فاريابل_فرّغ_وف": "vcd.writer.CompoundVectorVariable.dump_off",
    "فكد_وريتير_كومباوند_فيكتور_فاريابل_فورمات_قيمة": "vcd.writer.CompoundVectorVariable.format_value",
    "فكد_وريتير_نص_فاريابل": "vcd.writer.StringVariable",
    "فكد_وريتير_نص_فاريابل_فورمات_قيمة": "vcd.writer.StringVariable.format_value",
    "فكد_وريتير_يفينت_فاريابل": "vcd.writer.EventVariable",
    "فكد_وريتير_يفينت_فاريابل_فرّغ": "vcd.writer.EventVariable.dump",
    "فكد_وريتير_يفينت_فاريابل_فورمات_قيمة": "vcd.writer.EventVariable.format_value",
}

PYVCD_CONSTS = {
}

IMPORT_MODULES = ['vcd', 'vcd.common', 'vcd.gtkw', 'vcd.reader', 'vcd.writer']
IMPORT_CHECK = r"(?<![\w.])(?:vcd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYVCD_HELP = [
    "# pyvcd - مكتبة vcd للغة APL",
]

_PYVCD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyvcd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYVCD_CONSTS:
        return PYVCD_CONSTS[word]
    if word in PYVCD_FUNCS:
        return PYVCD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYVCD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYVCD_TOKEN.sub(_pyvcd_replace, text)
