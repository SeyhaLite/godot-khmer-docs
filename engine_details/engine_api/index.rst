:allow_comments: False

.. _doc_engine_module_api:

API សម្រាប់ពង្រីកម៉ាស៊ីន
========================

ផ្នែកនេះណែនាំអំពីវិធីផ្សេងៗដែលអ្នកអាចពង្រីកម៉ាស៊ីន Godot ដោយប្រើកូដ C++។
អ្នកអាចប្រើប្រាស់ API ទាំងនេះដោយបង្កើត :ref:`ម៉ូឌុល <doc_custom_modules_in_cpp>`។
សូមចំណាំថា អ្នកអាចកែប្រែម៉ាស៊ីនតាមវិធីជាច្រើនទៀតលើសពីអ្វីដែលបានបង្ហាញនៅទីនេះ — ផ្នែកនេះគ្រាន់តែបង្ហាញនូវ
ជម្រើសមួយចំនួននៃវិធីសាស្ត្រទូទៅ និងមានប្រយោជន៍សម្រាប់អនុវត្តវាប៉ុណ្ណោះ។

ម្យ៉ាងវិញទៀត មុខងារមួយចំនួនដែលបានបង្ហាញនៅទីនេះ ក៏មានផ្តល់ជូនតាមរយៈ
API របស់ :ref:`GDExtension <doc_what_is_gdextension>` ផងដែរ។
អ្នកអាចប្រើពួកវាជាភាសា C++ ដោយបង្កើត GDExtension ដែលផ្អែកលើ :ref:`godot-cpp <doc_about_godot_cpp>`
ឬប្រើជាមួយ :ref:`ការអនុវត្ត GDExtension ដែលបង្កើតដោយសហគមន៍ <doc_scripting_languages>` ណាមួយក៏បាន។
ទោះជាយ៉ាងណាក៏ដោយ សូមចំណាំថា ទិដ្ឋភាពមួយចំនួននៃកូដ ឬរចនាសម្ព័ន្ធថតឯកសារអាចមានភាពខុសគ្នានៅក្នុង GDExtension បើប្រៀបធៀបទៅនឹង API របស់ម៉ូឌុល។

.. toctree::
   :maxdepth: 1
   :name: toc-devel-cpp-source-advanced

   custom_modules_in_cpp
   vendor_runtime_module
   gdextension/index
   binding_to_external_libraries
   custom_resource_format_loaders
   custom_audiostreams
   custom_platform_ports
