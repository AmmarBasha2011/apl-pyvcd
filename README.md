# مكتبة pyvcd للغة APL

مكتبة vcd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vcd`.

## التثبيت

```
عمار مكتبة تحميل pyvcd
```

أو من داخل مشروعك:

```apl
استورد vcd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vcd`، فلازم تكون متسطبة:

```
pip install pyvcd
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 75، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فكد_جتكو_GTKW_ساف` | `vcd.gtkw.GTKWSave` | دالة |
| `فكد_جتكو_GTKW_ساف_باتيرن_تراك` | `vcd.gtkw.GTKWSave.pattern_trace` | دالة |
| `فكد_جتكو_GTKW_ساف_بداية_جمّع` | `vcd.gtkw.GTKWSave.begin_group` | دالة |
| `فكد_جتكو_GTKW_ساف_بلانك` | `vcd.gtkw.GTKWSave.blank` | دالة |
| `فكد_جتكو_GTKW_ساف_بوس` | `vcd.gtkw.GTKWSave.pos` | دالة |
| `فكد_جتكو_GTKW_ساف_تراك` | `vcd.gtkw.GTKWSave.trace` | دالة |
| `فكد_جتكو_GTKW_ساف_تراك_بيت` | `vcd.gtkw.GTKWSave.trace_bit` | دالة |
| `فكد_جتكو_GTKW_ساف_تراك_بيتس` | `vcd.gtkw.GTKWSave.trace_bits` | دالة |
| `فكد_جتكو_GTKW_ساف_تراك_كومبينيد` | `vcd.gtkw.GTKWSave.trace_combined` | دالة |
| `فكد_جتكو_GTKW_ساف_تريوبين` | `vcd.gtkw.GTKWSave.treeopen` | دالة |
| `فكد_جتكو_GTKW_ساف_تيميستارت` | `vcd.gtkw.GTKWSave.timestart` | دالة |
| `فكد_جتكو_GTKW_ساف_جمّع` | `vcd.gtkw.GTKWSave.group` | دالة |
| `فكد_جتكو_GTKW_ساف_حجم` | `vcd.gtkw.GTKWSave.size` | دالة |
| `فكد_جتكو_GTKW_ساف_دومبفيل` | `vcd.gtkw.GTKWSave.dumpfile` | دالة |
| `فكد_جتكو_GTKW_ساف_دومبفيل_حجم` | `vcd.gtkw.GTKWSave.dumpfile_size` | دالة |
| `فكد_جتكو_GTKW_ساف_دومبفيل_متيم` | `vcd.gtkw.GTKWSave.dumpfile_mtime` | دالة |
| `فكد_جتكو_GTKW_ساف_زوم_ماركيرس` | `vcd.gtkw.GTKWSave.zoom_markers` | دالة |
| `فكد_جتكو_GTKW_ساف_سافيفيل` | `vcd.gtkw.GTKWSave.savefile` | دالة |
| `فكد_جتكو_GTKW_ساف_ست_يكسبانديد` | `vcd.gtkw.GTKWSave.sst_expanded` | دالة |
| `فكد_جتكو_GTKW_ساف_سيجنالس_ويدث` | `vcd.gtkw.GTKWSave.signals_width` | دالة |
| `فكد_جتكو_GTKW_ساف_كومينت` | `vcd.gtkw.GTKWSave.comment` | دالة |
| `فكد_جتكو_GTKW_ساف_نهاية_جمّع` | `vcd.gtkw.GTKWSave.end_group` | دالة |
| `فكد_جتكو_GTKW_علم` | `vcd.gtkw.GTKWFlag` | دالة |
| `فكد_جتكو_GTKW_كولور` | `vcd.gtkw.GTKWColor` | دالة |
| `فكد_جتكو_ديكود_أعلام` | `vcd.gtkw.decode_flags` | دالة |
| `فكد_جتكو_سباون_جتكواف_ينتيراكتيف` | `vcd.gtkw.spawn_gtkwave_interactive` | دالة |
| `فكد_جتكو_ماك_ترجمة_صفّي` | `vcd.gtkw.make_translation_filter` | دالة |
| `فكد_ريدير_VCD_بارس_خطأ` | `vcd.reader.VCDParseError` | دالة |
| `فكد_ريدير_توكين` | `vcd.reader.Token` | دالة |
| `فكد_ريدير_توكين_كيند` | `vcd.reader.TokenKind` | دالة |
| `فكد_ريدير_توكينيز` | `vcd.reader.tokenize` | دالة |
| `فكد_ريدير_ريل_تشانج` | `vcd.reader.RealChange` | دالة |
| `فكد_ريدير_سبان` | `vcd.reader.Span` | دالة |
| `فكد_ريدير_سكالار_تشانج` | `vcd.reader.ScalarChange` | دالة |
| `فكد_ريدير_سكوب_ديكل` | `vcd.reader.ScopeDecl` | دالة |
| `فكد_ريدير_فار_ديكل` | `vcd.reader.VarDecl` | دالة |
| `فكد_ريدير_فيكتور_تشانج` | `vcd.reader.VectorChange` | دالة |
| `فكد_ريدير_لوكاتيون` | `vcd.reader.Location` | دالة |
| `فكد_ريدير_نص_تشانج` | `vcd.reader.StringChange` | دالة |
| `فكد_كومون_تيميسكال` | `vcd.common.Timescale` | دالة |
| `فكد_كومون_تيميسكال_فروم_نص` | `vcd.common.Timescale.from_str` | دالة |
| `فكد_كومون_تيميسكال_ماجنيتود` | `vcd.common.TimescaleMagnitude` | دالة |
| `فكد_كومون_تيميسكال_ونيت` | `vcd.common.TimescaleUnit` | دالة |
| `فكد_كومون_سكوب_نوع` | `vcd.common.ScopeType` | دالة |
| `فكد_كومون_فار_نوع` | `vcd.common.VarType` | دالة |
| `فكد_وريتير_VCD_فاس_خطأ` | `vcd.writer.VCDPhaseError` | دالة |
| `فكد_وريتير_VCD_وريتير` | `vcd.writer.VCDWriter` | دالة |
| `فكد_وريتير_VCD_وريتير_أغلق` | `vcd.writer.VCDWriter.close` | دالة |
| `فكد_وريتير_VCD_وريتير_تشانج` | `vcd.writer.VCDWriter.change` | دالة |
| `فكد_وريتير_VCD_وريتير_ريجيستير_الياس` | `vcd.writer.VCDWriter.register_alias` | دالة |
| `فكد_وريتير_VCD_وريتير_ريجيستير_فار` | `vcd.writer.VCDWriter.register_var` | دالة |
| `فكد_وريتير_VCD_وريتير_ضبط_سكوب_نوع` | `vcd.writer.VCDWriter.set_scope_type` | دالة |
| `فكد_وريتير_VCD_وريتير_فرّغ_عند` | `vcd.writer.VCDWriter.dump_on` | دالة |
| `فكد_وريتير_VCD_وريتير_فرّغ_وف` | `vcd.writer.VCDWriter.dump_off` | دالة |
| `فكد_وريتير_VCD_وريتير_فلوش` | `vcd.writer.VCDWriter.flush` | دالة |
| `فكد_وريتير_ريل_فاريابل` | `vcd.writer.RealVariable` | دالة |
| `فكد_وريتير_ريل_فاريابل_فورمات_قيمة` | `vcd.writer.RealVariable.format_value` | دالة |
| `فكد_وريتير_سكالار_فاريابل` | `vcd.writer.ScalarVariable` | دالة |
| `فكد_وريتير_سكالار_فاريابل_فرّغ_وف` | `vcd.writer.ScalarVariable.dump_off` | دالة |
| `فكد_وريتير_سكالار_فاريابل_فورمات_قيمة` | `vcd.writer.ScalarVariable.format_value` | دالة |
| `فكد_وريتير_فاريابل` | `vcd.writer.Variable` | دالة |
| `فكد_وريتير_فاريابل_فرّغ` | `vcd.writer.Variable.dump` | دالة |
| `فكد_وريتير_فاريابل_فرّغ_وف` | `vcd.writer.Variable.dump_off` | دالة |
| `فكد_وريتير_فاريابل_فورمات_قيمة` | `vcd.writer.Variable.format_value` | دالة |
| `فكد_وريتير_فيكتور_فاريابل` | `vcd.writer.VectorVariable` | دالة |
| `فكد_وريتير_فيكتور_فاريابل_فرّغ_وف` | `vcd.writer.VectorVariable.dump_off` | دالة |
| `فكد_وريتير_فيكتور_فاريابل_فورمات_قيمة` | `vcd.writer.VectorVariable.format_value` | دالة |
| `فكد_وريتير_كومباوند_فيكتور_فاريابل` | `vcd.writer.CompoundVectorVariable` | دالة |
| `فكد_وريتير_كومباوند_فيكتور_فاريابل_فرّغ_وف` | `vcd.writer.CompoundVectorVariable.dump_off` | دالة |
| `فكد_وريتير_كومباوند_فيكتور_فاريابل_فورمات_قيمة` | `vcd.writer.CompoundVectorVariable.format_value` | دالة |
| `فكد_وريتير_نص_فاريابل` | `vcd.writer.StringVariable` | دالة |
| `فكد_وريتير_نص_فاريابل_فورمات_قيمة` | `vcd.writer.StringVariable.format_value` | دالة |
| `فكد_وريتير_يفينت_فاريابل` | `vcd.writer.EventVariable` | دالة |
| `فكد_وريتير_يفينت_فاريابل_فرّغ` | `vcd.writer.EventVariable.dump` | دالة |
| `فكد_وريتير_يفينت_فاريابل_فورمات_قيمة` | `vcd.writer.EventVariable.format_value` | دالة |
