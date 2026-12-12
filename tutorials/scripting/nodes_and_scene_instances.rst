.. _doc_nodes_and_scene_instances:

Node និង Instance នៃ Scene
==========================

មគ្គុទ្ទេសក៍នេះពន្យល់ពីរបៀបទាញយក node, បង្កើត node, បន្ថែមពួកវាជាកូន និងបង្កើត instance នៃ scene ពីក្នុងកូដ។

.. seealso::

    សូមពិនិត្យមើលមេរៀន :ref:`doc_instancing` ដើម្បីស្វែងយល់អំពីវិធីសាស្ត្ររបស់ Godot ចំពោះការបង្កើត instance នៃ scene។

ការទាញយក node
--------------

អ្នកអាចទទួលបានសេចក្តីយោងទៅកាន់ node ដោយហៅវិធីសាស្ត្រ :ref:`Node.get_node() <class_Node_method_get_node>`។ ដើម្បីឱ្យវិធីនេះដំណើរការ node កូនត្រូវតែមានវត្តមាននៅក្នុង scene tree។ ការទាញយកវានៅក្នុងអនុគមន៍ ``_ready()`` របស់ parent node ធានានូវរឿងនោះ។

ឧទាហរណ៍ ប្រសិនបើអ្នកមាន scene tree បែបនេះ ហើយអ្នកចង់ទទួលបានសេចក្តីយោងទៅកាន់ node Sprite2D និង Camera2D ដើម្បីចូលប្រើពួកវានៅក្នុងស្គ្រីបរបស់អ្នក។

.. image:: img/nodes_and_scene_instances_player_scene_example.webp

ដើម្បីធ្វើដូច្នេះ អ្នកអាចប្រើកូដខាងក្រោម។

.. tabs::
 .. code-tab:: gdscript GDScript

    var sprite2d
    var camera2d

    func _ready():
        sprite2d = get_node("Sprite2D")
        camera2d = get_node("Camera2D")

 .. code-tab:: csharp

    private Sprite2D _sprite2D;
    private Camera2D _camera2D;

    public override void _Ready()
    {
        base._Ready();

        _sprite2D = GetNode<Sprite2D>("Sprite2D");
        _camera2D = GetNode<Camera2D>("Camera2D");
    }

សូមកត់សម្គាល់ថាអ្នកទាញយក node ដោយប្រើឈ្មោះរបស់ពួកវា មិនមែនប្រភេទរបស់ពួកវាទេ។ ខាងលើ "Sprite2D" និង "Camera2D" គឺជាឈ្មោះរបស់ node នៅក្នុង scene។

.. image:: img/nodes_and_scene_instances_sprite_node.webp

ប្រសិនបើអ្នកប្តូរឈ្មោះ node Sprite2D ទៅជា Skin នៅក្នុងផ្ទាំង Scene dock អ្នកត្រូវប្តូរបន្ទាត់ដែលទាញយក node ទៅជា ``get_node("Skin")`` នៅក្នុងស្គ្រីប។

.. image:: img/nodes_and_scene_instances_sprite_node_renamed.webp

ផ្លូវ Node (Node paths)
-----------------------

នៅពេលទទួលបានសេចក្តីយោងទៅកាន់ node អ្នកមិនត្រូវបានកំណត់ត្រឹមតែការទាញយកកូនផ្ទាល់នោះទេ។ អនុគមន៍ ``get_node()`` គាំទ្រផ្លូវ (paths) ស្រដៀងនឹងពេលធ្វើការជាមួយកម្មវិធីរុករកឯកសារដែរ។ បន្ថែមសញ្ញា slash (/) ដើម្បីបំបែក node។

សូមយកឧទាហរណ៍ scene ខាងក្រោម ដោយមានស្គ្រីបភ្ជាប់ទៅកាន់ node UserInterface។

.. image:: img/nodes_and_scene_instances_ui_scene_example.webp

ដើម្បីទទួលបាន node AnimationPlayer អ្នកនឹងប្រើកូដខាងក្រោម។

.. tabs::
 .. code-tab:: gdscript GDScript

    var animation_player

    func _ready():
        animation_player = get_node("ShieldBar/AnimationPlayer")

 .. code-tab:: csharp

    private AnimationPlayer _animationPlayer;

    public override void _Ready()
    {
        base._Ready();

        _animationPlayer = GetNode<AnimationPlayer>("ShieldBar/AnimationPlayer");
    }

.. note:: ដូចគ្នានឹងផ្លូវឯកសារដែរ អ្នកអាចប្រើ ".." ដើម្បីទទួលបាន parent node។ ទោះជាយ៉ាងណា ការអនុវត្តល្អបំផុតគឺជៀសវាងការធ្វើបែបនោះ ដើម្បីកុំឱ្យប៉ះពាល់ដល់ការវេចខ្ចប់ (encapsulation)។
          អ្នកក៏អាចចាប់ផ្តើមផ្លូវជាមួយសញ្ញា forward slash ដើម្បីធ្វើឱ្យវាក្លាយជាផ្លូវដាច់ខាត (absolute path) ដែលក្នុងករណីនោះ node កំពូលបំផុតរបស់អ្នកនឹងជា "/root" ពោលគឺ root viewport ដែលបានកំណត់ជាមុនរបស់កម្មវិធី។

វាក្យសម្ព័ន្ធខ្លី (Syntactic sugar)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចប្រើទម្រង់ខ្លីពីរយ៉ាងដើម្បីបង្រួមកូដរបស់អ្នកនៅក្នុង GDScript។ ទីមួយ ការដាក់ចំណារពន្យល់ ``@onready`` នៅមុនអថេរសមាជិក (member variable) ធ្វើឱ្យវាចាប់ផ្តើមភ្លាមៗមុន callback ``_ready()``។

.. code-block:: gdscript

    @onready var sprite2d = get_node("Sprite2D")

ក៏មានសញ្ញាណខ្លីសម្រាប់ ``get_node()`` ផងដែរ៖ សញ្ញាដុល្លារ "$"។ អ្នកដាក់វានៅមុនឈ្មោះ ឬផ្លូវនៃ node ដែលអ្នកចង់ទាញយក។

.. code-block:: gdscript

    @onready var sprite2d = $Sprite2D
    @onready var animation_player = $ShieldBar/AnimationPlayer

ការបង្កើត node
--------------

ដើម្បីបង្កើត node ពីក្នុងកូដ សូមហៅវិធីសាស្ត្រ ``new()`` របស់វា ដូចប្រភេទទិន្នន័យផ្អែកលើថ្នាក់ផ្សេងទៀតដែរ។

អ្នកអាចរក្សាទុកសេចក្តីយោងនៃ node ដែលទើបបង្កើតថ្មីនៅក្នុងអថេរមួយ ហើយហៅ ``add_child()`` ដើម្បីបន្ថែមវាជាកូននៃ node ដែលអ្នកបានភ្ជាប់ស្គ្រីប។

.. tabs::
 .. code-tab:: gdscript GDScript

    var sprite2d

    func _ready():
        sprite2d = Sprite2D.new() # Create a new Sprite2D.
        add_child(sprite2d) # Add it as a child of this node.

 .. code-tab:: csharp

    private Sprite2D _sprite2D;

    public override void _Ready()
    {
        base._Ready();

        _sprite2D = new Sprite2D(); // Create a new Sprite2D.
        AddChild(_sprite2D); // Add it as a child of this node.
    }

ដើម្បីលុប node និងរំដោះវាចេញពីអង្គចងចាំ អ្នកអាចហៅវិធីសាស្ត្រ ``queue_free()`` របស់វា។ ការធ្វើដូច្នេះដាក់ node ចូលក្នុងជួរសម្រាប់ការលុបនៅចុងបញ្ចប់នៃហ្វ្រេមបច្ចុប្បន្ន បន្ទាប់ពីវាបានបញ្ចប់ការដំណើរការ។ នៅចំណុចនោះ ម៉ាស៊ីនហ្គេមដក node ចេញពី scene និងរំដោះវត្ថុនោះនៅក្នុងអង្គចងចាំ។

.. tabs::
 .. code-tab:: gdscript GDScript

    sprite2d.queue_free()

 .. code-tab:: csharp

    _sprite2D.QueueFree();

មុនពេលហៅ ``sprite2d.queue_free()`` remote scene tree មើលទៅដូចនេះ។

.. image:: img/nodes_and_scene_instances_remote_tree_with_sprite.webp

បន្ទាប់ពីម៉ាស៊ីនហ្គេមបានរំដោះ node រួច remote scene tree លែងបង្ហាញ sprite ទៀតហើយ។

.. image:: img/nodes_and_scene_instances_remote_tree_no_sprite.webp

ជាជម្រើសមួយទៀត អ្នកអាចហៅ ``free()`` ដើម្បីបំផ្លាញ node ភ្លាមៗ។ អ្នកគួរធ្វើបែបនេះដោយប្រុងប្រយ័ត្ន ព្រោះសេចក្តីយោងណាមួយទៅកាន់វានឹងក្លាយជាមិនត្រឹមត្រូវភ្លាមៗ។ យើងសូមណែនាំឱ្យប្រើ ``queue_free()`` លុះត្រាតែអ្នកដឹងច្បាស់ពីអ្វីដែលអ្នកកំពុងធ្វើ។

នៅពេលអ្នករំដោះ node មួយ វាក៏រំដោះកូនទាំងអស់របស់វាផងដែរ។ ដោយសារតែបែបនេះ ដើម្បីលុបមែកទាំងមូលនៃ scene tree អ្នកគ្រាន់តែរំដោះ parent node កំពូលបំផុតប៉ុណ្ណោះ។

ការបង្កើត Instance នៃ Scene
----------------------------

Scene គឺជាគំរូ (templates) ដែលអ្នកអាចបង្កើតច្បាប់ចម្លងបានច្រើនតាមដែលអ្នកចង់បាន។ ប្រតិបត្តិការនេះត្រូវបានគេហៅថា instantiation ហើយការធ្វើវាពីក្នុងកូដកើតឡើងជាពីរជំហាន៖

1. ការផ្ទុក scene ពីថាសក្នុងម៉ាស៊ីន។
2. ការបង្កើត instance នៃធនធាន :ref:`PackedScene <class_PackedScene>` ដែលបានផ្ទុក។

.. tabs::
 .. code-tab:: gdscript GDScript

    var scene = load("res://my_scene.tscn")

 .. code-tab:: csharp

    var scene = GD.Load<PackedScene>("res://MyScene.tscn");

ការផ្ទុក scene ទុកជាមុន (Preloading) អាចបង្កើនបទពិសោធន៍របស់អ្នកប្រើប្រាស់ ព្រោះប្រតិបត្តិការផ្ទុកកើតឡើងនៅពេល compiler អានស្គ្រីប និងមិនមែននៅពេលដំណើរការ (runtime) ទេ។ មុខងារនេះមានតែនៅក្នុង GDScript ប៉ុណ្ណោះ។

.. tabs::
 .. code-tab:: gdscript GDScript

    var scene = preload("res://my_scene.tscn")

នៅចំណុចនោះ ``scene`` គឺជាធនធាន packed scene មិនមែនជា node ទេ។ ដើម្បីបង្កើត node ពិតប្រាកដ អ្នកត្រូវហៅ :ref:`PackedScene.instantiate() <class_PackedScene_method_instantiate>`។ វាត្រឡប់មកវិញនូវ tree នៃ node ដែលអ្នកអាចប្រើជាកូននៃ node បច្ចុប្បន្នរបស់អ្នក។

.. tabs::
 .. code-tab:: gdscript GDScript

    var instance = scene.instantiate()
    add_child(instance)

 .. code-tab:: csharp

    var instance = scene.Instantiate();
    AddChild(instance);

អត្ថប្រយោជន៍នៃដំណើរការពីរជំហាននេះគឺ អ្នកអាចរក្សា packed scene ឱ្យផ្ទុកជាប់ និងបង្កើត instance ថ្មីភ្លាមៗនៅពេលត្រូវការ។ ឧទាហរណ៍ ដើម្បីបង្កើត instance នៃសត្រូវ ឬគ្រាប់កាំភ្លើងជាច្រើនយ៉ាងរហ័ស។
