.. _doc_navigation_connecting_navmesh:

ការភ្ជាប់ Navigation Meshes
===========================

NavigationMesh ផ្សេងៗគ្នាត្រូវបានបញ្ចូលគ្នាដោយស្វ័យប្រវត្តិដោយ NavigationServer
នៅពេលដែលទីតាំងកំពូល (vertex positions) យ៉ាងហោចណាស់ពីរនៃគែមមួយត្រួតស៊ីគ្នាទាំងស្រុង។

ដើម្បីភ្ជាប់លើចម្ងាយតាមតម្រូវការ សូមមើល :ref:`doc_navigation_using_navigationlinks`។

.. image:: img/navigation_vertex_merge.png

ដូចគ្នានេះដែរសម្រាប់ធនធាន NavigationPolygon ច្រើន។ ដរាបណាចំណុចគ្រោង (outline points) របស់ពួកវា
ត្រួតស៊ីគ្នាទាំងស្រុង NavigationServer នឹងបញ្ចូលពួកវាបញ្ចូលគ្នា។
គ្រោង NavigationPolygon ត្រូវតែមកពីធនធាន NavigationPolygon ផ្សេងៗគ្នាដើម្បីភ្ជាប់។

គ្រោងដែលត្រួតស៊ីគ្នា ឬកាត់គ្នានៅលើ NavigationPolygon តែមួយ
នឹងធ្វើឱ្យការបង្កើត navigation mesh បរាជ័យ។ គ្រោងដែលត្រួតស៊ីគ្នា ឬកាត់គ្នា
ពី NavigationPolygon ផ្សេងៗគ្នា ជារឿយៗនឹងបរាជ័យក្នុងការបង្កើត
ការតភ្ជាប់គែមតំបន់រុករកនៅលើ NavigationServer ហើយគួរតែជៀសវាង។

.. image:: img/navigation_vertex_merge2.png

.. warning::

    ពាក្យថា "ទាំងស្រុង" (Exactly) មានន័យថាត្រូវគ្នាឥតខ្ចោះសម្រាប់ការបញ្ចូលទីតាំងកំពូល។ កំហុសចំនួនទសភាគ (float errors) តិចតួច
    ដែលកើតឡើងជាញឹកញាប់ជាមួយ mesh ដែលបាននាំចូល នឹងរារាំងការបញ្ចូលកំពូលដោយជោគជ័យ។

ម្យ៉ាងវិញទៀត navigation mesh មិនត្រូវបានបញ្ចូលគ្នាទេ ប៉ុន្តែនៅតែត្រូវបានចាត់ទុកថា **បានភ្ជាប់** ដោយ
NavigationServer នៅពេលដែលគែមរបស់ពួកវាស្ទើរតែស្របគ្នា និងស្ថិតនៅក្នុងចម្ងាយជិតគ្នា។
ចម្ងាយតភ្ជាប់ត្រូវបានកំណត់ដោយ ``edge_connection_margin`` សម្រាប់
ផែនទីរុករកនីមួយៗ។ ក្នុងករណីជាច្រើន គែម navigation mesh មិនអាចភ្ជាប់បានត្រឹមត្រូវទេ នៅពេលដែលពួកវាត្រួតស៊ីគ្នាដោយផ្នែក។
យកល្អគួរជៀសវាងការត្រួតស៊ីគ្នានៃ navigation mesh គ្រប់ពេលវេលា ដើម្បីទទួលបានឥរិយាបថបញ្ចូលគ្នាដែលស៊ីសង្វាក់គ្នា។

.. image:: img/navigation_edge_connection.png

ប្រសិនបើ navigation debug ត្រូវបានបើក ហើយ NavigationServer កំពុងដំណើរការ ការតភ្ជាប់ navigation mesh ដែលបានបង្កើតនឹងត្រូវបានបង្ហាញជារូបភាព។
សូមមើល :ref:`doc_navigation_debug_tools` សម្រាប់ព័ត៌មានបន្ថែមអំពីជម្រើស navigation debug។

``edge_connection_margin`` 2D លំនាំដើមអាចត្រូវបានផ្លាស់ប្តូរនៅក្នុង ProjectSettings ក្រោម ``navigation/2d/default_edge_connection_margin``។

``edge_connection_margin`` 3D លំនាំដើមអាចត្រូវបានផ្លាស់ប្តូរនៅក្នុង ProjectSettings ក្រោម ``navigation/3d/default_edge_connection_margin``។

តម្លៃរឹមតភ្ជាប់គែម (edge connection margin) នៃផែនទីរុករកណាមួយ ក៏អាចត្រូវបានផ្លាស់ប្តូរនៅពេលដំណើរការ (runtime) ជាមួយ NavigationServer API ផងដែរ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    func _ready() -> void:
        # 2D margins are designed to work with 2D "pixel" values.
        var default_map_rid: RID = get_world_2d().get_navigation_map()
        NavigationServer2D.map_set_edge_connection_margin(default_map_rid, 50.0)

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        public override void _Ready()
        {
            // 2D margins are designed to work with 2D "pixel" values.
            Rid defaultMapRid = GetWorld2D().NavigationMap;
            NavigationServer2D.MapSetEdgeConnectionMargin(defaultMapRid, 50.0f);
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    func _ready() -> void:
        # 3D margins are designed to work with 3D world unit values.
        var default_map_rid: RID = get_world_3d().get_navigation_map()
        NavigationServer3D.map_set_edge_connection_margin(default_map_rid, 0.5)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        public override void _Ready()
        {
            // 3D margins are designed to work with 3D world unit values.
            Rid defaultMapRid = GetWorld3D().NavigationMap;
            NavigationServer3D.MapSetEdgeConnectionMargin(defaultMapRid, 0.5f);
        }
    }

.. note::

    ការផ្លាស់ប្តូររឹមតភ្ជាប់គែម (edge connection margin) នឹងបង្កឱ្យមានការធ្វើបច្ចុប្បន្នភាពពេញលេញនៃការតភ្ជាប់ navigation mesh ទាំងអស់នៅលើ NavigationServer។
