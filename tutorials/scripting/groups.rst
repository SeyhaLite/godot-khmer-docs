.. _doc_groups:

ក្រុម (Groups)
==============

ក្រុម (Groups) នៅក្នុង Godot ដំណើរការដូចជាស្លាក (tags) នៅក្នុងកម្មវិធីផ្សេងទៀតដែរ។ អ្នកអាចបន្ថែម node មួយទៅក្នុងក្រុមច្រើនតាមដែលអ្នកចង់បាន។ បន្ទាប់មក នៅក្នុងកូដ អ្នកអាចប្រើ SceneTree ដើម្បី៖

- ទទួលបានបញ្ជីនៃ node នៅក្នុងក្រុមមួយ។
- ហៅវិធីសាស្ត្រ (method) មួយនៅលើ node ទាំងអស់នៅក្នុងក្រុមមួយ។
- ផ្ញើការជូនដំណឹង (notification) ទៅកាន់ node ទាំងអស់នៅក្នុងក្រុមមួយ។

នេះគឺជាមុខងារដ៏មានប្រយោជន៍ដើម្បីរៀបចំ scene ធំៗ និងផ្តាច់ភាពពឹងផ្អែកនៃកូដ (decouple code)។


ការគ្រប់គ្រងក្រុម
-----------------

ក្រុមត្រូវបានបង្កើតឡើងដោយបន្ថែម node ទៅឈ្មោះក្រុមថ្មីមួយ ហើយដូចគ្នាដែរ ពួកវាត្រូវបានលុបចេញដោយដក node ទាំងអស់ចេញពីក្រុមដែលបានកំណត់។

មានវិធីពីរយ៉ាងដើម្បីបន្ថែម/ដក node ចេញពីក្រុម៖

- ក្នុងអំឡុងពេលរចនា ដោយប្រើផ្ទាំង Groups dock នៅក្នុង editor ឬផ្ទាំង Groups នៅក្នុង Globals dock ក្នុង project settings។
- ក្នុងអំឡុងពេលដំណើរការ (execution) ដោយហៅ :ref:`Node.add_to_group() <class_Node_method_add_to_group>` ឬ :ref:`Node.remove_from_group() <class_Node_method_remove_from_group>`។

.. tip::

    ទោះបីជាមិនតម្រូវឱ្យធ្វើដាច់ខាតក៏ដោយ វាត្រូវបានណែនាំឱ្យប្រើអនុសញ្ញាដាក់ឈ្មោះ ``snake_case`` សម្រាប់ឈ្មោះក្រុម។

ការប្រើប្រាស់ផ្ទាំង Groups dock
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចបង្កើតក្រុមថ្មីដោយប្រើផ្ទាំង Groups dock។

.. image:: img/groups_dock.webp

ជ្រើសរើស node មួយនៅក្នុងផ្ទាំង Scene dock បន្ទាប់មកចុចប៊ូតុងបន្ថែមដែលមាននិមិត្តសញ្ញា +។

.. image:: img/groups_add_new_group_button.webp

ឥឡូវនេះ អ្នកគួរតែឃើញផ្ទាំង Create New Group លេចឡើង។ សរសេរឈ្មោះក្រុមនៅក្នុងប្រអប់នោះ។

អ្នកអាចធីកជម្រើស "Global" ជាជម្រើសបន្ថែម ដែលនឹងធ្វើឱ្យក្រុមនេះអាចមើលឃើញទូទាំងគម្រោង និងអាចប្រើឡើងវិញនៅក្នុង scene ណាមួយនៃគម្រោង។ វាក៏នឹងអនុញ្ញាតឱ្យអ្នកផ្តល់ការពិពណ៌នាសម្រាប់វាផងដែរ។

នៅពេលរួចរាល់ ចុច Ok ដើម្បីបង្កើតវា។

.. image:: img/groups_add_new_group_modal.webp

អ្នកគួរតែឃើញក្រុមថ្មីបង្ហាញនៅក្នុងផ្ទាំង Groups dock ក្រោម Scene Groups ប្រសិនបើជម្រើស Global មិនត្រូវបានធីក ឬក្រោម Global Groups ប្រសិនបើជម្រើសនោះត្រូវបានធីក។

Node ដែលបានជ្រើសរើសពីផ្ទាំង Scene dock អាចត្រូវបានបន្ថែមទៅក្នុងក្រុមដោយធីកប្រអប់នៅផ្នែកខាងឆ្វេងនៃក្រុមនៅក្នុងផ្ទាំង Groups dock។ Node ដែលអ្នកបានជ្រើសរើសនៅពេលបង្កើតក្រុមថ្មីនឹងត្រូវបានធីកដោយស្វ័យប្រវត្តិ។

.. image:: img/groups_dock_with_created_groups.webp

ក្រុមទាំងអស់ដែលមាននៅក្នុងគម្រោងដែលត្រូវបានសម្គាល់ជា Global ដែលបង្កើតចេញពី scene ណាមួយ នឹងអាចមើលឃើញនៅក្រោម Global Groups។

ក្រុមផ្សេងទៀតដែលទទួលបានពី node នៅក្នុង scene បច្ចុប្បន្ននឹងបង្ហាញនៅក្រោម Scene Groups។

.. warning:: តក្កវិជ្ជាមូលដ្ឋានដូចគ្នាត្រូវបានប្រើសម្រាប់ទាំងក្រុម Global និងក្រុម Scene។
             ក្រុមដែលមានឈ្មោះដូចគ្នាត្រូវបានចាត់ទុកថាជាក្រុមតែមួយ។ មុខងារនេះគឺសម្រាប់តែការរៀបចំសណ្តាប់ធ្នាប់ប៉ុណ្ណោះ។

.. image:: img/groups_node_tab_with_multiple_types_of_groups.webp

អ្នកអាចគ្រប់គ្រង Global Groups នៅក្នុងផ្ទាំង Groups នៃ Globals dock នៅខាងក្នុង Project Settings។ នៅទីនោះ អ្នកនឹងអាចបន្ថែម global group ថ្មី ឬប្តូរឈ្មោះ និងការពិពណ៌នារបស់ក្រុមដែលមានស្រាប់។

.. image:: img/groups_global_groups_settings.webp

ការប្រើប្រាស់កូដ
~~~~~~~~~~~~~~~~

អ្នកក៏អាចគ្រប់គ្រងក្រុមពីក្នុងស្គ្រីបផងដែរ។ កូដខាងក្រោមបន្ថែម node ដែលអ្នកភ្ជាប់ស្គ្រីបទៅវា ទៅក្នុងក្រុម ``guards`` ភ្លាមៗនៅពេលដែលវាចូលទៅក្នុង scene tree។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        add_to_group("guards")

 .. code-tab:: csharp

    public override void _Ready()
    {
        base._Ready();

        AddToGroup("guards");
    }

ស្រមៃថាអ្នកកំពុងបង្កើតហ្គេមលួចលាក់ (infiltration game)។ នៅពេលសត្រូវប្រទះឃើញអ្នកលេង អ្នកចង់ឱ្យឆ្មាំ និងមនុស្សយន្តទាំងអស់ស្ថិតក្នុងស្ថានភាពប្រុងប្រយ័ត្ន។

នៅក្នុងឧទាហរណ៍ប្រឌិតខាងក្រោម យើងប្រើ ``SceneTree.call_group()`` ដើម្បីជូនដំណឹងដល់សត្រូវទាំងអស់ថាអ្នកលេងត្រូវបានគេប្រទះឃើញ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_player_spotted():
        get_tree().call_group("guards", "enter_alert_mode")

 .. code-tab:: csharp

    public void _OnPlayerDiscovered()
    {
        GetTree().CallGroup("guards", "enter_alert_mode");
    }

កូដខាងលើហៅអនុគមន៍ ``enter_alert_mode`` នៅលើសមាជិកគ្រប់រូបនៃក្រុម ``guards``។

ដើម្បីទទួលបានបញ្ជីពេញលេញនៃ node នៅក្នុងក្រុម ``guards`` ជា array អ្នកអាចហៅ :ref:`SceneTree.get_nodes_in_group() <class_SceneTree_method_get_nodes_in_group>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var guards = get_tree().get_nodes_in_group("guards")

 .. code-tab:: csharp

    var guards = GetTree().GetNodesInGroup("guards");

ថ្នាក់ :ref:`SceneTree <class_SceneTree>` ផ្តល់នូវវិធីសាស្ត្រមានប្រយោជន៍ជាច្រើនទៀតដើម្បីធ្វើអន្តរកម្មជាមួយ scene, ឋានានុក្រម node របស់ពួកវា និងក្រុម។ វាអនុញ្ញាតឱ្យអ្នកប្តូរ scene បានយ៉ាងងាយស្រួល ឬផ្ទុកពួកវាឡើងវិញ បិទហ្គេម ឬផ្អាក និងបន្តហ្គេមឡើងវិញ។ វាក៏ផ្តល់នូវ signal ដែលមានប្រយោជន៍ផងដែរ។
