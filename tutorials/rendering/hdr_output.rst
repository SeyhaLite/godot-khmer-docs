.. _doc_hdr_output:

លទ្ធផល HDR (HDR output)
=======================

លទ្ធផល HDR (HDR output) គឺជាមុខងារមួយដែលអនុញ្ញាតឱ្យបង្ហាញរូបភាព High Dynamic Range (HDR) នៅលើអេក្រង់ដែលគាំទ្រ HDR។ **លទ្ធផល** HDR មិនគួរត្រូវបានច្រឡំជាមួយការបង្ហាញរូបភាព HDR ខាងក្នុង (internal HDR rendering) ដែលត្រូវបានប្រើដោយ Godot សម្រាប់ទាំងរបៀបលទ្ធផល Standard Dynamic Range (SDR) និងរបៀបលទ្ធផល HDR នោះទេ។

លទ្ធផល HDR ត្រូវបានគាំទ្រនៅលើ iOS, Linux (Wayland), macOS, visionOS និង Windows។ វាមិនត្រូវបានគាំទ្រនៅលើ Android, Linux (X11) ឬគេហទំព័រ (web) ទេ។

.. note::

    ទាំង Windows 10 និង 11 គាំទ្រលទ្ធផល HDR ប៉ុន្តែមានតែ Windows 11 ប៉ុណ្ណោះដែលផ្តល់កម្មវិធីមួយដែលអាចប្រើដើម្បីកំណត់រចនាសម្ព័ន្ធពន្លឺអតិបរមារបស់អេក្រង់ (maximum luminance) ដែលត្រូវបានប្រើដោយកម្មវិធីកែសម្រួល Godot។

    នៅលើ Linux កំណែ GNOME មុនកំណែ 50 មានកំហុសមួយដែលការពារលទ្ធផល HDR មិនឱ្យដំណើរការនៅលើ Wayland។ ប្រសិនបើអ្នកកំពុងប្រើកំណែ GNOME ចាស់ជាងនេះ អ្នកនឹងត្រូវដំឡើងទៅកំណែ 50 ឬថ្មីជាងនេះ ដើម្បីប្រើលទ្ធផល HDR នៅលើ Wayland។

ការបើកដំណើរការលទ្ធផល HDR នៅក្នុងគម្រោងរបស់អ្នក
---------------------------------------------------

អ្នកអាចបើកដំណើរការលទ្ធផល HDR នៅក្នុងគម្រោងថ្មី ឬគម្រោងដែលមានស្រាប់ណាមួយដោយប្រើជំហានទាំងនេះ៖

1. ត្រូវប្រាកដថា *គ្មាន* ធនធាន :ref:`Environment <class_environment>` ណាមួយប្រើមុខងារសម្រាប់តែ SDR ទេ៖

- Tonemap Mode: Filmic ឬ ACES
- Glow Blend Mode: Soft Light
- Adjustments: Color Correction

2. កំណត់រចនាសម្ព័ន្ធការកំណត់គម្រោង :ref:`Renderer <class_ProjectSettings_property_rendering/renderer/rendering_method>` ទៅជា ``mobile`` ឬ ``forward_plus``។
3. កំណត់រចនាសម្ព័ន្ធការកំណត់គម្រោងកម្រិតខ្ពស់ :ref:`Rendering Device Driver <class_ProjectSettings_property_rendering/rendering_device/driver>` ទៅជា ``metal`` សម្រាប់ iOS និង ``d3d12`` សម្រាប់ Windows។
4. កំណត់រចនាសម្ព័ន្ធការកំណត់គម្រោងកម្រិតខ្ពស់ :ref:`Display Server Driver.linuxbsd <class_ProjectSettings_property_display/display_server/driver.linuxbsd>` ទៅជា ``wayland`` ហើយបើកការកំណត់កម្មវិធីកែសម្រួល :ref:`Prefer Wayland <class_EditorSettings_property_run/platforms/linuxbsd/prefer_wayland>`។
5. បើកការកំណត់គម្រោង :ref:`HDR 2D <class_ProjectSettings_property_rendering/viewport/hdr_2d>` ហើយបើក :ref:`use_hdr_2d <class_Viewport_property_use_hdr_2d>` សម្រាប់ :ref:`SubViewports <class_SubViewport>` និង :ref:`Windows <class_Window>` ទាំងអស់ដែលគួរតែគាំទ្រលទ្ធផល HDR។
6. បើកការកំណត់គម្រោង :ref:`Request HDR Output <class_ProjectSettings_property_display/window/hdr/request_hdr_output>` ហើយបើក :ref:`hdr_output_requested <class_Window_property_hdr_output_requested>` សម្រាប់ :ref:`Windows <class_Window>` ផ្សេងទៀតទាំងអស់ដែលគួរតែគាំទ្រលទ្ធផល HDR។
7. *[ស្រេចចិត្ត]* ផ្តល់ការកំណត់ HDR ក្នុងហ្គេមដោយចម្លងឧទាហរណ៍ពី `គម្រោងសាកល្បង HDR output <https://github.com/godotengine/godot-demo-projects/tree/master/misc/hdr_output>`__ ទៅកាន់គម្រោងរបស់អ្នក។

.. note::

   ការកំណត់ទាំងនេះមួយចំនួនប្រហែលជាត្រូវបានកំណត់រចនាសម្ព័ន្ធយ៉ាងត្រឹមត្រូវសម្រាប់លទ្ធផល HDR រួចហើយនៅក្នុងគម្រោងរបស់អ្នក។ ឧទាហរណ៍ Windows Rendering Device Driver ត្រូវបានកំណត់ជា ``d3d12`` នៅក្នុងគម្រោងដែលបានបង្កើតក្នុង Godot 4.6 តទៅ ប៉ុន្តែនឹងត្រូវផ្លាស់ប្តូរប្រសិនបើគម្រោងត្រូវបានបង្កើតជាមួយកំណែ Godot ចាស់ជាងនេះ។

ការប្រើប្រាស់លទ្ធផល HDR នៅក្នុង Godot
-------------------------------------

សូមសាកល្បង `គម្រោងសាកល្បង HDR output <https://github.com/godotengine/godot-demo-projects/tree/master/misc/hdr_output>`__ ជាជំហានដំបូងដើម្បីប្រើលទ្ធផល HDR នៅក្នុង Godot។ គម្រោងសាកល្បងនេះមានឧទាហរណ៍នៃគោលគំនិតដែលបានពិពណ៌នានៅលើទំព័រនេះ ហើយនឹងជួយអ្នកធានាថាបរិយាកាសអភិវឌ្ឍន៍របស់អ្នកត្រូវបានកំណត់រចនាសម្ព័ន្ធយ៉ាងត្រឹមត្រូវសម្រាប់លទ្ធផល HDR។

លទ្ធផល HDR នៅក្នុងកម្មវិធីកែសម្រួល Godot
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

កម្មវិធីកែសម្រួល Godot នឹងប្រើលទ្ធផល HDR សម្រាប់បង្អួចមេរបស់វា នៅពេលដែលការកំណត់គម្រោង :ref:`Request HDR Output <class_ProjectSettings_property_display/window/hdr/request_hdr_output>` ត្រូវបានបើកដំណើរការ។ អ្នកអាចដឹងថាតើហ្គេមរបស់អ្នកកំពុងដំណើរការក្នុងរបៀបលទ្ធផល SDR ឬ HDR ដោយផ្អែកលើអក្សរនៅផ្នែកខាងស្តាំនៃរបារឧបករណ៍ទិដ្ឋភាពហ្គេម (game view toolbar)៖ ហ្គេមរបស់អ្នកកំពុងដំណើរការក្នុងរបៀប HDR នៅពេលដែលអក្សរ "HDR" លេចឡើងនៅជាប់នឹងទំហំបង្អួច។

.. image:: img/rendering_hdr_output_game_view.webp

លេខនៅក្នុងវង់ក្រចកនៅជាប់នឹងអក្សរ "HDR" គឺជា :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` បច្ចុប្បន្ន ដែលត្រូវបានពិពណ៌នានៅក្នុងផ្នែកខាងក្រោម។ អ្នកអាចបិទបើកលក្ខណៈសម្បត្តិ :ref:`Window.hdr_output_requested <class_Window_property_hdr_output_requested>` របស់ហ្គេមនៅក្នុងម៉ឺនុយជម្រើសបង្អួចហ្គេម៖

.. image:: img/rendering_hdr_output_game_window_options.webp

មូលដ្ឋានគ្រឹះនៃលទ្ធផល HDR
--------------------------

Godot ប្រើគំរូ `Extended Dynamic Range (EDR) <https://developer.apple.com/videos/play/wwdc2021/10161/>`__ សម្រាប់លទ្ធផល HDR។ ខណៈពេលដែលលទ្ធផល SDR អនុញ្ញាតឱ្យបង្ហាញតម្លៃសមាសធាតុពណ៌ចន្លោះពី ``0.0`` និង ``1.0`` លទ្ធផល HDR អនុញ្ញាតឱ្យមានតម្លៃខ្ពស់ជាង ``1.0``។ តម្លៃអតិបរមាដែលអាចបង្ហាញបានត្រូវបានផ្តល់ដោយ :ref:`Window.get_output_max_linear_value() <class_Window_method_get_output_max_linear_value>` ហើយវិធីសាស្ត្រនេះមានសុពលភាពនៅពេលប្រើ SDR ឬ HDR។

.. image:: img/rendering_hdr_output_fundamentals.webp

.. note::

   ក្រាហ្វទាំងនេះត្រូវបានបង្ហាញជារូបភាព SDR ដែលមិនមានពណ៌ HDR ណាមួយឡើយ។ ដើម្បីទូទាត់ដែនកំណត់នេះ របារមាត្រដ្ឋានប្រផេះតាមបណ្តោយអ័ក្សនីមួយៗមានបែបផែនភ្លឺ (glow effect) អនុវត្តដើម្បីតំណាងឱ្យតម្លៃដែលនៅក្រៅជួរ SDR។ "output max value" នៅក្នុងក្រាហ្វនេះតំណាងឱ្យតម្លៃសមាសធាតុពណ៌លីនេអ៊ែរអតិបរមាដែលត្រឡប់មកវិញដោយ :ref:`Window.get_output_max_linear_value() <class_Window_method_get_output_max_linear_value>`។

ការរចនាសម្រាប់លទ្ធផល HDR
--------------------------

មានវិធីសាស្ត្រចម្បងពីរដើម្បីទាញយកអត្ថប្រយោជន៍ច្រើនបំផុតពីលទ្ធផល HDR៖ ការប្រើប្រាស់ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` និងការប្រើប្រាស់ tonemapping។

ខណៈពេលដែលវិធីសាស្ត្រទាំងពីរអាចត្រូវបានប្រើនៅក្នុងគម្រោងតែមួយ tonemapping គួរតែត្រូវបានប្រើដើម្បីបង្កើតលទ្ធផល HDR ពី :ref:`Viewport <class_Viewport>` ដែលប្រើពន្លឺលើសពីសមត្ថភាពរបស់អេក្រង់ SDR, ពន្លឺប្រយោល (indirect lighting), global illumination, emissive materials, បែបផែន post-processing ឬបច្ចេកទេសផ្សេងទៀតដែលប្រើប្រាស់តម្លៃពណ៌នៅក្នុងឈុត។

:ref:`output max linear value <class_Window_method_get_output_max_linear_value>` គួរតែត្រូវបានប្រើដើម្បីបង្ហាញពណ៌ដោយផ្ទាល់ទៅកាន់អេក្រង់ដោយគ្មាន tonemapping និងដោយមិនប៉ះពាល់ដល់ពន្លឺ បែបផែន post-processing ឬពណ៌ជុំវិញប៉ុណ្ណោះ។ នេះធ្វើឱ្យ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` សមស្របយ៉ាងខ្លាំងសម្រាប់ :ref:`CanvasItems <class_CanvasItem>` ឬ unshaded materials នៅក្នុងឈុតដែលគ្មានពន្លឺ ឬមានពន្លឺមូលដ្ឋានដែលមិនលើសពីសមត្ថភាពរបស់អេក្រង់ SDR។

លក្ខណៈសម្បត្តិ :ref:`Viewport.own_world_3d <class_Viewport_property_own_world_3d>` អាចត្រូវបានប្រើដើម្បីបំបែកថា :ref:`Viewports <class_Viewport>` ណាខ្លះដែលរងផលប៉ះពាល់ដោយ tonemapping និងបែបផែន :ref:`class_WorldEnvironment` ផ្សេងទៀត។

ការប្រើប្រាស់ output max linear value
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

នៅក្នុងហ្គេម SDR-only បែបបុរាណ ការបង្ហាញពណ៌ភ្លឺបំផុតត្រូវបានកំណត់ដោយសមាសធាតុពណ៌ក្រហម បៃតង ឬខៀវនៃពណ៌ដែលឈានដល់អតិបរមា ``1.0``។ នៅពេលប្រើអេក្រង់ HDR ទំនើប ដែនកំណត់នេះលែងមានទៀតហើយ ហើយសមាសធាតុពណ៌លើសពី ``1.0`` អាចត្រូវបានបង្ហាញយ៉ាងត្រឹមត្រូវ។ Godot ផ្តល់តម្លៃសមាសធាតុពណ៌អតិបរមាដែលអាចបង្ហាញដោយអេក្រង់តាមរយៈ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>`។ តម្លៃនេះអាចត្រូវបានប្រើទាំងក្នុង SDR និង HDR ដែលធ្វើឱ្យវាងាយស្រួលក្នុងការបង្កើតហ្គេមរបស់អ្នកសម្រាប់របៀបលទ្ធផលទាំងពីរដោយមិនចាំបាច់ផ្លាស់ប្តូរឥរិយាបថដោយផ្អែកលើថាតើលទ្ធផល HDR ត្រូវបានបើកឬអត់នោះទេ។

:ref:`output max linear value <class_Window_method_get_output_max_linear_value>` អាចផ្លាស់ប្តូរញឹកញាប់នៅពេលដែលអ្នកលេងកែសម្រួលពន្លឺឧបករណ៍របស់ពួកគេ បើក ឬបិទលទ្ធផល HDR នៅលើឧបករណ៍របស់ពួកគេ ឬផ្លាស់ទីបង្អួចហ្គេមរវាងអេក្រង់ ដូច្នេះវាជារឿងសំខាន់ក្នុងការទាញយកតម្លៃនេះរៀងរាល់ស៊ុម ឬប្រើសញ្ញា :ref:`output max linear value changed <class_Window_signal_output_max_linear_value_changed>`។ តម្លៃនឹងស្មើនឹង ``1.0`` ជានិច្ចនៅក្នុងរបៀប SDR ហើយក៏អាចស្មើនឹង ``1.0`` នៅពេលដែលលទ្ធផល HDR ត្រូវបានបើក ហើយអ្នកលេងបានកែសម្រួលអេក្រង់របស់ពួកគេទៅពន្លឺអតិបរមាផងដែរ។

យកល្អគួរប្រើ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នេះជាមួយ "highlights" និងបែបផែនពិសេសដែលមានរយៈពេលខ្លី ឬពាក់ព័ន្ធនឹងផ្នែកតូចមួយនៃអេក្រង់។ ប្រសិនបើភាគច្រើននៃអេក្រង់ត្រូវបានបង្ហាញនៅពន្លឺអតិបរមានេះលើសពីរយៈពេលខ្លី វានឹងធ្វើឱ្យហ្គេមលេចឡើងភ្លឺខ្លាំងមិនស្រួលភ្នែក ដូចជាហ្គេមកំពុងព្រងើយកន្តើយនឹងការកំណត់ពន្លឺឧបករណ៍អ៊ីចឹង។ អ្នកក៏អាចរកឃើញថាបែបផែនមួយចំនួនមើលទៅល្អបំផុតនៅពេលកំណត់ត្រឹមតម្លៃលីនេអ៊ែរអតិបរមាដែលធំជាង ``1.0`` ប៉ុន្តែតិចជាង :ref:`output max linear value <class_Window_method_get_output_max_linear_value>`។
អ្នកអាចអានបន្ថែមអំពីរបៀបដែលជួនកាលគេចង់កំណត់តម្លៃ HDR អតិបរមានៅក្នុងប្រកាស `HDR and User Interfaces <https://android-developers.googleblog.com/2025/09/hdr-and-user-interfaces.html>`__ នៃ Android Developers Blog។

ការបំប្លែងពណ៌ឱ្យទៅជាភ្លឺបំផុតដែលអេក្រង់អាចបង្ហាញបានអាចធ្វើទៅបានដោយប្រើស្គ្រីប។ នៅពេលធ្វើការជាមួយ :ref:`class_CanvasItem` វាអាចងាយស្រួលក្នុងការអនុវត្តពណ៌ដែលបានកែប្រែជាលទ្ធផលទៅលើលក្ខណៈសម្បត្តិ :ref:`modulate <class_canvasitem_property_modulate>` ឬ :ref:`self_modulate <class_canvasitem_property_self_modulate>` ដោយកំណត់ពណ៌មូលដ្ឋាននៃ :ref:`class_CanvasItem` ទៅជា :ref:`ពណ៌ស <class_color_constant_white>`។ ស្គ្រីបខាងក្រោមបង្ហាញពីរឿងនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

	extends CanvasItem

	# Set this to your desired color when the CanvasItem's base color is white.
	@export var sdr_self_modulate: Color = Color.WHITE

	# Set this to -1.0 to disable limiting the maximum color value.
	@export_range(0, 20, 0.1, "or_less", "or_greater") var max_linear_value_limit: float = -1.0


	func _enter_tree() -> void:
		var window: Window = get_window()
		window.output_max_linear_value_changed.connect(_on_output_max_linear_value_changed)
		_on_output_max_linear_value_changed(window.get_output_max_linear_value())


	func _exit_tree() -> void:
		get_window().output_max_linear_value_changed.disconnect(_on_output_max_linear_value_changed)


	func _on_output_max_linear_value_changed(output_max_linear_value: float) -> void:
		# Adjust the brightness of color to be the brightest possible, regardless
		# of SDR or HDR output, but no brighter than max_linear_value_limit.
		if max_linear_value_limit >= 0.0:
			output_max_linear_value = minf(output_max_linear_value, max_linear_value_limit)
		self_modulate = normalize_color(sdr_self_modulate, output_max_linear_value)


	func normalize_color(srgb_color, output_max_linear_value = 1.0):
		# Color must be linear-encoded to use math operations.
		var linear_color = srgb_color.srgb_to_linear()
		var max_rgb_value = maxf(linear_color.r, maxf(linear_color.g, linear_color.b))
		var brightness_scale = output_max_linear_value / max_rgb_value
		linear_color *= brightness_scale
		# Undo changes to the alpha channel, which should not be modified.
		linear_color.a = srgb_color.a
		# Convert back to nonlinear sRGB encoding, which is required for Color in
		# Godot unless stated otherwise.
		return linear_color.linear_to_srgb()

`គម្រោងសាកល្បង HDR output <https://github.com/godotengine/godot-demo-projects/tree/master/misc/hdr_output>`__ រួមបញ្ចូលកំណែកម្រិតខ្ពស់បន្ថែមទៀតនៃស្គ្រីបនេះ និងឧទាហរណ៍អំពីរបៀបដែលវិធីសាស្ត្រនេះអាចត្រូវបានប្រើនៅក្នុងគម្រោងរបស់អ្នក។

ការប្រើប្រាស់ Tonemapping
^^^^^^^^^^^^^^^^^^^^^^^^^

ដើម្បីបង្កើតលទ្ធផល HDR ដោយមិនប្រើ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ឈុតរបស់អ្នកនឹងត្រូវការតម្លៃពណ៌ដែលលើសពីអ្វីដែលអេក្រង់ SDR អាចបង្ហាញបាន ដូច្នេះវាជារឿងសំខាន់ក្នុងការប្រើ tonemapper ដូចជា :ref:`Reinhard <class_Environment_constant_tone_mapper_reinhardt>` ឬ :ref:`AgX <class_Environment_constant_tone_mapper_agx>` ដើម្បីគ្រប់គ្រងការបង្ហាញតម្លៃឈុតភ្លឺទាំងនេះនៅលើអេក្រង់ទាំង SDR និង HDR។

**Tonemapping និង HDR**

តួនាទីចម្បងរបស់ tonemapper គឺកាត់បន្ថយ dynamic range នៃឈុតធម្មជាតិដែលមាន dynamic range នៃពន្លឺខ្ពស់ខ្លាំង ទៅជា dynamic range តូចជាងមុនដែលអាចបង្ហាញនៅលើអេក្រង់។
Tonemappers នៅក្នុង Godot ប្រើ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ដើម្បីកំណត់ជួរលទ្ធផលដែលអេក្រង់មានសមត្ថភាពបង្ហាញ។ ឧទាហរណ៍ ជាមួយ :ref:`Reinhard <class_Environment_constant_tone_mapper_reinhardt>` tonemapper នៅក្នុង Godot តម្លៃឈុតលីនេអ៊ែរក្នុងជួរ ``0.0`` ដល់ :ref:`tonemap white <class_Environment_property_tonemap_white>` ត្រូវបានផ្គូផ្គងទៅនឹងជួរលទ្ធផល ``0.0`` ដល់ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>`។

.. image:: img/rendering_hdr_output_sdr_tonemap.webp

ជាមួយវិធីសាស្ត្រនេះ អ្នកអាចកែសម្រួល :ref:`tonemap white <class_Environment_property_tonemap_white>` ដើម្បីឱ្យប្រាកដថាតម្លៃឈុតលីនេអ៊ែរណាមួយនៅក្រោម :ref:`tonemap white <class_Environment_property_tonemap_white>` នឹងត្រូវបានបង្ហាញដោយគ្មានការកាត់ (clipping)។ នេះធានាថាព័ត៌មានលម្អិតមិនត្រូវបានបាត់បង់នៅពេលបង្ហាញរូបភាពនៅលើអេក្រង់ដែលមាន dynamic range ទាបជាងឈុតដើម។

.. image:: img/rendering_hdr_output_tonemap_white.jpg

ខណៈពេលដែលឥរិយាបថនេះមានស្ថេរភាពឥតខ្ចោះនៅក្នុង SDR ដែល :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ត្រូវបានកំណត់ថេរនៅ ``1.0`` ឥរិយាបថនេះមានភាពប្រែប្រួល (dynamic) ជាមួយ HDR ដោយផ្អែកលើសមត្ថភាពរបស់អេក្រង់៖

.. image:: img/rendering_hdr_output_hdr_tonemap.webp

ដូចដែលបានបង្ហាញនៅក្នុងក្រាហ្វខាងលើ :ref:`Reinhard <class_Environment_constant_tone_mapper_reinhardt>` tonemapper នឹងមានឥរិយាបថដូចគ្នានឹង :ref:`Linear <class_Environment_constant_tone_mapper_linear>` tonemapper នៅពេលដែល :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ស្មើនឹង ឬខ្ពស់ជាង :ref:`tonemap white <class_Environment_property_tonemap_white>`។ នេះអនុញ្ញាតឱ្យបង្កើតពណ៌ឡើងវិញបានត្រឹមត្រូវនៅលើអេក្រង់ HDR ដែលមានសមត្ថភាពបង្កើតតម្លៃឈុតភ្លឺជាងដើមឡើងវិញ។
នៅពេលដែល :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` បានកើនឡើងខ្ពស់ជាង :ref:`tonemap white <class_Environment_property_tonemap_white>` នោះ tonemap white នឹងត្រូវបានកែសម្រួលឱ្យត្រូវនឹង output max linear value នេះ។

:ref:`AgX <class_Environment_constant_tone_mapper_agx>` tonemapper មានឥរិយាបថស្រដៀងនឹង :ref:`Reinhard <class_Environment_constant_tone_mapper_reinhardt>` តាមរបៀបនេះ ប៉ុន្តែ :ref:`tonemap white <class_Environment_property_tonemap_agx_white>` របស់វាតែងតែត្រូវបានគុណនឹង :ref:`output max linear value <class_Window_method_get_output_max_linear_value>`។
:ref:`Linear <class_Environment_constant_tone_mapper_linear>` tonemapper មិនអនុវត្ត tonemapping ទាល់តែសោះ; :ref:`tonemap white <class_Environment_property_tonemap_white>` របស់វាស្មើនឹង :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នៅក្នុងគ្រប់សេណារីយ៉ូទាំងអស់។
:ref:`Filmic <class_Environment_constant_tone_mapper_filmic>` និង :ref:`ACES <class_Environment_constant_tone_mapper_aces>` tonemappers ព្រងើយកន្តើយនឹង :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ទាំងស្រុង ហើយតែងតែបង្កើតរូបភាពនៅក្នុងជួរ SDR ជានិច្ច។

ហេតុអ្វីមិនគួរលាយបញ្ចូល output max linear value ជាមួយបច្ចេកទេសផ្សេងទៀត?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Tonemapping, ពន្លឺប្រយោល, global illumination និងបែបផែន post-processing ទាំងអស់ពឹងផ្អែកលើតម្លៃពណ៌ឈុតដែលមានស្ថេរភាព ដើម្បីបង្កើតលទ្ធផលជាប់លាប់ និងអាចទស្សន៍ទាយបានទាំងក្នុងរបៀប SDR និង HDR។
ប្រសិនបើអ្នកអភិវឌ្ឍន៍ប្រើប្រភេទបច្ចេកទេសទាំងនេះជាមួយឈុតដែលមានតម្លៃពណ៌ផ្លាស់ប្តូរដោយផ្អែកលើ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` លទ្ធផលនឹងលែងស្រដៀងគ្នាសម្រាប់អេក្រង់ដែលមានសមត្ថភាពខុសៗគ្នាទៀតហើយ។

ឧទាហរណ៍ កម្លាំងនៃបែបផែនភ្លឺ (glow effect) ត្រូវបានជះឥទ្ធិពលដោយផ្ទាល់ដោយពន្លឺនៃឈុត។ ប្រសិនបើពន្លឺឈុតផ្លាស់ប្តូរដោយផ្អែកលើ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នោះកម្លាំង glow ក៏នឹងផ្លាស់ប្តូរដែរ៖ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ធំជាងនឹងបង្កើតបែបផែន glow កាន់តែខ្លាំង ដែលជាទូទៅគឺជាឥរិយាបថដែលមិនចង់បាន។

តម្លៃពន្លឺដាច់ខាត (Absolute luminance values)
---------------------------------------------

នៅពេលប្រើលទ្ធផល HDR, :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ត្រូវបានគណនាដោយផ្អែកលើ reference white luminance និងពន្លឺអតិបរមារបស់អេក្រង់។

តម្លៃពន្លឺពណ៌សយោង (Reference white luminance)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Reference white luminance ឬហៅកាត់ថា reference luminance តំណាងឱ្យតម្លៃពណ៌ស SDR ភ្លឺបំផុតដែលអាចធ្វើទៅបាន។ នៅពេលអ្នកប្រើប្រាស់ផ្លាស់ប្តូរការកំណត់ពន្លឺនៃឧបករណ៍ដែលកំពុងបង្កើតសញ្ញាវីដេអូ ដូចជាកុំព្យូទ័រលើតុ កុំព្យូទ័រយួរដៃ ឬស្មាតហ្វូន ពួកគេគ្រាន់តែកំពុងកែសម្រួល reference luminance របស់ពួកគេប៉ុណ្ណោះ។ នៅលើស្មាតហ្វូន ការផ្លាស់ប្តូរនេះអាចកើតឡើងដោយស្វ័យប្រវត្តិតាមរយៈមុខងារពន្លឺអេក្រង់ស្វ័យប្រវត្តិរបស់ស្មាតហ្វូន ហើយក៏កើតឡើងនៅពេលអ្នកប្រើប្រាស់កែសម្រួលពន្លឺអេក្រង់ដោយដៃផងដែរ។ នៅលើកុំព្យូទ័រលើតុ ឬកុំព្យូទ័រយួរដៃ មានវិធីផ្សេងៗគ្នាដើម្បីកែសម្រួល reference luminance នេះអាស្រ័យលើប្រព័ន្ធប្រតិបត្តិការ។

តម្លៃនេះជាធម្មតាមានប្រហែល 100 ទៅ 300 nits ហើយតែងតែត្រូវបានតំណាងដោយ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` ស្មើនឹង ``1.0`` ពិតប្រាកដ។
តម្លៃនេះក៏អាចត្រូវបានគេហៅថា "paper white" ឬ "SDR white level" ផងដែរ។

.. note::

	នៅពេលប្រើអេក្រង់ខាងក្រៅនៅលើ Windows ការកំណត់អេក្រង់ HDR *SDR content brightness* គ្រប់គ្រងដោយផ្ទាល់នូវតម្លៃ reference luminance ហើយជាមធ្យោបាយចម្បងដើម្បីកែសម្រួលពន្លឺនៃផ្ទៃតុ Windows និង Godot។ នៅពេលប្រើអេក្រង់ HDR ដែលភ្ជាប់មកជាមួយនៅលើ Windows ការផ្លាស់ប្តូរ *HDR content brightness* ក៏គ្រប់គ្រងដោយផ្ទាល់នូវ reference luminance ដែរ ប៉ុន្តែមិនមានផលប៉ះពាល់ដល់ពន្លឺនៃផ្ទៃតុ Windows ឬ Godot ទេ ព្រោះការអនុវត្តពន្លឺដាច់ដោយឡែកមួយបានលុបចោលផលប៉ះពាល់ណាមួយនៃការផ្លាស់ប្តូរទៅលើ reference luminance។

តម្លៃពន្លឺអតិបរមា (Maximum luminance)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Maximum luminance គឺជាលក្ខណៈសម្បត្តិរបស់អេក្រង់ HDR។ តម្លៃនេះអាចមានចាប់ពី 250 ដល់ 2,000 nits ឬលើសពីនេះ។ វាជារឿងធម្មតាសម្រាប់អេក្រង់ខាងក្រៅក្នុងការរាយការណ៍តម្លៃពន្លឺអតិបរមាដែលខ្ពស់ជាងសមត្ថភាពរូបវន្តរបស់អេក្រង់ ដែលបណ្តាលឱ្យមាន tonemapping ដែលមើលឃើញត្រូវបានអនុវត្តដោយអេក្រង់។
ប្រព័ន្ធប្រតិបត្តិការកុំព្យូទ័រលើតុ ឬកុំព្យូទ័រយួរដៃមួយចំនួនផ្តល់មធ្យោបាយដើម្បីក្រិតតាមខ្នាត (calibrate) តម្លៃពន្លឺអតិបរមាដែលត្រូវបានប្រើសម្រាប់អេក្រង់ខាងក្រៅនីមួយៗ។

.. note::

	នៅពេលប្រើអេក្រង់ភ្ជាប់មកជាមួយនៅលើ Windows ពន្លឺអតិបរមាដែលបានរាយការណ៍នឹងផ្លាស់ប្តូរនៅពេលអ្នកប្រើប្រាស់កែសម្រួលពន្លឺអេក្រង់កុំព្យូទ័រយួរដៃរបស់ពួកគេ ខណៈពេលដែល reference luminance ដែលបានរាយការណ៍នៅតែថេរ។
	ឥរិយាបថនេះគឺផ្ទុយពីការប្រើអេក្រង់ខាងក្រៅនៅលើ Windows និងការកែសម្រួលការកំណត់អេក្រង់ HDR *SDR content brightness* ហើយក៏ផ្ទុយពីវេទិកាផ្សេងទៀតដែរ។

Output max linear value នៅក្នុងការអនុវត្តជាក់ស្តែង
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

នៅពេលស្ថិតក្នុងរបៀប HDR, :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នឹងកើនឡើងនៅពេលអ្នកប្រើប្រាស់បន្ថយ reference luminance របស់ពួកគេ ព្រោះ HDR headroom កាន់តែច្រើនអាចប្រើបាន។ ស្រដៀងគ្នានេះដែរ នៅពេលអ្នកប្រើប្រាស់បង្កើន reference luminance របស់ពួកគេ ពួកគេនឹងមាន HDR headroom តិចជាងមុន ហើយ :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នឹងថយចុះ។ ក្នុងករណីខ្លះ នៅពេលប្រើរបៀប HDR ជាមួយនឹង reference luminance ខ្ពស់បំផុត :ref:`output max linear value <class_Window_method_get_output_max_linear_value>` នឹងស្មើនឹង ``1.0`` ដែលត្រូវគ្នានឹងឥរិយាបថ SDR ព្រោះមិនមាន HDR headroom អាចប្រើបានឡើយ។

មិនមែនអេក្រង់ទាំងអស់សុទ្ធតែដូចគ្នាទេ
-----------------------------------------

ស្តង់ដារ SDR ត្រូវបានរចនាឡើងដើម្បីឱ្យត្រូវនឹងសមត្ថភាពរបស់អេក្រង់ដែលមានស្រាប់ដែលត្រូវបានប្រើប្រាស់ជាទូទៅជុំវិញពិភពលោក។ ស្តង់ដារ HDR ត្រូវបានសរសេរឡើងដោយចេតនាជាមួយនឹងវិធីសាស្ត្រផ្ទុយគ្នា៖ ពួកវាត្រូវបានរចនាឡើងដើម្បីប្រើប្រាស់សមត្ថភាពរបស់អេក្រង់ដ៏ល្អឥតខ្ចោះមួយដែលមិនទាន់មានប្រើប្រាស់យ៉ាងទូលំទូលាយនៅឡើយ។

នៅក្នុងការអនុវត្តជាក់ស្តែង នេះមានន័យថាអេក្រង់ HDR ទូទៅអាចធ្វើ tonemapping, gamut mapping ឬ dynamic tonemapping (DTM) ផ្ទាល់ខ្លួនរបស់ពួកវា ដើម្បីគាំទ្រមាតិកាដែលលាតសន្ធឹងដល់ជួរ gamut និងពន្លឺធំជាងអ្វីដែលផ្នែករឹងរូបវន្តអាចសម្រេចបាន។ អេក្រង់មួយចំនួនមិនមានសមត្ថភាពបង្ហាញតម្លៃពណ៌ភ្លឺខ្លាំងដែលបំពេញលើសពីផ្នែកតូចមួយ (1% ទៅ 10%) នៃអេក្រង់ទេ ហើយនឹងបន្ថយពន្លឺរូបភាពទាំងមូល ឬផ្នែកខ្លះនៃរូបភាពជាបណ្តោះអាសន្ននៅពេលរឿងនេះកើតឡើង។ មុខងារទាំងនេះអាចបង្កើតពណ៌ដែលមិនតំណាងឱ្យអេក្រង់ផ្សេងទៀត ដូច្នេះយកល្អគួរបិទពួកវាប្រសិនបើអាច នៅពេលអភិវឌ្ឍហ្គេម HDR របស់អ្នក។ អ្នកអាចបិទមុខងារទាំងនេះមួយចំនួន ឬទាំងអស់ដោយបើករបៀប HGiG នៅលើអេក្រង់របស់អ្នក ឬកំណត់របៀបអេក្រង់ទៅជា "clip" និង/ឬ "stable"។ អេក្រង់ HDR មួយចំនួនអាចបង្ហាញពណ៌ងងឹត ឬពណ៌ឆ្អែតខុសពីអេក្រង់ដទៃ; ភាពខុសគ្នានៃរូបរាងនេះជារឿយៗជាលទ្ធផលនៃបច្ចេកវិទ្យាអេក្រង់។
