.. _doc_using_servers:

ការបង្កើនប្រសិទ្ធភាពដោយប្រើ Servers
===================================

ម៉ាស៊ីនហ្គេមដូចជា Godot ផ្តល់នូវភាពងាយស្រួលប្រើប្រាស់កាន់តែច្រើន ដោយសាររចនាសម្ព័ន្ធ
និងមុខងារកម្រិតខ្ពស់របស់ពួកវា។ ភាគច្រើននៃពួកវាត្រូវបានចូលប្រើ និងប្រើប្រាស់តាមរយៈ
:ref:`scene system <doc_scene_tree>`។ ការប្រើប្រាស់ nodes និង resources ជួយសម្រួល
ការរៀបចំគម្រោង និងការគ្រប់គ្រង asset នៅក្នុងហ្គេមស្មុគស្មាញ។

មានគុណវិបត្តិជាច្រើនចំពោះរឿងនេះ៖

- មានស្រទាប់ភាពស្មុគស្មាញបន្ថែមមួយ។
- ប្រសិទ្ធភាពដំណើរការទាបជាងនៅពេលប្រើ APIs សាមញ្ញដោយផ្ទាល់។
- វាមិនអាចទៅរួចទេក្នុងការ :ref:`ប្រើប្រាស់ threads ច្រើន <doc_using_multiple_threads>`
  ដើម្បីគ្រប់គ្រងពួកវា។
- ត្រូវការអង្គចងចាំច្រើនជាងមុន។

ក្នុងករណីភាគច្រើន នេះមិនមែនជាបញ្ហាពិតប្រាកដទេ។ Godot ត្រូវបានបង្កើនប្រសិទ្ធភាពយ៉ាងល្អ ហើយប្រតិបត្តិការ
ភាគច្រើនត្រូវបានគ្រប់គ្រងដោយ signals ដែលមានន័យថាមិនចាំបាច់មានការ polling ទេ។ ទោះជាយ៉ាងណា
ពេលខ្លះ យើងចង់ទាញយកប្រសិទ្ធភាពដំណើរការល្អប្រសើរជាងមុនពីផ្នែករឹង នៅពេលដែលផ្លូវ
បង្កើនប្រសិទ្ធភាពផ្សេងទៀតត្រូវបានប្រើប្រាស់អស់ហើយ។ ឧទាហរណ៍ ការដោះស្រាយជាមួយ instances
រាប់ម៉ឺនសម្រាប់អ្វីមួយដែលត្រូវការដំណើរការរៀងរាល់ frame អាចជា bottleneck មួយ។

ស្ថានភាពប្រភេទនេះធ្វើឱ្យអ្នកសរសេរកម្មវិធីសោកស្តាយដែលពួកគេកំពុងប្រើម៉ាស៊ីនហ្គេម ហើយ
ប្រាថ្នាថាពួកគេអាចត្រឡប់ទៅរកការអនុវត្តកូដហ្គេមកម្រិតទាបដែលសរសេរដោយដៃជាងនេះ។

ទោះជាយ៉ាងណា Godot ត្រូវបានរចនាឡើងដើម្បីដោះស្រាយបញ្ហានេះ។

.. seealso::

    អ្នកអាចមើលពីរបៀបដែលការប្រើប្រាស់ servers កម្រិតទាបដំណើរការក្នុងការអនុវត្តជាក់ស្តែង ដោយប្រើប្រាស់
    `គម្រោងគំរូ Bullet Shower <https://github.com/godotengine/godot-demo-projects/tree/master/2d/bullet_shower>`__។

Servers
-------

ការសម្រេចចិត្តរចនាដ៏គួរឱ្យចាប់អារម្មណ៍បំផុតមួយសម្រាប់ Godot គឺការពិតដែលថា
scene system ទាំងមូលគឺ *ជាជម្រើស*។ ខណៈពេលដែលមិនអាច compile វាចេញបាន វា
អាចត្រូវបានរំលងទាំងស្រុង។

នៅត្រង់ស្នូល Godot ប្រើប្រាស់គោលគំនិតនៃ Servers។ ពួកវាគឺជា APIs កម្រិតទាបដើម្បី
គ្រប់គ្រង rendering, physics, សំឡេង ។ល។ Scene system ត្រូវបានបង្កើតឡើងនៅលើពួកវា
ហើយប្រើប្រាស់ពួកវាដោយផ្ទាល់។ Servers ទូទៅបំផុតគឺ៖

* :ref:`class_RenderingServer`: គ្រប់គ្រងអ្វីៗទាំងអស់ដែលទាក់ទងនឹងក្រាហ្វិក។
* :ref:`class_PhysicsServer3D`: គ្រប់គ្រងអ្វីៗទាំងអស់ដែលទាក់ទងនឹងរូបវិទ្យា 3D។
* :ref:`class_PhysicsServer2D`: គ្រប់គ្រងអ្វីៗទាំងអស់ដែលទាក់ទងនឹងរូបវិទ្យា 2D។
* :ref:`class_AudioServer`: គ្រប់គ្រងអ្វីៗទាំងអស់ដែលទាក់ទងនឹងសំឡេង។

ស្វែងយល់ពី APIs របស់ពួកវា ហើយអ្នកនឹងដឹងថាអនុគមន៍ទាំងអស់ដែលបានផ្តល់ឱ្យគឺជា
ការអនុវត្តកម្រិតទាបនៃអ្វីៗទាំងអស់ដែល Godot អនុញ្ញាតឱ្យអ្នកធ្វើដោយប្រើ nodes។

RIDs
----

គន្លឹះក្នុងការប្រើប្រាស់ servers គឺការយល់ដឹងពីវត្ថុ Resource ID (:ref:`RID <class_RID>`)។
ទាំងនេះគឺជា opaque handles ទៅកាន់ការអនុវត្ត server។ ពួកវាត្រូវបាន
បម្រុងទុក និងដោះលែងដោយដៃ។ ស្ទើរតែគ្រប់អនុគមន៍នៅក្នុង servers ទាមទារ RIDs
ដើម្បីចូលប្រើ resource ពិតប្រាកដ។

Godot nodes និង resources ភាគច្រើនមានផ្ទុក RIDs ទាំងនេះពី servers នៅខាងក្នុង
ហើយពួកវាអាចទទួលបានជាមួយនឹងអនុគមន៍ផ្សេងៗគ្នា។ តាមពិត អ្វីក៏ដោយដែល
ទទួលមរតកពី :ref:`Resource <class_Resource>` អាចត្រូវបាន cast ដោយផ្ទាល់ទៅជា RID។ ទោះជាយ៉ាងណា
មិនមែន resources ទាំងអស់សុទ្ធតែមាន RID នោះទេ៖ ក្នុងករណីបែបនេះ RID នឹងទទេ។ បន្ទាប់មក
resource អាចត្រូវបានបញ្ជូនទៅ server APIs ជា RID។

.. warning::

    Resources ត្រូវបានរាប់ reference (reference-counted, សូមមើល :ref:`RefCounted <class_RefCounted>`)
    ហើយ references ទៅកាន់ RID របស់ resource *មិន* ត្រូវបានរាប់បញ្ចូលនៅពេលកំណត់ថាតើ
    resource នៅតែត្រូវបានប្រើប្រាស់ឬអត់នោះទេ។ សូមប្រាកដថាត្រូវ **រក្សា reference** ទៅកាន់ resource
    នៅខាងក្រៅ server។ បើមិនដូច្នោះទេ ទាំង resource និង RID របស់វានឹងត្រូវបានលុបចោល។

សម្រាប់ nodes មានអនុគមន៍ជាច្រើនដែលអាចប្រើបាន៖

- សម្រាប់ CanvasItem វិធីសាស្ត្រ :ref:`CanvasItem.get_canvas_item() <class_CanvasItem_method_get_canvas_item>`
  នឹងត្រឡប់ canvas item RID នៅក្នុង server។
- សម្រាប់ CanvasLayer វិធីសាស្ត្រ :ref:`CanvasLayer.get_canvas() <class_CanvasLayer_method_get_canvas>`
  នឹងត្រឡប់ canvas RID នៅក្នុង server។
- សម្រាប់ Viewport វិធីសាស្ត្រ :ref:`Viewport.get_viewport_rid() <class_Viewport_method_get_viewport_rid>`
  នឹងត្រឡប់ viewport RID នៅក្នុង server។
- សម្រាប់ 2D resource :ref:`class_World2D` (អាចទទួលបាននៅក្នុង :ref:`class_Viewport`
  និង :ref:`CanvasItem <class_CanvasItem>` nodes)
  មានផ្ទុកអនុគមន៍ដើម្បីទទួលបាន *RenderingServer Canvas* និង *PhysicsServer2D Space*។ នេះ
  អនុញ្ញាតឱ្យបង្កើតវត្ថុ 2D ដោយផ្ទាល់ជាមួយ server API និងប្រើប្រាស់ពួកវា។
- សម្រាប់ 3D resource :ref:`class_World3D` (អាចទទួលបាននៅក្នុង :ref:`class_Viewport`
  និង :ref:`class_Node3D` nodes)
  មានផ្ទុកអនុគមន៍ដើម្បីទទួលបាន *RenderingServer Scenario* និង *PhysicsServer Space*។ នេះ
  អនុញ្ញាតឱ្យបង្កើតវត្ថុ 3D ដោយផ្ទាល់ជាមួយ server API និងប្រើប្រាស់ពួកវា។
- ថ្នាក់ :ref:`class_VisualInstance3D` អនុញ្ញាតឱ្យទទួលបាន scenario *instance* និង
  *instance base* តាមរយៈ :ref:`VisualInstance3D.get_instance() <class_VisualInstance3D_method_get_instance>`
  និង :ref:`VisualInstance3D.get_base() <class_VisualInstance3D_method_get_base>` រៀងៗខ្លួន។

សូមសាកល្បងស្វែងយល់ពី nodes និង resources ដែលអ្នកធ្លាប់ស្គាល់ ហើយស្វែងរកអនុគមន៍ដើម្បីទទួលបាន server *RIDs*។

វាមិនត្រូវបានណែនាំឱ្យគ្រប់គ្រង RIDs ពីវត្ថុដែលមាន node ភ្ជាប់មកជាមួយរួចហើយនោះទេ។ ជំនួសមកវិញ server
functions គួរតែត្រូវបានប្រើជានិច្ចសម្រាប់ការបង្កើត និងគ្រប់គ្រងវត្ថុថ្មីៗ និងការធ្វើអន្តរកម្មជាមួយវត្ថុដែលមានស្រាប់។

ការបង្កើត sprite មួយ
--------------------

នេះគឺជាឧទាហរណ៍នៃរបៀបបង្កើត sprite ពីក្នុងកូដ ហើយផ្លាស់ទីវាដោយប្រើ
:ref:`class_CanvasItem` API កម្រិតទាប។

.. note::

    នៅពេលបង្កើត canvas items ដោយប្រើ RenderingServer អ្នកគួរកំណត់ physics
    interpolation ឡើងវិញនៅលើ frame ដំបូងដោយប្រើ
    :ref:`RenderingServer.canvas_item_reset_physics_interpolation() <class_RenderingServer_method_canvas_item_reset_physics_interpolation>`។
    នេះធានាបាននូវការធ្វើសមកាលកម្មត្រឹមត្រូវរវាងប្រព័ន្ធ rendering និង physics។

    ប្រសិនបើមិនធ្វើដូច្នេះទេ canvas item អាចមើលទៅដូចជាលោតចូលភ្លាមៗ (teleport in) នៅពេល
    scene ត្រូវបានផ្ទុក ជំនួសឱ្យការបង្ហាញខ្លួនដោយផ្ទាល់នៅទីតាំងដែលបានគ្រោងទុក។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D


    # RenderingServer expects references to be kept around.
    var texture


    func _ready():
        # Create a canvas item, child of this node.
        var ci_rid = RenderingServer.canvas_item_create()
        # Make this node the parent.
        RenderingServer.canvas_item_set_parent(ci_rid, get_canvas_item())
        # Draw a texture on it.
        # Remember to keep this reference.
        texture = load("res://my_texture.png")
        # Add it, centered.
        RenderingServer.canvas_item_add_texture_rect(ci_rid, Rect2(-texture.get_size() / 2, texture.get_size()), texture)
        # Add the item, rotated 45 degrees and translated.
        var xform = Transform2D().rotated(deg_to_rad(45)).translated(Vector2(20, 30))
        RenderingServer.canvas_item_set_transform(ci_rid, xform)
        # Reset physics interpolation for this item.
        RenderingServer.canvas_item_reset_physics_interpolation(ci_rid)

 .. code-tab:: csharp

    public partial class MyNode2D : Node2D
    {
        // RenderingServer expects references to be kept around.
        private Texture2D _texture;

        public override void _Ready()
        {
            // Create a canvas item, child of this node.
            Rid ciRid = RenderingServer.CanvasItemCreate();
            // Make this node the parent.
            RenderingServer.CanvasItemSetParent(ciRid, GetCanvasItem());
            // Draw a texture on it.
            // Remember to keep this reference.
            _texture = ResourceLoader.Load<Texture2D>("res://my_texture.png");
            // Add it, centered.
            RenderingServer.CanvasItemAddTextureRect(ciRid, new Rect2(-_texture.GetSize() / 2, _texture.GetSize()), _texture.GetRid());
            // Add the item, rotated 45 degrees and translated.
            Transform2D xform = Transform2D.Identity.Rotated(Mathf.DegToRad(45)).Translated(new Vector2(20, 30));
            RenderingServer.CanvasItemSetTransform(ciRid, xform);
            // Reset physics interpolation for this item.
            RenderingServer.CanvasItemResetPhysicsInterpolation(ciRid);
        }
    }

Canvas Item API នៅក្នុង server អនុញ្ញាតឱ្យអ្នកបន្ថែម draw primitives ទៅវា។ នៅពេល
បន្ថែមរួចហើយ ពួកវាមិនអាចកែប្រែបានទេ។ Item ត្រូវតែសម្អាតចោល ហើយ primitives
ត្រូវបន្ថែមឡើងវិញ។ នេះមិនមែនជាករណីសម្រាប់ការកំណត់ transform នោះទេ ដែលអាចត្រូវបានធ្វើ
ច្រើនដងតាមដែលចង់បាន។

Primitives ត្រូវបានសម្អាតតាមវិធីនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    RenderingServer.canvas_item_clear(ci_rid)

 .. code-tab:: csharp

    RenderingServer.CanvasItemClear(ciRid);


ការបង្កើត Instance នៃ Mesh ទៅក្នុងលំហ 3D
----------------------------------------

3D APIs គឺខុសពី 2D APIs ដូច្នេះ instantiation API ត្រូវតែត្រូវបានប្រើ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node3D


    # RenderingServer expects references to be kept around.
    var mesh


    func _ready():
        # Create a visual instance (for 3D).
        var instance = RenderingServer.instance_create()
        # Set the scenario from the world. This ensures it
        # appears with the same objects as the scene.
        var scenario = get_world_3d().scenario
        RenderingServer.instance_set_scenario(instance, scenario)
        # Add a mesh to it.
        # Remember to keep this reference.
        mesh = load("res://my_mesh.obj")
        RenderingServer.instance_set_base(instance, mesh)
        # Move the mesh around.
        var xform = Transform3D(Basis(), Vector3(2, 3, 0))
        RenderingServer.instance_set_transform(instance, xform)

 .. code-tab:: csharp

    public partial class MyNode3D : Node3D
    {
        // RenderingServer expects references to be kept around.
        private Mesh _mesh;

        public override void _Ready()
        {
            // Create a visual instance (for 3D).
            Rid instance = RenderingServer.InstanceCreate();
            // Set the scenario from the world. This ensures it
            // appears with the same objects as the scene.
            Rid scenario = GetWorld3D().Scenario;
            RenderingServer.InstanceSetScenario(instance, scenario);
            // Add a mesh to it.
            // Remember to keep this reference.
            _mesh = ResourceLoader.Load<Mesh>("res://my_mesh.obj");
            RenderingServer.InstanceSetBase(instance, _mesh.GetRid());
            // Move the mesh around.
            Transform3D xform = new Transform3D(Basis.Identity, new Vector3(2, 3, 0));
            RenderingServer.InstanceSetTransform(instance, xform);
        }
    }

ការបង្កើត 2D RigidBody និងការផ្លាស់ទី sprite ជាមួយវា
-----------------------------------------------------

កូដនេះបង្កើត :ref:`class_RigidBody2D` ដោយប្រើ :ref:`class_PhysicsServer2D` API
ហើយផ្លាស់ទី :ref:`class_CanvasItem` នៅពេល body ផ្លាស់ទី។

.. tabs::
 .. code-tab:: gdscript GDScript

    # PhysicsServer2D expects references to be kept around.
    var body
    var shape


    func _body_moved(state, index):
        # Created your own canvas item; use it here.
        # `ci_rid` from the sprite example above needs to be moved to a
        # member variable (instead of within `_ready()`) so it can be referenced here.
        RenderingServer.canvas_item_set_transform(ci_rid, state.transform)


    func _ready():
        # Create the body.
        body = PhysicsServer2D.body_create()
        PhysicsServer2D.body_set_mode(body, PhysicsServer2D.BODY_MODE_RIGID)
        # Add a shape.
        shape = PhysicsServer2D.rectangle_shape_create()
        # Set rectangle extents.
        PhysicsServer2D.shape_set_data(shape, Vector2(10, 10))
        # Make sure to keep the shape reference!
        PhysicsServer2D.body_add_shape(body, shape)
        # Set space, so it collides in the same space as current scene.
        PhysicsServer2D.body_set_space(body, get_world_2d().space)
        # Move initial position.
        PhysicsServer2D.body_set_state(body, PhysicsServer2D.BODY_STATE_TRANSFORM, Transform2D(0, Vector2(10, 20)))
        # Add the transform callback, when body moves
        # The last parameter is optional, can be used as index
        # if you have many bodies and a single callback.
        PhysicsServer2D.body_set_force_integration_callback(body, self, "_body_moved", 0)

        # Also create a sprite using RenderingServer here.
        # See the section above on creating a sprite.
        # ...

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private Rid _canvasItem;

        private void BodyMoved(PhysicsDirectBodyState2D state, int index)
        {
            // Created your own canvas item; use it here.
            // `ciRid` from the sprite example above needs to be moved to a
            // member variable (instead of within `_Ready()`) so it can be referenced here.
            RenderingServer.CanvasItemSetTransform(_canvasItem, state.Transform);
        }

        public override void _Ready()
        {
            // Create the body.
            var body = PhysicsServer2D.BodyCreate();
            PhysicsServer2D.BodySetMode(body, PhysicsServer2D.BodyMode.Rigid);
            // Add a shape.
            var shape = PhysicsServer2D.RectangleShapeCreate();
            // Set rectangle extents.
            PhysicsServer2D.ShapeSetData(shape, new Vector2(10, 10));
            // Make sure to keep the shape reference!
            PhysicsServer2D.BodyAddShape(body, shape);
            // Set space, so it collides in the same space as current scene.
            PhysicsServer2D.BodySetSpace(body, GetWorld2D().Space);
            // Move initial position.
            PhysicsServer2D.BodySetState(body, PhysicsServer2D.BodyState.Transform, new Transform2D(0, new Vector2(10, 20)));
            // Add the transform callback, when body moves
            // The last parameter is optional, can be used as index
            // if you have many bodies and a single callback.
            PhysicsServer2D.BodySetForceIntegrationCallback(body, new Callable(this, MethodName.BodyMoved), 0);

            // Also create a sprite using RenderingServer here.
            // See the section above on creating a sprite.
            // ...
        }
    }

កំណែ 3D គួរតែស្រដៀងគ្នាខ្លាំង ព្រោះ 2D និង 3D physics servers គឺ
ដូចគ្នា (ដោយប្រើ :ref:`class_RigidBody3D` និង :ref:`class_PhysicsServer3D`
រៀងៗខ្លួន)។

ការទទួលទិន្នន័យពី servers
-------------------------

ព្យាយាម **កុំ** ស្នើសុំព័ត៌មានណាមួយពី :ref:`class_RenderingServer`,
:ref:`class_PhysicsServer2D`, ឬ :ref:`class_PhysicsServer3D` ដោយហៅ
អនុគមន៍ លុះត្រាតែអ្នកដឹងច្បាស់ពីអ្វីដែលអ្នកកំពុងធ្វើ។ Servers ទាំងនេះជារឿយៗនឹងដំណើរការ
ដោយមិនធ្វើសមកាលកម្ម (asynchronously) ដើម្បីប្រសិទ្ធភាព ហើយការហៅអនុគមន៍ណាមួយដែលត្រឡប់តម្លៃមកវិញ
នឹងធ្វើឱ្យពួកវារអាក់រអួល ហើយបង្ខំពួកវាឱ្យដំណើរការអ្វីៗដែលកំពុងរង់ចាំរហូតដល់អនុគមន៍នោះ
ត្រូវបានហៅពិតប្រាកដ។ នេះនឹងកាត់បន្ថយប្រសិទ្ធភាពយ៉ាងធ្ងន់ធ្ងរ ប្រសិនបើអ្នកហៅពួកវារៀងរាល់
frame (ហើយវានឹងមិនច្បាស់ថាហេតុអ្វីនោះទេ)។

ដោយសារបញ្ហានេះ APIs ភាគច្រើននៅក្នុង servers បែបនេះត្រូវបានរចនាឡើងដើម្បីកុំឱ្យវាអាចស្នើសុំព័ត៌មាន
ត្រឡប់មកវិញបានផង រហូតដល់វាជាទិន្នន័យពិតប្រាកដដែលអាចរក្សាទុកបាន។
