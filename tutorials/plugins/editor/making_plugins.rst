.. _doc_making_plugins:

ការបង្កើតកម្មវិធីបន្ថែម (Making plugins)
=========================================

អំពីកម្មវិធីបន្ថែម
-------------------

កម្មវិធីបន្ថែម (plugin) គឺជាវិធីដ៏ល្អមួយដើម្បីពង្រីកកម្មវិធីកែសម្រួលជាមួយនឹងឧបករណ៍មានប្រយោជន៍។ វាអាចត្រូវបានបង្កើតឡើង
ទាំងស្រុងជាមួយ GDScript និង scene ស្តង់ដារ ដោយមិនចាំបាច់ផ្ទុកកម្មវិធីកែសម្រួលឡើងវិញឡើយ។
ខុសពីម៉ូឌុល (modules) អ្នកមិនចាំបាច់បង្កើតកូដ C++ ឬចងក្រងម៉ាស៊ីនឡើងវិញនោះទេ។
ខណៈពេលដែលវាធ្វើឱ្យកម្មវិធីបន្ថែមមានអានុភាពតិចជាងម៉ូឌុល ក៏នៅតែមានរឿងជាច្រើនដែលអ្នកអាច
ធ្វើជាមួយវាបាន។ សូមចំណាំថាកម្មវិធីបន្ថែមគឺស្រដៀងនឹង scene ណាមួយដែលអ្នកអាច
បង្កើតបានរួចហើយ លើកលែងតែវាត្រូវបានបង្កើតឡើងដោយប្រើស្គ្រីបដើម្បីបន្ថែមមុខងារកម្មវិធីកែសម្រួល។

មេរៀននេះនឹងណែនាំអ្នកអំពីការបង្កើតកម្មវិធីបន្ថែមពីរ ដើម្បីឱ្យ
អ្នកអាចយល់ពីរបៀបដែលពួកវាដំណើរការ និងអាចអភិវឌ្ឍកម្មវិធីបន្ថែមផ្ទាល់ខ្លួនរបស់អ្នកបាន។ ទីមួយ
គឺជា node ផ្ទាល់ខ្លួនដែលអ្នកអាចបន្ថែមទៅក្នុង scene ណាមួយក្នុងគម្រោង ហើយ
មួយទៀតគឺជា dock ផ្ទាល់ខ្លួនដែលបន្ថែមទៅក្នុងកម្មវិធីកែសម្រួល។

.. _doc_making_plugins_template:

ការបង្កើតកម្មវិធីបន្ថែម
-----------------------

មុនពេលចាប់ផ្តើម សូមបង្កើតគម្រោងទទេថ្មីមួយនៅកន្លែងណាដែលអ្នកចង់បាន។ វានឹងបម្រើ
ជាមូលដ្ឋានដើម្បីអភិវឌ្ឍ និងសាកល្បងកម្មវិធីបន្ថែម។

រឿងដំបូងដែលអ្នកត្រូវការដើម្បីឱ្យកម្មវិធីកែសម្រួលស្គាល់កម្មវិធីបន្ថែមថ្មី គឺត្រូវ
បង្កើតឯកសារពីរ៖ ``plugin.cfg`` សម្រាប់ការកំណត់រចនាសម្ព័ន្ធ និង tool script ដែលមាន
មុខងារ។ កម្មវិធីបន្ថែមមានផ្លូវស្តង់ដារដូចជា ``addons/plugin_name`` នៅខាងក្នុង
ថតគម្រោង។ Godot ផ្តល់ជូននូវប្រអប់សន្ទនាសម្រាប់បង្កើតឯកសារទាំងនោះ និង
ដាក់ពួកវានៅកន្លែងដែលពួកវាត្រូវនៅ។

នៅក្នុងរបារឧបករណ៍មេ ចុចបញ្ជីទម្លាក់ចុះ ``Project``។ បន្ទាប់មកចុច
``Project Settings...``។ ចូលទៅកាន់ផ្ទាំង ``Addons`` ហើយបន្ទាប់មកចុច
លើប៊ូតុង :button:`Create New Plugin` នៅផ្នែកខាងស្តាំខាងលើ។

អ្នកនឹងឃើញប្រអប់សន្ទនាបង្ហាញឡើង ដូចនេះ៖

.. image:: img/making_plugins-create_plugin_dialog.webp

អត្ថបទជំនួយ (placeholder text) នៅក្នុងប្រអប់នីមួយៗពណ៌នាពីរបៀបដែលវាប៉ះពាល់ដល់
ការបង្កើតឯកសាររបស់កម្មវិធីបន្ថែម និងតម្លៃនៃឯកសារកំណត់រចនាសម្ព័ន្ធ។

ដើម្បីបន្តជាមួយឧទាហរណ៍ សូមប្រើតម្លៃខាងក្រោម៖

.. tabs::
 .. code-tab:: ini GDScript

    Plugin Name: My Custom Node
    Subfolder: my_custom_node
    Description: A custom node made to extend the Godot Engine.
    Author: Your Name Here
    Version: 1.0.0
    Language: GDScript
    Script Name: custom_node.gd

 .. code-tab:: ini C#

    Plugin Name: My Custom Node
    Subfolder: MyCustomNode
    Description: A custom node made to extend the Godot Engine.
    Author: Your Name Here
    Version: 1.0.0
    Language: C#
    Script Name: CustomNode.cs

.. warning::

    នៅក្នុង C# ស្គ្រីប EditorPlugin ត្រូវតែត្រូវបានចងក្រង (compile) ដែល
    តម្រូវឱ្យ build គម្រោង។ បន្ទាប់ពី build គម្រោងរួច កម្មវិធីបន្ថែមអាចត្រូវបាន
    បើកដំណើរការនៅក្នុងផ្ទាំង ``Plugins`` នៃ ``Project Settings``។

អ្នកគួរតែទទួលបានរចនាសម្ព័ន្ធថតដូចនេះ៖

.. image:: img/making_plugins-my_custom_mode_folder.webp

``plugin.cfg`` គឺជាឯកសារ INI ដែលមានទិន្នន័យមេតា (metadata) អំពីកម្មវិធីបន្ថែមរបស់អ្នក។
ឈ្មោះ និងការពិពណ៌នាជួយមនុស្សឱ្យយល់ពីអ្វីដែលវាធ្វើ។
ឈ្មោះរបស់អ្នកជួយឱ្យអ្នកទទួលបានការទទួលស្គាល់យ៉ាងត្រឹមត្រូវសម្រាប់ការងាររបស់អ្នក។
លេខកំណែជួយអ្នកដទៃដឹងថាតើពួកគេមានកំណែហួសសម័យឬអត់។
ប្រសិនបើអ្នកមិនប្រាកដពីរបៀបបង្កើតលេខកំណែ សូមពិនិត្យមើល `Semantic Versioning <https://semver.org/>`_។
ឯកសារស្គ្រីបមេនឹងណែនាំ Godot នូវអ្វីដែលកម្មវិធីបន្ថែមរបស់អ្នកធ្វើនៅក្នុងកម្មវិធីកែសម្រួល
នៅពេលដែលវាត្រូវបានបើកដំណើរការ។

ឯកសារស្គ្រីប
~~~~~~~~~~~~

នៅពេលបង្កើតកម្មវិធីបន្ថែម ប្រអប់សន្ទនានឹងបើកស្គ្រីប EditorPlugin ដោយស្វ័យប្រវត្តិសម្រាប់អ្នក។
ស្គ្រីបនេះមានលក្ខខណ្ឌពីរដែលអ្នកមិនអាចផ្លាស់ប្តូរបាន៖ វាត្រូវតែជាស្គ្រីប ``@tool`` បើមិនដូច្នេះទេវានឹងមិនផ្ទុកបានត្រឹមត្រូវនៅក្នុង
កម្មវិធីកែសម្រួលទេ ហើយវាត្រូវតែទទួលមរតកពី :ref:`class_EditorPlugin`។

.. warning::

    បន្ថែមពីលើស្គ្រីប EditorPlugin ស្គ្រីប GDScript ផ្សេងទៀតណាមួយដែលកម្មវិធីបន្ថែមរបស់អ្នកប្រើ
    ក៏ត្រូវតែ *ជា* tool ផងដែរ។ ស្គ្រីប GDScript ណាមួយដែលគ្មាន ``@tool`` ដែលប្រើដោយកម្មវិធីកែសម្រួល
    នឹងដំណើរការដូចជាឯកសារទទេមួយ!

វាជារឿងសំខាន់ក្នុងការដោះស្រាយការចាប់ផ្តើម និងការសម្អាតធនធាន។
ទម្លាប់ល្អគឺត្រូវប្រើអនុគមន៍និម្មិត (virtual function)
:ref:`_enter_tree() <class_Node_private_method__enter_tree>` ដើម្បីចាប់ផ្តើមកម្មវិធីបន្ថែមរបស់អ្នក និង
:ref:`_exit_tree() <class_Node_private_method__exit_tree>` ដើម្បីសម្អាតវា។ ជាសំណាងល្អ
ប្រអប់សន្ទនាបង្កើត callbacks ទាំងនេះសម្រាប់អ្នក។ ស្គ្រីបរបស់អ្នកគួរតែមានរូបរាង
ដូចនេះ៖

.. _doc_making_plugins_template_code:
.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin


    func _enter_tree():
        # Initialization of the plugin goes here.
        pass


    func _exit_tree():
        # Clean-up of the plugin goes here.
        pass

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class CustomNode : EditorPlugin
    {
        public override void _EnterTree()
        {
            // Initialization of the plugin goes here.
        }

        public override void _ExitTree()
        {
            // Clean-up of the plugin goes here.
        }
    }
    #endif

នេះគឺជាគំរូដ៏ល្អសម្រាប់ប្រើនៅពេលបង្កើតកម្មវិធីបន្ថែមថ្មី។

Node ផ្ទាល់ខ្លួន (A custom node)
--------------------------------

ពេលខ្លះអ្នកចង់បានឥរិយាបថជាក់លាក់មួយនៅក្នុង node ជាច្រើន ដូចជា scene ផ្ទាល់ខ្លួន
ឬ control ដែលអាចប្រើឡើងវិញបាន។ ការបង្កើត instance មានប្រយោជន៍ក្នុងករណីជាច្រើន ប៉ុន្តែ
ពេលខ្លះវាអាចពិបាក ជាពិសេសប្រសិនបើអ្នកកំពុងប្រើវានៅក្នុងគម្រោងជាច្រើន។
ដំណោះស្រាយដ៏ល្អចំពោះបញ្ហានេះ គឺត្រូវបង្កើតកម្មវិធីបន្ថែមដែលបន្ថែម node ជាមួយនឹង
ឥរិយាបថផ្ទាល់ខ្លួន។

សម្រាប់មេរៀននេះ យើងនឹងបង្កើតប៊ូតុងមួយដែលបោះពុម្ពសារនៅពេល
ចុច។ សម្រាប់ការងារនោះ យើងនឹងត្រូវការស្គ្រីបដែលទទួលមរតកពី
:ref:`class_Button`។ វាក៏អាចទទួលមរតកពី
:ref:`class_BaseButton` ប្រសិនបើអ្នកចង់៖

.. tabs::
    .. code-tab:: gdscript GDScript

        # Optional, add to execute in the editor.
        @tool

        # Icons are optional.
        # Alternatively, you may use the UID of the icon or the absolute path.
        @icon("icon.svg")

        # Automatically register the node in the Create New Node dialog
        # and make it available for use with other scripts.
        class_name MyButton
        extends Button


        func _enter_tree():
            pressed.connect(clicked)


        func clicked():
            print("You clicked me!")

    .. code-tab:: csharp

        using Godot;

        // Optional, add to execute in the editor.
        [Tool]

        // Icons are optional.
        // Alternatively, you may use the UID of the icon or the absolute path.
        [Icon("icon.svg")]

        // Automatically register the node in the Create New Node dialog
        // and make it available for use with other scripts.
        [GlobalClass]
        public partial class MyButton : Button
        {
            public override void _EnterTree()
            {
                Pressed += Clicked;
            }

            public void Clicked()
            {
                GD.Print("You clicked me!");
            }
        }

នោះគឺជាអ្វីគ្រប់យ៉ាងសម្រាប់ប៊ូតុងមូលដ្ឋានរបស់យើង។ អ្នកអាចរក្សាទុកវាជា ``my_button.gd`` នៅខាងក្នុង
ថតកម្មវិធីបន្ថែម។ អ្នកអាចមានរូបតំណាង 16×16 ដើម្បីបង្ហាញនៅក្នុង scene tree។ ប្រសិនបើអ្នក
មិនមានទេ អ្នកអាចយករូបតំណាងលំនាំដើមពីម៉ាស៊ីន ហើយរក្សាទុកវានៅក្នុងថត
``addons/my_custom_node`` របស់អ្នកជា ``icon.svg`` ឬប្រើឡូហ្គោ Godot លំនាំដើម
(``@icon("res://icon.svg")``)។

.. tip::

    រូបភាព SVG ដែលត្រូវបានប្រើជារូបតំណាង node ផ្ទាល់ខ្លួនគួរតែបើកដំណើរការ
    :ref:`ជម្រើសនាំចូល <doc_importing_images_editor_import_options>` **Editor > Scale With Editor Scale** និង **Editor > Convert Colors With Editor Theme**។
    នេះអនុញ្ញាតឱ្យរូបតំណាងអនុវត្តតាមការកំណត់មាត្រដ្ឋាន និង theme របស់កម្មវិធីកែសម្រួល ប្រសិនបើរូបតំណាងត្រូវបានរចនាឡើងជាមួយ
    ក្ដារលាយពណ៌ដូចគ្នានឹងរូបតំណាងផ្ទាល់ខ្លួនរបស់ Godot។

.. image:: img/making_plugins-custom_node_icon.png


បន្ទាប់ពីធ្វើដូច្នេះរួច កម្មវិធីបន្ថែមគួរតែមានរួចហើយនៅក្នុងបញ្ជីកម្មវិធីបន្ថែមក្នុង
**Project Settings** ដូច្នេះសូមបើកដំណើរការវាដូចដែលបានពន្យល់នៅក្នុង `ការពិនិត្យមើលលទ្ធផល`_។

បន្ទាប់មកសាកល្បងវាដោយបន្ថែម node ថ្មីរបស់អ្នក៖

.. image:: img/making_plugins-custom_node_create.webp

នៅពេលអ្នកបន្ថែម node នោះ អ្នកអាចឃើញថាវាមានស្គ្រីបដែលអ្នកបានបង្កើត
ភ្ជាប់ទៅនឹងវារួចហើយ។ កំណត់អត្ថបទទៅប៊ូតុង រក្សាទុក ហើយដំណើរការ scene។ នៅពេលអ្នក
ចុចប៊ូតុង អ្នកអាចឃើញអត្ថបទមួយចំនួននៅក្នុង console៖

.. image:: img/making_plugins-custom_node_console.webp

.. _doc_making_plugins_custom_dock:

Dock ផ្ទាល់ខ្លួន (A custom dock)
--------------------------------

ពេលខ្លះ អ្នកត្រូវពង្រីកកម្មវិធីកែសម្រួល និងបន្ថែមឧបករណ៍ដែលអាចប្រើបានជានិច្ច។
វិធីងាយស្រួលក្នុងការធ្វើវា គឺបន្ថែម dock ថ្មីមួយជាមួយនឹងកម្មវិធីបន្ថែម។ Docks គឺគ្រាន់តែជា scene
ដែលផ្អែកលើ Control ដូច្នេះពួកវាត្រូវបានបង្កើតឡើងតាមរបៀបស្រដៀងនឹង scene GUI ធម្មតាដែរ។

ការបង្កើត dock ផ្ទាល់ខ្លួនត្រូវបានធ្វើដូចគ្នានឹង node ផ្ទាល់ខ្លួនដែរ។ បង្កើតឯកសារ
``plugin.cfg`` ថ្មីមួយនៅក្នុងថត ``addons/my_custom_dock`` បន្ទាប់មក
បន្ថែមមាតិកាខាងក្រោមទៅវា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    [plugin]

    name="My Custom Dock"
    description="A custom dock made so I can learn how to make plugins."
    author="Your Name Here"
    version="1.0"
    script="custom_dock.gd"

 .. code-tab:: csharp

    [plugin]

    name="My Custom Dock"
    description="A custom dock made so I can learn how to make plugins."
    author="Your Name Here"
    version="1.0"
    script="CustomDock.cs"

បន្ទាប់មកបង្កើតស្គ្រីប ``custom_dock.gd`` នៅក្នុងថតដូចគ្នា។ កូដខាងក្រោម
នឹងជួយឱ្យអ្នកចាប់ផ្តើម។

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorDock


    func _enter_tree():
        # Initialization of the dock goes here.
        pass


    func _exit_tree():
        # Clean-up of the dock goes here.
        pass

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class CustomNode : EditorDock
    {
        public override void _EnterTree()
        {
            // Initialization of the dock goes here.
        }

        public override void _ExitTree()
        {
            // Clean-up of the dock goes here.
        }
    }
    #endif

ដោយសារយើងកំពុងព្យាយាមបន្ថែម dock ផ្ទាល់ខ្លួនថ្មីមួយ យើងត្រូវបង្កើតមាតិការបស់
dock នោះ។ នេះគ្មានអ្វីក្រៅពី scene Godot ស្តង់ដារនោះទេ៖ គ្រាន់តែបង្កើត
scene ថ្មីមួយនៅក្នុងកម្មវិធីកែសម្រួល បន្ទាប់មកកែសម្រួលវា។

សម្រាប់ editor dock នោះ root node **ត្រូវតែ** ជា :ref:`Control <class_Control>`
ឬ class កូនណាមួយរបស់វា។ នៅពេលបង្កើត scene ថ្មី សូមជ្រើសរើស **User
Interface** នៅក្នុងប្រអប់សន្ទនា Create Root Node ព្រោះវាបង្កើត node ``Control``
សម្រាប់ scene root។ សម្រាប់មេរៀននេះ អ្នកអាចបង្កើតប៊ូតុងតែមួយ។
កុំភ្លេចបន្ថែមអត្ថបទខ្លះទៅប៊ូតុងរបស់អ្នក។

.. image:: img/making_plugins-my_custom_dock_scene.webp

រក្សាទុក scene នេះជា ``my_dock.tscn``។ ឥឡូវនេះ យើងត្រូវយក scene ដែលយើងបានបង្កើត
បន្ទាប់មកបន្ថែមវាជា dock នៅក្នុងកម្មវិធីកែសម្រួល។ សម្រាប់ការងារនេះ អ្នកអាចពឹងផ្អែកលើអនុគមន៍
:ref:`add_dock() <class_EditorPlugin_method_add_dock>` ពី class
:ref:`EditorPlugin <class_EditorPlugin>`។

អ្នកត្រូវជ្រើសរើសទីតាំង dock និងកំណត់ control ដែលត្រូវបន្ថែម
(ដែលជា scene ដែលអ្នកទើបតែបានបង្កើត)។ កុំភ្លេច
**លុប dock ចេញ** នៅពេលកម្មវិធីបន្ថែមត្រូវបានបិទដំណើរការ។
ស្គ្រីបអាចមានរូបរាងដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin


    # A class member to hold the dock during the plugin life cycle.
    var dock


    func _enter_tree():
        # Initialization of the plugin goes here.
        # Load the dock scene and instantiate it.
        var dock_scene = preload("res://addons/my_custom_dock/my_dock.tscn").instantiate()

        # Create the dock and add the loaded scene to it.
        dock = EditorDock.new()
        dock.add_child(dock_scene)

        dock.title = "My Dock"

        # Note that LEFT_UL means the left of the editor, upper-left dock.
        dock.default_slot = EditorDock.DOCK_SLOT_LEFT_UL

        # Allow the dock to be on the left or right of the editor, and to be made floating.
        dock.available_layouts = EditorDock.DOCK_LAYOUT_VERTICAL | EditorDock.DOCK_LAYOUT_FLOATING

        add_dock(dock)


    func _exit_tree():
        # Clean-up of the plugin goes here.
        # Remove the dock.
        remove_dock(dock)
        # Erase the control from the memory.
        dock.queue_free()

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class CustomDock : EditorPlugin
    {
        private EditorDock _dock;

        public override void _EnterTree()
        {
            var dockScene = GD.Load<PackedScene>("res://addons/MyCustomDock/MyDock.tscn").Instantiate<Control>();

            // Create the dock and add the loaded scene to it.
            _dock = new EditorDock();
            _dock.AddChild(dockScene);

            _dock.Title = "My Dock";

            // Note that LeftUl means the left of the editor, upper-left dock.
            _dock.DefaultSlot = EditorDock.DockSlot.LeftUl;

            // Allow the dock to be on the left or right of the editor, and to be made floating.
            _dock.AvailableLayouts = EditorDock.DockLayout.Horizontal | EditorDock.DockLayout.Floating;

            AddDock(_dock);
        }

        public override void _ExitTree()
        {
            // Clean-up of the plugin goes here.
            // Remove the dock.
            RemoveDock(_dock);
            // Erase the control from the memory.
            _dock.QueueFree();
        }
    }
    #endif

សូមចំណាំថា ខណៈពេលដែល dock នឹងបង្ហាញដំបូងនៅទីតាំងដែលបានបញ្ជាក់របស់វា
អ្នកប្រើប្រាស់អាចផ្លាស់ប្តូរទីតាំងរបស់វាដោយសេរី និងរក្សាទុកប្លង់លទ្ធផលបាន។

ការពិនិត្យមើលលទ្ធផល
~~~~~~~~~~~~~~~~~~~

ឥឡូវនេះដល់ពេលត្រូវពិនិត្យមើលលទ្ធផលនៃការងាររបស់អ្នកហើយ។ បើក **Project
Settings** ហើយចុចលើផ្ទាំង **Plugins**។ កម្មវិធីបន្ថែមរបស់អ្នកគួរតែជាកម្មវិធីតែមួយគត់
នៅក្នុងបញ្ជី។

.. image:: img/making_plugins-project_settings.webp

អ្នកអាចឃើញថាកម្មវិធីបន្ថែមមិនទាន់ត្រូវបានបើកដំណើរការទេ។
ចុចប្រអប់ធីក **Enable** ដើម្បីបើកដំណើរការកម្មវិធីបន្ថែម។
Dock គួរតែបង្ហាញឱ្យឃើញមុនពេលអ្នកបិទ
បង្អួចការកំណត់ទៅទៀត។ ឥឡូវនេះអ្នកគួរតែមាន dock ផ្ទាល់ខ្លួនមួយហើយ៖

.. image:: img/making_plugins-custom_dock.webp

.. _doc_making_plugins_autoload:

ការចុះឈ្មោះ autoloads/singletons នៅក្នុងកម្មវិធីបន្ថែម
------------------------------------------------------

វាអាចទៅរួចសម្រាប់កម្មវិធីបន្ថែមសម្រាប់កម្មវិធីកែសម្រួលក្នុងការចុះឈ្មោះ
:ref:`autoloads <doc_singletons_autoload>` ដោយស្វ័យប្រវត្តិនៅពេលកម្មវិធីបន្ថែមត្រូវបានបើកដំណើរការ។
នេះក៏រួមបញ្ចូលទាំងការលុបឈ្មោះ autoload នៅពេលកម្មវិធីបន្ថែមត្រូវបានបិទដំណើរការផងដែរ។

នេះធ្វើឱ្យការរៀបចំកម្មវិធីបន្ថែមកាន់តែលឿនសម្រាប់អ្នកប្រើប្រាស់ ព្រោះពួកគេមិនចាំបាច់បន្ថែម
autoloads ដោយដៃទៅក្នុងការកំណត់គម្រោងរបស់ពួកគេទៀតទេ ប្រសិនបើកម្មវិធីបន្ថែមរបស់អ្នកតម្រូវឱ្យប្រើ
autoload មួយ។

ប្រើកូដខាងក្រោមដើម្បីចុះឈ្មោះ singleton ពីកម្មវិធីបន្ថែមសម្រាប់កម្មវិធីកែសម្រួល៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin

    # Replace this value with a PascalCase autoload name, as per the GDScript style guide.
    const AUTOLOAD_NAME = "SomeAutoload"


    func _enable_plugin():
        # The autoload can be a scene or script file.
        add_autoload_singleton(AUTOLOAD_NAME, "res://addons/my_addon/some_autoload.tscn")


    func _disable_plugin():
        remove_autoload_singleton(AUTOLOAD_NAME)

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class MyEditorPlugin : EditorPlugin
    {
        // Replace this value with a PascalCase autoload name.
        private const string AutoloadName = "SomeAutoload";

        public override void _EnablePlugin()
        {
            // The autoload can be a scene or script file.
            AddAutoloadSingleton(AutoloadName, "res://addons/MyAddon/SomeAutoload.tscn");
        }

        public override void _DisablePlugin()
        {
            RemoveAutoloadSingleton(AutoloadName);
        }
    }
    #endif

ការប្រើប្រាស់កម្មវិធីបន្ថែមរង (Using sub-plugins)
-------------------------------------------------

ជារឿយៗកម្មវិធីបន្ថែមបន្ថែមរឿងជាច្រើន ឧទាហរណ៍ node ផ្ទាល់ខ្លួន និងបន្ទះមួយ។
ក្នុងករណីទាំងនោះ វាអាចកាន់តែងាយស្រួលក្នុងការមានស្គ្រីបកម្មវិធីបន្ថែមដាច់ដោយឡែកសម្រាប់មុខងារនីមួយៗ។
កម្មវិធីបន្ថែមរង (Sub-plugins) អាចត្រូវបានប្រើសម្រាប់ការងារនេះ។

ដំបូងបង្កើតកម្មវិធីបន្ថែម និងកម្មវិធីបន្ថែមរងទាំងអស់ជាកម្មវិធីបន្ថែមធម្មតា៖

.. image:: img/sub_plugin_creation.webp

បន្ទាប់មកផ្លាស់ទីកម្មវិធីបន្ថែមរងទៅក្នុងថតកម្មវិធីបន្ថែមមេ៖

.. image:: img/sub_plugin_moved.webp

Godot នឹងលាក់កម្មវិធីបន្ថែមរងពីបញ្ជីកម្មវិធីបន្ថែម ដើម្បីកុំឱ្យអ្នកប្រើប្រាស់អាចបើក ឬបិទពួកវាបាន។
ផ្ទុយទៅវិញ ស្គ្រីបកម្មវិធីបន្ថែមមេគួរតែបើក និងបិទកម្មវិធីបន្ថែមរងដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends EditorPlugin

    # The main plugin is located at res://addons/my_plugin/
    const PLUGIN_NAME = "my_plugin"

    func _enable_plugin():
        EditorInterface.set_plugin_enabled(PLUGIN_NAME + "/node", true)
        EditorInterface.set_plugin_enabled(PLUGIN_NAME + "/panel", true)

    func _disable_plugin():
        EditorInterface.set_plugin_enabled(PLUGIN_NAME + "/node", false)
        EditorInterface.set_plugin_enabled(PLUGIN_NAME + "/panel", false)

 .. code-tab:: csharp

    #if TOOLS
    using Godot;

    [Tool]
    public partial class MyPlugin : EditorPlugin
    {
        // The main plugin is located at res://addons/my_plugin/
        private const string PluginName = "my_plugin";

        public override void _EnablePlugin()
        {
            EditorInterface.Singleton.SetPluginEnabled(PluginName + "/node", true);
            EditorInterface.Singleton.SetPluginEnabled(PluginName + "/panel", true);
        }

        public override void _DisablePlugin()
        {
            EditorInterface.Singleton.SetPluginEnabled(PluginName + "/node", false);
            EditorInterface.Singleton.SetPluginEnabled(PluginName + "/panel", false);
        }
    }
    #endif

ឈានទៅមុខបន្ថែមទៀត
------------------

ឥឡូវនេះអ្នកបានរៀនពីរបៀបបង្កើតកម្មវិធីបន្ថែមមូលដ្ឋានហើយ អ្នកអាចពង្រីកកម្មវិធីកែសម្រួលតាម
វិធីជាច្រើន។ មុខងារជាច្រើនអាចត្រូវបានបន្ថែមទៅក្នុងកម្មវិធីកែសម្រួលជាមួយ GDScript;
វាគឺជាវិធីដ៏មានអានុភាពមួយដើម្បីបង្កើតកម្មវិធីកែសម្រួលឯកទេសដោយមិនចាំបាច់ចូលជ្រៅទៅក្នុង
ម៉ូឌុល C++ ឡើយ។

អ្នកអាចបង្កើតកម្មវិធីបន្ថែមផ្ទាល់ខ្លួនរបស់អ្នកដើម្បីជួយខ្លួនឯង ហើយចែករំលែកវានៅក្នុង
`Asset Library <https://godotengine.org/asset-library/>`_ ដើម្បីឱ្យមនុស្សគ្រប់គ្នា
អាចទទួលបានអត្ថប្រយោជន៍ពីការងាររបស់អ្នក។
