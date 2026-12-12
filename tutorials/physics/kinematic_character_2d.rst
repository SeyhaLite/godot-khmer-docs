.. _doc_kinematic_character_2d:

តួអង្គ Kinematic (2D)
======================

សេចក្តីផ្តើម
~~~~~~~~~~~~

បាទ/ចាស ឈ្មោះនេះស្តាប់ទៅចម្លែកបន្តិច។ "Kinematic Character"។ តើវាជាអ្វី?
មូលហេតុនៃឈ្មោះនេះគឺថា នៅពេលម៉ាស៊ីនរូបវិទ្យាដំបូងចេញមក ពួកគេត្រូវបានគេហៅថា
ម៉ាស៊ីន "Dynamics" (ព្រោះវាដោះស្រាយជាចម្បងជាមួយការឆ្លើយតបនៃការប៉ះទង្គិច)។ ការព្យាយាមជាច្រើនត្រូវបានធ្វើឡើងដើម្បីបង្កើតឧបករណ៍គ្រប់គ្រងតួអង្គ (character controller)
ដោយប្រើម៉ាស៊ីន dynamics ប៉ុន្តែវាមិនងាយស្រួលដូចដែលវាហាក់ដូចជានោះទេ។ Godot
មានការអនុវត្តដ៏ល្អបំផុតមួយនៃ dynamic character controller
ដែលអ្នកអាចរកបាន (ដូចដែលអាចមើលឃើញនៅក្នុង 2d/platformer demo) ប៉ុន្តែការប្រើប្រាស់
វាទាមទារកម្រិតជំនាញ និងការយល់ដឹងខ្ពស់អំពីម៉ាស៊ីនរូបវិទ្យា (ឬការអត់ធ្មត់ច្រើនជាមួយនឹងការសាកល្បងខុសត្រូវ)។

ម៉ាស៊ីនរូបវិទ្យាមួយចំនួន ដូចជា Havok ហាក់ដូចជាជឿជាក់លើ dynamic character
controllers ថាជាជម្រើសល្អបំផុត ខណៈពេលដែលម៉ាស៊ីនផ្សេងទៀត (PhysX) ចូលចិត្ត
លើកកម្ពស់ kinematic controller វិញ។

ដូច្នេះ តើអ្វីជាភាពខុសគ្នា?៖

-  **Dynamic character controller** ប្រើប្រាស់ rigid body ដែលមាន inertia tensor គ្មានកំណត់។
   វាគឺជា rigid body ដែលមិនអាចបង្វិលបាន។
   ម៉ាស៊ីនរូបវិទ្យាតែងតែអនុញ្ញាតឱ្យវត្ថុផ្លាស់ទី និងប៉ះទង្គិច បន្ទាប់មកដោះស្រាយ
   ការប៉ះទង្គិចរបស់ពួកវាទាំងអស់គ្នា។ នេះធ្វើឱ្យ dynamic character controllers
   អាចធ្វើអន្តរកម្មជាមួយវត្ថុរូបវិទ្យាផ្សេងទៀតបានយ៉ាងរលូន ដូចដែលឃើញនៅក្នុង
   platformer demo។ ទោះជាយ៉ាងណាក៏ដោយ អន្តរកម្មទាំងនេះមិនតែងតែអាចទស្សន៍ទាយបានទេ។
   ការប៉ះទង្គិចអាចចំណាយពេលច្រើនជាងមួយ frame ដើម្បីដោះស្រាយ ដូច្នេះការប៉ះទង្គិចមួយចំនួនអាចមើលទៅដូចជារំកិលបន្តិច។ បញ្ហាទាំងនោះ
   អាចត្រូវបានជួសជុល ប៉ុន្តែទាមទារជំនាញមួយចំនួន។
-  **Kinematic character controller** ត្រូវបានសន្មត់ថាតែងតែចាប់ផ្តើមនៅក្នុងស្ថានភាព
   មិនប៉ះទង្គិច (non-colliding state) ហើយនឹងតែងតែផ្លាស់ទីទៅស្ថានភាពមិនប៉ះទង្គិច។
   ប្រសិនបើវាចាប់ផ្តើមនៅក្នុងស្ថានភាពប៉ះទង្គិច វានឹងព្យាយាមរំដោះខ្លួនវាដូចដែល
   rigid bodies ធ្វើដែរ ប៉ុន្តែនេះជាករណីលើកលែង មិនមែនជាច្បាប់ទេ។ នេះធ្វើឱ្យ
   ការគ្រប់គ្រង និងចលនារបស់ពួកវាកាន់តែអាចទស្សន៍ទាយបាន និងងាយស្រួលជាងមុនក្នុងការ
   សរសេរកម្មវិធី។ ទោះជាយ៉ាងណាក៏ដោយ គុណវិបត្តិគឺថា ពួកវាមិនអាចធ្វើអន្តរកម្មដោយផ្ទាល់ជាមួយ
   វត្ថុរូបវិទ្យាផ្សេងទៀតបានទេ លុះត្រាតែធ្វើដោយដៃនៅក្នុងកូដ។

មេរៀនខ្លីនេះផ្តោតលើ kinematic character controller។
វាប្រើប្រាស់វិធីសាស្ត្របែបបុរាណក្នុងការគ្រប់គ្រងការប៉ះទង្គិច ដែលមិនចាំបាច់សាមញ្ញជាងនៅខាងក្នុងនោះទេ ប៉ុន្តែត្រូវបានលាក់ទុកយ៉ាងល្អ និងបង្ហាញជា API។

ដំណើរការរូបវិទ្យា (Physics process)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីគ្រប់គ្រងតក្កវិជ្ជានៃ kinematic body ឬតួអង្គ វាត្រូវបានណែនាំជានិច្ចឱ្យប្រើ
:ref:`physics process <doc_idle_and_physics_processing>`
ព្រោះវាត្រូវបានហៅមុនជំហានរូបវិទ្យា ហើយការប្រតិបត្តិរបស់វា
ធ្វើសមកាលកម្មជាមួយ physics server ម្យ៉ាងទៀតវាត្រូវបានហៅចំនួនដងដូចគ្នា
ក្នុងមួយវិនាទីជានិច្ច។ នេះធ្វើឱ្យរូបវិទ្យា និងការគណនាចលនាដំណើរការក្នុង
របៀបដែលអាចទស្សន៍ទាយបានជាងការប្រើ process ធម្មតា ដែលអាចមានការលោតខុសប្រក្រតី
ឬបាត់បង់ភាពជាក់លាក់ ប្រសិនបើអត្រា frame ខ្ពស់ពេក ឬទាបពេក។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    func _physics_process(delta):
        pass

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        public override void _PhysicsProcess(double delta)
        {
        }
    }


ការរៀបចំ Scene
~~~~~~~~~~~~~~

ដើម្បីមានអ្វីមួយសម្រាប់សាកល្បង នេះគឺជា scene (ពីមេរៀន tilemap)៖
`kinematic_character_2d_starter.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/kinematic_character_2d_starter.zip>`_។
យើងនឹងបង្កើត scene ថ្មីមួយសម្រាប់តួអង្គ។ ប្រើ sprite រ៉ូបូត ហើយ
បង្កើត scene ដូចនេះ៖

.. image:: img/kbscene.webp

អ្នកនឹងសម្គាល់ឃើញថាមានរូបតំណាងព្រមាននៅជាប់នឹង node CollisionShape2D របស់យើង;
នោះគឺដោយសារយើងមិនទាន់បានកំណត់រាងសម្រាប់វានៅឡើយទេ។ បង្កើត CircleShape2D ថ្មីមួយ
នៅក្នុងលក្ខណៈសម្បត្តិ shape នៃ CollisionShape2D។ ចុចលើ <CircleShape2D> ដើម្បីទៅកាន់
ជម្រើសសម្រាប់វា ហើយកំណត់ radius ទៅ 30៖

.. image:: img/kbradius.webp

**ចំណាំ៖ ដូចដែលបានរៀបរាប់ពីមុននៅក្នុងមេរៀនរូបវិទ្យា ម៉ាស៊ីនរូបវិទ្យា
មិនអាចដោះស្រាយ scale លើប្រភេទរាងភាគច្រើនបានទេ (មានតែ collision polygons,
planes និង segments ប៉ុណ្ណោះដែលដំណើរការ) ដូច្នេះត្រូវផ្លាស់ប្តូរប៉ារ៉ាម៉ែត្រ (ដូចជា
radius) របស់រាងជានិច្ច ជំនួសឱ្យការពង្រីក/បង្រួម (scaling) វា។ រឿងដូចគ្នានេះក៏ពិតសម្រាប់
kinematic/rigid/static bodies ខ្លួនឯងផងដែរ ព្រោះ scale របស់ពួកវាប៉ះពាល់ដល់
shape scale។**

ឥឡូវនេះ បង្កើត script សម្រាប់តួអង្គ កូដដែលប្រើជាឧទាហរណ៍ខាងលើគួរតែដំណើរការជាមូលដ្ឋាន។

ជាចុងក្រោយ បង្កើត instance នៃ scene តួអង្គនោះនៅក្នុង tilemap ហើយធ្វើឱ្យ
scene ផែនទីជា scene មេ ដើម្បីឱ្យវាដំណើរការនៅពេលចុច play។

.. image:: img/kbinstance.webp

ការផ្លាស់ទីតួអង្គ Kinematic
~~~~~~~~~~~~~~~~~~~~~~~~~~~

ត្រឡប់ទៅ scene តួអង្គវិញ ហើយបើក script មន្តអាគមចាប់ផ្តើមឥឡូវនេះហើយ!
Kinematic body នឹងមិនធ្វើអ្វីទេតាមលំនាំដើម ប៉ុន្តែវាមាន
អនុគមន៍ដ៏មានប្រយោជន៍មួយហៅថា ``CharacterBody2D.move_and_collide()``។
អនុគមន៍នេះទទួលយក :ref:`Vector2 <class_Vector2>` ជា
argument ហើយព្យាយាមអនុវត្តចលនានោះទៅកាន់ kinematic body។ ប្រសិនបើមាន
ការប៉ះទង្គិចកើតឡើង វាឈប់ភ្លាមនៅពេលប៉ះទង្គិច។

ដូច្នេះ ចូរផ្លាស់ទី sprite របស់យើងចុះក្រោមរហូតដល់វាប៉ះកម្រាល៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    func _physics_process(delta):
        move_and_collide(Vector2(0, 1)) # Move down 1 pixel per physics frame

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        public override void _PhysicsProcess(double delta)
        {
            // Move down 1 pixel per physics frame
            MoveAndCollide(new Vector2(0, 1));
        }
    }

លទ្ធផលគឺតួអង្គនឹងផ្លាស់ទី ប៉ុន្តែឈប់ភ្លាមនៅពេលប៉ះកម្រាល។ ឡូយណាស់មែនទេ?

ជំហានបន្ទាប់នឹងបន្ថែមកម្លាំងទំនាញ (gravity) ចូលទៅក្នុងនោះ តាមវិធីនេះវាមានឥរិយាបថ
ដូចតួអង្គហ្គេមធម្មតាបន្តិច៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    const GRAVITY = 200.0

    func _physics_process(delta):
        velocity.y += delta * GRAVITY

        var motion = velocity * delta
        move_and_collide(motion)

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private const float Gravity = 200.0f;

        public override void _PhysicsProcess(double delta)
        {
            var velocity = Velocity;
            velocity.Y += (float)delta * Gravity;
            Velocity = velocity;

            var motion = velocity * (float)delta;
            MoveAndCollide(motion);
        }
    }

ឥឡូវនេះតួអង្គធ្លាក់ចុះយ៉ាងរលូន។ ចូរធ្វើឱ្យវាដើរទៅសងខាង ឆ្វេង
និងស្តាំនៅពេលចុចគ្រាប់ចុចទិសដៅ។ ចងចាំថាតម្លៃ
ដែលកំពុងប្រើ (យ៉ាងហោចណាស់សម្រាប់ល្បឿន) គឺជាភីកសែល/វិនាទី (pixels/second)។

នេះបន្ថែមការគាំទ្រមូលដ្ឋានសម្រាប់ការដើរនៅពេលចុចឆ្វេង និងស្តាំ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    const GRAVITY = 200.0
    const WALK_SPEED = 200

    func _physics_process(delta):
        velocity.y += delta * GRAVITY

        if Input.is_action_pressed("ui_left"):
            velocity.x = -WALK_SPEED
        elif Input.is_action_pressed("ui_right"):
            velocity.x =  WALK_SPEED
        else:
            velocity.x = 0

        # "move_and_slide" already takes delta time into account.
        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private const float Gravity = 200.0f;
        private const int WalkSpeed = 200;

        public override void _PhysicsProcess(double delta)
        {
            var velocity = Velocity;

            velocity.Y += (float)delta * Gravity;

            if (Input.IsActionPressed("ui_left"))
            {
                velocity.X = -WalkSpeed;
            }
            else if (Input.IsActionPressed("ui_right"))
            {
                velocity.X = WalkSpeed;
            }
            else
            {
                velocity.X = 0;
            }

            Velocity = velocity;

            // "MoveAndSlide" already takes delta time into account.
            MoveAndSlide();
        }
    }

ហើយសាកល្បងវាមើល។

នេះគឺជាចំណុចចាប់ផ្តើមដ៏ល្អសម្រាប់ហ្គេម platformer។ ឧទាហរណ៍ពេញលេញជាងនេះអាចរកបាននៅក្នុង demo zip ដែលចែកចាយជាមួយ
ម៉ាស៊ីន ឬនៅក្នុង
https://github.com/godotengine/godot-demo-projects/tree/master/2d/kinematic_character។
