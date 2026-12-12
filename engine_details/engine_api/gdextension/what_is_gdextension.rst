.. _doc_what_is_gdextension:

តើ GDExtension ជាអ្វី?
======================

**GDExtension** គឺជាបច្ចេកវិទ្យាពិសេសរបស់ Godot ដែលអនុញ្ញាតឱ្យម៉ាស៊ីនធ្វើអន្តរកម្មជាមួយ
`shared libraries <https://en.wikipedia.org/wiki/Shared_library>`__ ដើម (native)
នៅពេលដំណើរការ (runtime)។ អ្នកអាចប្រើវាដើម្បីដំណើរការកូដដើមដោយមិនចាំបាច់ compile វាជាមួយម៉ាស៊ីនឡើយ។

មានវិធីសាស្ត្រចម្បងចំនួនបីដែលអាចសម្រេចការងារនេះបាន៖

* ``gdextension_interface.h``៖ សំណុំនៃអនុគមន៍ C ដែល Godot និង GDExtension អាចប្រើដើម្បីទំនាក់ទំនងគ្នា។
* ``extension_api.json``៖ បញ្ជីនៃអនុគមន៍ C ដែលត្រូវបានបង្ហាញចេញពី Godot APIs (:ref:`មុខងារស្នូល <doc_scripting_core_features>`)។
* :ref:`*.gdextension <doc_gdextension_file>`៖ ទម្រង់ឯកសារដែល Godot អានដើម្បីផ្ទុក (load) GDExtension។

មនុស្សភាគច្រើនបង្កើត GDExtensions ដោយប្រើ language binding ដែលមានស្រាប់ ដូចជា :ref:`godot-cpp (សម្រាប់ C++) <doc_godot_cpp>`
ឬមួយក្នុងចំណោម :ref:`bindings ដែលបង្កើតដោយសហគមន៍ <doc_what_is_gdnative_third_party_bindings>`។

ភាពឆបគ្នានៃកំណែ
----------------

សូមមើល :ref:`ភាពឆបគ្នានៃកំណែ godot-cpp <doc_what_is_gdextension_version_compatibility>` ដែលអនុវត្តចំពោះ GDExtensions ទាំងអស់។
