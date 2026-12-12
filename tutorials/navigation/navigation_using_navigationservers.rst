.. _doc_navigation_using_navigationservers:

ការប្រើប្រាស់ NavigationServer
==============================

កំណែ 2D និង 3D នៃ NavigationServer អាចរកបានជា
:ref:`NavigationServer2D<class_NavigationServer2D>` និង
:ref:`NavigationServer3D<class_NavigationServer3D>` រៀងៗខ្លួន។

ការទំនាក់ទំនងជាមួយ NavigationServer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការធ្វើការជាមួយ NavigationServer មានន័យថាការរៀបចំប៉ារ៉ាម៉ែត្រសម្រាប់ **សំណួរ (query)** ដែលអាចត្រូវបានផ្ញើទៅកាន់ NavigationServer សម្រាប់ការធ្វើបច្ចុប្បន្នភាព ឬការស្នើសុំទិន្នន័យ។

ដើម្បីយោងទៅលើវត្ថុ NavigationServer ខាងក្នុង ដូចជា maps, regions និង agents នោះ RIDs ត្រូវបានប្រើជាលេខសម្គាល់។
Node ដែលទាក់ទងនឹងការរុករកនីមួយៗនៅក្នុង scene tree មានអនុគមន៍មួយដែលត្រឡប់ RID សម្រាប់ node នេះ។

Threading និងការធ្វើសមកាលកម្ម
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NavigationServer មិនធ្វើបច្ចុប្បន្នភាពរាល់ការផ្លាស់ប្តូរភ្លាមៗនោះទេ ប៉ុន្តែរង់ចាំរហូតដល់
ចុងបញ្ចប់នៃ **physics frame** ដើម្បីធ្វើសមកាលកម្មការផ្លាស់ប្តូរទាំងអស់រួមគ្នា។

ការរង់ចាំការធ្វើសមកាលកម្មគឺត្រូវបានទាមទារដើម្បីអនុវត្តការផ្លាស់ប្តូរទៅលើ maps, regions និង agents ទាំងអស់។
ការធ្វើសមកាលកម្មត្រូវបានធ្វើឡើងដោយសារការធ្វើបច្ចុប្បន្នភាពមួយចំនួន ដូចជាការគណនាឡើងវិញនូវផែនទីរុករកទាំងមូល ចំណាយធនធានច្រើនណាស់ ហើយត្រូវការទិន្នន័យដែលបានធ្វើបច្ចុប្បន្នភាពពីវត្ថុផ្សេងទៀតទាំងអស់។
ម្យ៉ាងទៀត NavigationServer ប្រើ **threadpool** តាមលំនាំដើមសម្រាប់មុខងារមួយចំនួន ដូចជាការគណនាការគេចវេះរវាងភ្នាក់ងារ។

ការរង់ចាំមិនត្រូវបានទាមទារសម្រាប់អនុគមន៍ ``get()`` ភាគច្រើនដែលគ្រាន់តែស្នើសុំទិន្នន័យពី NavigationServer ដោយមិនធ្វើការផ្លាស់ប្តូរនោះទេ។
សូមចំណាំថាមិនមែនទិន្នន័យទាំងអស់សុទ្ធតែរាប់បញ្ចូលការផ្លាស់ប្តូរដែលបានធ្វើនៅក្នុង frame ដូចគ្នានោះទេ។
ឧទាហរណ៍ ប្រសិនបើភ្នាក់ងារគេចវេះបានផ្លាស់ប្តូរផែនទីរុករកនៅក្នុង frame នេះ អនុគមន៍ ``agent_get_map()`` នឹងនៅតែត្រឡប់ផែនទីចាស់មុនពេលការធ្វើសមកាលកម្ម។
ករណីលើកលែងចំពោះរឿងនេះគឺ nodes ដែលរក្សាទុកតម្លៃរបស់ពួកវានៅខាងក្នុងមុនពេលផ្ញើការធ្វើបច្ចុប្បន្នភាពទៅកាន់ NavigationServer។
នៅពេលដែល getter នៅលើ node ត្រូវបានប្រើសម្រាប់តម្លៃដែលត្រូវបានធ្វើបច្ចុប្បន្នភាពនៅក្នុង frame ដូចគ្នា វានឹងត្រឡប់តម្លៃដែលបានធ្វើបច្ចុប្បន្នភាពរួចហើយដែលរក្សាទុកនៅលើ node។

NavigationServer គឺ **thread-safe** ព្រោះវាដាក់ការហៅ API ទាំងអស់ដែលចង់ធ្វើការផ្លាស់ប្តូរនៅក្នុងជួរ (queue) ដើម្បីអនុវត្តនៅក្នុងដំណាក់កាលធ្វើសមកាលកម្ម។
ការធ្វើសមកាលកម្មសម្រាប់ NavigationServer កើតឡើងនៅពាក់កណ្តាលនៃ physics frame បន្ទាប់ពីការបញ្ចូលឈុតឆាកពីស្គ្រីប និង nodes ត្រូវបានបញ្ចប់ទាំងអស់។

.. note::
    ចំណុចសំខាន់ដែលត្រូវចងចាំគឺថាការផ្លាស់ប្តូរ NavigationServer ភាគច្រើនមានប្រសិទ្ធភាពបន្ទាប់ពី physics frame បន្ទាប់ ហើយមិនមែនភ្លាមៗនោះទេ។
    នេះរួមបញ្ចូលទាំងការផ្លាស់ប្តូរទាំងអស់ដែលធ្វើឡើងដោយ nodes ដែលទាក់ទងនឹងការរុករកនៅក្នុង scene tree ឬតាមរយៈស្គ្រីប។

.. note::
    អនុគមន៍ setters និង delete ទាំងអស់តម្រូវឱ្យមានការធ្វើសមកាលកម្ម។

ភាពខុសគ្នារវាង NavigationServer 2D និង 3D
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NavigationServer2D និង NavigationServer3D មានមុខងារស្មើគ្នាសម្រាប់វិមាត្ររៀងៗខ្លួន។

តាមបច្ចេកទេស វាអាចទៅរួចក្នុងការប្រើឧបករណ៍សម្រាប់បង្កើត navigation meshes ក្នុងវិមាត្រមួយសម្រាប់វិមាត្រមួយទៀត
ឧទាហរណ៍ ការបង្កើត (baking) 2D navigation mesh ជាមួយ 3D NavigationMesh នៅពេលប្រើ
ធរណីមាត្រប្រភព 3D រាបស្មើ ឬការបង្កើត 3D flat navigation meshes ជាមួយ
ឧបករណ៍គូរគ្រោងពហុកោណនៃ NavigationRegion2D និង NavigationPolygons។

ការរង់ចាំការធ្វើសមកាលកម្ម
~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលចាប់ផ្តើមហ្គេម ឈុតឆាកថ្មី ឬការផ្លាស់ប្តូរការរុករកតាមនីតិវិធី (procedural navigation) រាល់សំណួររកផ្លូវទៅកាន់ NavigationServer នឹងត្រឡប់ទទេ ឬខុស។

ផែនទីរុករកនៅតែទទេ ឬមិនទាន់បានធ្វើបច្ចុប្បន្នភាពនៅចំណុចនេះ។
Nodes ទាំងអស់ពី scene tree ត្រូវតែផ្ទុកឡើងនូវទិន្នន័យទាក់ទងនឹងការរុករករបស់ពួកវាទៅកាន់ NavigationServer ជាមុនសិន។
Map, region ឬ agent នីមួយៗដែលបានបន្ថែម ឬផ្លាស់ប្តូរ ត្រូវការចុះឈ្មោះជាមួយ NavigationServer។
បន្ទាប់មក NavigationServer ត្រូវការ **physics frame** មួយសម្រាប់ការធ្វើសមកាលកម្មដើម្បីធ្វើបច្ចុប្បន្នភាព maps, regions និង agents។

ដំណោះស្រាយបណ្តោះអាសន្នមួយគឺការហៅដោយពន្យារពេល (deferred call) ទៅកាន់អនុគមន៍រៀបចំផ្ទាល់ខ្លួន (ដើម្បីឱ្យ nodes ទាំងអស់រួចរាល់)។
អនុគមន៍រៀបចំធ្វើការផ្លាស់ប្តូរការរុករកទាំងអស់ ឧទាហរណ៍ ការបន្ថែមអ្វីដែលបង្កើតតាមនីតិវិធី។
បន្ទាប់មក អនុគមន៍រង់ចាំ physics frame បន្ទាប់ មុនពេលបន្តជាមួយសំណួររកផ្លូវ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node3D

    func _ready():
        # Use call deferred to make sure the entire scene tree nodes are setup
        # else await on 'physics_frame' in a _ready() might get stuck.
        custom_setup.call_deferred()

    func custom_setup():

        # Create a new navigation map.
        var map: RID = NavigationServer3D.map_create()
        NavigationServer3D.map_set_up(map, Vector3.UP)
        NavigationServer3D.map_set_active(map, true)

        # Create a new navigation region and add it to the map.
        var region: RID = NavigationServer3D.region_create()
        NavigationServer3D.region_set_transform(region, Transform3D())
        NavigationServer3D.region_set_map(region, map)

        # Create a procedural navigation mesh for the region.
        var new_navigation_mesh: NavigationMesh = NavigationMesh.new()
        var vertices: PackedVector3Array = PackedVector3Array([
            Vector3(0, 0, 0),
            Vector3(9.0, 0, 0),
            Vector3(0, 0, 9.0)
        ])
        new_navigation_mesh.set_vertices(vertices)
        var polygon: PackedInt32Array = PackedInt32Array([0, 1, 2])
        new_navigation_mesh.add_polygon(polygon)
        NavigationServer3D.region_set_navigation_mesh(region, new_navigation_mesh)

        # Wait for NavigationServer sync to adapt to made changes.
        await get_tree().physics_frame

        # Query the path from the navigation server.
        var start_position: Vector3 = Vector3(0.1, 0.0, 0.1)
        var target_position: Vector3 = Vector3(1.0, 0.0, 1.0)
        var optimize_path: bool = true

        var path: PackedVector3Array = NavigationServer3D.map_get_path(
            map,
            start_position,
            target_position,
            optimize_path
        )

        print("Found a path!")
        print(path)

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyNode3D : Node3D
    {
        public override void _Ready()
        {
            // Use call deferred to make sure the entire scene tree nodes are setup
            // else await on 'physics_frame' in a _Ready() might get stuck.
            CallDeferred(MethodName.CustomSetup);
        }

        private async void CustomSetup()
        {
            // Create a new navigation map.
            Rid map = NavigationServer3D.MapCreate();
            NavigationServer3D.MapSetUp(map, Vector3.Up);
            NavigationServer3D.MapSetActive(map, true);

            // Create a new navigation region and add it to the map.
            Rid region = NavigationServer3D.RegionCreate();
            NavigationServer3D.RegionSetTransform(region, Transform3D.Identity);
            NavigationServer3D.RegionSetMap(region, map);

            // Create a procedural navigation mesh for the region.
            var newNavigationMesh = new NavigationMesh()
            {
                Vertices =
                [
                    new Vector3(0.0f, 0.0f, 0.0f),
                    new Vector3(9.0f, 0.0f, 0.0f),
                    new Vector3(0.0f, 0.0f, 9.0f),
                ],
            };
            int[] polygon = [0, 1, 2];
            newNavigationMesh.AddPolygon(polygon);
            NavigationServer3D.RegionSetNavigationMesh(region, newNavigationMesh);

            // Wait for NavigationServer sync to adapt to made changes.
            await ToSignal(GetTree(), SceneTree.SignalName.PhysicsFrame);

            // Query the path from the navigation server.
            var startPosition = new Vector3(0.1f, 0.0f, 0.1f);
            var targetPosition = new Vector3(1.0f, 0.0f, 1.0f);

            Vector3[] path = NavigationServer3D.MapGetPath(map, startPosition, targetPosition, optimize: true);

            GD.Print("Found a path!");
            GD.Print((Variant)path);
        }
    }

Callbacks ការគេចវេះរបស់ Server
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើភ្នាក់ងារគេចវេះ RVO ត្រូវបានចុះឈ្មោះសម្រាប់ avoidance callbacks នោះ NavigationServer បញ្ជូន
សញ្ញា ``velocity_computed`` របស់ពួកវាមុនពេលការធ្វើសមកាលកម្ម PhysicsServer បន្តិច។

ដើម្បីស្វែងយល់បន្ថែមអំពី NavigationAgents សូមមើល :ref:`doc_navigation_using_navigationagents`។

លំដាប់ប្រតិបត្តិសង្ខេបសម្រាប់ NavigationAgents ដែលប្រើការគេចវេះ៖

- physics frame ចាប់ផ្តើម។
- ``_physics_process(delta)``។
- លក្ខណៈសម្បត្តិ ``velocity`` ត្រូវបានកំណត់នៅលើ Node NavigationAgent។
- ភ្នាក់ងារផ្ញើល្បឿន និងទីតាំងទៅកាន់ NavigationServer។
- NavigationServer រង់ចាំការធ្វើសមកាលកម្ម។
- NavigationServer ធ្វើសមកាលកម្ម និងគណនាល្បឿនគេចវេះសម្រាប់ភ្នាក់ងារគេចវេះដែលបានចុះឈ្មោះទាំងអស់។
- NavigationServer ផ្ញើវ៉ិចទ័រល្បឿនសុវត្ថិភាពជាមួយសញ្ញាសម្រាប់ភ្នាក់ងារគេចវេះដែលបានចុះឈ្មោះនីមួយៗ។
- ភ្នាក់ងារទទួលបានសញ្ញា ហើយផ្លាស់ទីមេ (parent) របស់ពួកវា ឧទាហរណ៍ ដោយប្រើ ``move_and_slide`` ឬ ``linear_velocity``។
- PhysicsServer ធ្វើសមកាលកម្ម។
- physics frame បញ្ចប់។

ដូច្នេះ ការផ្លាស់ទីតួអង្គ physicsbody នៅក្នុងអនុគមន៍ callback ជាមួយល្បឿនសុវត្ថិភាព គឺមានសុវត្ថិភាពទាំងស្រុងសម្រាប់ thread និងរូបវិទ្យា
ព្រោះអ្វីៗទាំងអស់កើតឡើងនៅក្នុង physics frame ដូចគ្នា មុនពេល PhysicsServer អនុវត្តការផ្លាស់ប្តូរ និងធ្វើការគណនាផ្ទាល់ខ្លួនរបស់វា។
