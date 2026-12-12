.. _doc_navigation_using_navigationpaths:

ការប្រើប្រាស់ NavigationPaths
=============================

ការទទួលបាន NavigationPath
---------------------------

ផ្លូវរុករកអាចត្រូវបានសួរដោយផ្ទាល់ពី NavigationServer ហើយមិនត្រូវការ
nodes ឬវត្ថុបន្ថែមណាមួយឡើយ ដរាបណាផែនទីរុករកមាន navigation mesh ដើម្បីធ្វើការជាមួយ។

ដើម្បីទទួលបានផ្លូវ 2D សូមប្រើ ``NavigationServer2D.map_get_path(map, from, to, optimize, navigation_layers)``។

ដើម្បីទទួលបានផ្លូវ 3D សូមប្រើ ``NavigationServer3D.map_get_path(map, from, to, optimize, navigation_layers)``។

សម្រាប់សំណួរផ្លូវរុករកដែលអាចប្ដូរតាមបំណងបានច្រើនជាងនេះ ដែលត្រូវការការរៀបចំបន្ថែម សូមមើល :ref:`doc_navigation_using_navigationpathqueryobjects`។

ប៉ារ៉ាម៉ែត្រមួយក្នុងចំណោមប៉ារ៉ាម៉ែត្រដែលត្រូវការសម្រាប់សំណួរគឺ RID នៃផែនទីរុករក។
ពិភពហ្គេមនីមួយៗមានផែនទីរុករកលំនាំដើមមួយដែលត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ។
ផែនទីរុករកលំនាំដើមអាចត្រូវបានទាញយកដោយប្រើ ``get_world_2d().get_navigation_map()`` ពី
node ណាមួយដែលស្នងពី Node2D ឬ ``get_world_3d().get_navigation_map()`` ពី node ណាមួយដែលស្នងពី Node3D។
ប៉ារ៉ាម៉ែត្រទីពីរ និងទីបីគឺទីតាំងចាប់ផ្តើម និងទីតាំងគោលដៅជា Vector2 សម្រាប់ 2D ឬ Vector3 សម្រាប់ 3D។

ប្រសិនបើប៉ារ៉ាម៉ែត្រ ``optimized`` គឺ ``true`` ទីតាំងផ្លូវនឹងត្រូវបានបង្រួមឱ្យខ្លីតាមជ្រុងពហុកោណ
ជាមួយនឹងដំណាក់កាល funnel algorithm បន្ថែម។ វាដំណើរការបានល្អសម្រាប់ចលនាសេរី
នៅលើ navigation meshes ដែលមានពហុកោណទំហំមិនស្មើគ្នា ព្រោះផ្លូវនឹងដើរកៀកជ្រុង
តាមបណ្តោយច្រកពហុកោណដែលរកឃើញដោយក្បួនដោះស្រាយ A*។ ជាមួយនឹងក្រឡាតូចៗ ក្បួនដោះស្រាយ A*
បង្កើតច្រក funnel ដ៏តូចចង្អៀតមួយ ដែលអាចបង្កើតផ្លូវជ្រុងមិនស្អាតនៅពេលប្រើជាមួយ grids។

ប្រសិនបើប៉ារ៉ាម៉ែត្រ ``optimized`` គឺ ``false`` ទីតាំងផ្លូវនឹងត្រូវបានដាក់នៅចំកណ្តាលនៃគែមពហុកោណនីមួយៗ។
វាដំណើរការបានល្អសម្រាប់ចលនា grid សុទ្ធសាធនៅលើ navigation meshes ដែលមានពហុកោណទំហំស្មើគ្នា ព្រោះផ្លូវនឹងឆ្លងកាត់កណ្តាលនៃក្រឡា grid។
ក្រៅពី grids ដោយសារពហុកោណជារឿយៗគ្របដណ្តប់តំបន់បើកចំហធំៗជាមួយនឹងគែមវែងតែមួយ នេះអាចបង្កើតផ្លូវដែលមានផ្លូវវាងវែងមិនចាំបាច់។


.. tabs::
 .. code-tab:: gdscript 2D GDScript

    extends Node2D

    # Basic query for a navigation path using the default navigation map.

    func get_navigation_path(p_start_position: Vector2, p_target_position: Vector2) -> PackedVector2Array:
        if not is_inside_tree():
            return PackedVector2Array()

        var default_map_rid: RID = get_world_2d().get_navigation_map()
        var path: PackedVector2Array = NavigationServer2D.map_get_path(
            default_map_rid,
            p_start_position,
            p_target_position,
            true
        )
        return path

 .. code-tab:: csharp 2D C#

    using Godot;
    using System;

    public partial class MyNode2D : Node2D
    {
        // Basic query for a navigation path using the default navigation map.

        private Vector2[] GetNavigationPath(Vector2 startPosition, Vector2 targetPosition)
        {
            if (!IsInsideTree())
            {
                return Array.Empty<Vector2>();
            }

            Rid defaultMapRid = GetWorld2D().NavigationMap;
            Vector2[] path = NavigationServer2D.MapGetPath(
                defaultMapRid,
                startPosition,
                targetPosition,
                true
            );
            return path;
        }
    }

 .. code-tab:: gdscript 3D GDScript

    extends Node3D

    # Basic query for a navigation path using the default navigation map.

    func get_navigation_path(p_start_position: Vector3, p_target_position: Vector3) -> PackedVector3Array:
        if not is_inside_tree():
            return PackedVector3Array()

        var default_map_rid: RID = get_world_3d().get_navigation_map()
        var path: PackedVector3Array = NavigationServer3D.map_get_path(
            default_map_rid,
            p_start_position,
            p_target_position,
            true
        )
        return path

 .. code-tab:: csharp 3D C#

    using Godot;
    using System;

    public partial class MyNode3D : Node3D
    {
        // Basic query for a navigation path using the default navigation map.

        private Vector3[] GetNavigationPath(Vector3 startPosition, Vector3 targetPosition)
        {
            if (!IsInsideTree())
            {
                return Array.Empty<Vector3>();
            }

            Rid defaultMapRid = GetWorld3D().NavigationMap;
            Vector3[] path = NavigationServer3D.MapGetPath(
                defaultMapRid,
                startPosition,
                targetPosition,
                true
            );
            return path;
        }
    }

``path`` ដែលត្រឡប់មកវិញដោយ NavigationServer នឹងជា ``PackedVector2Array`` សម្រាប់ 2D ឬ ``PackedVector3Array`` សម្រាប់ 3D។
ទាំងនេះគ្រាន់តែជា ``Array`` ដែលត្រូវបានធ្វើឱ្យប្រសើរអង្គចងចាំនៃទីតាំងវ៉ិចទ័រ។
វ៉ិចទ័រទីតាំងទាំងអស់នៅខាងក្នុងអារេត្រូវបានធានាថានៅខាងក្នុង NavigationPolygon ឬ NavigationMesh។
អារេផ្លូវ ប្រសិនបើមិនទទេទេ មានទីតាំង navigation mesh ដែលនៅជិតទីតាំងចាប់ផ្តើមបំផុតនៅត្រង់ទីតាំងលិបិក្រមដំបូង ``path[0]``។
ទីតាំង navigation mesh ដែលនៅជិតទីតាំងគោលដៅបំផុតគឺនៅត្រង់ទីតាំងលិបិក្រមចុងក្រោយ ``path[path.size()-1]``។
លិបិក្រមទាំងអស់នៅចន្លោះនោះគឺជាចំណុចផ្លូវដែលតួអង្គគួរដើរតាមដើម្បីទៅដល់គោលដៅដោយមិនចាកចេញពី navigation mesh។

.. note::

    ប្រសិនបើទីតាំងគោលដៅស្ថិតនៅលើ navigation mesh ផ្សេងទៀតដែលមិនបានបញ្ចូលគ្នា ឬភ្ជាប់គ្នា
    ផ្លូវរុករកនឹងនាំទៅដល់ទីតាំងដែលជិតបំផុតដែលអាចធ្វើទៅបាននៅលើ navigation mesh នៃទីតាំងចាប់ផ្តើម។

ស្គ្រីបខាងក្រោមផ្លាស់ទី node ដែលស្នងពី Node3D តាមផ្លូវរុករកដោយប្រើ
ផែនទីរុករកលំនាំដើម ដោយកំណត់ទីតាំងគោលដៅជាមួយ ``set_movement_target()``។

.. tabs::
 .. code-tab:: gdscript GDScript

    @onready var default_3d_map_rid: RID = get_world_3d().get_navigation_map()

    var movement_speed: float = 4.0
    var movement_delta: float
    var path_point_margin: float = 0.5

    var current_path_index: int = 0
    var current_path_point: Vector3
    var current_path: PackedVector3Array

    func set_movement_target(target_position: Vector3):

        var start_position: Vector3 = global_transform.origin

        current_path = NavigationServer3D.map_get_path(
            default_3d_map_rid,
            start_position,
            target_position,
            true
        )

        if not current_path.is_empty():
            current_path_index = 0
            current_path_point = current_path[0]

    func _physics_process(delta):

        if current_path.is_empty():
            return

        movement_delta = movement_speed * delta

        if global_transform.origin.distance_to(current_path_point) <= path_point_margin:
            current_path_index += 1
            if current_path_index >= current_path.size():
                current_path = []
                current_path_index = 0
                current_path_point = global_transform.origin
                return

        current_path_point = current_path[current_path_index]

        var new_velocity: Vector3 = global_transform.origin.direction_to(current_path_point) * movement_delta

        global_transform.origin = global_transform.origin.move_toward(global_transform.origin + new_velocity, movement_delta)

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode3D : Node3D
    {
        private Rid _default3DMapRid;

        private float _movementSpeed = 4.0f;
        private float _movementDelta;
        private float _pathPointMargin = 0.5f;

        private int _currentPathIndex = 0;
        private Vector3 _currentPathPoint;
        private Vector3[] _currentPath;

        public override void _Ready()
        {
            _default3DMapRid = GetWorld3D().NavigationMap;
        }

        private void SetMovementTarget(Vector3 targetPosition)
        {
            Vector3 startPosition = GlobalTransform.Origin;

            _currentPath = NavigationServer3D.MapGetPath(_default3DMapRid, startPosition, targetPosition, true);

            if (!_currentPath.IsEmpty())
            {
                _currentPathIndex = 0;
                _currentPathPoint = _currentPath[0];
            }
        }

        public override void _PhysicsProcess(double delta)
        {
            if (_currentPath.IsEmpty())
            {
                return;
            }

            _movementDelta = _movementSpeed * (float)delta;

            if (GlobalTransform.Origin.DistanceTo(_currentPathPoint) <= _pathPointMargin)
            {
                _currentPathIndex += 1;
                if (_currentPathIndex >= _currentPath.Length)
                {
                    _currentPath = Array.Empty<Vector3>();
                    _currentPathIndex = 0;
                    _currentPathPoint = GlobalTransform.Origin;
                    return;
                }
            }

            _currentPathPoint = _currentPath[_currentPathIndex];

            Vector3 newVelocity = GlobalTransform.Origin.DirectionTo(_currentPathPoint) * _movementDelta;
            var globalTransform = GlobalTransform;
            globalTransform.Origin = globalTransform.Origin.MoveToward(globalTransform.Origin + newVelocity, _movementDelta);
            GlobalTransform = globalTransform;
        }
    }
