.. _doc_navigation_overview_2d:

ទិដ្ឋភាពទូទៅនៃការរុករក 2D
==========================

Godot ផ្តល់នូវវត្ថុ ថ្នាក់ (classes) និង servers ជាច្រើនដើម្បីជួយសម្រួលដល់ការរុករកផ្អែកលើ grid ឬ mesh និងការរកផ្លូវសម្រាប់ហ្គេម 2D និង 3D។
ផ្នែកខាងក្រោមផ្តល់នូវទិដ្ឋភាពទូទៅរហ័សអំពីវត្ថុដែលទាក់ទងនឹងការរុករកទាំងអស់ដែលមាននៅក្នុង Godot សម្រាប់ឈុតឆាក 2D និងការប្រើប្រាស់ចម្បងរបស់ពួកវា។

Godot ផ្តល់នូវវត្ថុ និងថ្នាក់ដូចខាងក្រោមសម្រាប់ការរុករក 2D៖

- :ref:`Astar2D<class_Astar2D>`
    វត្ថុ ``Astar2D`` ផ្តល់ជម្រើសមួយដើម្បីរកផ្លូវខ្លីបំផុតនៅក្នុងក្រាហ្វនៃ **ចំណុច (points)** ដែលមានទម្ងន់។

    ថ្នាក់ AStar2D គឺសមស្របបំផុតសម្រាប់ការលេងហ្គេម 2D ផ្អែកលើក្រឡា (cell-based) ដែលមិនតម្រូវឱ្យតួអង្គទៅដល់ទីតាំងណាមួយដែលអាចធ្វើទៅបាននៅក្នុងតំបន់មួយនោះទេ ប៉ុន្តែទៅដល់តែទីតាំងជាក់លាក់ដែលបានកំណត់ជាមុនប៉ុណ្ណោះ។

- :ref:`AstarGrid2D<class_AstarGrid2D>`
    ``AstarGrid2D`` គឺជាប្រភេទមួយនៃ AStar2D ដែលមានឯកទេសសម្រាប់ 2D grids ដោយផ្នែក។

    AstarGrid2D គឺងាយស្រួលប្រើជាងនៅពេលដែលអាចអនុវត្តបាន ព្រោះវាមិនតម្រូវឱ្យអ្នកបង្កើតចំណុចដោយដៃ និងភ្ជាប់ពួកវាជាមួយគ្នាទេ។

- :ref:`NavigationServer2D<class_NavigationServer2D>`
    ``NavigationServer2D`` ផ្តល់នូវ server API ដ៏មានអានុភាពដើម្បីរកផ្លូវខ្លីបំផុតរវាងទីតាំងពីរនៅលើតំបន់ដែលកំណត់ដោយ navigation mesh។

    NavigationServer គឺសមស្របបំផុតសម្រាប់ការលេងហ្គេម 2D ពេលវេលាជាក់ស្តែង ដែលតម្រូវឱ្យតួអង្គទៅដល់ទីតាំងណាមួយដែលអាចធ្វើទៅបាននៅក្នុងតំបន់ដែលកំណត់ដោយ navigation mesh។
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
            ការគេចវេះត្រូវបានបញ្ជាក់ដោយតម្លៃកាំ (radius)។
        - NavObstacle RID
            សេចក្តីយោងទៅកាន់ឧបសគ្គគេចវេះជាក់លាក់មួយដែលប្រើដើម្បីប៉ះពាល់ និងកម្រិតល្បឿនគេចវេះរបស់ភ្នាក់ងារ។

Scene tree nodes ខាងក្រោមអាចប្រើជាជំនួយដើម្បីធ្វើការជាមួយ NavigationServer2D API។

- :ref:`NavigationRegion2D<class_NavigationRegion2D>` Node
    Node ដែលផ្ទុកធនធាន NavigationPolygon ដែលកំណត់ navigation mesh សម្រាប់ NavigationServer2D។

    - តំបន់អាចត្រូវបានបើក / បិទ។
    - ការប្រើប្រាស់ក្នុងការរកផ្លូវអាចត្រូវបានកំណត់បន្ថែមតាមរយៈ bitmask ``navigation_layers``។
    - NavigationServer2D នឹងភ្ជាប់ navigation meshes នៃតំបន់ដោយភាពជិតគ្នាសម្រាប់ navigation mesh រួមបញ្ចូលគ្នា។

- :ref:`NavigationLink2D<class_NavigationLink2D>` Node
    Node ដែលភ្ជាប់ទីតាំងពីរនៅលើ navigation meshes លើចម្ងាយតាមតម្រូវការសម្រាប់ការរកផ្លូវ។

    - តំណអាចត្រូវបានបើក / បិទ។
    - តំណអាចត្រូវបានធ្វើឱ្យទៅតែមួយទិស ឬពីរទិស។
    - ការប្រើប្រាស់ក្នុងការរកផ្លូវអាចត្រូវបានកំណត់បន្ថែមតាមរយៈ bitmask ``navigation_layers``។

    តំណប្រាប់ការរកផ្លូវថាមានការតភ្ជាប់មួយ និងតម្លៃប៉ុន្មាន។ ការគ្រប់គ្រង និងចលនារបស់ភ្នាក់ងារពិតប្រាកដត្រូវកើតឡើងនៅក្នុងស្គ្រីបផ្ទាល់ខ្លួន។

-  :ref:`NavigationAgent2D<class_NavigationAgent2D>` Node
    Node ជំនួយដែលប្រើដើម្បីសម្រួលដល់ការហៅ NavigationServer2D API ទូទៅសម្រាប់ការរកផ្លូវ និងការគេចវេះ។
    ប្រើ Node នេះជាមួយមេ Node ដែលស្នងពី Node2D។

-  :ref:`NavigationObstacle2D<class_NavigationObstacle2D>` Node
    Node ដែលអាចត្រូវបានប្រើដើម្បីប៉ះពាល់ និងកម្រិតល្បឿនគេចវេះរបស់ភ្នាក់ងារដែលបានបើកការគេចវេះ។
    Node នេះ **មិន** ប៉ះពាល់ដល់ការរកផ្លូវរបស់ភ្នាក់ងារទេ។ អ្នកត្រូវផ្លាស់ប្តូរ navigation meshes សម្រាប់រឿងនោះជំនួសវិញ។

2D navigation meshes ត្រូវបានកំណត់ដោយធនធានដូចខាងក្រោម៖

- :ref:`NavigationPolygon<class_NavigationPolygon>` Resource
    ធនធានដែលផ្ទុកទិន្នន័យ 2D navigation mesh។
    វាផ្តល់ឧបករណ៍គូរពហុកោណដើម្បីអនុញ្ញាតឱ្យកំណត់តំបន់រុករកនៅខាងក្នុង Editor ក៏ដូចជានៅពេលដំណើរការ។

    - NavigationRegion2D Node ប្រើធនធាននេះដើម្បីកំណត់តំបន់រុករករបស់វា។
    - NavigationServer2D ប្រើធនធាននេះដើម្បីធ្វើបច្ចុប្បន្នភាព navigation mesh នៃតំបន់នីមួយៗ។
    - TileSet Editor បង្កើត និងប្រើធនធាននេះនៅខាងក្នុងនៅពេលកំណត់តំបន់រុករក tile។

.. seealso::

    អ្នកអាចមើលឃើញពីរបៀបដែលការរុករក 2D ដំណើរការជាក់ស្តែងដោយប្រើគម្រោងសាកល្បង
    `2D Navigation Polygon <https://github.com/godotengine/godot-demo-projects/tree/master/2d/navigation>`__
    និង `Grid-based Navigation with AStarGrid2D <https://github.com/godotengine/godot-demo-projects/tree/master/2d/navigation_astar>`__។

ការរៀបចំសម្រាប់ឈុតឆាក 2D
---------------------------

ជំហានខាងក្រោមបង្ហាញពីការរៀបចំជាមូលដ្ឋានសម្រាប់ការរុករកអប្បបរមាដែលអាចដំណើរការបាននៅក្នុង 2D។
វាប្រើ NavigationServer2D និង NavigationAgent2D សម្រាប់ចលនាផ្លូវ។

#. បន្ថែម Node NavigationRegion2D ទៅក្នុងឈុតឆាក។

#. ចុចលើ node តំបន់ ហើយបន្ថែម NavigationPolygon Resource ថ្មីមួយទៅ node តំបន់។

   .. image:: img/nav_2d_min_setup_step1.png

#. កំណត់តំបន់រុករកដែលអាចផ្លាស់ទីបានជាមួយឧបករណ៍គូរ NavigationPolygon។ បន្ទាប់មកចុច
   ប៊ូតុង :button:`Bake NavigationPolygon` នៅលើរបារឧបករណ៍។

   .. image:: img/nav_2d_min_setup_step2.png

   .. note::

        Navigation mesh កំណត់តំបន់ដែលតួអង្គអាចឈរ និងផ្លាស់ទីដោយចំណុចកណ្តាលរបស់វា។
        ទុកចន្លោះឱ្យបានគ្រប់គ្រាន់រវាងគែម navigation polygon និងវត្ថុប៉ះទង្គិច ដើម្បីកុំឱ្យតួអង្គដែលដើរតាមផ្លូវជាប់គាំងម្តងហើយម្តងទៀតលើការប៉ះទង្គិច។

#. បន្ថែម node CharacterBody2D នៅក្នុងឈុតឆាកជាមួយនឹងរូបរាងប៉ះទង្គិចជាមូលដ្ឋាន និង sprite ឬ mesh
   សម្រាប់រូបភាព។

#. បន្ថែម node NavigationAgent2D នៅខាងក្រោម node តួអង្គ។

   .. image:: img/nav_2d_min_setup_step3.webp

#. បន្ថែមស្គ្រីបខាងក្រោមទៅ node CharacterBody2D។ យើងប្រាកដថាកំណត់គោលដៅចលនា
   បន្ទាប់ពីឈុតឆាកបានផ្ទុកពេញលេញ ហើយ NavigationServer មានពេលធ្វើសមកាលកម្ម។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var movement_speed: float = 200.0
    var movement_target_position: Vector2 = Vector2(60.0,180.0)

    @onready var navigation_agent: NavigationAgent2D = $NavigationAgent2D

    func _ready():
        # These values need to be adjusted for the actor's speed
        # and the navigation layout.
        navigation_agent.path_desired_distance = 4.0
        navigation_agent.target_desired_distance = 4.0

        # Make sure to not await during _ready.
        actor_setup.call_deferred()

    func actor_setup():
        # Wait for the first physics frame so the NavigationServer can sync.
        await get_tree().physics_frame

        # Now that the navigation map is no longer empty, set the movement target.
        set_movement_target(movement_target_position)

    func set_movement_target(movement_target: Vector2):
        navigation_agent.target_position = movement_target

    func _physics_process(delta):
        if navigation_agent.is_navigation_finished():
            return

        var current_agent_position: Vector2 = global_position
        var next_path_position: Vector2 = navigation_agent.get_next_path_position()

        velocity = current_agent_position.direction_to(next_path_position) * movement_speed
        move_and_slide()

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private NavigationAgent2D _navigationAgent;

        private float _movementSpeed = 200.0f;
        private Vector2 _movementTargetPosition = new Vector2(70.0f, 226.0f);

        public Vector2 MovementTarget
        {
            get { return _navigationAgent.TargetPosition; }
            set { _navigationAgent.TargetPosition = value; }
        }

        public override void _Ready()
        {
            base._Ready();

            _navigationAgent = GetNode<NavigationAgent2D>("NavigationAgent2D");

            // These values need to be adjusted for the actor's speed
            // and the navigation layout.
            _navigationAgent.PathDesiredDistance = 4.0f;
            _navigationAgent.TargetDesiredDistance = 4.0f;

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

            Vector2 currentAgentPosition = GlobalTransform.Origin;
            Vector2 nextPathPosition = _navigationAgent.GetNextPathPosition();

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
