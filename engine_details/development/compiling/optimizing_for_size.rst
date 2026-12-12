.. _doc_optimizing_for_size:

ការបង្កើនប្រសិទ្ធភាពការបង្កើតសម្រាប់ទំហំតូច
===========================================

.. highlight:: shell

ហេតុផល
-------

ជួនកាល វាជាការចង់បានក្នុងការបង្កើនប្រសិទ្ធភាពការបង្កើតសម្រាប់ទំហំតូចជាជាងល្បឿន។
នេះមានន័យថា មិនចងក្រងអនុគមន៍ដែលមិនបានប្រើចេញពីម៉ាស៊ីនហ្គេម ក៏ដូចជាការប្រើប្រាស់
compiler flags ជាក់លាក់ដើម្បីជួយកាត់បន្ថយទំហំការបង្កើត។
ស្ថានភាពទូទៅរួមមានការបង្កើត builds សម្រាប់ប្រព័ន្ធទូរសព្ទ និង Web។

មេរៀននេះមានបំណងផ្តល់ទិដ្ឋភាពទូទៅអំពីវិធីសាស្ត្រផ្សេងៗដើម្បីបង្កើត
binary ដែលមានទំហំតូចជាងមុន។ មុនពេលបន្ត អ្នកគួរតែអានមេរៀនមុនៗ
ស្តីពីការចងក្រង Godot សម្រាប់ប្រព័ន្ធនីមួយៗ។

ជម្រើសខាងក្រោមត្រូវបានរាយតាមលំដាប់ពីសំខាន់បំផុត (សន្សំទំហំច្រើនបំផុត)
ទៅសំខាន់តិចបំផុត (សន្សំទំហំតិចបំផុត)។

ការដកនិមិត្តសញ្ញាចេញពី binaries (Stripping binaries)
----------------------------------------------------

- **ការសន្សំទំហំ៖** ខ្ពស់ខ្លាំង
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** បាទ/ចាស

ប្រសិនបើអ្នកបង្កើត Windows (MinGW), Linux ឬ macOS binaries ពីកូដប្រភព សូមចងចាំថាត្រូវ
ដក debug symbols ចេញពី binaries ដោយដំឡើងកញ្ចប់ ``strip`` ពី distribution របស់អ្នក
បន្ទាប់មកដំណើរការ៖

::

    strip path/to/godot.binary

នៅលើ Windows ``strip.exe`` ត្រូវបានបញ្ចូលក្នុងការរៀបចំ MinGW toolchain ភាគច្រើន។

វានឹងកាត់បន្ថយទំហំនៃ binaries ដែលបានចងក្រងចន្លោះពី 5× ទៅ 10×។
គុណវិបត្តិគឺថា crash backtraces នឹងលែងផ្តល់ព័ត៌មានត្រឹមត្រូវទៀតហើយ
(ដែលមានប្រយោជន៍សម្រាប់ការស្វែងរកមូលហេតុនៃការគាំងកម្មវិធី)។
:ref:`C++ profilers <doc_using_cpp_profilers>` ក៏នឹងលែងអាចបង្ហាញ
ឈ្មោះអនុគមន៍បានទៀតដែរ (នេះមិនប៉ះពាល់ដល់ GDScript profiler ដែលមានស្រាប់ឡើយ)។

.. note::

    ពាក្យបញ្ជាខាងលើនឹងមិនដំណើរការលើ Windows binaries ដែលបានចងក្រងជាមួយ MSVC
    និងប្រព័ន្ធដូចជា Android និង Web ទេ។ ជំនួសមកវិញ សូមបញ្ជូន ``debug_symbols=no``
    នៅលើបន្ទាត់ពាក្យបញ្ជា SCons នៅពេលចងក្រង។

ការចងក្រងជាមួយ link-time optimization
--------------------------------------

- **ការសន្សំទំហំ៖** ខ្ពស់
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** បាទ/ចាស

ការបើក link-time optimization ផលិត binaries ដែលមានប្រសិទ្ធភាពជាងមុន ទាំងក្នុង
លក្ខខណ្ឌនៃដំណើរការ និងទំហំឯកសារ។ វាដំណើរការដោយលុបបំបាត់
template functions ស្ទួន និងកូដដែលមិនបានប្រើ។ បច្ចុប្បន្នវាអាចប្រើបានជាមួយ compilers GCC
និង MSVC៖

::

    scons target=template_release lto=full

ការភ្ជាប់ (linking) ក្លាយជាយឺតជាងមុន និងប្រើប្រាស់ RAM ច្រើនជាងមុនជាមួយជម្រើសនេះ
ដូច្នេះវាគួរតែត្រូវបានប្រើសម្រាប់តែ release builds ប៉ុណ្ណោះ។ អ្នកត្រូវមានយ៉ាងហោចណាស់
RAM 8 GB ទំនេរសម្រាប់ការភ្ជាប់ដោយជោគជ័យនៅពេលបើក LTO។ ដោយសារប្រព័ន្ធប្រតិបត្តិការ
និងកម្មវិធីផ្សេងៗនឹងប្រើប្រាស់ RAM ខ្លះ ជាក់ស្តែងអ្នកត្រូវការ RAM 12 GB
ដំឡើងនៅក្នុងប្រព័ន្ធរបស់អ្នក (យកល្អ 16 GB) ដើម្បីចងក្រង Godot ដោយបើក LTO។

ការបង្កើនប្រសិទ្ធភាពសម្រាប់ទំហំជំនួសឱ្យល្បឿន
---------------------------------------------

- **ការសន្សំទំហំ៖** ខ្ពស់
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** បាទ/ចាស ប៉ុន្តែសម្រាប់តែ web builds ប៉ុណ្ណោះ

វាអាចចងក្រង Godot ដោយប្រើការបង្កើនប្រសិទ្ធភាពទំហំ (ជំនួសឱ្យល្បឿន)។
ដើម្បីបើកដំណើរការវា សូមកំណត់ទង់ ``optimize`` ទៅជា ``size``៖

::

    scons target=template_release optimize=size

ប្រព័ន្ធមួយចំនួនដូចជា WebAssembly ប្រើរបៀបនេះដោយលំនាំដើមរួចហើយ។

Godot 4.5 បានណែនាំជម្រើស ``size_extra`` ដែលអាចកាត់បន្ថយទំហំបន្ថែមទៀត។

::

    scons target=template_release optimize=size_extra

ការរកឃើញមុខងារដែលបានប្រើពីគម្រោងបច្ចុប្បន្ន និងការបិទមុខងារដែលមិនបានប្រើ
----------------------------------------------------------------------------

- **ការសន្សំទំហំ៖** មធ្យមទៅខ្ពស់ អាស្រ័យលើគម្រោង
- **កម្រិតលំបាក៖** ងាយស្រួលទៅមធ្យម អាស្រ័យលើគម្រោង
- **បានអនុវត្តក្នុង official builds៖** ទេ

Godot មានឧបករណ៍ :ref:`doc_engine_compilation_configuration_editor` ដែលអាចរកឃើញ
មុខងារដែលបានប្រើនៅក្នុងគម្រោងបច្ចុប្បន្ន ហើយបង្កើត build profile មួយ។ នៅពេលរក្សាទុករួច
build profile នេះអាចត្រូវបានបញ្ជូនទៅកាន់ SCons នៅពេលចងក្រងគំរូនាំចេញផ្ទាល់ខ្លួន៖

::

    scons target=template_release build_profile=/path/to/profile.gdbuild

សូមចំណាំថា សម្រាប់គម្រោងមួយចំនួន ការរកឃើញមុខងារអាចខ្លាំងពេក ហើយបិទ
មុខងារដែលពិតជាត្រូវការនៅពេលដំណើរការ។ នេះអាចកើតឡើងប្រសិនបើមុខងារមួយចំនួនត្រូវបានប្រើ
តាមរបៀបដែលការប្រើប្រាស់របស់ពួកវាមិនអាចរកឃើញជាលក្ខណៈ static បាន (ដូចជាស្គ្រីបដែលត្រូវបាន
បង្កើតដោយកូដ និងដំណើរការនៅពេល runtime)។

មុខងារជាក់លាក់បន្ថែមទៀតអាចត្រូវបានបិទដោយអនុវត្តតាមផ្នែកខាងក្រោម ប៉ុន្តែសូមចងចាំថា
មុខងារជាច្រើនត្រូវបានរកឃើញដោយស្វ័យប្រវត្តិដោយឧបករណ៍រកឃើញការកំណត់រចនាសម្ព័ន្ធចងក្រងម៉ាស៊ីនហ្គេម។

ការបិទ advanced text server
----------------------------

- **ការសន្សំទំហំ៖** ខ្ពស់
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** ទេ

ដោយលំនាំដើម Godot ប្រើ advanced text server ជាមួយនឹងការគាំទ្រសម្រាប់
មុខងារដូចខាងក្រោម៖

- ការតម្រៀបអក្សរពីស្តាំទៅឆ្វេង និងអក្សរស្មុគស្មាញ ដែលត្រូវការសម្រាប់សរសេរភាសា
  ដូចជាភាសាអារ៉ាប់ និងហេប្រឺ។
- Font ligatures និងមុខងារ OpenType (ដូចជា small capitals, fractions និង
  slashed zero)។

Godot ផ្តល់ជូន fallback text server ដែលមិនត្រូវបានចងក្រងដោយលំនាំដើម។ Text server នេះ
អាចត្រូវបានប្រើជាជម្រើសស្រាលជាងមុនជំនួសឱ្យ advanced text server លំនាំដើម៖

::

    scons target=template_release module_text_server_adv_enabled=no module_text_server_fb_enabled=yes

ប្រសិនបើអ្នកមានបំណងគាំទ្រតែភាសាដែលផ្អែកលើអក្សរឡាតាំង ក្រិក និងស៊ីរីលីកនៅក្នុង
គម្រោងរបស់អ្នក នោះ fallback text server គួរតែគ្រប់គ្រាន់ហើយ។

fallback text server នេះក៏អាចដំណើរការអត្ថបទចំនួនច្រើនបានលឿនជាង
advanced text server ផងដែរ។ នេះធ្វើឱ្យ fallback text server សមស្របខ្លាំង
សម្រាប់គម្រោងទូរសព្ទ/web។

.. note::

    សូមចងចាំថាត្រូវបញ្ជូន ``module_text_server_fb_enabled=yes`` ជានិច្ចនៅពេលប្រើ
    ``module_text_server_adv_enabled=no``។ បើមិនដូច្នោះទេ binary ដែលបានចងក្រងនឹងមិន
    មានផ្ទុក text server ណាមួយឡើយ ដែលមានន័យថានឹងគ្មានអត្ថបទណាមួយត្រូវបានបង្ហាញទាល់តែសោះនៅពេល
    ដំណើរការគម្រោង។

ការបិទ 3D
---------

- **ការសន្សំទំហំ៖** មធ្យម
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** ទេ

សម្រាប់ហ្គេម 2D ឬ :ref:`កម្មវិធី <doc_creating_applications>`
ការមានម៉ាស៊ីន 3D ទាំងមូលនៅក្នុងកម្មវិធីជាទូទៅមិនសមហេតុផលទេ។
ដោយសារហេតុនេះ មានទង់បង្កើតមួយដើម្បីបិទវា៖

::

    scons target=template_release disable_3d=yes

ជម្រើសនេះអាចប្រើបានសម្រាប់តែការបង្កើត export template ប៉ុណ្ណោះ ព្រោះកម្មវិធីកែសម្រួលមិនត្រូវបានរចនាឡើង
ដើម្បីដំណើរការដោយគ្មានការគាំទ្រ 3D ទេ។ នៅពេលបិទ 3D ទំហំ binary អាចត្រូវបានកាត់បន្ថយ
ប្រហែល 15%។

ការបិទ 2D
---------

- **ការសន្សំទំហំ៖** មធ្យម
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** ទេ

ស្រដៀងគ្នាដែរ សម្រាប់ហ្គេម 3D ឬ :ref:`កម្មវិធី <doc_creating_applications>`
ការមានម៉ាស៊ីន 2D ទាំងមូលនៅក្នុងកម្មវិធីជាទូទៅមិនសមហេតុផលទេ។
ដោយសារហេតុនេះ មានទង់បង្កើតមួយដើម្បីបិទវា៖

::

    scons target=template_release disable_2d=yes

ជម្រើសនេះបិទ 2D nodes ទាំងអស់ដែលកើតចេញពី :ref:`class_Node2D`។
GUI nodes ដែលកើតចេញពី :ref:`class_Control` នៅតែអាចប្រើបានដដែល។

ជម្រើសនេះអាចប្រើបានសម្រាប់តែការបង្កើត export template ប៉ុណ្ណោះ ព្រោះកម្មវិធីកែសម្រួលមិនត្រូវបានរចនាឡើង
ដើម្បីដំណើរការដោយគ្មានការគាំទ្រ 2D ទេ។ នៅពេលបិទ 2D ទំហំ binary អាចត្រូវបានកាត់បន្ថយ
ប្រហែល 10%។

ការបិទ advanced GUI objects
----------------------------

- **ការសន្សំទំហំ៖** មធ្យម
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** ទេ

ហ្គេមតូចៗភាគច្រើនមិនត្រូវការ GUI controls ស្មុគស្មាញដូចជា Tree, ItemList,
TextEdit ឬ GraphEdit ទេ។ ពួកវាអាចត្រូវបានបិទដោយប្រើទង់បង្កើត៖

::

    scons target=template_release disable_advanced_gui=yes

នេះគឺជាអ្វីៗទាំងអស់ដែលនឹងត្រូវបានបិទ៖

- :ref:`class_AcceptDialog`
- :ref:`class_CharFXTransform`
- :ref:`class_CodeEdit`
- :ref:`class_CodeHighlighter`
- :ref:`class_ColorPicker`
- :ref:`class_ColorPickerButton`
- :ref:`class_ConfirmationDialog`
- :ref:`class_FileDialog`
- :ref:`class_FoldableContainer`
- :ref:`class_FoldableGroup`
- :ref:`class_GraphEdit`
- :ref:`class_GraphElement`
- :ref:`class_GraphFrame`
- :ref:`class_GraphNode`
- :ref:`class_HSplitContainer`
- :ref:`class_MenuBar`
- :ref:`class_MenuButton`
- :ref:`class_OptionButton`
- :ref:`class_PopupMenu` (នឹងធ្វើឱ្យ popup menus ទាំងអស់មិនអាចប្រើបាននៅក្នុងកូដសម្រាប់ថ្នាក់ដែលប្រើពួកវា
  ដូចជា :ref:`class_LineEdit` ទោះបីជាថ្នាក់ទាំងនោះនៅតែអាចប្រើបានក៏ដោយ)
- :ref:`class_RichTextEffect`
- :ref:`class_RichTextLabel`
- :ref:`class_SpinBox`
- :ref:`class_SplitContainer`
- :ref:`class_SubViewportContainer`
- :ref:`class_SyntaxHighlighter`
- :ref:`class_TextEdit`
- :ref:`class_Tree`
- :ref:`class_TreeItem`
- :ref:`class_VSplitContainer`

ការបិទម៉ាស៊ីនរូបវិទ្យា (physics engines)
----------------------------------------

- **ការសន្សំទំហំ៖** ទាបទៅមធ្យម
- **កម្រិតលំបាក៖** ងាយស្រួល
- **បានអនុវត្តក្នុង official builds៖** ទេ

ប្រសិនបើគម្រោង 3D របស់អ្នកប្រើ Jolt Physics អ្នកអាចបិទ GodotPhysics3D នៅពេលចងក្រងបាន
ព្រោះវានឹងមិនត្រូវបានប្រើឡើយ៖

::

    scons target=template_release module_godot_physics_3d_enabled=no

ផ្ទុយទៅវិញ ប្រសិនបើគម្រោង 3D របស់អ្នកប្រើ GodotPhysics3D អ្នកអាចបិទ Jolt Physics នៅពេលចងក្រងបាន៖

::

    scons target=template_release module_jolt_enabled=no

ប្រសិនបើគម្រោងរបស់អ្នកប្រើការបង្ហាញ 3D ប៉ុន្តែមិនប្រើរូបវិទ្យា (ឬការបង្ហាញ 2D ប៉ុន្តែមិនប្រើរូបវិទ្យា)
អ្នកក៏អាចបិទរូបវិទ្យា 2D ឬ 3D ទាំងស្រុងបានដែរ។ គម្រោង 3D ភាគច្រើនអាចទាញយកប្រយោជន៍
ពីចំណុចនេះ ព្រោះពួកវាមិនប្រើប្រាស់រូបវិទ្យា 2D ឡើយ៖

::

    scons target=template_release disable_physics_2d=yes

::

    scons target=template_release disable_physics_3d=yes

ការបិទម៉ូឌុលដែលមិនចង់បាន
-------------------------

- **ការសន្សំទំហំ៖** ទាបខ្លាំងទៅមធ្យម អាស្រ័យលើម៉ូឌុល
- **កម្រិតលំបាក៖** មធ្យមទៅពិបាក អាស្រ័យលើម៉ូឌុល
- **បានអនុវត្តក្នុង official builds៖** ទេ

អនុគមន៍ជាច្រើនរបស់ Godot ត្រូវបានផ្តល់ជូនជាម៉ូឌុល។
អ្នកអាចមើលបញ្ជីម៉ូឌុលដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

::

    scons --help

បញ្ជីម៉ូឌុលដែលអាចបិទបាននឹងបង្ហាញឡើង រួមជាមួយនឹង
ជម្រើសបង្កើតទាំងអស់។ ប្រសិនបើអ្នកកំពុងធ្វើការលើហ្គេម 2D សាមញ្ញមួយ អ្នកអាចបិទ
ម៉ូឌុលជាច្រើនបាន៖

::

    scons target=template_release module_astcenc_enabled=no module_basis_universal_enabled=no module_bcdec_enabled=no module_bmp_enabled=no module_camera_enabled=no module_csg_enabled=no module_dds_enabled=no module_enet_enabled=no module_etcpak_enabled=no module_fbx_enabled=no module_gltf_enabled=no module_gridmap_enabled=no module_hdr_enabled=no module_interactive_music_enabled=no module_jsonrpc_enabled=no module_ktx_enabled=no module_mbedtls_enabled=no module_meshoptimizer_enabled=no module_mp3_enabled=no module_mobile_vr_enabled=no module_msdfgen_enabled=no module_multiplayer_enabled=no module_noise_enabled=no module_navigation_2d_enabled=no module_navigation_3d_enabled=no module_ogg_enabled=no module_openxr_enabled=no module_raycast_enabled=no module_svg_enabled=no module_tga_enabled=no module_theora_enabled=no module_tilemap_enabled=no module_tinyexr_enabled=no module_upnp_enabled=no module_vhacd_enabled=no module_vorbis_enabled=no module_webrtc_enabled=no module_websocket_enabled=no module_webxr_enabled=no module_zip_enabled=no

ប្រសិនបើវិធីនេះមិនដំណើរការសម្រាប់ករណីប្រើប្រាស់របស់អ្នកទេ អ្នកគួរតែពិនិត្យមើលបញ្ជី
ម៉ូឌុល ហើយមើលថាតើម៉ូឌុលណាខ្លះដែលអ្នកពិតជានៅតែត្រូវការសម្រាប់ហ្គេមរបស់អ្នក (ឧទាហរណ៍ អ្នកប្រហែលជា
ចង់រក្សាទុកម៉ូឌុលពាក់ព័ន្ធនឹងបណ្តាញ, tilemaps សម្រាប់កម្រិត 2D,
``mp3``/``ogg``/``vorbis`` ដើម្បីចាក់តន្ត្រី ឬ ``theora`` ដើម្បីចាក់វីដេអូ)។

ជាជម្រើសផ្សេងទៀត អ្នកអាចផ្គត់ផ្គង់បញ្ជីម៉ូឌុលដែលត្រូវបិទដោយបង្កើត
``custom.py`` នៅឫសនៃកូដប្រភព ដោយមានខ្លឹមសារស្រដៀងនឹង
ខាងក្រោម៖

.. code-block:: python
    :caption: custom.py

    module_astcenc_enabled = "no"
    module_basis_universal_enabled = "no"
    module_bcdec_enabled = "no"
    module_bmp_enabled = "no"
    module_camera_enabled = "no"
    module_csg_enabled = "no"
    module_dds_enabled = "no"
    module_enet_enabled = "no"
    module_etcpak_enabled = "no"
    module_fbx_enabled = "no"
    module_gltf_enabled = "no"
    module_gridmap_enabled = "no"
    module_hdr_enabled = "no"
    module_interactive_music_enabled = "no"
    module_jsonrpc_enabled = "no"
    module_ktx_enabled = "no"
    module_mbedtls_enabled = "no"
    module_meshoptimizer_enabled = "no"
    module_mp3_enabled = "no"
    module_mobile_vr_enabled = "no"
    module_msdfgen_enabled = "no"
    module_multiplayer_enabled = "no"
    module_noise_enabled = "no"
    module_navigation_2d_enabled = "no"
    module_navigation_3d_enabled = "no"
    module_ogg_enabled = "no"
    module_openxr_enabled = "no"
    module_raycast_enabled = "no"
    module_svg_enabled = "no"
    module_tga_enabled = "no"
    module_theora_enabled = "no"
    module_tilemap_enabled = "no"
    module_tinyexr_enabled = "no"
    module_upnp_enabled = "no"
    module_vhacd_enabled = "no"
    module_vorbis_enabled = "no"
    module_webrtc_enabled = "no"
    module_websocket_enabled = "no"
    module_webxr_enabled = "no"
    module_zip_enabled = "no"

.. seealso::

    :ref:`doc_overriding_build_options`.

ការបង្កើនប្រសិទ្ធភាពការចែកចាយគម្រោងរបស់អ្នក
-------------------------------------------

Desktop
~~~~~~~

.. note::

    ផ្នែកនេះពាក់ព័ន្ធតែនៅពេលចែកចាយឯកសារនៅលើប្រព័ន្ធ desktop
    ដែលមិនធ្វើការបង្ហាប់ ឬវេចខ្ចប់ដោយខ្លួនឯងប៉ុណ្ណោះ។ ដូច្នេះ ដំបូន្មាននេះ
    ពាក់ព័ន្ធនៅពេលអ្នកចែកចាយបណ្ណសារ ZIP នៅលើ itch.io ឬ GitHub
    Releases។

    ប្រព័ន្ធដូចជា Steam បានអនុវត្តវិធីសាស្ត្របង្ហាប់ផ្ទាល់ខ្លួនរបស់ពួកគេរួចហើយ ដូច្នេះអ្នក
    មិនចាំបាច់បង្កើតបណ្ណសារ ZIP ដើម្បីចែកចាយឯកសារតាំងពីដំបូងឡើយ។

បន្ថែមពីលើនេះ អ្នកអាចពិនិត្យមើលការបង្កើនប្រសិទ្ធភាពការចែកចាយគម្រោងរបស់អ្នកផ្ទាល់។
ការងារនេះអាចធ្វើទៅបានសូម្បីតែគ្មានការចងក្រង export template ឡើងវិញក៏ដោយ។

`7-Zip <https://7-zip.org/>`__ អាចត្រូវបានប្រើដើម្បីបង្កើតបណ្ណសារ ZIP ដែលមាន
ប្រសិទ្ធភាពជាងធម្មតា ខណៈពេលដែលនៅតែអាចប្រើជាមួយគ្រប់កម្មវិធីពន្លា ZIP ទាំងអស់
(រួមទាំងកម្មវិធីពន្លាដែលមានស្រាប់របស់ Windows ផងដែរ)។ ការកាត់បន្ថយទំហំ ZIP នៅក្នុងគម្រោងធំ
អាចឈានដល់រាប់សិបមេហ្គាបៃ បើធៀបនឹងកម្មវិធីបង្ហាប់ ZIP ធម្មតា
ទោះបីជាការសន្សំជាមធ្យមស្ថិតក្នុងចន្លោះ 1-5 MB ក៏ដោយ។ ការបង្កើតបណ្ណសារ ZIP នេះនឹង
ចំណាយពេលយូរជាងធម្មតា ប៉ុន្តែវានឹងពន្លាបានលឿនដូចបណ្ណសារ ZIP ដទៃទៀតដែរ។

នៅពេលប្រើ 7-Zip GUI ការងារនេះត្រូវបានធ្វើដោយបង្កើតបណ្ណសារ ZIP ជាមួយនឹងរបៀបបង្ហាប់ Ultra។
នៅពេលប្រើបន្ទាត់ពាក្យបញ្ជា ការងារនេះត្រូវបានធ្វើដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

::

    7z a -mx9 my_project.zip folder_containing_executable_and_pck

Web
~~~

ការបើកការបង្ហាប់ gzip ឬ Brotli សម្រាប់ប្រភេទឯកសារទាំងអស់ពីការនាំចេញ web
(ជាពិសេស ``.wasm`` និង ``.pck``) អាចកាត់បន្ថយទំហំទាញយកបាន
យ៉ាងច្រើន ដែលនាំឱ្យពេលវេលាផ្ទុកលឿនជាងមុន ជាពិសេសនៅលើការតភ្ជាប់អ៊ីនធឺណិតយឺត។

ការបង្កើតឯកសារ gzip ឬ Brotli ដែលបានបង្ហាប់ទុកជាមុនជាមួយនឹងកម្រិតបង្ហាប់ខ្ពស់អាច
មានប្រសិទ្ធភាពកាន់តែខ្លាំង ដរាបណា web server ត្រូវបានកំណត់រចនាសម្ព័ន្ធឱ្យបម្រើឯកសារទាំងនោះ
នៅពេលដែលពួកវាមាន។ នៅពេលដែលគាំទ្រ គួរតែផ្តល់អាទិភាពដល់ Brotli ជាង gzip ព្រោះ
វាមានសក្តានុពលខ្ពស់ជាងក្នុងការកាត់បន្ថយទំហំឯកសារ។

សូមមើល :ref:`doc_exporting_for_web_serving_the_files` សម្រាប់ការណែនាំ។
