.. _doc_resources:

ធនធាន (Resources)
==================

Node និង Resource
-----------------

រហូតមកដល់មេរៀននេះ យើងបានផ្តោតលើថ្នាក់ :ref:`Node <class_Node>` នៅក្នុង Godot ព្រោះវាជាថ្នាក់ដែលអ្នកប្រើដើម្បីសរសេរកូដឥរិយាបថ ហើយមុខងារភាគច្រើនរបស់ម៉ាស៊ីនហ្គេមពឹងផ្អែកលើវា។ មានប្រភេទទិន្នន័យមួយទៀតដែលសំខាន់ដូចគ្នាគឺ៖ :ref:`Resource <class_Resource>`។

*Nodes* ផ្តល់ឱ្យអ្នកនូវមុខងារ៖ ពួកវាគូរ sprites, ម៉ូដែល 3D, ក្លែងធ្វើរូបវិទ្យា, រៀបចំ user interfaces ជាដើម។ **Resources** គឺជា **ធុងផ្ទុកទិន្នន័យ (data containers)**។ ពួកវាមិនធ្វើអ្វីដោយខ្លួនឯងទេ៖ ផ្ទុយទៅវិញ node ប្រើប្រាស់ទិន្នន័យដែលមាននៅក្នុង resources។

អ្វីគ្រប់យ៉ាងដែល Godot រក្សាទុក ឬផ្ទុកពីថាសគឺជា resource។ មិនថាវាជា scene (ឯកសារ ``.tscn`` ឬ ``.scn``), រូបភាព, ស្គ្រីប... ខាងក្រោមនេះគឺជាឧទាហរណ៍ :ref:`Resource <class_Resource>` មួយចំនួន៖

- :ref:`Texture <class_Texture>`
- :ref:`Script <class_Script>`
- :ref:`Mesh <class_Mesh>`
- :ref:`Animation <class_Animation>`
- :ref:`AudioStream <class_AudioStream>`
- :ref:`Font <class_Font>`
- :ref:`Translation <class_Translation>`

នៅពេលម៉ាស៊ីនហ្គេមផ្ទុក resource មួយពីថាស **វាផ្ទុកវាតែម្តងគត់**។ ប្រសិនបើច្បាប់ចម្លងនៃ resource នោះមាននៅក្នុងអង្គចងចាំរួចហើយ ការព្យាយាមផ្ទុក resource នោះម្តងទៀតនឹងត្រឡប់មកវិញនូវច្បាប់ចម្លងដដែលរាល់ពេល។ ដោយសារ resources ផ្ទុកតែទិន្នន័យ មិនចាំបាច់ចម្លងពួកវាឡើយ។

រាល់វត្ថុទាំងអស់ មិនថាជា Node ឬ Resource ទេ សុទ្ធតែអាច export លក្ខណៈសម្បត្តិ (properties) បាន។ មានប្រភេទ Properties ជាច្រើន ដូចជា String, integer, Vector2 ជាដើម ហើយប្រភេទណាមួយក្នុងចំណោមនេះអាចក្លាយជា resource។ នេះមានន័យថាទាំង node និង resource អាចផ្ទុក resources ជាលក្ខណៈសម្បត្តិបាន៖

.. image:: img/nodes_resources.webp

ខាងក្រៅ (External) ទល់នឹង ភ្ជាប់មកជាមួយ (Built-in)
-----------------------------------------------------

មានវិធីពីរយ៉ាងដើម្បីរក្សាទុក resources។ ពួកវាអាចជា៖

1. **External** ចំពោះ scene មួយ ដោយរក្សាទុកនៅលើថាសជាឯកសារដាច់ដោយឡែក។
2. **Built-in** ដោយរក្សាទុកនៅខាងក្នុងឯកសារ ``.tscn`` ឬ ``.scn`` ដែលពួកវាត្រូវបានភ្ជាប់ទៅ។

ដើម្បីឱ្យកាន់តែច្បាស់ នេះគឺជា :ref:`Texture2D <class_Texture2D>` នៅក្នុង node :ref:`Sprite2D <class_Sprite2D>` មួយ៖

.. image:: img/spriteprop.webp

ការចុចលើ resource preview អនុញ្ញាតឱ្យយើងមើលលក្ខណៈសម្បត្តិរបស់ resource។

.. image:: img/resourcerobi.webp

លក្ខណៈសម្បត្តិ path ប្រាប់យើងថាតើ resource មកពីណា។ ក្នុងករណីនេះ វាមកពីរូបភាព PNG ឈ្មោះ ``robi.png``។ នៅពេលដែល resource មកពីឯកសារបែបនេះ វាគឺជា external resource។ ប្រសិនបើអ្នកលុប path ឬ path នេះទទេ វាក្លាយជា built-in resource។

ការប្តូររវាង built-in និង external resources កើតឡើងនៅពេលអ្នករក្សាទុក scene។ ក្នុងឧទាហរណ៍ខាងលើ ប្រសិនបើអ្នកលុប path ``"res://robi.png"`` ហើយរក្សាទុក Godot នឹងរក្សាទុករូបភាពនៅខាងក្នុងឯកសារ scene ``.tscn``។

.. note::

    ទោះបីជាអ្នករក្សាទុក built-in resource ក៏ដោយ នៅពេលអ្នកបង្កើត instance នៃ scene ច្រើនដង ម៉ាស៊ីនហ្គេមនឹងផ្ទុកច្បាប់ចម្លងតែមួយគត់របស់វាប៉ុណ្ណោះ។

ការផ្ទុក resources ពីក្នុងកូដ
-----------------------------

មានវិធីពីរយ៉ាងដើម្បីផ្ទុក resources ពីក្នុងកូដ។ ទីមួយ អ្នកអាចប្រើអនុគមន៍ ``load()`` គ្រប់ពេលវេលា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        # Godot loads the Resource when it reads this very line.
        var imported_resource = load("res://robi.png")
        $sprite.texture = imported_resource

 .. code-tab:: csharp

    public override void _Ready()
    {
        // Godot loads the Resource when it executes this line.
        var texture = GD.Load<Texture>("res://Robi.png");
        var sprite = GetNode<Sprite2D>("sprite");
        sprite.Texture = texture;
    }

អ្នកក៏អាច ``preload`` resources បានផងដែរ។ ខុសពី ``load`` អនុគមន៍នេះនឹងអានឯកសារពីថាស និងផ្ទុកវានៅពេល compile (compile-time)។ ជាលទ្ធផល អ្នកមិនអាចហៅ ``preload`` ជាមួយ path ដែលជាអថេរបានទេ៖ អ្នកត្រូវប្រើ constant string។

.. warning::

    resources ដែលបាន preload នឹងត្រូវបានរំដោះតែនៅពេលបិទកម្មវិធីប៉ុណ្ណោះ។ ទោះជាយ៉ាងណា អ្នកប្រើប្រាស់មិនគួរពឹងផ្អែកលើឥរិយាបថនេះទេ ព្រោះវាអាចផ្លាស់ប្តូរនាពេលអនាគតដ៏ខ្លី។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        # Godot loads the resource at compile-time
        var imported_resource = preload("res://robi.png")
        get_node("sprite").texture = imported_resource

 .. code-tab:: csharp

    // 'preload()' is unavailable in C Sharp.

ការផ្ទុក scenes
---------------

Scenes ក៏ជា resources ដែរ ប៉ុន្តែមានចំណុចពិសេសមួយ។ Scenes ដែលរក្សាទុកទៅថាសគឺជា resources ប្រភេទ :ref:`PackedScene <class_PackedScene>`។ scene ត្រូវបានខ្ចប់នៅខាងក្នុង :ref:`Resource <class_Resource>` មួយ។

ដើម្បីទទួលបាន instance នៃ scene អ្នកត្រូវប្រើវិធីសាស្ត្រ :ref:`PackedScene.instantiate() <class_PackedScene_method_instantiate>`។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_shoot():
            var bullet = preload("res://bullet.tscn").instantiate()
            add_child(bullet)


 .. code-tab:: csharp

    private PackedScene _bulletScene = GD.Load<PackedScene>("res://Bullet.tscn");

    private void OnShoot()
    {
        Node bullet = _bulletScene.Instantiate();
        AddChild(bullet);
    }

វិធីសាស្ត្រនេះបង្កើត node នៅក្នុងឋានានុក្រមនៃ scene, កំណត់រចនាសម្ព័ន្ធពួកវា និងត្រឡប់មកវិញនូវ root node នៃ scene។ បន្ទាប់មក អ្នកអាចបន្ថែមវាជាកូននៃ node ផ្សេងទៀត។

វិធីសាស្ត្រនេះមានគុណសម្បត្តិជាច្រើន។ ដោយសារអនុគមន៍ :ref:`PackedScene.instantiate() <class_PackedScene_method_instantiate>` ដំណើរការលឿន អ្នកអាចបង្កើតសត្រូវ គ្រាប់កាំភ្លើង បែបផែនថ្មីៗ ជាដើម ដោយមិនចាំបាច់ផ្ទុកពួកវាឡើងវិញពីថាសរាល់ពេលឡើយ។ សូមចងចាំថា ដូចសព្វមួយដង រូបភាព, meshes ជាដើម ត្រូវបានចែករំលែករវាង scene instances ទាំងអស់។

ការរំដោះ resources
------------------

នៅពេល :ref:`Resource <class_Resource>` លែងត្រូវបានប្រើប្រាស់ វានឹងរំដោះខ្លួនវាដោយស្វ័យប្រវត្តិ។ ដោយសារក្នុងករណីភាគច្រើន Resources ត្រូវបានផ្ទុកនៅក្នុង Nodes នៅពេលអ្នករំដោះ node មួយ ម៉ាស៊ីនហ្គេមក៏រំដោះ resources ទាំងអស់ដែលវាជាម្ចាស់ផងដែរ ប្រសិនបើគ្មាន node ផ្សេងទៀតប្រើប្រាស់ពួកវា។

ការបង្កើត resources ផ្ទាល់ខ្លួនរបស់អ្នក
----------------------------------------

ដូច Object ណាមួយនៅក្នុង Godot ដែរ អ្នកប្រើប្រាស់ក៏អាចសរសេរស្គ្រីបសម្រាប់ Resources បានដែរ។ ស្គ្រីប Resource ទទួលមរតកសមត្ថភាពក្នុងការបម្លែងដោយសេរីរវាងលក្ខណៈសម្បត្តិវត្ថុ និងទិន្នន័យអត្ថបទ ឬទិន្នន័យគោលពីរដែលបាន serialize (\*.tres, \*.res)។ ពួកវាក៏ទទួលមរតកការគ្រប់គ្រងអង្គចងចាំแบบ reference-counting ពីប្រភេទ RefCounted ផងដែរ។

នេះភ្ជាប់មកជាមួយគុណសម្បត្តិច្បាស់លាស់ជាច្រើនលើរចនាសម្ព័ន្ធទិន្នន័យជម្រើសផ្សេងទៀត ដូចជា JSON, CSV ឬឯកសារ TXT ផ្ទាល់ខ្លួន។ អ្នកប្រើប្រាស់អាចនាំចូលទ្រព្យសកម្មទាំងនេះបានតែជា :ref:`Dictionary <class_Dictionary>` (JSON) ឬជា :ref:`FileAccess <class_FileAccess>` ដើម្បីញែកប៉ុណ្ណោះ។ អ្វីដែលធ្វើឱ្យ Resources លេចធ្លោគឺការទទួលមរតកលក្ខណៈពិសេសរបស់ :ref:`Object <class_Object>`, :ref:`RefCounted <class_RefCounted>` និង :ref:`Resource <class_Resource>`៖

- ពួកវាអាចកំណត់ថេរ (constants) ដូច្នេះមិនចាំបាច់មានថេរពីវាលទិន្នន័យ ឬវត្ថុផ្សេងទៀតទេ។

- ពួកវាអាចកំណត់វិធីសាស្ត្រ រួមទាំងវិធីសាស្ត្រ setter/getter សម្រាប់លក្ខណៈសម្បត្តិ។ នេះអនុញ្ញាតឱ្យមាន abstraction និង encapsulation នៃទិន្នន័យមូលដ្ឋាន។ ប្រសិនបើរចនាសម្ព័ន្ធរបស់ស្គ្រីប Resource ចាំបាច់ត្រូវផ្លាស់ប្តូរ ហ្គេមដែលប្រើ Resource នោះមិនចាំបាច់ផ្លាស់ប្តូរតាមដែរទេ។

- ពួកវាអាចកំណត់ signals ដូច្នេះ Resources អាចកេះការឆ្លើយតបទៅនឹងការផ្លាស់ប្តូរនៅក្នុងទិន្នន័យដែលពួកវាគ្រប់គ្រង។

- ពួកវាមានលក្ខណៈសម្បត្តិដែលបានកំណត់ ដូច្នេះអ្នកប្រើប្រាស់ដឹង 100% ថាទិន្នន័យរបស់ពួកវានឹងមាន។

- ការ serialize និង deserialize ដោយស្វ័យប្រវត្តិរបស់ Resource គឺជាមុខងារភ្ជាប់មកជាមួយរបស់ Godot Engine។ អ្នកប្រើប្រាស់មិនចាំបាច់អនុវត្តតក្កវិជ្ជាផ្ទាល់ខ្លួនដើម្បីនាំចូល/នាំចេញទិន្នន័យនៃឯកសារ resource ទេ។

- Resources ក៏អាច serialize sub-Resources ដោយ recursive ផងដែរ ដែលមានន័យថាអ្នកប្រើប្រាស់អាចរចនារចនាសម្ព័ន្ធទិន្នន័យដែលទំនើបជាងនេះទៀត។

- អ្នកប្រើប្រាស់អាចរក្សាទុក Resources ជាឯកសារអត្ថបទដែលងាយស្រួលសម្រាប់ version-control (\*.tres)។ នៅពេលនាំចេញហ្គេម Godot ធ្វើការ serialize ឯកសារ resource ជាឯកសារគោលពីរ (\*.res) ដើម្បីបង្កើនល្បឿន និងការបង្ហាប់។

- Inspector របស់ Godot Engine បង្ហាញ និងកែសម្រួលឯកសារ Resource ដោយស្វ័យប្រវត្តិ។ ដូច្នេះ អ្នកប្រើប្រាស់ជារឿយៗមិនចាំបាច់អនុវត្តតក្កវិជ្ជាផ្ទាល់ខ្លួនដើម្បីមើលឃើញ ឬកែសម្រួលទិន្នន័យរបស់ពួកវាទេ។ ដើម្បីធ្វើដូច្នេះ សូមចុចទ្វេដងលើឯកសារ resource នៅក្នុង FileSystem dock ឬចុចរូបតំណាងថតឯកសារនៅក្នុង Inspector ហើយបើកឯកសារនៅក្នុងប្រអប់សន្ទនា។

- ពួកវាអាចពង្រីកប្រភេទ resource **ផ្សេងទៀត** ក្រៅពី Resource មូលដ្ឋានតែមួយមុខ។

Godot ធ្វើឱ្យការបង្កើត Resources ផ្ទាល់ខ្លួននៅក្នុង Inspector មានភាពងាយស្រួល។

1. បង្កើតវត្ថុ Resource ថ្មីមួយនៅក្នុង Inspector។ នេះក៏អាចជាប្រភេទដែលទាញចេញពី Resource ផងដែរ ដរាបណាស្គ្រីបរបស់អ្នកពង្រីកប្រភេទនោះ។
2. កំណត់លក្ខណៈសម្បត្តិ ``script`` នៅក្នុង Inspector ឱ្យទៅជាស្គ្រីបរបស់អ្នក។

ឥឡូវនេះ Inspector នឹងបង្ហាញលក្ខណៈសម្បត្តិផ្ទាល់ខ្លួននៃស្គ្រីប Resource របស់អ្នក។ ប្រសិនបើនរណាម្នាក់កែសម្រួលតម្លៃទាំងនោះហើយរក្សាទុក resource, Inspector ក៏នឹង serialize លក្ខណៈសម្បត្តិផ្ទាល់ខ្លួនផងដែរ! ដើម្បីរក្សាទុក resource ពី Inspector សូមចុចរូបតំណាងរក្សាទុកនៅផ្នែកខាងលើនៃ Inspector ហើយជ្រើសរើស "Save" ឬ "Save As..."។

ប្រសិនបើភាសារបស់ស្គ្រីបគាំទ្រ :ref:`script classes <doc_gdscript_basics_class_name>` នោះវាធ្វើឱ្យដំណើរការកាន់តែងាយស្រួល។ ការកំណត់ឈ្មោះសម្រាប់ស្គ្រីបរបស់អ្នកតែមួយមុខនឹងបន្ថែមវាទៅក្នុងប្រអប់បង្កើតរបស់ Inspector។ នេះនឹងបន្ថែមស្គ្រីបរបស់អ្នកដោយស្វ័យប្រវត្តិទៅវត្ថុ Resource ដែលអ្នកបង្កើត។

ចូរយើងមើលឧទាហរណ៍ខ្លះៗ។
បង្កើត :ref:`Resource <class_Resource>` មួយ ហើយដាក់ឈ្មោះវាថា ``bot_stats``។
វាគួរតែបង្ហាញនៅក្នុងផ្ទាំងឯកសាររបស់អ្នកជាមួយឈ្មោះពេញ ``bot_stats.tres``។
ដោយគ្មានស្គ្រីប វាគ្មានប្រយោជន៍ទេ ដូច្នេះសូមបន្ថែមទិន្នន័យ និងតក្កវិជ្ជាខ្លះៗ!
ភ្ជាប់ស្គ្រីបទៅវាឈ្មោះ ``bot_stats.gd`` (ឬគ្រាន់តែបង្កើតស្គ្រីបថ្មី ហើយអូសវាទៅកាន់ resource នោះ)។

.. note::
    ដើម្បីធ្វើឱ្យថ្នាក់ resource ថ្មីបង្ហាញនៅក្នុង Create Resource GUI អ្នកត្រូវផ្តល់ឈ្មោះថ្នាក់សម្រាប់ GDScript ឬប្រើគុណលក្ខណៈ [GlobalClass] នៅក្នុង C#។

.. tabs::
  .. code-tab:: gdscript GDScript

    class_name BotStats
    extends Resource

    @export var health: int
    @export var sub_resource: Resource
    @export var strings: PackedStringArray

    # Make sure that every parameter has a default value.
    # Otherwise, there will be problems with creating and editing
    # your resource via the inspector.
    func _init(p_health = 0, p_sub_resource = null, p_strings = []):
        health = p_health
        sub_resource = p_sub_resource
        strings = p_strings

  .. code-tab:: csharp

        // BotStats.cs
        using Godot;

        namespace ExampleProject
        {
            [GlobalClass]
            public partial class BotStats : Resource
            {
                [Export]
                public int Health { get; set; }

                [Export]
                public Resource SubResource { get; set; }

                [Export]
                public string[] Strings { get; set; }

                // Make sure you provide a parameterless constructor.
                // In C#, a parameterless constructor is different from a
                // constructor with all default values.
                // Without a parameterless constructor, Godot will have problems
                // creating and editing your resource via the inspector.
                public BotStats() : this(0, null, null) {}

                public BotStats(int health, Resource subResource, string[] strings)
                {
                    Health = health;
                    SubResource = subResource;
                    Strings = strings ?? System.Array.Empty<string>();
                }
            }
        }

ឥឡូវនេះ បង្កើត :ref:`CharacterBody3D <class_CharacterBody3D>` មួយ ដាក់ឈ្មោះវាថា ``Bot`` ហើយបន្ថែមស្គ្រីបខាងក្រោមទៅវា៖

.. tabs::
  .. code-tab:: gdscript GDScript

    extends CharacterBody3D

    @export var stats: Resource

    func _ready():
        # Uses an implicit, duck-typed interface for any 'health'-compatible resources.
        if stats:
            stats.health = 10
            print(stats.health)
            # Prints "10"

  .. code-tab:: csharp

        // Bot.cs
        using Godot;

        namespace ExampleProject
        {
            public partial class Bot : CharacterBody3D
            {
                [Export]
                public Resource Stats;

                public override void _Ready()
                {
                    if (Stats is BotStats botStats)
                    {
                        GD.Print(botStats.Health); // Prints '10'.
                    }
                }
            }
        }

ឥឡូវនេះ ជ្រើសរើស node :ref:`CharacterBody3D <class_CharacterBody3D>` ដែលយើងបានដាក់ឈ្មោះថា ``bot`` ហើយអូសទម្លាក់ (drag&drop) ធនធាន ``bot_stats.tres`` ទៅលើ Inspector។ វាគួរតែបោះពុម្ពលេខ 10! ច្បាស់ណាស់ ការរៀបចំនេះអាចត្រូវបានប្រើសម្រាប់មុខងារកម្រិតខ្ពស់ជាងនេះទៅទៀត ប៉ុន្តែដរាបណាអ្នកយល់ច្បាស់ពី *របៀប* ដែលវាដំណើរការ អ្នកគួរតែអាចយល់អ្វីៗផ្សេងទៀតដែលទាក់ទងនឹង Resources បាន។

.. note::

    ស្គ្រីប Resource គឺស្រដៀងនឹង ScriptableObjects របស់ Unity។ Inspector ផ្តល់នូវការគាំទ្រភ្ជាប់មកជាមួយសម្រាប់ custom resources។ ទោះជាយ៉ាងណា ប្រសិនបើចង់បាន អ្នកប្រើប្រាស់ថែមទាំងអាចរចនា tool scripts ផ្អែកលើ Control ផ្ទាល់ខ្លួនរបស់ពួកគេ ហើយផ្សំវាជាមួយ :ref:`EditorPlugin <class_EditorPlugin>` ដើម្បីបង្កើតការបង្ហាញ និងកម្មវិធីកែសម្រួលផ្ទាល់ខ្លួនសម្រាប់ទិន្នន័យរបស់ពួកគេ។

    DataTables និង CurveTables របស់ Unreal Engine ក៏ងាយស្រួលក្នុងការបង្កើតឡើងវិញជាមួយស្គ្រីប Resource ផងដែរ។ DataTables គឺជា String ដែលភ្ជាប់ទៅ struct ផ្ទាល់ខ្លួន ស្រដៀងនឹង Dictionary ដែលភ្ជាប់ String ទៅស្គ្រីប Resource ផ្ទាល់ខ្លួនបន្ទាប់បន្សំ។

    .. tabs::
      .. code-tab:: gdscript GDScript

        # bot_stats_table.gd
        extends Resource

        const BotStats = preload("bot_stats.gd")

        var data = {
            "GodotBot": BotStats.new(10), # Creates instance with 10 health.
            "DifferentBot": BotStats.new(20) # A different one with 20 health.
        }

        func _init():
            print(data)
      .. code-tab:: csharp

        using Godot;

        [GlobalClass]
        public partial class BotStatsTable : Resource
        {
            private Godot.Collections.Dictionary<string, BotStats> _stats = new Godot.Collections.Dictionary<string, BotStats>();

            public BotStatsTable()
            {
                _stats["GodotBot"] = new BotStats(10); // Creates instance with 10 health.
                _stats["DifferentBot"] = new BotStats(20); // A different one with 20 health.
                GD.Print(_stats);
            }
        }

    ជំនួសឱ្យការសរសេរតម្លៃ Dictionary ផ្ទាល់ អ្នកក៏អាចជ្រើសរើសវិធីមួយក្នុងចំណោមវិធីទាំងនេះផងដែរ៖

    1. នាំចូលតារាងតម្លៃពីសៀវភៅបញ្ជី (spreadsheet) និងបង្កើតគូ key-value ទាំងនេះ។

    2. រចនាការបង្ហាញនៅក្នុង editor និងបង្កើត plugin ដែលបន្ថែមវាទៅ Inspector នៅពេលអ្នកបើកប្រភេទ Resources ទាំងនេះ។

    CurveTables គឺដូចគ្នាដែរ លើកលែងតែវាភ្ជាប់ទៅ Array នៃតម្លៃ float ឬវត្ថុធនធាន :ref:`Curve <class_Curve>`/:ref:`Curve2D <class_Curve2D>`។

.. warning::

    សូមប្រយ័ត្នថា ឯកសារ resource (\*.tres/\*.res) នឹងរក្សាទុកផ្លូវនៃស្គ្រីបដែលពួកវាប្រើនៅក្នុងឯកសារ។ នៅពេលផ្ទុក ពួកវានឹងទាញយក និងផ្ទុកស្គ្រីបនេះជាផ្នែកបន្ថែមនៃប្រភេទរបស់ពួកវា។ នេះមានន័យថា ការព្យាយាមកំណត់ inner class នៃស្គ្រីប (ពោលគឺការប្រើពាក្យគន្លឹះ ``class`` នៅក្នុង GDScript) នឹងមិនដំណើរការទេ។ Godot នឹងមិន serialize លក្ខណៈសម្បត្តិផ្ទាល់ខ្លួននៅលើ script inner class បានត្រឹមត្រូវឡើយ។

    ក្នុងឧទាហរណ៍ខាងក្រោម Godot នឹងផ្ទុកស្គ្រីប ``Node``, ឃើញថាវាមិនពង្រីក ``Resource`` ទេ ហើយបន្ទាប់មកកំណត់ថាស្គ្រីបបានបរាជ័យក្នុងការផ្ទុកសម្រាប់វត្ថុ Resource ដោយសារប្រភេទមិនត្រូវគ្នា។

    .. tabs::
      .. code-tab:: gdscript GDScript

        extends Node

        class MyResource:
            extends Resource
            @export var value = 5

        func _ready():
            var my_res = MyResource.new()

            # This will NOT serialize the 'value' property.
            ResourceSaver.save(my_res, "res://my_res.tres")
      .. code-tab:: csharp

        using Godot;

        public partial class MyNode : Node
        {
            [GlobalClass]
            public partial class MyResource : Resource
            {
                [Export]
                public int Value { get; set; } = 5;
            }

            public override void _Ready()
            {
                var res = new MyResource();

                // This will NOT serialize the 'Value' property.
                ResourceSaver.Save(res, "res://MyRes.tres");
            }
        }
