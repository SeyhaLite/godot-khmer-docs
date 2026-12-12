.. _doc_making_main_screen_plugins:

ការបង្កើតកម្មវិធីបន្ថែមអេក្រង់មេ (Making main screen plugins)
==============================================================

អ្វីដែលមេរៀននេះគ្របដណ្តប់
--------------------------

កម្មវិធីបន្ថែមអេក្រង់មេ (Main screen plugins) អនុញ្ញាតឱ្យអ្នកបង្កើត
UI ថ្មីនៅក្នុងផ្នែកកណ្តាលនៃកម្មវិធីកែសម្រួល ដែលបង្ហាញនៅជាប់នឹងប៊ូតុង
"2D", "3D", "Script", "Game", និង "AssetLib"។ កម្មវិធីបន្ថែមសម្រាប់កម្មវិធីកែសម្រួលបែបនេះ
ត្រូវបានហៅថា "កម្មវិធីបន្ថែមអេក្រង់មេ (Main screen plugins)"។

មេរៀននេះណែនាំអ្នកអំពីការបង្កើតកម្មវិធីបន្ថែមអេក្រង់មេមូលដ្ឋានមួយ។
ដើម្បីភាពសាមញ្ញ កម្មវិធីបន្ថែមអេក្រង់មេរបស់យើងនឹងមានប៊ូតុងតែមួយប៉ុណ្ណោះ
ដែលបោះពុម្ពអត្ថបទទៅកាន់ console។

ការចាប់ផ្តើមកម្មវិធីបន្ថែម
--------------------------

ដំបូងបង្កើតកម្មវិធីបន្ថែមថ្មីមួយពីម៉ឺនុយ Plugins។ សម្រាប់មេរៀននេះ យើងនឹងដាក់
វានៅក្នុងថតដែលមានឈ្មោះថា ``main_screen`` ប៉ុន្តែអ្នកអាចប្រើឈ្មោះណាមួយដែលអ្នកចូលចិត្តបាន។

ស្គ្រីបកម្មវិធីបន្ថែមនឹងភ្ជាប់មកជាមួយវិធីសាស្រ្ត ``_enter_tree()`` និង ``_exit_tree()``
ប៉ុន្តែសម្រាប់កម្មវិធីបន្ថែមអេក្រង់មេ យើងត្រូវបន្ថែមវិធីសាស្រ្តបន្ថែមមួយចំនួនទៀត។
បន្ថែមវិធីសាស្រ្តបួនទៀតដើម្បីឱ្យស្គ្រីបមានរូបរាងដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin


    func _enter_tree():
        pass


    func _exit_tree():
        pass


    func _has_main_screen():
        return true


    func _make_visible(visible):
        pass


    func _get_plugin_name():
        return "Main Screen Plugin"


    func _get_plugin_icon():
        return EditorInterface.get_editor_theme().get_icon("Node", "EditorIcons")

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class MainScreenPlugin : EditorPlugin
    {
        public override void _EnterTree()
        {

        }

        public override void _ExitTree()
        {

        }

        public override bool _HasMainScreen()
        {
            return true;
        }

        public override void _MakeVisible(bool visible)
        {

        }

        public override string _GetPluginName()
        {
            return "Main Screen Plugin";
        }

        public override Texture2D _GetPluginIcon()
        {
            return EditorInterface.Singleton.GetEditorTheme().GetIcon("Node", "EditorIcons");
        }
    }
    #endif

ផ្នែកសំខាន់នៅក្នុងស្គ្រីបនេះគឺអនុគមន៍ ``_has_main_screen()``
ដែលត្រូវបាន override ដើម្បីត្រឡប់ ``true``។ អនុគមន៍នេះត្រូវបានហៅដោយស្វ័យប្រវត្តិ
ដោយកម្មវិធីកែសម្រួលនៅពេលបើកដំណើរការកម្មវិធីបន្ថែម ដើម្បីប្រាប់វាថាកម្មវិធីបន្ថែមនេះ
បន្ថែមទិដ្ឋភាពកណ្តាលថ្មីមួយទៅឱ្យកម្មវិធីកែសម្រួល។ សម្រាប់ពេលនេះ យើងនឹងទុកស្គ្រីបនេះ
ដូច្នេះសិន ហើយយើងនឹងត្រឡប់មករកវាវិញនៅពេលក្រោយ។

Scene អេក្រង់មេ
---------------

បង្កើត scene ថ្មីមួយដែលមាន root node ទទួលមរតកពី ``Control`` (សម្រាប់កម្មវិធីបន្ថែម
ឧទាហរណ៍នេះ យើងនឹងធ្វើឱ្យ root node ជា ``CenterContainer``)។
ជ្រើសរើស root node នេះ ហើយនៅក្នុង viewport សូមចុចម៉ឺនុយ ``Layout``
រួចជ្រើសរើស ``Full Rect``។ អ្នកក៏ត្រូវបើកដំណើរការទង់ទំហំបញ្ឈរ ``Expand``
នៅក្នុង inspector ផងដែរ។
ឥឡូវនេះបន្ទះ (panel) ប្រើប្រាស់ទំហំទាំងអស់ដែលមាននៅក្នុង viewport មេ។

បន្ទាប់មក សូមបន្ថែមប៊ូតុងមួយទៅក្នុងកម្មវិធីបន្ថែមអេក្រង់មេឧទាហរណ៍របស់យើង។
បន្ថែម node ``Button`` ហើយកំណត់អត្ថបទទៅជា "Print Hello" ឬស្រដៀងគ្នា។
បន្ថែមស្គ្រីបទៅប៊ូតុងដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends Button


    func _on_print_hello_pressed():
        print("Hello from the main screen plugin!")

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class PrintHello : Button
    {
        private void OnPrintHelloPressed()
        {
            GD.Print("Hello from the main screen plugin!");
        }
    }


បន្ទាប់មកភ្ជាប់ signal "pressed" ទៅនឹងខ្លួនវាផ្ទាល់។ ប្រសិនបើអ្នកត្រូវការជំនួយជាមួយ signals
សូមមើលអត្ថបទ :ref:`doc_signals`។

យើងបានរួចរាល់ជាមួយបន្ទះអេក្រង់មេហើយ។ រក្សាទុក scene ជា ``main_panel.tscn``។

ធ្វើបច្ចុប្បន្នភាពស្គ្រីបកម្មវិធីបន្ថែម
---------------------------------------

យើងត្រូវធ្វើបច្ចុប្បន្នភាពស្គ្រីប ``main_screen_plugin.gd`` ដើម្បីឱ្យកម្មវិធីបន្ថែម
បង្កើត instance នៃ scene បន្ទះមេរបស់យើង ហើយដាក់វានៅកន្លែងដែលវាត្រូវនៅ។
នេះគឺជាស្គ្រីបកម្មវិធីបន្ថែមពេញលេញ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin


    const MainPanel = preload("res://addons/main_screen/main_panel.tscn")

    var main_panel_instance


    func _enter_tree():
        main_panel_instance = MainPanel.instantiate()
        # Add the main panel to the editor's main viewport.
        EditorInterface.get_editor_main_screen().add_child(main_panel_instance)
        # Hide the main panel. Very much required.
        _make_visible(false)


    func _exit_tree():
        if main_panel_instance:
            main_panel_instance.queue_free()


    func _has_main_screen():
        return true


    func _make_visible(visible):
        if main_panel_instance:
            main_panel_instance.visible = visible


    func _get_plugin_name():
        return "Main Screen Plugin"


    func _get_plugin_icon():
        # Must return some kind of Texture for the icon.
        return EditorInterface.get_editor_theme().get_icon("Node", "EditorIcons")

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class MainScreenPlugin : EditorPlugin
    {
        PackedScene MainPanel = ResourceLoader.Load<PackedScene>("res://addons/main_screen/main_panel.tscn");
        Control MainPanelInstance;

        public override void _EnterTree()
        {
            MainPanelInstance = (Control)MainPanel.Instantiate();
            // Add the main panel to the editor's main viewport.
            EditorInterface.Singleton.GetEditorMainScreen().AddChild(MainPanelInstance);
            // Hide the main panel. Very much required.
            _MakeVisible(false);
        }

        public override void _ExitTree()
        {
            if (MainPanelInstance != null)
            {
                MainPanelInstance.QueueFree();
            }
        }

        public override bool _HasMainScreen()
        {
            return true;
        }

        public override void _MakeVisible(bool visible)
        {
            if (MainPanelInstance != null)
            {
                MainPanelInstance.Visible = visible;
            }
        }

        public override string _GetPluginName()
        {
            return "Main Screen Plugin";
        }

        public override Texture2D _GetPluginIcon()
        {
            // Must return some kind of Texture for the icon.
            return EditorInterface.Singleton.GetEditorTheme().GetIcon("Node", "EditorIcons");
        }
    }
    #endif

បន្ទាត់ជាក់លាក់មួយចំនួនត្រូវបានបន្ថែម។ ``MainPanel`` គឺជាថេរ (constant) ដែលផ្ទុក
សេចក្តីយោងទៅកាន់ scene ហើយយើងបង្កើត instance របស់វាទៅក្នុង ``main_panel_instance``។

អនុគមន៍ ``_enter_tree()`` ត្រូវបានហៅមុន ``_ready()``។ នេះជាកន្លែងដែល
យើងបង្កើត instance នៃ scene បន្ទះមេ ហើយបន្ថែមពួកវាជាកូន (children) នៃផ្នែកជាក់លាក់
របស់កម្មវិធីកែសម្រួល។ យើងប្រើ ``EditorInterface.get_editor_main_screen()`` ដើម្បី
ទទួលបានអេក្រង់កម្មវិធីកែសម្រួលមេ និងបន្ថែម instance បន្ទះមេរបស់យើងជាកូនទៅវា។
យើងហៅអនុគមន៍ ``_make_visible(false)`` ដើម្បីលាក់បន្ទះមេ ដូច្នេះ
វាមិនដណ្តើមទំហំនៅពេលបើកដំណើរការកម្មវិធីបន្ថែមដំបូងឡើយ។

អនុគមន៍ ``_exit_tree()`` ត្រូវបានហៅនៅពេលកម្មវិធីបន្ថែមត្រូវបានបិទដំណើរការ។
ប្រសិនបើអេក្រង់មេនៅតែមាន យើងហៅ ``queue_free()`` ដើម្បីរំដោះ
instance នោះ និងលុបវាចេញពីអង្គចងចាំ។

អនុគមន៍ ``_make_visible()`` ត្រូវបាន override ដើម្បីលាក់ ឬបង្ហាញបន្ទះ
មេតាមតម្រូវការ។ អនុគមន៍នេះត្រូវបានហៅដោយស្វ័យប្រវត្តិដោយកម្មវិធីកែសម្រួលនៅពេលដែល
អ្នកប្រើប្រាស់ចុចលើប៊ូតុង viewport មេនៅផ្នែកខាងលើនៃកម្មវិធីកែសម្រួល។

អនុគមន៍ ``_get_plugin_name()`` និង ``_get_plugin_icon()`` គ្រប់គ្រង
ឈ្មោះ និងរូបតំណាងដែលត្រូវបង្ហាញសម្រាប់ប៊ូតុង viewport មេរបស់កម្មវិធីបន្ថែម។

អនុគមន៍មួយទៀតដែលអ្នកអាចបន្ថែមគឺអនុគមន៍ ``_handles()`` ដែល
អនុញ្ញាតឱ្យអ្នកគ្រប់គ្រងប្រភេទ node ដោយផ្តោតទៅលើអេក្រង់មេដោយស្វ័យប្រវត្តិ
នៅពេលប្រភេទនោះត្រូវបានជ្រើសរើស។ នេះគឺស្រដៀងនឹងរបៀបដែលការចុច
លើ node 3D នឹងប្តូរទៅ viewport 3D ដោយស្វ័យប្រវត្តិ។

រូបតំណាងអេក្រង់មេ
------------------

អ្នកអាចប្រើរូបតំណាងដែលមានស្រាប់ពីកម្មវិធីកែសម្រួល ឬផ្តល់រូបតំណាងផ្ទាល់ខ្លួនរបស់អ្នក
សម្រាប់កម្មវិធីបន្ថែមអេក្រង់មេ។ ក្នុងករណីទាំងពីរ នេះត្រូវបានធ្វើដោយការ override វិធីសាស្រ្ត
``_get_plugin_icon()`` នៅក្នុងស្គ្រីបកម្មវិធីបន្ថែម។

ដើម្បីប្រើរូបតំណាងដែលមានស្រាប់ សូមចម្លងឈ្មោះរូបតំណាងពីគេហទំព័រ
`Godot editor icons <https://godotengine.github.io/editor-icons/>`__។
ប្រើឈ្មោះដែលបានចម្លងពីគេហទំព័រជាប៉ារ៉ាម៉ែត្រ *ទីមួយ* នៃ
``EditorInterface.get_editor_theme().get_icon()`` (ប៉ារ៉ាម៉ែត្រទីពីរគួរតែ
រក្សាជា ``"EditorIcons"``)។

អ្នកអាចប្រើរូបតំណាងផ្ទាល់ខ្លួនដោយត្រឡប់អ្វីមួយដូចជា
``preload("res://addons/main_screen/icon.svg")``។ នៅពេលរចនារូបតំណាងផ្ទាល់ខ្លួនរបស់អ្នក
អ្នកគួរតែអនុវត្តតាមគោលការណ៍ណែនាំដូចគ្នានឹងរូបតំណាង node (ណែនាំទម្រង់ SVG
ទំហំ 16×16)។ សូមមើល :ref:`doc_editor_icons` សម្រាប់ព័ត៌មានអំពីរបៀបបង្កើតរូបតំណាង
សម្រាប់កម្មវិធីបន្ថែមរបស់អ្នក។

សាកល្បងកម្មវិធីបន្ថែម
---------------------

បើកដំណើរការកម្មវិធីបន្ថែមនៅក្នុង Project Settings។ អ្នកនឹងសង្កេតឃើញប៊ូតុងថ្មីមួយនៅជាប់
2D, 3D, Script នៅខាងលើ viewport មេ។ ការចុចលើវានឹងនាំអ្នកទៅកាន់
កម្មវិធីបន្ថែមអេក្រង់មេថ្មីរបស់អ្នក ហើយប៊ូតុងនៅកណ្តាលនឹងបោះពុម្ពអត្ថបទ។

ប្រសិនបើអ្នកចង់សាកល្បងកំណែដែលបានបញ្ចប់នៃកម្មវិធីបន្ថែមនេះ
សូមពិនិត្យមើលឧទាហរណ៍កម្មវិធីបន្ថែមនៅទីនេះ៖
https://github.com/godotengine/godot-demo-projects/tree/master/plugins

ប្រសិនបើអ្នកចង់ឃើញឧទាហរណ៍ពេញលេញបន្ថែមទៀតអំពីអ្វីដែលកម្មវិធីបន្ថែមអេក្រង់មេ
អាចធ្វើបាន សូមពិនិត្យមើលគម្រោងសាកល្បង 2.5D នៅទីនេះ៖
https://github.com/godotengine/godot-demo-projects/tree/master/misc/2.5d
