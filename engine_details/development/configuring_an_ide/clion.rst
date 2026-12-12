.. _doc_configuring_an_ide_clion:

CLion
=====

`CLion <https://www.jetbrains.com/clion/>`_ គឺជា IDE របស់ `JetBrains <https://www.jetbrains.com/>`_ សម្រាប់ C++ ដែលឥតគិតថ្លៃសម្រាប់ការអភិវឌ្ឍផ្ទាល់ខ្លួន និងមិនមែនពាណិជ្ជកម្ម។

ការនាំចូលគម្រោង
---------------

CLion អាចនាំចូល `ឯកសារមូលដ្ឋានទិន្នន័យចងក្រង (compilation database) <https://clang.llvm.org/docs/JSONCompilationDatabase.html>`_ របស់គម្រោង ដែលជាទូទៅមានឈ្មោះថា ``compile_commands.json``។ ដើម្បីបង្កើតឯកសារមូលដ្ឋានទិន្នន័យចងក្រង សូមបើក terminal ចូលទៅកាន់ថតឫសរបស់ Godot ហើយដំណើរការ៖

::

    scons compiledb=yes compile_commands.json

បន្ទាប់មក បើកថតឫសរបស់ Godot ជាមួយ CLion ហើយរង់ចាំឱ្យគម្រោងត្រូវបានធ្វើលិបិក្រមពេញលេញ។
ប្រសិនបើការបំពេញកូដដោយស្វ័យប្រវត្តិ ព័ត៌មានប៉ារ៉ាម៉ែត្រ ឬការរៀបចំកូដឡើងវិញ (refactoring) មិនត្រូវបានបើកដំណើរការទេ
អ្នកនឹងត្រូវផ្ទុកគម្រោងដោយប្រើ CMake។ ដើម្បីធ្វើដូចនេះ សូមស្វែងរកឯកសារ ``CMakeLists.txt``
នៅក្នុងថត ``platform\android\java\nativeSrcsConfigs`` ចុចកណ្ដុរស្ដាំ ហើយជ្រើសរើស :button:`Load CMake Project`។
នៅពេលគម្រោងផ្ទុកឡើងវិញ ការកំណត់រចនាសម្ព័ន្ធបង្កើត ``godot`` នឹងត្រូវបានបន្ថែម។
ការកំណត់រចនាសម្ព័ន្ធនេះអាចលុបចោលបានដោយសុវត្ថិភាព ព្រោះឯកសារ CMake នឹងមិនបង្កើតគម្រោងទេ ហើយមានវត្តមានសម្រាប់តែការផ្ទុកគម្រោងនៅក្នុង JetBrains IDEs ប៉ុណ្ណោះ។

   .. note:: អ្នកប្រើប្រាស់ Windows៖

      ដើម្បីឱ្យ ``compile_commands.json`` ផ្ទុកបានត្រឹមត្រូវនៅក្នុង CLion ជាដំបូងអ្នកត្រូវកំណត់រចនាសម្ព័ន្ធ Visual Studio toolchain សម្រាប់ CLion ជាមុនសិន។

      - ចូលទៅកាន់ **Settings > Build, Execution, Deployment > Toolchains**
      - ចុចប៊ូតុង **+** ហើយជ្រើសរើស ``Visual Studio``
      - CLion នឹងព្យាយាមរកមើលការដំឡើង Visual Studio របស់អ្នក។ ប្រសិនបើវាមិនជោគជ័យទេ សូមប្រើរូបតំណាងឯកសារនៅខាងស្ដាំនៃ ``Toolset:`` ដើម្បីជ្រើសរើសថតដែលមានការដំឡើង Visual Studio របស់អ្នក។

      អ្នកអាចបិទ និងបើក CLion ឡើងវិញ ហើយវានឹងផ្ទុក ``compile_commands.json`` ឡើងវិញ។

.. figure:: img/clion_visual_studio_toolchain.webp
   :align: center

ការចងក្រង និងការបំបាត់កំហុសគម្រោង
---------------------------------

CLion មិនគាំទ្រការចងក្រង និងការបំបាត់កំហុស Godot តាមរយៈ SCons ដោយផ្ទាល់ពីដើមឡើយទេ។ នេះអាចសម្រេចបានដោយការបង្កើត custom build target និង run configuration នៅក្នុង CLion។ មុននឹងបង្កើត custom build target អ្នកត្រូវ :ref:`ចងក្រង Godot <toc-devel-compiling>` ម្ដងនៅលើបន្ទាត់ពាក្យបញ្ជា ដើម្បីបង្កើតឯកសារប្រតិបត្តិ Godot។ បើក terminal ចូលទៅកាន់ថតឫសរបស់ Godot ហើយដំណើរការ៖

::

    scons dev_build=yes

ដើម្បីបន្ថែម custom build target ដែលហៅ SCons សម្រាប់ការចងក្រង៖

- បើក CLion ហើយចូលទៅកាន់ **Settings > Build, Execution, Deployment > Custom Build Targets**

.. figure:: img/clion-preferences.png
   :align: center

- ចុច **Add target** ហើយដាក់ឈ្មោះឱ្យ target ឧទាហរណ៍ ``Godot debug``។

.. figure:: img/clion-target.png
   :align: center

- ចុច **...** នៅជាប់ប្រអប់ជ្រើសរើស **Build:** បន្ទាប់មកចុចប៊ូតុង **+** នៅក្នុងប្រអប់ **External Tools** ដើម្បីបន្ថែមឧបករណ៍ខាងក្រៅថ្មីមួយ។

.. figure:: img/clion-external-tools.png
   :align: center

- ដាក់ឈ្មោះឱ្យឧបករណ៍ ឧទាហរណ៍ ``Build Godot debug`` កំណត់ **Program** ទៅជា ``scons`` កំណត់ **Arguments** ទៅតាមការកំណត់ចងក្រងដែលអ្នកចង់បាន (សូមមើល :ref:`ការចងក្រង Godot <toc-devel-compiling>`) និងកំណត់ **Working directory** ទៅជា ``$ProjectFileDir$`` ដែលស្មើនឹងថតឫសរបស់ Godot។ ចុច **OK** ដើម្បីបង្កើតឧបករណ៍។

   .. note:: CLion មិនពង្រីកពាក្យបញ្ជា shell ដូចជា ``scons -j$(nproc)`` ទេ។ សូមប្រើតម្លៃជាក់លាក់ជំនួសវិញ ឧទាហរណ៍ ``scons -j8``។

.. figure:: img/clion-create-build-tool.webp
   :align: center

- ត្រឡប់ទៅប្រអប់ **External Tools** វិញ ចុច **+** ម្ដងទៀតដើម្បីបន្ថែមឧបករណ៍ខាងក្រៅទីពីរសម្រាប់សម្អាតការបង្កើត Godot តាមរយៈ SCons។ ដាក់ឈ្មោះឱ្យឧបករណ៍ ឧទាហរណ៍ ``Clean Godot debug`` កំណត់ **Program** ទៅជា ``scons`` កំណត់ **Arguments** ទៅជា ``-c`` (ដែលនឹងសម្អាតការបង្កើត) និងកំណត់ **Working directory** ទៅជា ``$ProjectFileDir$``។ ចុច **OK** ដើម្បីបង្កើតឧបករណ៍។

.. figure:: img/clion-create-clean-tool.png
   :align: center

- បិទប្រអប់ **External Tools**។ នៅក្នុងប្រអប់ **Custom Build Target** សម្រាប់ custom build target ``Godot debug`` សូមជ្រើសរើសឧបករណ៍ **Build Godot debug** ពីប្រអប់ជ្រើសរើស **Build** និងជ្រើសរើសឧបករណ៍ **Clean Godot debug** ពីប្រអប់ជ្រើសរើស **Clean**។ ចុច **OK** ដើម្បីបង្កើត custom build target។

.. figure:: img/clion-select-tools.png
   :align: center

- នៅក្នុងផ្ទាំង IDE មេ សូមចុច **Add Configuration**។

.. figure:: img/clion-add-configuration.png
   :align: center

- នៅក្នុងប្រអប់ **Run/Debug Configuration** ចុច **Add new...** បន្ទាប់មកជ្រើសរើស **Custom Build Application** ដើម្បីបង្កើត run/debug configuration ថ្មីមួយ។

.. figure:: img/clion-add-custom-build-application.png
   :align: center

- ដាក់ឈ្មោះឱ្យ run/debug configuration ឧទាហរណ៍ ``Godot debug`` ជ្រើសរើស custom build target ``Godot debug`` ជា **Target**។ ជ្រើសរើសឯកសារប្រតិបត្តិ Godot នៅក្នុងថត ``bin/`` ជា **Executable** ហើយកំណត់ **Program arguments** ទៅជា ``--editor --path path-to-your-project/`` ដែល ``path-to-your-project/`` គួរតែជាផ្លូវដែលចង្អុលទៅកាន់គម្រោង Godot ដែលមានស្រាប់។ ប្រសិនបើអ្នកលុបចោលអាគុយម៉ង់ ``--path`` អ្នកនឹងអាចបំបាត់កំហុសបានតែផ្ទាំង Project Manager របស់ Godot ប៉ុណ្ណោះ។ ចុច **OK** ដើម្បីបង្កើត run/debug configuration។

.. figure:: img/clion-run-configuration.png
   :align: center

ឥឡូវនេះអ្នកអាចបង្កើត ដំណើរការ បំបាត់កំហុស វិភាគដំណើរការ (profile) និងពិនិត្យ Valgrind លើ Godot editor តាមរយៈ run configuration បានហើយ។

.. figure:: img/clion-build-run.png
   :align: center

នៅពេលលេង scene មួយ Godot editor នឹងបង្កើតដំណើរការ (process) ដាច់ដោយឡែកមួយ។ អ្នកអាចបំបាត់កំហុសដំណើរការនេះនៅក្នុង CLion ដោយចូលទៅកាន់ **Run > Attach to process...** វាយពាក្យ ``godot`` ហើយជ្រើសរើសដំណើរការ Godot ដែលមាន **pid** (process ID) ខ្ពស់ជាងគេ ដែលជាធម្មតានឹងជាគម្រោងដែលកំពុងដំណើរការ។

ការមិនអើពើឯកសារ object និង library
-----------------------------------

បន្ទាប់ពីបង្កើត Godot នៅក្នុង CLion អ្នកអាចឃើញឯកសារ object និង library បង្ហាញឡើងនៅក្នុងទិដ្ឋភាព **Project**។

.. figure:: img/clion-object-library-files-in-project-view.webp
   :align: center

អ្នកអាចកំណត់រចនាសម្ព័ន្ធ CLion ដើម្បីមិនអើពើឯកសារទាំងនោះ៖

- បើក CLion ហើយចូលទៅកាន់ **Settings > Editor > File Types > Ignored Files and Folders**
- ចុចប៊ូតុង **+** ដើម្បីបន្ថែម ``*.o`` និង ``*.a`` ទៅក្នុងបញ្ជី។ នៅលើ Windows អ្នកត្រូវបន្ថែម ``*.obj`` និង ``*.dll``។

.. figure:: img/clion-ignore-object-library-files.webp
   :align: center

ឥឡូវនេះ ឯកសារទាំងនោះគួរតែត្រូវបានមិនអើពើនៅក្នុងទិដ្ឋភាព Project ហើយ។
