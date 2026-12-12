.. _doc_gdextension_interface_json_file:

ឯកសារ JSON នៃ C interface
==========================

ឯកសារ ``gdextension_interface.json`` គឺជា "ប្រភពព័ត៌មានផ្លូវការ" (source of truth) សម្រាប់ C API ដែល
Godot ប្រើដើម្បីទំនាក់ទំនងជាមួយ GDExtensions។

អ្នកអាចប្រើប្រាស់ executable របស់ Godot ដើម្បីទាញយក (dump) ឯកសារនេះដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: shell

    godot --headless --dump-gdextension-interface-json

ឯកសារនេះត្រូវបានបម្រុងទុកសម្រាប់ប្រើប្រាស់ដោយ GDExtension language bindings ដើម្បីបង្កើតកូដសម្រាប់
ការប្រើប្រាស់ API នេះក្នុងទម្រង់ណាមួយដែលសមហេតុផលបំផុតសម្រាប់ភាសានោះ។

.. note::

    កុំច្រឡំឯកសារនេះជាមួយ ``extension_api.json`` ដែលត្រូវបានប្រើដោយ
    GDExtension language bindings ផងដែរ និងមានផ្ទុកព័ត៌មានអំពី classes និង
    methods ដែលត្រូវបានបង្ហាញដោយ Godot។ ``gdextension_interface.json`` គឺនៅ
    កម្រិតទាបជាង (more low-level) ហើយត្រូវបានប្រើដើម្បីធ្វើអន្តរកម្មជាមួយ classes និង methods កម្រិតខ្ពស់ទាំងនោះ។

សម្រាប់ភាសាដែលអាចពង្រីកបានតាមរយៈ C ឬផ្តល់ឧបករណ៍សម្រាប់ធ្វើអន្តរកម្មជាមួយកូដ C
គេក៏អាចប្រើ executable របស់ Godot ដើម្បីទាញយកឯកសារ C header ដែលបានបង្កើតផងដែរ៖

.. code-block:: shell

    godot --headless --dump-gdextension-interface

.. note::

    ឯកសារ header នេះឆបគ្នាជាមួយកំណែមុនៗនៃឯកសារ header ដែលត្រូវបានបញ្ចូល
    ជាមួយ Godot 4.5 និងកំណែមុនៗ ដែលមានន័យថាវារក្សាទុកកំហុសអក្ខរាវិរុទ្ធមួយចំនួននៅក្នុងឈ្មោះ ដើម្បី
    ធានានូវភាពឆបគ្នា។

គោលដៅនៃទំព័រនេះគឺដើម្បីពន្យល់ពីទម្រង់ JSON សម្រាប់ GDExtension language bindings ដែល
ចង់បង្កើតកូដដោយខ្លួនឯង (code generation) ចេញពី JSON។

រចនាសម្ព័ន្ធទូទៅ
----------------

ឯកសារ JSON ត្រូវបានបែងចែកជា 3 ផ្នែក៖

- ផ្នែកក្បាល (header) ដែលរួមបញ្ចូលព័ត៌មានបន្ទាប់បន្សំមួយចំនួននៅកម្រិតកំពូលនៃឯកសារ JSON។
- Key ``types`` ដែលកំណត់ប្រភេទ (types) ទាំងអស់ដែលប្រើក្នុង GDExtension interface។
- Key ``interface`` ដែលកំណត់ function pointers ទាំងអស់ដែលអាចផ្ទុកបានតាមរយៈ
  function pointer ``GDExtensionInterfaceGetProcAddress`` ដែលត្រូវបានបញ្ជូនទៅកាន់ GDExtensions ទាំងអស់
  នៅពេលពួកវាត្រូវបានផ្ទុក។

មាន `JSON schema ពេញលេញ <https://github.com/godotengine/godot/blob/master/core/extension/gdextension_interface.schema.json>`__
ដែលត្រូវបានបញ្ចូលនៅក្នុងកូដប្រភពរបស់ Godot។

ទោះបីជាយើងអាចបន្ថែម types និង interface functions ថ្មីៗជាមួយនឹង minor release នីមួយៗរបស់ Godot ក៏ដោយ
យើងព្យាយាម **មិន** កែប្រែពួកវាតាមរបៀបដែលមិនឆបគ្នាជាមួយកំណែចាស់ (backwards incompatible) ឬលុបពួកវាចោលឡើយ។
Interface function នីមួយៗត្រូវបានដាក់ស្លាកជាមួយកំណែរបស់ Godot ដែលវាត្រូវបានណែនាំ (key ``since``)
ដូច្នេះអ្នកតែងតែអាចប្រើកំណែចុងក្រោយបំផុតនៃឯកសារ ហើយគ្រាន់តែជៀសវាងការប្រើប្រាស់
អ្វីដែលមាននៅក្នុងកំណែ Godot ដែលថ្មីជាងកំណែដែលអ្នកកំពុងកំណត់គោលដៅប៉ុណ្ណោះ។

ផ្នែកក្បាល (Header)
-------------------

"header" ត្រូវបានបង្កើតឡើងដោយ keys បន្ទាប់បន្សំចំនួន 3 នៅកម្រិតកំពូលនៃឯកសារ៖

- ``_copyright``៖ អត្ថបទកម្មសិទ្ធិបញ្ញា និងអាជ្ញាប័ណ្ណស្តង់ដារដែល Godot បញ្ចូលក្នុងឯកសារកូដប្រភពទាំងអស់។
- ``$schema``៖ ចង្អុលទៅកាន់ JSON schema ដែលទាក់ទងនឹងឯកសារនេះ។ វាអាចមានប្រយោជន៍ក្នុងការដាក់
  schema នៅក្នុងថតតែមួយ ប្រសិនបើអ្នកកំពុងមើលវាជាមួយ code editor ដែលយល់ពី
  JSON schema។
- ``format_version``៖ ចំនួនគត់សម្រាប់កំណែនៃទម្រង់ឯកសារ (មានន័យថា schema)។
  បច្ចុប្បន្ន មានតែ format version មួយប៉ុណ្ណោះ (``1``)។ ប្រសិនបើយើងផ្លាស់ប្តូរទម្រង់ឯកសារ
  តាមរបៀបដែលមិនឆបគ្នា យើងនឹងបង្កើនលេខនេះ។ នេះ *មិន* ឆ្លុះបញ្ចាំងពីកំណែ
  នៃទិន្នន័យនៅក្នុងឯកសារទេ (ដូច្នេះវានឹងមិនផ្លាស់ប្តូររវាងកំណែ Godot ឡើយ) គឺគ្រាន់តែជាទម្រង់របស់វាប៉ុណ្ណោះ។
  សង្ឃឹមថាយើងនឹងមិនចាំបាច់ប្រើវាទេ ប៉ុន្តែវាអនុញ្ញាតឱ្យ code generators បង្ហាញកំហុសភ្លាមៗ ប្រសិនបើពួកវា
  ជួបប្រទះតម្លៃដែលមិនរំពឹងទុកនៅទីនេះ។

ប្រភេទទិន្នន័យ (Types)
-----------------------

ផ្នែក ``types`` គឺជា array នៃ types ដែលនឹងត្រូវប្រើដោយ types ផ្សេងទៀត និង interface
functions ដែលនឹងស្ថិតនៅក្នុងផ្នែកចុងក្រោយ។

Types គួរតែត្រូវបានវាយតម្លៃតាមលំដាប់លំដោយ។ Types ខាងក្រោយអាចយោងទៅ types ខាងមុខបាន ប៉ុន្តែ types ខាងមុខ
នឹងមិនយោងទៅ types ខាងក្រោយឡើយ។

មានសំណុំតូចមួយនៃ built-in types ដែលមិនត្រូវបានរាយឈ្មោះដោយផ្ទាល់នៅក្នុង JSON៖

- ``void``
- ``int8_t``
- ``uint8_t``
- ``int16_t``
- ``uint16_t``
- ``int32_t``
- ``uint32_t``
- ``int64_t``
- ``uint64_t``
- ``size_t`` (``uint32_t`` នៅលើស្ថាបត្យកម្ម 32-bit និង ``uint64_t`` នៅលើស្ថាបត្យកម្ម 64-bit)
- ``char``
- ``char16_t``
- ``char32_t``
- ``wchar_t``
- ``float``
- ``double``

ទាំងនេះត្រូវគ្នាទៅនឹង C types ដែលសមមូលរបស់ពួកវា។

លើសពីនេះ types អាចរួមបញ្ចូល modifiers ដូចជា៖

- ``*`` (ឧ. ``int8_t*``) ដើម្បីបង្ហាញពី pointer ទៅកាន់ type នោះ
- ``const`` (ឧ. ``const int8_t*``) ដើម្បីបង្ហាញពី const type

Type នីមួយៗដែលកំណត់ក្នុងឯកសារ JSON ស្ថិតនៅក្នុង "kind" មួយក្នុងចំណោម 5៖

- ``enum``
- ``handle``
- ``alias``
- ``struct``
- ``function``

ដោយមិនគិតពី "kind" នោះទេ types ទាំងអស់អាចមាន keys ខាងក្រោម៖

- ``kind`` (ចាំបាច់)៖ "kind" របស់ type។
- ``name`` (ចាំបាច់)៖ ឈ្មោះរបស់ type ដែលអាចប្រើជា C identifier ត្រឹមត្រូវ។
- ``description``៖ Array នៃ strings ដែលរៀបរាប់ពី type ដែល string នីមួយៗគឺជាបន្ទាត់មួយនៃ
  ឯកសារ (ទម្រង់សម្រាប់ ``description`` នេះត្រូវបានប្រើនៅទូទាំងឯកសារ JSON)។
- ``deprecated``៖ Object ដែលមាន keys ផ្ទាល់ខ្លួនសម្រាប់កំណែ Godot ដែល type ត្រូវបានឈប់ប្រើ
  (``since``), សារពន្យល់ពីការឈប់ប្រើ (``message``) និងជាជម្រើសនូវអ្វីដែលត្រូវប្រើជំនួស
  (``replacement``)។

Enums
~~~~~

Enums គឺជាចំនួនគត់ 32-bit ដែលមានសំណុំនៃតម្លៃថេរដែលអាចកើតមាន។ ក្នុងភាសា C ពួកវាអាចត្រូវបានតំណាង
ជា ``enum``។

ពួកវាមាន keys ខាងក្រោម៖

- ``is_bitfield``៖ ប្រសិនបើពិត enum នេះគឺជា bitfield ដែលតម្លៃ enum អាចត្រូវបានធ្វើ bitwise OR ចូលគ្នា។
  តាមលំនាំដើមវាគឺជា false។
- ``values``៖ Array នៃតម្លៃថេរសម្រាប់ enum នេះ ដែលតម្លៃនីមួយៗមាន ``name``, ``value`` និង ``description``។

Enum គួរតែត្រូវបានតំណាងជា ``int32_t`` លុះត្រាតែ ``is_bitfield`` ជាពិត ក្នុងករណីនោះ ``uint32_t``
គួរតែត្រូវបានប្រើ។

ឧទាហរណ៍
++++++++

.. code-block:: json

    {
        "name": "GDExtensionInitializationLevel",
        "kind": "enum",
        "values": [
            {
                "name": "GDEXTENSION_INITIALIZATION_CORE",
                "value": 0
            },
            {
                "name": "GDEXTENSION_INITIALIZATION_SERVERS",
                "value": 1
            },
            {
                "name": "GDEXTENSION_INITIALIZATION_SCENE",
                "value": 2
            },
            {
                "name": "GDEXTENSION_INITIALIZATION_EDITOR",
                "value": 3
            },
            {
                "name": "GDEXTENSION_MAX_INITIALIZATION_LEVEL",
                "value": 4
            }
        ]
    }

Handles
~~~~~~~

Handles គឺជា pointers ទៅកាន់ opaque structs។ ក្នុងភាសា C ពួកវាអាចត្រូវបានតំណាងជា ``void *`` ឬ ``struct{} *``។

ពួកវាមាន keys ខាងក្រោម៖

- ``is_const``៖ ប្រសិនបើពិត handle type នេះត្រូវបានចាត់ទុកជា "const pointer" ដែលមានន័យថាទិន្នន័យខាងក្នុងរបស់វា
  នឹងមិនត្រូវបានផ្លាស់ប្តូរឡើយ។ តាមលំនាំដើមវាគឺជា false។
- ``is_uninitialized``៖ ប្រសិនបើពិត handle type នេះត្រូវបានចាត់ទុកថាចង្អុលទៅកាន់អង្គចងចាំដែលមិនទាន់បានចាប់ផ្តើម (uninitialized memory)
  (ដែលអាចត្រូវបានចាប់ផ្តើមដោយប្រើ interface functions)។ តាមលំនាំដើមវាគឺជា false។
- ``parent``៖ ឈ្មោះជម្រើសនៃ handle type ផ្សេងទៀត ប្រសិនបើ handle type នេះគឺជាកំណែ const ឬ uninitialized
  នៃ parent type។ នេះសមហេតុផលលុះត្រាតែ ``is_const`` ឬ ``is_uninitialized`` ជាពិត។

Handles មានទំហំស្មើនឹង pointers នៅលើស្ថាបត្យកម្មដែលបានផ្តល់ឱ្យ (ដូច្នេះ 64-bit នៅលើ x86_64 និង 32-bit នៅលើ x86_32
ជាឧទាហរណ៍)។

ឧទាហរណ៍
++++++++

.. code-block:: json

    {
        "name": "GDExtensionStringNamePtr",
        "kind": "handle"
    }

Aliases
~~~~~~~

Aliases គឺជាឈ្មោះជំនួសសម្រាប់ type មួយ។ ក្នុងភាសា C ពួកវាអាចត្រូវបានតំណាងជា ``typedef``។

ពួកវាមាន key បន្ថែមតែមួយគត់៖

- ``type``៖ Type ដែល alias គឺជាឈ្មោះជំនួសសម្រាប់វា។ វាអាចរួមបញ្ចូល modifiers ដូចដែលបានរៀបរាប់ខាងលើ។

ទាំងនេះគួរតែត្រូវបានតំណាងដោយប្រើ C type ដូចគ្នាទៅនឹង type ដែលពួកវាយោងទៅ។

ឧទាហរណ៍
++++++++

.. code-block:: json

    {
        "name": "GDExtensionInt",
        "kind": "alias",
        "type": "int64_t"
    }

Structs
~~~~~~~

Structs តំណាងឱ្យ C ``struct``\ s (ពោលគឺប្លុកនៃអង្គចងចាំដែលបង្កើតឡើងដោយសមាជិកដែលបានផ្តល់ឱ្យតាមលំដាប់) ហើយគួរតែ
អនុវត្តតាមវិធាន layout និង alignment ដូចគ្នាទាំងអស់ទៅនឹង C structs។

ពួកវាមាន key បន្ថែមតែមួយគត់៖

- ``members``៖ Array នៃ objects ដែលមាន ``name``, ``type`` (ដែលអាចរួមបញ្ចូល modifiers) និង
  ``description``។

ឧទាហរណ៍
++++++++

.. code-block:: json

    {
        "name": "GDExtensionCallError",
        "kind": "struct",
        "members": [
            {
                "name": "error",
                "type": "GDExtensionCallErrorType"
            },
            {
                "name": "argument",
                "type": "int32_t"
            },
            {
                "name": "expected",
                "type": "int32_t"
            }
        ]
    }

Functions
~~~~~~~~~

Functions តំណាងឱ្យប្រភេទ C function pointer ដែលមានបញ្ជីនៃ arguments និង return type ហើយគួរតែ
អនុវត្តតាមតម្រូវការទំហំ និង alignment ដូចគ្នាទៅនឹង C function pointers។

ពួកវាមានសមាជិកខាងក្រោម៖

- ``return_value``៖ Object ដែលមាន ``type`` (ដែលអាចរួមបញ្ចូល modifiers) និង ``description``។
  ប្រសិនបើ function មិនមានតម្លៃត្រឡប់ (return value) ទេ ផ្នែកនេះនឹងត្រូវបានលុបចោល។
- ``arguments`` (ចាំបាច់)៖ Array នៃ function arguments ដែលនីមួយៗមាន ``type`` (ដែលអាចរួមបញ្ចូល modifiers),
  ``name`` និង ``description``។


ឧទាហរណ៍
++++++++

.. code-block:: json

    {
        "name": "GDExtensionPtrConstructor",
        "kind": "function",
        "arguments": [
            {
                "name": "p_base",
                "type": "GDExtensionUninitializedTypePtr"
            },
            {
                "name": "p_args",
                "type": "const GDExtensionConstTypePtr*"
            }
        ]
    }

Interface
---------

ផ្នែក ``interface`` នៃឯកសារ JSON គឺជាបញ្ជីនៃ interface functions ដែលអាចផ្ទុកបាន
តាមរយៈ ``name`` ដោយប្រើ function pointer ``GDExtensionInterfaceGetProcAddress`` ដែលត្រូវបាន
បញ្ជូនទៅកាន់ GDExtensions ទាំងអស់នៅពេលពួកវាត្រូវបានផ្ទុក។

Interface functions មាន keys ដូចគ្នាមួយចំនួនទៅនឹង types រួមទាំង ``name`` (ចាំបាច់),
``deprecated`` និង ``description``។

ហើយពួកវាក៏មាន ``return_value`` និង ``arguments`` (ចាំបាច់) ដែលមានទម្រង់ដូចគ្នា
ទៅនឹង keys សមមូលនៅលើ function types (ដូចដែលបានរៀបរាប់ក្នុងផ្នែកមុន)។

មាន keys ពិសេសតែប៉ុន្មានប៉ុណ្ណោះ៖

- ``since`` (ចាំបាច់)៖ កំណែរបស់ Godot ដែលបានណែនាំ interface function នេះ។
- ``see``៖ Array នៃ strings ដែលពិពណ៌នាអំពីឯកសារយោងខាងក្រៅដែលមានព័ត៌មានបន្ថែម ឧទាហរណ៍
  ឈ្មោះនៃ classes ឬ functions នៅក្នុងកូដប្រភពរបស់ Godot ឬ URLs ដែលចង្អុលទៅកាន់ឯកសារណែនាំ។
- ``legacy_type_name``៖ ឈ្មោះចាស់ (legacy name) ដែលប្រើសម្រាប់ប្រភេទ function pointer នៅក្នុង header ដែលបង្កើត
  ដោយ Godot នៅពេលដែលឈ្មោះចាស់មិនត្រូវគ្នានឹងលំនាំដែលប្រើសម្រាប់ឈ្មោះ type ទាំងនេះ។ Field នេះ
  មានឡើងដើម្បីឱ្យយើងអាចបង្កើត header តាមរបៀបដែលឆបគ្នាជាមួយ
  header ពី Godot 4.5 ឬកំណែមុនៗប៉ុណ្ណោះ ហើយវាមិនគួរត្រូវបានប្រើទេ លុះត្រាតែអ្នកត្រូវការរក្សា
  ភាពឆបគ្នាជាមួយ header ចាស់ផងដែរ។

ឧទាហរណ៍
~~~~~~~

.. code-block:: json

    {
        "name": "get_godot_version",
        "arguments": [
            {
                "name": "r_godot_version",
                "type": "GDExtensionGodotVersion*",
                "description": [
                    "A pointer to the structure to write the version information into."
                ]
            }
        ],
        "description": [
            "Gets the Godot version that the GDExtension was loaded into."
        ],
        "since": "4.1",
        "deprecated": {
            "since": "4.5",
            "replace_with": "get_godot_version2"
        }
    }
