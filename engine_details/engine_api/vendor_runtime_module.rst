.. _doc_vendor_runtime_module:

ម៉ូឌុល Runtime របស់អ្នកផ្គត់ផ្គង់ (Vendor Runtime Module)
=========================================================

Vendor Runtime Module គឺជា :ref:`ម៉ូឌុល Godot <doc_custom_modules_in_cpp>`
ដែលអនុវត្តបានតែនៅពេលដំណើរការ (runtime) ក្នុងគម្រោងដែលកំពុងដំណើរការប៉ុណ្ណោះ។
វាត្រូវបានបង្កើតឡើងដូចជា :ref:`ម៉ូឌុល C++ ផ្ទាល់ខ្លួន <doc_custom_modules_in_cpp>` ធម្មតាដែរ ប៉ុន្តែត្រូវបាន
វេចខ្ចប់ដោយប្រើ :ref:`editor plugin <doc_making_plugins>` ដើម្បីធ្វើឱ្យមុខងារដែលវាផ្តល់ជូន
ងាយស្រួលចូលប្រើ និងប្រើប្រាស់នៅក្នុងគម្រោង Godot *ស្តង់ដារ*។

ប្រើសម្រាប់អ្វី?
----------------

Vendor runtime modules ផ្តល់ឱ្យអ្នកអភិវឌ្ឍន៍នូវការចូលប្រើប្រាស់ការបង្កើនប្រសិទ្ធភាព មុខងារ
និង/ឬវេទិកាជាក់លាក់របស់អ្នកផ្គត់ផ្គង់ (vendor) សម្រាប់គម្រោងដែលកំពុងដំណើរការរបស់ពួកគេ។

នេះផ្តល់អត្ថប្រយោជន៍ដល់អ្នកផ្គត់ផ្គង់ដែលអាចបង្ហាញបច្ចេកវិទ្យារបស់ពួកគេទៅកាន់អ្នកអភិវឌ្ឍន៍ទាំងអស់
ព្រមទាំងកែលម្អ និងអភិវឌ្ឍវាឱ្យកាន់តែប្រសើរឡើងប្រកបដោយភាពរហ័សរហួន ជាជំហានៗ និងគ្មានឧបសគ្គ។
វាក៏ផ្តល់អត្ថប្រយោជន៍ដល់អ្នកអភិវឌ្ឍន៍ និងអ្នកប្រើប្រាស់ផងដែរ ដែលអាចចូលប្រើ និងប្រើប្រាស់បច្ចេកវិទ្យាផ្សេងៗរបស់អ្នកផ្គត់ផ្គង់
ដើម្បីកែលម្អហ្គេមរបស់ពួកគេ។

ការបង្កើតម៉ូឌុល runtime របស់អ្នកផ្គត់ផ្គង់
------------------------------------------

ការបង្កើត export templates
~~~~~~~~~~~~~~~~~~~~~~~~~~~

ត្រូវប្រាកដថាអ្នកបានអនុវត្តតាម :ref:`ការណែនាំសម្រាប់ការបង្កើតម៉ូឌុល C++ ផ្ទាល់ខ្លួន <doc_creating_custom_modules_in_cpp>`។

ដោយសារនេះគឺជាម៉ូឌុល runtime ដែលមុខងាររបស់វាត្រូវបានបម្រុងទុកសម្រាប់ចូលប្រើពីគម្រោងដែលកំពុងដំណើរការប៉ុណ្ណោះ អ្នកត្រូវតែ
បង្កើត export template សម្រាប់គ្រប់វេទិកាទាំងអស់ដែលអ្នកមានគម្រោងគាំទ្រ។
សូមមើលទំព័រ :ref:`Compiling <toc-devel-compiling>` សម្រាប់ព័ត៌មានបន្ថែម។

ការបង្កើត wrapper editor plugin
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលដែល export templates ត្រូវបានបង្កើតរួចរាល់ អ្នកត្រូវតែបង្កើត editor plugin មួយដើម្បីវេចខ្ចប់ពួកវា និងធ្វើឱ្យពួកវា
ងាយស្រួលចូលប្រើដល់អ្នកប្រើប្រាស់ចុងក្រោយតាមរយៈ `Godot Asset Store <https://store.godotengine.org/>`_។

អនុវត្តតាម :ref:`ការណែនាំទាំងនេះ <doc_making_plugins_template>` ដើម្បីចាប់ផ្តើមបង្កើត plugin។ ស្គ្រីប plugin មូលដ្ឋានរបស់អ្នកគួរតែមានរូបរាងដូចខាងក្រោម៖

.. code-block:: gdscript

    @tool
    extends EditorPlugin


    func _enter_tree():
        # Initialization of the plugin goes here.
        pass


    func _exit_tree():
        # Clean-up of the plugin goes here.
        pass


ជំហានបន្ទាប់គឺការកំណត់ និងបង្កើត instance នៃ :ref:`EditorExportPlugin<class_EditorExportPlugin>`។
Instance នៃ :ref:`EditorExportPlugin<class_EditorExportPlugin>` ត្រូវបានប្រើដើម្បីភ្ជាប់ចូលទៅក្នុងដំណើរការ export និង
ជំនួស export templates លំនាំដើមដោយ export templates ដែលបានបង្កើតចេញពី vendor runtime module។

ដោយប្រើកូដគំរូ editor plugin មូលដ្ឋានរបស់យើងខាងលើ ឧទាហរណ៍នៃការអនុវត្តជាក់ស្តែងមានរូបរាងដូចនេះ៖

.. code-block:: gdscript

    @tool
    extends EditorPlugin

    # A class member to hold the editor export plugin during its lifecycle.
    var export_plugin: VRMExportPlugin

    func _enter_tree():
        # Initialization of the plugin goes here.
        export_plugin = VRMExportPlugin.new()
        add_export_plugin(export_plugin)


    func _exit_tree():
        # Clean-up of the plugin goes here.
        remove_export_plugin(export_plugin)
        export_plugin = null


    class VRMExportPlugin extends EditorExportPlugin:
        var _path_to_debug_export_template = ""
        var _path_to_release_export_template = ""

        # Return true for all supported platforms.
        func _supports_platform(platform):
            return platform is EditorExportPlatformAndroid

        # Overrides the default export templates.
        func _get_export_options_overrides(platform):
            var overrides = {}
            if not _supports_platform(platform):
                return overrides

            # Overrides Android export preset's "custom_template" options.
            overrides["custom_template/debug"] = _path_to_debug_export_template
            overrides["custom_template/release"] = _path_to_release_export_template

            return overrides

        # Optional: specify additional export preset options to customize the export template.
        func _get_export_options(platform):
            pass

        func _get_name():
            return "VRM Plugin"


.. tip::

    ផ្នែកនេះគ្របដណ្តប់លើមូលដ្ឋានគ្រឹះដើម្បីរុំព័ទ្ធ និងបង្ហាញ vendor runtime module តាមរយៈ editor plugin ប៉ុន្តែ
    editor plugins មានមុខងារជាច្រើនទៀតដែលអាចប្រើដើម្បីប្ដូរ editor តាមបំណងបន្ថែមទៀត។
    សូមរីករាយក្នុងការ :ref:`ស្វែងយល់ និងទាញយកអត្ថប្រយោជន៍ពីមុខងារទាំងនោះ <toc-tutorials-plugins>` ដើម្បីកែលម្អ
    បទពិសោធន៍អ្នកប្រើប្រាស់សម្រាប់ vendor runtime module របស់អ្នក។
