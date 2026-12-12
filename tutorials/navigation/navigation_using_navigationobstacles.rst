.. _doc_navigation_using_navigationobstacles:

ការប្រើប្រាស់ NavigationObstacles
=================================

កំណែ 2D និង 3D នៃ nodes NavigationObstacles អាចរកបានជា
:ref:`NavigationObstacle2D<class_NavigationObstacle2D>` និង
:ref:`NavigationObstacle3D<class_NavigationObstacle3D>` រៀងៗខ្លួន។

ឧបសគ្គរុករក (Navigation obstacles) មានគោលបំណងពីរគឺ ពួកវាអាចប៉ះពាល់ទាំងការបង្កើត (baking) navigation mesh និងការគេចវេះរបស់ភ្នាក់ងារ។

- ដោយបើក ``affect_navigation_mesh`` ឧបសគ្គនឹងប៉ះពាល់ដល់ navigation mesh នៅពេល baked។
- ដោយបើក ``avoidance_enabled`` ឧបសគ្គនឹងប៉ះពាល់ដល់ភ្នាក់ងារគេចវេះ។

.. tip::

    ការគេចវេះត្រូវបានបើកតាមលំនាំដើម។ ប្រសិនបើឧបសគ្គមិនត្រូវបានប្រើសម្រាប់ការគេចវេះទេ សូមបិទ ``enabled_avoidance`` ដើម្បីសន្សំសំចៃដំណើរការ។

ឧបសគ្គ និង Navigation Mesh
---------------------------

.. figure:: img/nav_mesh_obstacles.webp
   :align: center
   :alt: ឧបសគ្គរុករកដែលប៉ះពាល់ដល់ការបង្កើត navigation mesh

   ឧបសគ្គរុករកដែលប៉ះពាល់ដល់ការបង្កើត navigation mesh។

សម្រាប់ការបង្កើត navigation mesh ឧបសគ្គអាចត្រូវបានប្រើដើម្បីបោះបង់ផ្នែកនៃធរណីមាត្រប្រភពផ្សេងទៀតទាំងអស់នៅខាងក្នុងរូបរាងឧបសគ្គ។

វាអាចត្រូវបានប្រើដើម្បីបញ្ឈប់ការបង្កើត navigation meshes នៅកន្លែងដែលមិនចង់បាន
ឧទាហរណ៍ នៅខាងក្នុងធរណីមាត្រ "រឹង" ដូចជាជញ្ជាំងក្រាស់ ឬនៅលើកំពូលធរណីមាត្រផ្សេងទៀតដែលមិនគួរត្រូវបានរាប់បញ្ចូលសម្រាប់ការលេងហ្គេម ដូចជាដំបូលជាដើម។

.. figure:: img/nav_mesh_obstacles_discard.webp
   :align: center
   :alt: ឧបសគ្គរុករកបោះបង់ navigation mesh ដែលមិនចង់បាន

   ឧបសគ្គរុករកបោះបង់ navigation mesh ដែលមិនចង់បាន។

ឧបសគ្គមិនបន្ថែមធរណីមាត្រនៅក្នុងដំណើរការ baking ទេ វាគ្រាន់តែដកធរណីមាត្រចេញប៉ុណ្ណោះ។
វាធ្វើដូច្នេះដោយលុបចោលក្រឡា (voxel) ទាំងអស់ដែលមានធរណីមាត្រប្រភព rasterized ដែលស្ថិតនៅក្នុងរូបរាងឧបសគ្គ។
ដូច្នេះ ឥទ្ធិពល និងភាពលម្អិតនៃរូបរាងរបស់វាត្រូវបានកំណត់ត្រឹមកម្រិតភាពច្បាស់នៃក្រឡា (cell resolution) ដែលប្រើដោយដំណើរការ baking។

សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីការបង្កើត navigation mesh សូមមើល :ref:`doc_navigation_using_navigationmeshes`។

.. image:: img/nav_mesh_obstacles_properties.webp

លក្ខណៈសម្បត្តិ ``affect_navigation_mesh`` ធ្វើឱ្យឧបសគ្គរួមចំណែកដល់ការបង្កើត navigation mesh។
វានឹងត្រូវបានវិភាគ (parsed) ឬមិនវិភាគដូចវត្ថុ node ផ្សេងទៀតទាំងអស់នៅក្នុងដំណើរការ baking navigation mesh។

លក្ខណៈសម្បត្តិ ``carve_navigation_mesh`` ធ្វើឱ្យរូបរាងមិនរងផលប៉ះពាល់ដោយ offsets នៃការ baking
ឧទាហរណ៍ offset ដែលបានបន្ថែមដោយ ``agent_radius`` នៃ navigation mesh។
ជាមូលដ្ឋាន វានឹងដើរតួជា stencil ហើយកាត់ចូលទៅក្នុងផ្ទៃ navigation mesh ដែលបាន offset រួចហើយ។
វានឹងនៅតែរងផលប៉ះពាល់ដោយដំណើរការបន្តទៀតនៃការ baking ដូចជាការសម្រួលគែម (edge simplification)។

រូបរាង និងទីតាំងរបស់ឧបសគ្គត្រូវបានកំណត់ជាមួយលក្ខណៈសម្បត្តិ ``height`` និង ``vertices`` និង ``global_position`` នៃឧបសគ្គ។
តម្លៃអ័ក្ស y នៃ Vector3 ណាមួយដែលប្រើសម្រាប់ vertices ត្រូវបានមិនអើពើ ព្រោះឧបសគ្គត្រូវបានបញ្ចាំងលើប្លង់ផ្ដេករាបស្មើ។

នៅពេលបង្កើត navigation meshes នៅក្នុងស្គ្រីប ឧបសគ្គអាចត្រូវបានបន្ថែមតាមនីតិវិធីជា projected obstruction។
ឧបសគ្គមិនពាក់ព័ន្ធនឹងការវិភាគធរណីមាត្រប្រភពទេ ដូច្នេះការបន្ថែមពួកវាមុនពេល baking គឺគ្រប់គ្រាន់ហើយ។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    var obstacle_outline = PackedVector2Array([
        Vector2(-50, -50),
        Vector2(50, -50),
        Vector2(50, 50),
        Vector2(-50, 50)
    ])

    var navigation_mesh = NavigationPolygon.new()
    var source_geometry = NavigationMeshSourceGeometryData2D.new()

    NavigationServer2D.parse_source_geometry_data(navigation_mesh, source_geometry, $MyTestRootNode)

    var obstacle_carve: bool = true

    source_geometry.add_projected_obstruction(obstacle_outline, obstacle_carve)

    NavigationServer2D.bake_from_source_geometry_data(navigation_mesh, source_geometry)

 .. code-tab:: csharp 2D C#

    Vector2[] obstacleOutline =
    [
        new Vector2(-50, -50),
        new Vector2(50, -50),
        new Vector2(50, 50),
        new Vector2(-50, 50),
    ];

    var navigationMesh = new NavigationPolygon();
    var sourceGeometry = new NavigationMeshSourceGeometryData2D();

    NavigationServer2D.ParseSourceGeometryData(navigationMesh, sourceGeometry, GetNode<Node2D>("MyTestRootNode"));

    bool obstacleCarve = true;

    sourceGeometry.AddProjectedObstruction(obstacleOutline, obstacleCarve);
    NavigationServer2D.BakeFromSourceGeometryData(navigationMesh, sourceGeometry);

 .. code-tab:: gdscript 3D GDScript

    var obstacle_outline = PackedVector3Array([
        Vector3(-5, 0, -5),
        Vector3(5, 0, -5),
        Vector3(5, 0, 5),
        Vector3(-5, 0, 5)
    ])

    var navigation_mesh = NavigationMesh.new()
    var source_geometry = NavigationMeshSourceGeometryData3D.new()

    NavigationServer3D.parse_source_geometry_data(navigation_mesh, source_geometry, $MyTestRootNode)

    var obstacle_elevation: float = $MyTestObstacleNode.global_position.y
    var obstacle_height: float = 50.0
    var obstacle_carve: bool = true

    source_geometry.add_projected_obstruction(obstacle_outline, obstacle_elevation, obstacle_height, obstacle_carve)

    NavigationServer3D.bake_from_source_geometry_data(navigation_mesh, source_geometry)

 .. code-tab:: csharp 3D C#

    Vector3[] obstacleOutline =
    [
        new Vector3(-5, 0, -5),
        new Vector3(5, 0, -5),
        new Vector3(5, 0, 5),
        new Vector3(-5, 0, 5),
    ];

    var navigationMesh = new NavigationMesh();
    var sourceGeometry = new NavigationMeshSourceGeometryData3D();

    NavigationServer3D.ParseSourceGeometryData(navigationMesh, sourceGeometry, GetNode<Node3D>("MyTestRootNode"));

    float obstacleElevation = GetNode<Node3D>("MyTestObstacleNode").GlobalPosition.Y;
    float obstacleHeight = 50.0f;
    bool obstacleCarve = true;

    sourceGeometry.AddProjectedObstruction(obstacleOutline, obstacleElevation, obstacleHeight, obstacleCarve);
    NavigationServer3D.BakeFromSourceGeometryData(navigationMesh, sourceGeometry);

ឧបសគ្គ និងការគេចវេះរបស់ភ្នាក់ងារ
--------------------------------

សម្រាប់ការគេចវេះ ឧបសគ្គរុករកអាចត្រូវបានប្រើជាឧបសគ្គស្ថិតិ (static) ឬថាមវន្ត (dynamic) ដើម្បីប៉ះពាល់ដល់ភ្នាក់ងារដែលគ្រប់គ្រងដោយការគេចវេះ។

- នៅពេលប្រើជាលក្ខណៈស្ថិតិ NavigationObstacles កម្រិតភ្នាក់ងារដែលគ្រប់គ្រងដោយការគេចវេះនៅខាងក្រៅ ឬខាងក្នុងតំបន់ដែលកំណត់ដោយពហុកោណ។
- នៅពេលប្រើជាលក្ខណៈថាមវន្ត NavigationObstacles រុញភ្នាក់ងារដែលគ្រប់គ្រងដោយការគេចវេះចេញក្នុងកាំជុំវិញពួកវា។

ឧបសគ្គគេចវេះស្ថិតិ
~~~~~~~~~~~~~~~~~~

ឧបសគ្គគេចវេះត្រូវបានចាត់ទុកថាជាស្ថិតិ នៅពេលដែលលក្ខណៈសម្បត្តិ ``vertices`` របស់វាត្រូវបានបំពេញដោយអារេគ្រោងនៃទីតាំងដើម្បីបង្កើតជាពហុកោណ។

.. figure:: img/nav_static_obstacle_build.gif
   :align: center
   :alt: ឧបសគ្គស្ថិតិដែលបានគូរនៅក្នុង editor ដើម្បីរារាំង ឬឃុំឃាំងភ្នាក់ងាររុករក

   ឧបសគ្គស្ថិតិដែលបានគូរនៅក្នុង editor ដើម្បីរារាំង ឬឃុំឃាំងភ្នាក់ងាររុករក។

- ឧបសគ្គស្ថិតិដើរតួជាព្រំដែនរឹងមិនឱ្យឆ្លងកាត់សម្រាប់ភ្នាក់ងារដែលប្រើការគេចវេះ ឧទាហរណ៍ ស្រដៀងនឹងការប៉ះទង្គិចរូបវិទ្យា ប៉ុន្តែសម្រាប់ការគេចវេះ។
- ឧបសគ្គស្ថិតិកំណត់ព្រំដែនរបស់ពួកវាដោយប្រើអារេនៃ ``vertices`` គ្រោង (ទីតាំង) ហើយក្នុងករណី 3D មានលក្ខណៈសម្បត្តិ ``height`` បន្ថែម។
- ឧបសគ្គស្ថិតិដំណើរការតែសម្រាប់ភ្នាក់ងារដែលប្រើមុខងារគេចវេះ 2D ប៉ុណ្ណោះ។
- ឧបសគ្គស្ថិតិកំណត់តាមរយៈលំដាប់វិល (winding order) នៃ vertices ថាតើភ្នាក់ងារត្រូវបានរុញចេញ ឬស្រូបចូល។
- ឧបសគ្គស្ថិតិមិនអាចផ្លាស់ប្តូរទីតាំងរបស់វាបានទេ។ ពួកវាអាចត្រូវបានផ្លាស់ប្តូរទីតាំងភ្លាមៗ (warped) ទៅទីតាំងថ្មី និងបង្កើតឡើងវិញតាំងពីដំបូងប៉ុណ្ណោះ។
  ជាលទ្ធផល ឧបសគ្គស្ថិតិមិនសមស្របសម្រាប់ការប្រើប្រាស់ដែលទីតាំងត្រូវបានផ្លាស់ប្តូររៀងរាល់ frame ទេ ព្រោះការបង្កើតឡើងវិញជាប្រចាំមានតម្លៃដំណើរការខ្ពស់។
- ឧបសគ្គស្ថិតិដែលត្រូវបានផ្លាស់ប្តូរទីតាំងភ្លាមៗទៅទីតាំងផ្សេងទៀត មិនអាចត្រូវបានទស្សន៍ទាយដោយភ្នាក់ងារទេ។ នេះបង្កើតហានិភ័យនៃការធ្វើឱ្យភ្នាក់ងារជាប់គាំង ប្រសិនបើឧបសគ្គស្ថិតិត្រូវបានផ្លាស់ប្តូរទីតាំងទៅពីលើភ្នាក់ងារ។

នៅពេលដែលការគេចវេះ 2D ត្រូវបានប្រើនៅក្នុង 3D អ័ក្ស y នៃ Vector3 vertices ត្រូវបានមិនអើពើ។ ផ្ទុយទៅវិញ ទីតាំងអ័ក្ស y សកលនៃឧបសគ្គត្រូវបានប្រើជាកម្រិតកម្ពស់។ ភ្នាក់ងារនឹងមិនអើពើឧបសគ្គស្ថិតិនៅក្នុង 3D ដែលស្ថិតនៅខាងក្រោម ឬខាងលើពួកវា។ នេះត្រូវបានកំណត់ដោយស្វ័យប្រវត្តិដោយទីតាំងអ័ក្ស y សកលនៃទាំងឧបសគ្គ និងភ្នាក់ងារជាកម្រិតកម្ពស់ ក៏ដូចជាលក្ខណៈសម្បត្តិកម្ពស់រៀងៗខ្លួនរបស់ពួកវា។

ឧបសគ្គគេចវេះថាមវន្ត
~~~~~~~~~~~~~~~~~~~

ឧបសគ្គគេចវេះត្រូវបានចាត់ទុកថាជាថាមវន្ត នៅពេលដែលលក្ខណៈសម្បត្តិ ``radius`` របស់វាធំជាងសូន្យ។

- ឧបសគ្គថាមវន្តដើរតួជាវត្ថុទន់ "សូមជៀសចេញពីខ្ញុំ" សម្រាប់ភ្នាក់ងារដែលប្រើការគេចវេះ ឧទាហរណ៍ ស្រដៀងនឹងរបៀបដែលពួកគេគេចវេះភ្នាក់ងារផ្សេងទៀត។
- ឧបសគ្គថាមវន្តកំណត់ព្រំដែនរបស់ពួកវាជាមួយ ``radius`` តែមួយសម្រាប់រង្វង់ 2D ឬក្នុងករណីការគេចវេះ 3D ជារូបរាងស្វ៊ែរ។
- ឧបសគ្គថាមវន្តអាចផ្លាស់ប្តូរទីតាំងរបស់ពួកវារៀងរាល់ frame ដោយគ្មានការចំណាយដំណើរការបន្ថែម។
- ឧបសគ្គថាមវន្តដែលមានល្បឿនកំណត់អាចត្រូវបានទស្សន៍ទាយចលនារបស់ពួកវាដោយភ្នាក់ងារ។
- ឧបសគ្គថាមវន្តមិនមែនជាវិធីដែលអាចទុកចិត្តបានដើម្បីកម្រិតភ្នាក់ងារនៅក្នុងកន្លែងចង្អៀត ឬមានមនុស្សច្រើននោះទេ។

ខណៈពេលដែលទាំងលក្ខណៈសម្បត្តិស្ថិតិ និងថាមវន្តអាចដំណើរការក្នុងពេលតែមួយនៅលើឧបសគ្គដូចគ្នា នេះមិនត្រូវបានណែនាំសម្រាប់ដំណើរការទេ។
តាមឧត្តមគតិ នៅពេលដែលឧបសគ្គកំពុងផ្លាស់ទី ស្ថិតិ vertices ត្រូវបានដកចេញ ហើយជំនួសមកវិញ radius ត្រូវបានបើកដំណើរការ។
នៅពេលដែលឧបសគ្គទៅដល់ទីតាំងចុងក្រោយថ្មី វាគួរតែពង្រីកកាំរបស់វាបន្តិចម្តងៗដើម្បីរុញភ្នាក់ងារផ្សេងទៀតទាំងអស់ចេញ។
ជាមួយនឹងកន្លែងសុវត្ថិភាពគ្រប់គ្រាន់ដែលបានបង្កើតជុំវិញឧបសគ្គ វាគួរតែបន្ថែម vertices ស្ថិតិម្តងទៀត ហើយដកកាំចេញ។
នេះជួយជៀសវាងការធ្វើឱ្យភ្នាក់ងារជាប់គាំងនៅក្នុងឧបសគ្គស្ថិតិដែលលេចឡើងភ្លាមៗ នៅពេលដែលព្រំដែនស្ថិតិដែលបានបង្កើតឡើងវិញត្រូវបានបញ្ចប់។

ស្រដៀងគ្នាទៅនឹងភ្នាក់ងារ ឧបសគ្គអាចប្រើប្រាស់ bitmask ``avoidance_layers``។
ភ្នាក់ងារទាំងអស់ដែលមានប៊ីតត្រូវគ្នានៅលើ avoidance mask ផ្ទាល់ខ្លួនរបស់ពួកវានឹងគេចវេះឧបសគ្គនេះ។

ឧបសគ្គតាមនីតិវិធី (Procedural obstacles)
----------------------------------------

ឧបសគ្គថ្មីអាចត្រូវបានបង្កើតនៅក្នុងស្គ្រីបដោយគ្មាន Node ដោយប្រើ NavigationServer ដោយផ្ទាល់។

ឧបសគ្គដែលបង្កើតដោយស្គ្រីបត្រូវការយ៉ាងហោចណាស់ ``map`` និង ``position``។
សម្រាប់ការប្រើប្រាស់ថាមវន្ត ត្រូវការ ``radius``។
សម្រាប់ការប្រើប្រាស់ស្ថិតិ ត្រូវការអារេនៃ ``vertices``។

.. tabs::
 .. code-tab:: gdscript 2D GDScript

    # create a new "obstacle" and place it on the default navigation map.
    var new_obstacle_rid: RID = NavigationServer2D.obstacle_create()
    var default_map_rid: RID = get_world_2d().get_navigation_map()

    NavigationServer2D.obstacle_set_map(new_obstacle_rid, default_map_rid)
    NavigationServer2D.obstacle_set_position(new_obstacle_rid, global_position)

    # Use obstacle dynamic by increasing radius above zero.
    NavigationServer2D.obstacle_set_radius(new_obstacle_rid, 5.0)

    # Use obstacle static by adding a square that pushes agents out.
    var outline = PackedVector2Array([Vector2(-100, -100), Vector2(100, -100), Vector2(100, 100), Vector2(-100, 100)])
    NavigationServer2D.obstacle_set_vertices(new_obstacle_rid, outline)

    # Enable the obstacle.
    NavigationServer2D.obstacle_set_avoidance_enabled(new_obstacle_rid, true)

 .. code-tab:: csharp 2D C#

    // Create a new "obstacle" and place it on the default navigation map.
    Rid newObstacleRid = NavigationServer2D.ObstacleCreate();
    Rid defaultMapRid = GetWorld2D().NavigationMap;

    NavigationServer2D.ObstacleSetMap(newObstacleRid, defaultMapRid);
    NavigationServer2D.ObstacleSetPosition(newObstacleRid, GlobalPosition);

    // Use obstacle dynamic by increasing radius above zero.
    NavigationServer2D.ObstacleSetRadius(newObstacleRid, 5.0f);

    // Use obstacle static by adding a square that pushes agents out.
    Vector2[] outline =
    [
        new Vector2(-100, -100),
        new Vector2(100, -100),
        new Vector2(100, 100),
        new Vector2(-100, 100),
    ];
    NavigationServer2D.ObstacleSetVertices(newObstacleRid, outline);

    // Enable the obstacle.
    NavigationServer2D.ObstacleSetAvoidanceEnabled(newObstacleRid, true);

 .. code-tab:: gdscript 3D GDScript

    # Create a new "obstacle" and place it on the default navigation map.
    var new_obstacle_rid: RID = NavigationServer3D.obstacle_create()
    var default_map_rid: RID = get_world_3d().get_navigation_map()

    NavigationServer3D.obstacle_set_map(new_obstacle_rid, default_map_rid)
    NavigationServer3D.obstacle_set_position(new_obstacle_rid, global_position)

    # Use obstacle dynamic by increasing radius above zero.
    NavigationServer3D.obstacle_set_radius(new_obstacle_rid, 0.5)

    # Use obstacle static by adding a square that pushes agents out.
    var outline = PackedVector3Array([Vector3(-5, 0, -5), Vector3(5, 0, -5), Vector3(5, 0, 5), Vector3(-5, 0, 5)])
    NavigationServer3D.obstacle_set_vertices(new_obstacle_rid, outline)
    # Set the obstacle height on the y-axis.
    NavigationServer3D.obstacle_set_height(new_obstacle_rid, 1.0)

    # Enable the obstacle.
    NavigationServer3D.obstacle_set_avoidance_enabled(new_obstacle_rid, true)

 .. code-tab:: csharp 3D C#

    // Create a new "obstacle" and place it on the default navigation map.
    Rid newObstacleRid = NavigationServer3D.ObstacleCreate();
    Rid defaultMapRid = GetWorld3D().NavigationMap;

    NavigationServer3D.ObstacleSetMap(newObstacleRid, defaultMapRid);
    NavigationServer3D.ObstacleSetPosition(newObstacleRid, GlobalPosition);

    // Use obstacle dynamic by increasing radius above zero.
    NavigationServer3D.ObstacleSetRadius(newObstacleRid, 5.0f);

    // Use obstacle static by adding a square that pushes agents out.
    Vector3[] outline =
    [
        new Vector3(-5, 0, -5),
        new Vector3(5, 0, -5),
        new Vector3(5, 0, 5),
        new Vector3(-5, 0, 5),
    ];
    NavigationServer3D.ObstacleSetVertices(newObstacleRid, outline);
    // Set the obstacle height on the y-axis.
    NavigationServer3D.ObstacleSetHeight(newObstacleRid, 1.0f);

    // Enable the obstacle.
    NavigationServer3D.ObstacleSetAvoidanceEnabled(newObstacleRid, true);
