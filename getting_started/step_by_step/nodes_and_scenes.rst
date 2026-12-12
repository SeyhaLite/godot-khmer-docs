.. The goal of this page is to explain more than doc_key_concepts_overview about nodes and scenes,
   get the user to create their first concrete scene.

.. _doc_nodes_and_scenes:

Nodes និង Scenes
================

នៅក្នុង :ref:`doc_key_concepts_overview` យើងបានឃើញថា ហ្គេម Godot មួយគឺជាដើមឈើនៃ scenes ហើយ scene នីមួយៗគឺជាដើមឈើនៃ nodes។ នៅក្នុងមេរៀននេះ យើងនឹងពន្យល់បន្ថែមបន្តិចទៀតអំពីពួកវា។ អ្នកក៏នឹងបង្កើត scene ដំបូងរបស់អ្នកផងដែរ។

Nodes
-----

**Nodes គឺជាដុំគ្រឹះមូលដ្ឋាននៃហ្គេមរបស់អ្នក**។ ពួកវាដូចជាគ្រឿងផ្សំនៅក្នុងរូបមន្តធ្វើម្ហូបអញ្ចឹង។ មានប្រភេទជាច្រើនរាប់សិបដែលអាចបង្ហាញរូបភាព ចាក់សំឡេង តំណាងឱ្យកាមេរ៉ា និងអ្វីៗជាច្រើនទៀត។

.. image:: img/nodes_and_scenes_nodes.webp

Nodes ទាំងអស់មានលក្ខណៈសម្បត្តិដូចខាងក្រោម៖

- ឈ្មោះមួយ។
- Properties ដែលអាចកែសម្រួលបាន។
- ពួកវាទទួលបាន callbacks ដើម្បីធ្វើបច្ចុប្បន្នភាពរៀងរាល់ frame។
- អ្នកអាចពង្រីកពួកវាជាមួយ properties និង functions ថ្មីៗ។
- អ្នកអាចបន្ថែមពួកវាទៅ node ផ្សេងទៀតជា child។

លក្ខណៈសម្បត្តិចុងក្រោយគឺសំខាន់។ **រួមគ្នា nodes បង្កើតជាដើមឈើ (tree)** ដែលជាមុខងារដ៏មានឥទ្ធិពលសម្រាប់រៀបចំគម្រោង។ ដោយសារ nodes ផ្សេងៗគ្នាមានមុខងារផ្សេងៗគ្នា ការផ្សំពួកវាបង្កើតបានជាឥរិយាបថដែលស្មុគស្មាញជាងមុន។ ដូចដែលយើងបានឃើញពីមុន អ្នកអាចបង្កើតតួអង្គដែលអាចលេងបានដែលកាមេរ៉ាតាមដាន ដោយប្រើ node :ref:`CharacterBody2D <class_CharacterBody2D>`, node :ref:`Sprite2D <class_Sprite2D>`, node :ref:`Camera2D <class_Camera2D>`, និង node :ref:`CollisionShape2D <class_CollisionShape2D>`។

.. image:: img/nodes_and_scenes_character_nodes.webp

Scenes
------

នៅពេលអ្នករៀបចំ nodes នៅក្នុងដើមឈើ ដូចជាតួអង្គរបស់យើង យើងហៅរចនាសម្ព័ន្ធនេះថាជា scene។ នៅពេលរក្សាទុករួច scenes ដំណើរការដូចជាប្រភេទ node ថ្មីនៅក្នុងកម្មវិធីកែសម្រួល ដែលអ្នកអាចបន្ថែមពួកវាជា child នៃ node ដែលមានស្រាប់។ ក្នុងករណីនោះ instance នៃ scene បង្ហាញជា node តែមួយ ដោយរចនាសម្ព័ន្ធខាងក្នុងរបស់វាត្រូវបានលាក់។

Scenes អនុញ្ញាតឱ្យអ្នករៀបចំរចនាសម្ព័ន្ធកូដហ្គេមរបស់អ្នកតាមរបៀបណាក៏បានដែលអ្នកចង់។ អ្នកអាច **ផ្សំ nodes (compose nodes)** ដើម្បីបង្កើតប្រភេទ node ផ្ទាល់ខ្លួន និងស្មុគស្មាញ ដូចជាតួអង្គហ្គេមដែលរត់ និងលោត របារជីវិត (life bar) ប្រអប់ទ្រព្យសម្បត្តិដែលអ្នកអាចធ្វើអន្តរកម្មជាមួយ និងច្រើនទៀត។

.. image:: img/nodes_and_scenes_3d_scene_example.webp

កម្មវិធីកែសម្រួល Godot ជាសារវន្តគឺជា **កម្មវិធីកែសម្រួល scene (scene editor)**។ វាមានឧបករណ៍ជាច្រើនសម្រាប់កែសម្រួល scenes 2D និង 3D ក៏ដូចជាផ្ទៃប្រើប្រាស់ផងដែរ។ គម្រោង Godot មួយអាចផ្ទុក scenes ទាំងនេះបានច្រើនតាមតម្រូវការរបស់អ្នក។ ម៉ាស៊ីនហ្គេមតម្រូវឱ្យមានតែមួយប៉ុណ្ណោះជា **main scene** នៃកម្មវិធីរបស់អ្នក។ នេះគឺជា scene ដែល Godot នឹងផ្ទុកមុនគេនៅពេលអ្នក ឬអ្នកលេងដំណើរការហ្គេម។

បន្ថែមពីលើការដើរតួដូច nodes, scenes មានលក្ខណៈសម្បត្តិដូចខាងក្រោម៖

1. ពួកវាតែងតែមាន root node តែមួយ ដូចជា "Player" នៅក្នុងឧទាហរណ៍របស់យើង។
2. អ្នកអាចរក្សាទុកពួកវាទៅក្នុងដ្រាយក្នុងម៉ាស៊ីនរបស់អ្នក ហើយផ្ទុកពួកវានៅពេលក្រោយ។
3. អ្នកអាចបង្កើត instances នៃ scene បានច្រើនតាមចិត្ត។ អ្នកអាចមានតួអង្គប្រាំ ឬដប់នៅក្នុងហ្គេមរបស់អ្នក ដែលបង្កើតចេញពី scene Character របស់អ្នក។

ការបង្កើត scene ដំបូងរបស់អ្នក
------------------------------

សូមបង្កើត scene ដំបូងរបស់យើងជាមួយ node តែមួយ។ ដើម្បីធ្វើដូច្នេះ អ្នកត្រូវ :ref:`បង្កើតគម្រោងថ្មី <doc_creating_and_importing_projects>` ជាមុនសិន។ បន្ទាប់ពីបើកគម្រោង អ្នកគួរតែឃើញកម្មវិធីកែសម្រួលទទេ។

.. image:: img/nodes_and_scenes_01_empty_editor.webp

នៅក្នុង scene ទទេ ផ្ទាំង :ui:`Scene` នៅខាងឆ្វេងបង្ហាញជម្រើសជាច្រើនដើម្បីបន្ថែម root node យ៉ាងរហ័ស។ :button:`2D Scene` បន្ថែម node :ref:`Node2D <class_Node2D>`, :button:`3D Scene` បន្ថែម node :ref:`Node3D <class_Node3D>`, និង :button:`User Interface` បន្ថែម node :ref:`Control <class_Control>`។ ជម្រើសទាំងនេះគឺសម្រាប់ភាពងាយស្រួលប៉ុណ្ណោះ ពួកវាមិនមែនជាកាតព្វកិច្ចទេ។ :button:`Other Node` អនុញ្ញាតឱ្យអ្នកជ្រើសរើស node ណាមួយដើម្បីធ្វើជា root node។ នៅក្នុង scene ទទេ :button:`Other Node` គឺស្មើនឹងការចុចប៊ូតុង :button:`Add Child Node` នៅផ្នែកខាងឆ្វេងខាងលើនៃផ្ទាំង Scene ដែលជាធម្មតាបន្ថែម node ថ្មីជា child នៃ node ដែលបានជ្រើសរើសបច្ចុប្បន្ន។

យើងនឹងបន្ថែម node :ref:`Label <class_Label>` តែមួយទៅក្នុង scene របស់យើង។ មុខងាររបស់វាគឺគូរអត្ថបទនៅលើអេក្រង់។

ចុចប៊ូតុង :button:`Add Child Node` ឬ :button:`Other Node` ដើម្បីបង្កើត root node។

.. image:: img/nodes_and_scenes_02_scene_dock.webp

ប្រអប់ :ui:`Create New Node` បើកឡើង ដោយបង្ហាញបញ្ជីដ៏វែងនៃ nodes ដែលមាន។

.. image:: img/nodes_and_scenes_03_create_node_window.webp

ជ្រើសរើស node Label។ អ្នកអាចវាយឈ្មោះរបស់វាដើម្បីច្រោះបញ្ជី។

.. image:: img/nodes_and_scenes_04_create_label_window.webp

ចុចលើ node Label ដើម្បីជ្រើសរើសវា ហើយចុចប៊ូតុង :button:`Create` នៅផ្នែកខាងក្រោមនៃបង្អួច។

.. image:: img/nodes_and_scenes_05_editor_with_label.webp

រឿងជាច្រើនកើតឡើងនៅពេលអ្នកបន្ថែម node ដំបូងនៃ scene។ Scene ប្តូរទៅកន្លែងធ្វើការ 2D ពីព្រោះ Label គឺជាប្រភេទ node 2D។ Label បង្ហាញឡើងដោយត្រូវបានជ្រើសរើស នៅជ្រុងខាងឆ្វេងខាងលើនៃ viewport។ Node បង្ហាញនៅក្នុងផ្ទាំង Scene នៅខាងឆ្វេង ហើយ properties របស់ node បង្ហាញនៅក្នុងផ្ទាំង Inspector នៅខាងស្តាំ។

ការផ្លាស់ប្តូរ properties របស់ node
-----------------------------------

ជំហានបន្ទាប់គឺការផ្លាស់ប្តូរ property :inspector:`Text` របស់ Label។ សូមផ្លាស់ប្តូរវាទៅជា "Hello World"។

ចូលទៅកាន់ផ្ទាំង Inspector នៅខាងស្តាំនៃ viewport។ ចុចខាងក្នុងប្រអប់ខាងក្រោម property :inspector:`Text` ហើយវាយ "Hello World"។

.. image:: img/nodes_and_scenes_06_label_text.webp

អ្នកនឹងឃើញអត្ថបទគូរនៅក្នុង viewport នៅពេលអ្នកវាយ។

.. seealso:: អ្នកអាចកែសម្រួល property ណាមួយដែលមានរាយនៅក្នុង Inspector ដូចដែលយើងបានធ្វើជាមួយ Text។ សម្រាប់ឯកសារយោងពេញលេញនៃផ្ទាំង Inspector សូមមើល :ref:`doc_editor_inspector_dock`។

អ្នកអាចផ្លាស់ទី node Label របស់អ្នកនៅក្នុង viewport ដោយជ្រើសរើសឧបករណ៍ផ្លាស់ទី (move tool) នៅក្នុង toolbar។

.. image:: img/nodes_and_scenes_07_move_tool.webp

ដោយជ្រើសរើស Label ចុចឱ្យជាប់ហើយអូសនៅកន្លែងណាក៏បានក្នុង viewport ដើម្បីផ្លាស់ទីវាទៅកណ្តាលនៃទិដ្ឋភាពដែលកំណត់ដោយចតុកោណកែង។

.. image:: img/nodes_and_scenes_08_hello_world_text.webp

ការដំណើរការ scene
------------------

អ្វីៗគ្រប់យ៉ាងរួចរាល់ដើម្បីដំណើរការ scene ហើយ! ចុចប៊ូតុង :button:`Run Current Scene` នៅផ្នែកខាងស្តាំខាងលើនៃអេក្រង់ ឬចុច :kbd:`F6` (:kbd:`Cmd + R` នៅលើ macOS)។

.. image:: img/nodes_and_scenes_09_play_scene_button.webp

ផ្ទាំងលេចឡើងមួយអញ្ជើញអ្នកឱ្យរក្សាទុក scene ដែលចាំបាច់ដើម្បីដំណើរការវា។ ចុចប៊ូតុង :button:`Save` នៅក្នុងកម្មវិធីរុករកឯកសារដើម្បីរក្សាទុកវាជា ``label.tscn``។

.. image:: img/nodes_and_scenes_10_save_scene_as.webp

.. note:: ប្រអប់ :ui:`Save Scene As` ដូចប្រអប់ឯកសារផ្សេងទៀតនៅក្នុងកម្មវិធីកែសម្រួលដែរ អនុញ្ញាតឱ្យអ្នករក្សាទុកឯកសារនៅខាងក្នុងគម្រោងប៉ុណ្ណោះ។ ផ្លូវ ``res://`` នៅផ្នែកខាងលើនៃបង្អួចតំណាងឱ្យថតដើម (root directory) នៃគម្រោង និងតំណាងឱ្យ "resource path"។ សម្រាប់ព័ត៌មានបន្ថែមអំពីផ្លូវឯកសារនៅក្នុង Godot សូមមើល :ref:`doc_filesystem`។

កម្មវិធីគួរតែបើកនៅក្នុងបង្អួចថ្មីមួយ ហើយបង្ហាញអត្ថបទ "Hello World"។

.. image:: img/nodes_and_scenes_11_final_result.webp

បិទបង្អួច ឬចុច :kbd:`F8` (:kbd:`Cmd + .` នៅលើ macOS) ដើម្បីចាកចេញពី scene ដែលកំពុងដំណើរការ។

.. seealso::

   សូមមើល :ref:`doc_game_embedding` សម្រាប់ព័ត៌មានបន្ថែមអំពីបង្អួច Game ដែលបង្ហាញនៅពេលដំណើរការគម្រោង។

ការកំណត់ main scene
-------------------

ដើម្បីដំណើរការ scene សាកល្បងរបស់យើង យើងបានប្រើប៊ូតុង :button:`Run Current Scene`។ ប៊ូតុងមួយទៀតនៅជាប់នឹងវា គឺ :button:`Run Project` អនុញ្ញាតឱ្យអ្នកកំណត់ និងដំណើរការ **main scene** នៃគម្រោង។ អ្នកក៏អាចចុច :kbd:`F5` (:kbd:`Cmd + B` នៅលើ macOS) ដើម្បីធ្វើដូច្នេះបានដែរ។

.. image:: img/nodes_and_scenes_12_play_button.webp

.. note:: ការដំណើរការ *main scene* របស់គម្រោង គឺខុសពីការដំណើរការ *current scene*។ ប្រសិនបើអ្នកជួបប្រទះឥរិយាបថដែលមិនបានរំពឹងទុក សូមពិនិត្យមើលដើម្បីប្រាកដថាអ្នកកំពុងដំណើរការ scene ត្រឹមត្រូវ។

បង្អួចលេចឡើងមួយបង្ហាញឡើង ហើយអញ្ជើញអ្នកឱ្យជ្រើសរើស main scene។

.. image:: img/nodes_and_scenes_13_main_scene_popup.webp

ចុចប៊ូតុង :button:`Select` ហើយនៅក្នុងប្រអប់ឯកសារដែលបង្ហាញឡើង ចុចពីរដងលើ ``label.tscn``។

.. image:: img/nodes_and_scenes_14_select_main_scene.webp

គំរូសាកល្បងគួរតែដំណើរការម្តងទៀត។ ចាប់ពីពេលនេះតទៅ រាល់ពេលដែលអ្នកដំណើរការគម្រោង Godot នឹងប្រើ scene នេះជាចំណុចចាប់ផ្តើម។

.. note:: កម្មវិធីកែសម្រួលរក្សាទុកផ្លូវរបស់ main scene នៅក្នុងឯកសារ project.godot ក្នុងថតគម្រោងរបស់អ្នក។ ខណៈពេលដែលអ្នកអាចកែសម្រួលឯកសារអត្ថបទនេះដោយផ្ទាល់ដើម្បីផ្លាស់ប្តូរការកំណត់គម្រោង អ្នកក៏អាចប្រើបង្អួច :menu:`Project > Project Settings` ដើម្បីធ្វើដូច្នេះបានដែរ។ សម្រាប់ព័ត៌មានបន្ថែម សូមមើល :ref:`doc_project_settings`។

នៅក្នុងផ្នែកបន្ទាប់ យើងនឹងពិភាក្សាអំពីគោលគំនិតសំខាន់មួយទៀតនៅក្នុងហ្គេម និងនៅក្នុង Godot៖ ការបង្កើត instances នៃ scene មួយ។
