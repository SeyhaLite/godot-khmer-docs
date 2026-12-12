.. _doc_about_godot_cpp:

អំពី godot-cpp
==============

`godot-cpp <https://github.com/godotengine/godot-cpp>`__ គឺជា C++ GDExtension bindings ផ្លូវការ
ដែលត្រូវបានថែទាំជាផ្នែកមួយនៃគម្រោង Godot។

godot-cpp ត្រូវបានបង្កើតឡើងដោយប្រើ :ref:`ប្រព័ន្ធ GDExtension <doc_gdextension>` ដែលអនុញ្ញាតឱ្យចូលប្រើ Godot
តាមរបៀបស្ទើរតែដូចគ្នាទៅនឹង :ref:`modules <doc_custom_modules_in_cpp>` ដែរ៖ `កូដរបស់ engine <https://github.com/godotengine/godot>`__ ជាច្រើន
អាចត្រូវបានប្រើប្រាស់នៅក្នុងគម្រោង godot-cpp របស់អ្នកស្ទើរតែដូចដើមទាំងស្រុង។

ជាពិសេស godot-cpp អាចចូលប្រើមុខងារទាំងអស់ដែល :ref:`GDScript <doc_gdscript>` និង :ref:`C# <doc_c_sharp>`
មាន ព្រមទាំងអាចចូលប្រើមុខងារបន្ថែមមួយចំនួនទៀតសម្រាប់ការចូលប្រើទិន្នន័យកម្រិតទាបបានលឿន ឬការរួមបញ្ចូលកាន់តែស៊ីជម្រៅជាមួយ Godot។

ភាពខុសគ្នារវាង godot-cpp និង C++ modules
----------------------------------------

អ្នកអាចប្រើទាំង `godot-cpp <https://github.com/godotengine/godot-cpp>`__
និង :ref:`C++ modules <doc_custom_modules_in_cpp>` ដើម្បីដំណើរការកូដ C ឬ C++ នៅក្នុងគម្រោង Godot។

ទាំងពីរនេះក៏អនុញ្ញាតឱ្យអ្នករួមបញ្ចូលបណ្ណាល័យភាគីទីបីទៅក្នុង Godot ផងដែរ។ ជម្រើសមួយណាដែលអ្នកគួរជ្រើសរើស
គឺអាស្រ័យលើតម្រូវការរបស់អ្នក។

គុណសម្បត្តិរបស់ godot-cpp
~~~~~~~~~~~~~~~~~~~~~~~~~~

មិនដូច modules ទេ godot-cpp (និង GDExtensions ជាទូទៅ) មិនតម្រូវឱ្យមានការ compile កូដប្រភព (source code)
របស់ engine ឡើយ ដែលធ្វើឱ្យការចែកចាយស្នាដៃរបស់អ្នកកាន់តែងាយស្រួល។
វាផ្តល់ឱ្យអ្នកនូវការចូលប្រើ API ភាគច្រើនដែលមានសម្រាប់ GDScript និង C# ដែលអនុញ្ញាតឱ្យអ្នកសរសេរតក្កវិជ្ជាហ្គេម
ដោយមានការគ្រប់គ្រងពេញលេញលើដំណើរការ (performance)។ វាល្អបំផុតប្រសិនបើអ្នកត្រូវការកូដដែលមានដំណើរការខ្ពស់
ហើយចង់ចែកចាយជា add-on នៅក្នុង :ref:`Asset Store <doc_what_is_asset_store>`។

លើសពីនេះ៖

- អ្នកអាចប្រើបណ្ណាល័យ godot-cpp ដែលបាន compile រួចដូចគ្នា ទាំងនៅក្នុង editor និងគម្រោងដែលបាន export។
  ចំពោះ C++ modules អ្នកត្រូវ recompile រាល់ export templates ទាំងអស់ដែលអ្នកគ្រោងនឹងប្រើ
  ប្រសិនបើអ្នកត្រូវការមុខងាររបស់វានៅពេល runtime។
- godot-cpp តម្រូវឱ្យអ្នក compile តែបណ្ណាល័យរបស់អ្នកប៉ុណ្ណោះ មិនមែន engine ទាំងមូលទេ។
  នេះខុសពី C++ modules ដែលត្រូវបាន compile ភ្ជាប់ជាមួយ engine ដោយផ្ទាល់ (statically compiled)។
  រាល់ពេលដែលអ្នកផ្លាស់ប្តូរ module អ្នកត្រូវ recompile engine ឡើងវិញ។ ទោះបីជាប្រើ incremental builds ក៏ដោយ
  ដំណើរការនេះនៅតែយឺតជាងការប្រើ godot-cpp។

គុណសម្បត្តិរបស់ C++ modules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

យើងសូមណែនាំឱ្យប្រើ :ref:`C++ modules <doc_custom_modules_in_cpp>` ក្នុងករណីដែល
godot-cpp (ឬប្រព័ន្ធ GDExtension ផ្សេងទៀត) មិនគ្រប់គ្រាន់៖

- C++ modules ផ្តល់នូវការរួមបញ្ចូលកាន់តែស៊ីជម្រៅទៅក្នុង engine។ ការចូលប្រើរបស់ GDExtension
  មិនជ្រៅដូច static modules ឡើយ។
- អ្នកអាចប្រើ C++ modules ដើម្បីផ្តល់មុខងារបន្ថែមនៅក្នុងគម្រោង ដោយមិនចាំបាច់ភ្ជាប់ឯកសារ native library
  ទៅជាមួយឡើយ។ ចំណុចនេះក៏អនុវត្តចំពោះគម្រោងដែលបាន export ផងដែរ។

.. note::

    ប្រសិនបើអ្នកសង្កេតឃើញថាមានប្រព័ន្ធជាក់លាក់ណាមួយមិនអាចចូលប្រើបានតាមរយៈ godot-cpp
    ប៉ុន្តែអាចចូលប្រើបានតាមរយៈ custom modules សូមបើក issue នៅលើ
    `ឃ្លាំង godot-cpp <https://github.com/godotengine/godot-cpp>`__
    ដើម្បីពិភាក្សាអំពីជម្រើសនៃការអនុវត្តសម្រាប់បង្ហាញមុខងារដែលខ្វះខាតនោះ។

.. _doc_what_is_gdextension_version_compatibility:

ភាពឆបគ្នានៃកំណែ (Version compatibility)
----------------------------------------

GDExtensions ដែលផ្តោតលើកំណែមុនរបស់ Godot គួរតែដំណើរការនៅក្នុងកំណែតូចៗ (minor versions) បន្ទាប់បាន
ប៉ុន្តែមិនអាចដំណើរការបញ្ច្រាសវិញបានទេ។ ឧទាហរណ៍ GDExtension ដែលផ្តោតលើ Godot 4.2
គួរតែដំណើរការបានយ៉ាងល្អនៅក្នុង Godot 4.3 ប៉ុន្តែមួយដែលផ្តោតលើ Godot 4.3 នឹងមិនដំណើរការនៅក្នុង Godot 4.2 ឡើយ។

ដោយហេតុផលនេះ នៅពេលបង្កើត GDExtensions អ្នកប្រហែលជាចង់ផ្តោតលើកំណែទាបបំផុតរបស់ Godot
ដែលមានមុខងារដែលអ្នកត្រូវការ *មិនមែន* កំណែថ្មីបំផុតរបស់ Godot នោះទេ។ វិធីនេះអាចជួយសន្សំសំចៃអ្នក
ពីការបង្កើត builds ច្រើនសម្រាប់កំណែផ្សេងៗគ្នារបស់ Godot។

មានករណីលើកលែងមួយចំពោះចំណុចនេះ៖ extensions ដែលផ្តោតលើ Godot 4.0 នឹង **មិន** ដំណើរការជាមួយ
Godot 4.1 និងកំណែក្រោយៗឡើយ (សូមមើល :ref:`updating_your_gdextension_for_godot_4_1`)។

GDExtensions ក៏ឆបគ្នាតែជាមួយ engine builds ដែលប្រើកម្រិតភាពជាក់លាក់ floating-point ដូចគ្នានឹង
កម្រិតដែល extension ត្រូវបាន compile ប៉ុណ្ណោះ។ នេះមានន័យថា ប្រសិនបើអ្នកប្រើ engine build ដែលមាន
double-precision floats នោះ extension ក៏ត្រូវតែ compile សម្រាប់ double-precision floats ផងដែរ
ហើយត្រូវប្រើឯកសារ ``extension_api.json`` ដែលបង្កើតដោយ custom engine build របស់អ្នក។ សូមមើល
:ref:`doc_large_world_coordinates` សម្រាប់ព័ត៌មានលម្អិត។

និយាយជាទូទៅ ប្រសិនបើអ្នកបង្កើតកំណែផ្ទាល់ខ្លួនរបស់ Godot អ្នកគួរតែបង្កើត ``extension_api.json``
ចេញពីវាសម្រាប់ GDExtensions របស់អ្នក ព្រោះវាអាចមានភាពខុសគ្នាខ្លះពី Godot builds ផ្លូវការ។
អ្នកអាចស្វែងយល់បន្ថែមអំពីដំណើរការនៃការប្រើប្រាស់ឯកសារ ``extension_api.json`` ផ្ទាល់ខ្លួននៅក្នុង
:ref:`ផ្នែកប្រព័ន្ធស្ថាបនា <doc_godot_cpp_build_system>`។
