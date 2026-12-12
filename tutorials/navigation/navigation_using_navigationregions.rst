.. _doc_navigation_using_navigationregions:

ការប្រើប្រាស់ NavigationRegions
===============================

NavigationRegions គឺជាតំណាង Node ដែលមើលឃើញនៃ **តំបន់ (region)** មួយរបស់ **ផែនទី (map)** រុករកនៅលើ NavigationServer។
Node របស់ NavigationRegion នីមួយៗផ្ទុកធនធានមួយសម្រាប់ទិន្នន័យ navigation mesh។

ទាំងកំណែ 2D និង 3D អាចរកបានជា :ref:`NavigationRegion2D<class_NavigationRegion2D>`
និង :ref:`NavigationRegion3D<class_NavigationRegion3D>` រៀងៗខ្លួន។

NavigationRegions នីមួយៗផ្ទុកឡើងនូវទិន្នន័យធនធាន NavigationPolygon 2D ឬ NavigationMesh 3D របស់ពួកវាទៅកាន់ NavigationServer។
ផែនទី NavigationServer បំប្លែងព័ត៌មាននេះទៅជាផែនទីរុករករួមបញ្ចូលគ្នាមួយសម្រាប់ការរកផ្លូវ។

ដើម្បីបង្កើតតំបន់រុករកដោយប្រើ scene tree សូមបន្ថែម node ``NavigationRegion2D`` ឬ ``NavigationRegion3D`` ទៅក្នុងឈុតឆាក (scene)។
តំបន់ទាំងអស់ត្រូវការធនធាន navigation mesh ដើម្បីដំណើរការ។ សូមមើល :ref:`doc_navigation_using_navigationmeshes` ដើម្បីស្វែងយល់ពីរបៀបបង្កើត និងអនុវត្ត navigation meshes។

NavigationRegions នឹងបញ្ជូនការផ្លាស់ប្តូរ ``global_transform`` ដោយស្វ័យប្រវត្តិទៅកាន់តំបន់នៅលើ NavigationServer ដែលធ្វើឱ្យពួកវាសមស្របសម្រាប់វេទិកាផ្លាស់ទី (moving platforms)។
NavigationServer នឹងព្យាយាមភ្ជាប់ navigation meshes នៃតំបន់នីមួយៗនៅពេលដែលពួកវានៅជិតគ្នាគ្រប់គ្រាន់។ សម្រាប់ព័ត៌មានលម្អិតបន្ថែម សូមមើល :ref:`doc_navigation_connecting_navmesh`។
ដើម្បីភ្ជាប់ NavigationRegions លើចម្ងាយតាមតម្រូវការ សូមមើល :ref:`doc_navigation_using_navigationlinks` ដើម្បីស្វែងយល់ពីរបៀបបង្កើត និងប្រើប្រាស់ ``NavigationLinks``។

.. warning::

    ខណៈពេលដែលការផ្លាស់ប្តូរ transform នៃ node NavigationRegion ធ្វើបច្ចុប្បន្នភាពទីតាំងតំបន់នៅលើ
    NavigationServer ការផ្លាស់ប្តូរមាត្រដ្ឋាន (scale) មិនធ្វើដូច្នេះទេ។ ធនធាន navigation mesh មិនមានមាត្រដ្ឋានទេ ហើយត្រូវការ
    ធ្វើបច្ចុប្បន្នភាពទាំងស្រុងនៅពេលធរណីមាត្រប្រភពផ្លាស់ប្តូរមាត្រដ្ឋាន។

តំបន់អាចត្រូវបានបើក / បិទ ហើយប្រសិនបើបិទ វានឹងមិនរួមចំណែកដល់សំណួររកផ្លូវនាពេលអនាគតទេ។

.. note::

    ផ្លូវដែលមានស្រាប់នឹងមិនត្រូវបានធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិទេ នៅពេលដែលតំបន់មួយត្រូវបានបើក / បិទ។

ការបង្កើតតំបន់រុករកថ្មី
~~~~~~~~~~~~~~~~~~~~~~~~

Node NavigationRegion ថ្មីនឹងចុះឈ្មោះដោយស្វ័យប្រវត្តិទៅក្នុងផែនទីរុករកពិភពលំនាំដើមសម្រាប់វិមាត្រ 2D/3D របស់ពួកវា។

បន្ទាប់មក region RID អាចទទួលបានពី NavigationRegion Nodes ដោយប្រើ ``get_rid()``។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends NavigationRegion2D

    var navigationserver_region_rid: RID = get_rid()

 .. code-tab:: csharp 2D C#

    public partial class MyNavigationRegion2D : NavigationRegion2D
    {
        public override void _Ready()
        {
            Rid navigationServerRegionRid = GetRid();
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends NavigationRegion3D

    var navigationserver_region_rid: RID = get_rid()

 .. code-tab:: csharp 3D C#

    public partial class MyNavigationRegion3D : NavigationRegion3D
    {
        public override void _Ready()
        {
            Rid navigationServerRegionRid = GetRid();
        }
    }

តំបន់ថ្មីក៏អាចត្រូវបានបង្កើតដោយប្រើ NavigationServer API និងបន្ថែមទៅក្នុងផែនទីដែលមានស្រាប់ណាមួយផងដែរ។

ប្រសិនបើតំបន់ត្រូវបានបង្កើតដោយប្រើ NavigationServer API ដោយផ្ទាល់ ពួកវាត្រូវការកំណត់ផែនទីរុករកដោយដៃ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    func _ready() -> void:
        var new_region_rid: RID = NavigationServer2D.region_create()
        var default_map_rid: RID = get_world_2d().get_navigation_map()
        NavigationServer2D.region_set_map(new_region_rid, default_map_rid)

 .. code-tab:: csharp 2D C#

    public partial class MyNode2D : Node2D
    {
        public override void _Ready()
        {
            Rid newRegionRid = NavigationServer2D.RegionCreate();
            Rid defaultMapRid = GetWorld2D().NavigationMap;
            NavigationServer2D.RegionSetMap(newRegionRid, defaultMapRid);
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    func _ready() -> void:
        var new_region_rid: RID = NavigationServer3D.region_create()
        var default_map_rid: RID = get_world_3d().get_navigation_map()
        NavigationServer3D.region_set_map(new_region_rid, default_map_rid)

 .. code-tab:: csharp 3D C#

    public partial class MyNode3D : Node3D
    {
        public override void _Ready()
        {
            Rid newRegionRid = NavigationServer3D.RegionCreate();
            Rid defaultMapRid = GetWorld3D().NavigationMap;
            NavigationServer3D.RegionSetMap(newRegionRid, defaultMapRid);
        }
    }

.. note::

    តំបន់រុករកអាចត្រូវបានកំណត់ទៅឱ្យផែនទីរុករកតែមួយប៉ុណ្ណោះ។
    ប្រសិនបើតំបន់ដែលមានស្រាប់ត្រូវបានកំណត់ទៅឱ្យផែនទីរុករកថ្មី វានឹងចាកចេញពីផែនទីចាស់។
