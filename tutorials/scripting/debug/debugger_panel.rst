.. _doc_debugger_panel:

ផ្ទាំង Debugger (Debugger panel)
================================

ឧបករណ៍បំបាត់កំហុសជាច្រើនរបស់ Godot រួមទាំង debugger ផងដែរ អាចរកបាននៅក្នុង
ផ្ទាំង debugger នៅផ្នែកខាងក្រោមនៃអេក្រង់។ ចុចលើ **Debugger** ដើម្បីបើកវា។

.. image:: img/overview_debugger.webp

ផ្ទាំង debugger ត្រូវបានបែងចែកជាផ្ទាំងរង (tabs) ជាច្រើន ដែលផ្ទាំងនីមួយៗផ្តោតលើកិច្ចការជាក់លាក់មួយ។

Stack Trace
-----------

ផ្ទាំង Stack Trace បើកដោយស្វ័យប្រវត្តិនៅពេល GDScript compiler ឈានដល់
breakpoint នៅក្នុងកូដរបស់អ្នក។

វាផ្តល់ឱ្យអ្នកនូវ `stack trace <https://en.wikipedia.org/wiki/Stack_trace>`__
ព័ត៌មានអំពីស្ថានភាពរបស់ object និងប៊ូតុងដើម្បីគ្រប់គ្រងដំណើរការកម្មវិធី។
នៅពេល debugger ឈប់នៅត្រង់ breakpoint ព្រួញត្រីកោណពណ៌បៃតងមួយនឹងបង្ហាញខ្លួន
នៅក្នុង gutter របស់ script editor។ ព្រួញនេះបង្ហាញពីបន្ទាត់កូដដែល
debugger បានឈប់។

.. tip::

    អ្នកអាចបង្កើត breakpoint ដោយចុចលើ gutter នៅខាងឆ្វេងនៃ script editor
    (នៅខាងឆ្វេងលេខបន្ទាត់)។ នៅពេលដាក់ទស្សន៍ទ្រនិចលើ gutter នេះ អ្នកនឹងឃើញ
    ចំណុចក្រហមថ្លាមួយលេចឡើង ដែលប្រែទៅជាចំណុចក្រហមស្រអាប់បន្ទាប់ពី breakpoint
    ត្រូវបានដាក់ដោយការចុច។ ចុចលើចំណុចក្រហមម្តងទៀតដើម្បីដក breakpoint ចេញ។
    Breakpoints ដែលបង្កើតតាមវិធីនេះនៅតែរក្សាទុកទោះបីបិទបើក editor ឡើងវិញក៏ដោយ
    ទោះបីជា script មិនត្រូវបានរក្សាទុកនៅពេលចេញពី editor ក៏ដោយ។

    អ្នកក៏អាចប្រើពាក្យគន្លឹះ ``breakpoint`` នៅក្នុង GDScript ដើម្បីបង្កើត
    breakpoint ដែលត្រូវបានរក្សាទុកនៅក្នុង script ខ្លួនឯងផងដែរ។ មិនដូច breakpoints ដែលបង្កើតដោយ
    ចុចលើ gutter ទេ breakpoint ដែលផ្អែកលើពាក្យគន្លឹះនេះនៅតែរក្សាទុកឆ្លងកាត់ម៉ាស៊ីនផ្សេងៗគ្នា
    នៅពេលប្រើ version control។

អ្នកអាចប្រើប៊ូតុងនៅជ្រុងខាងស្តាំផ្នែកខាងលើដើម្បី៖

- រំលង breakpoints ទាំងអស់ (Skip all breakpoints)។ តាមវិធីនោះ អ្នកអាចរក្សាទុក breakpoints សម្រាប់វគ្គ
  បំបាត់កំហុសនាពេលអនាគត។
- ចម្លងសារកំហុសបច្ចុប្បន្ន។
- **Step Into** កូដ។ ប៊ូតុងនេះនាំអ្នកទៅបន្ទាត់កូដបន្ទាប់
  ហើយប្រសិនបើវាជាមុខងារ (function) វានឹងដើរម្តងមួយបន្ទាត់តាមមុខងារនោះ។
- **Step Over** កូដ។ ប៊ូតុងនេះទៅបន្ទាត់កូដបន្ទាប់
  ប៉ុន្តែវាមិនដើរម្តងមួយបន្ទាត់ចូលទៅក្នុងមុខងារទេ។
- **Break**។ ប៊ូតុងនេះផ្អាកដំណើរការហ្គេមជាបណ្តោះអាសន្ន។
- **Continue**។ ប៊ូតុងនេះបន្តដំណើរការហ្គេមឡើងវិញបន្ទាប់ពី breakpoint ឬការផ្អាក។

.. note::

    ការប្រើប្រាស់ debugger និង breakpoints នៅលើ :ref:`tool scripts <doc_running_code_in_the_editor>`
    បច្ចុប្បន្នមិនទាន់ត្រូវបានគាំទ្រនៅឡើយទេ។ Breakpoints ដែលដាក់នៅក្នុង script editor ឬប្រើ
    ពាក្យគន្លឹះ ``breakpoint`` ត្រូវបានព្រងើយកន្តើយ។ អ្នកអាចប្រើពាក្យបញ្ជា print ដើម្បី
    បង្ហាញខ្លឹមសារនៃអថេរជំនួសវិញ។

Errors
------

នេះគឺជាកន្លែងដែលសារកំហុស (error) និងសារព្រមាន (warning) ត្រូវបានបោះពុម្ពខណៈពេលកំពុងដំណើរការហ្គេម។

អ្នកអាចបិទការព្រមានជាក់លាក់នៅក្នុង **Project Settings > Debug > GDScript**។

Evaluator
---------

ផ្ទាំងនេះមានផ្ទុក expression evaluator ដែលត្រូវបានគេស្គាល់ផងដែរថាជា :abbr:`REPL (Read-Eval-Print Loop)`។
នេះគឺជាឧបករណ៍បំពេញបន្ថែមដ៏មានឥទ្ធិពលជាងមុនទៅនឹង Stack Variables tree ដែលមាននៅក្នុងផ្ទាំង Stack Trace។

នៅពេលគម្រោងត្រូវបានផ្អាកនៅក្នុង debugger (ដោយសារ breakpoint ឬកំហុស script)
អ្នកអាចបញ្ចូល expression នៅក្នុងប្រអប់អត្ថបទនៅផ្នែកខាងលើ។ ប្រសិនបើគម្រោង
កំពុងដំណើរការ ប្រអប់ expression នឹងមិនអាចកែសម្រួលបានទេ ដូច្នេះអ្នកត្រូវកំណត់
breakpoint ជាមុនសិន។ Expressions អាចត្រូវបានរក្សាទុកឆ្លងកាត់ការដំណើរការដោយដោះធីក **Clear on Run**
ទោះបីជាពួកវានឹងបាត់បង់នៅពេលបិទ editor ក៏ដោយ។

Expressions ត្រូវបានវាយតម្លៃដោយប្រើ :ref:`ភាសា expression របស់ Godot
<doc_evaluating_expressions>` ដែលអនុញ្ញាតឱ្យអ្នកធ្វើប្រមាណវិធីនព្វន្ត និងហៅ
មុខងារមួយចំនួននៅក្នុង expression។ Expressions អាចយោងទៅកាន់ member variables
ឬ local variables នៅក្នុង scope ដូចគ្នានឹងបន្ទាត់ដែល breakpoint ស្ថិតនៅ។ អ្នក
ក៏អាចបញ្ចូលតម្លៃថេរ (constant values) ដែលធ្វើឱ្យវាអាចប្រើជាម៉ាស៊ីនគិតលេខដែលមានស្រាប់ផងដែរ។

ពិចារណា script ខាងក្រោម៖

::

    var counter = 0

    func _process(delta):
        counter += 1
        if counter == 5:
            var text = "Some text"
            breakpoint
        elif counter >= 6:
            var other_text = "Some other text"
            breakpoint

ប្រសិនបើ debugger ឈប់នៅបន្ទាត់ **ទីមួយ** ដែលមាន ``breakpoint`` expressions ខាងក្រោម
ត្រឡប់តម្លៃមិនមែន null (non-null)៖

- **Constant expression:** ``2 * PI + 5``
- **Member variable:** ``counter``, ``counter ** 2``, ``sqrt(counter)``
- **Local variable ឬ function parameter:** ``delta``, ``text``, ``text.to_upper()``

ប្រសិនបើ debugger ឈប់នៅបន្ទាត់ **ទីពីរ** ដែលមាន ``breakpoint`` expressions ខាងក្រោម
ត្រឡប់តម្លៃមិនមែន null (non-null)៖

- **Constant expression:** ``2 * PI + 5``
- **Member variable:** ``counter``, ``counter ** 2``, ``sqrt(counter)``
- **Local variable ឬ function parameter:** ``delta``, ``other_text``, ``other_text.to_upper()``

Profiler
--------

Profiler ត្រូវបានប្រើដើម្បីមើលថាកូដអ្វីខ្លះកំពុងដំណើរការខណៈពេលដែលគម្រោងរបស់អ្នកកំពុងប្រើប្រាស់
និងថាតើវាប៉ះពាល់ដល់ដំណើរការ (performance) យ៉ាងដូចម្តេច។

.. seealso::

    ការពន្យល់លម្អិតអំពីរបៀបប្រើប្រាស់ profiler អាចរកបាននៅក្នុង
    ទំព័រ :ref:`doc_the_profiler` ដោយឡែក។

.. _doc_debugger_panel_visual_profiler:

Visual Profiler
---------------

Visual Profiler អាចត្រូវបានប្រើដើម្បីតាមដានថាតើអ្វីដែលចំណាយពេលច្រើនបំផុតនៅពេល
render frame មួយនៅលើ CPU និង GPU រៀងគ្នា។ នេះអនុញ្ញាតឱ្យតាមដានប្រភព
នៃភាពរាំងស្ទះ (bottlenecks) CPU និង GPU ដែលអាចកើតមានដែលបង្កឡើងដោយការ rendering។

.. warning::

    Visual Profiler វាស់តែពេលវេលា CPU ដែលចំណាយសម្រាប់កិច្ចការ rendering ប៉ុណ្ណោះ ដូចជា
    ការធ្វើ draw calls។ Visual Profiler **មិន** រាប់បញ្ចូលពេលវេលា CPU
    ដែលចំណាយសម្រាប់កិច្ចការផ្សេងទៀតដូចជា scripting និង physics ឡើយ។ សូមប្រើផ្ទាំង
    Profiler ស្តង់ដារដើម្បីតាមដានកិច្ចការ CPU ដែលមិនទាក់ទងនឹង rendering។

ដើម្បីប្រើ visual profiler សូមដំណើរការគម្រោង ប្តូរទៅផ្ទាំង **Visual Profiler**
នៅក្នុងផ្ទាំង Debugger ខាងក្រោម បន្ទាប់មកចុច **Start**៖

.. figure:: img/debugger_visual_profiler_results.webp
   :alt: ផ្ទាំង Visual Profiler បន្ទាប់ពីចុច Start រង់ចាំពីរបីវិនាទី រួចចុច Stop

   ផ្ទាំង Visual Profiler បន្ទាប់ពីចុច **Start** រង់ចាំពីរបីវិនាទី រួចចុច **Stop**

.. tip::

    អ្នកក៏អាចធីក **Autostart** ផងដែរ ដែលនឹងធ្វើឱ្យ visual profiler ចាប់ផ្តើមដោយស្វ័យប្រវត្តិ
    នៅពេលគម្រោងត្រូវបានដំណើរការនៅពេលបន្ទាប់។ សូមចំណាំថាស្ថានភាពនៃប្រអប់ធីក **Autostart**
    មិនត្រូវបានរក្សាទុកឆ្លងកាត់វគ្គ editor ទេ។

អ្នកនឹងឃើញប្រភេទ និងលទ្ធផលលេចឡើងខណៈពេលដែល profiler កំពុងដំណើរការ។ បន្ទាត់ក្រាហ្វ
ក៏លេចឡើងផងដែរ ដោយផ្នែកខាងឆ្វេងគឺជា CPU framegraph និងផ្នែកខាងស្តាំ
គឺជា GPU framegraph។

ចុច **Stop** ដើម្បីបញ្ចប់ការ profile ដែលនឹងរក្សាលទ្ធផលឱ្យនៅមើលឃើញប៉ុន្តែ
បង្កកនៅនឹងកន្លែង។ លទ្ធផលនៅតែមើលឃើញបន្ទាប់ពីបញ្ឈប់គម្រោងដែលកំពុងដំណើរការ ប៉ុន្តែ
មិនមែនបន្ទាប់ពីចេញពី editor នោះទេ។

ចុចលើប្រភេទលទ្ធផលនៅខាងឆ្វេងដើម្បីបន្លិច (highlight) ពួកវានៅក្នុងក្រាហ្វ CPU និង GPU
នៅខាងស្តាំ។ អ្នកក៏អាចចុចលើក្រាហ្វដើម្បីផ្លាស់ទីទស្សន៍ទ្រនិចទៅកាន់
លេខ frame ជាក់លាក់មួយ ហើយបន្លិចប្រភេទទិន្នន័យដែលបានជ្រើសរើសនៅក្នុងប្រភេទលទ្ធផល
នៅខាងឆ្វេង។

អ្នកអាចប្តូរការបង្ហាញលទ្ធផលរវាងតម្លៃពេលវេលា (គិតជាមិល្លីវិនាទីក្នុងមួយ
frame) ឬភាគរយនៃ target frametime។ ការកំណត់ editor
:ref:`debugger/profiler_target_fps <class_EditorSettings_property_debugger/profiler_target_fps>`
គ្រប់គ្រងតម្លៃ target frametime ទៅតាម FPS ដែលបានបញ្ជាក់។

ប្រសិនបើមានការកើនឡើងភ្លាមៗនៃ framerate (framerate spikes) កើតឡើងអំឡុងពេល profiling នេះអាចបណ្តាលឱ្យក្រាហ្វត្រូវបាន
កំណត់មាត្រដ្ឋានមិនល្អ។ បិទ **Fit to Frame** ដើម្បីឱ្យក្រាហ្វពង្រីកទៅលើផ្នែក 60 FPS+។

.. note::

    ចងចាំថាលទ្ធផល Visual Profiler អាចប្រែប្រួល **យ៉ាងខ្លាំង** អាស្រ័យលើ
    កម្រិតភាពច្បាស់ viewport (viewport resolution) ដែលត្រូវបានកំណត់ដោយទំហំបង្អួច ប្រសិនបើប្រើ
    :ref:`stretch modes <doc_multiple_resolutions>` ជា ``disabled`` ឬ ``canvas_items``។

    នៅពេលប្រៀបធៀបលទ្ធផលឆ្លងកាត់ការដំណើរការផ្សេងៗគ្នា ត្រូវប្រាកដថាប្រើទំហំ viewport ដូចគ្នា
    សម្រាប់ការដំណើរការទាំងអស់។

Visual Profiler ត្រូវបានគាំទ្រនៅពេលប្រើវិធីសាស្ត្រ rendering ណាមួយ (Forward+, Mobile
ឬ Compatibility) ប៉ុន្តែប្រភេទដែលបានរាយការណ៍នឹងប្រែប្រួលអាស្រ័យលើ
វិធីសាស្ត្រ rendering បច្ចុប្បន្ន ក៏ដូចជាមុខងារក្រាហ្វិកដែលបានបើក។ ឧទាហរណ៍
នៅពេលប្រើ Forward+ scene 2D សាមញ្ញមួយដែលមានពន្លឺបញ្ចេញស្រមោល នឹងនាំឱ្យមាន
ប្រភេទខាងក្រោមលេចឡើង៖

.. figure:: img/debugger_visual_profiler_2d_example.webp
   :alt: លទ្ធផលគំរូពី scene 2D នៅក្នុង Visual Profiler

   លទ្ធផលគំរូពី scene 2D នៅក្នុង Visual Profiler

ដើម្បីផ្តល់ឧទាហរណ៍មួយទៀតជាមួយ Forward+ scene 3D ដែលមានពន្លឺបញ្ចេញស្រមោល និង
បែបផែនផ្សេងៗត្រូវបានបើក នឹងនាំឱ្យមានប្រភេទខាងក្រោមត្រូវបានបើក៖

.. figure:: img/debugger_visual_profiler_3d_example.webp
   :alt: លទ្ធផលគំរូពី scene 3D នៅក្នុង Visual Profiler

   លទ្ធផលគំរូពី scene 3D នៅក្នុង Visual Profiler

សូមកត់សម្គាល់ថានៅក្នុងឧទាហរណ៍ 3D ប្រភេទជាច្រើនមាន **(Parallel)**
ភ្ជាប់នៅខាងចុងឈ្មោះរបស់ពួកវា។ នេះបង្ហាញថាកិច្ចការច្រើនកំពុងត្រូវបានអនុវត្ត
ក្នុងពេលដំណាលគ្នានៅលើ GPU។ ជាទូទៅ នេះមានន័យថាការបិទតែមុខងារមួយក្នុងចំណោមមុខងារ
ដែលពាក់ព័ន្ធ នឹងមិនធ្វើឱ្យប្រសើរឡើងនូវដំណើរការច្រើនដូចការរំពឹងទុកនោះទេ ព្រោះកិច្ចការផ្សេងទៀត
នៅតែត្រូវអនុវត្តជាបន្តបន្ទាប់។

.. note::

    Visual Profiler មិនត្រូវបានគាំទ្រនៅពេលប្រើ Compatibility renderer
    នៅលើ macOS ឡើយ ដោយសារដែនកំណត់នៃវេទិកា។

Network Profiler
----------------

Network Profiler មានផ្ទុកបញ្ជីនៃ nodes ទាំងអស់ដែលទំនាក់ទំនងតាមរយៈ
multiplayer API ហើយសម្រាប់ node នីមួយៗ មានឧបករណ៍រាប់ចំនួនអន្តរកម្មបណ្តាញចូល និងចេញ។
វាក៏មានឧបករណ៍វាស់ bandwidth ដែលបង្ហាញពីការប្រើប្រាស់ bandwidth សរុបនៅពេលណាមួយផងដែរ។

.. note::

    ឧបករណ៍វាស់ bandwidth **មិន** គិតគូរពីប្រព័ន្ធបង្ហាប់ (compression system) ផ្ទាល់ខ្លួនរបស់
    :ref:`doc_high_level_multiplayer` API ឡើយ។ នេះមានន័យថាការផ្លាស់ប្តូរ
    ក្បួនដោះស្រាយបង្ហាប់ដែលបានប្រើ នឹងមិនផ្លាស់ប្តូររង្វាស់ដែលរាយការណ៍ដោយ
    ឧបករណ៍វាស់ bandwidth នោះទេ។

Monitors
--------

Monitors គឺជាក្រាហ្វនៃទិដ្ឋភាពជាច្រើននៃហ្គេមខណៈពេលវាកំពុងដំណើរការ ដូចជា
FPS, ការប្រើប្រាស់អង្គចងចាំ, ចំនួន nodes នៅក្នុង scene និងច្រើនទៀត។ Monitors ទាំងអស់
តាមដានស្ថិតិដោយស្វ័យប្រវត្តិ ដូច្នេះទោះបីជា monitor មួយមិនត្រូវបានបើកខណៈពេលហ្គេម
កំពុងដំណើរការក៏ដោយ អ្នកអាចបើកវានៅពេលក្រោយ ហើយមើលពីរបៀបដែលតម្លៃបានផ្លាស់ប្តូរ។

.. seealso::

    បន្ថែមពីលើកម្មវិធីតាមដានដំណើរការលំនាំដើម អ្នកក៏អាចបង្កើត
    :ref:`កម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន <doc_custom_performance_monitors>`
    ដើម្បីតាមដានតម្លៃណាមួយនៅក្នុងគម្រោងរបស់អ្នក។

Video RAM
---------

ផ្ទាំង **Video RAM** បង្ហាញពីការប្រើប្រាស់ video RAM របស់ហ្គេមខណៈពេលវាកំពុងដំណើរការ។
វាផ្តល់នូវបញ្ជីនៃរាល់ resource ដែលកំពុងប្រើ video RAM តាម resource path, ប្រភេទ
នៃ resource នោះ, ទម្រង់ដែលវាស្ថិតនៅ និងចំនួន Video RAM ដែល resource នោះកំពុង
ប្រើប្រាស់។ ក៏មានចំនួនការប្រើប្រាស់ video RAM សរុបនៅជ្រុងខាងស្តាំផ្នែកខាងលើនៃផ្ទាំងផងដែរ។

.. image:: img/video_ram.png

Misc
----

ផ្ទាំង **Misc** មានឧបករណ៍ដើម្បីកំណត់អត្តសញ្ញាណ control nodes ដែលអ្នកកំពុងចុច
នៅពេល runtime៖

- **Clicked Control** ប្រាប់អ្នកពីទីតាំងដែល node ដែលបានចុចស្ថិតនៅក្នុង scene tree។
- **Clicked Control Type** ប្រាប់អ្នកពីប្រភេទនៃ node ដែលអ្នកបានចុច។
