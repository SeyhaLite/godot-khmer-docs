.. _doc_navigation_advanced_using_navigationlayers:

ការប្រើប្រាស់ NavigationLayers
==============================

NavigationLayers គឺជាមុខងារស្រេចចិត្តដើម្បីគ្រប់គ្រងបន្ថែមទៀតថាតើ navigation mesh ណាខ្លះដែលត្រូវបានពិចារណានៅក្នុងសំណួររកផ្លូវ។
ពួកវាដំណើរការស្រដៀងគ្នាទៅនឹងរបៀបដែលស្រទាប់រូបវិទ្យា (physics layers) គ្រប់គ្រងការប៉ះទង្គិចរវាងវត្ថុប៉ះទង្គិច ឬរបៀបដែលស្រទាប់មើលឃើញ (visual layers) គ្រប់គ្រងអ្វីដែលត្រូវបានបង្ហាញទៅកាន់ Viewport។

NavigationLayers អាចត្រូវបានដាក់ឈ្មោះនៅក្នុង **ProjectSettings** ដូចគ្នានឹង physics layers ឬ visual layers ដែរ។

.. image:: img/navigationlayers_naming.png

ប្រសិនបើតំបន់មួយមិនមានស្រទាប់រុករកដែលត្រូវគ្នាសូម្បីតែមួយជាមួយប៉ារ៉ាម៉ែត្រ ``navigation_layers`` នៃសំណួររកផ្លូវ នោះ navigation mesh របស់តំបន់នេះនឹងត្រូវបានរំលងនៅក្នុងការរកផ្លូវ។
សូមមើល :ref:`doc_navigation_using_navigationpaths` សម្រាប់ព័ត៌មានបន្ថែមអំពីការសួររកផ្លូវពី NavigationServer។

NavigationLayers គឺជាតម្លៃ ``int`` តែមួយដែលត្រូវបានប្រើជា **bitmask**។
Node ដែលទាក់ទងនឹងការរុករកជាច្រើនមានអនុគមន៍ ``set_navigation_layer_value()`` និង
``get_navigation_layer_value()`` ដើម្បីកំណត់ និងទទួលបានលេខស្រទាប់ដោយផ្ទាល់
ដោយមិនចាំបាច់មានប្រតិបត្តិការ bitwise ស្មុគស្មាញនោះទេ។

នៅក្នុងស្គ្រីប អនុគមន៍ជំនួយខាងក្រោមអាចត្រូវបានប្រើដើម្បីធ្វើការជាមួយ bitmask ``navigation_layers``។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    func change_layers():
        var region: NavigationRegion2D = get_node("NavigationRegion2D")
        # enables 4-th layer for this region
        region.navigation_layers = enable_bitmask_inx(region.navigation_layers, 4)
        # disables 1-rst layer for this region
        region.navigation_layers = disable_bitmask_inx(region.navigation_layers, 1)

        var agent: NavigationAgent2D = get_node("NavigationAgent2D")
        # make future path queries of this agent ignore regions with 4-th layer
        agent.navigation_layers = disable_bitmask_inx(agent.navigation_layers, 4)

        var path_query_navigation_layers: int = 0
        path_query_navigation_layers = enable_bitmask_inx(path_query_navigation_layers, 2)
        # get a path that only considers 2-nd layer regions
        var path: PackedVector2Array = NavigationServer2D.map_get_path(
            map,
            start_position,
            target_position,
            true,
            path_query_navigation_layers
            )

    static func is_bitmask_inx_enabled(_bitmask: int, _index: int) -> bool:
        return _bitmask & (1 << _index) != 0

    static func enable_bitmask_inx(_bitmask: int, _index: int) -> int:
        return _bitmask | (1 << _index)

    static func disable_bitmask_inx(_bitmask: int, _index: int) -> int:
        return _bitmask & ~(1 << _index)

 .. code-tab:: csharp 2D C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private Rid _map;
        private Vector2 _startPosition;
        private Vector2 _targetPosition;

        private void ChangeLayers()
        {
            NavigationRegion2D region = GetNode<NavigationRegion2D>("NavigationRegion2D");
            // Enables the 4th layer for this region.
            region.NavigationLayers = EnableBitmaskInx(region.NavigationLayers, 4);
            // Disables the 1st layer for this region.
            region.NavigationLayers = DisableBitmaskInx(region.NavigationLayers, 1);

            NavigationAgent2D agent = GetNode<NavigationAgent2D>("NavigationAgent2D");
            // Make future path queries of this agent ignore regions with the 4th layer.
            agent.NavigationLayers = DisableBitmaskInx(agent.NavigationLayers, 4);

            uint pathQueryNavigationLayers = 0;
            pathQueryNavigationLayers = EnableBitmaskInx(pathQueryNavigationLayers, 2);
            // Get a path that only considers 2nd layer regions.
            Vector2[] path = NavigationServer2D.MapGetPath(
                _map,
                _startPosition,
                _targetPosition,
                true,
                pathQueryNavigationLayers
            );
        }

        private static bool IsBitmaskInxEnabled(uint bitmask, int index)
        {
            return (bitmask & (1 << index)) != 0;
        }

        private static uint EnableBitmaskInx(uint bitmask, int index)
        {
            return bitmask | (1u << index);
        }

        private static uint DisableBitmaskInx(uint bitmask, int index)
        {
            return bitmask & ~(1u << index);
        }
    }

 .. code-tab:: gdscript 3D GDScript

    func change_layers():
        var region: NavigationRegion3D = get_node("NavigationRegion3D")
        # enables 4-th layer for this region
        region.navigation_layers = enable_bitmask_inx(region.navigation_layers, 4)
        # disables 1-rst layer for this region
        region.navigation_layers = disable_bitmask_inx(region.navigation_layers, 1)

        var agent: NavigationAgent3D = get_node("NavigationAgent3D")
        # make future path queries of this agent ignore regions with 4-th layer
        agent.navigation_layers = disable_bitmask_inx(agent.navigation_layers, 4)

        var path_query_navigation_layers: int = 0
        path_query_navigation_layers = enable_bitmask_inx(path_query_navigation_layers, 2)
        # get a path that only considers 2-nd layer regions
        var path: PackedVector3Array = NavigationServer3D.map_get_path(
            map,
            start_position,
            target_position,
            true,
            path_query_navigation_layers
            )

    static func is_bitmask_inx_enabled(_bitmask: int, _index: int) -> bool:
        return _bitmask & (1 << _index) != 0

    static func enable_bitmask_inx(_bitmask: int, _index: int) -> int:
        return _bitmask | (1 << _index)

    static func disable_bitmask_inx(_bitmask: int, _index: int) -> int:
        return _bitmask & ~(1 << _index)

 .. code-tab:: csharp 3D C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private Rid _map;
        private Vector3 _startPosition;
        private Vector3 _targetPosition;

        private void ChangeLayers()
        {
            NavigationRegion3D region = GetNode<NavigationRegion3D>("NavigationRegion3D");
            // Enables the 4th layer for this region.
            region.NavigationLayers = EnableBitmaskInx(region.NavigationLayers, 4);
            // Disables the 1st layer for this region.
            region.NavigationLayers = DisableBitmaskInx(region.NavigationLayers, 1);

            NavigationAgent3D agent = GetNode<NavigationAgent3D>("NavigationAgent2D");
            // Make future path queries of this agent ignore regions with the 4th layer.
            agent.NavigationLayers = DisableBitmaskInx(agent.NavigationLayers, 4);

            uint pathQueryNavigationLayers = 0;
            pathQueryNavigationLayers = EnableBitmaskInx(pathQueryNavigationLayers, 2);
            // Get a path that only considers 2nd layer regions.
            Vector3[] path = NavigationServer3D.MapGetPath(
                _map,
                _startPosition,
                _targetPosition,
                true,
                pathQueryNavigationLayers
            );
        }

        private static bool IsBitmaskInxEnabled(uint bitmask, int index)
        {
            return (bitmask & (1 << index)) != 0;
        }

        private static uint EnableBitmaskInx(uint bitmask, int index)
        {
            return bitmask | (1u << index);
        }

        private static uint DisableBitmaskInx(uint bitmask, int index)
        {
            return bitmask & ~(1u << index);
        }
    }

ការផ្លាស់ប្តូរស្រទាប់រុករកសម្រាប់សំណួររកផ្លូវគឺជាជម្រើសដែលងាយស្រួលសម្រាប់ដំណើរការជាង
ការបើក / បិទតំបន់រុករកទាំងមូល។ បើប្រៀបធៀបទៅនឹងការផ្លាស់ប្តូរតំបន់
សំណួររកផ្លូវរុករកដែលមានស្រទាប់រុករកផ្សេងៗគ្នាមិនបង្កឱ្យមាន
ការធ្វើបច្ចុប្បន្នភាពទ្រង់ទ្រាយធំនៅលើ NavigationServer ទេ។

ការផ្លាស់ប្តូរស្រទាប់រុករកនៃ node NavigationAgent នឹងមានប្រសិទ្ធភាពភ្លាមៗ
លើសំណួររកផ្លូវបន្ទាប់។ ការផ្លាស់ប្តូរស្រទាប់រុករកនៃ
តំបន់នឹងមានប្រសិទ្ធភាពបន្ទាប់ពីការធ្វើសមកាលកម្ម NavigationServer បន្ទាប់។
