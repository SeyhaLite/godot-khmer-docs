.. _doc_embedding_in_android_projects:

ការបង្កប់ Godot នៅក្នុងគម្រោង Android
=====================================

Godot Engine អាចត្រូវបានបង្កប់នៅក្នុងកម្មវិធី ឬបណ្ណាល័យ Android
ដែលអនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍បន្ថែមសមត្ថភាពពេញលេញរបស់ម៉ាស៊ីនទៅក្នុងគម្រោងរបស់ពួកគេ។

សមាសភាគដែលបង្ហោះម៉ាស៊ីនដែលបានបង្កប់ទទួលខុសត្រូវក្នុងការជំរុញវដ្តជីវិតរបស់ម៉ាស៊ីនតាមរយៈ Android APIs របស់វា។
APIs ទាំងនេះក៏អាចត្រូវបានប្រើដើម្បីផ្តល់ទំនាក់ទំនងទ្វេទិសរវាងម្ចាស់ផ្ទះ (host) និង
Godot instance ដែលបានបង្កប់ ដែលអនុញ្ញាតឱ្យមានការគ្រប់គ្រងកាន់តែប្រសើរលើបទពិសោធន៍ដែលចង់បាន។

យើងបង្ហាញពីរបៀបដែលវាត្រូវបានធ្វើដោយប្រើកម្មវិធី Android គំរូមួយដែលបង្កប់ Godot Engine ជា Android view
ហើយប្រើវាដើម្បីបង្ហាញគំរូ 3D glTF។

កម្មវិធីគំរូ `GLTF Viewer <https://github.com/m4gr3d/Godot-Android-Samples/tree/master/apps/gltf_viewer>`_
ប្រើ `សមាសភាគ Android RecyclerView <https://developer.android.com/develop/ui/views/layout/recyclerview>`_ ដើម្បីបង្កើត
បញ្ជីធាតុ glTF ដែលបំពេញពី `កញ្ចប់ Food Kit របស់ Kenney <https://kenney.nl/assets/food-kit>`_។
នៅពេលធាតុមួយនៅលើបញ្ជីត្រូវបានជ្រើសរើស តក្កវិជ្ជារបស់កម្មវិធីធ្វើអន្តរកម្មជាមួយ Godot Engine ដែលបានបង្កប់ដើម្បីបង្ហាញ
ធាតុ glTF ដែលបានជ្រើសរើសជាគំរូ 3D។

.. image:: img/gltf_viewer_sample_app_screenshot.webp

កូដប្រភពរបស់កម្មវិធីគំរូអាចរកឃើញ `នៅលើ GitHub <https://github.com/m4gr3d/Godot-Android-Samples/tree/master/apps/gltf_viewer>`_។
អនុវត្តតាមការណែនាំនៅក្នុង `README របស់វា <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/README.md>`_ ដើម្បីបង្កើត និងដំឡើងវា។

ខាងក្រោមនេះយើងបំបែកជំហានដែលប្រើដើម្បីបង្កើតកម្មវិធី GLTF Viewer។

.. warning::

  មានតែ Godot Engine instance មួយប៉ុណ្ណោះដែលត្រូវបានគាំទ្រក្នុងមួយដំណើរការ Android (Android process)។
  អ្នកអាចកំណត់រចនាសម្ព័ន្ធដំណើរការដែល Android Activity ដំណើរការក្រោមដោយប្រើ `គុណលក្ខណៈ android:process <https://developer.android.com/guide/topics/manifest/activity-element#proc>`_។

.. warning::

  ព្រឹត្តិការណ៍កំណត់រចនាសម្ព័ន្ធប្តូរទំហំ / ទិសដៅដោយស្វ័យប្រវត្តិមិនត្រូវបានគាំទ្រទេ ហើយអាចបណ្តាលឱ្យគាំង។
  អ្នកអាចបិទព្រឹត្តិការណ៍ទាំងនោះ៖

  - ដោយចាក់សោទៅទិសដៅជាក់លាក់មួយដោយប្រើ `គុណលក្ខណៈ android:screenOrientation <https://developer.android.com/guide/topics/manifest/activity-element#screen>`_។
  - ដោយប្រកាសថា Activity នឹងដោះស្រាយព្រឹត្តិការណ៍កំណត់រចនាសម្ព័ន្ធទាំងនេះដោយប្រើ `គុណលក្ខណៈ android:configChanges <https://developer.android.com/guide/topics/manifest/activity-element#config>`_។

១. ការរៀបចំដំបូងនៃកម្មវិធី Android
-----------------------------------

.. note::

  កម្មវិធីគំរូ Android ត្រូវបានបង្កើតឡើងដោយប្រើ `Android Studio <https://developer.android.com/studio>`_
  និងប្រើ `Gradle <https://developer.android.com/build>`_ ជាប្រព័ន្ធបង្កើត (build system)។

  ប្រព័ន្ធអេកូឡូស៊ី Android ផ្តល់នូវឧបករណ៍ IDEs និងប្រព័ន្ធបង្កើតជាច្រើនសម្រាប់បង្កើតកម្មវិធី Android
  ដូច្នេះសូមប្រើអ្វីដែលអ្នកធ្លាប់ស្គាល់ ហើយធ្វើបច្ចុប្បន្នភាពជំហានខាងក្រោមតាមនោះ។


- រៀបចំគម្រោងកម្មវិធី Android។ វាអាចជាគម្រោងទទេថ្មីស្រឡាង ឬគម្រោងដែលមានស្រាប់
- បន្ថែម `ភាពអាស្រ័យ maven សម្រាប់បណ្ណាល័យ Godot Android <https://central.sonatype.com/artifact/org.godotengine/godot>`_

  - ប្រសិនបើប្រើ ``gradle`` សូមបន្ថែមដូចខាងក្រោមទៅផ្នែក ``dependency`` នៃឯកសារ gradle build របស់កម្មវិធី។ ត្រូវប្រាកដថាធ្វើបច្ចុប្បន្នភាព ``<version>`` ទៅកំណែចុងក្រោយបំផុតនៃបណ្ណាល័យ Godot Android៖

  .. code-block:: groovy

    implementation("org.godotengine:godot:<version>")

- ប្រសិនបើប្រើ ``gradle`` សូមបញ្ចូលការកំណត់រចនាសម្ព័ន្ធ ``aaptOptions`` ខាងក្រោមនៅក្រោមផ្នែក ``android > defaultConfig`` នៃឯកសារ gradle build របស់កម្មវិធី។ ការធ្វើដូចនេះអនុញ្ញាតឱ្យ ``gradle`` បញ្ចូលថតលាក់របស់ Godot នៅពេលបង្កើតឯកសារគោលពីររបស់កម្មវិធី។

  - ប្រសិនបើប្រព័ន្ធបង្កើតរបស់អ្នកមិនគាំទ្រថតលាក់ទេ អ្នកអាច
    កំណត់រចនាសម្ព័ន្ធគម្រោង Godot កុំឱ្យប្រើថតលាក់ដោយដកធីក
    :ref:`Application > Config > Use Hidden Project Data Directory <class_ProjectSettings_property_application/config/use_hidden_project_data_directory>`
    នៅក្នុង Project Settings។

.. code-block:: groovy

  android {

    defaultConfig {
        // The default ignore pattern for the 'assets' directory includes hidden files and
        // directories which are used by Godot projects, so we override it with the following.
        aaptOptions {
            ignoreAssetsPattern "!.svn:!.git:!.gitignore:!.ds_store:!*.scc:<dir>_*:!CVS:!thumbs.db:!picasa.ini:!*~"
        }
      ...

- បង្កើត / ធ្វើបច្ចុប្បន្នភាព Activity របស់កម្មវិធីដែលនឹងបង្ហោះ Godot Engine instance។ សម្រាប់កម្មវិធីគំរូ នេះគឺជា `MainActivity <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/src/main/java/fhuyakou/godot/app/android/gltfviewer/MainActivity.kt>`_

  - Host Activity គួរតែអនុវត្ត `ចំណុចប្រទាក់ GodotHost <https://javadoc.io/doc/org.godotengine/godot/latest/org/godotengine/godot/GodotHost.html>`_
  - កម្មវិធីគំរូប្រើ `Fragments <https://developer.android.com/guide/fragments>`_ ដើម្បីរៀបចំ UI របស់វា ដូច្នេះវាប្រើប្រាស់ `GodotFragment <https://javadoc.io/doc/org.godotengine/godot/latest/org/godotengine/godot/GodotFragment.html>`_ ដែលជាសមាសភាគ fragment ផ្តល់ដោយបណ្ណាល័យ Godot Android ដើម្បីបង្ហោះ និងគ្រប់គ្រង Godot Engine instance ដោយស្វ័យប្រវត្តិ។

  .. code-block:: kotlin

    private var godotFragment: GodotFragment? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        setContentView(R.layout.activity_main)

        val currentGodotFragment = supportFragmentManager.findFragmentById(R.id.godot_fragment_container)
        if (currentGodotFragment is GodotFragment) {
            godotFragment = currentGodotFragment
        } else {
            godotFragment = GodotFragment()
            supportFragmentManager.beginTransaction()
                .replace(R.id.godot_fragment_container, godotFragment!!)
                .commitNowAllowingStateLoss()
        }

        ...

.. note::

  បណ្ណាល័យ Godot Android ផ្តល់នូវ `GodotActivity <https://javadoc.io/doc/org.godotengine/godot/latest/org/godotengine/godot/GodotActivity.html>`_ ដែលជាសមាសភាគ Activity អរូបីដែលអាចត្រូវបានពង្រីកដើម្បីបង្ហោះ និងគ្រប់គ្រង Godot Engine instance ដោយស្វ័យប្រវត្តិ។

  ហើយគម្រោង Godot ដែលបានបង្កប់ផ្តល់នូវ `GodotApp <https://github.com/godotengine/godot/blob/master/platform/android/java/app/dataLib/src/main/java/com/godot/game/GodotApp.java>`_
  ដែលជាការអនុវត្តនៃ ``GodotActivity`` ដែលអាចត្រូវបានប្រើជា Activity ឯករាជ្យរួចជាស្រេច
  ដើម្បីបើកដំណើរការ និងគ្រប់គ្រងគម្រោង Godot ដែលបានបង្កប់នៅក្នុង Activity ផ្ទាល់ខ្លួនរបស់វា។

  ម្យ៉ាងទៀត កម្មវិធីអាចបង្កើត `Godot <https://javadoc.io/doc/org.godotengine/godot/latest/org/godotengine/godot/Godot.html>`_ instance ដោយផ្ទាល់ បង្ហោះ និងគ្រប់គ្រងវាដោយខ្លួនឯង។

- ដោយប្រើ `GodotHost#getHostPlugins(...) <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/src/main/java/fhuyakou/godot/app/android/gltfviewer/MainActivity.kt#L55>`_ កម្មវិធីគំរូបង្កើត `runtime GodotPlugin instance <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/src/main/java/fhuyakou/godot/app/android/gltfviewer/AppPlugin.kt>`_ ដែលត្រូវបានប្រើដើម្បីផ្ញើ :ref:`សញ្ញា (signals) <doc_signals>` ទៅកាន់ស្គ្រីបគម្រោង Godot ដែលបានបង្កប់។

  - runtime ``GodotPlugin`` ក៏អាចត្រូវបានប្រើដោយស្គ្រីបគម្រោង Godot ដែលបានបង្កប់ដើម្បីចូលប្រើវិធីសាស្ត្រពីគម្រោង Android ម្ចាស់ផ្ទះផងដែរ។ សម្រាប់ព័ត៌មានបន្ថែម សូមមើល :ref:`កម្មវិធីជំនួយ Godot Android <doc_android_plugin>`។

- បន្ថែមតក្កវិជ្ជាបន្ថែមណាមួយដែលនឹងត្រូវប្រើដោយកម្មវិធីរបស់អ្នក

  - សម្រាប់កម្មវិធីគំរូ នេះរួមបញ្ចូលការបន្ថែម `fragment ItemsSelectionFragment <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/src/main/java/fhuyakou/godot/app/android/gltfviewer/ItemsSelectionFragment.kt>`_ (និងថ្នាក់ពាក់ព័ន្ធ) ដែលជា fragment ប្រើដើម្បីបង្កើត និងបង្ហាញបញ្ជីធាតុ glTF

- បើកឯកសារ ``AndroidManifest.xml`` ហើយកំណត់រចនាសម្ព័ន្ធទិសដៅប្រសិនបើចាំបាច់ដោយប្រើ `គុណលក្ខណៈ android:screenOrientation <https://developer.android.com/guide/topics/manifest/activity-element#screen>`_

  - ប្រសិនបើចាំបាច់ បិទការប្តូរទំហំ / ការផ្លាស់ប្តូរទិសដៅដោយស្វ័យប្រវត្តិដោយប្រើ `គុណលក្ខណៈ android:configChanges <https://developer.android.com/guide/topics/manifest/activity-element#config>`_

.. code-block:: xml

  <activity android:name=".MainActivity"
      android:screenOrientation="fullUser"
      android:configChanges="orientation|screenSize|smallestScreenSize|screenLayout"
      android:exported="true">

      ...
  </activity>


២. បង្កើត និងរៀបចំគម្រោង Godot
--------------------------------

- នៅក្នុងថតឫសនៃគម្រោង Android របស់អ្នក បង្កើតថត ``godot``

- បើកកម្មវិធីកែសម្រួល Godot ហើយបង្កើតគម្រោង Godot នៅក្នុងថត ``godot`` ដែលយើងទើបតែបានបង្កើតខាងលើ

  - សូមមើល `គម្រោង Godot <https://github.com/m4gr3d/Godot-Android-Samples/tree/master/apps/gltf_viewer/godot>`_ របស់កម្មវិធីគំរូសម្រាប់ជាឯកសារយោង

- កំណត់រចនាសម្ព័ន្ធការកំណត់គម្រោង៖

  - ធ្វើបច្ចុប្បន្នភាព :ref:`orientation <class_ProjectSettings_property_display/window/handheld/orientation>` របស់គម្រោង Godot ឱ្យត្រូវគ្នានឹងអ្វីដែលបានកំណត់ក្នុង manifest របស់គម្រោង Android
  - កំណត់ :ref:`textures/vram_compression/import_etc2_astc <class_ProjectSettings_property_rendering/textures/vram_compression/import_etc2_astc>` ទៅជា ``true``

- កំណត់រចនាសម្ព័ន្ធការកំណត់ជាមុននៃការនាំចេញ Android របស់គម្រោង៖

  - នៅក្នុងផ្ទាំងនាំចេញនៃកម្មវិធីកែសម្រួល Godot បង្កើតការកំណត់ជាមុននៃការនាំចេញ Android ថ្មីមួយ
  - បើក ``Gradle Build > Use Gradle Build`` នៅក្នុងការកំណត់ជាមុននៃការនាំចេញ Android
  - កំណត់ ``Gradle Build > Export Format`` ទៅជា ``Export AAR``
  - កំណត់ ``Export Path`` សម្រាប់ ``AAR`` ដែលបានបង្កើតទៅកាន់ទីតាំងដែលអាចចូលប្រើបានដោយគម្រោង Android។ ឯកសារគោលពីរ ``AAR`` នៃគម្រោងដែលបាននាំចេញនឹងត្រូវបានប្រើជាភាពអាស្រ័យបង្កើតសម្រាប់គម្រោង Android។
  - ធ្វើបច្ចុប្បន្នភាពជម្រើស ``Architectures`` ឱ្យត្រូវគ្នានឹងស្ថាបត្យកម្មដែលគាំទ្រដោយគម្រោង Android
  - សម្រាប់គំរូនេះ យើងមិនមានគម្រោងប្រើ ``GodotApp`` Android Activity ដែលផ្តល់ដោយគម្រោង Godot ទេ ដូច្នេះយើងបិទ ``Package > Show in App Library``
  - កំណត់រចនាសម្ព័ន្ធជម្រើសនាំចេញផ្សេងទៀតដែលសមហេតុផលសម្រាប់គម្រោងរបស់អ្នក បន្ទាប់មកបិទផ្ទាំងនាំចេញ

- ធ្វើបច្ចុប្បន្នភាពស្គ្រីបគម្រោង Godot តាមតម្រូវការ

  - សម្រាប់កម្មវិធីគំរូ `តក្កវិជ្ជាស្គ្រីប <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/godot/main.gd>`_ សួររក ``GodotPlugin`` instance ដែលបានចុះឈ្មោះ ហើយប្រើវាដើម្បីភ្ជាប់ទៅសញ្ញាដែលបញ្ចេញដោយតក្កវិជ្ជារបស់កម្មវិធី
  - តក្កវិជ្ជារបស់កម្មវិធីបញ្ចេញសញ្ញារាល់ពេលដែលធាតុមួយត្រូវបានជ្រើសរើសនៅក្នុងបញ្ជី។ សញ្ញាមានផ្ទុកផ្លូវឯកសារនៃគំរូ glTF ដែលត្រូវបានប្រើដោយតក្កវិជ្ជាស្គ្រីបដើម្បីបង្ហាញគំរូ។

  .. code-block:: gdscript

    extends Node3D

    # Reference to the gltf model that's currently being shown.
    var current_gltf_node: Node3D = null

    func _ready():
        # Default asset to load when the app starts.
        _load_gltf("res://gltfs/food_kit/turkey.glb")

        var app_plugin = Engine.get_singleton("AppPlugin")
        if app_plugin:
            print("App plugin is available")

            # Signal fired from the app logic to update the gltf model being shown.
            app_plugin.connect(&"show_gltf", _load_gltf)
        else:
            print("App plugin is not available")


    # Load the gltf model specified by the given path.
    func _load_gltf(gltf_path: String):
        if current_gltf_node != null:
            remove_child(current_gltf_node)

        current_gltf_node = load(gltf_path).instantiate()

        add_child(current_gltf_node)


៣. បង្កើត និងដំណើរការកម្មវិធី
------------------------------

ឥឡូវនេះគម្រោង Godot ត្រូវបានរៀបចំរួចរាល់ហើយ ជំហានបន្ទាប់គឺបញ្ចប់ការកំណត់រចនាសម្ព័ន្ធភាពអាស្រ័យរបស់គម្រោង Android។

យើងត្រូវបន្ថែមភាពអាស្រ័យទៅឯកសារគោលពីរ ``AAR`` ដែលបានបង្កើតដោយដំណើរការនាំចេញគម្រោង Godot៖

- បន្ថែមដូចខាងក្រោមទៅផ្នែក ``dependency`` នៃឯកសារ gradle build របស់កម្មវិធី ដែល ``<godot_project_export_path>`` ចង្អុលទៅថតនាំចេញនៃគម្រោង Godot៖

  .. code-block:: groovy

    implementation fileTree(dir: "<godot_project_export_path>", include: ["**/*.jar", "**/*.aar"])

ឯកសារគោលពីរ ``AAR`` នៃគម្រោង Godot ដែលបាននាំចេញមានភាពអាស្រ័យលើបណ្ណាល័យ ``androidx-fragment`` និង ``androidx-core-splashscreen`` ដូច្នេះពួកវាក៏ត្រូវបញ្ចូលក្នុងភាពអាស្រ័យគម្រោង Android ផងដែរ។

- បន្ថែមដូចខាងក្រោមទៅផ្នែក ``dependency`` នៃឯកសារ gradle build របស់កម្មវិធី៖

  .. code-block:: groovy

    implementation "androidx.core:core-splashscreen:1.2.0"
    implementation "androidx.fragment:fragment:1.9.1"

ជំហានចុងក្រោយគឺត្រូវកំណត់រចនាសម្ព័ន្ធលំហូរបង្កើត ដើម្បីឱ្យគម្រោង Godot ត្រូវបានបង្កើត និងនាំចេញរាល់ពេលដែលកម្មវិធីគំរូត្រូវបានបង្កើត។ ដើម្បីធ្វើដូច្នោះ សូមបន្ថែមកូដខាងក្រោមទៅក្នុងឯកសារ gradle build របស់កម្មវិធី៖

  .. code-block:: groovy

    def godotBinary = "<absolute_path_to_godot_binary>"

    tasks.register("exportGodotProject", Exec) {
        doFirst {
            if (godotBinary.isEmpty()) {
                throw new GradleException("The path to the Godot editor binary was not specified.")
            }

            File godotBinaryFile = new File(godotBinary)
            if (!godotBinaryFile.exists()) {
                throw new GradleException("The path to the Godot editor binary is invalid: $godotBinary")
            }
        }

        description = "Export the embedded Godot project"
        workingDir file("<path_to_godot_project>")
        executable godotBinary
        args "--headless", "--export-release", "<android_export_preset_name>", "<export_path_relative_to_workingDir>"
    }

    afterEvaluate {
        tasks.named("preBuild").configure {
            dependsOn("exportGodotProject")
        }
    }

ដែល៖

- ``<absolute_path_to_godot_binary>`` គឺជាផ្លូវដាច់ខាតទៅកាន់ឯកសារគោលពីរកម្មវិធីកែសម្រួល Godot

- ``<path_to_godot_project>`` គឺជាផ្លូវទៅកាន់គម្រោង Godot

- ``<android_export_preset_name>`` គឺជាឈ្មោះនៃការកំណត់ជាមុននៃការនាំចេញ Android ដែលបានកំណត់រចនាសម្ព័ន្ធនៅក្នុងគម្រោង Godot

- ``<export_path_relative_to_workingDir>`` គឺជា ``Export Path`` ដែលបានកំណត់រចនាសម្ព័ន្ធនៅក្នុងគម្រោង Godot **ទាក់ទងទៅនឹងផ្លូវគម្រោង ឬដាច់ខាត**

នៅពេលបញ្ចប់ការងារនេះ សូមបង្កើត និងដំណើរការកម្មវិធី Android។
ប្រសិនបើរៀបចំបានត្រឹមត្រូវ Host Activity នឹងចាប់ផ្តើម Godot Engine នៅពេលចាប់ផ្តើម ហើយដំណើរការគម្រោង Godot ដែលបានបង្កប់។

ខណៈពេលដែលកម្មវិធីកំពុងដំណើរការនៅលើឧបករណ៍ អ្នកអាចពិនិត្យមើល `Android logcat <https://developer.android.com/studio/debug/logcat>`_ ដើម្បីស៊ើបអង្កេតកំហុស ឬការគាំងណាមួយ។

សម្រាប់ជាឯកសារយោង សូមពិនិត្យមើល `ការណែនាំអំពីការបង្កើត និងដំឡើង <https://github.com/m4gr3d/Godot-Android-Samples/blob/master/apps/gltf_viewer/README.md>`_ សម្រាប់កម្មវិធីគំរូ GLTF Viewer។
