# مكتبة leapp للغة APL

مكتبة leapp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `leapp`.

## التثبيت

```
عمار مكتبة تحميل leapp
```

أو من داخل مشروعك:

```apl
استورد leapp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `leapp`، فلازم تكون متسطبة:

```
pip install leapp
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 128، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليب_بوفير_تراكير_بوفير_تراكير` | `leapp.buffer_tracker.BufferTracker` | دالة |
| `ليب_بوفير_تراكير_بوفير_تراكير_ريستور` | `leapp.buffer_tracker.BufferTracker.restore` | دالة |
| `ليب_بوفير_تراكير_بوفير_تراكير_ريليس` | `leapp.buffer_tracker.BufferTracker.release` | دالة |
| `ليب_بوفير_تراكير_بوفير_تراكير_كوليكت` | `leapp.buffer_tracker.BufferTracker.collect` | دالة |
| `ليب_بوفير_تراكير_بوفير_تراكير_ينجيكت` | `leapp.buffer_tracker.BufferTracker.inject` | دالة |
| `ليب_ليب_إيقاف` | `leapp.leapp.stop` | دالة |
| `ليب_ليب_انوتات_API` | `leapp.leapp.AnnotateAPI` | دالة |
| `ليب_ليب_بدء` | `leapp.leapp.start` | دالة |
| `ليب_ليب_كومبيل_جراف` | `leapp.leapp.compile_graph` | دالة |
| `ليب_وارب_رونتيم_ريسولف_وارب_رونتيم_ليبراري` | `leapp.warp_runtime.resolve_warp_runtime_library` | دالة |
| `ليب_وارب_رونتيم_وارب_رونتيم_ارتيفاكت_باثس` | `leapp.warp_runtime.warp_runtime_artifact_paths` | دالة |
| `ليب_وارب_رونتيم_وارب_رونتيم_بويلد_دير` | `leapp.warp_runtime.warp_runtime_build_dir` | دالة |
| `ليب_وتيلس_تراسينج_قفل_تراسينج_قفل` | `leapp.utils.tracing_lock.TracingLock` | دالة |
| `ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_اكوير` | `leapp.utils.tracing_lock.TracingLock.acquire` | دالة |
| `ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_ريسيت` | `leapp.utils.tracing_lock.TracingLock.reset` | دالة |
| `ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_ريليس` | `leapp.utils.tracing_lock.TracingLock.release` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_باراميتير_فورمات` | `leapp.utils.tensor_description.ParameterFormat` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_باراميتير_فورمات_جلب_فورمات_نص` | `leapp.utils.tensor_description.ParameterFormat.get_format_string` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون` | `leapp.utils.tensor_description.TensorDescription` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_تشانج_اسم` | `leapp.utils.tensor_description.TensorDescription.change_name` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_جلب_سيمانتيكس` | `leapp.utils.tensor_description.TensorDescription.get_semantics` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_جلب_شاب_اند_دتيب` | `leapp.utils.tensor_description.TensorDescription.get_shape_and_dtype` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_حدّث_سيمانتيكس` | `leapp.utils.tensor_description.TensorDescription.update_semantics` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_قاموس` | `leapp.utils.tensor_description.TensorDescription.dict` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_ينيت_سيمانتيكس` | `leapp.utils.tensor_description.TensorDescription.init_semantics` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_جراف_كونفيجس` | `leapp.utils.tensor_description.GraphConfigs` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_جراف_كونفيجس_إلى_قاموس` | `leapp.utils.tensor_description.GraphConfigs.to_dict` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_ديسكريب_يو` | `leapp.utils.tensor_description.describe_io` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_ديسكريب_يو_هيلبير` | `leapp.utils.tensor_description.describe_io_helper` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_ريسولف_تينسور_ديسكريبتيونس_إلى_قيم` | `leapp.utils.tensor_description.resolve_tensor_descriptions_to_values` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_ريسولف_تينسور_ديسكريبتيونس_إلى_ناميس` | `leapp.utils.tensor_description.resolve_tensor_descriptions_to_names` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_سطّح_يو_ستروكتور` | `leapp.utils.tensor_description.flatten_io_structure` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_فاليدات_كونيكتيون_كومباتيبيليتي` | `leapp.utils.tensor_description.validate_connection_compatibility` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_فيريفي_بيانات_يكساكت_طابق` | `leapp.utils.tensor_description.verify_data_exact_match` | دالة |
| `ليب_وتيلس_تينسور_ديسكريبتيون_ونوراب_تينسور_سيمانتيكس` | `leapp.utils.tensor_description.unwrap_tensor_semantics` | دالة |
| `ليب_وتيلس_دتيب_دتيب_إلى_اسم` | `leapp.utils.dtype.dtype_to_name` | دالة |
| `ليب_وتيلس_دتيب_دتيب_كوديك` | `leapp.utils.dtype.DtypeCodec` | دالة |
| `ليب_وتيلس_دتيب_ريجيستير_دتيب_كوديك` | `leapp.utils.dtype.register_dtype_codec` | دالة |
| `ليب_وتيلس_دتيب_طبّق_إلى_تورتش_دتيب` | `leapp.utils.dtype.map_to_torch_dtype` | دالة |
| `ليب_وتيلس_دتيب_قيمة_إلى_اسم_اند_شاب` | `leapp.utils.dtype.value_to_name_and_shape` | دالة |
| `ليب_وتيلس_دتيب_وارب_دتيب_إلى_تورتش_اسم` | `leapp.utils.dtype.warp_dtype_to_torch_name` | دالة |
| `ليب_وتيلس_دياجنوستيكس_فاليداتيون_هينت` | `leapp.utils.diagnostics.validation_hint` | دالة |
| `ليب_وتيلس_دياجنوستيكس_ميسماتش_نوع` | `leapp.utils.diagnostics.mismatch_type` | دالة |
| `ليب_وتيلس_دياجنوستيكس_يكسبورت_خطأ_هينت` | `leapp.utils.diagnostics.export_error_hint` | دالة |
| `ليب_وتيلس_سيمانتيكس_اكسيس` | `leapp.utils.semantics.Axis` | دالة |
| `ليب_وتيلس_سيمانتيكس_اكسيس_إلى_قاموس` | `leapp.utils.semantics.Axis.to_dict` | دالة |
| `ليب_وتيلس_سيمانتيكس_بوينت_كلاود` | `leapp.utils.semantics.point_cloud` | دالة |
| `ليب_وتيلس_سيمانتيكس_تيمبورال_اكسيس` | `leapp.utils.semantics.TemporalAxis` | دالة |
| `ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس` | `leapp.utils.semantics.TensorSemantics` | دالة |
| `ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس_إلى_قاموس` | `leapp.utils.semantics.TensorSemantics.to_dict` | دالة |
| `ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس_حدّث` | `leapp.utils.semantics.TensorSemantics.update` | دالة |
| `ليب_وتيلس_سيمانتيكس_جوينت_اكسيليراتيون` | `leapp.utils.semantics.joint_acceleration` | دالة |
| `ليب_وتيلس_سيمانتيكس_جوينت_بوسيتيون` | `leapp.utils.semantics.joint_position` | دالة |
| `ليب_وتيلس_سيمانتيكس_جوينت_فيلوسيتي` | `leapp.utils.semantics.joint_velocity` | دالة |
| `ليب_وتيلس_سيمانتيكس_جوينت_يفورت` | `leapp.utils.semantics.joint_effort` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_اكسيليراتيون` | `leapp.utils.semantics.frame_acceleration` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_انجولار_اكسيليراتيون` | `leapp.utils.semantics.frame_angular_acceleration` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_انجولار_فيلوسيتي` | `leapp.utils.semantics.frame_angular_velocity` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_بوس` | `leapp.utils.semantics.frame_pose` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_بوسيتيون` | `leapp.utils.semantics.frame_position` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_تويست` | `leapp.utils.semantics.frame_twist` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_لينير_اكسيليراتيون` | `leapp.utils.semantics.frame_linear_acceleration` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_لينير_فيلوسيتي` | `leapp.utils.semantics.frame_linear_velocity` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_ورينتاتيون` | `leapp.utils.semantics.frame_orientation` | دالة |
| `ليب_وتيلس_سيمانتيكس_فرام_ورينتش` | `leapp.utils.semantics.frame_wrench` | دالة |
| `ليب_وتيلس_سيمانتيكس_فورك_ابليكاتيون_بوسيتيون` | `leapp.utils.semantics.force_application_position` | دالة |
| `ليب_وتيلس_سيمانتيكس_فيكتور_3_د` | `leapp.utils.semantics.vector3d` | دالة |
| `ليب_وتيلس_سيمانتيكس_كب` | `leapp.utils.semantics.kp` | دالة |
| `ليب_وتيلس_سيمانتيكس_كد` | `leapp.utils.semantics.kd` | دالة |
| `ليب_وتيلس_سيمانتيكس_يماج` | `leapp.utils.semantics.image` | دالة |
| `ليب_وتيلس_كالير_يدينتيتي_جلب_كالير_ستاك_يدينتيتي` | `leapp.utils.caller_identity.get_caller_stack_identity` | دالة |
| `ليب_وتيلس_كالير_يدينتيتي_فورمات_كالير_يدينتيتي` | `leapp.utils.caller_identity.format_caller_identity` | دالة |
| `ليب_وتيلس_كالير_يدينتيتي_كالير_فرام` | `leapp.utils.caller_identity.CallerFrame` | دالة |
| `ليب_وتيلس_كالير_يدينتيتي_كالير_يدينتيتي` | `leapp.utils.caller_identity.CallerIdentity` | دالة |
| `ليب_وتيلس_كالير_يدينتيتي_كالير_يدينتيتي_يملك_سام_انتشور` | `leapp.utils.caller_identity.caller_identity_has_same_anchor` | دالة |
| `ليب_وتيلس_وتيلس_جد_ويث_بلوك_نهاية` | `leapp.utils.utils.find_with_block_end` | دالة |
| `ليب_وتيلس_وتيلس_جلب_اتريبوت_قيمة_فروم_ناميسباك` | `leapp.utils.utils.get_attribute_value_from_namespace` | دالة |
| `ليب_وتيلس_وتيلس_جلب_ريلاتيف_مسار` | `leapp.utils.utils.get_relative_path` | دالة |
| `ليب_وتيلس_وتيلس_جلب_سيستيم_معلومات` | `leapp.utils.utils.get_system_info` | دالة |
| `ليب_وتيلس_وتيلس_ساف_ديبكوبي` | `leapp.utils.utils.safe_deepcopy` | دالة |
| `ليب_وتيلس_وتيلس_فرام_إلى_ناميسباك` | `leapp.utils.utils.frame_to_namespace` | دالة |
| `ليب_وتيلس_وتيلس_ميرور_كل_تراسيد_حالة` | `leapp.utils.utils.mirror_all_traced_state` | دالة |
| `ليب_وتيلس_وتيلس_يكستراكت_ريتورن_ناميس` | `leapp.utils.utils.extract_return_names` | دالة |
| `ليب_وتيلس_وتيلس_يكستراكت_ساورك_فروم_سطر_مدى` | `leapp.utils.utils.extract_source_from_line_range` | دالة |
| `ليب_وتيلس_يامل_وتيلس_كومباكت_يامل_قائمة` | `leapp.utils.yaml_utils.CompactYamlList` | دالة |
| `ليب_وتيلس_يامل_وتيلس_كومباكت_يامل_قاموس` | `leapp.utils.yaml_utils.CompactYamlDict` | دالة |
| `ليب_وتيلس_ينومس_اكسيس_كيند` | `leapp.utils.enums.AxisKind` | دالة |
| `ليب_وتيلس_ينومس_اوتبوت_كيند_ينوم` | `leapp.utils.enums.OutputKindEnum` | دالة |
| `ليب_وتيلس_ينومس_كيند` | `leapp.utils.enums.Kind` | دالة |
| `ليب_وتيلس_ينومس_يكسبريسيون_فرام` | `leapp.utils.enums.ExpressionFrame` | دالة |
| `ليب_وتيلس_ينومس_ينبوت_كيند_ينوم` | `leapp.utils.enums.InputKindEnum` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير` | `leapp.export_manager.ExportManager` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_اوتبوت_تينسورس` | `leapp.export_manager.ExportManager.output_tensors` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_جراف_اسم` | `leapp.export_manager.ExportManager.get_graph_name` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_ساف_مسار` | `leapp.export_manager.ExportManager.get_save_path` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_نوديس` | `leapp.export_manager.ExportManager.get_nodes` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_يو_ديسكريبتيونس` | `leapp.export_manager.ExportManager.get_io_descriptions` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_حالة_تينسورس` | `leapp.export_manager.ExportManager.state_tensors` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_حدّث_حالة` | `leapp.export_manager.ExportManager.update_state` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريجيستير_بوفير` | `leapp.export_manager.ExportManager.register_buffer` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريسيت_تراسينج_قفل` | `leapp.export_manager.ExportManager.reset_tracing_lock` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريسيت_نوديس` | `leapp.export_manager.ExportManager.reset_nodes` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريليس_بوفير_تراكيرس` | `leapp.export_manager.ExportManager.release_buffer_trackers` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ساف_موديلس` | `leapp.export_manager.ExportManager.save_models` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_أقصى_مخزّن_يو` | `leapp.export_manager.ExportManager.set_max_cached_io` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_جراف_اسم` | `leapp.export_manager.ExportManager.set_graph_name` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_دري_شغّل_اند_نون_تراسيد` | `leapp.export_manager.ExportManager.set_dry_run_and_non_traced` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ديتيكتيد_جراف` | `leapp.export_manager.ExportManager.set_detected_graph` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ساف_مسار` | `leapp.export_manager.ExportManager.set_save_path` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ينتيربريت_جراف` | `leapp.export_manager.ExportManager.set_interpret_graph` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_فاليدات_كل_موديلس` | `leapp.export_manager.ExportManager.validate_all_models` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_فاليدات_نوديس_ريدي_فور_كومبيل` | `leapp.export_manager.ExportManager.validate_nodes_ready_for_compile` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_كومبيل_موديلس` | `leapp.export_manager.ExportManager.compile_models` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_كونفيجور_لوجير` | `leapp.export_manager.ExportManager.configure_logger` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_مودول` | `leapp.export_manager.ExportManager.module` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ميثود` | `leapp.export_manager.ExportManager.method` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ميرور_ليب_تاجس` | `leapp.export_manager.ExportManager.mirror_leapp_tags` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_هل_دري_شغّل` | `leapp.export_manager.ExportManager.is_dry_run` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_هل_ينتيربريت_جراف_ينابليد` | `leapp.export_manager.ExportManager.is_interpret_graph_enabled` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_وارب_وب` | `leapp.export_manager.ExportManager.warp_op` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ينبوت_تينسورس` | `leapp.export_manager.ExportManager.input_tensors` | دالة |
| `ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ينسور_ساف_مسار_يكسيستس` | `leapp.export_manager.ExportManager.ensure_save_path_exists` | دالة |
| `ليب_ينفيرينك_ماناجير_نود_ماناجير` | `leapp.inference_manager.NodeManager` | دالة |
| `ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير` | `leapp.inference_manager.InferenceManager` | دالة |
| `ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_جلب_موك_ينبوت` | `leapp.inference_manager.InferenceManager.get_mock_input` | دالة |
| `ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_ريسيت` | `leapp.inference_manager.InferenceManager.reset` | دالة |
| `ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_شغّل_بوليسي` | `leapp.inference_manager.InferenceManager.run_policy` | دالة |
| `ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_ضبط_ينبوت_قيمة` | `leapp.inference_manager.InferenceManager.set_input_value` | دالة |
| `ليب_بوفير_تراكير_TYPE_تشيكينج` | `leapp.buffer_tracker.TYPE_CHECKING` | ثابت |
| `ليب_وتيلس_تسجيل_FATAL` | `leapp.utils.logging.FATAL` | ثابت |
| `ليب_وتيلس_تسجيل_سيستيم` | `leapp.utils.logging.SYSTEM` | ثابت |
| `ليب_وتيلس_تسجيل_سيكتيون` | `leapp.utils.logging.SECTION` | ثابت |
| `ليب_وتيلس_تينسور_ديسكريبتيون_تيمبورال_AXIS_سينتينيل` | `leapp.utils.tensor_description.TEMPORAL_AXIS_SENTINEL` | ثابت |
| `ليب_وتيلس_سيمانتيكس_تيمبورال_AXIS_سينتينيل` | `leapp.utils.semantics.TEMPORAL_AXIS_SENTINEL` | ثابت |
| `ليب_وتيلس_ينومس_اكسيس_كيند_TIME` | `leapp.utils.enums.AxisKind.TIME` | ثابت |
| `ليب_وتيلس_ينومس_اكسيس_كيند_سيستيم` | `leapp.utils.enums.AxisKind.SYSTEM` | ثابت |
| `ليب_وتيلس_ينومس_اكسيس_كيند_كومبونينت` | `leapp.utils.enums.AxisKind.COMPONENT` | ثابت |
| `ليب_وتيلس_ينومس_اكسيس_كيند_يليمينت` | `leapp.utils.enums.AxisKind.ELEMENT` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FORCE_ابليكاتيون_بوسيتيون` | `leapp.utils.enums.Kind.FORCE_APPLICATION_POSITION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_POSE` | `leapp.utils.enums.Kind.FRAME_POSE` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_TWIST` | `leapp.utils.enums.Kind.FRAME_TWIST` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_اكسيليراتيون` | `leapp.utils.enums.Kind.FRAME_ACCELERATION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_انجولار_اكسيليراتيون` | `leapp.utils.enums.Kind.FRAME_ANGULAR_ACCELERATION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_انجولار_فيلوسيتي` | `leapp.utils.enums.Kind.FRAME_ANGULAR_VELOCITY` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_بوسيتيون` | `leapp.utils.enums.Kind.FRAME_POSITION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_لينير_اكسيليراتيون` | `leapp.utils.enums.Kind.FRAME_LINEAR_ACCELERATION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_لينير_فيلوسيتي` | `leapp.utils.enums.Kind.FRAME_LINEAR_VELOCITY` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_ورينتاتيون` | `leapp.utils.enums.Kind.FRAME_ORIENTATION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_FRAME_ورينتش` | `leapp.utils.enums.Kind.FRAME_WRENCH` | ثابت |
| `ليب_وتيلس_ينومس_كيند_IMAGE` | `leapp.utils.enums.Kind.IMAGE` | ثابت |
| `ليب_وتيلس_ينومس_كيند_JOINT_اكسيليراتيون` | `leapp.utils.enums.Kind.JOINT_ACCELERATION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_JOINT_بوسيتيون` | `leapp.utils.enums.Kind.JOINT_POSITION` | ثابت |
| `ليب_وتيلس_ينومس_كيند_JOINT_فيلوسيتي` | `leapp.utils.enums.Kind.JOINT_VELOCITY` | ثابت |
| `ليب_وتيلس_ينومس_كيند_JOINT_يفورت` | `leapp.utils.enums.Kind.JOINT_EFFORT` | ثابت |
| `ليب_وتيلس_ينومس_كيند_KD` | `leapp.utils.enums.Kind.KD` | ثابت |
| `ليب_وتيلس_ينومس_كيند_KP` | `leapp.utils.enums.Kind.KP` | ثابت |
| `ليب_وتيلس_ينومس_كيند_POINT_CLOUD` | `leapp.utils.enums.Kind.POINT_CLOUD` | ثابت |
| `ليب_وتيلس_ينومس_كيند_فيكتور3د` | `leapp.utils.enums.Kind.VECTOR3D` | ثابت |
