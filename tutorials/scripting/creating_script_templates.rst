.. _doc_creating_script_templates:

ការបង្កើតគំរូស្គ្រីប (Creating script templates)
================================================

Godot ផ្តល់នូវវិធីមួយដើម្បីប្រើប្រាស់គំរូស្គ្រីប (script templates) ដូចដែលឃើញនៅក្នុង ``Script Create Dialog`` នៅពេលបង្កើតស្គ្រីបថ្មី៖

.. image:: img/script_create_dialog_templates.webp

សំណុំនៃគំរូស្គ្រីបដែលភ្ជាប់មកជាមួយត្រូវបានផ្តល់ជូនជាមួយ editor ប៉ុន្តែវាក៏អាចបង្កើតគំរូថ្មី និងកំណត់ពួកវាតាមលំនាំដើមបានផងដែរ ទាំងសម្រាប់គម្រោងនីមួយៗ និងនៅកម្រិត editor។

គំរូត្រូវបានភ្ជាប់ទៅប្រភេទ node ជាក់លាក់មួយ ដូច្នេះនៅពេលអ្នកបង្កើតស្គ្រីប អ្នកនឹងឃើញតែគំរូដែលត្រូវនឹង node ជាក់លាក់នោះ ឬប្រភេទមេ (parent types) ណាមួយរបស់វាប៉ុណ្ណោះ។
ឧទាហរណ៍ ប្រសិនបើអ្នកកំពុងបង្កើតស្គ្រីបសម្រាប់ CharacterBody3D អ្នកនឹងឃើញតែគំរូដែលបានកំណត់សម្រាប់ CharacterBody3D, Node3D ឬ Node ប៉ុណ្ណោះ។

ការកំណត់ទីតាំងគំរូ
------------------

មានកន្លែងពីរដែលគំរូអាចត្រូវបានគ្រប់គ្រង។

គំរូដែលកំណត់ដោយ Editor
~~~~~~~~~~~~~~~~~~~~~~~~

គំរូទាំងនេះអាចប្រើបានជាសកលនៅទូទាំងគ្រប់គម្រោង។ ទីតាំងនៃគំរូទាំងនេះត្រូវបានកំណត់ទៅតាមប្រព័ន្ធប្រតិបត្តិការនីមួយៗ៖

-  Windows: ``%APPDATA%\Godot\script_templates\``
-  Linux: ``$HOME/.config/godot/script_templates/``
-  macOS: ``$HOME/Library/Application Support/Godot/script_templates/``

ប្រសិនបើអ្នកទាញយក Godot ពីកន្លែងផ្សេងក្រៅពីគេហទំព័រផ្លូវការ ដូចជា Steam ថតឯកសារអាចស្ថិតនៅទីតាំងផ្សេង។ អ្នកអាចស្វែងរកវាដោយប្រើ Godot editor។ ចូលទៅកាន់ ``Editor > Open Editor Data/Settings Folder`` ហើយវានឹងបើកថតឯកសារមួយនៅក្នុងកម្មវិធីរុករកឯកសាររបស់អ្នក ដែលនៅខាងក្នុងថតឯកសារនោះមានថតឯកសារ ``script_templates``។

គំរូដែលកំណត់ដោយគម្រោង
~~~~~~~~~~~~~~~~~~~~~~~~

ផ្លូវលំនាំដើមដើម្បីស្វែងរកគំរូគឺថតឯកសារ ``res://script_templates/``។ ផ្លូវនេះអាចផ្លាស់ប្តូរបានដោយកំណត់រចនាសម្ព័ន្ធការកំណត់គម្រោង :ref:`Editor > Script > Templates Search Path<class_ProjectSettings_property_editor/script/templates_search_path>` ទាំងតាមរយៈកូដ និង editor។

ប្រសិនបើរកមិនឃើញថតឯកសារ ``script_templates`` នៅក្នុងគម្រោងទេ វាត្រូវបានរំលងចោល។

ការរៀបចំ និងការដាក់ឈ្មោះគំរូ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ទាំងគំរូដែលកំណត់ដោយ editor និងគំរូដែលកំណត់ដោយគម្រោង ត្រូវបានរៀបចំតាមវិធីដូចខាងក្រោម៖

::

  template_path/node_type/file.extension

ដែលក្នុងនោះ៖

* ``template_path`` គឺជាទីតាំងមួយក្នុងចំណោមទីតាំងទាំង ២ ដែលបានពិភាក្សានៅក្នុងផ្នែកពីរមុន។

* ``node_type`` គឺជា node ដែលវានឹងអនុវត្តចំពោះ (ឧទាហរណ៍ :ref:`Node <class_Node>` ឬ :ref:`CharacterBody3D <class_CharacterBody3D>`)។
  នេះ **ប្រកាន់អក្សរធំ-តូច (case-sensitive)**។ ប្រសិនបើស្គ្រីបមិនស្ថិតនៅក្នុងថតឯកសារ ``node_type`` ត្រឹមត្រូវទេ វានឹងមិនត្រូវបានរកឃើញឡើយ។

* ``file`` គឺជាឈ្មោះផ្ទាល់ខ្លួនដែលអ្នកអាចជ្រើសរើសសម្រាប់គំរូ (ឧទាហរណ៍ ``platformer_movement`` ឬ ``smooth_camera``)។

* ``extension`` បង្ហាញពីភាសាដែលគំរូនឹងអនុវត្តចំពោះ (វាគួរតែជា ``gd`` សម្រាប់ GDScript ឬ ``cs`` សម្រាប់ C#)។

ឧទាហរណ៍៖

-  ``script_templates/Node/smooth_camera.gd``
-  ``script_templates/CharacterBody3D/platformer_movement.gd``

ឥរិយាបថលំនាំដើម និងការបំពានវា
--------------------------------

តាមលំនាំដើម៖

* ឈ្មោះរបស់គំរូគឺដូចគ្នានឹងឈ្មោះឯកសារ (ដកផ្នែកបន្ថែមចេញ និងកែសម្រួលឱ្យស្អាត)

* ការពិពណ៌នាគឺទទេ

* ការចូលបន្ទាត់ដកឃ្លា (space indent) ត្រូវបានកំណត់ទៅ 4

* គំរូនឹងមិនត្រូវបានកំណត់ជាលំនាំដើមសម្រាប់ node ដែលបានផ្តល់ឱ្យទេ


វាអាចធ្វើទៅបានដើម្បីប្ដូរឥរិយាបថនេះតាមបំណងដោយបន្ថែម meta headers នៅខាងដើមឯកសាររបស់អ្នក ដូចនេះ៖

.. tabs::

 .. code-tab:: gdscript GDScript

  # meta-name: Platformer movement
  # meta-description: Predefined movement for classical platformers
  # meta-default: true
  # meta-space-indent: 4

 .. code-tab:: csharp

  // meta-name: Platformer movement
  // meta-description: Predefined movement for classical platformers
  // meta-default: true
  // meta-space-indent: 4


ក្នុងករណីនេះ ឈ្មោះនឹងត្រូវបានកំណត់ទៅ "Platformer movement" ជាមួយនឹងការពិពណ៌នាផ្ទាល់ខ្លួនដែលបានផ្តល់ឱ្យ ហើយវានឹងត្រូវបានកំណត់ជាគំរូលំនាំដើមសម្រាប់ node នៅក្នុងថតឯកសារដែលវាត្រូវបានរក្សាទុក។

នេះគឺជាឧទាហរណ៍នៃការប្រើប្រាស់គំរូផ្ទាល់ខ្លួននៅកម្រិត editor និងកម្រិតគម្រោង៖

.. image:: img/script_create_dialog_custom_templates.webp

.. note:: គំរូស្គ្រីបមានផ្នែកបន្ថែមដូចគ្នានឹងឯកសារស្គ្រីបធម្មតាដែរ។ នេះអាចនាំឱ្យមានបញ្ហាដែលកម្មវិធីញែកស្គ្រីប (script parser) ចាត់ទុកគំរូទាំងនោះជាស្គ្រីបពិតប្រាកដនៅក្នុងគម្រោង។ ដើម្បីជៀសវាងបញ្ហានេះ សូមប្រាកដថាបានមិនអើពើថតឯកសារដែលផ្ទុកពួកវាដោយបង្កើតឯកសារទទេ ``.gdignore``។ ថតឯកសារនោះនឹងលែងមើលឃើញនៅទូទាំងប្រព័ន្ធឯកសាររបស់គម្រោងទៀតហើយ ប៉ុន្តែគំរូនៅតែអាចត្រូវបានកែសម្រួលដោយកម្មវិធីកែសម្រួលអត្ថបទខាងក្រៅគ្រប់ពេលវេលា។

.. tip::

    តាមលំនាំដើម រាល់ឯកសារ C# នៅក្នុងថតឯកសារគម្រោងត្រូវបានបញ្ចូលក្នុងការ compile។
    គំរូស្គ្រីបត្រូវតែដកចេញដោយដៃពីគម្រោង C# ដើម្បីជៀសវាងកំហុសក្នុងការ build។
    សូមមើល `Exclude files from the build <https://learn.microsoft.com/en-us/visualstudio/msbuild/how-to-exclude-files-from-the-build>`_ នៅក្នុងឯកសាររបស់ Microsoft។

វាអាចបង្កើតគំរូកម្រិត editor ដែលមានកម្រិតដូចគ្នានឹងគំរូជាក់លាក់របស់គម្រោង ហើយក៏មានឈ្មោះដូចគ្នានឹងគំរូដែលភ្ជាប់មកជាមួយផងដែរ ទាំងអស់នឹងត្រូវបានបង្ហាញនៅលើប្រអប់បង្កើតស្គ្រីបថ្មី។

គំរូលំនាំដើម
-------------

ដើម្បីបំពានគំរូលំនាំដើម សូមបង្កើតគំរូផ្ទាល់ខ្លួននៅកម្រិត editor ឬកម្រិតគម្រោងនៅខាងក្នុងថតឯកសារ ``Node`` (ឬប្រភេទជាក់លាក់ជាងនេះ ប្រសិនបើចង់បំពានតែប្រភេទរងប៉ុណ្ណោះ) ហើយចាប់ផ្តើមឯកសារជាមួយ header ``meta-default: true``។

មានតែគំរូមួយគត់ដែលអាចកំណត់ជាលំនាំដើមក្នុងពេលតែមួយសម្រាប់ប្រភេទ node ដូចគ្នា។

គំរូ ``Default`` សម្រាប់ Node មូលដ្ឋាន សម្រាប់ទាំង GDScript និង C# ត្រូវបានបង្ហាញនៅទីនេះ ដើម្បីឱ្យអ្នកអាចប្រើវាជាមូលដ្ឋានសម្រាប់បង្កើតគំរូផ្សេងទៀត៖

.. tabs::

 .. code-tab:: gdscript GDScript

    # meta-description: Base template for Node with default Godot cycle methods

    extends _BASE_


    # Called when the node enters the scene tree for the first time.
    func _ready() -> void:
        pass # Replace with function body.


    # Called every frame. 'delta' is the elapsed time since the previous frame.
    func _process(delta: float) -> void:
        pass


 .. code-tab:: csharp

    // meta-description: Base template for Node with default Godot cycle methods

    using _BINDINGS_NAMESPACE_;
    using System;

    public partial class _CLASS_ : _BASE_
    {
        // Called when the node enters the scene tree for the first time.
        public override void _Ready()
        {
        }

        // Called every frame. 'delta' is the elapsed time since the previous frame.
        public override void _Process(double delta)
        {
        }
    }

Godot editor ផ្តល់នូវសំណុំនៃគំរូជាក់លាក់តាម node ដែលមានប្រយោជន៍ដែលភ្ជាប់មកជាមួយ ដូចជា ``basic_movement`` សម្រាប់ទាំង :ref:`CharacterBody2D <class_CharacterBody2D>` និង :ref:`CharacterBody3D <class_CharacterBody3D>` និង ``plugin`` សម្រាប់ :ref:`EditorPlugin <class_EditorPlugin>`។

បញ្ជីនៃ template placeholders
-----------------------------

ខាងក្រោមនេះរៀបរាប់ពីបញ្ជីពេញលេញនៃ template placeholders ដែលភ្ជាប់មកជាមួយដែលត្រូវបានអនុវត្តនាពេលបច្ចុប្បន្ន។

Base placeholders
~~~~~~~~~~~~~~~~~

+--------------------------+----------------------------------------------------------------------------------+
| Placeholder              | ការពិពណ៌នា                                                                       |
+==========================+==================================================================================+
| ``_BINDINGS_NAMESPACE_`` | ឈ្មោះនៃ Godot namespace (ប្រើក្នុង C# តែប៉ុណ្ណោះ)។                               |
+--------------------------+----------------------------------------------------------------------------------+
| ``_CLASS_``              | ឈ្មោះនៃថ្នាក់ថ្មីជា ``PascalCase``។                                              |
+--------------------------+----------------------------------------------------------------------------------+
| ``_CLASS_SNAKE_CASE_``   | ឈ្មោះនៃថ្នាក់ថ្មីជា ``snake_case`` (ប្រើក្នុង GDScript តែប៉ុណ្ណោះ)។              |
+--------------------------+----------------------------------------------------------------------------------+
| ``_BASE_``               | ប្រភេទមូលដ្ឋាន (base type) ដែលស្គ្រីបថ្មីទទួលមរតកពី។                             |
+--------------------------+----------------------------------------------------------------------------------+
| ``_TS_``                 | Indentation placeholder។ ប្រភេទ និងចំនួនដកឃ្លាជាក់លាក់ដែលប្រើសម្រាប់ indentation |
|                          | ត្រូវបានកំណត់ដោយការកំណត់ ``text_editor/indent/type`` និង                         |
|                          | ``text_editor/indent/size`` នៅក្នុង :ref:`EditorSettings <class_EditorSettings>` |
|                          | រៀងៗខ្លួន។ អាចត្រូវបានបំពានដោយ header ``meta-space-indent`` នៅលើគំរូ។            |
+--------------------------+----------------------------------------------------------------------------------+

Type placeholders
~~~~~~~~~~~~~~~~~

នៅក្នុង Godot 3.x ធ្លាប់មាន placeholders សម្រាប់ GDScript type hints ដែលនឹងត្រូវបានជំនួសរាល់ពេលដែលគំរូត្រូវបានប្រើដើម្បីបង្កើតស្គ្រីបថ្មី ដូចជា៖ ``%INT_TYPE%``, ``%STRING_TYPE%``, ``%FLOAT_TYPE%`` ឬ ``%VOID_RETURN%``។

Placeholders ទាំងនោះលែងដំណើរការសម្រាប់ Godot 4.x ទៀតហើយ ប៉ុន្តែប្រសិនបើការកំណត់ ``text_editor/completion/add_type_hints`` ពី :ref:`EditorSettings <class_EditorSettings>` ត្រូវបានបិទ នោះ type hints សម្រាប់ប៉ារ៉ាម៉ែត្រ និងប្រភេទត្រឡប់នឹងត្រូវបានដកចេញដោយស្វ័យប្រវត្តិសម្រាប់ប្រភេទមូលដ្ឋានមួយចំនួន៖

* ``int``
* ``String``
* ``Array[String]``
* ``float``
* ``void``
* ``:=`` នឹងត្រូវបានបម្លែងទៅជា ``=``
