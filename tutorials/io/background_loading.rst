.. _doc_background_loading:

ការផ្ទុកនៅផ្ទៃខាងក្រោយ
======================

ជាទូទៅ ហ្គេមត្រូវការផ្ទុកធនធាន (resources) ដោយមិនធ្វើឲ្យរាំងស្ទះ (asynchronously)។
នៅពេលប្តូរឈុតឆាកមេ (main scene) នៃហ្គេមរបស់អ្នក (ឧទាហរណ៍ ការផ្លាស់ទៅកម្រិតថ្មី)
អ្នកប្រហែលជាចង់បង្ហាញអេក្រង់ផ្ទុកដែលមានសញ្ញាបង្ហាញពីវឌ្ឍនភាព ឬអ្នកប្រហែលជាចង់ផ្ទុកធនធានបន្ថែមក្នុងអំឡុងពេលលេងហ្គេម។

វិធីសាស្ត្រផ្ទុកស្តង់ដារ
(:ref:`ResourceLoader.load <class_ResourceLoader_method_load>` ឬវិធីសាស្ត្រសាមញ្ញជាងរបស់ GDScript គឺ
:ref:`load <class_@GDScript_method_load>`) នឹងបង្អាក់ thread របស់អ្នក
ដែលធ្វើឲ្យហ្គេមរបស់អ្នកមើលទៅហាក់ដូចជាមិនឆ្លើយតប ខណៈពេលដែលធនធានកំពុងត្រូវបានផ្ទុក។

វិធីមួយដើម្បីដោះស្រាយបញ្ហានេះ គឺការប្រើប្រាស់ ``ResourceLoader`` ដើម្បីផ្ទុកធនធានដោយមិនរាំងស្ទះ
នៅក្នុង thread ខាងក្រោយ (background threads)។

ការប្រើប្រាស់ ResourceLoader
----------------------------

ជាទូទៅ អ្នកដាក់សំណើក្នុងជួររង់ចាំដើម្បីផ្ទុកធនធានសម្រាប់ផ្លូវ (path) មួយដោយប្រើ
:ref:`ResourceLoader.load_threaded_request <class_ResourceLoader_method_load_threaded_request>`
ដែលបន្ទាប់មកវានឹងត្រូវបានផ្ទុកនៅក្នុង thread ខាងក្រោយ។

អ្នកអាចពិនិត្យមើលស្ថានភាពជាមួយ
:ref:`ResourceLoader.load_threaded_get_status <class_ResourceLoader_method_load_threaded_get_status>`។
វឌ្ឍនភាពអាចទទួលបានដោយការបញ្ជូនអថេរ array តាមរយៈ progress ដែលវានឹងត្រឡប់មកវិញនូវ
array ដែលមានធាតុមួយផ្ទុកភាគរយ។

ជាចុងក្រោយ អ្នកទាញយកធនធានដែលបានផ្ទុករួចដោយហៅ
:ref:`ResourceLoader.load_threaded_get <class_ResourceLoader_method_load_threaded_get>`។

នៅពេលអ្នកហៅ ``load_threaded_get()`` ធនធាននោះអាចនឹងផ្ទុករួចរាល់នៅផ្ទៃខាងក្រោយ
ហើយត្រូវបានត្រឡប់មកវិញភ្លាមៗ ឬក៏ការផ្ទុកនឹងបង្អាក់នៅត្រង់ចំណុចនេះដូចជា ``load()`` ដែរ។
ប្រសិនបើអ្នកចង់ធានាថាវាមិនបង្អាក់ទេ អ្នកត្រូវប្រាកដថាមានពេលវេលាគ្រប់គ្រាន់រវាងការស្នើសុំផ្ទុក
និងការទាញយកធនធាន ឬអ្នកត្រូវពិនិត្យមើលស្ថានភាពដោយផ្ទាល់។

ឧទាហរណ៍
-------

ឧទាហរណ៍នេះបង្ហាញពីរបៀបផ្ទុកឈុតឆាក (scene) នៅផ្ទៃខាងក្រោយ។
យើងនឹងមានប៊ូតុងមួយដែលបង្កើតសត្រូវនៅពេលចុច។
សត្រូវនោះគឺ ``Enemy.tscn`` ដែលយើងនឹងផ្ទុកនៅក្នុង ``_ready`` ហើយបង្កើតវា (instantiate) នៅពេលចុច។
ផ្លូវ (path) នឹងជា ``"Enemy.tscn"`` ដែលមានទីតាំងនៅ ``res://Enemy.tscn``។

ដំបូង យើងនឹងចាប់ផ្តើមសំណើដើម្បីផ្ទុកធនធាន និងភ្ជាប់ប៊ូតុង៖

.. tabs::
 .. code-tab:: gdscript

    const ENEMY_SCENE_PATH : String = "Enemy.tscn"

    func _ready():
        ResourceLoader.load_threaded_request(ENEMY_SCENE_PATH)
        self.pressed.connect(_on_button_pressed)

 .. code-tab:: csharp

    using Godot;

    public partial class MyButton : Button
    {
        private const string EnemyScenePath = "Enemy.tscn";

        public override void _Ready()
        {
            ResourceLoader.LoadThreadedRequest(EnemyScenePath);
            Pressed += OnButtonPressed;
        }
    }

ឥឡូវនេះ ``_on_button_pressed`` នឹងត្រូវបានហៅនៅពេលប៊ូតុងត្រូវបានចុច។
វិធីសាស្ត្រនេះនឹងត្រូវបានប្រើដើម្បីបង្កើតសត្រូវ។

.. tabs::
 .. code-tab:: gdscript

    func _on_button_pressed(): # Button was pressed.
        # Obtain the resource now that we need it.
        var enemy_scene = ResourceLoader.load_threaded_get(ENEMY_SCENE_PATH)
        # Instantiate the enemy scene and add it to the current scene.
        var enemy = enemy_scene.instantiate()
        add_child(enemy)

 .. code-tab:: csharp

    private void OnButtonPressed() // Button was pressed.
    {
        // Obtain the resource now that we need it.
        var enemyScene = (PackedScene)ResourceLoader.LoadThreadedGet(EnemyScenePath);
        // Instantiate the enemy scene and add it to the current scene.
        var enemy = enemyScene.Instantiate();
        AddChild(enemy);
    }
