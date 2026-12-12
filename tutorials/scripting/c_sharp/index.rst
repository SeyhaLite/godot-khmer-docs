:allow_comments: False

.. _doc_c_sharp:

C#/.NET
=======

C# គឺជាភាសាសរសេរកម្មវិធីកម្រិតខ្ពស់ដែលបង្កើតឡើងដោយ Microsoft។ Godot គាំទ្រ
C# ជាជម្រើសមួយសម្រាប់ភាសាស្គ្រីប រួមជាមួយនឹង :ref:`GDScript <doc_gdscript>` ផ្ទាល់របស់ Godot។

កម្មវិធី Godot ស្តង់ដារមិនមានការគាំទ្រ C# ជាស្រេចនោះទេ។ ផ្ទុយទៅវិញ
ដើម្បីបើកដំណើរការការគាំទ្រ C# សម្រាប់គម្រោងរបស់អ្នក អ្នកត្រូវ `ទាញយកកំណែ .NET <https://godotengine.org/download/>`_
របស់កម្មវិធីកែសម្រួល (editor) ពីគេហទំព័រ Godot។

.. toctree::
   :maxdepth: 1
   :name: toc-learn-scripting-C#

   c_sharp_basics
   c_sharp_features
   c_sharp_style_guide
   diagnostics/index

Godot API សម្រាប់ C#
--------------------

ក្នុងនាមជាម៉ាស៊ីនហ្គេមគោលបំណងទូទៅ Godot ផ្តល់ជូននូវមុខងារកម្រិតខ្ពស់មួយចំនួនជាផ្នែកមួយនៃ
API របស់វា។ អត្ថបទខាងក្រោមពន្យល់ពីរបៀបដែលមុខងារទាំងនេះរួមបញ្ចូលទៅក្នុង C# និងរបៀបដែល
C# API អាចខុសគ្នាពី GDScript។

.. toctree::
   :maxdepth: 1
   :name: toc-learn-scripting-C#-differences

   c_sharp_differences
   c_sharp_collections
   c_sharp_variant
   c_sharp_signals
   c_sharp_exports
   c_sharp_global_classes

.. _doc_c_sharp_platforms:

ការគាំទ្រវេទិកាសម្រាប់ C#
-------------------------

.. seealso::

    សូមមើល :ref:`doc_system_requirements` សម្រាប់តម្រូវការផ្នែករឹង (hardware) និងកំណែកម្មវិធី (software)
    សម្រាប់ម៉ាស៊ីនហ្គេម Godot។

.. note::

    ដោយសារគម្រោង C# ប្រើប្រាស់ .NET runtime សូមពិនិត្យមើលតម្រូវការប្រព័ន្ធផងដែរ
    សម្រាប់កំណែ .NET ដែលអ្នកនឹងប្រើ។
    សូមមើល `ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ <https://github.com/dotnet/core/tree/main/release-notes#supported-os>`_។

ចាប់តាំងពី Godot 4.2 មក គម្រោងដែលសរសេរជា C# គាំទ្រវេទិកាកុំព្យូទ័រលើតុទាំងអស់ (Windows, Linux,
និង macOS) ក៏ដូចជា Android និង iOS ផងដែរ។

បច្ចុប្បន្ន ការគាំទ្រ Android គឺស្ថិតក្នុងដំណាក់កាលសាកល្បង (experimental)។

បច្ចុប្បន្ន ការគាំទ្រ iOS គឺស្ថិតក្នុងដំណាក់កាលសាកល្បង និងមានដែនកំណត់មួយចំនួន។

- គំរូនាំចេញផ្លូវការ (official export templates) សម្រាប់កម្មវិធីក្លែងធ្វើ iOS គាំទ្រតែស្ថាបត្យកម្ម ``x64`` ប៉ុណ្ណោះ។

- ការនាំចេញទៅ iOS អាចធ្វើបានតែពីឧបករណ៍ macOS ប៉ុណ្ណោះ។

បច្ចុប្បន្ន គម្រោងដែលសរសេរជា C# មិនអាចនាំចេញទៅវេទិកាគេហទំព័រ (web) បានទេ។ ដើម្បីប្រើ C#
នៅលើវេទិកានោះ សូមពិចារណាប្រើ Godot 3 ជំនួសវិញ។
