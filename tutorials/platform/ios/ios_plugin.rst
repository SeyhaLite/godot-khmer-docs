:article_outdated: True

.. _doc_ios_plugin:

ការបង្កើតកម្មវិធីជំនួយ iOS
===========================

ទំព័រនេះពន្យល់អំពីអ្វីដែលកម្មវិធីជំនួយ iOS អាចធ្វើបានសម្រាប់អ្នក របៀបប្រើប្រាស់កម្មវិធីជំនួយដែលមានស្រាប់ និងជំហានដើម្បីសរសេរកូដកម្មវិធីជំនួយថ្មីមួយ។

កម្មវិធីជំនួយ iOS អនុញ្ញាតឱ្យអ្នកប្រើប្រាស់បណ្ណាល័យភាគីទីបី និងគាំទ្រមុខងារជាក់លាក់សម្រាប់ iOS ដូចជា ការទិញក្នុងកម្មវិធី (In-App Purchases) ការរួមបញ្ចូល GameCenter ការគាំទ្រ ARKit និងជាច្រើនទៀត។

ការផ្ទុក និងប្រើប្រាស់កម្មវិធីជំនួយដែលមានស្រាប់
-----------------------------------------------

កម្មវិធីជំនួយ iOS ទាមទារឯកសារកំណត់រចនាសម្ព័ន្ធ ``.gdip`` ឯកសារគោលពីរ (binary file) ដែលអាចជាបណ្ណាល័យឋិតិវន្ត ``.a`` ឬ ``.xcframework`` ដែលមានផ្ទុកបណ្ណាល័យឋិតិវន្ត ``.a`` និងភាពអាស្រ័យផ្សេងទៀតដែលអាចមាន។ ដើម្បីប្រើវា អ្នកត្រូវ៖

1. ចម្លងឯកសាររបស់កម្មវិធីជំនួយទៅក្នុងថត ``res://ios/plugins`` នៃគម្រោង Godot របស់អ្នក។ អ្នកក៏អាចដាក់ជាក្រុមនូវឯកសារនៅក្នុងថតរងមួយផងដែរ ដូចជា ``res://ios/plugins/my_plugin``។

2. កម្មវិធីកែសម្រួល Godot នឹងរកឃើញ និងនាំចូលឯកសារ ``.gdip`` នៅក្នុង ``res://ios/plugins`` និងថតរងរបស់វាដោយស្វ័យប្រវត្តិ។

3. អ្នកអាចស្វែងរក និងបើកដំណើរការកម្មវិធីជំនួយដែលបានរកឃើញដោយចូលទៅកាន់ Project -> Export... -> iOS ហើយនៅក្នុងផ្ទាំង Options សូមរំកិលទៅផ្នែក Plugins។

.. image:: img/ios_export_preset_plugins_section.png

នៅពេលកម្មវិធីជំនួយត្រូវបានបើកដំណើរការ អ្នកអាចចូលប្រើវានៅក្នុងកូដរបស់អ្នកដោយប្រើ ``Engine.get_singleton()``៖

::

    if Engine.has_singleton("MyPlugin"):
        var singleton = Engine.get_singleton("MyPlugin")
        print(singleton.foo())

.. note::

   ឯកសាររបស់កម្មវិធីជំនួយត្រូវតែស្ថិតនៅក្នុងថត ``res://ios/plugins/`` ឬថតរង បើមិនដូច្នោះទេ កម្មវិធីកែសម្រួល Godot នឹងមិនរកឃើញពួកវាដោយស្វ័យប្រវត្តិឡើយ។

ការបង្កើតកម្មវិធីជំនួយ iOS
--------------------------

ជាស្នូល កម្មវិធីជំនួយ Godot iOS គឺជាបណ្ណាល័យ iOS (ឯកសារបណ្ណសារ *.a* ឬ *.xcframework* ដែលផ្ទុកបណ្ណាល័យឋិតិវន្ត) ដែលមានតម្រូវការដូចខាងក្រោម៖

- បណ្ណាល័យត្រូវតែមានភាពអាស្រ័យលើឯកសារក្បាល (headers) របស់ម៉ាស៊ីន Godot។

- បណ្ណាល័យត្រូវតែភ្ជាប់មកជាមួយឯកសារកំណត់រចនាសម្ព័ន្ធ ``.gdip``។

កម្មវិធីជំនួយ iOS អាចមានមុខងារដូចគ្នាទៅនឹងម៉ូឌុល Godot ប៉ុន្តែផ្តល់ភាពបត់បែនជាង និងមិនតម្រូវឱ្យបង្កើតម៉ាស៊ីនឡើងវិញទេ។

ខាងក្រោមនេះជាជំហានដើម្បីចាប់ផ្តើមអភិវឌ្ឍកម្មវិធីជំនួយ។ យើងសូមណែនាំឱ្យប្រើ `Xcode <https://developer.apple.com/develop/>`_ ជាបរិស្ថានអភិវឌ្ឍន៍របស់អ្នក។

.. seealso:: `កម្មវិធីជំនួយ Godot iOS <https://github.com/godotengine/godot-ios-plugins>`_។

    `គំរូកម្មវិធីជំនួយ Godot iOS <https://github.com/naithar/godot_ios_plugin>`_ ផ្តល់ឱ្យអ្នកនូវកូដគំរូទាំងអស់ដែលអ្នកត្រូវការដើម្បីចាប់ផ្តើមកម្មវិធីជំនួយ iOS របស់អ្នក។


ដើម្បីបង្កើតកម្មវិធីជំនួយ iOS៖

1. បង្កើតបណ្ណាល័យឋិតិវន្ត Objective-C សម្រាប់កម្មវិធីជំនួយរបស់អ្នកនៅក្នុង Xcode។

2. បន្ថែមឯកសារក្បាលរបស់ម៉ាស៊ីន Godot ជាភាពអាស្រ័យសម្រាប់បណ្ណាល័យកម្មវិធីជំនួយរបស់អ្នកនៅក្នុង ``HEADER_SEARCH_PATHS``។ អ្នកអាចរកឃើញការកំណត់នៅក្នុងផ្ទាំង ``Build Settings``៖

    - ទាញយកកូដប្រភពរបស់ម៉ាស៊ីន Godot ពី `ទំព័រ GitHub របស់ Godot <https://github.com/godotengine/godot>`_។

    - ដំណើរការ SCons ដើម្បីបង្កើតឯកសារក្បាល។ អ្នកអាចស្វែងយល់ពីដំណើរការនេះដោយអាន :ref:`doc_compiling_for_ios`។ អ្នកមិនចាំបាច់រង់ចាំការចងក្រងបញ្ចប់ដើម្បីបន្តទៅមុខទេ ព្រោះឯកសារក្បាលត្រូវបានបង្កើតមុនពេលម៉ាស៊ីនចាប់ផ្តើមចងក្រង។

    - អ្នកគួរតែប្រើឯកសារក្បាលដូចគ្នាសម្រាប់កម្មវិធីជំនួយ iOS និងសម្រាប់គំរូនាំចេញ iOS។

3. នៅក្នុងផ្ទាំង ``Build Settings`` សូមកំណត់ទង់ចងក្រង (compilation flags) សម្រាប់បណ្ណាល័យឋិតិវន្តរបស់អ្នកនៅក្នុង ``OTHER_CFLAGS``។ ទង់សំខាន់បំផុតគឺ ``-fcxx-modules``, ``-fmodules`` និង ``-DDEBUG`` ប្រសិនបើអ្នកត្រូវការការគាំទ្រការបំបាត់កំហុស (debug)។ ទង់ផ្សេងទៀតគួរតែដូចគ្នាទៅនឹងទង់ដែលអ្នកប្រើដើម្បីចងក្រង Godot។ ឧទាហរណ៍៖

::

    -DPTRCALL_ENABLED -DDEBUG_ENABLED -DDEBUG_MEMORY_ALLOC -DDISABLE_FORCED_INLINE -DTYPED_METHOD_BIND

4. បន្ថែមតក្កវិជ្ជាដែលត្រូវការសម្រាប់កម្មវិធីជំនួយរបស់អ្នក ហើយបង្កើតបណ្ណាល័យរបស់អ្នកដើម្បីបង្កើតឯកសារ ``.a``។ អ្នកទំនងជានឹងត្រូវបង្កើតឯកសារ ``.a`` សម្រាប់ទាំងគោលដៅ ``debug`` និង ``release``។ អាស្រ័យលើតម្រូវការរបស់អ្នក សូមជ្រើសរើសមួយ ឬទាំងពីរ។ ប្រសិនបើអ្នកត្រូវការឯកសារ ``.a`` ទាំង debug និង release ឈ្មោះរបស់ពួកវាគួរតែត្រូវតាមទម្រង់ខាងក្រោម៖ ``[PluginName].[TargetType].a``។ អ្នកក៏អាចបង្កើតបណ្ណាល័យឋិតិវន្តជាមួយនឹងការកំណត់រចនាសម្ព័ន្ធ SCons របស់អ្នកផងដែរ។

5. ប្រព័ន្ធកម្មវិធីជំនួយ iOS ក៏គាំទ្រឯកសារ ``.xcframework`` ផងដែរ។ ដើម្បីបង្កើតវា អ្នកអាចប្រើពាក្យបញ្ជាដូចជា៖

::

    xcodebuild -create-xcframework -library [DeviceLibrary].a -library [SimulatorLibrary].a -output [PluginName].xcframework

6. បង្កើតឯកសារកំណត់រចនាសម្ព័ន្ធកម្មវិធីជំនួយ Godot iOS ដើម្បីជួយប្រព័ន្ធរកឃើញ និងផ្ទុកកម្មវិធីជំនួយរបស់អ្នក៖

    -   ផ្នែកបន្ថែមឯកសារកំណត់រចនាសម្ព័ន្ធត្រូវតែជា ``gdip`` (ឧ.៖ ``MyPlugin.gdip``)។

    -   ទម្រង់ឯកសារកំណត់រចនាសម្ព័ន្ធមានដូចខាងក្រោម៖

    ::

            [config]
            name="MyPlugin"
            binary="MyPlugin.a"

            initialization="init_my_plugin"
            deinitialization="deinit_my_plugin"

            [dependencies]
            linked=[]
            embedded=[]
            system=["Foundation.framework"]

            capabilities=["arkit", "metal"]

            files=["data.json"]

            linker_flags=["-ObjC"]

            spm_packages=[
                {
                    "url": "https://github.com/googleads/swift-package-manager-google-mobile-ads.git",
                    "version": "12.14.0",
                    "products": ["GoogleMobileAds"]
                }
            ]

            [plist]
            PlistKeyWithDefaultType="Some Info.plist key you might need"
            StringPlistKey:string="String value"
            IntegerPlistKey:integer=42
            BooleanPlistKey:boolean=true
            RawPlistKey:raw="
            <array>
                <string>UIInterfaceOrientationPortrait</string>
            </array>
            "
            StringPlistKeyToInput:string_input="Type something"

ផ្នែក ``config`` និងវាលរបស់វាគឺចាំបាច់ ហើយត្រូវបានកំណត់ដូចខាងក្រោម៖

    -   **name**: ឈ្មោះរបស់កម្មវិធីជំនួយ

    -   **binary**: នេះគួរតែជាផ្លូវឯកសារនៃឯកសារបណ្ណាល័យកម្មវិធីជំនួយ (``a`` ឬ ``xcframework``)។

        -   ផ្លូវឯកសារអាចជាផ្លូវទាក់ទង (ឧ.៖ ``MyPlugin.a``, ``MyPlugin.xcframework``) ដែលក្នុងករណីនោះវាទាក់ទងទៅនឹងថតដែលឯកសារ ``gdip`` ស្ថិតនៅ។
        -   ផ្លូវឯកសារអាចជាផ្លូវដាច់ខាត៖ ``res://some_path/MyPlugin.a`` ឬ ``res://some_path/MyPlugin.xcframework``។
        -   ក្នុងករណីដែលអ្នកត្រូវការការប្រើប្រាស់បណ្ណាល័យច្រើនគោលដៅ (multitarget) ឈ្មោះឯកសារគួរតែជា ``MyPlugin.a`` ហើយឯកសារ ``.a`` គួរតែត្រូវបានដាក់ឈ្មោះថា ``MyPlugin.release.a`` និង ``MyPlugin.debug.a``។
        -   ក្នុងករណីដែលអ្នកប្រើបណ្ណាល័យ ``xcframework`` ច្រើនគោលដៅ ឈ្មោះឯកសាររបស់ពួកវានៅក្នុងការកំណត់រចនាសម្ព័ន្ធគួរតែជា ``MyPlugin.xcframework``។ ឯកសារ ``.xcframework`` គួរតែត្រូវបានដាក់ឈ្មោះថា ``MyPlugin.release.xcframework`` និង ``MyPlugin.debug.xcframework``។

ផ្នែក ``dependencies`` និង ``plist`` គឺជាជម្រើស ហើយត្រូវបានកំណត់ដូចខាងក្រោម៖

    -   **dependencies**:

        -   **linked**: ផ្ទុកបញ្ជីនៃ iOS frameworks ដែលកម្មវិធី iOS គួរតែត្រូវបានភ្ជាប់ (linked) ជាមួយ។

        -   **embedded**: ផ្ទុកបញ្ជីនៃ iOS frameworks ឬបណ្ណាល័យដែលគួរតែត្រូវបានទាំងភ្ជាប់ និងបង្កប់ (embedded) ទៅក្នុងកម្មវិធី iOS លទ្ធផល។

        -   **system**: ផ្ទុកបញ្ជីនៃ iOS system frameworks ដែលត្រូវការសម្រាប់កម្មវិធីជំនួយ។

        -   **capabilities**: ផ្ទុកបញ្ជីនៃសមត្ថភាព iOS ដែលត្រូវការសម្រាប់កម្មវិធីជំនួយ។ បញ្ជីនៃសមត្ថភាពដែលអាចប្រើបានអាចរកឃើញនៅ `ទំព័រឯកសារ Apple UIRequiredDeviceCapabilities <https://developer.apple.com/documentation/bundleresources/information_property_list/uirequireddevicecapabilities>`_។

        -   **files**: ផ្ទុកបញ្ជីនៃឯកសារដែលគួរតែត្រូវបានចម្លងនៅពេលនាំចេញ។ វាមានប្រយោជន៍សម្រាប់ឯកសារទិន្នន័យ ឬរូបភាព។

        -   **linker_flags**: ផ្ទុកបញ្ជីនៃ linker flags ដែលត្រូវបន្ថែមទៅក្នុងគម្រោង Xcode នៅពេលនាំចេញកម្មវិធីជំនួយ។

        -   **spm_packages**: ផ្ទុកបញ្ជីនៃភាពអាស្រ័យ Swift Package Manager ដោយបញ្ជាក់កំណែពិតប្រាកដ។ កញ្ចប់នីមួយៗគួរតែជា `Dictionary` ដែលមាន ``url`` (string), ``version`` (string, កំណែពិតប្រាកដ) និង ``products`` (array នៃ strings, រាយបញ្ជីបណ្ណាល័យដែលត្រូវភ្ជាប់)។

    -   **plist**: គួរតែមាន keys និង values ដែលគួរមាននៅក្នុងឯកសារ ``Info.plist``។

        -   បន្ទាត់នីមួយៗគួរតែអនុវត្តតាមទម្រង់៖ ``KeyName:KeyType=KeyValue``
        -   តម្លៃដែលគាំទ្រសម្រាប់ ``KeyType`` គឺ ``string``, ``integer``, ``boolean``, ``raw``, ``string_input``
        -   ប្រសិនបើមិនមានប្រភេទណាត្រូវបានប្រើទេ (ឧ.៖ ``KeyName="KeyValue"``) ប្រភេទ ``string`` នឹងត្រូវបានប្រើ។
        -   ប្រសិនបើប្រភេទ ``raw`` ត្រូវបានប្រើ តម្លៃសម្រាប់ key ដែលត្រូវគ្នានឹងត្រូវបានរក្សាទុកក្នុង ``Info.plist`` ដូចដើម។
        -   ប្រសិនបើប្រភេទ ``string_input`` ត្រូវបានប្រើ អ្នកនឹងអាចកែប្រែតម្លៃនៅក្នុងផ្ទាំង Export បាន។
