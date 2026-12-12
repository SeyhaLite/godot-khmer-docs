.. _doc_scenes_versus_scripts:

ពេលណាគួរប្រើ Scene ធៀបនឹង Script
================================

យើងបានពិភាក្សារួចហើយអំពីភាពខុសគ្នារវាង scene និង script។ Script កំណត់ផ្នែកបន្ថែមនៃ engine class ជាមួយកូដបែប imperative ចំណែក scene កំណត់ដោយកូដបែប declarative។

ជាលទ្ធផល សមត្ថភាពនៃប្រព័ន្ធនីមួយៗគឺខុសគ្នា។ Scene អាចកំណត់របៀបដែល extended class ចាប់ផ្តើមដំណើរការ ប៉ុន្តែមិនអាចកំណត់ឥរិយាបថជាក់ស្តែងរបស់វាបានទេ។ Scene ជារឿយៗត្រូវបានប្រើប្រាស់រួមជាមួយ script ដោយ scene ប្រកាសអំពីសមាសភាពនៃ node ហើយ script បន្ថែមឥរិយាបថដោយប្រើកូដបែប imperative។

ប្រភេទអនាមិក (Anonymous types)
-------------------------------

វា *អាចទៅរួច* ក្នុងការកំណត់មាតិការបស់ scene ទាំងស្រុងដោយប្រើ script តែមួយមុខ។ តាមខ្លឹមសារ នេះគឺជាអ្វីដែល Godot Editor ធ្វើ គ្រាន់តែធ្វើនៅក្នុង C++ constructor នៃ object របស់វាប៉ុណ្ណោះ។

ប៉ុន្តែ ការជ្រើសរើសថាតើត្រូវប្រើមួយណាអាចជាភាពស្រពិចស្រពិល។ ការបង្កើត script instances គឺដូចគ្នាបេះបិទទៅនឹងការបង្កើត class នៅក្នុង engine ចំណែកឯការដោះស្រាយ scene តម្រូវឱ្យមានការផ្លាស់ប្តូរ API៖

.. tabs::
  .. code-tab:: gdscript GDScript

    const MyNode = preload("my_node.gd")
    const MyScene = preload("my_scene.tscn")
    var node = Node.new()
    var my_node = MyNode.new() # Same method call.
    var my_scene = MyScene.instantiate() # Different method call.
    var my_inherited_scene = MyScene.instantiate(PackedScene.GEN_EDIT_STATE_MAIN) # Create scene inheriting from MyScene.

  .. code-tab:: csharp

    using Godot;

    public partial class Game : Node
    {
        public static CSharpScript MyNode { get; } =
            GD.Load<CSharpScript>("res://Path/To/MyNode.cs");
        public static PackedScene MyScene { get; } =
            GD.Load<PackedScene>("res://Path/To/MyScene.tscn");
        private Node _node;
        private Node _myNode;
        private Node _myScene;
        private Node _myInheritedScene;

        public Game()
        {
            _node = new Node();
            _myNode = MyNode.New().As<Node>();
            // Different than calling new() or MyNode.New(). Instantiated from a PackedScene.
            _myScene = MyScene.Instantiate();
            // Create scene inheriting from MyScene.
            _myInheritedScene = MyScene.Instantiate(PackedScene.GenEditState.Main);
        }
    }

ម្យ៉ាងទៀត script នឹងដំណើរការយឺតជាង scene បន្តិច ដោយសារភាពខុសគ្នានៃល្បឿនរវាងកូដ engine និងកូដ script។ Node កាន់តែធំ និងកាន់តែស្មុគស្មាញ នោះកាន់តែមានហេតុផលច្រើនក្នុងការបង្កើតវាជា scene។

ប្រភេទដែលមានឈ្មោះ (Named types)
--------------------------------

Script អាចត្រូវបានចុះបញ្ជីជាប្រភេទថ្មីនៅក្នុង editor ផ្ទាល់។ នេះបង្ហាញវាជាប្រភេទថ្មីនៅក្នុងប្រអប់បង្កើត node ឬ resource ជាមួយនឹងរូបតំណាង (icon) ជាជម្រើស។ តាមវិធីនេះ សមត្ថភាពរបស់អ្នកប្រើប្រាស់ក្នុងការប្រើប្រាស់ script កាន់តែរលូនជាងមុន។ ជំនួសឱ្យការត្រូវ...

1. ស្គាល់ប្រភេទមូលដ្ឋាន (base type) នៃ script ដែលពួកគេចង់ប្រើ។

2. បង្កើត instance នៃប្រភេទមូលដ្ឋាននោះ។

3. បន្ថែម script ទៅកាន់ node។

ជាមួយនឹង script ដែលបានចុះបញ្ជី ប្រភេទ scripted ក្លាយជាជម្រើសបង្កើតមួយដូចជា node និង resource ផ្សេងទៀតនៅក្នុងប្រព័ន្ធដែរ។ ប្រអប់បង្កើតថែមទាំងមានរបារស្វែងរកដើម្បីរកមើលប្រភេទតាមឈ្មោះទៀតផង។

មានប្រព័ន្ធពីរសម្រាប់ការចុះបញ្ជីប្រភេទ៖

- :ref:`Custom Types <doc_making_plugins>`

   - សម្រាប់តែ Editor ប៉ុណ្ណោះ។ Typenames មិនអាចចូលប្រើបាននៅពេល runtime ទេ។

   - មិនគាំទ្រ inherited custom types ទេ។

   - ជាឧបករណ៍ចាប់ផ្តើម (initializer tool)។ បង្កើត node ជាមួយ script។ គ្មានអ្វីលើសពីនេះទេ។

   - Editor មិនមានការដឹងអំពីប្រភេទនៃ script ឬទំនាក់ទំនងរបស់វាទៅនឹងប្រភេទ engine ឬ script ផ្សេងទៀតឡើយ។

   - អនុញ្ញាតឱ្យអ្នកប្រើប្រាស់កំណត់រូបតំណាង (icon)។

   - ដំណើរការសម្រាប់ភាសា scripting ទាំងអស់ ព្រោះវាដោះស្រាយជាមួយ Script resources ជាទូទៅ។

   - រៀបចំដោយប្រើ :ref:`EditorPlugin.add_custom_type <class_EditorPlugin_method_add_custom_type>`។

- :ref:`Script Classes <doc_gdscript_basics_class_name>`

   - អាចចូលប្រើបានទាំងនៅក្នុង Editor និង runtime។

   - បង្ហាញទំនាក់ទំនង inheritance ទាំងស្រុង។

   - បង្កើត node ជាមួយ script ប៉ុន្តែក៏អាចផ្លាស់ប្តូរប្រភេទ ឬ extend ប្រភេទពីក្នុង editor បានផងដែរ។

   - Editor ដឹងអំពីទំនាក់ទំនង inheritance រវាង scripts, script classes និង engine C++ classes។

   - អនុញ្ញាតឱ្យអ្នកប្រើប្រាស់កំណត់រូបតំណាង (icon)។

   - អ្នកអភិវឌ្ឍន៍ Engine ត្រូវតែបន្ថែមការគាំទ្រសម្រាប់ភាសាដោយដៃ (ទាំងការបង្ហាញឈ្មោះ និងការចូលប្រើនៅពេល runtime)។

   - Editor ស្កេនថតគម្រោង និងចុះបញ្ជីឈ្មោះដែលបានបង្ហាញណាមួយសម្រាប់ភាសា scripting ទាំងអស់។ ភាសា scripting នីមួយៗត្រូវតែអនុវត្តការគាំទ្រផ្ទាល់ខ្លួនសម្រាប់ការបង្ហាញព័ត៌មាននេះ។

វិធីសាស្ត្រទាំងពីរសុទ្ធតែបន្ថែមឈ្មោះទៅក្នុងប្រអប់បង្កើត ប៉ុន្តែជាពិសេស script classes ក៏អនុញ្ញាតឱ្យអ្នកប្រើប្រាស់ចូលប្រើ typename ដោយមិនចាំបាច់ផ្ទុក script resource ផងដែរ។ ការបង្កើត instances និងការចូលប្រើថេរ ឬ static methods អាចធ្វើទៅបានពីគ្រប់ទីកន្លែង។

ជាមួយនឹងមុខងារបែបនេះ អ្នកប្រហែលជាចង់ឱ្យប្រភេទរបស់អ្នកជា script ដោយគ្មាន scene ដោយសារតែភាពងាយស្រួលក្នុងការប្រើប្រាស់ដែលវាផ្តល់ជូនអ្នកប្រើប្រាស់។ អ្នកដែលកំពុងអភិវឌ្ឍ plugins ឬបង្កើតឧបករណ៍ផ្ទៃក្នុងសម្រាប់អ្នករចនាប្រើប្រាស់ នឹងយល់ថាវិធីនេះងាយស្រួលជាង។

គុណវិបត្តិគឺថា វាក៏មានន័យថាត្រូវប្រើប្រាស់ការសរសេរកម្មវិធីបែប imperative ជាចម្បងផងដែរ។

ដំណើរការនៃ Script ធៀបនឹង PackedScene
---------------------------------------

ទិដ្ឋភាពចុងក្រោយដែលត្រូវពិចារណានៅពេលជ្រើសរើស scene និង script គឺល្បឿនប្រតិបត្តិ (execution speed)។

នៅពេលទំហំនៃ object កើនឡើង ទំហំដែល script ត្រូវការដើម្បីបង្កើត និងចាប់ផ្តើមពួកវាក៏កើនឡើងធំជាងមុនដែរ។ ការបង្កើតឋានានុក្រម node បង្ហាញពីរឿងនេះ។ Logic របស់ Node នីមួយៗអាចមានប្រវែងរាប់រយបន្ទាត់កូដ។

ឧទាហរណ៍កូដខាងក្រោមបង្កើត ``Node`` ថ្មីមួយ ផ្លាស់ប្តូរឈ្មោះរបស់វា កំណត់ script ឱ្យវា កំណត់ parent អនាគតរបស់វាជា owner ដើម្បីឱ្យវាត្រូវបានរក្សាទុកទៅក្នុងថាសជាមួយគ្នា ហើយចុងក្រោយបន្ថែមវាជា child នៃ ``Main`` node៖

.. tabs::
  .. code-tab:: gdscript GDScript

    # main.gd
    extends Node

    func _init():
        var child = Node.new()
        child.name = "Child"
        child.script = preload("child.gd")
        add_child(child)
        child.owner = self

  .. code-tab:: csharp

    using Godot;

    public partial class Main : Node
    {
        public Node Child { get; set; }

        public Main()
        {
            Child = new Node();
            Child.Name = "Child";
            var childID = Child.GetInstanceId();
            Child.SetScript(GD.Load<Script>("res://Path/To/Child.cs"));
            // SetScript() causes the C# wrapper object to be disposed, so obtain a new
            // wrapper for the Child node using its instance ID before proceeding.
            Child = (Node)GodotObject.InstanceFromId(childID);
            AddChild(Child);
            Child.Owner = this;
        }
    }

កូដ Script បែបនេះគឺយឺតជាងកូដ C++ នៅខាង engine ឆ្ងាយណាស់។ សេចក្តីណែនាំនីមួយៗធ្វើការហៅទៅកាន់ scripting API ដែលនាំឱ្យមាន "lookups" ជាច្រើននៅផ្នែកខាងក្រោយ (back-end) ដើម្បីស្វែងរក logic ដែលត្រូវអនុវត្ត។

Scene ជួយជៀសវាងបញ្ហាដំណើរការនេះ។ :ref:`PackedScene <class_PackedScene>` ដែលជាប្រភេទមូលដ្ឋានដែល scene inherit ពី កំណត់ resources ដែលប្រើទិន្នន័យ serialized ដើម្បីបង្កើត objects។ Engine អាចដំណើរការ scenes ជាដុំៗ (in batches) នៅផ្នែកខាងក្រោយ និងផ្តល់នូវដំណើរការល្អប្រសើរជាង scripts ឆ្ងាយណាស់។

សេចក្តីសន្និដ្ឋាន
-----------------

ជាចុងក្រោយ វិធីសាស្ត្រល្អបំផុតគឺត្រូវពិចារណាចំណុចខាងក្រោម៖

- ប្រសិនបើអ្នកចង់បង្កើតឧបករណ៍មូលដ្ឋានមួយដែលនឹងត្រូវប្រើឡើងវិញនៅក្នុងគម្រោងផ្សេងៗគ្នាជាច្រើន ហើយមនុស្សគ្រប់កម្រិតជំនាញទំនងជានឹងប្រើវា (រួមទាំងអ្នកដែលមិនហៅខ្លួនឯងថាជា "អ្នកសរសេរកម្មវិធី") នោះវាទំនងជាគួរតែជា script ដែលមានឈ្មោះ/រូបតំណាងផ្ទាល់ខ្លួន។

- ប្រសិនបើអ្នកចង់បង្កើតគំនិតដែលជាក់លាក់សម្រាប់ហ្គេមរបស់អ្នក នោះវាគួរតែជា scene ជានិច្ច។ Scene ងាយស្រួលតាមដាន/កែសម្រួលជាង និងផ្តល់សុវត្ថិភាពច្រើនជាង script។

- ប្រសិនបើអ្នកចង់ដាក់ឈ្មោះឱ្យ scene អ្នកនៅតែអាចធ្វើបែបនេះបានដោយប្រកាស script class ហើយផ្តល់ scene ឱ្យវាជាថេរ។ Script ក្លាយជា namespace មួយ៖

  .. tabs::
    .. code-tab:: gdscript GDScript

      # game.gd
      class_name Game # extends RefCounted, so it won't show up in the node creation dialog.
      extends RefCounted

      const MyScene = preload("my_scene.tscn")

      # main.gd
      extends Node
      func _ready():
          add_child(Game.MyScene.instantiate())

    .. code-tab:: csharp

      // Game.cs
      public partial class Game : RefCounted
      {
          public static PackedScene MyScene { get; } =
              GD.Load<PackedScene>("res://Path/To/MyScene.tscn");
      }

      // Main.cs
      public partial class Main : Node
      {
          public override void _Ready()
          {
              AddChild(Game.MyScene.Instantiate());
          }
      }
