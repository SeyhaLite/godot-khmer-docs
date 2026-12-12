.. _doc_ray-casting:

ការបាញ់កាំរស្មី (Ray-casting)
=============================

សេចក្តីផ្តើម
------------

កិច្ចការទូទៅបំផុតមួយក្នុងការអភិវឌ្ឍន៍ហ្គេមគឺការបាញ់កាំរស្មី (ឬ
វត្ថុដែលមានរូបរាងផ្ទាល់ខ្លួន) ហើយពិនិត្យមើលថាតើវាប៉ះអ្វីខ្លះ។ នេះអនុញ្ញាតឱ្យមាន
ឥរិយាបថស្មុគស្មាញ AI ។ល។ កើតឡើង។ មេរៀននេះនឹងពន្យល់ពីរបៀប
ធ្វើដូចនេះនៅក្នុង 2D និង 3D។

Godot រក្សាទុកព័ត៌មានហ្គេមកម្រិតទាបទាំងអស់នៅក្នុង servers ខណៈដែល
scene គឺគ្រាន់តែជាផ្នែកខាងមុខ (frontend) ប៉ុណ្ណោះ។ ដូច្នេះ ការបាញ់កាំរស្មីជាទូទៅគឺជា
កិច្ចការកម្រិតទាប។ សម្រាប់ raycasts សាមញ្ញ nodes ដូចជា
:ref:`RayCast3D <class_RayCast3D>` និង :ref:`RayCast2D <class_RayCast2D>`
នឹងដំណើរការ ព្រោះវាបញ្ជូនលទ្ធផលនៃ raycast មកវិញរៀងរាល់ frame។

ទោះជាយ៉ាងណា ជាញឹកញាប់ ray-casting ចាំបាច់ត្រូវជាដំណើរការអន្តរកម្មជាងនេះ
ដូច្នេះវិធីធ្វើបែបនេះដោយកូដត្រូវតែមាន។

លំហ (Space)
-----------

នៅក្នុងពិភពរូបវិទ្យា Godot រក្សាទុកព័ត៌មានប៉ះទង្គិច និងរូបវិទ្យា
កម្រិតទាបទាំងអស់នៅក្នុង *លំហ (space)* មួយ។ លំហ 2d បច្ចុប្បន្ន (សម្រាប់រូបវិទ្យា 2D)
អាចទទួលបានដោយចូលទៅកាន់
:ref:`CanvasItem.get_world_2d().space <class_CanvasItem_method_get_world_2d>`។
សម្រាប់ 3D វាគឺ :ref:`Node3D.get_world_3d().space <class_Node3D_method_get_world_3d>`។

:ref:`RID <class_RID>` នៃលំហដែលទទួលបានអាចត្រូវបានប្រើនៅក្នុង
:ref:`PhysicsServer3D <class_PhysicsServer3D>` និង
:ref:`PhysicsServer2D <class_PhysicsServer2D>` រៀងគ្នាសម្រាប់ 3D និង 2D។

ការចូលប្រើលំហ
-------------

រូបវិទ្យារបស់ Godot ដំណើរការតាមលំនាំដើមនៅក្នុង thread ដូចគ្នានឹងតក្កវិជ្ជាហ្គេម ប៉ុន្តែអាច
ត្រូវបានកំណត់ឱ្យដំណើរការនៅលើ thread ដាច់ដោយឡែកដើម្បីធ្វើការកាន់តែមានប្រសិទ្ធភាព។ ដោយសារបញ្ហានេះ
ពេលវេលាតែមួយគត់ដែលការចូលប្រើលំហមានសុវត្ថិភាពគឺក្នុងអំឡុងពេល callback
:ref:`Node._physics_process() <class_Node_private_method__physics_process>`។
ការចូលប្រើវាពីខាងក្រៅអនុគមន៍នេះអាចបណ្តាលឱ្យមានកំហុស
ដោយសារលំហត្រូវបាន *ចាក់សោ (locked)*។

ដើម្បីអនុវត្តសំណួរ (queries) ទៅក្នុងលំហរូបវិទ្យា ត្រូវតែប្រើ
:ref:`PhysicsDirectSpaceState2D <class_PhysicsDirectSpaceState2D>`
និង :ref:`PhysicsDirectSpaceState3D <class_PhysicsDirectSpaceState3D>`។

ប្រើកូដខាងក្រោមក្នុង 2D៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _physics_process(delta):
        var space_rid = get_world_2d().space
        var space_state = PhysicsServer2D.space_get_direct_state(space_rid)

 .. code-tab:: csharp

    public override void _PhysicsProcess(double delta)
    {
        var spaceRid = GetWorld2D().Space;
        var spaceState = PhysicsServer2D.SpaceGetDirectState(spaceRid);
    }

ឬដោយផ្ទាល់ជាងនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _physics_process(delta):
        var space_state = get_world_2d().direct_space_state

 .. code-tab:: csharp

    public override void _PhysicsProcess(double delta)
    {
        var spaceState = GetWorld2D().DirectSpaceState;
    }

និងក្នុង 3D៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _physics_process(delta):
        var space_state = get_world_3d().direct_space_state

 .. code-tab:: csharp

    public override void _PhysicsProcess(double delta)
    {
        var spaceState = GetWorld3D().DirectSpaceState;
    }

សំណួរ Raycast (Raycast query)
------------------------------

សម្រាប់ការអនុវត្តសំណួរ raycast 2D វិធីសាស្ត្រ
:ref:`PhysicsDirectSpaceState2D.intersect_ray() <class_PhysicsDirectSpaceState2D_method_intersect_ray>`
អាចត្រូវបានប្រើ។ ឧទាហរណ៍៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _physics_process(delta):
        var space_state = get_world_2d().direct_space_state
        # use global coordinates, not local to node
        var query = PhysicsRayQueryParameters2D.create(Vector2(0, 0), Vector2(50, 100))
        var result = space_state.intersect_ray(query)

 .. code-tab:: csharp

    public override void _PhysicsProcess(double delta)
    {
        var spaceState = GetWorld2D().DirectSpaceState;
        // use global coordinates, not local to node
        var query = PhysicsRayQueryParameters2D.Create(Vector2.Zero, new Vector2(50, 100));
        var result = spaceState.IntersectRay(query);
    }

លទ្ធផលគឺជា dictionary។ ប្រសិនបើកាំរស្មីមិនបានប៉ះអ្វីទេ dictionary នឹង
ទទេ។ ប្រសិនបើវាបានប៉ះអ្វីមួយ វានឹងមានព័ត៌មានអំពីការប៉ះទង្គិច៖

.. tabs::
 .. code-tab:: gdscript GDScript

        if result:
            print("Hit at point: ", result.position)

 .. code-tab:: csharp

        if (result.Count > 0)
        {
            GD.Print("Hit at point: ", result["position"]);
        }

Dictionary ``result`` នៅពេលការប៉ះទង្គិចកើតឡើងមានទិន្នន័យដូចខាងក្រោម៖

::

    {
       position: Vector2 # point in world space for collision
       normal: Vector2 # normal in world space for collision
       collider: Object # Object collided or null (if unassociated)
       collider_id: ObjectID # Object it collided against
       rid: RID # RID it collided against
       shape: int # shape index of collider
       metadata: Variant() # metadata of collider
    }

ទិន្នន័យគឺស្រដៀងគ្នានៅក្នុងលំហ 3D ដោយប្រើកូអរដោនេ Vector3។ ចំណាំថាដើម្បីបើកការប៉ះទង្គិច
ជាមួយ Area3D ប៉ារ៉ាម៉ែត្រប៊ូលីន ``collide_with_areas`` ត្រូវតែកំណត់ទៅ ``true``។

.. tabs::
 .. code-tab:: gdscript GDScript

        const RAY_LENGTH = 1000

        func _physics_process(delta):
            var space_state = get_world_3d().direct_space_state
            var cam = $Camera3D
            var mousepos = get_viewport().get_mouse_position()

            var origin = cam.project_ray_origin(mousepos)
            var end = origin + cam.project_ray_normal(mousepos) * RAY_LENGTH
            var query = PhysicsRayQueryParameters3D.create(origin, end)
            query.collide_with_areas = true

            var result = space_state.intersect_ray(query)

 .. code-tab:: csharp

    private const int RayLength = 1000;

    public override void _PhysicsProcess(double delta)
    {
        var spaceState = GetWorld3D().DirectSpaceState;
        var cam = GetNode<Camera3D>("Camera3D");
        var mousePos = GetViewport().GetMousePosition();

        var origin = cam.ProjectRayOrigin(mousePos);
        var end = origin + cam.ProjectRayNormal(mousePos) * RayLength;
        var query = PhysicsRayQueryParameters3D.Create(origin, end);
        query.CollideWithAreas = true;

        var result = spaceState.IntersectRay(query);
    }

ករណីលើកលែងការប៉ះទង្គិច (Collision exceptions)
----------------------------------------------

ករណីប្រើប្រាស់ទូទៅសម្រាប់ការបាញ់កាំរស្មីគឺដើម្បីឱ្យតួអង្គប្រមូលទិន្នន័យ
អំពីពិភពលោកជុំវិញខ្លួន។ បញ្ហាមួយជាមួយនេះគឺថាតួអង្គដដែលនោះ
មាន collider ដូច្នេះកាំរស្មីនឹងចាប់បានតែ collider របស់ parent របស់វាប៉ុណ្ណោះ
ដូចបង្ហាញក្នុងរូបភាពខាងក្រោម៖

.. image:: img/raycast_falsepositive.webp

ដើម្បីជៀសវាងការប៉ះទង្គិចខ្លួនឯង (self-intersection) វត្ថុប៉ារ៉ាម៉ែត្រ ``intersect_ray()`` អាចទទួលយក
array នៃករណីលើកលែងតាមរយៈលក្ខណៈសម្បត្តិ ``exclude`` របស់វា។ នេះគឺជាឧទាហរណ៍នៃរបៀបប្រើប្រាស់វា
ពី CharacterBody2D ឬ collision object node ផ្សេងទៀត៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    func _physics_process(delta):
        var space_state = get_world_2d().direct_space_state
        var query = PhysicsRayQueryParameters2D.create(global_position, player_position)
        query.exclude = [self]
        var result = space_state.intersect_ray(query)

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        public override void _PhysicsProcess(double delta)
        {
            var spaceState = GetWorld2D().DirectSpaceState;
            var query = PhysicsRayQueryParameters2D.Create(globalPosition, playerPosition);
            query.Exclude = [GetRid()];
            var result = spaceState.IntersectRay(query);
        }
    }

Array នៃករណីលើកលែងអាចផ្ទុក objects ឬ RIDs។

Collision Mask
--------------

ខណៈពេលដែលវិធីសាស្ត្រករណីលើកលែងដំណើរការល្អសម្រាប់ការដក parent body ចេញ វាក្លាយជា
មិនងាយស្រួលខ្លាំងប្រសិនបើអ្នកត្រូវការបញ្ជីករណីលើកលែងធំ និង/ឬ ថាមវន្ត។ ក្នុង
ករណីនេះ វាមានប្រសិទ្ធភាពជាងច្រើនក្នុងការប្រើប្រព័ន្ធ collision layer/mask។

វត្ថុប៉ារ៉ាម៉ែត្រ ``intersect_ray()`` ក៏អាចត្រូវបានផ្គត់ផ្គង់នូវ collision mask ផងដែរ។
ឧទាហរណ៍ ដើម្បីប្រើ mask ដូចគ្នានឹង parent body សូមប្រើអថេរសមាជិក ``collision_mask``។
Array នៃករណីលើកលែងអាចត្រូវបានផ្គត់ផ្គង់ជា argument ចុងក្រោយផងដែរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    func _physics_process(delta):
        var space_state = get_world_2d().direct_space_state
        var query = PhysicsRayQueryParameters2D.create(global_position, target_position,
            collision_mask, [self])
        var result = space_state.intersect_ray(query)

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        public override void _PhysicsProcess(double delta)
        {
            var spaceState = GetWorld2D().DirectSpaceState;
            var query = PhysicsRayQueryParameters2D.Create(globalPosition, targetPosition,
                CollisionMask, [GetRid()]);
            var result = spaceState.IntersectRay(query);
        }
    }

សូមមើល :ref:`doc_physics_introduction_collision_layer_code_example` សម្រាប់ព័ត៌មានលម្អិតអំពីរបៀបកំណត់ collision mask។

ការបាញ់កាំរស្មី 3D ពីអេក្រង់
----------------------------

ការបាញ់កាំរស្មីពីអេក្រង់ទៅកាន់លំហរូបវិទ្យា 3D មានប្រយោជន៍សម្រាប់ការជ្រើសរើសវត្ថុ (object picking)។
មិនមានតម្រូវការច្រើនក្នុងការធ្វើបែបនេះទេ ព្រោះ :ref:`CollisionObject3D <class_CollisionObject3D>`
មាន signal "input_event" ដែលនឹងប្រាប់អ្នកនៅពេលវាត្រូវបានចុច
ប៉ុន្តែក្នុងករណីដែលមានបំណងចង់ធ្វើវាដោយដៃ នេះគឺជារបៀបធ្វើ។

ដើម្បីបាញ់កាំរស្មីពីអេក្រង់ អ្នកត្រូវការ node :ref:`Camera3D <class_Camera3D>`។
``Camera3D`` អាចស្ថិតនៅក្នុង projection modes ពីរ៖ perspective និង
orthogonal។ ដោយសារបញ្ហានេះ ទាំងចំណុចចាប់ផ្តើម (origin) និងទិសដៅនៃកាំរស្មីត្រូវតែ
ទទួលបាន។ នេះគឺដោយសារ ``origin`` ផ្លាស់ប្តូរនៅក្នុង orthogonal mode ខណៈដែល
``normal`` ផ្លាស់ប្តូរនៅក្នុង perspective mode៖

.. image:: img/raycast_projection.png

ដើម្បីទទួលបានវាដោយប្រើកាមេរ៉ា កូដខាងក្រោមអាចត្រូវបានប្រើ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    const RAY_LENGTH = 1000.0

    func _input(event):
        if event is InputEventMouseButton and event.pressed and event.button_index == 1:
            var camera3d = $Camera3D
            var from = camera3d.project_ray_origin(event.position)
            var to = from + camera3d.project_ray_normal(event.position) * RAY_LENGTH

 .. code-tab:: csharp

    private const float RayLength = 1000.0f;

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventMouseButton eventMouseButton && eventMouseButton.Pressed && eventMouseButton.ButtonIndex == MouseButton.Left)
        {
            var camera3D = GetNode<Camera3D>("Camera3D");
            var from = camera3D.ProjectRayOrigin(eventMouseButton.Position);
            var to = from + camera3D.ProjectRayNormal(eventMouseButton.Position) * RayLength;
        }
    }

ចងចាំថាក្នុងអំឡុងពេល ``_input()`` លំហអាចត្រូវបានចាក់សោ ដូច្នេះនៅក្នុងការអនុវត្ត
សំណួរនេះគួរតែត្រូវបានដំណើរការនៅក្នុង ``_physics_process()``។
