.. _doc_using_the_android_editor:

ការប្រើប្រាស់កម្មវិធីកែសម្រួល Android
======================================

នៅឆ្នាំ 2023 យើងបានបន្ថែម `កម្មវិធីកែសម្រួលសម្រាប់ Android <https://godotengine.org/article/android_godot_editor_play_store_beta_release/>`__
ដែលអាចប្រើដើម្បីបង្កើត អភិវឌ្ឍ និងនាំចេញ (export) គម្រោង 2D និង 3D នៅលើឧបករណ៍ Android។

កម្មវិធីនេះអាចទាញយកបានពី `ទំព័រទាញយក Godot <https://godotengine.org/download/android/>`__
ឬពី `Google Play Store <https://play.google.com/store/apps/details?id=org.godotengine.editor.v4>`__។

.. note::

    កម្មវិធីកែសម្រួល Android កំពុងស្ថិតក្នុងដំណាក់កាលសាកល្បងដំបូង (early access) ខណៈពេលដែលយើងបន្តកែលម្អបទពិសោធន៍ប្រើប្រាស់។ សូមមើល :ref:`doc_using_the_android_editor_limitations` ខាងក្រោម។

ឧបករណ៍ Android ដែលគាំទ្រ
--------------------------

កម្មវិធីកែសម្រួល Android តម្រូវឱ្យមានឧបករណ៍ដែលដំណើរការ Android 5 Lollipop ឬខ្ពស់ជាងនេះ ដោយមានការគាំទ្រយ៉ាងហោចណាស់ OpenGL 3។ នេះរួមបញ្ចូល (មិនកំណត់ត្រឹមតែ)៖

- ថេប្លេត Android, ទូរសព្ទអេក្រង់បត់ (foldables) និងទូរសព្ទអេក្រង់ធំ
- កុំព្យូទ័រ Netbook ដែលដំណើរការ Android
- Chromebook ដែលគាំទ្រកម្មវិធី Android

សិទ្ធិអនុញ្ញាតពេលដំណើរការ (Runtime Permissions)
-----------------------------------------------

- `All files access permission <https://developer.android.com/training/data-storage/manage-all-files#all-files-access>`__:
  អនុញ្ញាតឱ្យកម្មវិធីកែសម្រួលបង្កើត នាំចូល និងអានឯកសារគម្រោងពីទីតាំងណាមួយនៅលើឧបករណ៍។
  ដោយគ្មានសិទ្ធិនេះ កម្មវិធីកែសម្រួលនៅតែដំណើរការបាន ប៉ុន្តែមានសិទ្ធិចូលប្រើឯកសារ និងថតឯកសាររបស់ឧបករណ៍មានកម្រិត។
- `REQUEST_INSTALL_PACKAGES <https://developer.android.com/reference/android/Manifest.permission#REQUEST_INSTALL_PACKAGES>`__: អនុញ្ញាតឱ្យកម្មវិធីកែសម្រួលដំឡើងឯកសារ APK នៃគម្រោងដែលបាននាំចេញ។
- `RECORD_AUDIO <https://developer.android.com/reference/android/Manifest.permission#RECORD_AUDIO>`__: ត្រូវបានស្នើសុំនៅពេលដែលការកំណត់គម្រោង `audio/driver/enable_input <https://docs.godotengine.org/en/stable/classes/class_projectsettings.html#class-projectsettings-property-audio-driver-enable_input>`__ ត្រូវបានបើក។

គន្លឹះ និងល្បិច
---------------

**ការបញ្ចូល (Input)**

- ដើម្បីទទួលបានបទពិសោធន៍ល្អបំផុត និងផលិតភាពខ្ពស់ យើងសូមណែនាំឱ្យភ្ជាប់ក្តារចុច និងកណ្តុរ Bluetooth ដើម្បីប្រើប្រាស់ជាមួយកម្មវិធីកែសម្រួល Android។
  កម្មវិធីកែសម្រួល Android គាំទ្រផ្លូវកាត់ (shortcuts) និងការកំណត់គ្រាប់ចុចធម្មតាទាំងអស់។
- នៅពេលប្រើប្រាស់ជាមួយក្តារចុច និងកណ្តុរ អ្នកអាចបន្ថយទំហំនៃរបាររំកិល (scrollbar) ដោយប្រើការកំណត់កម្មវិធីកែសម្រួល `interface/touchscreen/increase_scrollbar_touch_area <https://docs.godotengine.org/en/stable/classes/class_editorsettings.html#class-editorsettings-property-interface-touchscreen-increase-scrollbar-touch-area>`__។
- សម្រាប់គម្រោង 2D `កម្មវិធីបន្ថែម block coding <https://godotengine.org/asset-library/asset/3095>`__ អាចផ្តល់ជាជម្រើសសរសេរកូដតាមបែបប្លុករូបភាព ជំនួសឱ្យការសរសេរស្គ្រីបនៅពេលគ្មានក្តារចុចរឹងភ្ជាប់មកជាមួយ។

**ការធ្វើការងារច្រើនក្នុងពេលតែមួយ (Multi-tasking)**

- នៅលើឧបករណ៍តូចៗ ការបើក និងប្រើប្រាស់មុខងាររូបភាពក្នុងរូបភាព (Picture-in-Picture / PiP) ផ្តល់នូវភាពងាយស្រួលក្នុងការផ្លាស់ប្តូររវាង *Editor* និង *Play window*។

  - PiP អាចត្រូវបានបើកតាមរយៈការកំណត់កម្មវិធីកែសម្រួល `run/window_placement/play_window_pip_mode <https://docs.godotengine.org/en/latest/classes/class_editorsettings.html#class-editorsettings-property-run-window-placement-play-window-pip-mode>`__។
  - ការកំណត់កម្មវិធីកែសម្រួល `run/window_placement/android_window <https://docs.godotengine.org/en/latest/classes/class_editorsettings.html#class-editorsettings-property-run-window-placement-android-window>`__ អាចត្រូវបានប្រើដើម្បីកំណត់ថាតើបង្អួច *Play* គួរតែបើកក្នុងមុខងារ PiP ជានិច្ចឬអត់។
  - **ចំណាំ៖** នៅក្នុងមុខងារ PiP បង្អួច *Play* មិនមានសិទ្ធិទទួលការបញ្ចូល (input access) ទេ។

**ការធ្វើសមកាលកម្មគម្រោង (Projects sync)**

- ការធ្វើសមកាលកម្មគម្រោងតាមរយៈ Git អាចធ្វើទៅបានដោយទាញយកកម្មវិធី Git សម្រាប់ Android។
  យើងសូមណែនាំ `Termux terminal <https://termux.dev/en/>`__ ដែលជាកម្មវិធីក្លែងធ្វើ terminal លើ Android ដែលផ្តល់ការចូលប្រើឧបករណ៍ terminal ទូទៅដូចជា Git និង SSH។

  - **ចំណាំ៖** ដើម្បីប្រើ Git ជាមួយ Termux terminal អ្នកនឹងត្រូវផ្តល់សិទ្ធិ *WRITE* ដល់ terminal។
    វាអាចធ្វើទៅបានដោយ `ដំណើរការពាក្យបញ្ជាខាងក្រោម <https://wiki.termux.com/wiki/Termux-setup-storage>`__ ពីក្នុង terminal៖ ``termux-setup-storage``

**កម្មវិធីបន្ថែម (Plugins)**

- កម្មវិធីបន្ថែម GDExtension ដំណើរការដូចការរំពឹងទុក ប៉ុន្តែតម្រូវឱ្យអ្នកអភិវឌ្ឍន៍កម្មវិធីបន្ថែមផ្តល់នូវឯកសារប្រតិបត្តិ (binaries) សម្រាប់ Android។

.. _doc_using_the_android_editor_limitations:

កម្រិតកំណត់ និងបញ្ហាដែលបានដឹង
------------------------------

ខាងក្រោមនេះគឺជាកម្រិតកំណត់ និងបញ្ហាដែលបានដឹងនៃកម្មវិធីកែសម្រួល Android៖

- គ្មានការគាំទ្រ C#/Mono ទេ។
- គ្មានការគាំទ្រសម្រាប់កម្មវិធីកែសម្រួលស្គ្រីបខាងក្រៅទេ។
- ទោះបីជាមានឱ្យប្រើក៏ដោយ កម្មវិធីបង្ហាញរូបភាព (renderer) Forward+ មិនត្រូវបានណែនាំទេ ដោយសារបញ្ហាប្រសិទ្ធភាពធ្ងន់ធ្ងរ។
- UX មិនត្រូវបានកែសម្រួលឱ្យសមស្របនឹងទម្រង់ទូរសព្ទ Android ទេ។
- `ឧបករណ៍ Android Go <https://developer.android.com/guide/topics/androidgo>`__ ខ្វះសិទ្ធិ
  *All files access* ដែលត្រូវការសម្រាប់ការអាន/សរសេរលើឧបករណ៍។
  ជាដំណោះស្រាយបណ្តោះអាសន្ន នៅពេលប្រើឧបករណ៍ Android Go វាត្រូវបានណែនាំឱ្យបង្កើតគម្រោងថ្មីតែនៅក្នុងថតឯកសារ *Documents* ឬ *Downloads* របស់ Android ប៉ុណ្ណោះ។
- កម្មវិធីកែសម្រួលមិនដំណើរការឡើងវិញបានត្រឹមត្រូវទេនៅពេល *Don't keep activities* ត្រូវបានបើកនៅក្នុង *Developer Options*។
- មាន `បញ្ហា (bug) <https://github.com/godotengine/godot/issues/70751>`__ ជាមួយក្តារចុច Samsung ដែលបណ្តាលឱ្យមានការបញ្ចូលតួអក្សរដោយចៃដន្យនៅពេលសរសេរស្គ្រីប។
  យើងសូមណែនាំឱ្យប្រើ `ក្តារចុច Google (Gboard) <https://play.google.com/store/apps/details?id=com.google.android.inputmethod.latin>`__ ជំនួសវិញ។

.. seealso::

    សូមមើល
    `បញ្ជីបញ្ហាដែលកំពុងបើកនៅលើ GitHub ទាក់ទងនឹងកម្មវិធីកែសម្រួល Android <https://github.com/godotengine/godot/issues?q=is%3Aopen+is%3Aissue+label%3Aplatform%3Aandroid+label%3Atopic%3Aeditor>`__ សម្រាប់បញ្ជីកំហុសដែលបានដឹង។
