.. _doc_using_the_xr_editor:

ការប្រើប្រាស់កម្មវិធីកែសម្រួល XR
=================================

នៅឆ្នាំ 2024 យើងបានណែនាំ `កម្មវិធីកែសម្រួល Godot XR <https://godotengine.org/article/godot-editor-horizon-store-early-access-release/>`__
ដែលជាកំណែមួយនៃកម្មវិធីកែសម្រួល Godot **ដែលត្រូវបានរចនាឡើងដើម្បីដំណើរការដោយផ្ទាល់នៅលើឧបករណ៍ XR** ដែលអនុញ្ញាតឱ្យបង្កើត
អភិវឌ្ឍ និងនាំចេញ (export) កម្មវិធី និងហ្គេម 2D, 3D និង **XR** ដោយផ្ទាល់នៅលើឧបករណ៍។

កម្មវិធីនេះអាចទាញយកបានពី `Google Play Store <https://play.google.com/store/apps/details?id=org.godotengine.editor.v4>`__,
`Meta Horizon Store <https://www.meta.com/experiences/godot-game-engine/7713660705416473/>`__,
ឬពី `ទំព័រទាញយក Godot <https://godotengine.org/download/preview/>`__។

.. note::

    កម្មវិធីកែសម្រួល XR កំពុងស្ថិតក្នុងដំណាក់កាលសាកល្បងដំបូង (early access) ខណៈពេលដែលយើងបន្តកែលម្អបទពិសោធន៍ប្រើប្រាស់។ សូមមើល :ref:`doc_using_the_xr_editor_limitations` ខាងក្រោម។

ឧបករណ៍ XR ដែលគាំទ្រ
---------------------

សម្រាប់ពេលនេះ កម្មវិធីកែសម្រួល Godot XR មានសម្រាប់តែឧបករណ៍ Android XR និង
ឧបករណ៍ `Meta Quest <https://www.meta.com/quest/>`__ ខាងក្រោមដែលដំណើរការ **Meta Horizon OS v69 ឬខ្ពស់ជាងនេះ** ប៉ុណ្ណោះ៖

 - Meta Quest 2
 - Meta Quest 3
 - Meta Quest 3s
 - Meta Quest Pro

.. note::

    យើងកំពុងធ្វើការដើម្បីបន្ថែមការគាំទ្រសម្រាប់ឧបករណ៍ XR បន្ថែមទៀត រួមទាំងឧបករណ៍ PCVR ផងដែរ។

សិទ្ធិអនុញ្ញាតពេលដំណើរការ (Runtime Permissions)
-----------------------------------------------

- `All files access permission <https://developer.android.com/training/data-storage/manage-all-files#all-files-access>`__:
  អនុញ្ញាតឱ្យកម្មវិធីកែសម្រួលបង្កើត នាំចូល និងអានឯកសារគម្រោងពីទីតាំងណាមួយនៅលើឧបករណ៍។
  ដោយគ្មានសិទ្ធិនេះ កម្មវិធីកែសម្រួលនៅតែដំណើរការបាន ប៉ុន្តែមានសិទ្ធិចូលប្រើឯកសារ និងថតឯកសាររបស់ឧបករណ៍មានកម្រិត។
- `REQUEST_INSTALL_PACKAGES <https://developer.android.com/reference/android/Manifest.permission#REQUEST_INSTALL_PACKAGES>`__: អនុញ្ញាតឱ្យកម្មវិធីកែសម្រួលដំឡើងឯកសារ APK នៃគម្រោងដែលបាននាំចេញ។
- `RECORD_AUDIO <https://developer.android.com/reference/android/Manifest.permission#RECORD_AUDIO>`__: ត្រូវបានស្នើសុំនៅពេលដែលការកំណត់គម្រោង `audio/driver/enable_input <https://docs.godotengine.org/en/stable/classes/class_projectsettings.html#class-projectsettings-property-audio-driver-enable_input>`__ ត្រូវបានបើក។
- `USE_SCENE (META ONLY) <https://developers.meta.com/horizon/documentation/native/native-spatial-data-perm/>`__: ត្រូវការជាចាំបាច់ដើម្បីបើក និងចូលប្រើ scene APIs នៅពេលដំណើរការគម្រោង XR។

គន្លឹះ និងល្បិច
---------------

**ការបញ្ចូល (Input)**

- ដើម្បីទទួលបានបទពិសោធន៍ល្អបំផុត និងផលិតភាពខ្ពស់ យើងសូមណែនាំឱ្យភ្ជាប់ក្តារចុច និងកណ្តុរ Bluetooth ដើម្បីប្រើប្រាស់ជាមួយកម្មវិធីកែសម្រួល XR។
  កម្មវិធីកែសម្រួល XR គាំទ្រផ្លូវកាត់ (shortcuts) និងការកំណត់គ្រាប់ចុចធម្មតាទាំងអស់។
- នៅពេលប្រើប្រាស់ជាមួយឧបករណ៍បញ្ជា (tracked controllers) ឬដៃ (tracked hands) អ្នកអាចបើកការកំណត់កម្មវិធីកែសម្រួល
  `interface/touchscreen/enable_long_press_as_right_click <https://docs.godotengine.org/en/stable/classes/class_editorsettings.html#class-editorsettings-property-interface-touchscreen-enable-long-press-as-right-click>`__ ដើម្បីបើកការចុចសង្កត់ជំនួសឱ្យការចុចកណ្តុរស្តាំ។
- នៅពេលប្រើប្រាស់ជាមួយឧបករណ៍បញ្ជា ឬដៃ អ្នកអាចបង្កើនទំហំនៃរបាររំកិល (scrollbar) ដោយប្រើការកំណត់កម្មវិធីកែសម្រួល
  `interface/touchscreen/increase_scrollbar_touch_area <https://docs.godotengine.org/en/stable/classes/class_editorsettings.html#class-editorsettings-property-interface-touchscreen-increase-scrollbar-touch-area>`__។

**ការធ្វើការងារច្រើនក្នុងពេលតែមួយនៅលើ Quest**

- `Theater View <https://www.meta.com/blog/quest/meta-quest-v67-update-new-window-layout-creator-content-horizon-feed/>`__ អាចត្រូវបានប្រើដើម្បីបង្ហាញ *Editor window* ពេញអេក្រង់។
- បើក `Seamless Multitasking <https://www.uploadvr.com/seamless-multitasking-experimental-quest/>`__ ដែលមាននៅក្នុង *Experimental Settings* របស់ Quest
  ដើម្បីអាចផ្លាស់ប្តូរយ៉ាងឆាប់រហ័សរវាងគម្រោង XR ដែលកំពុងដំណើរការ និង *Editor window*។
- នៅពេលអភិវឌ្ឍគម្រោងមិនមែន XR រូបតំណាងកម្មវិធីកែសម្រួល Godot នឹងផ្តល់លទ្ធភាពផ្លាស់ប្តូររវាង *Editor window* និង *Play window* នៅពេលដែល Play window កំពុងសកម្ម ដោយប្រើមុខងារ *App menu* របស់ Quest។
- នៅពេលអភិវឌ្ឍ និងដំណើរការគម្រោង XR អ្នកអាចនាំយក *Editor window* មកវិញដោយ៖

  - ចុចលើប៊ូតុង *Meta* ដើម្បីហៅរបារម៉ឺនុយ
  - ចុចលើរូបតំណាងកម្មវិធីកែសម្រួល Godot ដើម្បីបើក *App menu* ហើយជ្រើសរើសផ្ទាំង *Editor window*។

**ការធ្វើសមកាលកម្មគម្រោង (Projects sync)**

- ការធ្វើសមកាលកម្មគម្រោងតាមរយៈ Git អាចធ្វើទៅបានដោយទាញយកកម្មវិធី Git សម្រាប់ Android។ យើងសូមណែនាំ `Termux terminal <https://termux.dev/en/>`__
  ដែលជាកម្មវិធីក្លែងធ្វើ terminal លើ Android ដែលផ្តល់ការចូលប្រើឧបករណ៍ terminal ទូទៅដូចជា Git និង SSH។

  - **ចំណាំ៖** ដើម្បីប្រើ Git ជាមួយ Termux terminal អ្នកនឹងត្រូវផ្តល់សិទ្ធិ *WRITE* ដល់ terminal។
    វាអាចធ្វើទៅបានដោយ `ដំណើរការពាក្យបញ្ជាខាងក្រោម <https://wiki.termux.com/wiki/Termux-setup-storage>`__ ពីក្នុង terminal៖ ``termux-setup-storage``

**កម្មវិធីបន្ថែម (Plugins)**

- កម្មវិធីបន្ថែម GDExtension ដំណើរការដូចការរំពឹងទុក ប៉ុន្តែតម្រូវឱ្យអ្នកអភិវឌ្ឍន៍កម្មវិធីបន្ថែមផ្តល់នូវឯកសារប្រតិបត្តិ (binaries) សម្រាប់ Android។

.. _doc_using_the_xr_editor_limitations:

កម្រិតកំណត់ និងបញ្ហាដែលបានដឹង
------------------------------

ខាងក្រោមនេះគឺជាកម្រិតកំណត់ និងបញ្ហាដែលបានដឹងនៃកម្មវិធីកែសម្រួល XR៖

- គ្មានការគាំទ្រ C#/Mono ទេ។
- គ្មានការគាំទ្រសម្រាប់កម្មវិធីកែសម្រួលស្គ្រីបខាងក្រៅទេ។
- ទោះបីជាមានឱ្យប្រើក៏ដោយ កម្មវិធីបង្ហាញរូបភាព *Vulkan Forward+* មិនត្រូវបានណែនាំទេ ដោយសារបញ្ហាប្រសិទ្ធភាពធ្ងន់ធ្ងរ។
