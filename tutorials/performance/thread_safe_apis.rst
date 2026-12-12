.. _doc_thread_safe_apis:

API ដែលមានសុវត្ថិភាពសម្រាប់ Thread (Thread-safe APIs)
=====================================================

Threads
-------

Threads ត្រូវបានប្រើដើម្បីធ្វើឱ្យមានតុល្យភាពនៃថាមពលដំណើរការឆ្លងកាត់ CPU និង core នានា។
Godot គាំទ្រ multithreading ប៉ុន្តែមិនមែននៅក្នុងម៉ាស៊ីនទាំងមូលនោះទេ។

ខាងក្រោមនេះគឺជាបញ្ជីនៃវិធីដែល multithreading អាចត្រូវបានប្រើនៅក្នុងផ្នែកផ្សេងៗនៃ Godot។

វិសាលភាពសកល (Global scope)
--------------------------

Singleton ភាគច្រើននៃ :ref:`Global Scope<class_@GlobalScope>` មានសុវត្ថិភាពសម្រាប់ thread តាមលំនាំដើម។
ការចូលប្រើ server ពី threads ត្រូវបានគាំទ្រ។ ទោះជាយ៉ាងណាក៏ដោយ សម្រាប់
:ref:`rendering <doc_thread_safe_apis_rendering>` និង
:ref:`physics <doc_thread_safe_apis_physics>` servers
ប្រតិបត្តិការដែលមានសុវត្ថិភាពសម្រាប់ thread ត្រូវតែបើកដំណើរការនៅក្នុងការកំណត់គម្រោងជាមុនសិន។

នេះធ្វើឱ្យ singleton ស័ក្តិសមបំផុតសម្រាប់កូដដែលបង្កើត instance រាប់ម៉ឺន
នៅក្នុង server ហើយគ្រប់គ្រងពួកវាពី threads។ ពិតណាស់ វាទាមទារកូដច្រើនជាងបន្តិច
ព្រោះវាត្រូវបានប្រើដោយផ្ទាល់ ហើយមិនមែននៅក្នុង scene tree នោះទេ។

Scene tree
----------

ការធ្វើអន្តរកម្មជាមួយ scene tree ដែលកំពុងសកម្មគឺ **មិន** មានសុវត្ថិភាពសម្រាប់ thread ទេ។ សូមប្រាកដថា
ត្រូវប្រើ mutexes នៅពេលបញ្ជូនទិន្នន័យរវាង threads។ ប្រសិនបើអ្នកចង់ហៅ
អនុគមន៍ ឬកំណត់លក្ខណៈសម្បត្តិពី thread មួយ អ្នកអាចប្រើ
:ref:`call_deferred <class_Object_method_call_deferred>` ឬ :ref:`set_deferred <class_Object_method_set_deferred>`៖

.. tabs::
 .. code-tab:: gdscript

    # Unsafe:
    node.add_child(child_node)
    # Safe:
    node.add_child.call_deferred(child_node)

 .. code-tab:: csharp

    // Unsafe:
    node.AddChild(childNode);
    // Safe:
    node.CallDeferred(Node.MethodName.AddChild, childNode);

ទោះជាយ៉ាងណាក៏ដោយ ការបង្កើតផ្នែកនៃ scene (nodes ក្នុងទម្រង់ជា tree) នៅខាងក្រៅ tree ដែលកំពុងសកម្ម
គឺអាចធ្វើបានដោយគ្មានបញ្ហា។ តាមវិធីនេះ ផ្នែកខ្លះនៃ scene អាចត្រូវបានបង្កើត ឬ instantiate
នៅក្នុង thread មួយ រួចបន្ថែមចូលទៅក្នុង main thread៖

.. tabs::
 .. code-tab:: gdscript

    var enemy_scene = load("res://enemy_scene.scn")
    var enemy = enemy_scene.instantiate()
    enemy.add_child(weapon) # Set a weapon.
    world.add_child.call_deferred(enemy)

 .. code-tab:: csharp

    PackedScene enemyScene = GD.Load<PackedScene>("res://EnemyScene.scn");
    Node enemy = enemyScene.Instantiate<Node>();
    enemy.AddChild(weapon);
    world.CallDeferred(Node.MethodName.AddChild, enemy);

ទោះយ៉ាងណា វិធីនេះមានប្រយោជន៍ពិតប្រាកដលុះត្រាតែអ្នកមាន thread **តែមួយ** ដែលផ្ទុកទិន្នន័យ។
ការព្យាយាមផ្ទុក ឬបង្កើតផ្នែកនៃ scene ពី thread ច្រើនអាចដំណើរការបាន
ប៉ុន្តែអ្នកប្រថុយនឹងការដែល resource (ដែលត្រូវបានផ្ទុកតែម្តងគត់នៅក្នុង Godot) ត្រូវបានកែប្រែ
ដោយ thread ច្រើន ដែលបណ្តាលឱ្យមានឥរិយាបថមិនរំពឹងទុក ឬគាំងកម្មវិធី។

ប្រើ thread ច្រើនជាងមួយដើម្បីបង្កើតទិន្នន័យ scene លុះត្រាតែអ្នក *ពិតជា* ដឹងច្បាស់ពីអ្វីដែល
អ្នកកំពុងធ្វើ ហើយអ្នកប្រាកដថា resource តែមួយមិនត្រូវបានប្រើប្រាស់ ឬ
កំណត់នៅក្នុង thread ច្រើនក្នុងពេលតែមួយទេ។ បើមិនដូច្នោះទេ អ្នកមានសុវត្ថិភាពជាងក្នុងការប្រើ servers API
(ដែលមានសុវត្ថិភាពសម្រាប់ thread ពេញលេញ) ដោយផ្ទាល់ ហើយមិនប៉ះពាល់ដល់ scene ឬ resources។

.. _doc_thread_safe_apis_rendering:

ការបង្ហាញរូបភាព (Rendering)
---------------------------

ការបង្កើត instance នៃ nodes ដែលបង្ហាញអ្វីមួយក្នុង 2D ឬ 3D (ដូចជា :ref:`class_Sprite2D`
ឬ :ref:`class_MeshInstance3D`) គឺ *មិន* មានសុវត្ថិភាពសម្រាប់ thread តាមលំនាំដើមទេ។ ដើម្បីដំណើរការ
rendering driver នៅលើ thread ដាច់ដោយឡែក សូមកំណត់ការកំណត់គម្រោង
:ref:`Rendering > Driver > Thread Model <class_ProjectSettings_property_rendering/driver/threads/thread_model>`
ទៅជា **Separate**។

សូមចំណាំថា ម៉ូដែល thread **Separate** មានកំហុស (bugs) ដែលគេស្គាល់មួយចំនួន ដូច្នេះវាអាចមិនអាចប្រើបាន
នៅក្នុងគ្រប់សេណារីយ៉ូទាំងអស់នោះទេ។

.. warning::

    អ្នកគួរជៀសវាងការហៅអនុគមន៍ដែលពាក់ព័ន្ធនឹងការធ្វើអន្តរកម្មដោយផ្ទាល់ជាមួយ GPU
    នៅលើ threads ផ្សេងទៀត ដូចជាការបង្កើត texture ថ្មី ឬការកែប្រែ និងការទាញយក
    ទិន្នន័យរូបភាព។ ប្រតិបត្តិការទាំងនេះអាចនាំឱ្យមានការរអាក់រអួលដំណើរការ ព្រោះពួកវាទាមទារ
    ការធ្វើសមកាលកម្មជាមួយ :ref:`RenderingServer<class_RenderingServer>`
    ដោយសារទិន្នន័យត្រូវបញ្ជូនទៅ ឬធ្វើបច្ចុប្បន្នភាពនៅលើ GPU។

.. _doc_thread_safe_apis_physics:

រូបវិទ្យា (Physics)
-------------------

ការក្លែងធ្វើរូបវិទ្យា (Physics simulation) គឺ *មិន* មានសុវត្ថិភាពសម្រាប់ thread តាមលំនាំដើមទេ។ ដើម្បីដំណើរការ physics servers
នៅលើ threads ដាច់ដោយឡែក (ធ្វើឱ្យពួកវាមានសុវត្ថិភាពសម្រាប់ thread) សូមបើកការកំណត់គម្រោងខាងក្រោម៖

- **PhysicsServer2D:** :ref:`Physics > 2D > Run on Separate Thread <class_ProjectSettings_property_physics/2d/run_on_separate_thread>`.
- **PhysicsServer3D:** :ref:`Physics > 3D > Run on Separate Thread <class_ProjectSettings_property_physics/3d/run_on_separate_thread>`.

ការស្វែងរកផ្លូវ (Navigation)
----------------------------

:ref:`NavigationServer2D<class_NavigationServer2D>` និង :ref:`NavigationServer3D<class_NavigationServer3D>` ទាំងពីរមានសុវត្ថិភាពសម្រាប់ thread និងងាយស្រួលប្រើជាមួយ thread (thread-friendly)។

អនុគមន៍សាកសួរដែលទាក់ទងនឹង navigation អាចត្រូវបានហៅដោយ threads ហើយដំណើរការស្របគ្នាពិតប្រាកដ (true parallel)។

តាមលំនាំដើម ចំនួន threads កម្រិតមធ្យមមួយត្រូវបានគាំទ្រឱ្យដំណើរការស្របគ្នាពិតប្រាកដនៅលើ navigation maps មុនពេល
threads បន្ថែមត្រូវរង់ចាំការចូលប្រើទិន្នន័យផែនទីនៅ semaphore។
ដើម្បីបង្កើនចំនួន threads ដែលអាចដំណើរការក្នុងពេលដំណាលគ្នានៅលើទិន្នន័យផែនទី
សូមកំណត់ :ref:`Navigation > Pathfinding > Max Threads <class_ProjectSettings_property_navigation/pathfinding/max_threads>`។

resources ដែលទាក់ទងនឹង navigation server ដូចជា NavigationSourceGeometryData, NavigationMesh និង NavigationPolygon សុទ្ធតែមានសុវត្ថិភាពសម្រាប់ thread ប៉ុន្តែមិនប្រាកដថា thread-friendly នោះទេ។
ពួកវាប្រើ read-write locks ខាងក្នុងសម្រាប់សុវត្ថិភាព thread ដូច្នេះការកែសម្រួល resource ដូចគ្នា (ឧ. navmesh ធំតែមួយ) នៅលើ threads ច្រើនក្នុងពេលតែមួយអាចបណ្តាលឱ្យមានការកកស្ទះ thread។

ថ្នាក់ជំនួយដែលទាក់ទងនឹង navigation ដូចជា :ref:`AStar2D<class_AStar2D>`, :ref:`AStar3D<class_AStar3D>`, និង :ref:`AStarGrid2D<class_AStarGrid2D>` គឺ **មិន** មានសុវត្ថិភាពសម្រាប់ thread ទេ។
ពួកវាអាចត្រូវបានប្រើជាមួយ threads ក្នុងសមត្ថភាពមានកម្រិត ប៉ុន្តែការប្រើ threads ពីរ ឬច្រើននៅលើវត្ថុ AStar ដូចគ្នាបណ្តាលឱ្យខូចទិន្នន័យ។
ឧទាហរណ៍ ការប្រើ background thread ដាច់ដោយឡែកមួយសម្រាប់វត្ថុ AStar នីមួយៗដើម្បីបំពេញចំណុច ឬធ្វើការសាកសួរគឺដំណើរការបាន
ប៉ុន្តែ threads ពីរដែលប្រើវត្ថុ AStar ដូចគ្នានឹងធ្វើឱ្យខូចទិន្នន័យគ្នាទៅវិញទៅមក។

GDScript arrays និង dictionaries
--------------------------------

នៅក្នុង GDScript ការអាន និងការសរសេរធាតុពី threads ច្រើនគឺមិនមានបញ្ហាទេ ប៉ុន្តែអ្វីៗ
ដែលផ្លាស់ប្តូរទំហំរបស់ container (ការប្តូរទំហំ ការបន្ថែម ឬការដកធាតុចេញ) ទាមទារ
ការចាក់សោ :ref:`mutex <doc_using_multiple_threads_mutexes>`។

Resources
---------

ការកែប្រែ unique resource មួយពី threads ច្រើនមិនត្រូវបានគាំទ្រទេ។ ទោះជាយ៉ាងណាក៏ដោយ
ការគ្រប់គ្រង references នៅលើ threads ច្រើន *ត្រូវបាន* គាំទ្រ។ ដូច្នេះការផ្ទុក resources
នៅលើ thread ក៏ត្រូវបានគាំទ្រផងដែរ។ Scenes, textures, meshes ។ល។ អាចត្រូវបានផ្ទុក និងកែសម្រួល
នៅលើ thread មួយ រួចបន្ថែមទៅក្នុង scene សកម្មនៅលើ main thread។ ដែនកំណត់នៅទីនេះ
គឺដូចបានរៀបរាប់ខាងលើ៖ អ្នកត្រូវប្រុងប្រយ័ត្នកុំផ្ទុក resource ដូចគ្នាពី
threads ច្រើនក្នុងពេលតែមួយ។ ដូច្នេះ វាងាយស្រួលបំផុតក្នុងការប្រើ thread **តែមួយ** សម្រាប់ការផ្ទុក
និងកែប្រែ resources ហើយបន្ទាប់មកប្រើ main thread សម្រាប់បន្ថែមពួកវា។
