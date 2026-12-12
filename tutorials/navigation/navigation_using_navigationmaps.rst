.. _doc_navigation_using_navigationmaps:

ការប្រើប្រាស់ NavigationMaps
============================

.. image:: img/nav_maps.png

NavigationMap គឺជាពិភពរុករកអរូបីនៅលើ NavigationServer ដែលត្រូវបានកំណត់អត្តសញ្ញាណដោយ NavigationServer :ref:`RID<class_RID>`។

ផែនទីមួយអាចផ្ទុក និងភ្ជាប់តំបន់រុករក (navigation regions) ជាមួយ navigation mesh ក្នុងចំនួនស្ទើរតែគ្មានដែនកំណត់ ដើម្បីបង្កើតតំបន់ដែលអាចឆ្លងកាត់បាននៃពិភពហ្គេមសម្រាប់ការរកផ្លូវ។

ផែនទីមួយអាចផ្ទុកភ្នាក់ងារគេចវេះ (avoidance agents)។ ការគេចវេះការប៉ះទង្គិចនឹងត្រូវបានគណនាដោយផ្អែកលើភ្នាក់ងារដែលមានវត្តមាននៅក្នុងផែនទី។

.. note::

    NavigationMap ផ្សេងៗគ្នាត្រូវបានញែកដាច់ពីគ្នាទាំងស្រុង ប៉ុន្តែតំបន់រុករក
    និងភ្នាក់ងារគេចវេះអាចប្តូររវាងផែនទីផ្សេងៗគ្នាបាន។ ការប្តូរនឹងមានប្រសិទ្ធភាពនៅពេលធ្វើសមកាលកម្ម NavigationServer។

ផែនទីរុករកលំនាំដើម
~~~~~~~~~~~~~~~~~~~

តាមលំនាំដើម Godot បង្កើតផែនទីរុករកមួយសម្រាប់ :ref:`World2D<class_World2D>` និង :ref:`World3D<class_World3D>` នីមួយៗនៃ root viewport។

RID នៃផែនទីរុករក 2D លំនាំដើមអាចទទួលបានដោយប្រើ ``get_world_2d().get_navigation_map()`` ពី Node ណាមួយដែលស្នងពី :ref:`Node2D<class_Node2D>`។

RID នៃផែនទីរុករក 3D លំនាំដើមអាចទទួលបានដោយប្រើ ``get_world_3d().get_navigation_map()`` ពី Node ណាមួយដែលស្នងពី :ref:`Node3D<class_Node3D>`។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    func _ready() -> void:
        var default_navigation_map_rid: RID = get_world_2d().get_navigation_map()

 .. code-tab:: csharp 2D C#

    public partial class MyNode2D : Node2D
    {
        public override void _Ready()
        {
            Rid defaultNavigationMapRid = GetWorld2D().NavigationMap;
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    func _ready() -> void:
        var default_navigation_map_rid: RID = get_world_3d().get_navigation_map()

 .. code-tab:: csharp 3D C#

    public partial class MyNode3D : Node3D
    {
        public override void _Ready()
        {
            Rid defaultNavigationMapRid = GetWorld3D().NavigationMap;
        }
    }

ការបង្កើតផែនទីរុករកថ្មី
~~~~~~~~~~~~~~~~~~~~~~~

NavigationServer អាចបង្កើត និងគាំទ្រផែនទីរុករកច្រើនតាមតម្រូវការសម្រាប់ការលេងហ្គេមជាក់លាក់។
ផែនទីរុករកបន្ថែមត្រូវបានបង្កើត និងគ្រប់គ្រងដោយប្រើ NavigationServer API
ដោយផ្ទាល់ ឧទាហរណ៍ ដើម្បីគាំទ្រភ្នាក់ងារគេចវេះ ឬប្រភេទចលនាតួអង្គផ្សេងៗគ្នា។

សម្រាប់ឧទាហរណ៍នៃការប្រើប្រាស់ផែនទីរុករកផ្សេងៗគ្នា សូមមើល :ref:`doc_navigation_different_actor_types` និង :ref:`doc_navigation_different_actor_locomotion`។

ផែនទីរុករកនីមួយៗធ្វើសមកាលកម្មដោយឡែកពីគ្នានូវការផ្លាស់ប្តូរដែលបានដាក់ជាជួរទៅកាន់តំបន់រុករក និងភ្នាក់ងារគេចវេះរបស់វា។
ផែនទីរុករកដែលមិនបានទទួលការផ្លាស់ប្តូរនឹងប្រើប្រាស់ពេលវេលាដំណើរការតិចតួច ឬស្ទើរតែគ្មាន។
តំបន់រុករក និងភ្នាក់ងារគេចវេះអាចជាផ្នែកនៃផែនទីរុករកតែមួយប៉ុណ្ណោះ ប៉ុន្តែពួកវាអាចប្តូរផែនទីនៅពេលណាក៏បាន។

.. note::

    ការប្តូរផែនទីរុករកនឹងមានប្រសិទ្ធភាពតែបន្ទាប់ពីការធ្វើសមកាលកម្ម NavigationServer បន្ទាប់ប៉ុណ្ណោះ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    func _ready() -> void:
        var new_navigation_map: RID = NavigationServer2D.map_create()
        NavigationServer2D.map_set_active(new_navigation_map, true)

 .. code-tab:: csharp 2D C#

    public partial class MyNode2D : Node2D
    {
        public override void _Ready()
        {
            Rid newNavigationMap = NavigationServer2D.MapCreate();
            NavigationServer2D.MapSetActive(newNavigationMap, true);
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    func _ready() -> void:
        var new_navigation_map: RID = NavigationServer3D.map_create()
        NavigationServer3D.map_set_active(new_navigation_map, true)

 .. code-tab:: csharp 3D C#

    public partial class MyNode3D : Node3D
    {
        public override void _Ready()
        {
            Rid newNavigationMap = NavigationServer3D.MapCreate();
            NavigationServer3D.MapSetActive(newNavigationMap, true);
        }
    }

.. note::

    មិនមានភាពខុសគ្នារវាងផែនទីរុករកដែលបង្កើតដោយ NavigationServer2D API ឬ NavigationServer3D API នោះទេ។
