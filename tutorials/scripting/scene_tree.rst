.. _doc_scene_tree:

ការប្រើប្រាស់ SceneTree
=======================

សេចក្តីផ្តើម
------------

នៅក្នុងមេរៀនមុនៗ អ្វីៗគ្រប់យ៉ាងវិលជុំវិញគំនិតនៃ node។ Scene គឺជាបណ្តុំនៃ node។ ពួកវាក្លាយជាសកម្មនៅពេលដែលពួកវាចូលទៅក្នុង *scene tree*។

MainLoop
--------

របៀបដែល Godot ដំណើរការនៅខាងក្នុងគឺដូចខាងក្រោម៖ មានថ្នាក់ :ref:`OS <class_OS>` ដែលជា instance តែមួយគត់ដែលដំណើរការនៅពេលចាប់ផ្តើម។ បន្ទាប់មក កម្មវិធីបញ្ជា (drivers), ម៉ាស៊ីនមេ (servers), ភាសាសរសេរស្គ្រីប, ប្រព័ន្ធ scene ជាដើមត្រូវបានផ្ទុក។

នៅពេលការចាប់ផ្តើមត្រូវបានបញ្ចប់ :ref:`OS <class_OS>` ចាំបាច់ត្រូវផ្តល់ឱ្យនូវ :ref:`MainLoop <class_MainLoop>` មួយដើម្បីដំណើរការ។ រហូតមកដល់ចំណុចនេះ អ្វីៗទាំងអស់នេះគឺជាដំណើរការខាងក្នុង (អ្នកអាចពិនិត្យមើលឯកសារ main/main.cpp នៅក្នុងកូដប្រភព ប្រសិនបើអ្នកចាប់អារម្មណ៍ចង់ដឹងពីរបៀបដែលវាដំណើរការនៅខាងក្នុង)។

កម្មវិធីរបស់អ្នកប្រើប្រាស់ ឬហ្គេម ចាប់ផ្តើមនៅក្នុង MainLoop។ ថ្នាក់នេះមានវិធីសាស្ត្រមួយចំនួន សម្រាប់ការចាប់ផ្តើម (initialization), idle (callback ដែលធ្វើសមកាលកម្មជាមួយហ្វ្រេម), fixed (callback ដែលធ្វើសមកាលកម្មជាមួយរូបវិទ្យា) និង input។ ជាថ្មីម្តងទៀត នេះគឺជាកម្រិតទាប (low level) ហើយនៅពេលបង្កើតហ្គេមនៅក្នុង Godot ការសរសេរ MainLoop ផ្ទាល់ខ្លួនរបស់អ្នកកម្រនឹងមានន័យណាស់។

SceneTree
---------

វិធីមួយដើម្បីពន្យល់ពីរបៀបដែល Godot ដំណើរការគឺថា វាជាម៉ាស៊ីនហ្គេមកម្រិតខ្ពស់នៅលើ middleware កម្រិតទាប។

ប្រព័ន្ធ scene គឺជាម៉ាស៊ីនហ្គេម ខណៈដែល :ref:`OS <class_OS>` និង servers គឺជា API កម្រិតទាប។

ប្រព័ន្ធ scene ផ្តល់នូវ main loop ផ្ទាល់ខ្លួនរបស់វាទៅឱ្យ OS គឺ :ref:`SceneTree <class_SceneTree>`។ នេះត្រូវបានបង្កើត instance និងកំណត់ដោយស្វ័យប្រវត្តិនៅពេលដំណើរការ scene ដោយមិនចាំបាច់ធ្វើការងារបន្ថែមអ្វីឡើយ។

វាសំខាន់ណាស់ក្នុងការដឹងថាថ្នាក់នេះមានវត្តមាន ព្រោះវាមានការប្រើប្រាស់សំខាន់ៗមួយចំនួន៖

-  វាផ្ទុក root :ref:`Viewport <class_Viewport>` ដែល scene មួយត្រូវបានបន្ថែមជាកូននៅពេលវាត្រូវបានបើកដំបូង ដើម្បីក្លាយជាផ្នែកមួយនៃ *Scene Tree* (ព័ត៌មានបន្ថែមនៅផ្នែកបន្ទាប់)។
-  វាផ្ទុកព័ត៌មានអំពីក្រុម (groups) និងមានមធ្យោបាយដើម្បីហៅ node ទាំងអស់នៅក្នុងក្រុម ឬទទួលបានបញ្ជីនៃពួកវា។
-  វាផ្ទុកមុខងារស្ថានភាពសកលមួយចំនួន ដូចជាការកំណត់របៀបផ្អាក (pause mode) ឬការបិទដំណើរការកម្មវិធី។

នៅពេលដែល node គឺជាផ្នែកមួយនៃ Scene Tree, singleton :ref:`SceneTree <class_SceneTree>` អាចទទួលបានដោយហៅ :ref:`Node.get_tree() <class_Node_method_get_tree>`។

Root viewport
-------------

root :ref:`Viewport <class_Viewport>` តែងតែស្ថិតនៅផ្នែកខាងលើបំផុតនៃ scene ជានិច្ច។ ពី node មួយ វាអាចទទួលបានតាមវិធីពីរយ៉ាងផ្សេងគ្នា៖

.. tabs::
 .. code-tab:: gdscript GDScript

        get_tree().root # Access via scene main loop.
        get_node("/root") # Access via absolute path.

 .. code-tab:: csharp

        GetTree().Root // Access via scene main loop.
        GetNode("/root"); // Access via absolute path.

node នេះផ្ទុក main viewport។ អ្វីក៏ដោយដែលជាកូនរបស់ :ref:`Viewport <class_Viewport>` ត្រូវបានគូរនៅខាងក្នុងវាតាមលំនាំដើម ដូច្នេះវាសមហេតុផលដែលផ្នែកខាងលើបំផុតនៃ node ទាំងអស់តែងតែជា node ប្រភេទនេះ បើមិនដូច្នេះទេគ្មានអ្វីអាចមើលឃើញឡើយ។

ខណៈពេលដែល viewport ផ្សេងទៀតអាចត្រូវបានបង្កើតនៅក្នុង scene (សម្រាប់បែបផែនបំបែកអេក្រង់ និងអ្វីផ្សេងទៀត) មួយនេះគឺជាមួយគត់ដែលមិនដែលត្រូវបានបង្កើតដោយអ្នកប្រើប្រាស់ទេ។ វាត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិនៅខាងក្នុង SceneTree។

Scene tree
----------

នៅពេលដែល node ត្រូវបានភ្ជាប់ដោយផ្ទាល់ ឬដោយប្រយោលទៅកាន់ root viewport វាក្លាយជាផ្នែកមួយនៃ *scene tree*។

នេះមានន័យថា ដូចបានពន្យល់នៅក្នុងមេរៀនមុនៗ វានឹងទទួលបាន callback ``_enter_tree()`` និង ``_ready()`` (ក៏ដូចជា ``_exit_tree()``)។

.. image:: img/activescene.webp

នៅពេលដែល node ចូលទៅក្នុង *Scene Tree* ពួកវាក្លាយជាសកម្ម។ ពួកវាទទួលបានសិទ្ធិចូលប្រើអ្វីៗគ្រប់យ៉ាងដែលពួកវាត្រូវការដើម្បីដំណើរការ ទទួល input, បង្ហាញរូបភាព 2D និង 3D, ទទួល និងផ្ញើការជូនដំណឹង, ចាក់សំឡេង ជាដើម។ នៅពេលដែលពួកវាត្រូវបានដកចេញពី *scene tree* ពួកវាបាត់បង់សមត្ថភាពទាំងនេះ។

លំដាប់ Tree (Tree order)
------------------------

ប្រតិបត្តិការ node ភាគច្រើននៅក្នុង Godot ដូចជាការគូរ 2D, ការដំណើរការ (processing) ឬការទទួលការជូនដំណឹង ត្រូវបានធ្វើឡើងតាម *tree order* ឬពីលើចុះក្រោមដូចដែលឃើញនៅក្នុង editor (ត្រូវបានគេស្គាល់ផងដែរថាជា pre-order traversal)៖

.. image:: img/toptobottom.webp

ឧទាហរណ៍ node ខាងលើបំផុតនៅក្នុង scene មានអនុគមន៍ ``_process()`` របស់វាត្រូវបានហៅមុនគេ បន្ទាប់មក node ខាងក្រោមវាមានអនុគមន៍ ``_process()`` របស់វាត្រូវបានហៅ បន្ទាប់មក node ខាងក្រោមនោះ និងបន្តបន្ទាប់ទៀត។

ករណីលើកលែងដ៏សំខាន់មួយគឺអនុគមន៍ ``_ready()``៖ parent node នីមួយៗមានអនុគមន៍ ``_ready()`` របស់វាត្រូវបានហៅលុះត្រាតែបន្ទាប់ពី node កូនទាំងអស់របស់វាមានអនុគមន៍ ``_ready()`` របស់ពួកវាត្រូវបានហៅរួចរាល់ ដើម្បីឱ្យ parent ដឹងថាកូនរបស់វារួចរាល់ទាំងស្រុងសម្រាប់ការចូលប្រើ។ នេះត្រូវបានគេស្គាល់ផងដែរថាជា post-order traversal។ នៅក្នុងរូបភាពខាងលើ ``NameLabel`` នឹងត្រូវបានជូនដំណឹងមុនគេ (ប៉ុន្តែលុះត្រាតែបន្ទាប់ពីកូនរបស់វា ប្រសិនបើវាមាន!) បន្ទាប់មក ``Name`` ជាដើម ហើយ ``Panel`` នឹងត្រូវបានជូនដំណឹងចុងក្រោយគេ។

លំដាប់នៃប្រតិបត្តិការក៏អាចត្រូវបានបំពាន (override) ដោយប្រើលក្ខណៈសម្បត្តិ node ``process_priority`` ផងដែរ។ Node ដែលមានលេខតូចជាងត្រូវបានហៅមុនគេ។ ឧទាហរណ៍ node ដែលមានអាទិភាព "0, 1, 2, 3" នឹងត្រូវបានហៅតាមលំដាប់នោះពីឆ្វេងទៅស្តាំ។

"ការក្លាយជាសកម្ម" ដោយការចូលទៅក្នុង *Scene Tree*
------------------------------------------------

#. scene មួយត្រូវបានផ្ទុកពីថាស ឬបង្កើតដោយការសរសេរស្គ្រីប។
#. root node នៃ scene នោះ (មាន root តែមួយគត់ ចាំបានទេ?) ត្រូវបានបន្ថែមជាកូននៃ "root" Viewport (ពី SceneTree) ឬទៅកាន់កូនចៅណាមួយរបស់វា។
#. គ្រប់ node នៃ scene ដែលទើបបន្ថែមថ្មីនឹងទទួលបានការជូនដំណឹង "enter_tree" (callback ``_enter_tree()`` នៅក្នុង GDScript) តាមលំដាប់ពីលើចុះក្រោម (pre-order traversal)។
#. គ្រប់ node នឹងទទួលបានការជូនដំណឹង "ready" (callback ``_ready()`` នៅក្នុង GDScript) ដើម្បីភាពងាយស្រួល នៅពេលដែលកូនទាំងអស់របស់វាបានទទួលការជូនដំណឹង "ready" (post-order traversal)។
#. នៅពេលដែល scene (ឬផ្នែកមួយរបស់វា) ត្រូវបានដកចេញ ពួកវាទទួលបានការជូនដំណឹង "exit scene" (callback ``_exit_tree()`` នៅក្នុង GDScript) តាមលំដាប់ពីក្រោមឡើងលើ (បញ្ច្រាសទាំងស្រុងនៃលំដាប់ពីលើចុះក្រោម)។

.. _doc_scene_tree_changing_current_scene:

ការផ្លាស់ប្តូរ scene បច្ចុប្បន្ន
--------------------------------

បន្ទាប់ពី scene មួយត្រូវបានផ្ទុក អ្នកប្រហែលជាចង់ផ្លាស់ប្តូរ scene នេះទៅ scene មួយផ្សេងទៀត។ វិធីមួយដើម្បីធ្វើដូចនេះគឺប្រើអនុគមន៍ :ref:`SceneTree.change_scene_to_file() <class_SceneTree_method_change_scene_to_file>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _my_level_was_completed():
        get_tree().change_scene_to_file("res://levels/level2.tscn")

 .. code-tab:: csharp

    public void _MyLevelWasCompleted()
    {
        GetTree().ChangeSceneToFile("res://levels/level2.tscn");
    }

ជំនួសឱ្យការប្រើផ្លូវឯកសារ អ្នកក៏អាចប្រើធនធាន :ref:`PackedScene <class_PackedScene>` ដែលផលិតរួចជាស្រេច ដោយប្រើអនុគមន៍សមមូល :ref:`SceneTree.change_scene_to_packed(PackedScene scene) <class_SceneTree_method_change_scene_to_packed>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var next_scene = preload("res://levels/level2.tscn")

    func _my_level_was_completed():
        get_tree().change_scene_to_packed(next_scene)

 .. code-tab:: csharp

    public void _MyLevelWasCompleted()
    {
        var nextScene = (PackedScene)ResourceLoader.Load("res://levels/level2.tscn");
        GetTree().ChangeSceneToPacked(nextScene);
    }

ទាំងនេះគឺជាវិធីរហ័ស និងមានប្រយោជន៍ដើម្បីប្តូរ scene ប៉ុន្តែមានគុណវិបត្តិត្រង់ថា ហ្គេមនឹងគាំងមួយភ្លែតរហូតដល់ scene ថ្មីត្រូវបានផ្ទុក និងដំណើរការ។ នៅចំណុចណាមួយក្នុងការអភិវឌ្ឍន៍ហ្គេមរបស់អ្នក វាប្រហែលជាប្រសើរជាងក្នុងការបង្កើតអេក្រង់ផ្ទុក (loading screens) ត្រឹមត្រូវជាមួយរបារវឌ្ឍនភាព សញ្ញាបង្ហាញមានចលនា ឬការផ្ទុកតាម thread (background loading)។ នេះត្រូវតែធ្វើដោយដៃដោយប្រើ :ref:`doc_singletons_autoload` និង :ref:`doc_background_loading`។
