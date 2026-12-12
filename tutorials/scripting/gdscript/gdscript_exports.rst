.. _doc_gdscript_exports:

លក្ខណៈសម្បត្តិដែលបាននាំចេញក្នុង GDScript (Exported properties)
================================================================

នៅក្នុង Godot សមាជិកថ្នាក់ (class members) អាចត្រូវបាននាំចេញ (exported)។ នេះមានន័យថាតម្លៃរបស់ពួកវាត្រូវបានរក្សាទុកជាមួយ
ធនធាន (ដូចជា :ref:`ឈុត <class_PackedScene>`) ដែលពួកវាត្រូវបានភ្ជាប់ជាមួយ
ហើយត្រូវបានបញ្ជូននៅពេលប្រើ :ref:`RPCs <doc_high_level_multiplayer_rpcs>`។
ពួកវាក៏នឹងមានសម្រាប់ការកែសម្រួលនៅក្នុងកម្មវិធីកែសម្រួលលក្ខណៈសម្បត្តិ (property editor) ផងដែរ។ ការនាំចេញត្រូវបានធ្វើដោយប្រើ
ចំណារពន្យល់ ``@export``។

::

    @export var number: int = 5

នៅក្នុងឧទាហរណ៍នោះ តម្លៃ ``5`` នឹងត្រូវបានរក្សាទុក ហើយអាចមើលឃើញនៅក្នុងកម្មវិធីកែសម្រួលលក្ខណៈសម្បត្តិ។

អថេរដែលបាននាំចេញត្រូវតែចាប់ផ្តើមតម្លៃដោយកន្សោមថេរ (constant expression) ឬមានអ្នកបញ្ជាក់ប្រភេទ
នៅក្នុងអថេរ។ ចំណារពន្យល់នាំចេញមួយចំនួនមានប្រភេទជាក់លាក់ ហើយមិនចាំបាច់ឱ្យអថេរមានប្រភេទឡើយ (សូមមើលផ្នែក
*ឧទាហរណ៍* ខាងក្រោម)។

អត្ថប្រយោជន៍មូលដ្ឋានមួយនៃការនាំចេញអថេរសមាជិកគឺដើម្បីឱ្យពួកវា
អាចមើលឃើញ និងកែសម្រួលបាននៅក្នុងកម្មវិធីកែសម្រួល។ តាមវិធីនេះ វិចិត្រករ និងអ្នករចនាហ្គេម
អាចកែប្រែតម្លៃដែលជះឥទ្ធិពលដល់របៀបដែលកម្មវិធីដំណើរការនៅពេលក្រោយ។ សម្រាប់ការនេះ
វាក្យសម្ព័ន្ធនាំចេញពិសេសត្រូវបានផ្តល់ជូន។ លើសពីនេះ :ref:`ចំណារពន្យល់ឯកសារ <doc_gdscript_documentation_comments>` អាចត្រូវបាន
ប្រើសម្រាប់ការពិពណ៌នាព័ត៌មានជំនួយ (tooltip) ដែលអាចមើលឃើញនៅពេលដាក់ទស្សន៍ទ្រនិចពីលើ។

.. note::

    ការនាំចេញលក្ខណៈសម្បត្តិក៏អាចធ្វើទៅបាននៅក្នុងភាសាផ្សេងទៀតដូចជា C# ផងដែរ។
    វាក្យសម្ព័ន្ធប្រែប្រួលអាស្រ័យលើភាសា។ សូមមើល :ref:`doc_c_sharp_exports`
    សម្រាប់ព័ត៌មានអំពីការនាំចេញក្នុង C#។

ការប្រើប្រាស់មូលដ្ឋាន
---------------------

ប្រសិនបើតម្លៃដែលបាននាំចេញផ្តល់តម្លៃថេរ ឬកន្សោមថេរ
ប្រភេទនឹងត្រូវបានសន្និដ្ឋាន និងប្រើប្រាស់នៅក្នុងកម្មវិធីកែសម្រួល។

::

    @export var number = 5

ប្រសិនបើគ្មានតម្លៃលំនាំដើមទេ អ្នកអាចបន្ថែមប្រភេទទៅអថេរ។

::

    @export var number: int

ធនធាន (Resources) និងណូដ (Nodes) អាចត្រូវបាននាំចេញ។

::

    @export var resource: Resource
    @export var node: Node

ទោះបីជាស្គ្រីបមិនត្រូវបានដំណើរការនៅក្នុងកម្មវិធីកែសម្រួលក៏ដោយ លក្ខណៈសម្បត្តិដែលបាននាំចេញ
នៅតែអាចកែសម្រួលបាន។ ទោះជាយ៉ាងណាក៏ដោយ getters និង setters នឹងត្រូវបានប្រើតែប៉ុណ្ណោះ
ប្រសិនបើស្គ្រីបស្ថិតនៅក្នុង :ref:`doc_gdscript_tool_mode`។

ការដាក់ក្រុមការនាំចេញ
---------------------

វាអាចទៅរួចក្នុងការដាក់ក្រុមលក្ខណៈសម្បត្តិដែលបាននាំចេញរបស់អ្នកនៅក្នុង Inspector
ជាមួយចំណារពន្យល់ :ref:`@export_group <class_@GDScript_annotation_@export_group>`។
រាល់លក្ខណៈសម្បត្តិដែលបាននាំចេញបន្ទាប់ពីចំណារពន្យល់នេះនឹងត្រូវបានបន្ថែមទៅក្នុង
ក្រុម។ ចាប់ផ្តើមក្រុមថ្មី ឬប្រើ ``@export_group("")`` ដើម្បីចេញពីក្រុម។

::

    @export_group("My Properties")
    @export var number = 3

អាគុយម៉ង់ទីពីរនៃចំណារពន្យល់អាចត្រូវបានប្រើដើម្បីដាក់ក្រុមតែលក្ខណៈសម្បត្តិ
ដែលមានបុព្វបទ (prefix) ដែលបានបញ្ជាក់ប៉ុណ្ណោះ។

ក្រុមមិនអាចដាក់ត្រួតគ្នាបានទេ សូមប្រើ :ref:`@export_subgroup <class_@GDScript_annotation_@export_subgroup>`
ដើម្បីបង្កើតក្រុមរងនៅក្នុងក្រុមមួយ។

::

    @export_subgroup("Extra Properties")
    @export var string = ""
    @export var flag = false

ទាំងក្រុម និងក្រុមរងអាចបញ្ជាក់បុព្វបទលក្ខណៈសម្បត្តិជាជម្រើស ដែលនឹងលាក់វាចេញពីឈ្មោះលក្ខណៈសម្បត្តិ។ នេះមានប្រយោជន៍ដើម្បីបង្រួមឈ្មោះលក្ខណៈសម្បត្តិដែលវែង៖

::

    @export_group("Group", "group_")
    # Will appear as "Example Number" in the inspector instead of "Group Example Number".
    @export var group_example_number = 3

    @export_subgroup("Subgroup", "group_subgroup_")
    # Will appear as "Example String" in the inspector instead of "Group Subgroup Example String".
    @export var group_subgroup_example_string = ""

អ្នកក៏អាចផ្លាស់ប្តូរឈ្មោះនៃប្រភេទចម្បង (main category) របស់អ្នក ឬបង្កើតប្រភេទបន្ថែម
នៅក្នុងបញ្ជីលក្ខណៈសម្បត្តិជាមួយចំណារពន្យល់ :ref:`@export_category <class_@GDScript_annotation_@export_category>`។

::

    @export_category("Main Category")
    @export var number = 3
    @export var string = ""

    @export_category("Extra Category")
    @export var flag = false

ប្រសិនបើអ្នកមានលក្ខណៈសម្បត្តិប៊ូលីនដែលបិទ/បើកឥរិយាបថមួយ អ្នកអាចផ្លាស់ទីប្រអប់ធីករបស់វា
ពីបញ្ជីលក្ខណៈសម្បត្តិទៅកាន់ចំណងជើងក្រុមដូចខាងក្រោម៖

::

    @export_group("Group", "group_")
    @export_custom(PROPERTY_HINT_GROUP_ENABLE, "") var group_enabled = false
    @export var group_example_string = ""

នៅពេលក្រុមត្រូវបានបើក លក្ខណៈសម្បត្តិរបស់វានឹងត្រូវបានបង្ហាញ៖

.. figure:: img/gdscript_exports_group_enable.webp
   :alt: ក្រុមត្រូវបានបើក (មានប្រអប់ធីកនៅក្នុងចំណងជើងក្រុម)។

   ក្រុមត្រូវបានបើក (មានប្រអប់ធីកនៅក្នុងចំណងជើងក្រុម)។

លក្ខណៈសម្បត្តិត្រូវបានលាក់ដោយស្វ័យប្រវត្តិនៅពេលក្រុមត្រូវបានបិទ។ តម្លៃរបស់ពួកវា
នៅតែត្រូវបានរក្សាទុក ហើយអាចត្រូវបានកែប្រែពីកូដ ប៉ុន្តែពួកវានឹងមិនអាចមើលឃើញនៅក្នុង
inspector រហូតដល់ក្រុមត្រូវបានបើកម្តងទៀត។

.. note::

    បញ្ជីនៃលក្ខណៈសម្បត្តិត្រូវបានរៀបចំដោយផ្អែកលើការទទួលមរតកថ្នាក់ ហើយ
    ប្រភេទថ្មីបំបែកការរំពឹងទុកនោះ។ សូមប្រើពួកវាដោយប្រុងប្រយ័ត្ន ជាពិសេស
    នៅពេលបង្កើតគម្រោងសម្រាប់ការប្រើប្រាស់ជាសាធារណៈ។

    ម៉ាស៊ីនអនុវត្តទម្លាប់ជាច្រើនចំពោះឈ្មោះលក្ខណៈសម្បត្តិផ្ទាល់ខ្លួនរបស់វា។
    ខណៈពេលដែលមិនតម្រូវឱ្យមានយ៉ាងតឹងរ៉ឹង សូមពិចារណាអនុវត្តតាមរចនាប័ទ្មនេះដើម្បីភាពស៊ីសង្វាក់គ្នា៖

    - លក្ខណៈសម្បត្តិដែលជាផ្នែកនៃក្រុមទាំងអស់ចាប់ផ្តើមដោយបុព្វបទដូចគ្នា (``group_*``)។
    - លក្ខណៈសម្បត្តិដែលជាផ្នែកនៃក្រុមរងទាំងអស់ចាប់ផ្តើមដោយបុព្វបទដូចគ្នា
      ដែលជាផ្នែកបន្ថែមនៃបុព្វបទក្រុមមេ (``group_subgroup_*``)។
    - លក្ខណៈសម្បត្តិដែលបិទ/បើកក្រុមគឺជាប៊ូលីនដែលឈ្មោះបញ្ចប់ដោយ ``_enabled``។

    ឧទាហរណ៍ :ref:`class_BaseMaterial3D` មានលក្ខណៈសម្បត្តិ ``refraction_enabled``,
    ``refraction_scale`` និង ``refraction_texture`` ដែលទាំងអស់ជាផ្នែកនៃ
    ក្រុម ``Refraction`` (ដោយប្រើ ``refraction_`` ជាបុព្វបទ)។ លក្ខណៈសម្បត្តិប៊ូលីន
    ``refraction_enabled`` ប្រើប្រាស់ព័ត៌មានជំនួយ ``PROPERTY_HINT_GROUP_ENABLE``
    ដើម្បីផ្លាស់ទីប្រអប់ធីករបស់វាទៅកាន់ចំណងជើងក្រុម។

ខ្សែអក្សរជាផ្លូវ (Strings as paths)
------------------------------------

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារ។ សូមមើល :ref:`@export_file <class_@GDScript_annotation_@export_file>`។

::

    @export_file var f

ខ្សែអក្សរជាផ្លូវទៅកាន់ថត (directory)។ សូមមើល :ref:`@export_dir <class_@GDScript_annotation_@export_dir>`។

::

    @export_dir var f

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារ ដែលមានតម្រងផ្ទាល់ខ្លួនផ្តល់ជូនជាព័ត៌មានជំនួយ។ សូមមើលម្តងទៀត :ref:`@export_file <class_@GDScript_annotation_@export_file>`។

::

    @export_file("*.txt") var f

ការប្រើប្រាស់ផ្លូវនៅក្នុងប្រព័ន្ធឯកសារសកល (global filesystem) ក៏អាចធ្វើទៅបានដែរ
ប៉ុន្តែមានតែនៅក្នុងស្គ្រីបក្នុង tool mode ប៉ុណ្ណោះ។

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារ PNG នៅក្នុងប្រព័ន្ធឯកសារសកល។ សូមមើល :ref:`@export_global_file <class_@GDScript_annotation_@export_global_file>`។

::

    @export_global_file("*.png") var tool_image

ខ្សែអក្សរជាផ្លូវទៅកាន់ថតនៅក្នុងប្រព័ន្ធឯកសារសកល។ សូមមើល :ref:`@export_global_dir <class_@GDScript_annotation_@export_global_dir>`។

::

    @export_global_dir var tool_dir

ចំណារពន្យល់ multiline ប្រាប់កម្មវិធីកែសម្រួលឱ្យបង្ហាញប្រអប់បញ្ចូលធំមួយ
សម្រាប់ការកែសម្រួលលើបន្ទាត់ច្រើន។ សូមមើល :ref:`@export_multiline <class_@GDScript_annotation_@export_multiline>`។

::

    @export_multiline var text

ខ្សែអក្សរជាសកម្មភាពបញ្ចូល (Strings as input actions)
----------------------------------------------------

ខ្សែអក្សរជាសកម្មភាពបញ្ចូលដែលបានកំណត់នៅក្នុង input map របស់គម្រោង។

::

    @export_custom(PROPERTY_HINT_INPUT_NAME) var my_input

ខ្សែអក្សរជាសកម្មភាពបញ្ចូលដែលបានកំណត់នៅក្នុង input map របស់គម្រោង បូករួមទាំងតម្លៃលំនាំដើម
ដែលភ្ជាប់មកជាមួយដូចជា ``ui_accept`` និង ``ui_cancel``។

::

    @export_custom(PROPERTY_HINT_INPUT_NAME, "show_builtin") var my_input

ខ្សែអក្សរជាសកម្មភាពបញ្ចូលដែលបានកំណត់នៅក្នុង input map របស់គម្រោង បូករួមទាំងតម្លៃតាមបំណង
ដែលអាចបញ្ចូលដោយដៃបាន។

::

    @export_custom(PROPERTY_HINT_INPUT_NAME, "loose_mode") var my_input

ខ្សែអក្សរជាសកម្មភាពបញ្ចូលដែលបានកំណត់នៅក្នុង input map របស់គម្រោង បូករួមទាំងតម្លៃលំនាំដើម
ដែលភ្ជាប់មកជាមួយដូចជា ``ui_accept`` និង ``ui_cancel`` និងតម្លៃតាមបំណង
ដែលអាចបញ្ចូលដោយដៃបាន។

::

    @export_custom(PROPERTY_HINT_INPUT_NAME, "show_builtin,loose_mode") var my_input

ការកំណត់ជួរតម្លៃបញ្ចូលក្នុងកម្មវិធីកែសម្រួល
--------------------------------------------

សូមមើល :ref:`@export_range <class_@GDScript_annotation_@export_range>` សម្រាប់ចំណុចខាងក្រោមទាំងអស់។

អនុញ្ញាតតម្លៃចំនួនគត់ពី 0 ដល់ 20។

::

    @export_range(0, 20) var i

អនុញ្ញាតតម្លៃចំនួនគត់ពី -10 ដល់ 20។

::

    @export_range(-10, 20) var j

អនុញ្ញាតចំនួនទសភាគ (floats) ពី -10 ដល់ 20 ហើយខ្ទាស់តម្លៃទៅជាពហុគុណនៃ 0.2។

::

    @export_range(-10, 20, 0.2) var k: float

ដែនកំណត់អាចត្រូវបានធ្វើឱ្យប៉ះពាល់តែលើគ្រាប់រំកិល (slider) ប៉ុណ្ណោះ ប្រសិនបើអ្នកបន្ថែមព័ត៌មានជំនួយ ``"or_less"``
និង/ឬ ``"or_greater"``។ ប្រសិនបើព័ត៌មានជំនួយណាមួយក្នុងចំណោមទាំងនេះត្រូវបានប្រើ អ្នកប្រើប្រាស់នឹងអាច
បញ្ចូលតម្លៃណាមួយ ឬអូសតម្លៃដោយកណ្ដុរនៅពេលមិនប្រើគ្រាប់រំកិល
ទោះបីជានៅក្រៅជួរដែលបានបញ្ជាក់ក៏ដោយ។

::

    @export_range(0, 100, 1, "or_less", "or_greater") var l: int

ព័ត៌មានជំនួយ ``"exp"`` អាចត្រូវបានប្រើដើម្បីធ្វើឱ្យតម្លៃមានគ្រាប់រំកិលអិចស្ប៉ូណង់ស្យែល
ជំនួសឱ្យគ្រាប់រំកិលលីនេអ៊ែរ។ នេះមានន័យថានៅពេលអូសគ្រាប់រំកិលទៅខាងស្តាំ
ការផ្លាស់ប្តូរនឹងកាន់តែលឿនទៅៗនៅពេលអូសកណ្ដុរ។
នេះមានប្រយោជន៍ដើម្បីធ្វើឱ្យការកែសម្រួលតម្លៃដែលអាចតូចខ្លាំង ឬធំខ្លាំងកាន់តែងាយស្រួល
ទោះបីជាមិនសូវងាយយល់ដោយផ្ទាល់ក៏ដោយ។

::

    @export_range(0, 100000, 0.01, "exp") var exponential: float

សម្រាប់តម្លៃដែលមានបំណងតំណាងឱ្យកត្តា easing សូមប្រើ
:ref:`doc_gdscript_exports_floats_with_easing_hint` ជំនួសវិញ។

ព័ត៌មានជំនួយ ``"hide_slider"`` អាចត្រូវបានប្រើដើម្បីលាក់របារផ្ដេកដែលលេចឡើង
ខាងក្រោមលក្ខណៈសម្បត្តិ ``float`` ឬព្រួញឡើងលើ/ចុះក្រោមដែលលេចឡើងក្បែរ
លក្ខណៈសម្បត្តិ ``int``៖

::

    @export_range(0, 1000, 0.01, "hide_slider") var no_slider: float

ម៉្យាងវិញទៀត ព័ត៌មានជំនួយ ``"prefer_slider"`` អាចត្រូវបានប្រើដើម្បីបង្ហាញរបារផ្ដេក
នៅខាងក្រោមលក្ខណៈសម្បត្តិ ``int`` ជំនួសឱ្យព្រួញឡើងលើ/ចុះក្រោម៖

::

    @export_range(0, 100, 1, "prefer_slider") var with_slider: int

ការបន្ថែមបច្ច័យ និងការដោះស្រាយដឺក្រេ/រ៉ាដ្យង់
----------------------------------------------

បច្ច័យ (suffix) ក៏អាចត្រូវបានកំណត់ផងដែរដើម្បីធ្វើឱ្យតម្លៃកាន់តែងាយយល់ដោយខ្លួនឯងនៅក្នុង
inspector។ ឧទាហរណ៍ ដើម្បីកំណត់តម្លៃដែលមានបំណងកំណត់រចនាសម្ព័ន្ធជា
"ម៉ែត្រ" (``m``) ដោយអ្នកប្រើប្រាស់៖

::

    @export_range(0, 100, 1, "suffix:m") var m: int

សម្រាប់មុំដែលត្រូវបានរក្សាទុកជារ៉ាដ្យង់ ប៉ុន្តែបង្ហាញជាដឺក្រេដល់អ្នកប្រើប្រាស់ សូមប្រើ
ព័ត៌មានជំនួយ ``"radians_as_degrees"``៖

::

    @export_range(0, 360, 0.1, "radians_as_degrees") var angle: float

វាធ្វើការបំប្លែងដោយស្វ័យប្រវត្តិនៅពេលតម្លៃត្រូវបានបង្ហាញ ឬកែប្រែនៅក្នុង
inspector ហើយក៏បង្ហាញបច្ច័យដឺក្រេ (``°``) ផងដែរ។ វិធីសាស្ត្រនេះត្រូវបានប្រើ
ដោយលក្ខណៈសម្បត្តិ ``rotation`` ផ្ទាល់ខ្លួនរបស់ Godot នៅទូទាំងកម្មវិធីកែសម្រួល។

ប្រសិនបើមុំត្រូវបានរក្សាទុកជាដឺក្រេជំនួសវិញ សូមប្រើព័ត៌មានជំនួយ ``"degrees"`` ដើម្បីបង្ហាញ
និមិត្តសញ្ញាដឺក្រេ ខណៈពេលដែលបិទការបំប្លែងពីដឺក្រេទៅរ៉ាដ្យង់ដោយស្វ័យប្រវត្តិ
នៅពេលតម្លៃត្រូវបានកែប្រែពី inspector។

ការភ្ជាប់តម្លៃវ៉ិចទ័រជាមួយគ្នា
--------------------------------

វាអាចទៅរួចក្នុងការភ្ជាប់តម្លៃវ៉ិចទ័រជាមួយគ្នា។ នៅពេលអ្នកប្រើប្រាស់កែសម្រួលសមាសធាតុមួយនៃ
វ៉ិចទ័រ សមាសធាតុផ្សេងទៀតត្រូវបានកែសម្រួលដោយស្វ័យប្រវត្តិ
តាមសមាមាត្រ។ ឧទាហរណ៍ នេះមានប្រយោជន៍ដើម្បីរក្សាសមាមាត្រនៃ sprite 2D
នៅពេលកែសម្រួលមាត្រដ្ឋាន (scale) របស់វា។ មុខងារនេះអាចត្រូវបានបិទជាបណ្តោះអាសន្នដោយ
អ្នកប្រើប្រាស់ដោយចុចលើរូបតំណាងតំណនៅខាងស្តាំនៃលក្ខណៈសម្បត្តិ។

::

    # Leave the hint string empty if you don't want to add a suffix.
    @export_custom(PROPERTY_HINT_LINK, "suffix:px") var vector2_linked: Vector2 = Vector2(16, 16)

លទ្ធផលគឺ៖

.. figure:: img/gdscript_exports_linked_vector.webp
   :align: center
   :alt: លក្ខណៈសម្បត្តិ Vector2i ដែលបានភ្ជាប់ជាមួយបច្ច័យ "px"

   លក្ខណៈសម្បត្តិ Vector2i ដែលបានភ្ជាប់ជាមួយបច្ច័យ "px"

:ref:`ព័ត៌មានជំនួយនេះ <class_@GlobalScope_constant_PROPERTY_HINT_LINK>` មានប្រសិទ្ធភាព
លើ Vector2, Vector2i, Vector3, Vector3i, Vector4 និង Vector4i។ វាអាចត្រូវបានប្រើ
ក្នុងពេលតែមួយជាមួយបច្ច័យលក្ខណៈសម្បត្តិ ដូចដែលបានឃើញក្នុងឧទាហរណ៍ខាងលើ។

.. _doc_gdscript_exports_floats_with_easing_hint:

ចំនួនទសភាគជាមួយព័ត៌មានជំនួយ easing
----------------------------------

បង្ហាញរូបភាពតំណាងនៃអនុគមន៍ ``ease()``
នៅពេលកែសម្រួល។ សូមមើល :ref:`@export_exp_easing <class_@GDScript_annotation_@export_exp_easing>`។

::

    @export_exp_easing var transition_speed

ពណ៌
---

ពណ៌ធម្មតាផ្តល់ជូនជាតម្លៃ ក្រហម-បៃតង-ខៀវ-អាល់ហ្វា (red-green-blue-alpha)។

::

    @export var col: Color

ពណ៌ផ្តល់ជូនជាតម្លៃ ក្រហម-បៃតង-ខៀវ (អាល់ហ្វានឹងតែងតែស្មើ 1)។ សូមមើល :ref:`@export_color_no_alpha <class_@GDScript_annotation_@export_color_no_alpha>`។

::

    @export_color_no_alpha var col: Color

ណូដ (Nodes)
-----------

ណូដក៏អាចត្រូវបាននាំចេញដោយផ្ទាល់ជាលក្ខណៈសម្បត្តិនៅក្នុងស្គ្រីបផងដែរ ដោយមិនចាំបាច់
ប្រើ NodePaths ឡើយ៖

::

    # Allows any node.
    @export var node: Node

    # Allows any node that inherits from BaseButton.
    # Custom classes declared with `class_name` can also be used.
    @export var some_button: BaseButton

ការនាំចេញ NodePaths ដូចនៅក្នុង Godot 3.x នៅតែអាចធ្វើទៅបាន ក្នុងករណីដែលអ្នកត្រូវការវា៖

::

    @export var node_path: NodePath
    var node = get_node(node_path)

ប្រសិនបើអ្នកចង់កំណត់ប្រភេទណូដសម្រាប់ NodePaths អ្នកអាចប្រើចំណារពន្យល់
:ref:`@export_node_path<class_@GDScript_annotation_@export_node_path>`៖

::

    @export_node_path("Button", "TouchScreenButton") var some_button

ធនធាន (Resources)
-----------------

::

    @export var resource: Resource

នៅក្នុង Inspector បន្ទាប់មកអ្នកអាចអូស និងទម្លាក់ឯកសារធនធាន
ពី FileSystem dock ចូលទៅក្នុងរន្ធអថេរ។

ទោះជាយ៉ាងណាក៏ដោយ ការបើកបញ្ជីទម្លាក់ចុះរបស់ inspector អាចបណ្តាលឱ្យមាន
បញ្ជីវែងខ្លាំងនៃថ្នាក់ដែលអាចបង្កើតបាន។
ដូច្នេះ ប្រសិនបើអ្នកបញ្ជាក់ផ្នែកបន្ថែមនៃ Resource ដូចជា៖

::

    @export var resource: AnimationNode

ម៉ឺនុយទម្លាក់ចុះនឹងត្រូវបានកំណត់ត្រឹម AnimationNode និងថ្នាក់ទាំងអស់
ដែលទទួលមរតកពីវា។

.. note::

    ការប្រើប្រាស់អថេរ ``@export`` សម្រាប់វត្ថុ :ref:`Resource <class_Resource>`
    ធ្វើឱ្យពួកវាក្លាយជាភាពអាស្រ័យនៃអាំងស្តង់ ដែលមានន័យថាធនធានទាំងអស់
    ដែលយោងដោយអថេរ ``@export`` ត្រូវបានផ្ទុកនៅពេលឈុត
    ដែលមានស្គ្រីបត្រូវបានផ្ទុក។ ប្រសិនបើអ្នកចង់យោងទៅវត្ថុ
    :ref:`Resource <class_Resource>` ប៉ុន្តែផ្ទុកវាដោយដៃនៅពេលអ្នកត្រូវការវា
    (ឧទាហរណ៍ ច្រើនតែជាករណីសម្រាប់
    :ref:`PackedScenes <class_PackedScene>` ដែលផ្ទុកកម្រិតទាំងមូល) សូមប្រើ
    ``@export_file`` ឬ ``@export_file_path`` ជំនួសវិញ។

.. _doc_gdscript_exports_exporting_bit_flags:

ការនាំចេញ bit flags
--------------------

សូមមើល :ref:`@export_flags <class_@GDScript_annotation_@export_flags>`។

ចំនួនគត់ដែលប្រើជា bit flags អាចរក្សាទុកតម្លៃ ``true``/``false`` (ប៊ូលីន) ច្រើន
នៅក្នុងលក្ខណៈសម្បត្តិតែមួយ។ ដោយប្រើចំណារពន្យល់ ``@export_flags`` ពួកវា
អាចត្រូវបានកំណត់ពីកម្មវិធីកែសម្រួល៖

::

    # Set any of the given flags from the editor.
    @export_flags("Fire", "Water", "Earth", "Wind") var spell_elements = 0

អ្នកត្រូវតែផ្តល់ការពិពណ៌នាជាខ្សែអក្សរសម្រាប់ flag នីមួយៗ។ ក្នុងឧទាហរណ៍នេះ ``Fire``
មានតម្លៃ 1, ``Water`` មានតម្លៃ 2, ``Earth`` មានតម្លៃ 4 និង ``Wind``
ត្រូវគ្នានឹងតម្លៃ 8។ ជាធម្មតា ចំនួនថេរគួរតែត្រូវបានកំណត់តាមនោះដែរ (ឧទាហរណ៍
``const ELEMENT_WIND = 8`` ជាដើម)។

អ្នកអាចបន្ថែមតម្លៃជាក់លាក់ដោយប្រើសញ្ញាចុចពីរ៖

::

    @export_flags("Self:4", "Allies:8", "Foes:16") var spell_targets = 0

មានតែតម្លៃស្វ័យគុណនៃ 2 ប៉ុណ្ណោះដែលមានសុពលភាពជាជម្រើស bit flags។ តម្លៃទាបបំផុតដែលអនុញ្ញាត
គឺ 1 ព្រោះ 0 មានន័យថាគ្មានអ្វីត្រូវបានជ្រើសរើសឡើយ។ អ្នកក៏អាចបន្ថែមជម្រើសដែលជា
ការរួមបញ្ចូលគ្នានៃ flags ផ្សេងទៀតផងដែរ៖

::

    @export_flags("Self:4", "Allies:8", "Self and Allies:12", "Foes:16")
    var spell_targets = 0

ចំណារពន្យល់នាំចេញក៏ត្រូវបានផ្តល់ជូនផងដែរសម្រាប់ស្រទាប់រូបវិទ្យា ការបង្ហាញ និងការរុករកដែលបានកំណត់នៅក្នុងការកំណត់គម្រោង៖

::

    @export_flags_2d_physics var layers_2d_physics
    @export_flags_2d_render var layers_2d_render
    @export_flags_2d_navigation var layers_2d_navigation
    @export_flags_3d_physics var layers_3d_physics
    @export_flags_3d_render var layers_3d_render
    @export_flags_3d_navigation var layers_3d_navigation

ការប្រើប្រាស់ bit flags តម្រូវឱ្យមានការយល់ដឹងខ្លះអំពីប្រតិបត្តិការ bitwise។
ប្រសិនបើមានការសង្ស័យ សូមប្រើអថេរប៊ូលីនជំនួសវិញ។

ការនាំចេញ enums
---------------

សូមមើល :ref:`@export_enum <class_@GDScript_annotation_@export_enum>`។

លក្ខណៈសម្បត្តិអាចត្រូវបាននាំចេញជាមួយនឹងព័ត៌មានជំនួយប្រភេទដែលយោងទៅ enum ដើម្បីកំណត់តម្លៃរបស់ពួកវា
ទៅជាតម្លៃនៃ enumeration។ កម្មវិធីកែសម្រួលនឹងបង្កើត widget នៅក្នុង Inspector ដោយរាយ
ដូចខាងក្រោមជា "Thing 1", "Thing 2", "Another Thing"។ តម្លៃនឹងត្រូវបានរក្សាទុកជាចំនួនគត់។

::

    enum NamedEnum {THING_1, THING_2, ANOTHER_THING = -1}
    @export var x: NamedEnum

លក្ខណៈសម្បត្តិចំនួនគត់ និងខ្សែអក្សរក៏អាចត្រូវបានកំណត់ត្រឹមបញ្ជីតម្លៃជាក់លាក់ដោយប្រើ
ចំណារពន្យល់ :ref:`@export_enum <class_@GDScript_annotation_@export_enum>` ផងដែរ។
កម្មវិធីកែសម្រួលនឹងបង្កើត widget នៅក្នុង Inspector ដោយរាយដូចខាងក្រោមជា Warrior,
Magician, Thief។ តម្លៃនឹងត្រូវបានរក្សាទុកជាចំនួនគត់ ដែលត្រូវគ្នានឹងលិបិក្រម
នៃជម្រើសដែលបានជ្រើសរើស (ឧ. ``0``, ``1`` ឬ ``2``)។

::

    @export_enum("Warrior", "Magician", "Thief") var character_class: int

អ្នកអាចបន្ថែមតម្លៃជាក់លាក់ដោយប្រើសញ្ញាចុចពីរ៖

::

    @export_enum("Slow:30", "Average:60", "Very Fast:200") var character_speed: int

ប្រសិនបើប្រភេទគឺ String តម្លៃនឹងត្រូវបានរក្សាទុកជាខ្សែអក្សរ។

::

    @export_enum("Rebecca", "Mary", "Leah") var character_name: String

ប្រសិនបើអ្នកចង់កំណត់តម្លៃដំបូង អ្នកត្រូវតែបញ្ជាក់វាឱ្យច្បាស់លាស់៖

::

    @export_enum("Rebecca", "Mary", "Leah") var character_name: String = "Rebecca"

ការនាំចេញអារេ (Exporting arrays)
--------------------------------

អារេដែលបាននាំចេញអាចមានអ្នកចាប់ផ្តើមតម្លៃ (initializers) ប៉ុន្តែពួកវាត្រូវតែជាកន្សោមថេរ។

ប្រសិនបើអារេដែលបាននាំចេញបញ្ជាក់ប្រភេទដែលទទួលមរតកពី Resource តម្លៃអារេ
អាចត្រូវបានកំណត់នៅក្នុង inspector ដោយអូស និងទម្លាក់ឯកសារច្រើន
ពី FileSystem dock ក្នុងពេលតែមួយ។

តម្លៃលំនាំដើម **ត្រូវតែ** ជាកន្សោមថេរ។

::

    @export var a = [1, 2, 3]

.. UPDATE: Not supported yet. When nested typed arrays are supported, update
.. the example.

អារេដែលបាននាំចេញអាចបញ្ជាក់ប្រភេទ (ដោយប្រើព័ត៌មានជំនួយដូចមុន)។

::

    @export var ints: Array[int] = [1, 2, 3]

    # Nested typed arrays such as `Array[Array[float]]` are not supported yet.
    @export var two_dimensional: Array[Array] = [[1.0, 2.0], [3.0, 4.0]]

អ្នកអាចលុបចោលតម្លៃលំនាំដើម ប៉ុន្តែវានឹងក្លាយជា ``null`` ប្រសិនបើមិនបានផ្តល់តម្លៃ។

::

    @export var b: Array
    @export var scenes: Array[PackedScene]

អារេដែលមានប្រភេទបានបញ្ជាក់ដែលទទួលមរតកពី resource អាចត្រូវបានកំណត់ដោយ
ការអូស និងទម្លាក់ឯកសារច្រើនពី FileSystem dock។

::

    @export var textures: Array[Texture] = []
    @export var scenes: Array[PackedScene] = []

Packed arrays ក៏ដំណើរការផងដែរ ប៉ុន្តែលុះត្រាតែចាប់ផ្តើមដោយទទេ៖

::

    @export var vector3s = PackedVector3Array()
    @export var strings = PackedStringArray()

ទម្រង់នាំចេញផ្សេងទៀតក៏អាចត្រូវបានប្រើនៅពេលនាំចេញអារេផងដែរ៖

::

    @export_range(-360, 360, 0.001, "degrees") var laser_angles: Array[float] = []
    @export_file("*.json") var skill_trees: Array[String] = []
    @export_color_no_alpha var hair_colors = PackedColorArray()
    @export_enum("Espresso", "Mocha", "Latte", "Capuccino") var barista_suggestions: Array[String] = []

``@export_storage``
-------------------

សូមមើល :ref:`@export_storage <class_@GDScript_annotation_@export_storage>`។

តាមលំនាំដើម ការនាំចេញលក្ខណៈសម្បត្តិមានផលប៉ះពាល់ពីរ៖

1. ធ្វើឱ្យលក្ខណៈសម្បត្តិត្រូវបានរក្សាទុកក្នុងឯកសារឈុត/ធនធាន (:ref:`PROPERTY_USAGE_STORAGE <class_@GlobalScope_constant_PROPERTY_USAGE_STORAGE>`);
2. បន្ថែមប្រអប់បញ្ចូលទៅក្នុង Inspector (:ref:`PROPERTY_USAGE_EDITOR <class_@GlobalScope_constant_PROPERTY_USAGE_EDITOR>`)។

ទោះជាយ៉ាងណាក៏ដោយ ពេលខ្លះអ្នកប្រហែលជាចង់ធ្វើឱ្យលក្ខណៈសម្បត្តិអាចរក្សាទុកបាន (serializable) ប៉ុន្តែមិនបង្ហាញវា
នៅក្នុងកម្មវិធីកែសម្រួលដើម្បីការពារការផ្លាស់ប្តូរដោយអចេតនា និងភាពរញ៉េរញ៉ៃនៃចំណុចប្រទាក់។

ដើម្បីធ្វើដូចនេះ អ្នកអាចប្រើ :ref:`@export_storage <class_@GDScript_annotation_@export_storage>`។
នេះអាចមានប្រយោជន៍សម្រាប់ស្គ្រីប :ref:`@tool <class_@GDScript_annotation_@tool>`។
ម្យ៉ាងទៀត តម្លៃលក្ខណៈសម្បត្តិត្រូវបានចម្លងនៅពេលហៅ :ref:`Resource.duplicate() <class_Resource_method_duplicate>`
ឬ :ref:`Node.duplicate() <class_Node_method_duplicate>` មិនដូចអថេរដែលមិនបាននាំចេញឡើយ។

::

    var a # Not stored in the file, not displayed in the editor.
    @export_storage var b # Stored in the file, not displayed in the editor.
    @export var c: int # Stored in the file, displayed in the editor.

``@export_custom``
------------------

ប្រសិនបើអ្នកត្រូវការការគ្រប់គ្រងច្រើនជាងអ្វីដែលបង្ហាញជាមួយចំណារពន្យល់ ``@export``
ដែលភ្ជាប់មកជាមួយ អ្នកអាចប្រើ ``@export_custom`` ជំនួសវិញ។ នេះអនុញ្ញាតឱ្យកំណត់
property hint, hint string និង usage flags ណាមួយ ជាមួយនឹងវាក្យសម្ព័ន្ធស្រដៀងនឹងអ្វីដែល
ប្រើដោយកម្មវិធីកែសម្រួលសម្រាប់ណូដភ្ជាប់មកជាមួយ។

ឧទាហរណ៍ នេះបង្ហាញលក្ខណៈសម្បត្តិ ``altitude`` ដោយគ្មានដែនកំណត់ជួរ ប៉ុន្តែមាន
បច្ច័យ ``m`` (ម៉ែត្រ) ដែលបានកំណត់៖

::

    @export_custom(PROPERTY_HINT_NONE, "suffix:m") var altitude: float

ខាងលើជាធម្មតាមិនអាចធ្វើទៅបានជាមួយវាក្យសម្ព័ន្ធ ``@export_range`` ស្តង់ដារទេ
ព្រោះវាតម្រូវឱ្យកំណត់ជួរ។

សូមមើល :ref:`ឯកសារយោងថ្នាក់ <class_@GDScript_annotation_@export_custom>`
សម្រាប់បញ្ជីប៉ារ៉ាម៉ែត្រ និងតម្លៃដែលអនុញ្ញាតរបស់ពួកវា។

.. warning::

    នៅពេលប្រើ ``@export_custom`` GDScript មិនធ្វើការផ្ទៀងផ្ទាត់លើ
    វាក្យសម្ព័ន្ធឡើយ។ វាក្យសម្ព័ន្ធមិនត្រឹមត្រូវអាចមានឥរិយាបថមិនរំពឹងទុកនៅក្នុង inspector។

``@export_tool_button``
-----------------------

ប្រសិនបើអ្នកត្រូវការបង្កើតប៊ូតុងដែលអាចចុចបានក្នុង inspector អ្នកអាចប្រើ ``@export_tool_button``។
នេះនាំចេញលក្ខណៈសម្បត្តិ ``Callable`` ជាប៊ូតុងដែលអាចចុចបាន។ នៅពេលប៊ូតុងត្រូវបានចុច callable នឹងត្រូវបានហៅ។

អ្នកអាចបញ្ជាក់ឈ្មោះរូបតំណាងផ្ទាល់ខ្លួន ដែលត្រូវតែត្រូវគ្នានឹងឈ្មោះឯកសាររូបតំណាងមួយ
ពីថត `editor/icons <https://github.com/godotengine/godot/tree/master/editor/icons>`__
នៃឃ្លាំងកូដប្រភព Godot (ប្រកាន់អក្សរតូចធំ)។
អ្នកក៏អាចរកមើលរូបតំណាងកម្មវិធីកែសម្រួលដោយប្រើគេហទំព័រ
`Godot editor icons <https://godot-editor-icons.github.io/>`__ ផងដែរ។

ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ប្រើ ``Node2D.svg`` ពីថតនោះ អ្នកត្រូវតែ
បញ្ជាក់ ``"Node2D"`` ជាប៉ារ៉ាម៉ែត្រទីពីរនៃ ``@export_tool_button``។ បច្ចុប្បន្នមិន
អាចប្រើរូបតំណាងផ្ទាល់ខ្លួនពីថតគម្រោងបានទេ; មានតែរូបតំណាងកម្មវិធីកែសម្រួលភ្ជាប់មកជាមួយប៉ុណ្ណោះដែលអាចប្រើបាន។

នេះនាំចេញប៊ូតុងដែលមានស្លាក ``"Hello"`` និងរូបតំណាង ``"Callable"`` (ដែលជា
លំនាំដើមប្រសិនបើគ្មានរូបតំណាងត្រូវបានបញ្ជាក់)។ នៅពេលអ្នកចុចវា វានឹងបោះពុម្ព ``"Hello
world!"``។

::

    @tool
    extends Node

    @export_tool_button("Hello", "Callable") var hello_action = hello

    func hello():
        print("Hello world!")

ការកំណត់អថេរដែលបាននាំចេញពីស្គ្រីប tool
---------------------------------------

នៅពេលផ្លាស់ប្តូរតម្លៃរបស់អថេរដែលបាននាំចេញពីស្គ្រីបនៅក្នុង
:ref:`doc_gdscript_tool_mode` តម្លៃនៅក្នុង inspector នឹងមិនត្រូវបានធ្វើបច្ចុប្បន្នភាព
ដោយស្វ័យប្រវត្តិទេ។ ដើម្បីធ្វើបច្ចុប្បន្នភាពវា សូមហៅ
:ref:`notify_property_list_changed() <class_Object_method_notify_property_list_changed>`
បន្ទាប់ពីកំណត់តម្លៃរបស់អថេរដែលបាននាំចេញ។

ការអានតម្លៃរបស់អថេរដែលបាននាំចេញនៅដំណាក់កាលដំបូង
--------------------------------------------------

ប្រសិនបើអ្នកអានតម្លៃរបស់អថេរដែលបាននាំចេញនៅក្នុង :ref:`_init() <class_Object_private_method__init>`
វានឹងត្រឡប់តម្លៃលំនាំដើមដែលបានបញ្ជាក់នៅក្នុងចំណារពន្យល់នាំចេញ ជំនួសឱ្យតម្លៃ
ដែលត្រូវបានកំណត់នៅក្នុង inspector។ នេះគឺដោយសារតែការផ្តល់តម្លៃពីឯកសារឈុត/ធនធានដែលបានរក្សាទុក
កើតឡើង *បន្ទាប់ពី* ការចាប់ផ្តើមវត្ថុ (object initialization); រហូតដល់ពេលនោះ តម្លៃលំនាំដើមត្រូវបានប្រើ។

ដើម្បីទទួលបានតម្លៃដែលត្រូវបានកំណត់នៅក្នុង inspector (ហើយដូច្នេះត្រូវបានរក្សាទុកក្នុងឯកសារឈុត/ធនធាន)
អ្នកត្រូវអានវា *បន្ទាប់ពី* វត្ថុត្រូវបានបង្កើត ដូចជានៅក្នុង
:ref:`Node._ready() <class_Node_private_method__ready>`។ អ្នកក៏អាចអានតម្លៃ
នៅក្នុង setter ដែលបានកំណត់លើលក្ខណៈសម្បត្តិដែលបាននាំចេញ ដែលមានប្រយោជន៍នៅក្នុង
ធនធានផ្ទាល់ខ្លួនដែល ``_ready()`` មិនមាន៖

::

    # Set this property to 3 in the inspector.
    @export var exported_variable = 2:
        set(value):
            exported_variable = value
            print("Inspector-set value: ", exported_variable)

    func _init():
        print("Initial value: ", exported_variable)

លទ្ធផលគឺ៖

.. code-block:: none

    Initial value: 2
    Inspector-set value: 3

ការនាំចេញកម្រិតខ្ពស់
--------------------

មិនមែនគ្រប់ប្រភេទនៃការនាំចេញសុទ្ធតែអាចផ្តល់ជូននៅកម្រិតភាសាខ្លួនឯងនោះទេ ដើម្បី
ជៀសវាងភាពស្មុគស្មាញនៃការរចនាដែលមិនចាំបាច់។ ខាងក្រោមនេះពិពណ៌នាអំពីមុខងារនាំចេញទូទៅមួយចំនួន
ដែលអាចត្រូវបានអនុវត្តជាមួយ API កម្រិតទាប។

មុននឹងអានបន្ត អ្នកគួរតែស្វែងយល់ពីរបៀបដែលលក្ខណៈសម្បត្តិត្រូវបាន
ដោះស្រាយ និងរបៀបដែលពួកវាអាចត្រូវបានប្ដូរតាមបំណងជាមួយវិធីសាស្ត្រ
:ref:`_set() <class_Object_private_method__set>`,
:ref:`_get() <class_Object_private_method__get>` និង
:ref:`_get_property_list() <class_Object_private_method__get_property_list>` ដូច
ដែលបានពិពណ៌នានៅក្នុង :ref:`doc_accessing_data_or_logic_from_object`។

.. seealso:: សម្រាប់ការភ្ជាប់លក្ខណៈសម្បត្តិដោយប្រើវិធីសាស្ត្រខាងលើក្នុង C++ សូមមើល
             :ref:`doc_binding_properties_using_set_get_property_list`។

.. warning:: ស្គ្រីបត្រូវតែដំណើរការនៅក្នុងម៉ូដ ``@tool`` ដើម្បីឱ្យវិធីសាស្ត្រខាងលើ
             អាចដំណើរការពីខាងក្នុងកម្មវិធីកែសម្រួល។
