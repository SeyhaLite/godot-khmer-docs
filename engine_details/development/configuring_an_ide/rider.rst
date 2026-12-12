.. _doc_configuring_an_ide_rider:

JetBrains Rider
===============

`JetBrains Rider <https://www.jetbrains.com/rider/>`_ គឺជា IDE ពាណិជ្ជកម្មរបស់
`JetBrains <https://www.jetbrains.com/>`_ សម្រាប់ C++, C# និង GDScript ដែលប្រើប្រព័ន្ធ solution ដូចគ្នានឹង Visual Studio ដែរ។

.. note::

    ឯកសារនេះគឺសម្រាប់ការរួមចំណែកដល់ម៉ាស៊ីនហ្គេម មិនមែនសម្រាប់ការប្រើប្រាស់
    JetBrains Rider ជាកម្មវិធីកែសម្រួល C# ឬ GDScript នោះទេ។ ដើម្បីសរសេរកូដ C# ឬ GDScript នៅក្នុងកម្មវិធីកែសម្រួលខាងក្រៅ សូមមើល
    :ref:`ការណែនាំអំពី C# ដើម្បីកំណត់រចនាសម្ព័ន្ធកម្មវិធីកែសម្រួលខាងក្រៅ <doc_c_sharp_setup_external_editor>`។

ការនាំចូលគម្រោង
---------------

.. tip:: ប្រសិនបើអ្នកប្រើ Visual Studio ជា IDE ចម្បងរបស់អ្នករួចហើយ អ្នកអាចប្រើឯកសារ solution ដូចគ្នានៅក្នុង Rider បាន។
         Rider និង Visual Studio ប្រើទម្រង់ solution ដូចគ្នា ដូច្នេះអ្នកអាចប្តូររវាង IDE ទាំងពីរដោយមិនចាំបាច់បង្កើតឯកសារ solution ឡើងវិញឡើយ។
         ការកំណត់រចនាសម្ព័ន្ធបំបាត់កំហុសត្រូវតែផ្លាស់ប្តូរនៅពេលប្តូរពី IDE មួយទៅ IDE មួយទៀត។

ប្រសិនបើអ្នកចាប់ផ្ដើមពីដំបូង សូមអនុវត្តតាម :ref:`ការណែនាំ <doc_compiling_index>` ជាពិសេស៖

- ដំឡើងភាពអាស្រ័យ (dependencies) ទាំងអស់។
- ស្វែងយល់ពីពាក្យបញ្ជា scons សម្រាប់ការចងក្រងទៅកាន់ប្រព័ន្ធប្រតិបត្តិការជាក់លាក់មួយ។

ផ្តល់ជូន scons នូវអាគុយម៉ង់បន្ថែមដើម្បីស្នើសុំការបង្កើតឯកសារ solution៖

- បន្ថែម ``vsproj=yes dev_build=yes`` ទៅក្នុងពាក្យបញ្ជា scons

ប៉ារ៉ាម៉ែត្រ ``vsproj`` បង្ហាញថាអ្នកចង់ឱ្យ Visual Studio solution ត្រូវបានបង្កើត។
ប៉ារ៉ាម៉ែត្រ ``dev_build`` ធានាថានិមិត្តសញ្ញាបំបាត់កំហុស (debug symbols) ត្រូវបានរួមបញ្ចូល ដែលអនុញ្ញាតឱ្យដើរតាមកូដជាជំហានៗដោយប្រើ breakpoints។

.. note:: ការដំណើរការ SCons ម្តងៗបង្កើតតែឯកសារ ``.generated.props`` សម្រាប់ Solution Configuration មួយប៉ុណ្ណោះ។
          សូមដំណើរការ SCons ម្តងសម្រាប់ target នីមួយៗដែលអ្នកគ្រោងនឹងប្រើ៖

          .. code-block:: shell

             scons vsproj=yes dev_build=yes target=editor
             scons vsproj=yes dev_build=yes target=template_debug
             scons vsproj=yes dev_build=yes target=template_release

- បើកឯកសារ ``godot.sln`` ដែលបានបង្កើតនៅក្នុង Rider។

.. note:: ត្រូវប្រាកដថា Solution configuration ដែលសមស្របត្រូវបានជ្រើសរើសនៅលើ
          របារឧបករណ៍របស់ Rider។ វាប៉ះពាល់ដល់ការដោះស្រាយ SDKs, ការវិភាគកូដ, ការបង្កើត, ការដំណើរការ ។ល។

ការចងក្រង និងការបំបាត់កំហុសគម្រោង
---------------------------------
Rider ភ្ជាប់មកជាមួយកម្មវិធីបំបាត់កំហុសដែលមានស្រាប់ដែលអាចប្រើដើម្បីបំបាត់កំហុសគម្រោង Godot។ អ្នកអាចចាប់ផ្ដើមកម្មវិធីបំបាត់កំហុស
ដោយចុចរូបតំណាង **Debug** នៅផ្នែកខាងលើនៃអេក្រង់ ប៉ុន្តែវាដំណើរការសម្រាប់តែ Project Manager ប៉ុណ្ណោះ
ប្រសិនបើអ្នកចង់បំបាត់កំហុសកម្មវិធីកែសម្រួល អ្នកត្រូវកំណត់រចនាសម្ព័ន្ធកម្មវិធីបំបាត់កំហុសជាមុនសិន។

.. figure:: img/rider_run_debug.webp
   :align: center

- ចុចលើជម្រើស **Godot > Edit Configurations** នៅផ្នែកខាងលើនៃអេក្រង់។

.. figure:: img/rider_configurations.webp
   :align: center

- ត្រូវប្រាកដថាតម្លៃខាងក្រោមត្រូវបានកំណត់សម្រាប់ C++ Project Run Configuration៖

    - Exe Path : ``$(LocalDebuggerCommand)``
    - Program Arguments: ``-e --path <path to the Godot project>``
    - Working Directory: ``$(LocalDebuggerWorkingDirectory)``
    - Before Launch មានតម្លៃជា "Build Project"

នេះនឹងប្រាប់ឯកសារប្រតិបត្តិឱ្យបំបាត់កំហុសគម្រោងដែលបានបញ្ជាក់ដោយមិនចាំបាច់បើក Project Manager។
ប្រើផ្លូវឫសទៅកាន់ថតគម្រោង មិនមែនផ្លូវឯកសារ ``project.godot`` ទេ។

.. figure:: img/rider_configurations_changed.webp
   :align: center

- ចុងក្រោយ ចុចលើ "Apply" និង "OK" ដើម្បីរក្សាទុកការផ្លាស់ប្តូរ។

- នៅពេលអ្នកចុចរូបតំណាង **Debug** នៅផ្នែកខាងលើនៃអេក្រង់ JetBrains Rider នឹងចាប់ផ្ដើម Godot editor ដោយភ្ជាប់ជាមួយកម្មវិធីបំបាត់កំហុស។

ម្យ៉ាងវិញទៀត អ្នកអាចប្រើ **Run > Attach to Process** ដើម្បីភ្ជាប់កម្មវិធីបំបាត់កំហុសទៅកាន់ Godot ដែលកំពុងដំណើរការ។

.. figure:: img/rider_attach_to_process.webp
   :align: center

- អ្នកអាចស្វែងរក Godot ដែលកំពុងដំណើរការដោយស្វែងរក ``godot.editor`` ហើយបន្ទាប់មកចុច ``Attach with LLDB``។

.. figure:: img/rider_attach_to_process_dialog.webp
   :align: center

|

កម្មវិធីមើលទិន្នន័យបំបាត់កំហុស (Debug visualizers)
--------------------------------------------------
Debug visualizers កំណត់តាមបំណងនូវរបៀបដែលរចនាសម្ព័ន្ធទិន្នន័យស្មុគស្មាញត្រូវបានបង្ហាញក្នុងអំឡុងពេលបំបាត់កំហុស។
ឯកសារ "natvis" (អក្សរកាត់នៃ "Native Visualization") ដែលមានស្រាប់នៅក្នុង Godot ត្រូវបានប្រើដោយស្វ័យប្រវត្តិ។

.. note:: នៅលើ macOS និង Linux ការគាំទ្រ natvis តម្រូវឱ្យមាន Rider 2026.2 ឬថ្មីជាងនេះ។

ការធ្វើតេស្តឯកតា (Unit testing)
-------------------------------
ប្រើប្រាស់ការគាំទ្រ :ref:`doctest <doc_unit_testing>` របស់ Rider។
សូមមើល `ការណែនាំ <https://github.com/JetBrains/godot-support/wiki/Godot-doctest-Unit-Tests>`_។

ការវិភាគដំណើរការ (Profiling)
----------------------------
សូមមើល `ការណែនាំអំពីការវិភាគដំណើរការ <https://github.com/JetBrains/godot-support/wiki/Profiling-Godot-engine-(native-code)-with-dotTrace-or-JetBrains-Rider>`_។

សូមពិគ្រោះជាមួយ `ឯកសារណែនាំ JetBrains Rider <https://www.jetbrains.com/rider/documentation/>`_ សម្រាប់ព័ត៌មានជាក់លាក់ណាមួយអំពី JetBrains IDE។

បញ្ហាដែលបានដឹង
--------------
ការបំបាត់កំហុសកំណែ Windows MinGV - និមិត្តសញ្ញា (symbols) មិនត្រូវបានផ្ទុកទេ។ បានរាយការណ៍នៅ `RIDER-106816 <https://youtrack.jetbrains.com/issue/RIDER-106816/Upgrade-LLDB-to-actual-version>`_។
