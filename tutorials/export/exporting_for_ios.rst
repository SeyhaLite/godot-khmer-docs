.. _doc_exporting_for_ios:

ការនាំចេញសម្រាប់ iOS
====================

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបនាំចេញគម្រោង Godot ទៅកាន់ iOS។
    ប្រសិនបើអ្នកកំពុងស្វែងរកការចងក្រងឯកសារគោលពីរនៃពុម្ពនាំចេញពីកូដប្រភពវិញ
    សូមអាន :ref:`doc_compiling_for_ios`។

ទាំងនេះគឺជាជំហានដើម្បីផ្ទុកគម្រោង Godot នៅក្នុង Xcode។ នេះអនុញ្ញាតឱ្យអ្នក
បង្កើត និងដាក់ឱ្យប្រើប្រាស់ទៅកាន់ឧបករណ៍ iOS បង្កើតកំណែចេញផ្សាយសម្រាប់ App Store និង
ធ្វើអ្វីៗផ្សេងទៀតដែលអ្នកអាចធ្វើបានជាធម្មតាជាមួយ Xcode។

.. attention::

    គម្រោងដែលសរសេរជា C# អាចត្រូវបាននាំចេញទៅ iOS ចាប់ពី Godot 4.2 ប៉ុន្តែការគាំទ្រ
    គឺជាការសាកល្បង (experimental) និង :ref:`មានដែនកំណត់មួយចំនួន <doc_c_sharp_platforms>`។

តម្រូវការ
---------

-  អ្នកត្រូវតែនាំចេញសម្រាប់ iOS ពីកុំព្យូទ័រដែលដំណើរការ macOS ដោយមានដំឡើង Xcode។
-  ទាញយកពុម្ពនាំចេញ Godot។ ប្រើម៉ឺនុយ Godot៖ Editor > Manage Export Templates

នាំចេញគម្រោង Godot ទៅកាន់ Xcode
--------------------------------

នៅក្នុងកម្មវិធីកែសម្រួល Godot សូមបើកបង្អួច **Export** ពីម៉ឺនុយ **Project**។ នៅពេល
បង្អួច Export បើក សូមចុច **Add..** ហើយជ្រើសរើស **iOS**។

ជម្រើស **App Store Team ID** និង (Bundle) **Identifier** នៅក្នុងប្រភេទ **Application**
គឺចាំបាច់។ ការទុកឱ្យទំនេរនឹងធ្វើឱ្យកម្មវិធីនាំចេញបោះកំហុស។ bundle ID ត្រូវតែមានតែមួយគត់។

.. note::

    bundle ID ត្រឹមត្រូវអាចមានតែតួអក្សរ និងលេខ សញ្ញាដក និងសញ្ញាចុច (``A-Z``, ``a-z``, ``0-9``, ``-``, និង ``.``) ប៉ុណ្ណោះ។
    Apple ណែនាំឱ្យប្រើទម្រង់ reverse-DNS (ឧទាហរណ៍ ``com.example.your-game``) នៃដែនដែលអ្នកជាម្ចាស់ ដូច្នេះ bundle ID របស់អ្នកត្រូវបានធានាថាមានតែមួយគត់។
    Bundle IDs មិនប្រកាន់អក្សរធំ-តូចទេ។ សូមមើល `CFBundleIdentifier <https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleidentifier>`__។

.. note:: | ប្រសិនបើអ្នកជួបប្រទះកំហុសក្នុងអំឡុងពេលនាំចេញស្រដៀងនឹង
          | ``JSON text did not start with array or object and option to allow fragments not set``
          | នោះវាអាចបណ្តាលមកពី **App Store Team ID** ដែលមានទម្រង់មិនត្រឹមត្រូវ!
          | កម្មវិធីនាំចេញរំពឹងថានឹងទទួលបានកូដ (ប្រវែង 10 តួអក្សរ) ដូចជា ``ABCDE12XYZ`` ហើយមិនមែនឧទាហរណ៍ ឈ្មោះរបស់អ្នកដូចដែល Xcode ចូលចិត្តបង្ហាញនៅក្នុងផ្ទាំង *Signing & Capabilities* នោះទេ។
          | អ្នកអាចស្វែងរកកូដនៅលើ `developer.apple.com <https://developer.apple.com/account/resources/certificates/list>`_ នៅជាប់នឹងឈ្មោះរបស់អ្នកនៅជ្រុងខាងស្តាំផ្នែកខាងលើ។

បន្ទាប់ពីអ្នកចុច **Export Project** នៅមានជម្រើសសំខាន់ពីរទៀត៖

  * **Path** គឺជាថតទទេមួយដែលនឹងផ្ទុកឯកសារគម្រោង Xcode ដែលបាននាំចេញ។
  * **File** នឹងជាឈ្មោះនៃគម្រោង Xcode និងឯកសារ និងថតជាក់លាក់នៃគម្រោងជាច្រើន។

.. image:: img/ios_export_file.webp

.. note:: មេរៀននេះប្រើ **exported_xcode_project_name** ប៉ុន្តែអ្នកនឹងប្រើឈ្មោះ
          គម្រោងរបស់អ្នក។ នៅពេលអ្នកឃើញ **exported_xcode_project_name**
          នៅក្នុងជំហានខាងក្រោម សូមជំនួសវាដោយឈ្មោះដែលអ្នកបានប្រើវិញ។

.. note:: ជៀសវាងការប្រើដកឃ្លានៅពេលអ្នកជ្រើសរើស **exported_xcode_project_name** របស់អ្នក ព្រោះ
          នេះអាចនាំឱ្យខូចឯកសារគម្រោង XCode របស់អ្នក។

នៅពេលការនាំចេញបញ្ចប់ ថតលទ្ធផលគួរតែមើលទៅដូចនេះ៖

.. image:: img/ios_export_output.webp


.. warning::

    កម្មវិធីត្រាប់តាម iOS (iOS simulator) គាំទ្រតែកម្មវិធីបង្ហាញរូបភាព ``Compatibility`` ប៉ុណ្ណោះ។

    Apple Silicon Macs អាចដំណើរការកម្មវិធី iOS ដោយផ្ទាល់ (natively) ដូច្នេះអ្នកអាចដំណើរការគម្រោង iOS ដែលបាននាំចេញ
    ដោយផ្ទាល់នៅលើ Apple Silicon Mac ដោយគ្មានដែនកំណត់របស់កម្មវិធីត្រាប់តាម iOS ឡើយ។

ការបើក **exported_xcode_project_name.xcodeproj** អនុញ្ញាតឱ្យអ្នកបង្កើត និងដាក់ឱ្យប្រើប្រាស់
ដូចកម្មវិធី iOS ដទៃទៀតដែរ។

ការពិចារណាលើការអភិវឌ្ឍន៍សកម្ម
-----------------------------

វិធីសាស្ត្រខាងលើបង្កើតគម្រោងដែលបាននាំចេញដែលអ្នកអាចបង្កើតសម្រាប់
ការចេញផ្សាយ ប៉ុន្តែអ្នកត្រូវនាំចេញឡើងវិញរាល់ពេលដែលអ្នកធ្វើការផ្លាស់ប្តូរនៅក្នុង Godot។

ខណៈពេលកំពុងអភិវឌ្ឍ អ្នកអាចពន្លឿនដំណើរការនេះដោយភ្ជាប់ឯកសារ
គម្រោង Godot របស់អ្នកដោយផ្ទាល់ទៅក្នុងកម្មវិធីរបស់អ្នក។

នៅក្នុងឧទាហរណ៍ខាងក្រោម៖

  * **exported_xcode_project_name** គឺជាឈ្មោះនៃកម្មវិធី iOS ដែលបាននាំចេញ (ដូចខាងលើ)។
  * **godot_project_to_export** គឺជាឈ្មោះនៃគម្រោង Godot។

.. note:: **godot_project_to_export** មិនត្រូវដូចគ្នានឹង **exported_xcode_project_name** ទេ
          ដើម្បីការពារបញ្ហាការចុះហត្ថលេខានៅក្នុង Xcode។

ជំហានដើម្បីភ្ជាប់ថតគម្រោង Godot ទៅកាន់ Xcode
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. ចាប់ផ្តើមពីគម្រោង iOS ដែលបាននាំចេញ (អនុវត្តតាមជំហានខាងលើ)។
2. នៅក្នុង Finder អូសថតគម្រោង Godot ទៅក្នុងកម្មវិធីរុករកឯកសារ Xcode។

.. image:: img/ios_export_add_dir.webp

3. នៅក្នុងប្រអប់ ត្រូវប្រាកដថាជ្រើសរើស Action: **Reference files in place** និង Groups: **Create folders**។ ដកធីក Targets: **exported_xcode_project_name**។

.. image:: img/ios_export_file_ref.webp

4. មើលថត **godot_project_to_export** នៅក្នុងកម្មវិធីរុករកឯកសារ Xcode។

5. ជ្រើសរើសគម្រោង godot នៅក្នុង Project navigator។ បន្ទាប់មកនៅផ្នែកម្ខាងទៀតនៃបង្អួច XCode នៅក្នុង File Inspector សូមធ្វើការជ្រើសរើសទាំងនេះ៖

  * **Location**៖ Relative to Project
  * **Build Rules**៖ Apply Once to Folder
  * បន្ថែមគម្រោងរបស់អ្នកទៅ **Target Membership**

.. image:: img/ios_export_file_inspector.webp

.. image:: img/ios_export_target_membership.webp

7. លុប **exported_xcode_project_name.pck** ចេញពីគម្រោង Xcode នៅក្នុង project navigator។

.. image:: img/ios_export_delete_pck.webp

8. បើក **exported_xcode_project_name-Info.plist** ហើយបន្ថែមលក្ខណៈសម្បត្តិខ្សែអក្សរ (string property) ដែលមានឈ្មោះថា
**godot_path** (នេះគឺជាឈ្មោះ key ពិតប្រាកដ) ជាមួយនឹងតម្លៃ **godot_project_to_export**
(នេះគឺជាឈ្មោះគម្រោងរបស់អ្នក)

.. image:: img/ios_export_set_path.webp

រួចរាល់ហើយ! ឥឡូវនេះអ្នកអាចកែសម្រួលគម្រោងរបស់អ្នកនៅក្នុងកម្មវិធីកែសម្រួល Godot ហើយបង្កើតវា
នៅក្នុង Xcode នៅពេលអ្នកចង់ដំណើរការវានៅលើឧបករណ៍។

កម្មវិធីជំនួយ (Plugins) សម្រាប់ iOS
-----------------------------------

កម្មវិធីជំនួយ iOS ពិសេសអាចត្រូវបានប្រើនៅក្នុង Godot។ សូមមើលទំព័រ
:ref:`doc_ios_plugin`។

អថេរបរិស្ថាន (Environment variables)
-------------------------------------

អ្នកអាចប្រើអថេរបរិស្ថានខាងក្រោមដើម្បីកំណត់ជម្រើសនាំចេញនៅខាងក្រៅ
កម្មវិធីកែសម្រួល។ ក្នុងអំឡុងពេលដំណើរការនាំចេញ អថេរទាំងនេះបដិសេធតម្លៃដែលអ្នកបានកំណត់នៅក្នុង
ម៉ឺនុយនាំចេញ។

.. list-table:: អថេរបរិស្ថាននាំចេញ iOS
   :header-rows: 1

   * - ជម្រើសនាំចេញ
     - អថេរបរិស្ថាន
   * - ការអ៊ិនគ្រីប / ពាក្យសម្ងាត់អ៊ិនគ្រីប (Encryption / Encryption Key)
     - ``GODOT_SCRIPT_ENCRYPTION_KEY``
   * - ជម្រើស / Application / Provisioning Profile UUID Debug
     - ``GODOT_IOS_PROVISIONING_PROFILE_UUID_DEBUG``
   * - ជម្រើស / Application / Provisioning Profile UUID Release
     - ``GODOT_IOS_PROVISIONING_PROFILE_UUID_RELEASE``

ការដោះស្រាយបញ្ហា
-----------------

xcode-select ចង្អុលទៅទីតាំង SDK ខុស
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

xcode-select គឺជាឧបករណ៍ដែលភ្ជាប់មកជាមួយ Xcode ហើយក្នុងចំណោមរឿងផ្សេងទៀត ចង្អុលទៅ iOS SDKs នៅលើ Mac របស់អ្នក។
ប្រសិនបើអ្នកបានដំឡើង Xcode បើកវា យល់ព្រមលើកិច្ចព្រមព្រៀងអាជ្ញាប័ណ្ណ និងដំឡើងឧបករណ៍បន្ទាត់ពាក្យបញ្ជា
xcode-select គួរតែចង្អុលទៅទីតាំងត្រឹមត្រូវសម្រាប់ iPhone SDK។
ប្រសិនបើវាមិនដូច្នោះទេ Godot នឹងបរាជ័យក្នុងការនាំចេញទៅ iOS ជាមួយនឹងកំហុសដែលអាចមើលទៅដូចនេះ៖

::

    MSB3073: The command ""clang" <LOTS OF PATHS AND COMMAND LINE ARGUMENTS HERE>
    "/Library/Developer/CommandLineTools/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk"" exited with code 1.

ក្នុងករណីនេះ Godot កំពុងព្យាយាមស្វែងរកថត ``Platforms`` ដែលមាន iPhone SDK នៅក្នុងថត
``/Library/Developer/CommandLineTools/`` ប៉ុន្តែថត ``Platforms`` ដែលមាន iPhone SDK គឺ
មានទីតាំងនៅក្រោម ``/Applications/Xcode.app/Contents/Developer`` ឯណោះ។ ដើម្បីផ្ទៀងផ្ទាត់រឿងនេះ អ្នកអាចបើក
Terminal ហើយដំណើរការពាក្យបញ្ជាខាងក្រោមដើម្បីមើលថាតើ xcode-select ចង្អុលទៅណា៖

::

    xcode-select -p

ដើម្បីជួសជុល xcode-select ដែលចង្អុលទៅទីតាំងខុស សូមបញ្ចូលពាក្យបញ្ជានេះនៅក្នុង Terminal៖

::

    sudo xcode-select -switch /Applications/Xcode.app

បន្ទាប់ពីដំណើរការពាក្យបញ្ជានេះ Godot គួរតែអាចនាំចេញទៅ iOS ដោយជោគជ័យ។

ជម្រើសនាំចេញ (Export options)
-----------------------------

អ្នកអាចស្វែងរកបញ្ជីពេញលេញនៃជម្រើសនាំចេញដែលមាននៅក្នុង
ឯកសារយោងថ្នាក់ :ref:`class_EditorExportPlatformIOS`។
