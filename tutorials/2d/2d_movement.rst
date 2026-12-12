.. _doc_2d_movement:

ទិដ្ឋភាពទូទៅនៃចលនា 2D
======================

សេចក្តីផ្តើម
------------

អ្នកចាប់ផ្តើមដំបូងគ្រប់រូបធ្លាប់សួរសំណួរនេះ៖ "តើខ្ញុំត្រូវធ្វើឱ្យតួអង្គរបស់ខ្ញុំផ្លាស់ទីដោយរបៀបណា?" អាស្រ័យលើរចនាបថហ្គេមដែលអ្នកកំពុងបង្កើត អ្នកអាចមានតម្រូវការពិសេស ប៉ុន្តែជាទូទៅ ចលនានៅក្នុងហ្គេម 2D ភាគច្រើនគឺផ្អែកលើការរចនាមួយចំនួនតូចប៉ុណ្ណោះ។

យើងនឹងប្រើ :ref:`class_CharacterBody2D` សម្រាប់ឧទាហរណ៍ទាំងនេះ
ប៉ុន្តែគោលការណ៍ទាំងនេះនឹងអនុវត្តចំពោះប្រភេទណូតផ្សេងទៀត (Area2D, RigidBody2D) ផងដែរ។

.. _doc_2d_movement_setup:

ការរៀបចំ (Setup)
----------------

ឧទាហរណ៍នីមួយៗខាងក្រោមប្រើការរៀបចំឈុតដូចគ្នា។ ចាប់ផ្តើមជាមួយ ``CharacterBody2D`` ដែលមានកូនពីរ៖
``Sprite2D`` និង ``CollisionShape2D``។ អ្នកអាចប្រើរូបតំណាង Godot (``icon.svg``)
សម្រាប់ texture របស់ Sprite2D ឬប្រើរូបភាព 2D ផ្សេងទៀតដែលអ្នកមាន។

បើក :menu:`Project > Project Settings` ហើយជ្រើសរើសផ្ទាំង :button:`Input Map`។ បន្ថែមសកម្មភាពបញ្ចូល (input actions) ខាងក្រោមនេះ
(សូមមើល :ref:`InputEvent <doc_inputevent>` សម្រាប់ព័ត៌មានលម្អិត)៖

.. image:: img/movement_inputs.webp

ចលនា 8 ទិស (8-way movement)
---------------------------

ក្នុងស្ថានភាពនេះ អ្នកចង់ឱ្យអ្នកប្រើប្រាស់ចុចគ្រាប់ចុចទិសដៅទាំងបួន (ឡើងលើ/ឆ្វេង/ចុះក្រោម/ស្តាំ
ឬ W/A/S/D) ហើយផ្លាស់ទីទៅទិសដៅដែលបានជ្រើសរើស។ ឈ្មោះ "ចលនា 8 ទិស" មកពីការពិតដែលថាអ្នកលេងអាចផ្លាស់ទីបញ្ឆិតដោយចុចគ្រាប់ចុចពីរក្នុងពេលតែមួយ។

.. video:: video/movement_8way.webm
    :alt: ចលនា 8 ទិស
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

ភ្ជាប់ស្គ្រីប (script) ទៅនឹង character body ហើយបន្ថែមកូដខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @export var speed = 400

    func get_input():
        var input_direction = Input.get_vector("left", "right", "up", "down")
        velocity = input_direction * speed

    func _physics_process(delta):
        get_input()
        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class Movement : CharacterBody2D
    {
        [Export]
        public int Speed { get; set; } = 400;

        public void GetInput()
        {

            Vector2 inputDirection = Input.GetVector("left", "right", "up", "down");
            Velocity = inputDirection * Speed;
        }

        public override void _PhysicsProcess(double delta)
        {
            GetInput();
            MoveAndSlide();
        }
    }

នៅក្នុងមុខងារ ``get_input()`` យើងប្រើ :ref:`Input.get_vector() <class_Input_method_get_vector>`
ដើម្បីពិនិត្យមើលព្រឹត្តិការណ៍គ្រាប់ចុចទាំងបួន និងបូកបញ្ចូលគ្នាដើម្បីត្រឡប់វ៉ិចទ័រទិសដៅមួយ។

បន្ទាប់មក យើងអាចកំណត់ល្បឿន (velocity) របស់យើងដោយគុណវ៉ិចទ័រទិសដៅនេះ ដែលមានប្រវែង ``1`` ជាមួយនឹងល្បឿនដែលយើងចង់បាន។

.. tip:: ប្រសិនបើអ្នកមិនធ្លាប់ប្រើគណិតវិទ្យាវ៉ិចទ័រពីមុនមក ឬត្រូវការរំលឹកឡើងវិញ
         អ្នកអាចមើលការពន្យល់អំពីការប្រើប្រាស់វ៉ិចទ័រនៅក្នុង Godot នៅ :ref:`doc_vector_math`។

.. note::

    ប្រសិនបើកូដខាងលើមិនធ្វើអ្វីសោះនៅពេលអ្នកចុចគ្រាប់ចុច សូមពិនិត្យម្តងទៀតថា
    អ្នកបានរៀបចំសកម្មភាពបញ្ចូល (input actions) ត្រឹមត្រូវដូចដែលបានពិពណ៌នានៅក្នុងផ្នែក
    :ref:`doc_2d_movement_setup` នៃមេរៀននេះ។

ការបង្វិល + ចលនា
----------------

ប្រភេទចលនានេះជួនកាលត្រូវបានគេហៅថា "បែប Asteroids" ព្រោះវាមានលក្ខណៈស្រដៀងនឹងរបៀបដែលហ្គេមអាខេដបុរាណនោះដំណើរការ។ ការចុចឆ្វេង/ស្តាំនឹងបង្វិលតួអង្គ ខណៈពេលដែលឡើងលើ/ចុះក្រោមនឹងផ្លាស់ទីវាទៅមុខ ឬថយក្រោយក្នុងទិសដៅណាក៏ដោយដែលវាកំពុងបែរមុខ។

.. video:: video/movement_rotate_keyboard.webm
    :alt: ការបង្វិល + ចលនា
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @export var speed = 400
    @export var rotation_speed = 1.5

    var rotation_direction = 0

    func get_input():
        rotation_direction = Input.get_axis("left", "right")
        velocity = transform.x * Input.get_axis("down", "up") * speed

    func _physics_process(delta):
        get_input()
        rotation += rotation_direction * rotation_speed * delta
        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class Movement : CharacterBody2D
    {
        [Export]
        public int Speed { get; set; } = 400;

        [Export]
        public float RotationSpeed { get; set; } = 1.5f;

        private float _rotationDirection;

        public void GetInput()
        {
            _rotationDirection = Input.GetAxis("left", "right");
            Velocity = Transform.X * Input.GetAxis("down", "up") * Speed;
        }

        public override void _PhysicsProcess(double delta)
        {
            GetInput();
            Rotation += _rotationDirection * RotationSpeed * (float)delta;
            MoveAndSlide();
        }
    }

នៅទីនេះ យើងបានបន្ថែមអថេរពីរដើម្បីតាមដានទិសដៅបង្វិល និងល្បឿនបង្វិលរបស់យើង។
ការបង្វិលត្រូវបានអនុវត្តដោយផ្ទាល់ទៅលើលក្ខណៈសម្បត្តិ ``rotation`` របស់ body។

ដើម្បីកំណត់ល្បឿន (velocity) យើងប្រើ ``transform.x`` របស់ body ដែលជាវ៉ិចទ័រចង្អុលទៅទិសដៅ "ទៅមុខ" របស់ body ហើយគុណវានឹងល្បឿន។

ការបង្វិល + ចលនា (ម៉ៅស៍)
-------------------------

រចនាបថចលនានេះគឺជាទម្រង់បំបែកមួយនៃរចនាបថមុន។ លើកនេះ ទិសដៅត្រូវបានកំណត់ដោយទីតាំងម៉ៅស៍ជំនួសឱ្យក្តារចុច។ តួអង្គនឹង "មើលទៅ" ទ្រនិចម៉ៅស៍ជានិច្ច។ ទោះជាយ៉ាងណាក៏ដោយ ការបញ្ចូលទៅមុខ/ថយក្រោយនៅតែដដែល។

.. video:: video/movement_rotate_mouse.webm
    :alt: ការបង្វិល + ចលនា (ម៉ៅស៍)
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @export var speed = 400

    func get_input():
        look_at(get_global_mouse_position())
        velocity = transform.x * Input.get_axis("down", "up") * speed

    func _physics_process(delta):
        get_input()
        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class Movement : CharacterBody2D
    {
        [Export]
        public int Speed { get; set; } = 400;

        public void GetInput()
        {
            LookAt(GetGlobalMousePosition());
            Velocity = Transform.X * Input.GetAxis("down", "up") * Speed;
        }

        public override void _PhysicsProcess(double delta)
        {
            GetInput();
            MoveAndSlide();
        }
    }

នៅទីនេះ យើងកំពុងប្រើវិធីសាស្ត្រ :ref:`Node2D.look_at() <class_Node2D_method_look_at>` ដើម្បីចង្អុលអ្នកលេងឆ្ពោះទៅរកទីតាំងម៉ៅស៍។ បើគ្មានមុខងារនេះទេ អ្នកអាចទទួលបានបែបផែនដូចគ្នាដោយកំណត់មុំដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    rotation = get_global_mouse_position().angle_to_point(position)

 .. code-tab:: csharp

    var rotation = GetGlobalMousePosition().AngleToPoint(Position);


ចុចហើយផ្លាស់ទី (Click-and-move)
-------------------------------

ឧទាហរណ៍ចុងក្រោយនេះប្រើតែម៉ៅស៍ប៉ុណ្ណោះដើម្បីគ្រប់គ្រងតួអង្គ។ ការចុចនៅលើអេក្រង់នឹងធ្វើឱ្យអ្នកលេងផ្លាស់ទីទៅទីតាំងគោលដៅ។

.. video:: video/movement_click.webm
    :alt: ចុចហើយផ្លាស់ទី
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @export var speed = 400

    var target = position

    func _input(event):
        # Use is_action_pressed to only accept single taps as input instead of mouse drags.
        if event.is_action_pressed(&"click"):
            target = get_global_mouse_position()

    func _physics_process(delta):
        velocity = position.direction_to(target) * speed
        # look_at(target)
        if position.distance_to(target) > 10:
            move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class Movement : CharacterBody2D
    {
        [Export]
        public int Speed { get; set; } = 400;

        private Vector2 _target;

        public override void _Input(InputEvent @event)
        {
            // Use IsActionPressed to only accept single taps as input instead of mouse drags.
            if (@event.IsActionPressed("click"))
            {
                _target = GetGlobalMousePosition();
            }
        }

        public override void _PhysicsProcess(double delta)
        {
            Velocity = Position.DirectionTo(_target) * Speed;
            // LookAt(_target);
            if (Position.DistanceTo(_target) > 10)
            {
                MoveAndSlide();
            }
        }
    }


សូមកត់សម្គាល់ការពិនិត្យ ``distance_to()`` ដែលយើងធ្វើមុនពេលផ្លាស់ទី។ បើគ្មានការសាកល្បងនេះទេ
body នឹង "ញ័រ (jitter)" នៅពេលទៅដល់ទីតាំងគោលដៅ ព្រោះវាផ្លាស់ទីហួសទីតាំងបន្តិចហើយព្យាយាមផ្លាស់ទីត្រឡប់ក្រោយវិញ ប៉ុន្តែបែរជាផ្លាស់ទីឆ្ងាយពេកហើយធ្វើដដែលៗ។

ការដក comment ចេញពីបន្ទាត់ ``look_at()`` ក៏នឹងបង្វិល body ឱ្យចង្អុលទៅទិសដៅនៃចលនារបស់វាផងដែរ ប្រសិនបើអ្នកចង់។

.. tip:: បច្ចេកទេសនេះក៏អាចត្រូវបានប្រើជាមូលដ្ឋាននៃតួអង្គ "ដើរតាម (following)" ផងដែរ។
         ទីតាំង ``target`` អាចជាទីតាំងនៃវត្ថុណាមួយដែលអ្នកចង់ផ្លាស់ទីទៅរក។

សេចក្តីសង្ខេប
-------------

អ្នកអាចយល់ថាគំរូកូដទាំងនេះមានប្រយោជន៍ជាចំណុចចាប់ផ្តើមសម្រាប់គម្រោងផ្ទាល់ខ្លួនរបស់អ្នក។
សូមរីករាយក្នុងការប្រើប្រាស់ពួកវា និងសាកល្បងជាមួយពួកវាដើម្បីមើលអ្វីដែលអ្នកអាចបង្កើតបាន។

អ្នកអាចទាញយកគម្រោងគំរូនេះនៅទីនេះ៖
`2d_movement_starter.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/2d_movement_starter.zip>`_
