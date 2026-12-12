.. _doc_resolving_crashes_on_android:

ការដោះស្រាយបញ្ហាគាំង (Crashes) នៅលើ Android
===========================================

នៅពេលហ្គេមរបស់អ្នកគាំងនៅលើ Android អ្នកតែងតែឃើញដានជង់ (stack traces) ដែលត្រូវបានបំប្លែងមិនឱ្យអានដាច់នៅក្នុង Play Console
ឬឧបករណ៍រាយការណ៍ការគាំងផ្សេងទៀតដូចជា Firebase Crashlytics។ ដើម្បីធ្វើឱ្យដានជង់ទាំងនេះអាចអានបានដោយមនុស្ស (symbolicated)
អ្នកត្រូវការនិមិត្តសញ្ញាបំបាត់កំហុសដើម (native debug symbols) ដែលត្រូវគ្នានឹងកំណែនាំចេញនៃហ្គេមរបស់អ្នក។

ឥឡូវនេះ Godot ផ្តល់ជូននិមិត្តសញ្ញាបំបាត់កំហុសដើមដែលអាចទាញយកបានសម្រាប់គំរូនាំចេញផ្លូវការនីមួយៗ។

ការទទួលបាននិមិត្តសញ្ញាបំបាត់កំហុសដើមសម្រាប់គំរូផ្លូវការ
-------------------------------------------------------

ឯកសារនិមិត្តសញ្ញាបំបាត់កំហុសដើមត្រូវបានផ្តល់ជូនសម្រាប់រាល់ការចេញផ្សាយ Godot ផ្លូវការ
ហើយអាចទាញយកបានពី `ការចេញផ្សាយ godot-builds <https://github.com/godotengine/godot-builds/releases/>`_។

ឧទាហរណ៍ ដើម្បីទទួលបាននិមិត្តសញ្ញាបំបាត់កំហុសដើមសម្រាប់កំណែ ``4.8-beta1``៖

- ចូលទៅកាន់ `ទំព័រចេញផ្សាយ 4.8-beta1 <https://github.com/godotengine/godot-builds/releases/tag/4.8-beta1>`_
- ទាញយកឯកសារចេញផ្សាយ ``Godot_v4.8-beta1_debugsymbols_android_release.zip``

ការទទួលបាននិមិត្តសញ្ញាបំបាត់កំហុសដើមសម្រាប់កំណែបង្កើតផ្ទាល់ខ្លួន
-----------------------------------------------------------------

គំរូដែលបាននាំចេញរបស់អ្នក និងនិមិត្តសញ្ញាបំបាត់កំហុសដើមរបស់វាត្រូវតែមកពី **ការបង្កើតដូចគ្នា (same build)**
ដូច្នេះអ្នកអាចប្រើនិមិត្តសញ្ញាផ្លូវការបានលុះត្រាតែអ្នកកំពុងប្រើ **គំរូនាំចេញផ្លូវការ**។
ប្រសិនបើអ្នកកំពុងបង្កើត **គំរូនាំចេញផ្ទាល់ខ្លួន** អ្នកត្រូវបង្កើតឯកសារនិមិត្តសញ្ញាដែលត្រូវគ្នាដោយខ្លួនឯង។

ដើម្បីធ្វើដូច្នោះ សូមបន្ថែម ``debug_symbols=yes separate_debug_symbols=yes`` ទៅក្នុងពាក្យបញ្ជាបង្កើត scons របស់អ្នក។
វានឹងបង្កើតឯកសារឈ្មោះ ``android-template-release-native-symbols.zip`` ដែលផ្ទុកនិមិត្តសញ្ញាបំបាត់កំហុសដើមសម្រាប់កំណែបង្កើតផ្ទាល់ខ្លួនរបស់អ្នក។

ឧទាហរណ៍៖

::

    scons platform=android target=template_release debug_symbols=yes separate_debug_symbols=yes generate_android_binaries=yes

ប្រសិនបើអ្នកកំពុងបង្កើតសម្រាប់ស្ថាបត្យកម្មច្រើន អ្នកគួរតែបញ្ចូល ``separate_debug_symbols=yes`` តែនៅក្នុងពាក្យបញ្ជាបង្កើតចុងក្រោយប៉ុណ្ណោះ
ស្រដៀងគ្នាទៅនឹងរបៀបដែល ``generate_android_binaries=yes`` ត្រូវបានប្រើ។

::

    scons platform=android arch=arm32 target=template_release debug_symbols=yes
    scons platform=android arch=arm64 target=template_release debug_symbols=yes
    scons platform=android arch=x86_32 target=template_release debug_symbols=yes
    scons platform=android arch=x86_64 target=template_release debug_symbols=yes separate_debug_symbols=yes generate_android_binaries=yes

ការផ្ទុកនិមិត្តសញ្ញាឡើងទៅ Google Play Console
----------------------------------------------

អនុវត្តតាមជំហានទាំងនេះដើម្បីផ្ទុកនិមិត្តសញ្ញាបំបាត់កំហុសដើមឡើង៖

1. បើក `Play Console <https://play.google.com/console>`_។
2. ជ្រើសរើសកម្មវិធីណាមួយ។
3. នៅក្នុងម៉ឺនុយខាងឆ្វេង សូមចូលទៅកាន់ ``Test and release > Latest releases and bundles``។

.. image:: img/play_console_latest_release_bundles.webp

4. ឥឡូវនេះ សូមជ្រើសរើស bundle ដែលពាក់ព័ន្ធ ហើយបើកវា។

.. image:: img/play_console_latest_release_bundles2.webp

5. ជ្រើសរើសផ្ទាំង ``Downloads`` ហើយរំកិលចុះទៅផ្នែក ``Assets``។

.. image:: img/play_console_app_bundle_explorer.webp

6. នៅជាប់ ``Native debug symbols`` សូមចុចលើរូបតំណាងព្រួញផ្ទុកឡើង។

.. image:: img/play_console_app_bundle_explorer2.webp

7. ជ្រើសរើស និងផ្ទុកឡើងនូវឯកសារនិមិត្តសញ្ញាបំបាត់កំហុសដើមដែលត្រូវគ្នាសម្រាប់កំណែបង្កើតនោះ។

.. image:: img/play_console_upload_native_debug_symbols.webp

ម្យ៉ាងទៀត អ្នកអាចផ្ទុកនិមិត្តសញ្ញាឡើងនៅពេលបង្កើតការចេញផ្សាយថ្មី៖

1. នៅលើទំព័រ Create release សូមរកមើល release bundle ថ្មីរបស់អ្នក។

.. image:: img/play_console_create_new_release.webp

2. ចុចលើម៉ឺនុយចុចបីនៅជាប់វា។
3. ជ្រើសរើស ``Upload native debug symbols (.zip)`` ពីម៉ឺនុយ។

.. image:: img/play_console_create_new_release2.webp

4. ជ្រើសរើស និងផ្ទុកឡើងនូវឯកសារនិមិត្តសញ្ញាបំបាត់កំហុសដើមដែលត្រូវគ្នាសម្រាប់កំណែបង្កើតនោះ។

ការបំប្លែងកំណត់ហេតុគាំងដោយដៃ (Manual Symbolication)
----------------------------------------------------

អ្នកក៏អាចបំប្លែងកំណត់ហេតុគាំងដោយដៃបានផងដែរ ដោយប្រើឧបករណ៍ `ndk-stack <https://developer.android.com/ndk/guides/ndk-stack>`_ ដែលមាននៅក្នុង Android NDK។

.. note::

    ប្រសិនបើអ្នកបានដំឡើង Android SDK រួចហើយ អ្នកអាចរកឃើញឧបករណ៍ ``ndk-stack`` នៅក្នុងថត ``ndk`` ក្នុងទីតាំង SDK របស់អ្នក។
    បើមិនដូច្នោះទេ អ្នកអាចទាញយក NDK ដោយផ្ទាល់ពី `ទំព័រទាញយក NDK <https://developer.android.com/ndk/downloads>`_។

1. ពន្លាឯកសារ zip និមិត្តសញ្ញាបំបាត់កំហុសដើមដែលអ្នកបានទាញយកពីមុន (ឬបង្កើតជាមួយកំណែបង្កើតផ្ទាល់ខ្លួនរបស់អ្នក)។
2. រក្សាទុកកំណត់ហេតុគាំងរបស់អ្នកទៅក្នុងឯកសារអត្ថបទ (ឧទាហរណ៍ ``crash.txt``)។

.. important::

    ``ndk-stack`` ស្វែងរកបន្ទាត់ដំបូងនៃសញ្ញាផ្កាយនៅពេលញែកកំណត់ហេតុគាំង។
    ត្រូវប្រាកដថា ``crash.txt`` របស់អ្នកចាប់ផ្តើមដោយបន្ទាត់ខាងក្រោម៖

    ::

        *** *** *** *** *** *** *** *** *** *** *** *** *** *** *** ***

3. ដំណើរការ ndk-stack ជាមួយផ្លូវទៅកាន់ថតនិមិត្តសញ្ញាដែលត្រូវគ្នានឹងស្ថាបត្យកម្ម CPU នៃការគាំង (ឧទាហរណ៍ ``arm64-v8a``)៖

::

    ndk-stack -sym path/to/native_debug_symbols/arm64-v8a/ -dump crash.txt

4. លទ្ធផលនឹងបង្ហាញដានដែលបានបំប្លែង ដោយបង្ហាញឈ្មោះឯកសារ និងលេខបន្ទាត់នៅក្នុងកូដប្រភពរបស់ Godot (ឬកំណែបង្កើតផ្ទាល់ខ្លួនរបស់អ្នក)។
