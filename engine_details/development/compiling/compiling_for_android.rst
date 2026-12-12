.. _doc_compiling_for_android:

ការចងក្រងសម្រាប់ Android
========================

.. highlight:: shell

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញ Android ពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ Android វិញ សូមអាន :ref:`doc_exporting_for_android`។

ចំណាំ
-----

ក្នុងករណីភាគច្រើន ការប្រើប្រាស់កម្មវិធីដាក់ឱ្យដំណើរការ (deployer) និងគំរូនាំចេញដែលមានស្រាប់គឺគ្រប់គ្រាន់ហើយ។
ការចងក្រង Android APK ដោយដៃមានប្រយោជន៍ជាចម្បងសម្រាប់ការបង្កើតផ្ទាល់ខ្លួន (custom builds)
ឬកញ្ចប់ផ្ទាល់ខ្លួនសម្រាប់ deployer។

លើសពីនេះ អ្នកនៅតែត្រូវអនុវត្តតាមជំហានដែលបានរៀបរាប់នៅក្នុងមេរៀន
:ref:`doc_exporting_for_android_manual_android_build_setup` មុនពេលព្យាយាមបង្កើត
គំរូនាំចេញផ្ទាល់ខ្លួន។

តម្រូវការ
---------

សម្រាប់ការចងក្រងនៅលើ Windows, Linux ឬ macOS តម្រូវឱ្យមានដូចខាងក្រោម៖

- `Python 3.10+ <https://www.python.org/downloads/>`_។

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`_។
- Android SDK

   - ដើម្បីដំឡើង Android SDK សូមអនុវត្តតាមជំហាន `នៅទីនេះ <https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html>`_។
   - នៅលើ Linux **សូមកុំប្រើ Android SDK ដែលផ្តល់ដោយឃ្លាំងកញ្ចប់នៃ distribution របស់អ្នកឡើយ** ព្រោះវាច្រើនតែហួសសម័យ។
   - នៅលើ macOS **សូមកុំប្រើ Android SDK ដែលផ្តល់ដោយ Homebrew ឡើយ** ព្រោះវានឹងមិនត្រូវបានដំឡើងនៅក្នុងទីតាំងរួមតែមួយទេ។

- Gradle (នឹងត្រូវបានទាញយក និងដំឡើងដោយស្វ័យប្រវត្តិ ប្រសិនបើខ្វះ)។
- JDK 17 (OpenJDK ឬ Oracle JDK)។

   - អ្នកអាចទាញយក build ពី `Adoptium <https://adoptium.net/temurin/releases?variant=openjdk17&version=17&os=any&arch=any>`_។

.. seealso:: ដើម្បីទទួលបានកូដប្រភព Godot សម្រាប់ការចងក្រង សូមមើល
             :ref:`doc_getting_source`។

             សម្រាប់ទិដ្ឋភាពទូទៅនៃការប្រើប្រាស់ SCons សម្រាប់ Godot សូមមើល
             :ref:`doc_introduction_to_the_buildsystem`។

.. _doc_android_setting_up_the_buildsystem:

ការរៀបចំប្រព័ន្ធបង្កើត (Buildsystem)
------------------------------------

-  កំណត់អថេរបរិស្ថាន ``ANDROID_HOME`` ឱ្យចង្អុលទៅ Android
   SDK។ ប្រសិនបើអ្នកបានទាញយក Android command-line tools នេះនឹងជា
   ថតដែលអ្នកបានពន្លាមាតិកានៃឯកសារ ZIP។

    -  Windows: ចុច :kbd:`Windows + R` វាយ "control system"
       បន្ទាប់មកចុចលើ **Advanced system settings** នៅក្នុងបន្ទះខាងឆ្វេង
       រួចចុចលើ **Environment variables** នៅលើផ្ទាំងដែលលេចឡើង។

    -  Linux ឬ macOS: បន្ថែមអត្ថបទ ``export ANDROID_HOME="/path/to/android-sdk"``
       ទៅក្នុង ``.bashrc`` ឬ ``.zshrc`` របស់អ្នក ដែល ``/path/to/android-sdk`` ចង្អុលទៅ
       ថតឫសនៃថត SDK។

-  បន្ទាប់ពីរៀបចំ SDK និងអថេរបរិស្ថានរួច សូមប្រាកដថាអ្នកបាន
   **បិទហើយបើក terminal ឡើងវិញ** ដើម្បីអនុវត្តការផ្លាស់ប្តូរ។ ប្រសិនបើអ្នកកំពុងប្រើ
   IDE ដែលមាន terminal រួមបញ្ចូលស្រាប់ អ្នកត្រូវបិទហើយបើក IDE ឡើងវិញ។

-  ដំណើរការ ``scons platform=android``។ ប្រសិនបើវាបរាជ័យ សូមត្រឡប់ក្រោយហើយពិនិត្យជំហានឡើងវិញ។
   ប្រសិនបើអ្នកបានរៀបចំត្រឹមត្រូវ NDK នឹងចាប់ផ្តើមទាញយក។
   ប្រសិនបើអ្នកកំពុងព្យាយាមចងក្រង GDExtension អ្នកត្រូវចងក្រងម៉ាស៊ីន (engine) ជាមុនសិន
   ដើម្បីទាញយក NDK បន្ទាប់មកទើបអ្នកអាចចងក្រង GDExtension បាន។

ការបង្កើតគំរូនាំចេញ
-------------------

Godot ត្រូវការគំរូនាំចេញចំនួនបីសម្រាប់ Android៖ គំរូ "release" ដែលបានបង្កើនប្រសិទ្ធភាព
(``android_release.apk``), គំរូ debug (``android_debug.apk``),
និងគំរូបង្កើត Gradle (``android_source.zip``)។
ដោយសារ Google តម្រូវឱ្យ APK ទាំងអស់រួមបញ្ចូលបណ្ណាល័យ ARMv8 (64-bit) ចាប់តាំងពីខែសីហា ឆ្នាំ 2019 មក
ពាក្យបញ្ជាខាងក្រោមនឹងបង្កើតគំរូដែលមានទាំងបណ្ណាល័យ ARMv7 និង ARMv8។

ការចងក្រងគំរូនាំចេញស្តង់ដារត្រូវបានធ្វើឡើងដោយហៅ SCons ពីថតឫសនៃ Godot
ជាមួយនឹងអាគុយម៉ង់ដូចខាងក្រោម៖

-  គំរូ Release (ប្រើនៅពេលនាំចេញដោយមិនធីក **Debugging Enabled**)

::

    scons platform=android target=template_release arch=arm32
    scons platform=android target=template_release arch=arm64 generate_android_binaries=yes

-  គំរូ Debug (ប្រើនៅពេលនាំចេញដោយធីក **Debugging Enabled**)

::

    scons platform=android target=template_debug arch=arm32
    scons platform=android target=template_debug arch=arm64 generate_android_binaries=yes

គំរូលទ្ធផលនឹងមានទីតាំងនៅក្រោមថត ``bin``៖

- ``bin/android_release.apk`` សម្រាប់គំរូ release
- ``bin/android_debug.apk`` សម្រាប់គំរូ debug
- ``bin/android_source.zip`` សម្រាប់គំរូបង្កើត Gradle

.. note::

   - ប្រសិនបើអ្នកកំពុងផ្លាស់ប្តូរបញ្ជីស្ថាបត្យកម្ម (architectures) ដែលអ្នកកំពុងបង្កើត សូមចាំថាត្រូវបន្ថែម ``generate_android_binaries=yes`` ទៅកាន់ស្ថាបត្យកម្ម *ចុងក្រោយ* ដែលអ្នកកំពុងបង្កើត ដើម្បីឱ្យឯកសារគំរូត្រូវបានបង្កើតបន្ទាប់ពីការ build។

   - ដើម្បីបើក dev build (សម្រាប់ប្រើនៅពេលដោះស្រាយបញ្ហា) នៅក្នុងគំរូដែលបានបង្កើត សូមបន្ថែមប៉ារ៉ាម៉ែត្រ ``dev_build=yes`` ទៅកាន់ពាក្យបញ្ជា SCons។

   - ដើម្បីរួមបញ្ចូលនិមិត្តសញ្ញាបំបាត់កំហុស (debug symbols) នៅក្នុងគំរូដែលបានបង្កើត សូមបន្ថែមប៉ារ៉ាម៉ែត្រ ``debug_symbols=yes`` ទៅកាន់ពាក្យបញ្ជា SCons។

       - ចំណាំថា អ្នកអាចបន្ថែម ``separate_debug_symbols=yes`` ដើម្បីបង្កើតនិមិត្តសញ្ញាបំបាត់កំហុសនៅក្នុងឯកសារ ``*-native-debug-symbols.zip`` ដាច់ដោយឡែកមួយ។

.. seealso::

    ប្រសិនបើអ្នកចង់បើកស្រទាប់ផ្ទៀងផ្ទាត់ Vulkan (Vulkan validation layers) សូមមើល
    :ref:`ស្រទាប់ផ្ទៀងផ្ទាត់ Vulkan នៅលើ Android <doc_vulkan_validation_layers_android>`។

ការបន្ថែមការគាំទ្រសម្រាប់ឧបករណ៍ x86
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកចង់រួមបញ្ចូលការគាំទ្រសម្រាប់ឧបករណ៍ x86 និង x86_64 ផងដែរ សូមដំណើរការពាក្យបញ្ជា SCons
ជាលើកទីបី និងទីបួនជាមួយនឹងអាគុយម៉ង់ ``arch=x86_32`` និង
``arch=x86_64`` មុនពេលបង្កើត APK ជាមួយ Gradle។ ឧទាហរណ៍
សម្រាប់គំរូ release៖

::

    scons platform=android target=template_release arch=arm32
    scons platform=android target=template_release arch=arm64
    scons platform=android target=template_release arch=x86_32
    scons platform=android target=template_release arch=x86_64 generate_android_binaries=yes

វិធីនេះនឹងបង្កើតឯកសារគោលគំរូដែលដំណើរការលើគ្រប់វេទិកាទាំងអស់។
ទំហំឯកសារគោលចុងក្រោយនៃគម្រោងដែលបាននាំចេញនឹងអាស្រ័យលើវេទិកាដែលអ្នកជ្រើសរើស
គាំទ្រនៅពេលនាំចេញ; និយាយម្យ៉ាងទៀត វេទិកាដែលមិនប្រើនឹងត្រូវបានដកចេញពី
ឯកសារគោល។

ការសម្អាតគំរូនាំចេញដែលបានបង្កើត
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចប្រើពាក្យបញ្ជាខាងក្រោមដើម្បីលុបគំរូនាំចេញដែលបានបង្កើត៖

::

    cd platform/android/java
    # On Windows
    .\gradlew clean
    # On Linux and macOS
    ./gradlew clean


ការប្រើប្រាស់គំរូនាំចេញ
-----------------------

Godot ត្រូវការឯកសារគោល release និង debug ដែលត្រូវបានចងក្រងជាមួយកំណែ/commit
ដូចគ្នានឹងកម្មវិធីកែសម្រួល។ ប្រសិនបើអ្នកកំពុងប្រើឯកសារគោលផ្លូវការ
សម្រាប់កម្មវិធីកែសម្រួល សូមប្រាកដថាត្រូវដំឡើងគំរូនាំចេញដែលត្រូវគ្នា
ឬបង្កើតផ្ទាល់ខ្លួនរបស់អ្នកពីកំណែដូចគ្នា។

នៅពេលនាំចេញហ្គេមរបស់អ្នក Godot ប្រើគំរូទាំងនេះជាមូលដ្ឋាន ហើយធ្វើបច្ចុប្បន្នភាពមាតិការបស់វាតាមតម្រូវការ។

ការដំឡើងគំរូ
~~~~~~~~~~~~

គំរូដែលទើបចងក្រងថ្មី (``android_debug.apk``, ``android_release.apk``, និង ``android_source.zip``)
ត្រូវតែចម្លងទៅកាន់ថតគំរូរបស់ Godot ជាមួយនឹងឈ្មោះរៀងៗខ្លួន។ ថតគំរូអាចរកបាននៅ៖

-  Windows: ``%APPDATA%\Godot\export_templates\<version>\``
-  Linux: ``$HOME/.local/share/godot/export_templates/<version>/``
-  macOS: ``$HOME/Library/Application Support/Godot/export_templates/<version>/``

``<version>`` មានទម្រង់ ``major.minor[.patch].status`` ដោយប្រើតម្លៃពី
``version.py`` នៅក្នុងឃ្លាំងកូដប្រភព Godot របស់អ្នក (ឧទាហរណ៍ ``4.1.3.stable`` ឬ ``4.2.dev``)។
អ្នកក៏ត្រូវសរសេរខ្សែអក្សរកំណែដូចគ្នានេះទៅក្នុងឯកសារ ``version.txt`` ដែលមានទីតាំង
នៅជាប់នឹងគំរូនាំចេញរបស់អ្នកផងដែរ។

.. TODO: Move these paths to a common reference page

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកកំពុងសរសេរម៉ូឌុលផ្ទាល់ខ្លួន ឬកូដ C++ ផ្ទាល់ខ្លួន អ្នកអាច
កំណត់រចនាសម្ព័ន្ធឯកសារគោលគំរូរបស់អ្នកជាគំរូនាំចេញផ្ទាល់ខ្លួន (custom export templates)
នៅក្នុងម៉ឺនុយនាំចេញគម្រោងជំនួសវិញ។ អ្នកត្រូវតែបើក **Advanced Options** ដើម្បីកំណត់វា។

.. image:: img/andtemplates.webp

អ្នកមិនចាំបាច់ចម្លងវាទេ អ្នកគ្រាន់តែអាចយោងទៅកាន់ឯកសារលទ្ធផល
នៅក្នុងថត ``bin\`` នៃថតប្រភព Godot របស់អ្នក ដូច្នេះនៅពេលអ្នកបង្កើតលើកក្រោយ
អ្នកនឹងមានគំរូផ្ទាល់ខ្លួនដែលបានយោងរួចជាស្រេចដោយស្វ័យប្រវត្តិ។

ការបង្កើតកម្មវិធីកែសម្រួល Godot
--------------------------------

ការចងក្រងកម្មវិធីកែសម្រួលត្រូវបានធ្វើឡើងដោយហៅ SCons ពីថតឫសនៃ Godot
ជាមួយនឹងអាគុយម៉ង់ដូចខាងក្រោម៖

::

   scons platform=android arch=arm32 production=yes target=editor
   scons platform=android arch=arm64 production=yes target=editor
   scons platform=android arch=x86_32 production=yes target=editor
   scons platform=android arch=x86_64 production=yes target=editor generate_android_binaries=yes

- អ្នកអាចបន្ថែមប៉ារ៉ាម៉ែត្រ ``dev_build=yes`` ដើម្បីបង្កើត dev build នៃកម្មវិធីកែសម្រួល Godot។

- អ្នកអាចបន្ថែមប៉ារ៉ាម៉ែត្រ ``debug_symbols=yes`` ដើម្បីរួមបញ្ចូលនិមិត្តសញ្ញាបំបាត់កំហុសនៅក្នុង build ដែលបានបង្កើត។

    - ចំណាំថា អ្នកអាចបន្ថែម ``separate_debug_symbols=yes`` ទៅកាន់ស្ថាបត្យកម្ម *ចុងក្រោយ* ដែលអ្នកកំពុងបង្កើត ដើម្បីបង្កើតនិមិត្តសញ្ញាបំបាត់កំហុសនៅក្នុងឯកសារ ``*-native-debug-symbols.zip`` ដាច់ដោយឡែកមួយ។

- អ្នកអាចរំលងស្ថាបត្យកម្មមួយចំនួនអាស្រ័យលើឧបករណ៍គោលដៅរបស់អ្នក ដើម្បីបង្កើនល្បឿននៃការចងក្រង។

សូមចាំថាត្រូវបន្ថែម ``generate_android_binaries=yes`` ទៅកាន់ស្ថាបត្យកម្ម *ចុងក្រោយ* ដែលអ្នកកំពុងបង្កើត ដើម្បីឱ្យឯកសារគោលត្រូវបានបង្កើតបន្ទាប់ពីការ build។

ឯកសារគោលលទ្ធផលនឹងមានទីតាំងនៅក្រោម ``bin/android_editor_builds/``។

ការលុបឯកសារគោលរបស់កម្មវិធីកែសម្រួល
------------------------------------

អ្នកអាចប្រើពាក្យបញ្ជាខាងក្រោមដើម្បីលុបឯកសារគោលកម្មវិធីកែសម្រួលដែលបានបង្កើត៖

::

    cd platform/android/java
    # On Windows
   .\gradlew clean
   # On Linux and macOS
   ./gradlew clean

ការដំឡើង APK កម្មវិធីកែសម្រួល Godot
-----------------------------------

ជាមួយនឹងឧបករណ៍ Android ដែលបានបើក Developer Options សូមភ្ជាប់ឧបករណ៍ Android ទៅកុំព្យូទ័ររបស់អ្នកតាមរយៈខ្សែសាកទៅកាន់រន្ធ USB/USB-C។
បើក Terminal/Command Prompt ហើយដំណើរការពាក្យបញ្ជាខាងក្រោមពីថតឫសជាមួយនឹងអាគុយម៉ង់ដូចខាងក្រោម៖

::

   adb install ./bin/android_editor_builds/android_editor-android-debug.apk

ការដោះស្រាយបញ្ហា
----------------

វេទិកាមិនបង្ហាញនៅក្នុង SCons
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ពិនិត្យម្តងទៀតថាអ្នកបានកំណត់អថេរបរិស្ថាន ``ANDROID_HOME``។
វាត្រូវបានទាមទារដើម្បីឱ្យវេទិកាបង្ហាញនៅក្នុងបញ្ជីវេទិកាដែល SCons រកឃើញ។
សូមមើល :ref:`ការរៀបចំប្រព័ន្ធបង្កើត (Buildsystem) <doc_android_setting_up_the_buildsystem>`
សម្រាប់ព័ត៌មានបន្ថែម។

កម្មវិធីមិនត្រូវបានដំឡើង
~~~~~~~~~~~~~~~~~~~~~~~~

Android អាចរាយការណ៍ថាកម្មវិធីមិនត្រូវបានដំឡើងត្រឹមត្រូវ។
ប្រសិនបើដូច្នេះ៖

-  ពិនិត្យមើលថា debug keystore ត្រូវបានបង្កើតយ៉ាងត្រឹមត្រូវ។
-  ពិនិត្យមើលថាឯកសារប្រតិបត្តិ ``jarsigner`` មកពី JDK 8។

ប្រសិនបើវានៅតែបរាជ័យ សូមបើក command line ហើយដំណើរការ `logcat <https://developer.android.com/studio/command-line/logcat>`_៖

::

    adb logcat

បន្ទាប់មកពិនិត្យលទ្ធផលខណៈពេលដែលកម្មវិធីត្រូវបានដំឡើង;
សារកំហុសគួរតែបង្ហាញនៅទីនោះ។
សូមស្វែងរកជំនួយប្រសិនបើអ្នកមិនអាចរកឃើញមូលហេតុបាន។

កម្មវិធីបិទទៅវិញភ្លាមៗ
~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើកម្មវិធីដំណើរការប៉ុន្តែបិទទៅវិញភ្លាមៗ នេះអាចបណ្តាលមកពី
មូលហេតុមួយក្នុងចំណោមមូលហេតុខាងក្រោម៖

-  ត្រូវប្រាកដថាប្រើគំរូនាំចេញដែលត្រូវគ្នានឹងកំណែកម្មវិធីកែសម្រួលរបស់អ្នក; ប្រសិនបើ
   អ្នកប្រើកំណែ Godot ថ្មី អ្នក *ត្រូវតែ* អាប់ដេតគំរូផងដែរ។
-  ``libgodot_android.so`` មិននៅក្នុង ``libs/<arch>/``
   ដែល ``<arch>`` គឺជាស្ថាបត្យកម្មរបស់ឧបករណ៍នោះទេ។
-  ស្ថាបត្យកម្មរបស់ឧបករណ៍មិនត្រូវគ្នានឹងស្ថាបត្យកម្មដែលបាននាំចេញទេ។
   ត្រូវប្រាកដថាគំរូរបស់អ្នកត្រូវបានបង្កើតសម្រាប់ស្ថាបត្យកម្មរបស់ឧបករណ៍នោះ
   ហើយការកំណត់ការនាំចេញបានរួមបញ្ចូលការគាំទ្រសម្រាប់ស្ថាបត្យកម្មនោះ។

ក្នុងករណីណាក៏ដោយ ``adb logcat`` ក៏គួរតែបង្ហាញពីមូលហេតុនៃកំហុសផងដែរ។
