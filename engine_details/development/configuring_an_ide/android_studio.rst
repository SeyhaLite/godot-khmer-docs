.. _doc_configuring_an_ide_android_studio:

Android Studio
==============

`Android Studio <https://developer.android.com/studio>`_ គឺជា IDE ឥតគិតថ្លៃសម្រាប់ការអភិវឌ្ឍ Android
ដែលបង្កើតឡើងដោយ `Google <https://about.google/>`_ និង `JetBrains <https://www.jetbrains.com/>`_។
វាត្រូវបានបង្កើតឡើងដោយផ្អែកលើ `IntelliJ IDEA <https://www.jetbrains.com/idea/>`_ និងមានកម្មវិធីកែសម្រួលដ៏សម្បូរបែប
ដែលគាំទ្រ Java និង C/C++។ វាអាចប្រើដើម្បីធ្វើការលើម៉ាស៊ីនស្នូលរបស់ Godot ក៏ដូចជាកូដមូលដ្ឋានសម្រាប់ប្រព័ន្ធប្រតិបត្តិការ Android ផងដែរ។

ការនាំចូលគម្រោង
---------------

- ពីផ្ទាំងស្វាគមន៍របស់ Android Studio សូមជ្រើសរើស **Open**។

.. figure:: img/android_studio_setup_project_1.png
   :figclass: figure-w480
   :align: center

   ផ្ទាំងស្វាគមន៍របស់ Android Studio។

- ចូលទៅកាន់ ``<Godot root directory>/platform/android/java`` ហើយជ្រើសរើសឯកសារ ``settings.gradle``។
- Android Studio នឹងនាំចូល និងធ្វើលិបិក្រមគម្រោងដោយស្វ័យប្រវត្តិ។

ប្លង់គម្រោង Android Studio
---------------------------

គម្រោងត្រូវបានរៀបចំឡើងដោយប្រើ `ម៉ូឌុលរបស់ Android Studio <https://developer.android.com/studio/projects#ApplicationModules>`_៖

- ម៉ូឌុល **lib**៖

   - ស្ថិតនៅក្រោម ``<Godot root directory>/platform/android/java/lib`` នេះគឺជា **ម៉ូឌុលបណ្ណាល័យ (library module)** ដែលរៀបចំកូដ Java និងកូដដើមរបស់ Godot ហើយធ្វើឱ្យវាអាចប្រើប្រាស់បានជា `បណ្ណាល័យ Android <https://developer.android.com/studio/projects/android-library>`_ ដែលអាចប្រើឡើងវិញបាន។
   - :ref:`បណ្ណាល័យ Godot Android <doc_android_library>` ដែលបានបង្កើតត្រូវបានដាក់ឱ្យប្រើប្រាស់សម្រាប់ម៉ូឌុល / គម្រោង Android ផ្សេងទៀតតាមរយៈ `MavenCentral <https://central.sonatype.com/artifact/org.godotengine/godot>`_ រួមជាមួយ `ឯកសារណែនាំរបស់វា <https://javadoc.io/doc/org.godotengine/godot/latest/index.html>`_។

- ម៉ូឌុល **editor**៖

   - ស្ថិតនៅក្រោម ``<Godot root directory>/platform/android/java/editor`` នេះគឺជា **ម៉ូឌុលកម្មវិធី (application module)** ដែលផ្ទុកកូដប្រភពសម្រាប់ `កំណែ Android និង XR <https://godotengine.org/download/android/>`_ នៃ Godot Editor។
   - ម៉ូឌុលនេះពឹងផ្អែកលើម៉ូឌុល **lib**។

- ម៉ូឌុល **app**៖

   - ស្ថិតនៅក្រោម ``<Godot root directory>/platform/android/java/app`` នេះគឺជា **ម៉ូឌុលកម្មវិធី (application module)** ដែលផ្ទុកកូដប្រភពសម្រាប់គំរូបង្កើត (build templates) របស់ Android។
   - ម៉ូឌុលនេះពឹងផ្អែកលើម៉ូឌុល **lib**។

ការបង្កើត និងការបំបាត់កំហុសម៉ូឌុល editor
-----------------------------------------

- ដើម្បីបង្កើតម៉ូឌុល ``editor``៖

   - ជ្រើសរើស `បញ្ជីទម្លាក់ចុះ Run/Debug Configurations <https://developer.android.com/studio/run/rundebugconfig#running>`_ ហើយជ្រើសរើស ``editor``។

   .. figure:: img/android_studio_editor_configurations_drop_down.webp
      :figclass: figure-w480
      :align: center

   - ជ្រើសរើស **Run > Run 'editor'** ពីម៉ឺនុយខាងលើ ឬ `ចុចលើរូបតំណាង Run <https://developer.android.com/studio/run/rundebugconfig#running>`_។

.. note::

  បង្កើតតាមរយៈ terminal ដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

  .. code-block::

   cd platform/android/java
   ./gradlew :editor:assembleAndroidDebug

- ដើម្បីបំបាត់កំហុសម៉ូឌុល ``editor``៖

   - បើកផ្ទាំង **Build Variants** ដោយប្រើ **View > Tools Windows > Build Variants** ពីម៉ឺនុយខាងលើ។
   - នៅក្នុងផ្ទាំង **Build Variants** សូមប្រាកដថានៅក្នុងជួរឈរ **Active Build Variant** ធាតុ ``:editor`` ត្រូវបានកំណត់ទៅជាវ៉ារ្យ៉ង់ **Debug** ណាមួយ។

   .. figure:: img/android_studio_editor_build_variant.webp
      :figclass: figure-w480
      :align: center

   - បើកផ្ទាំង **Run/Debug Configurations** ដោយចុចលើ **Run > Edit Configurations...** នៅលើម៉ឺនុយខាងលើ។
   - នៅក្នុងផ្ទាំង **Run/Debug Configurations** សូមជ្រើសរើសធាតុ ``editor`` ហើយនៅក្រោម **Debugger** សូមប្រាកដថា **Debug Type** ត្រូវបានកំណត់ទៅជា ``Dual (Java + Native)``។
   - ចុចសញ្ញា ``+`` នៅក្រោមផ្នែក **Symbol Directories** ហើយបន្ថែមថត ``platform/android/java/lib/libs/tools/debug``។

   .. figure:: img/android_studio_editor_debug_type_setup.webp
      :figclass: figure-w480
      :align: center

   - ជ្រើសរើស **Run > Debug 'editor'** ពីម៉ឺនុយខាងលើ ឬ `ចុចលើរូបតំណាង Debug <https://developer.android.com/studio/run/rundebugconfig#running>`_។

ការបង្កើត និងការបំបាត់កំហុសម៉ូឌុល app
--------------------------------------

ម៉ូឌុល ``app`` គឺជាសំបកទទេដែលត្រូវបានបំពេញដោយ Godot Editor ក្នុងអំឡុងពេលដំណើរការនាំចេញ។
ដូច្នេះសម្រាប់ការអភិវឌ្ឍ ម៉ូឌុល ``app`` តម្រូវឱ្យមានគម្រោង Godot ដែលបាននាំចេញដោយដៃដើម្បីដំណើរការ។

អនុវត្តតាមជំហានទាំងនេះដើម្បីកំណត់រចនាសម្ព័ន្ធ និងនាំចេញគម្រោង Godot ដោយដៃសម្រាប់ប្រើជាមួយម៉ូឌុល ``app``៖

- នៅក្នុងផ្ទាំងនាំចេញរបស់ Godot Editor សូមបង្កើត Android export preset ថ្មីមួយ។
- បើកដំណើរការ :ui:`Gradle Build > Use Gradle Build` នៅក្នុង Android export preset។
- កំណត់ :ui:`Gradle Build > Export Format` ទៅជា :ui:`Export AAR`។
- កំណត់ :ui:`Export Path` សម្រាប់ ``AAR`` ដែលបានបង្កើតទៅកាន់ ``<Godot root directory>/platform/android/java/app/libs/exportedProjectAAR/``។
- ត្រូវប្រាកដថា :ui:`Package > Show in App Library` ត្រូវបានបើកដំណើរការ។
- កំណត់រចនាសម្ព័ន្ធជម្រើសនាំចេញផ្សេងទៀតដែលសមស្របសម្រាប់គម្រោង។
- ចុចលើ :button:`Export Project...` ហើយនាំចេញគម្រោងទៅកាន់ ``Export Path`` ដែលបានបញ្ជាក់។

ពេលរួចរាល់ អ្នកអាចអនុវត្តតាមការណែនាំខាងក្រោមដើម្បីដំណើរការ/បំបាត់កំហុសម៉ូឌុល ``app``៖

- ដើម្បីបង្កើតម៉ូឌុល ``app``៖

   - ជ្រើសរើស `បញ្ជីទម្លាក់ចុះ Run/Debug Configurations <https://developer.android.com/studio/run/rundebugconfig#running>`_ ហើយជ្រើសរើស ``app``។

   .. figure:: img/android_studio_app_configurations_drop_down.webp
      :figclass: figure-w480
      :align: center

   - ជ្រើសរើស **Run > Run 'app'** ពីម៉ឺនុយខាងលើ ឬ `ចុចលើរូបតំណាង Run <https://developer.android.com/studio/run/rundebugconfig#running>`_។

.. note::

  បង្កើតតាមរយៈ terminal ដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

  .. code-block::

   cd platform/android/java
   ./gradlew :app:assembleStandardDebug

- ដើម្បីបំបាត់កំហុសម៉ូឌុល ``app``៖

   - បើកផ្ទាំង **Build Variants** ដោយប្រើ **View > Tools Windows > Build Variants** ពីម៉ឺនុយខាងលើ។
   - នៅក្នុងផ្ទាំង **Build Variants** សូមប្រាកដថានៅក្នុងជួរឈរ **Active Build Variant** ធាតុ ``:app`` ត្រូវបានកំណត់ទៅជាវ៉ារ្យ៉ង់ **Debug** ណាមួយ។

   .. figure:: img/android_studio_app_build_variant.webp
      :figclass: figure-w480
      :align: center

   - បើកផ្ទាំង **Run/Debug Configurations** ដោយចុចលើ **Run > Edit Configurations...** នៅលើម៉ឺនុយខាងលើ។
   - នៅក្នុងផ្ទាំង **Run/Debug Configurations** សូមជ្រើសរើសធាតុ ``app`` ហើយនៅក្រោម **Debugger** សូមប្រាកដថា **Debug Type** ត្រូវបានកំណត់ទៅជា ``Dual (Java + Native)``។
   - ចុចសញ្ញា ``+`` នៅក្រោមផ្នែក **Symbol Directories** ហើយបន្ថែមថត ``platform/android/java/lib/libs/debug``។

   .. figure:: img/android_studio_app_debug_type_setup.webp
      :figclass: figure-w480
      :align: center

   - ជ្រើសរើស **Run > Debug 'app'** ពីម៉ឺនុយខាងលើ ឬ `ចុចលើរូបតំណាង Debug <https://developer.android.com/studio/run/rundebugconfig#running>`_។


ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង
`ប៉ុស្តិ៍អភិវឌ្ឍន៍ Android របស់ Godot <https://chat.godotengine.org/channel/android>`__។
