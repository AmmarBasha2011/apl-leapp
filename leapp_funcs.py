"""مولّد تلقائياً — مكتبة leapp لـ APL.

مكتبة leapp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية leapp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LEAPP_FUNCS = {
    "ليب_بوفير_تراكير_بوفير_تراكير": "leapp.buffer_tracker.BufferTracker",
    "ليب_بوفير_تراكير_بوفير_تراكير_ريستور": "leapp.buffer_tracker.BufferTracker.restore",
    "ليب_بوفير_تراكير_بوفير_تراكير_ريليس": "leapp.buffer_tracker.BufferTracker.release",
    "ليب_بوفير_تراكير_بوفير_تراكير_كوليكت": "leapp.buffer_tracker.BufferTracker.collect",
    "ليب_بوفير_تراكير_بوفير_تراكير_ينجيكت": "leapp.buffer_tracker.BufferTracker.inject",
    "ليب_ليب_إيقاف": "leapp.leapp.stop",
    "ليب_ليب_انوتات_API": "leapp.leapp.AnnotateAPI",
    "ليب_ليب_بدء": "leapp.leapp.start",
    "ليب_ليب_كومبيل_جراف": "leapp.leapp.compile_graph",
    "ليب_وارب_رونتيم_ريسولف_وارب_رونتيم_ليبراري": "leapp.warp_runtime.resolve_warp_runtime_library",
    "ليب_وارب_رونتيم_وارب_رونتيم_ارتيفاكت_باثس": "leapp.warp_runtime.warp_runtime_artifact_paths",
    "ليب_وارب_رونتيم_وارب_رونتيم_بويلد_دير": "leapp.warp_runtime.warp_runtime_build_dir",
    "ليب_وتيلس_تراسينج_قفل_تراسينج_قفل": "leapp.utils.tracing_lock.TracingLock",
    "ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_اكوير": "leapp.utils.tracing_lock.TracingLock.acquire",
    "ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_ريسيت": "leapp.utils.tracing_lock.TracingLock.reset",
    "ليب_وتيلس_تراسينج_قفل_تراسينج_قفل_ريليس": "leapp.utils.tracing_lock.TracingLock.release",
    "ليب_وتيلس_تينسور_ديسكريبتيون_باراميتير_فورمات": "leapp.utils.tensor_description.ParameterFormat",
    "ليب_وتيلس_تينسور_ديسكريبتيون_باراميتير_فورمات_جلب_فورمات_نص": "leapp.utils.tensor_description.ParameterFormat.get_format_string",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون": "leapp.utils.tensor_description.TensorDescription",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_تشانج_اسم": "leapp.utils.tensor_description.TensorDescription.change_name",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_جلب_سيمانتيكس": "leapp.utils.tensor_description.TensorDescription.get_semantics",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_جلب_شاب_اند_دتيب": "leapp.utils.tensor_description.TensorDescription.get_shape_and_dtype",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_حدّث_سيمانتيكس": "leapp.utils.tensor_description.TensorDescription.update_semantics",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_قاموس": "leapp.utils.tensor_description.TensorDescription.dict",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تينسور_ديسكريبتيون_ينيت_سيمانتيكس": "leapp.utils.tensor_description.TensorDescription.init_semantics",
    "ليب_وتيلس_تينسور_ديسكريبتيون_جراف_كونفيجس": "leapp.utils.tensor_description.GraphConfigs",
    "ليب_وتيلس_تينسور_ديسكريبتيون_جراف_كونفيجس_إلى_قاموس": "leapp.utils.tensor_description.GraphConfigs.to_dict",
    "ليب_وتيلس_تينسور_ديسكريبتيون_ديسكريب_يو": "leapp.utils.tensor_description.describe_io",
    "ليب_وتيلس_تينسور_ديسكريبتيون_ديسكريب_يو_هيلبير": "leapp.utils.tensor_description.describe_io_helper",
    "ليب_وتيلس_تينسور_ديسكريبتيون_ريسولف_تينسور_ديسكريبتيونس_إلى_قيم": "leapp.utils.tensor_description.resolve_tensor_descriptions_to_values",
    "ليب_وتيلس_تينسور_ديسكريبتيون_ريسولف_تينسور_ديسكريبتيونس_إلى_ناميس": "leapp.utils.tensor_description.resolve_tensor_descriptions_to_names",
    "ليب_وتيلس_تينسور_ديسكريبتيون_سطّح_يو_ستروكتور": "leapp.utils.tensor_description.flatten_io_structure",
    "ليب_وتيلس_تينسور_ديسكريبتيون_فاليدات_كونيكتيون_كومباتيبيليتي": "leapp.utils.tensor_description.validate_connection_compatibility",
    "ليب_وتيلس_تينسور_ديسكريبتيون_فيريفي_بيانات_يكساكت_طابق": "leapp.utils.tensor_description.verify_data_exact_match",
    "ليب_وتيلس_تينسور_ديسكريبتيون_ونوراب_تينسور_سيمانتيكس": "leapp.utils.tensor_description.unwrap_tensor_semantics",
    "ليب_وتيلس_دتيب_دتيب_إلى_اسم": "leapp.utils.dtype.dtype_to_name",
    "ليب_وتيلس_دتيب_دتيب_كوديك": "leapp.utils.dtype.DtypeCodec",
    "ليب_وتيلس_دتيب_ريجيستير_دتيب_كوديك": "leapp.utils.dtype.register_dtype_codec",
    "ليب_وتيلس_دتيب_طبّق_إلى_تورتش_دتيب": "leapp.utils.dtype.map_to_torch_dtype",
    "ليب_وتيلس_دتيب_قيمة_إلى_اسم_اند_شاب": "leapp.utils.dtype.value_to_name_and_shape",
    "ليب_وتيلس_دتيب_وارب_دتيب_إلى_تورتش_اسم": "leapp.utils.dtype.warp_dtype_to_torch_name",
    "ليب_وتيلس_دياجنوستيكس_فاليداتيون_هينت": "leapp.utils.diagnostics.validation_hint",
    "ليب_وتيلس_دياجنوستيكس_ميسماتش_نوع": "leapp.utils.diagnostics.mismatch_type",
    "ليب_وتيلس_دياجنوستيكس_يكسبورت_خطأ_هينت": "leapp.utils.diagnostics.export_error_hint",
    "ليب_وتيلس_سيمانتيكس_اكسيس": "leapp.utils.semantics.Axis",
    "ليب_وتيلس_سيمانتيكس_اكسيس_إلى_قاموس": "leapp.utils.semantics.Axis.to_dict",
    "ليب_وتيلس_سيمانتيكس_بوينت_كلاود": "leapp.utils.semantics.point_cloud",
    "ليب_وتيلس_سيمانتيكس_تيمبورال_اكسيس": "leapp.utils.semantics.TemporalAxis",
    "ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس": "leapp.utils.semantics.TensorSemantics",
    "ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس_إلى_قاموس": "leapp.utils.semantics.TensorSemantics.to_dict",
    "ليب_وتيلس_سيمانتيكس_تينسور_سيمانتيكس_حدّث": "leapp.utils.semantics.TensorSemantics.update",
    "ليب_وتيلس_سيمانتيكس_جوينت_اكسيليراتيون": "leapp.utils.semantics.joint_acceleration",
    "ليب_وتيلس_سيمانتيكس_جوينت_بوسيتيون": "leapp.utils.semantics.joint_position",
    "ليب_وتيلس_سيمانتيكس_جوينت_فيلوسيتي": "leapp.utils.semantics.joint_velocity",
    "ليب_وتيلس_سيمانتيكس_جوينت_يفورت": "leapp.utils.semantics.joint_effort",
    "ليب_وتيلس_سيمانتيكس_فرام_اكسيليراتيون": "leapp.utils.semantics.frame_acceleration",
    "ليب_وتيلس_سيمانتيكس_فرام_انجولار_اكسيليراتيون": "leapp.utils.semantics.frame_angular_acceleration",
    "ليب_وتيلس_سيمانتيكس_فرام_انجولار_فيلوسيتي": "leapp.utils.semantics.frame_angular_velocity",
    "ليب_وتيلس_سيمانتيكس_فرام_بوس": "leapp.utils.semantics.frame_pose",
    "ليب_وتيلس_سيمانتيكس_فرام_بوسيتيون": "leapp.utils.semantics.frame_position",
    "ليب_وتيلس_سيمانتيكس_فرام_تويست": "leapp.utils.semantics.frame_twist",
    "ليب_وتيلس_سيمانتيكس_فرام_لينير_اكسيليراتيون": "leapp.utils.semantics.frame_linear_acceleration",
    "ليب_وتيلس_سيمانتيكس_فرام_لينير_فيلوسيتي": "leapp.utils.semantics.frame_linear_velocity",
    "ليب_وتيلس_سيمانتيكس_فرام_ورينتاتيون": "leapp.utils.semantics.frame_orientation",
    "ليب_وتيلس_سيمانتيكس_فرام_ورينتش": "leapp.utils.semantics.frame_wrench",
    "ليب_وتيلس_سيمانتيكس_فورك_ابليكاتيون_بوسيتيون": "leapp.utils.semantics.force_application_position",
    "ليب_وتيلس_سيمانتيكس_فيكتور_3_د": "leapp.utils.semantics.vector3d",
    "ليب_وتيلس_سيمانتيكس_كب": "leapp.utils.semantics.kp",
    "ليب_وتيلس_سيمانتيكس_كد": "leapp.utils.semantics.kd",
    "ليب_وتيلس_سيمانتيكس_يماج": "leapp.utils.semantics.image",
    "ليب_وتيلس_كالير_يدينتيتي_جلب_كالير_ستاك_يدينتيتي": "leapp.utils.caller_identity.get_caller_stack_identity",
    "ليب_وتيلس_كالير_يدينتيتي_فورمات_كالير_يدينتيتي": "leapp.utils.caller_identity.format_caller_identity",
    "ليب_وتيلس_كالير_يدينتيتي_كالير_فرام": "leapp.utils.caller_identity.CallerFrame",
    "ليب_وتيلس_كالير_يدينتيتي_كالير_يدينتيتي": "leapp.utils.caller_identity.CallerIdentity",
    "ليب_وتيلس_كالير_يدينتيتي_كالير_يدينتيتي_يملك_سام_انتشور": "leapp.utils.caller_identity.caller_identity_has_same_anchor",
    "ليب_وتيلس_وتيلس_جد_ويث_بلوك_نهاية": "leapp.utils.utils.find_with_block_end",
    "ليب_وتيلس_وتيلس_جلب_اتريبوت_قيمة_فروم_ناميسباك": "leapp.utils.utils.get_attribute_value_from_namespace",
    "ليب_وتيلس_وتيلس_جلب_ريلاتيف_مسار": "leapp.utils.utils.get_relative_path",
    "ليب_وتيلس_وتيلس_جلب_سيستيم_معلومات": "leapp.utils.utils.get_system_info",
    "ليب_وتيلس_وتيلس_ساف_ديبكوبي": "leapp.utils.utils.safe_deepcopy",
    "ليب_وتيلس_وتيلس_فرام_إلى_ناميسباك": "leapp.utils.utils.frame_to_namespace",
    "ليب_وتيلس_وتيلس_ميرور_كل_تراسيد_حالة": "leapp.utils.utils.mirror_all_traced_state",
    "ليب_وتيلس_وتيلس_يكستراكت_ريتورن_ناميس": "leapp.utils.utils.extract_return_names",
    "ليب_وتيلس_وتيلس_يكستراكت_ساورك_فروم_سطر_مدى": "leapp.utils.utils.extract_source_from_line_range",
    "ليب_وتيلس_يامل_وتيلس_كومباكت_يامل_قائمة": "leapp.utils.yaml_utils.CompactYamlList",
    "ليب_وتيلس_يامل_وتيلس_كومباكت_يامل_قاموس": "leapp.utils.yaml_utils.CompactYamlDict",
    "ليب_وتيلس_ينومس_اكسيس_كيند": "leapp.utils.enums.AxisKind",
    "ليب_وتيلس_ينومس_اوتبوت_كيند_ينوم": "leapp.utils.enums.OutputKindEnum",
    "ليب_وتيلس_ينومس_كيند": "leapp.utils.enums.Kind",
    "ليب_وتيلس_ينومس_يكسبريسيون_فرام": "leapp.utils.enums.ExpressionFrame",
    "ليب_وتيلس_ينومس_ينبوت_كيند_ينوم": "leapp.utils.enums.InputKindEnum",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير": "leapp.export_manager.ExportManager",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_اوتبوت_تينسورس": "leapp.export_manager.ExportManager.output_tensors",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_جراف_اسم": "leapp.export_manager.ExportManager.get_graph_name",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_ساف_مسار": "leapp.export_manager.ExportManager.get_save_path",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_نوديس": "leapp.export_manager.ExportManager.get_nodes",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_جلب_يو_ديسكريبتيونس": "leapp.export_manager.ExportManager.get_io_descriptions",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_حالة_تينسورس": "leapp.export_manager.ExportManager.state_tensors",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_حدّث_حالة": "leapp.export_manager.ExportManager.update_state",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريجيستير_بوفير": "leapp.export_manager.ExportManager.register_buffer",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريسيت_تراسينج_قفل": "leapp.export_manager.ExportManager.reset_tracing_lock",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريسيت_نوديس": "leapp.export_manager.ExportManager.reset_nodes",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ريليس_بوفير_تراكيرس": "leapp.export_manager.ExportManager.release_buffer_trackers",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ساف_موديلس": "leapp.export_manager.ExportManager.save_models",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_أقصى_مخزّن_يو": "leapp.export_manager.ExportManager.set_max_cached_io",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_جراف_اسم": "leapp.export_manager.ExportManager.set_graph_name",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_دري_شغّل_اند_نون_تراسيد": "leapp.export_manager.ExportManager.set_dry_run_and_non_traced",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ديتيكتيد_جراف": "leapp.export_manager.ExportManager.set_detected_graph",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ساف_مسار": "leapp.export_manager.ExportManager.set_save_path",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ضبط_ينتيربريت_جراف": "leapp.export_manager.ExportManager.set_interpret_graph",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_فاليدات_كل_موديلس": "leapp.export_manager.ExportManager.validate_all_models",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_فاليدات_نوديس_ريدي_فور_كومبيل": "leapp.export_manager.ExportManager.validate_nodes_ready_for_compile",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_كومبيل_موديلس": "leapp.export_manager.ExportManager.compile_models",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_كونفيجور_لوجير": "leapp.export_manager.ExportManager.configure_logger",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_مودول": "leapp.export_manager.ExportManager.module",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ميثود": "leapp.export_manager.ExportManager.method",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ميرور_ليب_تاجس": "leapp.export_manager.ExportManager.mirror_leapp_tags",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_هل_دري_شغّل": "leapp.export_manager.ExportManager.is_dry_run",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_هل_ينتيربريت_جراف_ينابليد": "leapp.export_manager.ExportManager.is_interpret_graph_enabled",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_وارب_وب": "leapp.export_manager.ExportManager.warp_op",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ينبوت_تينسورس": "leapp.export_manager.ExportManager.input_tensors",
    "ليب_يكسبورت_ماناجير_يكسبورت_ماناجير_ينسور_ساف_مسار_يكسيستس": "leapp.export_manager.ExportManager.ensure_save_path_exists",
    "ليب_ينفيرينك_ماناجير_نود_ماناجير": "leapp.inference_manager.NodeManager",
    "ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير": "leapp.inference_manager.InferenceManager",
    "ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_جلب_موك_ينبوت": "leapp.inference_manager.InferenceManager.get_mock_input",
    "ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_ريسيت": "leapp.inference_manager.InferenceManager.reset",
    "ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_شغّل_بوليسي": "leapp.inference_manager.InferenceManager.run_policy",
    "ليب_ينفيرينك_ماناجير_ينفيرينك_ماناجير_ضبط_ينبوت_قيمة": "leapp.inference_manager.InferenceManager.set_input_value",
}

LEAPP_CONSTS = {
    "ليب_بوفير_تراكير_TYPE_تشيكينج": "leapp.buffer_tracker.TYPE_CHECKING",
    "ليب_وتيلس_تسجيل_FATAL": "leapp.utils.logging.FATAL",
    "ليب_وتيلس_تسجيل_سيستيم": "leapp.utils.logging.SYSTEM",
    "ليب_وتيلس_تسجيل_سيكتيون": "leapp.utils.logging.SECTION",
    "ليب_وتيلس_تينسور_ديسكريبتيون_تيمبورال_AXIS_سينتينيل": "leapp.utils.tensor_description.TEMPORAL_AXIS_SENTINEL",
    "ليب_وتيلس_سيمانتيكس_تيمبورال_AXIS_سينتينيل": "leapp.utils.semantics.TEMPORAL_AXIS_SENTINEL",
    "ليب_وتيلس_ينومس_اكسيس_كيند_TIME": "leapp.utils.enums.AxisKind.TIME",
    "ليب_وتيلس_ينومس_اكسيس_كيند_سيستيم": "leapp.utils.enums.AxisKind.SYSTEM",
    "ليب_وتيلس_ينومس_اكسيس_كيند_كومبونينت": "leapp.utils.enums.AxisKind.COMPONENT",
    "ليب_وتيلس_ينومس_اكسيس_كيند_يليمينت": "leapp.utils.enums.AxisKind.ELEMENT",
    "ليب_وتيلس_ينومس_كيند_FORCE_ابليكاتيون_بوسيتيون": "leapp.utils.enums.Kind.FORCE_APPLICATION_POSITION",
    "ليب_وتيلس_ينومس_كيند_FRAME_POSE": "leapp.utils.enums.Kind.FRAME_POSE",
    "ليب_وتيلس_ينومس_كيند_FRAME_TWIST": "leapp.utils.enums.Kind.FRAME_TWIST",
    "ليب_وتيلس_ينومس_كيند_FRAME_اكسيليراتيون": "leapp.utils.enums.Kind.FRAME_ACCELERATION",
    "ليب_وتيلس_ينومس_كيند_FRAME_انجولار_اكسيليراتيون": "leapp.utils.enums.Kind.FRAME_ANGULAR_ACCELERATION",
    "ليب_وتيلس_ينومس_كيند_FRAME_انجولار_فيلوسيتي": "leapp.utils.enums.Kind.FRAME_ANGULAR_VELOCITY",
    "ليب_وتيلس_ينومس_كيند_FRAME_بوسيتيون": "leapp.utils.enums.Kind.FRAME_POSITION",
    "ليب_وتيلس_ينومس_كيند_FRAME_لينير_اكسيليراتيون": "leapp.utils.enums.Kind.FRAME_LINEAR_ACCELERATION",
    "ليب_وتيلس_ينومس_كيند_FRAME_لينير_فيلوسيتي": "leapp.utils.enums.Kind.FRAME_LINEAR_VELOCITY",
    "ليب_وتيلس_ينومس_كيند_FRAME_ورينتاتيون": "leapp.utils.enums.Kind.FRAME_ORIENTATION",
    "ليب_وتيلس_ينومس_كيند_FRAME_ورينتش": "leapp.utils.enums.Kind.FRAME_WRENCH",
    "ليب_وتيلس_ينومس_كيند_IMAGE": "leapp.utils.enums.Kind.IMAGE",
    "ليب_وتيلس_ينومس_كيند_JOINT_اكسيليراتيون": "leapp.utils.enums.Kind.JOINT_ACCELERATION",
    "ليب_وتيلس_ينومس_كيند_JOINT_بوسيتيون": "leapp.utils.enums.Kind.JOINT_POSITION",
    "ليب_وتيلس_ينومس_كيند_JOINT_فيلوسيتي": "leapp.utils.enums.Kind.JOINT_VELOCITY",
    "ليب_وتيلس_ينومس_كيند_JOINT_يفورت": "leapp.utils.enums.Kind.JOINT_EFFORT",
    "ليب_وتيلس_ينومس_كيند_KD": "leapp.utils.enums.Kind.KD",
    "ليب_وتيلس_ينومس_كيند_KP": "leapp.utils.enums.Kind.KP",
    "ليب_وتيلس_ينومس_كيند_POINT_CLOUD": "leapp.utils.enums.Kind.POINT_CLOUD",
    "ليب_وتيلس_ينومس_كيند_فيكتور3د": "leapp.utils.enums.Kind.VECTOR3D",
}

IMPORT_MODULES = ['leapp', 'leapp.buffer_tracker', 'leapp.export_manager', 'leapp.inference_manager', 'leapp.leapp', 'leapp.utils.caller_identity', 'leapp.utils.diagnostics', 'leapp.utils.dtype', 'leapp.utils.enums', 'leapp.utils.logging', 'leapp.utils.semantics', 'leapp.utils.tensor_description', 'leapp.utils.tracing_lock', 'leapp.utils.utils', 'leapp.utils.yaml_utils', 'leapp.warp_runtime']
IMPORT_CHECK = r"(?<![\w.])(?:leapp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LEAPP_HELP = [
    "# leapp - مكتبة leapp للغة APL",
]

_LEAPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _leapp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LEAPP_CONSTS:
        return LEAPP_CONSTS[word]
    if word in LEAPP_FUNCS:
        return LEAPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LEAPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LEAPP_TOKEN.sub(_leapp_replace, text)
