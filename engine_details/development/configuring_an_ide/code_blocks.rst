.. _doc_configuring_an_ide_code_blocks:

Code::Blocks
============

`Code::Blocks <https://codeblocks.org/>`_ គឺជា IDE ឆ្លងប្រព័ន្ធប្រតិបត្តិការ ប្រភពបើកចំហ និងឥតគិតថ្លៃ។

ការបង្កើតគម្រោងថ្មី
-------------------

ពីអេក្រង់មេរបស់ Code::Blocks សូមចុច **Create a new project** ឬជ្រើសរើស **File > New > Project...**។

.. figure:: img/code_blocks_file_new_project.png
   :figclass: figure-w480
   :align: center

នៅក្នុងផ្ទាំង **New from template** ពី **Projects** សូមជ្រើសរើស **Empty project** ហើយចុច **Go**។

.. figure:: img/code_blocks_new_empty_project.png
   :figclass: figure-w480
   :align: center

ចុច Next ដើម្បីឆ្លងកាត់ផ្ទាំងស្វាគមន៍ទៅកាន់កម្មវិធីជំនួយបង្កើតគម្រោងទទេថ្មី។

.. figure:: img/code_blocks_wizard_welcome.png
   :figclass: figure-w480
   :align: center

ឯកសារគម្រោងគួរតែត្រូវបានបង្កើតនៅក្នុងថតឫសនៃថតគម្រោងដែលបានក្លូន។ ដើម្បីសម្រេចបាននូវចំណុចនេះ ជាដំបូងត្រូវប្រាកដថា **Project title** ដូចគ្នានឹងឈ្មោះថតដែល Godot ត្រូវបានក្លូនចូល។ លុះត្រាតែអ្នកបានក្លូនគម្រោងចូលទៅក្នុងថតដែលមានឈ្មោះផ្សេង ឈ្មោះនេះនឹងជា ``godot``។

ទីពីរ ត្រូវប្រាកដថា **Folder to create project in** គឺជាថតដែលអ្នកបានដំណើរការពាក្យបញ្ជា Git clone មិនមែនថតគម្រោង ``godot`` ទេ។ បញ្ជាក់ថាប្រអប់ **Resulting filename** នឹងបង្កើតឯកសារគម្រោងនៅក្នុងថតឫសនៃថតគម្រោងដែលបានក្លូន។

.. figure:: img/code_blocks_project_title_and_location.png
   :figclass: figure-w480
   :align: center

ការកំណត់កម្មវិធីចងក្រង និងការកំណត់រចនាសម្ព័ន្ធត្រូវបានគ្រប់គ្រងតាមរយៈ **SCons** ហើយនឹងត្រូវបានកំណត់រចនាសម្ព័ន្ធនៅពេលក្រោយ។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកគួរតែដោះធីកជម្រើស **Create "Release" configuration** ដើម្បីឱ្យមានតែ build target មួយប៉ុណ្ណោះត្រូវបានបង្កើត មុនពេលចុច **Finish**។

.. figure:: img/code_blocks_compiler_and_configuration.png
   :figclass: figure-w480
   :align: center

ការកំណត់រចនាសម្ព័ន្ធការបង្កើត
-----------------------------

ជំហានដំបូងគឺត្រូវផ្លាស់ប្តូរលក្ខណសម្បត្តិគម្រោង។ ចុចកណ្ដុរស្ដាំលើគម្រោងថ្មី ហើយជ្រើសរើស **Properties...**។

.. figure:: img/code_blocks_open_properties.png
   :figclass: figure-w480
   :align: center

ធីកលក្ខណសម្បត្តិ **This is a custom Makefile**។ ចុច OK ដើម្បីរក្សាទុកការផ្លាស់ប្តូរ។

.. figure:: img/code_blocks_project_properties.png
   :figclass: figure-w480
   :align: center

ជំហានបន្ទាប់គឺត្រូវផ្លាស់ប្តូរជម្រើសការបង្កើត។ ចុចកណ្ដុរស្ដាំលើគម្រោងថ្មី ហើយជ្រើសរើស **Build Options...**។

.. figure:: img/code_blocks_open_build_options.png
   :figclass: figure-w480
   :align: center

ជ្រើសរើសផ្ទាំង **"Make" commands** ហើយលុបពាក្យបញ្ជាដែលមានស្រាប់ទាំងអស់សម្រាប់ build targets ទាំងអស់។ សម្រាប់ build target នីមួយៗ សូមបញ្ចូលពាក្យបញ្ជា **SCons** សម្រាប់បង្កើតកំណែដែលចង់បាននៅក្នុងប្រអប់ **Build project/target**។ យ៉ាងហោចណាស់គឺ ``scons``។ សម្រាប់ព័ត៌មានលម្អិតអំពីជម្រើសបង្កើត **SCons** សូមមើល :ref:`doc_introduction_to_the_buildsystem`។ វាក៏មានប្រយោជន៍ផងដែរក្នុងការបន្ថែមពាក្យបញ្ជា ``scons --clean`` នៅក្នុងប្រអប់ **Clean project/target** ទៅក្នុងពាក្យបញ្ជាលំនាំដើមរបស់គម្រោង។

ប្រសិនបើអ្នកកំពុងប្រើ Windows ពាក្យបញ្ជាទាំងអស់ត្រូវតែមាន ``cmd /c`` នៅខាងមុខដើម្បីចាប់ផ្ដើមកម្មវិធីបកប្រែពាក្យបញ្ជា។

.. figure:: img/code_blocks_scons_minimum.png
   :figclass: figure-w480
   :align: center

.. figure:: img/code_blocks_scons_clean.png
   :figclass: figure-w480
   :align: center

ឧទាហរណ៍លើ Windows៖

.. figure:: img/code_blocks_scons_windows.png
   :figclass: figure-w480
   :align: center

ឥឡូវនេះ Code::Blocks គួរតែត្រូវបានកំណត់រចនាសម្ព័ន្ធដើម្បីបង្កើត Godot ហើយ ដូច្នេះសូមជ្រើសរើស **Build > Build** ចុចប៊ូតុងរូបស្ពឺ ឬចុច :kbd:`Ctrl + F9`។

ការកំណត់រចនាសម្ព័ន្ធការដំណើរការ
---------------------------------

នៅពេលដែល **SCons** បានបង្កើតគោលដៅដែលចង់បានដោយជោគជ័យ សូមបើក **Properties...** របស់គម្រោងឡើងវិញ ហើយជ្រើសរើសផ្ទាំង **Build targets**។ នៅក្នុងប្រអប់ **Output filename** សូមរកមើលថត ``bin`` ហើយជ្រើសរើសឯកសារដែលបានចងក្រង។

ដោះធីកជម្រើស **Auto-generate filename prefix** និង **Auto-generate filename extension**។

.. figure:: img/code_blocks_build_targets.png
   :figclass: figure-w480
   :align: center

ឥឡូវនេះ Code::Blocks គួរតែត្រូវបានកំណត់រចនាសម្ព័ន្ធដើម្បីដំណើរការឯកសារប្រតិបត្តិ Godot ដែលបានចងក្រងរបស់អ្នកហើយ ដូច្នេះសូមជ្រើសរើស **Build > Run** ចុចប៊ូតុងព្រួញពណ៌បៃតង ឬចុច :kbd:`Ctrl + F10`។

មានចំណុចបន្ថែមពីរទៀតដែលគួរកត់សម្គាល់។ ទីមួយ ប្រសិនបើចាំបាច់ ប្រអប់ **Execution working dir** អាចប្រើដើម្បីសាកល្បងគម្រោងជាក់លាក់ ដោយកំណត់វាទៅកាន់ថតដែលមានឯកសារ ``project.godot``។ ទីពីរ ផ្ទាំង **Build targets** អាចប្រើដើម្បីបន្ថែម និងលុប build targets សម្រាប់ធ្វើការជាមួយ និងបង្កើតកំណែផ្សេងៗគ្នា។

ការបន្ថែមឯកសារទៅក្នុងគម្រោង
-----------------------------

ដើម្បីបន្ថែមឯកសារកូដ Godot ទាំងអស់ទៅក្នុងគម្រោង សូមចុចកណ្ដុរស្ដាំលើគម្រោងថ្មី ហើយជ្រើសរើស **Add files recursively...**។

.. figure:: img/code_blocks_add_files_recursively.png
   :figclass: figure-w480
   :align: center

វាគួរតែជ្រើសរើសថតគម្រោងដោយស្វ័យប្រវត្តិ ដូច្នេះគ្រាន់តែចុច **Open**។ តាមលំនាំដើម ឯកសារកូដទាំងអស់ត្រូវបានរួមបញ្ចូល ដូច្នេះគ្រាន់តែចុច **OK**។

.. figure:: img/code_blocks_select_files.png
   :figclass: figure-w480
   :align: center

ការកំណត់រចនាសម្ព័ន្ធរចនាប័ទ្មកូដ
----------------------------------

មុនពេលកែសម្រួលឯកសារណាមួយ សូមចងចាំថាកូដទាំងអស់ត្រូវតែអនុលោមតាម `គោលការណ៍ណែនាំរចនាប័ទ្មកូដ <https://contributing.godotengine.org/en/latest/development/engine/cpp_usage_guidelines.html>`__។ ភាពខុសគ្នាដ៏សំខាន់មួយជាមួយ Godot គឺការប្រើប្រាស់ tabs សម្រាប់ការចូលបន្ទាត់ (indents)។ ដូច្នេះ ការកំណត់លំនាំដើមសំខាន់របស់កម្មវិធីកែសម្រួលដែលត្រូវផ្លាស់ប្តូរនៅក្នុង Code::Blocks គឺការបើកដំណើរការ tabs សម្រាប់ការចូលបន្ទាត់។ ការកំណត់នេះអាចរកបានដោយជ្រើសរើស **Settings > Editor**។

.. figure:: img/code_blocks_update_editor_settings.png
   :figclass: figure-w480
   :align: center

នៅក្រោម **General Settings** នៅលើផ្ទាំង **Editor Settings** នៅក្រោម **Tab Options** សូមធីក **Use TAB character**។

.. figure:: img/code_block_use_tab_character.png
   :figclass: figure-w480
   :align: center

រួចរាល់ហើយ។ អ្នកត្រៀមខ្លួនរួចជាស្រេចដើម្បីចាប់ផ្ដើមរួមចំណែកដល់ Godot ដោយប្រើ Code::Blocks IDE។ កុំភ្លេចរក្សាទុកឯកសារគម្រោង និង **Workspace**។ ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង `ប៉ុស្តិ៍សហគមន៍ណាមួយរបស់ Godot <https://godotengine.org/community>`__។
