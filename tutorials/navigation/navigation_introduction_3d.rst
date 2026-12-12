.. _doc_navigation_overview_3d:

ទិដ្ឋភាពទូទៅនៃការរុករក 3D
==========================

Godot ផ្តល់នូវវត្ថុ ថ្នាក់ (classes) និង servers ជាច្រើនដើម្បីជួយសម្រួលដល់ការរុករកផ្អែកលើ grid ឬ mesh និងការរកផ្លូវសម្រាប់ហ្គេម 2D និង 3D។
ផ្នែកខាងក្រោមផ្តល់នូវទិដ្ឋភាពទូទៅរហ័សអំពីវត្ថុដែលទាក់ទងនឹងការរុករកទាំងអស់ដែលមាននៅក្នុង Godot សម្រាប់ឈុតឆាក 3D និងការប្រើប្រាស់ចម្បងរបស់ពួកវា។

Godot ផ្តល់នូវវត្ថុ និងថ្នាក់ដូចខាងក្រោមសម្រាប់ការរុករក 3D៖

- :ref:`Astar3D<class_Astar3D>`
    វត្ថុ ``Astar3D`` ផ្តល់ជម្រើសមួយដើម្បីរកផ្លូវខ្លីបំផុតនៅក្នុងក្រាហ្វនៃ **ចំណុច (points)** ដែលមានទម្ងន់។

    ថ្នាក់ AStar3D គឺសមស្របបំផុតសម្រាប់ការលេងហ្គេម 3D ផ្អែកលើក្រឡា (cell-based) ដែលមិនតម្រូវឱ្យតួអង្គទៅដល់ទីតាំងណាមួយដែលអាចធ្វើទៅបាននៅក្នុងតំបន់មួយនោះទេ ប៉ុន្តែទៅដល់តែទីតាំងជាក់លាក់ដែលបានកំណត់ជាមុនប៉ុណ្ណោះ។

- :ref:`NavigationServer3D<class_NavigationServer3D>`
    ``NavigationServer3D`` ផ្តល់នូវ server API ដ៏មានអានុភាពដើម្បីរកផ្លូវខ្លីបំផុតរវាងទីតាំងពីរនៅលើតំបន់ដែលកំណត់ដោយ navigation mesh។

    NavigationServer គឺសមស្របបំផុតសម្រាប់ការលេងហ្គេម 3D ពេលវេលាជាក់ស្តែង ដែលតម្រូវឱ្យតួអង្គទៅដល់ទីតាំងណាមួយដែលអាចធ្វើទៅបាននៅក្នុងតំបន់ដែលកំណត់ដោយ navigation mesh។
    ការរុករកផ្អែកលើ mesh អាចពង្រីកបានល្អជាមួយពិភពហ្គេមធំៗ ព្រោះតំបន់ធំមួយជារឿយៗអាចត្រូវបានកំណត់ដោយពហុកោណតែមួយ ខណៈពេលដែលវាត្រូវការក្រឡា grid ជាច្រើន។

    NavigationServer ផ្ទុកផែនទីរុករកផ្សេងៗគ្នា ដែលនីមួយៗមានតំបន់ (regions) ដែលផ្ទុកទិន្នន័យ navigation mesh។
    ភ្នាក់ងារអាចត្រូវបានដាក់នៅលើផែនទីសម្រាប់ការគណនាការគេចវេះ (avoidance calculation)។
    RIDs ត្រូវបានប្រើដើម្បីយោងទៅលើ maps, regions និង agents ខាងក្នុងនៅពេលទំនាក់ទំនងជាមួយ server។

    ប្រភេទ NavigationServer RID ខាងក្រោមអាចប្រើបាន។
        - NavMap RID
            សេចក្តីយោងទៅកាន់ផែនទីរុករកជាក់លាក់មួយដែលផ្ទុក regions និង agents។
            ផែនទីនឹងព្យាយាមភ្ជាប់ navigation meshes នៃ regions ដោយភាពជិតគ្នា។
            ផែនទីនឹងធ្វើសមកាលកម្ម regions និង agents រៀងរាល់ physics frame។
        - NavRegion RID
            សេចក្តីយោងទៅកាន់តំបន់រុករកជាក់លាក់មួយដែលអាចផ្ទុកទិន្នន័យ navigation mesh។
            តំបន់អាចត្រូវបានបើក / បិទ ឬការប្រើប្រាស់ត្រូវបានកំណត់ជាមួយ navigation layer bitmask។
        - NavLink RID
            សេចក្តីយោងទៅកាន់តំណរុករកជាក់លាក់មួយដែលភ្ជាប់ទីតាំង navigation mesh ពីរលើចម្ងាយតាមតម្រូវការ។
        - NavAgent RID
            សេចក្តីយោងទៅកាន់ភ្នាក់ងារគេចវេះជាក់លាក់មួយ។
            ការគេចវេះត្រូវបានកំណត់ដោយតម្លៃកាំ (radius)។
        - NavObstacle RID
            សេចក្តីយោងទៅកាន់ឧបសគ្គគេចវេះជាក់លាក់មួយដែលប្រើដើម្បីប៉ះពាល់ និងកម្រិតល្បឿនគេចវេះរបស់ភ្នាក់ងារ។

Scene tree nodes ខាងក្រោមអាចប្រើជាជំនួយដើម្បីធ្វើការជាមួយ NavigationServer3D API។

- :ref:`NavigationRegion3D<class_NavigationRegion3D>` Node
    Node ដែលផ្ទុកធនធាន Navigation Mesh ដែលកំណត់ navigation mesh សម្រាប់ NavigationServer3D។

    - តំបន់អាចត្រូវបានបើក / បិទ។
    - ការប្រើប្រាស់ក្នុងការរកផ្លូវអាចត្រូវបានកំណត់បន្ថែមតាមរយៈ bitmask ``navigation_layers``។
    - NavigationServer3D នឹងភ្ជាប់ navigation meshes នៃតំបន់ដោយភាពជិតគ្នាសម្រាប់ navigation mesh រួមបញ្ចូលគ្នា។

- :ref:`NavigationLink3D<class_NavigationLink3D>` Node
    Node ដែលភ្ជាប់ទីតាំងពីរនៅលើ navigation meshes លើចម្ងាយតាមតម្រូវការសម្រាប់ការរកផ្លូវ។

    - តំណអាចត្រូវបានបើក / បិទ។
    - តំណអាចត្រូវបានធ្វើឱ្យទៅតែមួយទិស ឬពីរទិស។
    - ការប្រើប្រាស់ក្នុងការរកផ្លូវអាចត្រូវបានកំណត់បន្ថែមតាមរយៈ bitmask ``navigation_layers``។

    តំណប្រាប់ការរកផ្លូវថាមានការតភ្ជាប់មួយ និងតម្លៃប៉ុន្មាន។ ការគ្រប់គ្រង និងចលនារបស់ភ្នាក់ងារពិតប្រាកដត្រូវកើតឡើងនៅក្នុងស្គ្រីបផ្ទាល់ខ្លួន។

-  :ref:`NavigationAgent3D<class_NavigationAgent3D>` Node
    Node ជំនួយដែលប្រើដើម្បីសម្រួលដល់ការហៅ NavigationServer3D API ទូទៅសម្រាប់ការរកផ្លូវ និងការគេចវេះ។
    ប្រើ Node នេះជាមួយមេ Node ដែលស្នងពី Node3D។

-  :ref:`NavigationObstacle3D<class_NavigationObstacle3D>` Node
    Node ដែលអាចត្រូវបានប្រើដើម្បីប៉ះពាល់ និងកម្រិតល្បឿនគេចវេះរបស់ភ្នាក់ងារដែលបានបើកការគេចវេះ។
    Node នេះ **មិន** ប៉ះពាល់ដល់ការរកផ្លូវរបស់ភ្នាក់ងារទេ។ អ្នកត្រូវផ្លាស់ប្តូរ navigation meshes សម្រាប់រឿងនោះជំនួសវិញ។

3D navigation meshes ត្រូវបានកំណត់ដោយធនធានដូចខាងក្រោម៖

- :ref:`NavigationMesh<class_NavigationMesh>` Resource
    ធនធានដែលផ្ទុកទិន្នន័យ 3D navigation mesh។
    វាផ្តល់ជម្រើស baking ធរណីមាត្រ 3D ដើម្បីកំណត់តំបន់រុករកនៅខាងក្នុង Editor ក៏ដូចជានៅពេលដំណើរការ។

    - NavigationRegion3D Node ប្រើធនធាននេះដើម្បីកំណត់តំបន់រុករករបស់វា។
    - NavigationServer3D ប្រើធនធាននេះដើម្បីធ្វើបច្ចុប្បន្នភាព navigation mesh នៃតំបន់នីមួយៗ។
    - GridMap Editor ប្រើធនធាននេះនៅពេលដែល navigation meshes ជាក់លាក់ត្រូវបានកំណត់សម្រាប់ក្រឡា grid នីមួយៗ។

.. seealso::

    អ្នកអាចមើលឃើញពីរបៀបដែលការរុករក 3D ដំណើរការជាក់ស្តែងដោយប្រើ
    `គម្រោងសាកល្បងការរុករក 3D <https://github.com/godotengine/godot-demo-projects/tree/master/3d/navigation>`__។

ការរៀបចំសម្រាប់ឈុតឆាក 3D
---------------------------

ជំហានខាងក្រោមបង្ហាញពីការរៀបចំជាមូលដ្ឋានសម្រាប់ការរុករកអប្បបរមាដែលអាចដំណើរការបាននៅក្នុង 3D។
វាប្រើ NavigationServer3D និង NavigationAgent3D សម្រាប់ចលនាផ្លូវ។

#. បន្ថែម Node NavigationRegion3D ទៅក្នុងឈុតឆាក។

#. ចុចលើ node តំបន់ ហើយបន្ថែម :ref:`NavigationMesh<class_NavigationMesh>` Resource ថ្មីមួយទៅ
   node តំបន់។

   .. image:: img/nav_3d_min_setup_step1.png

#. បន្ថែម node MeshInstance3D ថ្មីជាកូន (child) នៃ node តំបន់។

#. ជ្រើសរើស node MeshInstance3D ហើយបន្ថែម PlaneMesh ថ្មី រួចបង្កើនទំហំ xy ដល់ 10។

#. ជ្រើសរើស node តំបន់ម្តងទៀត ហើយចុចប៊ូតុង "Bake Navmesh" នៅលើរបារខាងលើ។

   .. image:: img/nav_3d_min_setup_step2.png

#. ឥឡូវនេះ navigation mesh ថ្លាមួយលេចឡើងដែលអណ្តែតនៅចម្ងាយបន្តិចពីលើ PlaneMesh។

   .. image:: img/nav_3d_min_setup_step3.png

#. បន្ថែម node CharacterBody3D នៅក្នុងឈុតឆាកជាមួយនឹងរូបរាងប៉ះទង្គិចជាមូលដ្ឋាន និង mesh ខ្លះសម្រាប់រូបភាព។

#. បន្ថែម node NavigationAgent3D នៅខាងក្រោម node តួអង្គ។

   .. image:: img/nav_3d_min_setup_step4.webp

#. បន្ថែមស្គ្រីបទៅ node CharacterBody3D ជាមួយនឹងខ្លឹមសារខាងក្រោម។ យើងប្រាកដថាកំណត់
   គោលដៅចលនាបន្ទាប់ពីឈុតឆាកបានផ្ទុកពេញលេញ ហើយ NavigationServer មានពេលធ្វើសមកាលកម្ម។
   ម្យ៉ាងទៀត បន្ថែម Camera3D និងពន្លឺ និងបរិយាកាសខ្លះដើម្បីមើលឃើញ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody3D

    var movement_speed: float = 2.0
    var movement_target_position: Vector3 = Vector3(-3.0,0.0,2.0)

    @onready var navigation_agent: NavigationAgent3D = $NavigationAgent3D

    func _ready():
        # These values need to be adjusted for the actor's speed
        # and the navigation layout.
        navigation_agent.path_desired_distance = 0.5
        navigation_agent.target_desired_distance = 0.5

        # Make sure to not await during _ready.
        actor_setup.call_deferred()

    func actor_setup():
        # Wait for the first physics frame so the NavigationServer can sync.
        await get_tree().physics_frame

        # Now that the navigation map is no longer empty, set the movement target.
        set_movement_target(movement_target_position)

    func set_movement_target(movement_target: Vector3):
        navigation_agent.set_target_position(movement_target)

    func _physics_process(delta):
        if navigation_agent.is_navigation_finished():
            return

        var current_agent_position: Vector3 = global_position
        var next_path_position: Vector3 = navigation_agent.get_next_path_position()

        velocity = current_agent_position.direction_to(next_path_position) * movement_speed
        move_and_slide()

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyCharacterBody3D : CharacterBody3D
    {
        private NavigationAgent3D _navigationAgent;

        private float _movementSpeed = 2.0f;
        private Vector3 _movementTargetPosition = new Vector3(-3.0f, 0.0f, 2.0f);

        public Vector3 MovementTarget
        {
            get { return _navigationAgent.TargetPosition; }
            set { _navigationAgent.TargetPosition = value; }
        }

        public override void _Ready()
        {
            base._Ready();

            _navigationAgent = GetNode<NavigationAgent3D>("NavigationAgent3D");

            // These values need to be adjusted for the actor's speed
            // and the navigation layout.
            _navigationAgent.PathDesiredDistance = 0.5f;
            _navigationAgent.TargetDesiredDistance = 0.5f;

            // Make sure to not await during _Ready.
            Callable.From(ActorSetup).CallDeferred();
        }

        public override void _PhysicsProcess(double delta)
        {
            base._PhysicsProcess(delta);

            if (_navigationAgent.IsNavigationFinished())
            {
                return;
            }

            Vector3 currentAgentPosition = GlobalTransform.Origin;
            Vector3 nextPathPosition = _navigationAgent.GetNextPathPosition();

            Velocity = currentAgentPosition.DirectionTo(nextPathPosition) * _movementSpeed;
            MoveAndSlide();
        }

        private async void ActorSetup()
        {
            // Wait for the first physics frame so the NavigationServer can sync.
            await ToSignal(GetTree(), SceneTree.SignalName.PhysicsFrame);

            // Now that the navigation map is no longer empty, set the movement target.
            MovementTarget = _movementTargetPosition;
        }
    }

.. note::

    នៅលើ frame ដំបូង ផែនទី NavigationServer មិនទាន់បានធ្វើសមកាលកម្មទិន្នន័យតំបន់ទេ ហើយរាល់សំណួររកផ្លូវនឹងត្រឡប់ទទេ។ រង់ចាំការធ្វើសមកាលកម្ម NavigationServer ដោយរង់ចាំមួយ frame នៅក្នុងស្គ្រីប។
