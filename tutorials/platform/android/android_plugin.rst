.. _doc_android_plugin:

កម្មវិធីជំនួយ Godot Android
===========================

សេចក្តីផ្តើម
------------

កម្មវិធីជំនួយ Android គឺជាឧបករណ៍ដ៏មានឥទ្ធិពលដើម្បីពង្រីកសមត្ថភាពរបស់ម៉ាស៊ីន Godot
ដោយទាញយកមុខងារដែលផ្តល់ដោយប្រព័ន្ធប្រតិបត្តិការ និងប្រព័ន្ធអេកូឡូស៊ី Android។

ឧទាហរណ៍នៅក្នុង Godot 4 កម្មវិធីជំនួយ Android ត្រូវបានប្រើដើម្បីគាំទ្រប្រព័ន្ធ XR ដែលមានមូលដ្ឋានលើ Android ជាច្រើន
ដោយមិនចាំបាច់បន្ទុកកូដស្នូលជាមួយកូដ ឬឯកសារគោលពីរជាក់លាក់របស់អ្នកលក់ឡើយ។

កម្មវិធីជំនួយ Android
----------------------

**កំណែ 1 (v1)** នៃប្រព័ន្ធកម្មវិធីជំនួយ Android ត្រូវបានណែនាំនៅក្នុង Godot 3 និងត្រូវគ្នាជាមួយ Godot 4.0 និង 4.1។
កំណែនោះបានអនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍បន្ថែមមុខងារ Java, Kotlin និងដើម (native) ទៅក្នុងម៉ាស៊ីន Godot។

ចាប់ផ្តើមពី Godot 4.2 កម្មវិធីជំនួយ Android ដែលបង្កើតឡើងនៅលើស្ថាបត្យកម្ម v1 ត្រូវបានឈប់ប្រើហើយ (deprecated)។
ផ្ទុយទៅវិញ Godot 4.2 ណែនាំស្ថាបត្យកម្ម **កំណែ 2 (v2)** ថ្មីសម្រាប់កម្មវិធីជំនួយ Android។

ស្ថាបត្យកម្ម v2
~~~~~~~~~~~~~~~

.. note::

    កម្មវិធីជំនួយ Godot Android ប្រើប្រាស់ :ref:`ប្រព័ន្ធបង្កើត Gradle <doc_android_gradle_build>`។


ដោយផ្អែកលើស្ថាបត្យកម្ម v1 មុន កម្មវិធីជំនួយ Android នៅតែបន្តដកស្រង់ចេញពី
`បណ្ណាល័យបណ្ណសារ Android <https://developer.android.com/studio/projects/android-library#aar-contents>`_។

ជាស្នូល កម្មវិធីជំនួយ Godot Android v2 គឺជាបណ្ណាល័យ Android ដែលមានភាពអាស្រ័យលើ :ref:`បណ្ណាល័យ Godot Android <doc_android_library>`
និង manifest បណ្ណាល័យ Android ផ្ទាល់ខ្លួន។

ស្ថាបត្យកម្មនេះអនុញ្ញាតឱ្យកម្មវិធីជំនួយ Android ពង្រីកមុខងាររបស់ម៉ាស៊ីនជាមួយ៖

- Android platform APIs
- បណ្ណាល័យ Android
- បណ្ណាល័យ Kotlin និង Java
- បណ្ណាល័យដើម (តាមរយៈ JNI)
- បណ្ណាល័យ GDExtension

កម្មវិធីជំនួយនីមួយៗមានថ្នាក់ init ដែលពង្រីកពីថ្នាក់ `GodotPlugin <https://github.com/godotengine/godot/blob/0a7f75ec7b465604b6496c8f5f1d638aed250d6d/platform/android/java/lib/src/org/godotengine/godot/plugin/GodotPlugin.java#L80>`_
ដែលត្រូវបានផ្តល់ជូនដោយ :ref:`បណ្ណាល័យ Godot Android <doc_android_library>`។

ថ្នាក់ ``GodotPlugin`` ផ្តល់ APIs ដើម្បីចូលប្រើ Godot instance ដែលកំពុងដំណើរការ និងភ្ជាប់ទៅនឹងវដ្តជីវិតរបស់វា។ វាត្រូវបានផ្ទុកនៅពេលដំណើរការដោយម៉ាស៊ីន Godot។

ទម្រង់វេចខ្ចប់ v2
~~~~~~~~~~~~~~~~~

កម្មវិធីជំនួយ Android v1 ទាមទារឯកសារកំណត់រចនាសម្ព័ន្ធ ``gdap`` ផ្ទាល់ខ្លួនដែលត្រូវបានប្រើដោយកម្មវិធីកែសម្រួល Godot ដើម្បីរកឃើញ និងផ្ទុកពួកវា។
ទោះជាយ៉ាងណាក៏ដោយ វិធីសាស្ត្រនេះមានគុណវិបត្តិជាច្រើន ដែលចម្បងបំផុតគឺវាខ្វះភាពបត់បែន និងខុសពី `ទម្រង់ EditorExportPlugin ការចែកចាយ និងលំហូរដំឡើងរបស់ Godot ដែលមានស្រាប់ <https://docs.godotengine.org/en/stable/tutorials/plugins/editor/installing_plugins.html>`_។

បញ្ហានេះត្រូវបានដោះស្រាយសម្រាប់កម្មវិធីជំនួយ Android v2 ដោយឈប់ប្រើយន្តការវេចខ្ចប់ និងកំណត់រចនាសម្ព័ន្ធ ``gdap`` ដើម្បីគាំទ្រ
ទម្រង់វេចខ្ចប់ ``EditorExportPlugin`` របស់ Godot ដែលមានស្រាប់។
ជាលទ្ធផល ``EditorExportPlugin`` API ត្រូវបានពង្រីកដើម្បីគាំទ្រកម្មវិធីជំនួយ Android ឱ្យបានត្រឹមត្រូវ។


ការបង្កើតកម្មវិធីជំនួយ Android v2
---------------------------------

គំរូគម្រោង GitHub **ត្រូវបានផ្តល់ជូន** នៅ https://github.com/m4gr3d/Godot-Android-Plugin-Template ជា **ការចាប់ផ្តើមរហ័សសម្រាប់ការបង្កើត
កម្មវិធីជំនួយ Godot Android សម្រាប់ Godot 4.2+**។
អ្នកអាចអនុវត្តតាម `README របស់គំរូ <https://github.com/m4gr3d/Godot-Android-Plugin-Template#readme>`_
ដើម្បីរៀបចំគម្រោងកម្មវិធីជំនួយ Godot Android ផ្ទាល់ខ្លួនរបស់អ្នក។

ដើម្បីផ្តល់ការយល់ដឹងបន្ថែម ខាងក្រោមនេះជាការបំបែកជំហានដែលប្រើដើម្បីបង្កើតគំរូគម្រោង៖

1. បង្កើតម៉ូឌុលបណ្ណាល័យ Android ដោយអនុវត្តតាម `ការណែនាំទាំងនេះ <https://developer.android.com/studio/projects/android-library>`_។

2. បន្ថែមបណ្ណាល័យ Godot Android ជាភាពអាស្រ័យដោយធ្វើបច្ចុប្បន្នភាព `ឯកសារ gradle build <https://github.com/m4gr3d/Godot-Android-Plugin-Template/blob/main/plugin/build.gradle.kts#L42>`_ របស់ម៉ូឌុល៖

    .. code:: text

        dependencies {
            implementation("org.godotengine:godot:4.2.0.stable")
        }

  បណ្ណាល័យ Godot Android ត្រូវបាន `បង្ហោះនៅលើ MavenCentral <https://central.sonatype.com/artifact/org.godotengine/godot>`_ ហើយត្រូវបានធ្វើបច្ចុប្បន្នភាពសម្រាប់ការចេញផ្សាយនីមួយៗ។

3. បង្កើត `GodotAndroidPlugin <https://github.com/m4gr3d/Godot-Android-Plugin-Template/blob/a01286b4cb459133bf07b11dfabdfd3980268797/plugin/src/main/java/org/godotengine/plugin/android/template/GodotAndroidPlugin.kt#L10>`_ ដែលជាថ្នាក់ init សម្រាប់កម្មវិធីជំនួយដែលពង្រីក `GodotPlugin <https://github.com/godotengine/godot/blob/0a7f75ec7b465604b6496c8f5f1d638aed250d6d/platform/android/java/lib/src/org/godotengine/godot/plugin/GodotPlugin.java#L80>`_។

    - ប្រសិនបើកម្មវិធីជំនួយបង្ហាញវិធីសាស្ត្រ Kotlin ឬ Java ដើម្បីហៅពី GDScript ពួកវាត្រូវតែមាន annotation `@UsedByGodot <https://github.com/godotengine/godot/blob/0a7f75ec7b465604b6496c8f5f1d638aed250d6d/platform/android/java/lib/src/org/godotengine/godot/plugin/UsedByGodot.java#L45>`_។ ឈ្មោះដែលហៅពី GDScript **ត្រូវតែត្រូវគ្នានឹងឈ្មោះវិធីសាស្ត្រយ៉ាងពិតប្រាកដ**។ **មិនមាន** ការបំប្លែង ``snake_case`` ទៅ ``camelCase`` ទេ។ ឧទាហរណ៍ ពី GDScript៖

        ::

            if Engine.has_singleton("MyPlugin"):
                var singleton = Engine.get_singleton("MyPlugin")
                print(singleton.myPluginFunction("World"))

    - ប្រសិនបើកម្មវិធីជំនួយប្រើ `signals <https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html>`_ ថ្នាក់ init ត្រូវតែត្រឡប់សំណុំនៃសញ្ញាដែលប្រើដោយ override `GodotPlugin::getPluginSignals() <https://github.com/godotengine/godot/blob/fa3428ff25bc577d2a3433090478a6d615567056/platform/android/java/lib/src/org/godotengine/godot/plugin/GodotPlugin.java#L302>`_។ ដើម្បីបញ្ចេញសញ្ញា កម្មវិធីជំនួយអាចប្រើ `វិធីសាស្ត្រ GodotPlugin::emitSignal(...) <https://github.com/godotengine/godot/blob/0a7f75ec7b465604b6496c8f5f1d638aed250d6d/platform/android/java/lib/src/org/godotengine/godot/plugin/GodotPlugin.java#L317>`_។

4. ធ្វើបច្ចុប្បន្នភាព `ឯកសារ AndroidManifest.xml <https://github.com/m4gr3d/Godot-Android-Plugin-Template/blob/main/plugin/src/main/AndroidManifest.xml>`_ របស់កម្មវិធីជំនួយជាមួយ meta-data ខាងក្រោម៖

    .. code-block:: xml

        <meta-data
            android:name="org.godotengine.plugin.v2.[PluginName]"
            android:value="[plugin.init.ClassFullName]" />


  ដែល៖

      - ``PluginName`` គឺជាឈ្មោះរបស់កម្មវិធីជំនួយ
      - ``plugin.init.ClassFullName`` គឺជាឈ្មោះសមាសភាគពេញលេញ (package + ឈ្មោះថ្នាក់) នៃថ្នាក់ init របស់កម្មវិធីជំនួយ (ឧ.៖ ``org.godotengine.plugin.android.template.GodotAndroidPlugin``)។

5. បង្កើត `ការកំណត់រចនាសម្ព័ន្ធ EditorExportPlugin <https://github.com/m4gr3d/Godot-Android-Plugin-Template/tree/main/plugin/export_scripts_template>`_ ដើម្បីវេចខ្ចប់កម្មវិធីជំនួយ។ ជំហានដែលប្រើដើម្បីបង្កើតការកំណត់រចនាសម្ព័ន្ធអាចមើលឃើញនៅក្នុងផ្នែក `Packaging a v2 Android plugin`_។


ការបង្កើតកម្មវិធីជំនួយ Android v2 ដែលមានសមត្ថភាព GDExtension
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ស្រដៀងគ្នាទៅនឹងការគាំទ្រ GDNative នៅក្នុងកម្មវិធីជំនួយ Android v1 កម្មវិធីជំនួយ Android v2 គាំទ្រសមត្ថភាពក្នុងការរួមបញ្ចូលសមត្ថភាព GDExtension។

គំរូគម្រោង GitHub ត្រូវបានផ្តល់ជូននៅ https://github.com/m4gr3d/GDExtension-Android-Plugin-Template ជាការចាប់ផ្តើមរហ័សសម្រាប់ការបង្កើត
កម្មវិធីជំនួយ GDExtension Android សម្រាប់ Godot 4.2+។
អ្នកអាចអនុវត្តតាម `README របស់គំរូ <https://github.com/m4gr3d/GDExtension-Android-Plugin-Template#readme>`_
ដើម្បីរៀបចំគម្រោងកម្មវិធីជំនួយ Godot Android ផ្ទាល់ខ្លួនរបស់អ្នក។


ការផ្ទេរកម្មវិធីជំនួយ Android v1 ទៅ v2
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រើជំហានខាងក្រោមប្រសិនបើអ្នកមានកម្មវិធីជំនួយ Android v1 ដែលអ្នកចង់ផ្ទេរទៅ v2៖

1. ធ្វើបច្ចុប្បន្នភាពឯកសារ manifest របស់កម្មវិធីជំនួយ៖

    - ប្តូរបុព្វបទ ``org.godotengine.plugin.v1`` ទៅជា ``org.godotengine.plugin.v2``

2. ធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យបង្កើតបណ្ណាល័យ Godot Android៖

    - អ្នកអាចបន្តប្រើឯកសារគោលពីរ ``godot-lib.<version>.<status>.aar`` ពី `ទំព័រទាញយករបស់ Godot <https://godotengine.org/download>`_ ប្រសិនបើអ្នកចូលចិត្ត។ ត្រូវប្រាកដថាវាត្រូវបានធ្វើបច្ចុប្បន្នភាពទៅកំណែស្ថិរភាពចុងក្រោយបំផុត។
    - ឬអ្នកអាចប្តូរទៅភាពអាស្រ័យដែលផ្តល់ដោយ MavenCentral៖

::

    dependencies {
        implementation("org.godotengine:godot:4.2.0.stable")
    }

3. បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យបណ្ណាល័យ Godot Android សូម sync ឬ build កម្មវិធីជំនួយ ហើយដោះស្រាយកំហុសចងក្រងណាមួយ៖

    - ``Godot`` instance ដែលផ្តល់ដោយ ``GodotPlugin::getGodot()`` លែងមានសិទ្ធិចូលប្រើឯកសារយោង ``android.content.Context`` ទៀតហើយ។ ប្រើ ``GodotPlugin::getActivity()`` ជំនួសវិញ។

4. លុបឯកសារកំណត់រចនាសម្ព័ន្ធ ``gdap`` ហើយអនុវត្តតាមការណែនាំនៅក្នុងផ្នែក `Packaging a v2 Android plugin`_ ដើម្បីរៀបចំការកំណត់រចនាសម្ព័ន្ធកម្មវិធីជំនួយ។

.. _Packaging a v2 Android plugin:

ការវេចខ្ចប់កម្មវិធីជំនួយ Android v2
------------------------------------

ដូចដែលបានរៀបរាប់ កម្មវិធីជំនួយ Android v2 ឥឡូវនេះត្រូវបានផ្តល់ជូនកម្មវិធីកែសម្រួល Godot ជាកម្មវិធីជំនួយ ``EditorExportPlugin`` ដូច្នេះវាមាន `ជំហានវេចខ្ចប់ដូចគ្នា <https://docs.godotengine.org/en/stable/tutorials/plugins/editor/making_plugins.html#creating-a-plugin>`_ ជាច្រើន។

1. បន្ថែមឯកសារគោលពីរលទ្ធផលរបស់កម្មវិធីជំនួយនៅក្នុងថតកម្មវិធីជំនួយ (ឧ.៖ នៅក្នុង ``addons/<plugin_name>/``)

2. បន្ថែម `tool script <https://docs.godotengine.org/en/stable/tutorials/plugins/editor/making_plugins.html#the-script-file>`_ សម្រាប់មុខងារនាំចេញនៅក្នុងថតកម្មវិធីជំនួយ (ឧ.៖ នៅក្នុង ``addons/<plugin_name>/``)

    - ស្គ្រីបដែលបានបង្កើតត្រូវតែជាស្គ្រីប ``@tool`` បើមិនដូច្នោះទេវានឹងមិនដំណើរការត្រឹមត្រូវទេ
    - ស្គ្រីបឧបករណ៍នាំចេញត្រូវបានប្រើដើម្បីកំណត់រចនាសម្ព័ន្ធកម្មវិធីជំនួយ Android និងភ្ជាប់វានៅក្នុងដំណើរការនាំចេញរបស់កម្មវិធីកែសម្រួល Godot។ វាគួរតែមើលទៅដូចនេះ៖

    ::

        @tool
        extends EditorPlugin

        # A class member to hold the editor export plugin during its lifecycle.
        var export_plugin : AndroidExportPlugin

        func _enter_tree():
            # Initialization of the plugin goes here.
            export_plugin = AndroidExportPlugin.new()
            add_export_plugin(export_plugin)


        func _exit_tree():
            # Clean-up of the plugin goes here.
            remove_export_plugin(export_plugin)
            export_plugin = null


        class AndroidExportPlugin extends EditorExportPlugin:
            # Plugin's name.
            var _plugin_name = "<plugin_name>"

            # Specifies which platform is supported by the plugin.
            func _supports_platform(platform):
                if platform is EditorExportPlatformAndroid:
                    return true
                return false

            # Return the paths of the plugin's AAR binaries relative to the 'addons' directory.
            func _get_android_libraries(platform, debug):
                if debug:
                    return PackedStringArray(["<paths_to_debug_android_plugin_aar_binaries>"])
                else:
                    return PackedStringArray(["<paths_to_release_android_plugin_aar_binaries>"])

            # Return the plugin's name.
            func _get_name():
                return _plugin_name


    - ខាងក្រោមនេះជាសំណុំនៃ `EditorExportPlugin APIs <https://docs.godotengine.org/en/stable/classes/class_editorexportplugin.html>`_ ដែលពាក់ព័ន្ធបំផុតដើម្បីប្រើនៅក្នុង tool script នេះ៖

        - | `_supports_platform <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-supports-platform>`_:
          | ត្រឡប់ ``true`` ប្រសិនបើកម្មវិធីជំនួយគាំទ្រប្រព័ន្ធប្រតិបត្តិការដែលបានផ្តល់ឱ្យ។
            សម្រាប់កម្មវិធីជំនួយ Android នេះត្រូវតែត្រឡប់ ``true`` នៅពេល ``platform`` គឺជា `EditorExportPlatformAndroid <https://docs.godotengine.org/en/stable/classes/class_editorexportplatformandroid.html>`_
        - | `_get_android_libraries <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-libraries>`_:
          | ទាញយកផ្លូវមូលដ្ឋាននៃឯកសារគោលពីរបណ្ណាល័យ Android (ឯកសារ AAR) ដែលផ្តល់ដោយកម្មវិធីជំនួយ
        - | `_get_android_dependencies <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-dependencies>`_:
          | ទាញយកសំណុំនៃភាពអាស្រ័យ Android maven (ឧ. `org.godot.example:my-plugin:0.0.0`) ដែលផ្តល់ដោយកម្មវិធីជំនួយ
        - | `_get_android_dependencies_maven_repos <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-dependencies-maven-repos>`_:
          | ទាញយក urls នៃ maven repos សម្រាប់ភាពអាស្រ័យ android ដែលផ្តល់ដោយ ``_get_android_dependencies``
        - | `_get_android_manifest_activity_element_contents <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-manifest-activity-element-contents>`_:
          | ធ្វើបច្ចុប្បន្នភាពខ្លឹមសារនៃធាតុ ``<activity>`` នៅក្នុង Android manifest ដែលបានបង្កើត
        - | `_get_android_manifest_application_element_contents <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-manifest-application-element-contents>`_:
          | ធ្វើបច្ចុប្បន្នភាពខ្លឹមសារនៃធាតុ ``<application>`` នៅក្នុង Android manifest ដែលបានបង្កើត
        - | `_get_android_manifest_element_contents <https://docs.godotengine.org/en/latest/classes/class_editorexportplugin.html#class-editorexportplugin-method-get-android-manifest-element-contents>`_:
          | ធ្វើបច្ចុប្បន្នភាពខ្លឹមសារនៃធាតុ ``<manifest>`` នៅក្នុង Android manifest ដែលបានបង្កើត

      វិធីសាស្ត្រ ``_get_android_manifest_*`` អនុញ្ញាតឱ្យកម្មវិធីជំនួយផ្តល់ការផ្លាស់ប្តូរដោយស្វ័យប្រវត្តិ
      ទៅកាន់ manifest របស់កម្មវិធី ដែលត្រូវបានរក្សាទុកនៅពេលកម្មវិធីកែសម្រួល Godot ត្រូវបានធ្វើបច្ចុប្បន្នភាព ដោយដោះស្រាយបញ្ហាដ៏យូរអង្វែងជាមួយកម្មវិធីជំនួយ Android v1។


3. បង្កើត ``plugin.cfg``។ នេះគឺជាឯកសារ INI ដែលមានទិន្នន័យមេតាអំពីកម្មវិធីជំនួយរបស់អ្នក៖

::

      [plugin]

      name="<plugin_name>"
      description="<plugin_description>"
      author="<plugin_author>"
      version="<plugin_version>"
      script="<relative_path_to_the_export_tool_script>"

សម្រាប់ជាឯកសារយោង ខាងក្រោមនេះគឺជា `រចនាសម្ព័ន្ធថតសម្រាប់គំរូគម្រោងកម្មវិធីជំនួយ Godot Android <https://github.com/m4gr3d/Godot-Android-Plugin-Template/tree/main/plugin/export_scripts_template>`_។
នៅពេលបង្កើត ខ្លឹមសារនៃថត ``export_scripts_template`` ក៏ដូចជាឯកសារគោលពីរកម្មវិធីជំនួយដែលបានបង្កើតត្រូវបានចម្លងទៅថត ``addons/<plugin_name>``៖

.. code-block:: none

    export_scripts_template/
    |
    +--export_plugin.gd         # export plugin tool script
    |
    +--plugin.cfg               # plugin INI file


ការវេចខ្ចប់កម្មវិធីជំនួយ Android v2 ដែលមានសមត្ថភាព GDExtension
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សម្រាប់ GDExtension យើងអនុវត្តតាមជំហានដូចគ្នានឹង `Packaging a v2 Android plugin`_ ហើយបន្ថែម `ឯកសារកំណត់រចនាសម្ព័ន្ធ GDExtension <https://docs.godotengine.org/en/stable/tutorials/scripting/cpp/gdextension_cpp_example.html#using-the-gdextension-module>`_ នៅក្នុង
ទីតាំងដូចគ្នានឹង ``plugin.cfg``។

សម្រាប់ជាឯកសារយោង ខាងក្រោមនេះគឺជា `រចនាសម្ព័ន្ធថតសម្រាប់គំរូគម្រោងកម្មវិធីជំនួយ GDExtension Android <https://github.com/m4gr3d/GDExtension-Android-Plugin-Template/tree/main/plugin/export_scripts_template>`_។
នៅពេលបង្កើត ខ្លឹមសារនៃថត ``export_scripts_template`` ក៏ដូចជាឯកសារគោលពីរកម្មវិធីជំនួយដែលបានបង្កើតត្រូវបានចម្លងទៅថត ``addons/<plugin_name>``៖

.. code-block:: none

    export_scripts_template/
    |
    +--export_plugin.gd         # export plugin tool script
    |
    +--plugin.cfg               # plugin INI file
    |
    +--plugin.gdextension       # GDExtension config file


ខាងក្រោមនេះជារបៀបដែលឯកសារកំណត់រចនាសម្ព័ន្ធ ``plugin.gdextension`` គួរតែមើលទៅ៖

::

    [configuration]

    entry_symbol = "plugin_library_init"
    compatibility_minimum = "4.2"
    android_aar_plugin = true

    [libraries]

    android.debug.arm64 = "res://addons/GDExtensionAndroidPluginTemplate/bin/debug/arm64-v8a/libGDExtensionAndroidPluginTemplate.so"
    android.release.arm64 = "res://addons/GDExtensionAndroidPluginTemplate/bin/release/arm64-v8a/libGDExtensionAndroidPluginTemplate.so"
    ...


អ្វីដែលគួរកត់សម្គាល់គឺវាល ``android_aar_plugin`` ដែលបញ្ជាក់ថាម៉ូឌុល GDExtension នេះត្រូវបានផ្តល់ជូនជាផ្នែកមួយនៃកម្មវិធីជំនួយ Android v2។
ក្នុងអំឡុងពេលដំណើរការនាំចេញ នេះនឹងបង្ហាញដល់កម្មវិធីកែសម្រួល Godot ថាបណ្ណាល័យចែករំលែកដើម GDExtension ត្រូវបាននាំចេញដោយឯកសារគោលពីរ AAR នៃកម្មវិធីជំនួយ Android។

សម្រាប់កម្មវិធីជំនួយ GDExtension Android ថ្នាក់ init របស់កម្មវិធីជំនួយត្រូវតែ override `GodotPlugin::getPluginGDExtensionLibrariesPaths() <https://github.com/godotengine/godot/blob/0a7f75ec7b465604b6496c8f5f1d638aed250d6d/platform/android/java/lib/src/org/godotengine/godot/plugin/GodotPlugin.java#L277>`_
ហើយត្រឡប់ផ្លូវទៅកាន់ឯកសារកំណត់រចនាសម្ព័ន្ធបណ្ណាល័យ GDExtension ដែលបានខ្ចប់ (``*.gdextension``)។

ផ្លូវត្រូវតែទាក់ទងទៅនឹងថត ``assets`` របស់បណ្ណាល័យ Android។
នៅពេលដំណើរការ កម្មវិធីជំនួយនឹងផ្តល់ផ្លូវទាំងនេះទៅម៉ាស៊ីន Godot ដែលនឹងប្រើពួកវាដើម្បីផ្ទុក និងចាប់ផ្តើមបណ្ណាល័យ GDExtension ដែលបានខ្ចប់។

ការប្រើប្រាស់កម្មវិធីជំនួយ Android v2
--------------------------------------

.. note::

    - ទាមទារ Godot 4.2 ឬខ្ពស់ជាងនេះ

    - កម្មវិធីជំនួយ Android v2 ទាមទារការប្រើប្រាស់ `ដំណើរការបង្កើត Gradle <https://docs.godotengine.org/en/stable/classes/class_editorexportplatformandroid.html#class-editorexportplatformandroid-property-gradle-build-use-gradle-build>`_។

    - គំរូគម្រោង GitHub ដែលបានផ្តល់ជូនរួមមានគម្រោង Godot សាកល្បងសម្រាប់ការធ្វើតេស្តរហ័ស។


1. ចម្លងថតលទ្ធផលរបស់កម្មវិធីជំនួយ (``addons/<plugin_name>``) ទៅថតគម្រោង Godot គោលដៅ

2. បើកគម្រោងនៅក្នុងកម្មវិធីកែសម្រួល Godot; កម្មវិធីកែសម្រួលគួរតែរកឃើញកម្មវិធីជំនួយ

3. ចូលទៅកាន់ ``Project`` -> ``Project Settings...`` -> ``Plugins`` ហើយត្រូវប្រាកដថាកម្មវិធីជំនួយត្រូវបានបើកដំណើរការ

4. ដំឡើងគំរូបង្កើត Godot Android ដោយចុចលើ ``Project`` -> ``Install Android Build Template...``

5. ចូលទៅកាន់ ``Project`` -> ``Export...``

6. នៅក្នុងផ្ទាំង ``Export`` បង្កើត ``Android export preset``

7. នៅក្នុង ``Android export preset`` រំកិលទៅ ``Gradle Build`` ហើយកំណត់ ``Use Gradle Build`` ទៅជា ``true``

8. ធ្វើបច្ចុប្បន្នភាពស្គ្រីបរបស់គម្រោងតាមតម្រូវការដើម្បីចូលប្រើមុខងាររបស់កម្មវិធីជំនួយ។ ឧទាហរណ៍៖

::

    if Engine.has_singleton("MyPlugin"):
            var singleton = Engine.get_singleton("MyPlugin")
            print(singleton.myPluginFunction("World"))

9. ភ្ជាប់ឧបករណ៍ Android ទៅម៉ាស៊ីនរបស់អ្នក ហើយដំណើរការគម្រោងនៅលើវា


ការប្រើប្រាស់កម្មវិធីជំនួយ Android v2 ជាបណ្ណាល័យ Android
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដោយសារពួកវាក៏ជាបណ្ណាល័យ Android ផងដែរ កម្មវិធីជំនួយ Godot v2 Android អាចត្រូវបានដកចេញពីការវេចខ្ចប់ ``EditorExportPlugin`` របស់ពួកវា ហើយផ្តល់ជូនជាឯកសារគោលពីរ ``AAR`` ឆៅសម្រាប់ប្រើប្រាស់ជាបណ្ណាល័យរួមជាមួយ :ref:`បណ្ណាល័យ Godot Android <doc_android_library>` ដោយកម្មវិធី Android។

ប្រសិនបើកំណត់គោលដៅករណីប្រើប្រាស់នេះ ត្រូវប្រាកដថាបញ្ចូលការណែនាំបន្ថែមសម្រាប់របៀបដែលឯកសារគោលពីរ ``AAR`` គួរតែត្រូវបានបញ្ចូល (ឧ.៖ ការបន្ថែមផ្ទាល់ខ្លួនទៅក្នុង manifest របស់កម្មវិធី Android)។

ការអនុវត្តជាឯកសារយោង
---------------------

- `គំរូកម្មវិធីជំនួយ Godot Android <https://github.com/m4gr3d/Godot-Android-Samples/tree/master/plugins>`_
- `គំរូកម្មវិធីជំនួយ Godot Android <https://github.com/m4gr3d/Godot-Android-Plugin-Template>`_
- `គំរូកម្មវិធីជំនួយ GDExtension Android <https://github.com/m4gr3d/GDExtension-Android-Plugin-Template>`_
- `Godot OpenXR Loaders <https://github.com/GodotVR/godot_openxr_loaders>`_


គន្លឹះ និងគោលការណ៍ណែនាំ
------------------------

សម្រួលការចូលប្រើ Java / Kotlin APIs ដែលបានបង្ហាញ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការចូលប្រើ Java / Kotlin APIs ដែលបានបង្ហាញនៅក្នុងកម្មវិធីកែសម្រួល Godot វាត្រូវបានណែនាំឱ្យ
ផ្តល់នូវថ្នាក់រុំ (wrapper class) gdscript មួយ (ឬច្រើន) សម្រាប់អ្នកប្រើប្រាស់កម្មវិធីជំនួយរបស់អ្នកដើម្បីភ្ជាប់ទំនាក់ទំនងជាមួយ។

ឧទាហរណ៍៖

::

    class_name PluginInterface extends Object

    ## Interface used to access the functionality provided by this plugin.

    var _plugin_name = "GDExtensionAndroidPluginTemplate"
    var _plugin_singleton

    func _init():
        if Engine.has_singleton(_plugin_name):
            _plugin_singleton = Engine.get_singleton(_plugin_name)
        else:
            printerr("Initialization error: unable to access the java logic")

    ## Print a 'Hello World' message to the logcat.
    func helloWorld():
        if _plugin_singleton:
            _plugin_singleton.helloWorld()
        else:
            printerr("Initialization error")

គាំទ្រការប្រើប្រាស់មុខងារ GDExtension នៅក្នុងកម្មវិធីកែសម្រួល Godot
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើមានគម្រោងប្រើមុខងារ GDExtension នៅក្នុងកម្មវិធីកែសម្រួល Godot វាត្រូវបានណែនាំថា
ឯកសារគោលពីរដើមរបស់ GDExtension ត្រូវបានចងក្រងមិនត្រឹមតែសម្រាប់ Android ប៉ុណ្ណោះទេ ប៉ុន្តែក៏សម្រាប់ OS ដែល
អ្នកអភិវឌ្ឍន៍ / អ្នកប្រើប្រាស់មានបំណងដំណើរការកម្មវិធីកែសម្រួល Godot ផងដែរ។ ការមិនធ្វើដូច្នោះអាចរារាំងអ្នកអភិវឌ្ឍន៍ /
អ្នកប្រើប្រាស់ពីការសរសេរកូដដែលចូលប្រើកម្មវិធីជំនួយពីខាងក្នុងកម្មវិធីកែសម្រួល Godot។

នេះអាចពាក់ព័ន្ធនឹងការបង្កើតកម្មវិធីជំនួយសិប្បនិម្មិត (dummy plugins) សម្រាប់ host OS ដើម្បីឱ្យ API ត្រូវបានបោះពុម្ពផ្សាយទៅកាន់
កម្មវិធីកែសម្រួល។ អ្នកអាចប្រើគំរូ github `godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__
សម្រាប់ជាឯកសារយោងអំពីរបៀបធ្វើដូច្នោះ។

ប្រភេទទិន្នន័យដែលគាំទ្រ
-----------------------

ប្រភេទទិន្នន័យទាំងអស់ត្រូវបានគាំទ្រ។ ប្រភេទទូទៅត្រូវបានផ្គូផ្គងទៅនឹងសមមូល Godot របស់ពួកវា
(ឧទាហរណ៍ ``String[]`` ត្រូវបានផ្គូផ្គងទៅ ``PackedStringArray()``) ប៉ុន្តែសម្រាប់ប្រភេទផ្សេងទៀត អ្នកអាចប្រើ `JavaClassWrapper <https://docs.godotengine.org/en/stable/tutorials/platform/android/javaclasswrapper_and_androidruntimeplugin.html#javaclasswrapper-godot-singleton>`_ ដើម្បីចូលប្រើវា។

Godot គាំងនៅពេលផ្ទុក
~~~~~~~~~~~~~~~~~~~~

ពិនិត្យមើល `adb logcat <https://developer.android.com/tools/logcat>`_ សម្រាប់បញ្ហាដែលអាចកើតមាន។
