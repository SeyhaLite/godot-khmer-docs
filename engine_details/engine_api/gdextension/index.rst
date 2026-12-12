:allow_comments: False

.. _doc_gdextension:

ប្រព័ន្ធ GDExtension
====================

**GDExtension** គឺជាបច្ចេកវិទ្យាពិសេសរបស់ Godot ដែលអនុញ្ញាតឱ្យម៉ាស៊ីនធ្វើអន្តរកម្មជាមួយ
`shared libraries <https://en.wikipedia.org/wiki/Shared_library>`__ ដើម (native)
នៅពេលដំណើរការ (runtime)។ អ្នកអាចប្រើវាដើម្បីដំណើរការកូដដើមដោយមិនចាំបាច់ compile វាជាមួយម៉ាស៊ីនឡើយ។

.. note:: GDExtension *មិនមែន* ជាភាសា scripting ទេ ហើយក៏មិនមានទំនាក់ទំនងជាមួយ
          :ref:`GDScript <doc_gdscript>` ដែរ។

ផ្នែកនេះពិពណ៌នាអំពីរបៀបដែល GDExtension ដំណើរការ ហើយជាទូទៅត្រូវបានរៀបចំឡើងសម្រាប់អ្នកដែលចង់បង្កើត GDExtension ពីដំបូង
ឧទាហរណ៍ដើម្បីបង្កើត language bindings។ ប្រសិនបើអ្នកចង់ប្រើ language bindings ដែលមានស្រាប់ សូមយោងទៅលើអត្ថបទផ្សេងទៀតជំនួសវិញ
ដូចជាអត្ថបទអំពី :ref:`C++ (godot-cpp) <doc_godot_cpp>` ឬអត្ថបទមួយក្នុងចំណោម
:ref:`bindings ដែលបង្កើតដោយសហគមន៍ <doc_what_is_gdnative_third_party_bindings>`។

.. toctree::
   :maxdepth: 1
   :name: toc-tutorials-gdextension

   what_is_gdextension
   gdextension_file
   gdextension_interface_json_file
   gdextension_c_example
