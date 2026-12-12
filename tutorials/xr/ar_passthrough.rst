.. _doc_openxr_passthrough:

AR / Passthrough
================

Augmented Reality ត្រូវបានគាំទ្រតាមរយៈវិធីសាស្ត្រផ្សេងៗអាស្រ័យលើសមត្ថភាពនៃផ្នែករឹង។

កាសដូចជា Magic Leap និងវ៉ែនតាដូចជា TiltFive បង្ហាញលទ្ធផលដែលបាន render នៅលើ
`អេក្រង់ឆ្លុះ (see-through displays) <https://en.wikipedia.org/wiki/See-through_display>`__ ដែលអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់
មើលឃើញពិភពពិត។

កាសដូចជា Quest, HTC Elite, និង Lynx R1 អនុវត្តរឿងនេះតាមរយៈបច្ចេកទេសមួយដែលហៅថា video passthrough
ដែលកាមេរ៉ាថតពិភពពិត ហើយរូបភាពទាំងនេះត្រូវបានប្រើជាផ្ទៃខាងក្រោយដែលលទ្ធផលដែលបាន render របស់យើង
ត្រូវបានដាក់ពីលើ។

.. note::

    Passthrough ត្រូវបានអនុវត្តខុសគ្នាខ្លាំងនៅទូទាំងវេទិកា។

    នៅក្នុង Godot 4.3 យើងបានអនុវត្តវិធីសាស្ត្ររួបរួមមួយដែលត្រូវបានពន្យល់នៅលើទំព័រជំនួយនេះ
    ដូច្នេះអ្នកមិនចាំបាច់ព្រួយបារម្ភអំពីភាពខុសគ្នាទាំងនេះទេ ការអនុវត្ត :ref:`XRInterface <class_xrinterface>`
    ឥឡូវនេះទទួលខុសត្រូវចំពោះការអនុវត្តវិធីសាស្ត្រត្រឹមត្រូវដែលអាស្រ័យលើវេទិកា [#]_។

    សម្រាប់កាសដូចជា Meta Quest និង HTC Elite អ្នកនឹងត្រូវប្រើ
    `កម្មវិធីជំនួយ OpenXR vendors v3.0.0 <https://github.com/GodotVR/godot_openxr_vendors/releases>`__
    ឬថ្មីជាងនេះ ដើម្បីបើកដំណើរការ video passthrough។

    សម្រាប់ភាពឆបគ្នាថយក្រោយ API ចាស់សម្រាប់ passthrough នៅតែមាន ប៉ុន្តែវាត្រូវបានណែនាំ
    ឱ្យអនុវត្តតាមការណែនាំថ្មីខាងក្រោម។

របៀបលាយបញ្ចូលគ្នានៃបរិយាកាស (Environment blend modes)
--------------------------------------------------------

វិធីដែលយើងកំណត់រចនាសម្ព័ន្ធមុខងារ VR ឬ AR គឺតាមរយៈការកំណត់ environment blend mode។
របៀបនេះកំណត់ពីរបៀបដែលបរិយាកាស (ពិភពពិត) ត្រូវបានលាយបញ្ចូលគ្នាជាមួយពិភពនិម្មិត។

.. list-table:: របៀបលាយបញ្ចូលគ្នា (Blend modes)
  :widths: 35 65
  :header-rows: 1

  * - Blend mode
    - ការពិពណ៌នា
  * - XR_ENV_BLEND_MODE_OPAQUE
    - រូបភាពដែលបាន render គឺស្រអាប់ យើងមិនឃើញពិភពពិតទេ។ យើងកំពុងស្ថិតនៅក្នុងរបៀប VR។
      វានឹងបិទ passthrough ប្រសិនបើ video-passthrough ត្រូវបានប្រើ។
  * - XR_ENV_BLEND_MODE_ADDITIVE
    - រូបភាពដែលបាន render ត្រូវបានបន្ថែមទៅលើពិភពពិត ហើយនឹងមើលទៅថ្លាពាក់កណ្តាល។
      របៀបនេះជាទូទៅត្រូវបានប្រើជាមួយឧបករណ៍ឆ្លុះដែលមិនអាចបិទបាំង
      ពិភពពិតបាន។
      វានឹងបើក passthrough ប្រសិនបើ video-passthrough ត្រូវបានប្រើ។
  * - XR_ENV_BLEND_MODE_ALPHA_BLEND
    - រូបភាពដែលបាន render ត្រូវបានលាយ alpha ជាមួយពិភពពិត។
      នៅលើឧបករណ៍ឆ្លុះដែលគាំទ្ររឿងនេះ alpha នឹងគ្រប់គ្រងភាពថ្លា
      នៃកញ្ចក់អុបទិក។
      នៅលើឧបករណ៍ video-passthrough ការលាយ alpha ត្រូវបានអនុវត្តជាមួយរូបភាពវីដេអូ។
      passthrough ក៏នឹងត្រូវបានបើកដំណើរការផងដែរប្រសិនបើអាចអនុវត្តបាន។

អ្នកអាចកំណត់ environment blend mode សម្រាប់កម្មវិធីរបស់អ្នកតាមរយៈលក្ខណៈសម្បត្តិ ``environment_blend_mode``
នៃ instance :ref:`XRInterface <class_xrinterface>`។

អ្នកអាចសួររក blend modes ដែលគាំទ្រនៅលើផ្នែករឹងដោយប្រើលក្ខណៈសម្បត្តិ
``get_supported_environment_blend_modes`` នៅលើ instance ដដែល។

ការកំណត់រចនាសម្ព័ន្ធផ្ទៃខាងក្រោយរបស់អ្នក
-----------------------------------------

នៅពេលកំណត់ blend mode ទៅជា ``XR_ENV_BLEND_MODE_ALPHA_BLEND`` អ្នកត្រូវតែកំណត់
លក្ខណៈសម្បត្តិ ``transparent_bg`` នៅលើ :ref:`Viewport <class_viewport>` ទៅជា true។
នៅពេលប្រើ blend mode ``XR_ENV_BLEND_MODE_ADDITIVE`` អ្នកគួរតែកំណត់
ពណ៌ផ្ទៃខាងក្រោយរបស់អ្នកទៅជាពណ៌ខ្មៅ។

ដំណោះស្រាយទាំងពីរនេះនឹងបណ្តាលឱ្យការបង្ហាញផ្ទៃខាងក្រោយមិនរួមចំណែកដល់ពន្លឺទេ។
ដូច្នេះវាក៏ត្រូវបានណែនាំផងដែរឱ្យអ្នកកែសម្រួលការកំណត់បរិយាកាសរបស់អ្នកឱ្យបានសមស្រប និងធានាថា
មានពន្លឺជុំវិញ (ambient light) គ្រប់គ្រាន់ដើម្បីបំភ្លឺឈុតរបស់អ្នក។

.. note::

    AR SDKs មួយចំនួនផ្តល់ព័ត៌មានពន្លឺជុំវិញ ឬថែមទាំងផ្តល់ radiance map ពេញលេញ
    ដើម្បីអនុញ្ញាតឱ្យមានការឆ្លុះបញ្ចាំងពិភពពិតនៅក្នុងវត្ថុនិម្មិតរបស់អ្នក។
    មុខងារស្នូលរបស់ Godot XR បច្ចុប្បន្នមិនទាន់មានការគាំទ្រសម្រាប់រឿងនេះទេ ទោះជាយ៉ាងណាក៏ដោយ មុខងារនេះ
    អាចត្រូវបានបង្ហាញតាមរយៈកម្មវិធីជំនួយ។

ជាក់លាក់សម្រាប់ OpenXR
----------------------

នៅក្នុង OpenXR អ្នកអាចកំណត់រចនាសម្ព័ន្ធ blend mode លំនាំដើមដែលអ្នកចង់ប្រើ។
Godot នឹងជ្រើសរើស blend mode នេះនៅពេលចាប់ផ្តើម ប្រសិនបើមាន។
ប្រសិនបើមិនមានទេ Godot នឹងប្រើ blend mode ដំបូងដែលគាំទ្រដែលផ្តល់
ដោយ XR runtime ជាលំនាំដើម។

.. image:: img/openxr_default_blend_mode.webp

សម្រាប់ឧបករណ៍ passthrough OpenXR តម្រូវឱ្យកំណត់រចនាសម្ព័ន្ធការកំណត់បន្ថែម។
ការកំណត់ទាំងនេះអាស្រ័យលើវេទិកា ហើយត្រូវបានផ្តល់ជូនតាមរយៈកម្មវិធីជំនួយ OpenXR vendors។

ឧទាហរណ៍ ទាំងនេះគឺជាការកំណត់ដែលត្រូវការនៅលើ Meta Quest៖

.. image:: img/openxr_export_passthrough.webp

ការកំណត់ ``Passthrough`` កំណត់ថាតើ passthrough ត្រូវបានគាំទ្រ ឬត្រូវបានទាមទារ។

``Boundary Mode`` អនុញ្ញាតឱ្យអ្នកកំណត់ថាតើត្រូវការ guardian ឬអត់
ការបិទវាទាំងស្រុងតម្រូវឱ្យ passthrough ត្រូវបានបើកដំណើរការគ្រប់ពេលវេលា។

ការដាក់បញ្ចូលគ្នា (Putting it together)
----------------------------------------

ដោយដាក់បញ្ចូលចំណុចខាងលើ យើងអាចប្រើកូដខាងក្រោមជាមូលដ្ឋាន៖

.. code-block:: gdscript

    @onready var viewport : Viewport = get_viewport()
    @onready var environment : Environment = $WorldEnvironment.environment

    func switch_to_ar() -> bool:
        var xr_interface: XRInterface = XRServer.primary_interface
        if xr_interface:
            var modes = xr_interface.get_supported_environment_blend_modes()
            if XRInterface.XR_ENV_BLEND_MODE_ALPHA_BLEND in modes:
                xr_interface.environment_blend_mode = XRInterface.XR_ENV_BLEND_MODE_ALPHA_BLEND
                viewport.transparent_bg = true
            elif XRInterface.XR_ENV_BLEND_MODE_ADDITIVE in modes:
                xr_interface.environment_blend_mode = XRInterface.XR_ENV_BLEND_MODE_ADDITIVE
                viewport.transparent_bg = false
        else:
            return false

        environment.background_mode = Environment.BG_COLOR
        environment.background_color = Color(0.0, 0.0, 0.0, 0.0)
        environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
        return true

    func switch_to_vr() -> bool:
        var xr_interface: XRInterface = XRServer.primary_interface
        if xr_interface:
            var modes = xr_interface.get_supported_environment_blend_modes()
            if XRInterface.XR_ENV_BLEND_MODE_OPAQUE in modes:
                xr_interface.environment_blend_mode = XRInterface.XR_ENV_BLEND_MODE_OPAQUE
            else:
                return false

        viewport.transparent_bg = false
        environment.background_mode = Environment.BG_SKY
        environment.ambient_light_source = Environment.AMBIENT_SOURCE_BG
        return true

Shadow to opacity
-----------------

Shadow to opacity គឺជារបៀប render សម្រាប់ spatial shaders របស់ Godot
ដែលត្រូវបានណែនាំនៅក្នុង Godot 3 ជាពិសេសសម្រាប់ AR។
វាជារបៀប render ពិសេសមួយដែលផ្ទៃកាន់តែស្ថិតក្នុងស្រមោល
ផ្ទៃនោះកាន់តែស្រអាប់។ នៅពេលផ្ទៃត្រូវបានបំភ្លឺពេញលេញ
ផ្ទៃនោះនឹងថ្លាទាំងស្រុង ដូច្នេះវាបង្ហាញពិភពពិត។

ទោះជាយ៉ាងណាក៏ដោយ ផ្ទៃត្រូវបាន render ក្នុងអំឡុងពេលស្ថានភាពស្រអាប់យ៉ាងមានប្រសិទ្ធភាព។
វាមានផលវិបាកពីរ៖

* ដោយសារទាំង depth buffer និង color buffer ត្រូវបានសរសេរទៅ យើងបិទបាំង (occlude)
  geometry ណាមួយនៅពីក្រោយផ្ទៃរបស់យើង ទោះបីជានៅពេលដែលវាថ្លាទាំងស្រុងក៏ដោយ។
* ដោយសារយើងកំពុងធ្វើឱ្យផ្ទៃស្រអាប់ប្រសិនបើស្ថិតក្នុងស្រមោល យើងអាចឱ្យវត្ថុនិម្មិត
  បញ្ចេញស្រមោលនៅលើវត្ថុក្នុងពិភពពិត [#]_។

.. figure:: img/xr_passthrough_example.webp
    :alt: រូបភាពបង្ហាញពីការប្រើប្រាស់ shadow to opacity ដើម្បីបង្ហាញតុរបស់អ្នកប្រើប្រាស់។

    រូបភាពបង្ហាញពីការប្រើប្រាស់ shadow to opacity ដើម្បីបង្ហាញតុរបស់អ្នកប្រើប្រាស់។

វាបានបើកករណីប្រើប្រាស់ខាងក្រោម៖

* អ្នកអាច render box mesh ជុំវិញតុក្នុងពិភពពិត វាធានាថា
  តុនៅតែអាចមើលឃើញ ទោះបីជាវត្ថុនិម្មិតត្រូវបានដាក់នៅពីក្រោមវាក៏ដោយ។
  វត្ថុនិម្មិតនឹងត្រូវបានបិទបាំងយ៉ាងត្រឹមត្រូវ។
  ការដាក់វត្ថុនិម្មិតនៅលើតុក្នុងពិភពពិត នឹងបណ្តាលឱ្យ
  មានស្រមោលត្រូវបានបញ្ចេញនៅលើតុ។
* អ្នកអាចប្រើ shader ជាមួយរបៀប render នេះនៅពេល render hand mesh
  ដោយប្រើមុខងារតាមដានដៃ ហើយធានាថាដៃរបស់អ្នក
  បិទបាំងវត្ថុនិម្មិតបានត្រឹមត្រូវ។

កូដ shader ខាងក្រោមគឺជាមូលដ្ឋានដ៏ល្អសម្រាប់មុខងារនេះ៖

.. code-block:: glsl

    shader_type spatial;
    render_mode blend_mix, depth_draw_opaque, cull_back, shadow_to_opacity;

    void fragment() {
        ALBEDO = vec3(0.0, 0.0, 0.0);
    }

.. [#] ការរឹតត្បិតអាចអនុវត្តអាស្រ័យលើការអនុវត្តចំណុចប្រទាក់ XR។
.. [#] មុខងារនេះនៅតែកំពុងត្រូវបានកែលម្អឱ្យល្អឥតខ្ចោះ។
