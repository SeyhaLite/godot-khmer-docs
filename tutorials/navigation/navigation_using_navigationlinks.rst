.. _doc_navigation_using_navigationlinks:

ការប្រើប្រាស់ NavigationLinks
=============================

.. image:: img/nav_navmesh_links.png

NavigationLinks ត្រូវបានប្រើដើម្បីភ្ជាប់ពហុកោណ navigation mesh ពី :ref:`NavigationRegion2D<class_NavigationRegion2D>`
និង :ref:`NavigationRegion3D<class_NavigationRegion3D>` លើចម្ងាយតាមតម្រូវការសម្រាប់ការរកផ្លូវ។

NavigationLinks ក៏ត្រូវបានប្រើផងដែរដើម្បីពិចារណាផ្លូវកាត់ចលនាក្នុងការរកផ្លូវដែលមានតាមរយៈ
ការធ្វើអន្តរកម្មជាមួយវត្ថុហ្គេម ឧទាហរណ៍ ជណ្តើរ, បន្ទះលោត (jump pads) ឬ teleports។

កំណែ 2D និង 3D នៃ nodes NavigationJumplinks អាចរកបានជា
:ref:`NavigationLink2D<class_NavigationLink2D>` និង
:ref:`NavigationLink3D<class_NavigationLink3D>` រៀងៗខ្លួន។

NavigationRegions ផ្សេងៗគ្នាអាចភ្ជាប់ navigation meshes របស់ពួកវាដោយមិនចាំបាច់មាន NavigationLink
ដរាបណាពួកវាមានគែមត្រួតស៊ីគ្នា ឬគែមដែលនៅក្នុង ``edge_connection_margin`` នៃផែនទីរុករក។
ភ្លាមៗនៅពេលដែលចម្ងាយធំពេក ការបង្កើតការតភ្ជាប់ត្រឹមត្រូវក្លាយជាបញ្ហា - បញ្ហាដែល NavigationLinks អាចដោះស្រាយបាន។

សូមមើល :ref:`doc_navigation_using_navigationregions` ដើម្បីស្វែងយល់បន្ថែមអំពីការប្រើប្រាស់តំបន់រុករក។
សូមមើល :ref:`doc_navigation_connecting_navmesh` ដើម្បីស្វែងយល់បន្ថែមអំពីរបៀបភ្ជាប់ navigation meshes។

.. image:: img/nav_link_properties.png

NavigationLinks ចែករំលែកលក្ខណៈសម្បត្តិជាច្រើនជាមួយ NavigationRegions ដូចជា ``navigation_layers``។
NavigationLinks បន្ថែមការតភ្ជាប់តែមួយរវាងទីតាំងពីរលើចម្ងាយតាមតម្រូវការ
បើប្រៀបធៀបទៅនឹង NavigationRegions ដែលបន្ថែមតំបន់ដែលអាចឆ្លងកាត់បានក្នុងមូលដ្ឋានជាមួយធនធាន navigation mesh។

NavigationLinks មាន ``start_position`` និង ``end_position`` ហើយអាចទៅបានទាំងពីរទិសដៅនៅពេលដែល ``bidirectional`` ត្រូវបានបើក។
នៅពេលដាក់បញ្ចូល navigationlink ភ្ជាប់ពហុកោណ navigation mesh ដែលនៅជិត ``start_position`` និង ``end_position`` របស់វាបំផុតនៅក្នុងកាំស្វែងរកសម្រាប់ការរកផ្លូវ។

កាំស្វែងរកពហុកោណអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធជាសកលនៅក្នុង ProjectSettings ក្រោម ``navigation/2d_or_3d/default_link_connection_radius``
ឬកំណត់សម្រាប់ **ផែនទី (map)** រុករកនីមួយៗដោយឡែកពីគ្នាដោយប្រើអនុគមន៍ ``NavigationServer.map_set_link_connection_radius()``។

ទាំង ``start_position`` និង ``end_position`` មានសញ្ញាសម្គាល់ debug នៅក្នុង Editor។
ព្រួញបង្ហាញពីទិសដៅដែលតំណអាចធ្វើដំណើរឆ្លងកាត់បាន ហើយកាំដែលអាចមើលឃើញនៃ
ទីតាំងមួយបង្ហាញពីកាំស្វែងរកពហុកោណ។ ពហុកោណ navigation mesh ទាំងអស់នៅខាងក្នុងត្រូវបានប្រៀបធៀប ហើយ
ពហុកោណដែលជិតបំផុតត្រូវបានជ្រើសរើសសម្រាប់ការតភ្ជាប់គែម។ ប្រសិនបើរកមិនឃើញពហុកោណត្រឹមត្រូវនៅក្នុងកាំស្វែងរកទេ
navigation link នឹងត្រូវបានបិទ។

.. image:: img/nav_link_debug_visuals.webp

រូបភាព debug របស់តំណអាចត្រូវបានផ្លាស់ប្តូរនៅក្នុង Editor :ref:`ProjectSettings<class_ProjectSettings>` ក្រោម ``debug/shapes/navigation``។
ភាពមើលឃើញនៃ debug ក៏អាចត្រូវបានគ្រប់គ្រងនៅក្នុងម៉ឺនុយ gizmo នៃ Editor 3D Viewport ផងដែរ។

Navigation link មិនផ្តល់ចលនាពិសេសណាមួយឆ្លងកាត់តំណនោះទេ។ ផ្ទុយទៅវិញ នៅពេល
ភ្នាក់ងារទៅដល់ទីតាំងនៃតំណ កូដហ្គេមត្រូវតែឆ្លើយតប (ឧទាហរណ៍ តាមរយៈ area triggers)
និងផ្តល់មធ្យោបាយសម្រាប់ភ្នាក់ងារផ្លាស់ទីឆ្លងកាត់តំណដើម្បីទៅដល់ទីតាំងម្ខាងទៀតនៃតំណ
(ឧទាហរណ៍ តាមរយៈ teleport ឬ animation)។ បើគ្មានការធ្វើបែបនោះទេ ភ្នាក់ងារនឹងព្យាយាមផ្លាស់ទីដោយខ្លួនឯងតាម
ផ្លូវនៃតំណ។ អ្នកអាចនឹងឃើញភ្នាក់ងារដើរកាត់រណ្តៅគ្មានបាតជំនួសឱ្យការ
រង់ចាំវេទិកាផ្លាស់ទី ឬដើរកាត់ teleporter ហើយបន្តដើរទម្លុះជញ្ជាំង។

គំរូស្គ្រីប Navigation Link
---------------------------

ស្គ្រីបខាងក្រោមប្រើ NavigationServer ដើម្បីបង្កើត navigation link ថ្មី។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    var link_rid: RID
    var link_start_position: Vector2
    var link_end_position: Vector2

    func _ready() -> void:
        link_rid = NavigationServer2D.link_create()

        var link_owner_id: int = get_instance_id()
        var link_enter_cost: float = 1.0
        var link_travel_cost: float = 1.0
        var link_navigation_layers: int = 1
        var link_bidirectional: bool = true

        NavigationServer2D.link_set_owner_id(link_rid, link_owner_id)
        NavigationServer2D.link_set_enter_cost(link_rid, link_enter_cost)
        NavigationServer2D.link_set_travel_cost(link_rid, link_travel_cost)
        NavigationServer2D.link_set_navigation_layers(link_rid, link_navigation_layers)
        NavigationServer2D.link_set_bidirectional(link_rid, link_bidirectional)

        # Enable the link and set it to the default navigation map.
        NavigationServer2D.link_set_enabled(link_rid, true)
        NavigationServer2D.link_set_map(link_rid, get_world_2d().get_navigation_map())

        # Move the 2 link positions to their intended global positions.
        NavigationServer2D.link_set_start_position(link_rid, link_start_position)
        NavigationServer2D.link_set_end_position(link_rid, link_end_position)

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private Rid _linkRid;
        private Vector2 _linkStartPosition;
        private Vector2 _linkEndPosition;

        public override void _Ready()
        {
            _linkRid = NavigationServer2D.LinkCreate();

            ulong linkOwnerId = GetInstanceId();
            float linkEnterCost = 1.0f;
            float linkTravelCost = 1.0f;
            uint linkNavigationLayers = 1;
            bool linkBidirectional = true;

            NavigationServer2D.LinkSetOwnerId(_linkRid, linkOwnerId);
            NavigationServer2D.LinkSetEnterCost(_linkRid, linkEnterCost);
            NavigationServer2D.LinkSetTravelCost(_linkRid, linkTravelCost);
            NavigationServer2D.LinkSetNavigationLayers(_linkRid, linkNavigationLayers);
            NavigationServer2D.LinkSetBidirectional(_linkRid, linkBidirectional);

            // Enable the link and set it to the default navigation map.
            NavigationServer2D.LinkSetEnabled(_linkRid, true);
            NavigationServer2D.LinkSetMap(_linkRid, GetWorld2D().NavigationMap);

            // Move the 2 link positions to their intended global positions.
            NavigationServer2D.LinkSetStartPosition(_linkRid, _linkStartPosition);
            NavigationServer2D.LinkSetEndPosition(_linkRid, _linkEndPosition);
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    var link_rid: RID
    var link_start_position: Vector3
    var link_end_position: Vector3

    func _ready() -> void:
        link_rid = NavigationServer3D.link_create()

        var link_owner_id: int = get_instance_id()
        var link_enter_cost: float = 1.0
        var link_travel_cost: float = 1.0
        var link_navigation_layers: int = 1
        var link_bidirectional: bool = true

        NavigationServer3D.link_set_owner_id(link_rid, link_owner_id)
        NavigationServer3D.link_set_enter_cost(link_rid, link_enter_cost)
        NavigationServer3D.link_set_travel_cost(link_rid, link_travel_cost)
        NavigationServer3D.link_set_navigation_layers(link_rid, link_navigation_layers)
        NavigationServer3D.link_set_bidirectional(link_rid, link_bidirectional)

        # Enable the link and set it to the default navigation map.
        NavigationServer3D.link_set_enabled(link_rid, true)
        NavigationServer3D.link_set_map(link_rid, get_world_3d().get_navigation_map())

        # Move the 2 link positions to their intended global positions.
        NavigationServer3D.link_set_start_position(link_rid, link_start_position)
        NavigationServer3D.link_set_end_position(link_rid, link_end_position)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private Rid _linkRid;
        private Vector3 _linkStartPosition;
        private Vector3 _linkEndPosition;

        public override void _Ready()
        {
            _linkRid = NavigationServer3D.LinkCreate();

            ulong linkOwnerId = GetInstanceId();
            float linkEnterCost = 1.0f;
            float linkTravelCost = 1.0f;
            uint linkNavigationLayers = 1;
            bool linkBidirectional = true;

            NavigationServer3D.LinkSetOwnerId(_linkRid, linkOwnerId);
            NavigationServer3D.LinkSetEnterCost(_linkRid, linkEnterCost);
            NavigationServer3D.LinkSetTravelCost(_linkRid, linkTravelCost);
            NavigationServer3D.LinkSetNavigationLayers(_linkRid, linkNavigationLayers);
            NavigationServer3D.LinkSetBidirectional(_linkRid, linkBidirectional);

            // Enable the link and set it to the default navigation map.
            NavigationServer3D.LinkSetEnabled(_linkRid, true);
            NavigationServer3D.LinkSetMap(_linkRid, GetWorld3D().NavigationMap);

            // Move the 2 link positions to their intended global positions.
            NavigationServer3D.LinkSetStartPosition(_linkRid, _linkStartPosition);
            NavigationServer3D.LinkSetEndPosition(_linkRid, _linkEndPosition);
        }
    }
