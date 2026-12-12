.. _doc_singletons_autoload:

Singletons (Autoload)
=====================

សេចក្តីផ្តើម
------------

ប្រព័ន្ធ scene របស់ Godot ទោះបីជាមានឥទ្ធិពល និងបត់បែនបានក៏ដោយ ក៏មានគុណវិបត្តិមួយដែរ៖ មិនមានវិធីសាស្ត្រសម្រាប់រក្សាទុកព័ត៌មាន (ឧ. ពិន្ទុ ឬសារពើភណ្ឌរបស់អ្នកលេង) ដែលត្រូវការដោយ scene ច្រើនជាងមួយនោះទេ។

វាអាចដោះស្រាយបញ្ហានេះបានជាមួយនឹងវិធីជំនួសមួយចំនួន ប៉ុន្តែពួកវាមកជាមួយដែនកំណត់ផ្ទាល់ខ្លួន៖

-  អ្នកអាចប្រើ scene "មេ" (master) ដែលផ្ទុក និងដក scene ផ្សេងទៀតជាកូនរបស់វា។ ទោះជាយ៉ាងណា នេះមានន័យថាអ្នកមិនអាចដំណើរការ scene ទាំងនោះដោយឡែកពីគ្នាហើយរំពឹងថាពួកវានឹងដំណើរការបានត្រឹមត្រូវទៀតទេ។
-  ព័ត៌មានអាចត្រូវបានរក្សាទុកទៅថាសនៅក្នុង ``user://`` ហើយបន្ទាប់មកផ្ទុកដោយ scene ដែលត្រូវការវា ប៉ុន្តែការរក្សាទុក និងផ្ទុកទិន្នន័យញឹកញាប់គឺមានភាពសាំញ៉ាំ និងអាចយឺត។

`លំនាំ Singleton (Singleton pattern) <https://en.wikipedia.org/wiki/Singleton_pattern>`_ គឺជាឧបករណ៍ដ៏មានប្រយោជន៍សម្រាប់ដោះស្រាយករណីប្រើប្រាស់ទូទៅដែលអ្នកត្រូវរក្សាទុកព័ត៌មានជាប់លាប់រវាង scene។ ក្នុងករណីរបស់យើង វាអាចប្រើ scene ឬថ្នាក់ដូចគ្នាឡើងវិញសម្រាប់ singleton ច្រើនបាន ដរាបណាពួកវាមានឈ្មោះខុសគ្នា។

ដោយប្រើគំនិតនេះ អ្នកអាចបង្កើតវត្ថុដែល៖

- ត្រូវបានផ្ទុកជានិច្ច មិនថា scene ណាមួយកំពុងដំណើរការនាពេលបច្ចុប្បន្នទេ។
- អាចរក្សាទុកអថេរសកល (global variables) ដូចជាព័ត៌មានអ្នកលេង។
- អាចគ្រប់គ្រងការប្តូរ scene និងការផ្លាស់ប្តូររវាង scene។
- *ដើរតួ* ដូចជា singleton ព្រោះ GDScript មិនគាំទ្រអថេរសកលតាមការរចនាឡើយ។

ការ autoload node និងស្គ្រីបអាចផ្តល់ឱ្យយើងនូវលក្ខណៈទាំងនេះ។

.. note::

    Godot នឹងមិនធ្វើឱ្យ Autoload ក្លាយជា singleton "ពិតប្រាកដ" តាមលំនាំរចនា singleton នោះទេ។ វានៅតែអាចត្រូវបានបង្កើត instance ច្រើនជាងម្តងដោយអ្នកប្រើប្រាស់ប្រសិនបើចង់បាន។

.. tip::

    ប្រសិនបើអ្នកកំពុងបង្កើត autoload ជាផ្នែកនៃ editor plugin សូមពិចារណា
    :ref:`ការចុះឈ្មោះវាដោយស្វ័យប្រវត្តិនៅក្នុង Project Settings <doc_making_plugins_autoload>`
    នៅពេល plugin ត្រូវបានបើក។

Autoload
--------

អ្នកអាចបង្កើត Autoload ដើម្បីផ្ទុក scene ឬស្គ្រីបដែលទទួលមរតកពី :ref:`class_Node`។

.. note::

    នៅពេល autoloading ស្គ្រីបមួយ :ref:`class_Node` មួយនឹងត្រូវបានបង្កើត ហើយស្គ្រីបនឹងត្រូវបានភ្ជាប់ទៅវា។ Node នេះនឹងត្រូវបានបន្ថែមទៅ root viewport មុនពេល scene ផ្សេងទៀតត្រូវបានផ្ទុក។

.. image:: img/singleton.webp

ដើម្បី autoload scene ឬស្គ្រីប សូមចាប់ផ្តើមពីម៉ឺនុយ ហើយចូលទៅកាន់ **Project > Project Settings > Globals > Autoload**។

.. image:: img/autoload_tab.webp

នៅទីនេះ អ្នកអាចបន្ថែម scene ឬស្គ្រីបតាមចំនួនដែលអ្នកចង់បាន។ ធាតុនីមួយៗនៅក្នុងបញ្ជីតម្រូវឱ្យមានឈ្មោះមួយ ដែលត្រូវបានកំណត់ជាលក្ខណៈសម្បត្តិ ``name`` របស់ node។ លំដាប់នៃធាតុនៅពេលពួកវាត្រូវបានបន្ថែមទៅ global scene tree អាចត្រូវបានកែប្រែដោយប្រើគ្រាប់ចុចព្រួញឡើង/ចុះ។ ដូច scene ធម្មតាដែរ ម៉ាស៊ីនហ្គេមនឹងអាន node ទាំងនេះតាមលំដាប់ពីលើចុះក្រោម។

.. image:: img/autoload_example.webp

ប្រសិនបើជួរឈរ **Enable** ត្រូវបានធីក (ដែលជាលំនាំដើម) នោះ singleton អាចត្រូវបានចូលប្រើដោយផ្ទាល់នៅក្នុង GDScript៖

.. tabs::
 .. code-tab:: gdscript GDScript

   PlayerVariables.health -= 10

ជួរឈរ **Enable** មិនមានឥទ្ធិពលនៅក្នុងកូដ C# ទេ។ ទោះជាយ៉ាងណា ប្រសិនបើ singleton គឺជាស្គ្រីប C# ឥទ្ធិពលស្រដៀងគ្នាអាចសម្រេចបានដោយបញ្ចូល static property ហៅថា ``Instance`` ហើយកំណត់វានៅក្នុង ``_Ready()``៖

.. tabs::
 .. code-tab:: csharp

    public partial class PlayerVariables : Node
    {
        public static PlayerVariables Instance { get; private set; }

        public int Health { get; set; }

        public override void _Ready()
        {
            Instance = this;
        }
    }

នេះអនុញ្ញាតឱ្យ singleton ត្រូវបានចូលប្រើពីកូដ C# ដោយគ្មាន ``GetNode()`` និងគ្មាន typecast៖

.. tabs::
 .. code-tab:: csharp

    PlayerVariables.Instance.Health -= 10;

សូមកត់សម្គាល់ថាវត្ថុ autoload (ស្គ្រីប និង/ឬ scene) ត្រូវបានចូលប្រើដូចគ្នានឹង node ផ្សេងទៀតនៅក្នុង scene tree ដែរ។ តាមពិតទៅ ប្រសិនបើអ្នកមើល scene tree ដែលកំពុងដំណើរការ អ្នកនឹងឃើញ node ដែលបាន autoload បង្ហាញឡើង៖

.. image:: img/autoload_runtime.webp

.. warning::

    Autoloads **មិនត្រូវ** ដកចេញដោយប្រើ ``free()`` ឬ ``queue_free()`` នៅពេលដំណើរការឡើយ បើមិនដូច្នេះទេ ម៉ាស៊ីនហ្គេមនឹងគាំង។

កម្មវិធីប្តូរ Scene ផ្ទាល់ខ្លួន (Custom scene switcher)
---------------------------------------------------------

មេរៀននេះនឹងបង្ហាញពីការបង្កើតកម្មវិធីប្តូរ scene ដោយប្រើ autoloads។
សម្រាប់ការប្តូរ scene មូលដ្ឋាន អ្នកអាចប្រើវិធីសាស្ត្រ :ref:`SceneTree.change_scene_to_file() <class_SceneTree_method_change_scene_to_file>` (សូមមើល :ref:`doc_scene_tree` សម្រាប់ព័ត៌មានលម្អិត)។ ទោះជាយ៉ាងណា ប្រសិនបើអ្នកត្រូវការឥរិយាបថស្មុគស្មាញជាងនេះនៅពេលផ្លាស់ប្តូរ scene វិធីសាស្ត្រនេះផ្តល់មុខងារច្រើនជាង។

ដើម្បីចាប់ផ្តើម សូមទាញយកគំរូពីទីនេះ៖
`singleton_autoload_starter.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/singleton_autoload_starter.zip>`_
ហើយបើកវានៅក្នុង Godot។

ផ្ទាំងមួយដែលជូនដំណឹងអ្នកថាគម្រោងត្រូវបានបើកចុងក្រោយនៅក្នុងកំណែ Godot ចាស់ជាងនេះអាចនឹងលេចឡើង នោះមិនមែនជាបញ្ហាទេ។ ចុច *Ok* ដើម្បីបើកគម្រោង។

គម្រោងនេះមាន scene ពីរ៖ ``scene_1.tscn`` និង ``scene_2.tscn``។ scene នីមួយៗមាន label បង្ហាញឈ្មោះ scene និងប៊ូតុងមួយដែលមាន signal ``pressed()`` របស់វាបានភ្ជាប់រួច។ នៅពេលអ្នកដំណើរការគម្រោង វាចាប់ផ្តើមនៅក្នុង ``scene_1.tscn``។ ទោះជាយ៉ាងណា ការចុចប៊ូតុងមិនធ្វើអ្វីឡើយ។

ការបង្កើតស្គ្រីប
~~~~~~~~~~~~~~~~

បើកផ្ទាំង **Script** ហើយបង្កើតស្គ្រីបថ្មីមួយឈ្មោះ ``global.gd``។
ត្រូវប្រាកដថាវាទទួលមរតកពី ``Node``៖

.. image:: img/autoload_script.webp

ជំហានបន្ទាប់គឺបន្ថែមស្គ្រីបនេះទៅក្នុងបញ្ជី autoload។
ចាប់ផ្តើមពីម៉ឺនុយ បើក **Project > Project Settings > Globals > Autoload** ហើយជ្រើសរើសស្គ្រីបដោយចុចប៊ូតុង browse ឬវាយផ្លូវរបស់វា៖ ``res://global.gd``។ ចុច **Add** ដើម្បីបន្ថែមវាទៅក្នុងបញ្ជី autoload ហើយដាក់ឈ្មោះវាថា "Global" ដែលត្រូវការសម្រាប់ស្គ្រីបនានាដើម្បីចូលប្រើវាតាមឈ្មោះ "Global"៖

.. image:: img/autoload_tutorial1.webp

ឥឡូវនេះ រាល់ពេលដែលយើងដំណើរការ scene ណាមួយនៅក្នុងគម្រោង ស្គ្រីបនេះនឹងត្រូវបានផ្ទុកជានិច្ច។

ត្រឡប់ទៅកាន់ស្គ្រីបវិញ វាត្រូវទាញយក scene បច្ចុប្បន្ននៅក្នុងអនុគមន៍ ``_ready()``។ ទាំង scene បច្ចុប្បន្ន (មួយដែលមានប៊ូតុង) និង ``global.gd`` គឺជាកូនរបស់ root ប៉ុន្តែ node ដែលបាន autoload តែងតែនៅមុនគេជានិច្ច។ នេះមានន័យថាកូនចុងក្រោយរបស់ root តែងតែជា scene ដែលបានផ្ទុក។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node

    var current_scene = null

    func _ready():
        var root = get_tree().root
        # Using a negative index counts from the end, so this gets the last child node of `root`.
        current_scene = root.get_child(-1)

 .. code-tab:: csharp

    using Godot;

    public partial class Global : Node
    {
        public Node CurrentScene { get; set; }

        public override void _Ready()
        {
            Viewport root = GetTree().Root;
            // Using a negative index counts from the end, so this gets the last child node of `root`.
            CurrentScene = root.GetChild(-1);
        }
    }

ឥឡូវនេះ យើងត្រូវការអនុគមន៍មួយសម្រាប់ផ្លាស់ប្តូរ scene។ អនុគមន៍នេះត្រូវរំដោះ (free) scene បច្ចុប្បន្ន ហើយជំនួសវាដោយ scene ដែលបានស្នើសុំ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func goto_scene(path):
        # This function will usually be called from a signal callback,
        # or some other function in the current scene.
        # Deleting the current scene at this point is
        # a bad idea, because it may still be executing code.
        # This will result in a crash or unexpected behavior.

        # The solution is to defer the load to a later time, when
        # we can be sure that no code from the current scene is running:

        _deferred_goto_scene.call_deferred(path)


    func _deferred_goto_scene(path):
        # It is now safe to remove the current scene.
        current_scene.free()

        # Load the new scene.
        var s = ResourceLoader.load(path)

        # Instantiate the new scene.
        current_scene = s.instantiate()

        # Add it to the active scene, as child of root.
        get_tree().root.add_child(current_scene)

        # Optionally, to make it compatible with the SceneTree.change_scene_to_file() API.
        get_tree().current_scene = current_scene

 .. code-tab:: csharp

    public void GotoScene(string path)
    {
        // This function will usually be called from a signal callback,
        // or some other function from the current scene.
        // Deleting the current scene at this point is
        // a bad idea, because it may still be executing code.
        // This will result in a crash or unexpected behavior.

        // The solution is to defer the load to a later time, when
        // we can be sure that no code from the current scene is running:

        CallDeferred(MethodName.DeferredGotoScene, path);
    }

    public void DeferredGotoScene(string path)
    {
        // It is now safe to remove the current scene.
        CurrentScene.Free();

        // Load a new scene.
        var nextScene = GD.Load<PackedScene>(path);

        // Instantiate the new scene.
        CurrentScene = nextScene.Instantiate();

        // Add it to the active scene, as child of root.
        GetTree().Root.AddChild(CurrentScene);

        // Optionally, to make it compatible with the SceneTree.change_scene_to_file() API.
        GetTree().CurrentScene = CurrentScene;
    }

ដោយប្រើ :ref:`Object.call_deferred() <class_Object_method_call_deferred>` អនុគមន៍ទីពីរនឹងដំណើរការតែនៅពេលដែលកូដទាំងអស់ពី scene បច្ចុប្បន្នបានបញ្ចប់ប៉ុណ្ណោះ។ ដូច្នេះ scene បច្ចុប្បន្ននឹងមិនត្រូវបានដកចេញខណៈពេលដែលវានៅតែត្រូវបានប្រើប្រាស់ (ពោលគឺកូដរបស់វានៅតែកំពុងដំណើរការ) ឡើយ។

ជាចុងក្រោយ យើងត្រូវបំពេញអនុគមន៍ callback ទទេនៅក្នុង scene ទាំងពីរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Add to 'scene_1.gd'.

    func _on_button_pressed():
        Global.goto_scene("res://scene_2.tscn")

 .. code-tab:: csharp

    // Add to 'Scene1.cs'.

    private void OnButtonPressed()
    {
        var global = GetNode<Global>("/root/Global");
        global.GotoScene("res://Scene2.tscn");
    }

និង

.. tabs::
 .. code-tab:: gdscript GDScript

    # Add to 'scene_2.gd'.

    func _on_button_pressed():
        Global.goto_scene("res://scene_1.tscn")

 .. code-tab:: csharp

    // Add to 'Scene2.cs'.

    private void OnButtonPressed()
    {
        var global = GetNode<Global>("/root/Global");
        global.GotoScene("res://Scene1.tscn");
    }

ដំណើរការគម្រោង និងសាកល្បងថាអ្នកអាចប្តូររវាង scene ដោយចុចប៊ូតុង។

.. note::

    នៅពេល scene មានទំហំតូច ការផ្លាស់ប្តូរគឺកើតឡើងភ្លាមៗ។ ទោះជាយ៉ាងណា ប្រសិនបើ scene របស់អ្នកមានភាពស្មុគស្មាញជាងនេះ ពួកវាអាចចំណាយពេលគួរឱ្យកត់សម្គាល់ដើម្បីបង្ហាញ។
    ដើម្បីស្វែងយល់ពីរបៀបដោះស្រាយបញ្ហានេះ សូមមើលមេរៀនបន្ទាប់៖ :ref:`doc_background_loading`។

    ជាជម្រើសមួយទៀត ប្រសិនបើពេលវេលាផ្ទុកខ្លី (តិចជាង 3 វិនាទី ឬប្រហែលនោះ) អ្នកអាចបង្ហាញ "loading plaque" ដោយបង្ហាញធាតុ 2D ប្រភេទណាមួយភ្លាមៗមុនពេលផ្លាស់ប្តូរ scene។ បន្ទាប់មកអ្នកអាចលាក់វាភ្លាមៗបន្ទាប់ពី scene ត្រូវបានផ្លាស់ប្តូរ។ វាអាចត្រូវបានប្រើដើម្បីបង្ហាញអ្នកលេងថា scene កំពុងត្រូវបានផ្ទុក។
