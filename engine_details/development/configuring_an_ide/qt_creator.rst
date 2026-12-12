.. _doc_configuring_an_ide_qtcreator:

Qt Creator
==========

`Qt Creator <https://doc.qt.io/qtcreator/index.html>`_ គឺជា IDE ប្រភពបើកចំហ និងឥតគិតថ្លៃសម្រាប់ប្រព័ន្ធប្រតិបត្តិការកុំព្យូទ័រទាំងអស់។

ការនាំចូលគម្រោង
---------------

- ពីអេក្រង់មេរបស់ Qt Creator សូមជ្រើសរើស **New Project > Import Project > Import Existing Project**។

.. figure:: img/qtcreator-new-project.png
   :figclass: figure-w480
   :align: center

- នៅក្រោម **Location** សូមជ្រើសរើសថតឫសរបស់ Godot។

.. figure:: img/qtcreator-set-project-path.png
   :figclass: figure-w480
   :align: center

- បន្ទាប់មក អ្នកអាចជ្រើសរើសថត និងឯកសារណាខ្លះដែលនឹងបង្ហាញក្នុងគម្រោង។
  ខណៈពេលដែលឯកសារ C/C++ ត្រូវបានបន្ថែមដោយស្វ័យប្រវត្តិ ផ្នែកបន្ថែមផ្សេងទៀតក៏អាចមានប្រយោជន៍ផងដែរ៖
  ``*.glsl`` សម្រាប់ឯកសារ shader, ``*.py`` សម្រាប់ឯកសារ buildsystem,
  ``*.java`` សម្រាប់ការអភិវឌ្ឍប្រព័ន្ធប្រតិបត្តិការ Android, ``*.mm`` សម្រាប់ការអភិវឌ្ឍប្រព័ន្ធប្រតិបត្តិការ macOS។

.. figure:: img/qtcreator-apply-import-filter.png
   :figclass: figure-w480
   :align: center

.. note:: អ្នកអាចផ្លាស់ប្តូរការកំណត់រចនាសម្ព័ន្ធនេះនៅពេលក្រោយដោយចុចកណ្ដុរស្ដាំលើគម្រោងរបស់អ្នក
          ហើយជ្រើសរើសជម្រើស **Edit Files...**។

          .. figure:: img/qtcreator-edit-files-menu.png
            :figclass: figure-w480
            :align: center


- បញ្ចប់ការនាំចូល។
- បើកឯកសារ ``project_name.includes`` ហើយបន្ថែមបន្ទាត់មួយដែលមាន ``.`` ទៅក្នុងវា
  ដើម្បីបើកដំណើរការការបំពេញកូដដោយស្វ័យប្រវត្តិឱ្យបានត្រឹមត្រូវ។

.. figure:: img/qtcreator-project-name-includes.png
   :figclass: figure-w480
   :align: center

- ពីម៉ឺនុយខាងឆ្វេង សូមជ្រើសរើស **Projects** ហើយបើកផ្ទាំង **Build**។
- លុបជំហានបង្កើត ``make`` ដែលបានកំណត់ជាមុនចោល។

.. figure:: img/qtcreator-projects-build.png
   :figclass: figure-w480
   :align: center

- ចុច **Add Build Step > Custom Process Step** ដើម្បីបន្ថែមជំហានបង្កើតថ្មីមួយ
  ជាមួយការកំណត់ខាងក្រោម៖

  +-----------+--------------------------------------------------------------------------------+
  | Command   | **scons**                                                                      |
  +-----------+--------------------------------------------------------------------------------+
  | Arguments | សូមមើល :ref:`doc_introduction_to_the_buildsystem` សម្រាប់បញ្ជីអាគុយម៉ង់ពេញលេញ។ |
  +-----------+--------------------------------------------------------------------------------+

.. figure:: img/qtcreator-set-scons-command.webp
   :figclass: figure-w480
   :align: center

.. note:: ប្រសិនបើការបង្កើតបរាជ័យដោយមានសារ ``Could not start process "scons"`` វាអាចមានន័យថា ``scons``
          មិនស្ថិតនៅក្នុងអថេរបរិស្ថាន ``PATH`` របស់អ្នកទេ។ ក្នុងករណីនេះ អ្នកនឹងត្រូវបញ្ជាក់ផ្លូវពេញលេញទៅកាន់ឯកសារប្រតិបត្តិ SCons។

ការបំបាត់កំហុសគម្រោង
--------------------

- ពីម៉ឺនុយខាងឆ្វេង សូមជ្រើសរើស **Projects** ហើយបើកផ្ទាំង **Run**។
- នៅក្រោម **Executable** សូមបញ្ជាក់ផ្លូវទៅកាន់ឯកសារប្រតិបត្តិរបស់អ្នកដែលមានទីតាំងនៅក្នុង
  ថត ``<Godot root directory>/bin``។ ឈ្មោះអាស្រ័យលើការកំណត់រចនាសម្ព័ន្ធបង្កើតរបស់អ្នក
  ឧទាហរណ៍ ``godot.linuxbsd.editor.dev.x86_64`` សម្រាប់ប្រព័ន្ធប្រតិបត្តិការ LinuxBSD 64-bit ដែលមាន
  ``platform=editor`` និង ``dev_build=yes``។
  អ្នកអាចប្រើ ``%{buildDir}`` ដើម្បីយោងទៅថតឫសរបស់គម្រោង ឧទាហរណ៍ ``%{buildDir}/bin/godot.linuxbsd.editor.dev.x86_64``។
- ប្រសិនបើអ្នកចង់ដំណើរការគម្រោងជាក់លាក់មួយ សូមបញ្ជាក់ថតឫសរបស់វានៅក្រោម **Working directory**។
- ប្រសិនបើអ្នកចង់ដំណើរការកម្មវិធីកែសម្រួល សូមបន្ថែម ``-e`` ទៅក្នុងប្រអប់ **Command line arguments**។

.. figure:: img/qtcreator-run-command.png
   :figclass: figure-w480
   :align: center

ដើម្បីស្វែងយល់បន្ថែមអំពីអាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា សូមមើល
:ref:`មេរៀនបន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>`។

ការកំណត់រចនាសម្ព័ន្ធរចនាប័ទ្មកូដ
----------------------------------

អ្នកអភិវឌ្ឍន៍ត្រូវតែអនុវត្តតាម `រចនាប័ទ្មកូដ <https://contributing.godotengine.org/en/latest/development/engine/cpp_usage_guidelines.html>`__ របស់គម្រោង
ហើយ IDE គួរតែជួយពួកគេឱ្យអនុវត្តតាម។

- បើក **Preferences > C++ > Code Style**។
- កំណត់ **Formatting mode** ទៅជា **Full formatting** ដើម្បីណែនាំ Qt Creator ឱ្យប្រើឯកសារ ``.clang-format`` ដែលផ្តល់ជូននៅក្នុងថតឫសរបស់ Godot៖

.. figure:: img/qtcreator-options-cpp.webp
   :figclass: figure-w480
   :align: center

- បញ្ជាក់ពេលដែលអ្នកចង់ឱ្យ ``clang-format`` ដំណើរការ (ពេលកំពុងវាយ ឬពេលអ្នករក្សាទុកឯកសារ)។ យ៉ាងហោចណាស់ វាត្រូវបានណែនាំឱ្យបើកដំណើរការការរៀបចំទម្រង់នៅពេលរក្សាទុក។

ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង
`ប៉ុស្តិ៍សហគមន៍ណាមួយរបស់ Godot <https://godotengine.org/community>`__។
