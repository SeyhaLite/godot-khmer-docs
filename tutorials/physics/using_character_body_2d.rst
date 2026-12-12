.. _doc_using_character_body_2d:

ការប្រើប្រាស់ CharacterBody2D/3D
================================

សេចក្តីផ្តើម
------------

Godot ផ្តល់នូវវត្ថុប៉ះទង្គិចជាច្រើនដើម្បីផ្តល់ទាំងការចាប់យកការប៉ះទង្គិច (collision detection)
និងការឆ្លើយតប។ ការព្យាយាមសម្រេចចិត្តថាតើត្រូវប្រើមួយណាសម្រាប់គម្រោងរបស់អ្នកអាចមានភាពច្របូកច្របល់។
អ្នកអាចជៀសវាងបញ្ហា និងសម្រួលដល់ការអភិវឌ្ឍន៍ ប្រសិនបើអ្នកយល់ពីរបៀបដែលវានីមួយៗ
ដំណើរការ និងគុណសម្បត្តិ និងគុណវិបត្តិរបស់វា។ នៅក្នុងមេរៀននេះ យើងនឹងពិនិត្យមើល node
:ref:`CharacterBody2D <class_CharacterBody2D>` និងបង្ហាញឧទាហរណ៍មួយចំនួន
អំពីរបៀបប្រើប្រាស់វា។

.. note:: ខណៈពេលដែលឯកសារនេះប្រើ ``CharacterBody2D`` នៅក្នុងឧទាហរណ៍របស់វា គោលគំនិត
          ដូចគ្នានេះក៏អនុវត្តនៅក្នុង 3D ផងដែរ។

តើអ្វីជា Character Body?
-------------------------

``CharacterBody2D`` គឺសម្រាប់អនុវត្តតួដែលត្រូវបានគ្រប់គ្រងតាមរយៈកូដ។
Character bodies ចាប់យកការប៉ះទង្គិចជាមួយតួផ្សេងទៀតនៅពេលផ្លាស់ទី ប៉ុន្តែមិនរងផលប៉ះពាល់ដោយ
លក្ខណៈសម្បត្តិរូបវិទ្យារបស់ម៉ាស៊ីន ដូចជាទំនាញ ឬកម្លាំងកកិតទេ។ ខណៈពេលដែលនេះមានន័យថាអ្នក
ត្រូវសរសេរកូដខ្លះដើម្បីបង្កើតឥរិយាបថរបស់ពួកវា វាក៏មានន័យថាអ្នកមាន
ការគ្រប់គ្រងកាន់តែជាក់លាក់លើរបៀបដែលពួកវាផ្លាស់ទី និងប្រតិកម្មផងដែរ។

ទោះបីជាឈ្មោះរបស់វាជា ``CharacterBody2D`` ក៏ដោយ វាក៏អាចត្រូវបានប្រើសម្រាប់វត្ថុរូបវិទ្យាផ្សេងទៀតដែលត្រូវការ
តក្កវិជ្ជាចលនាដោយដៃដែលមានភាពជាក់លាក់ និងព័ត៌មានប៉ះទង្គិចលម្អិត ដូចជាវេទិកាផ្លាស់ទី (moving
platforms) ឬគ្រាប់ផ្លោងស្មុគស្មាញ។

.. note:: ឯកសារនេះសន្មត់ថាអ្នកស្គាល់ច្បាស់ពីតួរូបវិទ្យាផ្សេងៗរបស់ Godot រួចហើយ។
          សូមអាន :ref:`doc_physics_introduction` ជាមុនសិន សម្រាប់ទិដ្ឋភាពទូទៅ
          នៃជម្រើសរូបវិទ្យា។

.. tip::

    ``CharacterBody2D`` អាចរងផលប៉ះពាល់ដោយទំនាញ និងកម្លាំងផ្សេងទៀត
    ប៉ុន្តែអ្នកត្រូវតែគណនាចលនានៅក្នុងកូដ។ ម៉ាស៊ីនរូបវិទ្យានឹង
    មិនផ្លាស់ទី ``CharacterBody2D`` ឡើយ។

ចលនា និងការប៉ះទង្គិច
--------------------

នៅពេលផ្លាស់ទី ``CharacterBody2D`` អ្នកមិនគួរកំណត់លក្ខណៈសម្បត្តិ ``position`` របស់វា
ដោយផ្ទាល់ទេ។ ផ្ទុយទៅវិញ អ្នកប្រើវិធីសាស្ត្រ ``move_and_collide()`` ឬ ``move_and_slide()``។
វិធីសាស្ត្រទាំងនេះផ្លាស់ទីតួតាមបណ្តោយវ៉ិចទ័រដែលបានផ្តល់ឱ្យ និងចាប់យកការប៉ះទង្គិច។

.. warning:: អ្នកគួរតែគ្រប់គ្រងចលនា physics body នៅក្នុង callback ``_physics_process()``។

វិធីសាស្ត្រចលនាទាំងពីរបម្រើគោលបំណងខុសៗគ្នា ហើយនៅពេលក្រោយក្នុងមេរៀននេះ អ្នកនឹង
ឃើញឧទាហរណ៍អំពីរបៀបដែលពួកវាដំណើរការ។

move_and_collide
~~~~~~~~~~~~~~~~

វិធីសាស្ត្រនេះទទួលយកប៉ារ៉ាម៉ែត្រចាំបាច់មួយគត់៖ :ref:`Vector2 <class_Vector2>` ដែលបង្ហាញពី
ចលនាធៀបរបស់តួ។ ជាធម្មតា នេះគឺជាវ៉ិចទ័រល្បឿនរបស់អ្នកគុណនឹង
ជំហានពេលវេលា frame (``delta``)។ ប្រសិនបើម៉ាស៊ីនរកឃើញការប៉ះទង្គិចនៅកន្លែងណាមួយតាមបណ្តោយ
វ៉ិចទ័រនេះ តួនឹងឈប់ផ្លាស់ទីភ្លាមៗ។ ប្រសិនបើរឿងនេះកើតឡើង
វិធីសាស្ត្រនឹងត្រឡប់វត្ថុ :ref:`KinematicCollision2D <class_KinematicCollision2D>` មកវិញ។

``KinematicCollision2D`` គឺជាវត្ថុដែលមានទិន្នន័យអំពីការប៉ះទង្គិច
និងវត្ថុដែលប៉ះទង្គិច។ ដោយប្រើទិន្នន័យនេះ អ្នកអាចគណនាការឆ្លើយតបនៃការប៉ះទង្គិចរបស់អ្នក។

``move_and_collide`` មានប្រយោជន៍បំផុតនៅពេលអ្នកគ្រាន់តែចង់ផ្លាស់ទីតួ និង
ចាប់យកការប៉ះទង្គិច ប៉ុន្តែមិនត្រូវការការឆ្លើយតបការប៉ះទង្គិចដោយស្វ័យប្រវត្តិណាមួយឡើយ។ ឧទាហរណ៍
ប្រសិនបើអ្នកត្រូវការគ្រាប់កាំភ្លើងដែលលោតត្រឡប់ពីជញ្ជាំង អ្នកអាចផ្លាស់ប្តូរមុំ
នៃល្បឿនដោយផ្ទាល់នៅពេលអ្នករកឃើញការប៉ះទង្គិច។ សូមមើលខាងក្រោមសម្រាប់ឧទាហរណ៍។

move_and_slide
~~~~~~~~~~~~~~

វិធីសាស្ត្រ ``move_and_slide()`` មានបំណងសម្រួលដល់ការឆ្លើយតបនៃការប៉ះទង្គិច
នៅក្នុងករណីទូទៅដែលអ្នកចង់ឱ្យតួមួយរអិលតាមបណ្តោយតួមួយទៀត។
ឧទាហរណ៍ វាមានប្រយោជន៍ជាពិសេសនៅក្នុងហ្គេម platformers ឬ top-down។

នៅពេលហៅ ``move_and_slide()`` អនុគមន៍ប្រើលក្ខណៈសម្បត្តិ node ជាច្រើន
ដើម្បីគណនាឥរិយាបថរអិលរបស់វា។ លក្ខណៈសម្បត្តិទាំងនេះអាចរកបាននៅក្នុង Inspector
ឬកំណត់នៅក្នុងកូដ។

- ``velocity`` - *តម្លៃលំនាំដើម៖* ``Vector2( 0, 0 )``

    លក្ខណៈសម្បត្តិនេះតំណាងឱ្យវ៉ិចទ័រល្បឿនរបស់តួគិតជាភីកសែលក្នុងមួយវិនាទី។
    ``move_and_slide()`` នឹងកែប្រែតម្លៃនេះដោយស្វ័យប្រវត្តិនៅពេលប៉ះទង្គិច។

- ``motion_mode`` - *តម្លៃលំនាំដើម៖* ``MOTION_MODE_GROUNDED``

    លក្ខណៈសម្បត្តិនេះជាធម្មតាត្រូវបានប្រើដើម្បីបែងចែករវាងចលនា side-scrolling និង
    top-down។ នៅពេលប្រើតម្លៃលំនាំដើម អ្នកអាចប្រើវិធីសាស្ត្រ ``is_on_floor()``,
    ``is_on_wall()`` និង ``is_on_ceiling()`` ដើម្បីរកមើលថាតើផ្ទៃប្រភេទណា
    ដែលតួកំពុងប៉ះ ហើយតួនឹងធ្វើអន្តរកម្មជាមួយជម្រាល (slopes)។
    នៅពេលប្រើ ``MOTION_MODE_FLOATING`` ការប៉ះទង្គិចទាំងអស់នឹងត្រូវបានចាត់ទុកថាជា "ជញ្ជាំង"។

- ``up_direction`` - *តម្លៃលំនាំដើម៖* ``Vector2( 0, -1 )``

    លក្ខណៈសម្បត្តិនេះអនុញ្ញាតឱ្យអ្នកកំណត់ថាតើផ្ទៃអ្វីខ្លះដែលម៉ាស៊ីនគួរចាត់ទុកថា
    ជាកម្រាល។ តម្លៃរបស់វាអនុញ្ញាតឱ្យអ្នកប្រើវិធីសាស្ត្រ ``is_on_floor()``, ``is_on_wall()``
    និង ``is_on_ceiling()`` ដើម្បីរកមើលថាតើផ្ទៃប្រភេទណាដែលតួកំពុង
    ប៉ះ។ តម្លៃលំនាំដើមមានន័យថាផ្នែកខាងលើនៃផ្ទៃផ្តេក
    នឹងត្រូវបានចាត់ទុកថាជា "ដី"។

- ``floor_stop_on_slope`` - *តម្លៃលំនាំដើម៖* ``true``

    លក្ខណៈសម្បត្តិនេះការពារតួមិនឱ្យរអិលចុះតាមជម្រាលនៅពេលឈរស្ងៀម។

- ``wall_min_slide_angle`` - *តម្លៃលំនាំដើម៖* ``0.261799`` (ជារ៉ាដ្យង់ ស្មើនឹង ``15`` ដឺក្រេ)

    លក្ខណៈសម្បត្តិនេះគឺជាមុំអប្បបរមាដែលតួត្រូវបានអនុញ្ញាតឱ្យរអិលនៅពេលវាបុក
    ជម្រាល។

- ``floor_max_angle`` - *តម្លៃលំនាំដើម៖* ``0.785398`` (ជារ៉ាដ្យង់ ស្មើនឹង ``45`` ដឺក្រេ)

    លក្ខណៈសម្បត្តិនេះគឺជាមុំអតិបរមាមុនពេលផ្ទៃលែងត្រូវបានចាត់ទុកថាជា "កម្រាល"។

មានលក្ខណៈសម្បត្តិជាច្រើនទៀតដែលអាចប្រើដើម្បីកែប្រែឥរិយាបថរបស់តួក្រោម
កាលៈទេសៈជាក់លាក់។ សូមមើលឯកសារ :ref:`CharacterBody2D <class_CharacterBody2D>`
សម្រាប់ព័ត៌មានលម្អិតពេញលេញ។

ការចាប់យកការប៉ះទង្គិច (Detecting collisions)
----------------------------------------------

នៅពេលប្រើ ``move_and_collide()`` អនុគមន៍ត្រឡប់ ``KinematicCollision2D``
ដោយផ្ទាល់ ហើយអ្នកអាចប្រើវានៅក្នុងកូដរបស់អ្នក។

នៅពេលប្រើ ``move_and_slide()`` វាអាចទៅរួចដែលមានការប៉ះទង្គិចច្រើនកើតឡើង
នៅពេលការឆ្លើយតបរអិលត្រូវបានគណនា។ ដើម្បីដំណើរការការប៉ះទង្គិចទាំងនេះ សូមប្រើ ``get_slide_collision_count()``
និង ``get_slide_collision()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Using move_and_collide.
    var collision = move_and_collide(velocity * delta)
    if collision:
        print("I collided with ", collision.get_collider().name)

    # Using move_and_slide.
    move_and_slide()
    for i in get_slide_collision_count():
        var collision = get_slide_collision(i)
        print("I collided with ", collision.get_collider().name)

 .. code-tab:: csharp

    // Using MoveAndCollide.
    var collision = MoveAndCollide(Velocity * (float)delta);
    if (collision != null)
    {
        GD.Print("I collided with ", ((Node)collision.GetCollider()).Name);
    }

    // Using MoveAndSlide.
    MoveAndSlide();
    for (int i = 0; i < GetSlideCollisionCount(); i++)
    {
        var collision = GetSlideCollision(i);
        GD.Print("I collided with ", ((Node)collision.GetCollider()).Name);
    }

.. note::

    ``get_slide_collision_count()`` រាប់តែចំនួនដងដែលតួ
    បានប៉ះទង្គិច *និង* ផ្លាស់ប្តូរទិសដៅប៉ុណ្ណោះ។

សូមមើល :ref:`KinematicCollision2D <class_KinematicCollision2D>` សម្រាប់ព័ត៌មានលម្អិតអំពីអ្វីដែល
ទិន្នន័យប៉ះទង្គិចត្រូវបានត្រឡប់មកវិញ។

តើត្រូវប្រើវិធីសាស្ត្រចលនាណាមួយ?
--------------------------------

សំណួរទូទៅមួយពីអ្នកប្រើប្រាស់ Godot ថ្មីគឺ៖ "តើអ្នកសម្រេចចិត្តប្រើអនុគមន៍ចលនាណាមួយ
ដោយរបៀបណា?" ជារឿយៗ ចម្លើយគឺប្រើ ``move_and_slide()`` ព្រោះ
វាហាក់ដូចជាសាមញ្ញជាង ប៉ុន្តែនេះមិនមែនជាករណីចាំបាច់នោះទេ។ វិធីមួយដើម្បីគិតអំពីវា
គឺថា ``move_and_slide()`` គឺជាករណីពិសេស ហើយ ``move_and_collide()``
គឺទូទៅជាង។ ឧទាហរណ៍ កូដពីរខាងក្រោមផ្តល់លទ្ធផលជា
ការឆ្លើយតបការប៉ះទង្គិចដូចគ្នា៖

.. image:: img/k2d_compare.gif

.. tabs::
 .. code-tab:: gdscript GDScript

    # using move_and_collide
    var collision = move_and_collide(velocity * delta)
    if collision:
        velocity = velocity.slide(collision.get_normal())

    # using move_and_slide
    move_and_slide()

 .. code-tab:: csharp

    // using MoveAndCollide
    var collision = MoveAndCollide(Velocity * (float)delta);
    if (collision != null)
    {
        Velocity = Velocity.Slide(collision.GetNormal());
    }

    // using MoveAndSlide
    MoveAndSlide();

អ្វីក៏ដោយដែលអ្នកធ្វើជាមួយ ``move_and_slide()`` ក៏អាចធ្វើបានជាមួយ ``move_and_collide()`` ដែរ
ប៉ុន្តែវាអាចត្រូវការកូដច្រើនជាងបន្តិច។ ទោះជាយ៉ាងណាក៏ដោយ ដូចដែលយើងនឹងឃើញក្នុងឧទាហរណ៍ខាងក្រោម
មានករណីដែល ``move_and_slide()`` មិនផ្តល់ការឆ្លើយតបដែលអ្នកចង់បាននោះទេ។

នៅក្នុងឧទាហរណ៍ខាងលើ ``move_and_slide()`` ផ្លាស់ប្តូរអថេរ ``velocity``
ដោយស្វ័យប្រវត្តិ។ នេះគឺដោយសារនៅពេលតួអង្គប៉ះទង្គិចជាមួយបរិស្ថាន
អនុគមន៍គណនាល្បឿនឡើងវិញនៅខាងក្នុងដើម្បីឆ្លុះបញ្ចាំងពី
ការបន្ថយល្បឿន។

ឧទាហរណ៍ ប្រសិនបើតួអង្គរបស់អ្នកធ្លាក់លើកម្រាល អ្នកមិនចង់ឱ្យវា
បង្គរល្បឿនបញ្ឈរដោយសារឥទ្ធិពលនៃទំនាញទេ។ ផ្ទុយទៅវិញ អ្នកចង់ឱ្យល្បឿនបញ្ឈររបស់វា
កំណត់ឡើងវិញទៅសូន្យ។

``move_and_slide()`` ក៏អាចគណនាល្បឿនរបស់ kinematic body ឡើងវិញជាច្រើន
ដងនៅក្នុង loop ដើម្បីបង្កើតចលនារលូន វាផ្លាស់ទីតួអង្គ និង
ប៉ះទង្គិចរហូតដល់ប្រាំដងតាមលំនាំដើម។ នៅចុងបញ្ចប់នៃដំណើរការ ល្បឿនថ្មីរបស់តួអង្គ
គឺអាចប្រើបានសម្រាប់ប្រើនៅលើ frame បន្ទាប់។

ឧទាហរណ៍
--------

ដើម្បីមើលឧទាហរណ៍ទាំងនេះកំពុងដំណើរការ សូមទាញយកគម្រោងគំរូ៖
`character_body_2d_starter.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/character_body_2d_starter.zip>`_

ចលនា និងជញ្ជាំង
~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកបានទាញយកគម្រោងគំរូ ឧទាហរណ៍នេះគឺនៅក្នុង "basic_movement.tscn"។

សម្រាប់ឧទាហរណ៍នេះ បន្ថែម ``CharacterBody2D`` ដែលមាន children ពីរ៖ ``Sprite2D`` និង
``CollisionShape2D``។ ប្រើ "icon.svg" របស់ Godot ជា texture របស់ Sprite2D (អូសវា
ពីផ្ទាំង Filesystem ទៅលក្ខណៈសម្បត្តិ *Texture* នៃ ``Sprite2D``)។ នៅក្នុងលក្ខណៈសម្បត្តិ
*Shape* នៃ ``CollisionShape2D`` ជ្រើសរើស "New RectangleShape2D" ហើយ
កំណត់ទំហំចតុកោណឱ្យសមនឹងរូបភាព sprite។

.. note:: សូមមើល :ref:`doc_2d_movement` សម្រាប់ឧទាហរណ៍នៃការអនុវត្តគ្រោងការណ៍ចលនា 2D។

ភ្ជាប់ script ទៅនឹង CharacterBody2D ហើយបន្ថែមកូដខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var speed = 300

    func get_input():
        var input_dir = Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
        velocity = input_dir * speed

    func _physics_process(delta):
        get_input()
        move_and_collide(velocity * delta)

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private int _speed = 300;

        public void GetInput()
        {
            Vector2 inputDir = Input.GetVector("ui_left", "ui_right", "ui_up", "ui_down");
            Velocity = inputDir * _speed;
        }

        public override void _PhysicsProcess(double delta)
        {
            GetInput();
            MoveAndCollide(Velocity * (float)delta);
        }
    }


ដំណើរការ scene នេះ ហើយអ្នកនឹងឃើញថា ``move_and_collide()`` ដំណើរការដូចដែលរំពឹងទុក ដោយផ្លាស់ទី
តួតាមបណ្តោយវ៉ិចទ័រល្បឿន។ ឥឡូវនេះ ចូរមើលអ្វីដែលកើតឡើងនៅពេលអ្នកបន្ថែម
ឧបសគ្គមួយចំនួន។ បន្ថែម :ref:`StaticBody2D <class_StaticBody2D>` ដែលមានរាងប៉ះទង្គិច
ចតុកោណ។ ដើម្បីងាយស្រួលមើល អ្នកអាចប្រើ Sprite2D,
Polygon2D ឬបើក "Visible Collision Shapes" ពីម៉ឺនុយ "Debug"។

ដំណើរការ scene ម្តងទៀត ហើយព្យាយាមផ្លាស់ទីចូលទៅក្នុងឧបសគ្គ។ អ្នកនឹងឃើញថា ``CharacterBody2D``
មិនអាចលុយចូលទៅក្នុងឧបសគ្គបានទេ។ ទោះជាយ៉ាងណាក៏ដោយ ព្យាយាមផ្លាស់ទីចូលទៅក្នុងឧបសគ្គនៅមុំមួយ ហើយ
អ្នកនឹងឃើញថាឧបសគ្គដើរតួដូចកាវ - វាមានអារម្មណ៍ដូចជាតួជាប់គាំង។

នេះកើតឡើងដោយសារគ្មាន *ការឆ្លើយតបការប៉ះទង្គិច*។ ``move_and_collide()`` បញ្ឈប់
ចលនារបស់តួនៅពេលការប៉ះទង្គិចកើតឡើង។ យើងត្រូវសរសេរកូដការឆ្លើយតបណាមួយដែលយើង
ចង់បានពីការប៉ះទង្គិច។

ព្យាយាមផ្លាស់ប្តូរអនុគមន៍ទៅជា ``move_and_slide()`` ហើយដំណើរការម្តងទៀត។

``move_and_slide()`` ផ្តល់នូវការឆ្លើយតបការប៉ះទង្គិចលំនាំដើមនៃការរអិលតួតាមបណ្តោយ
វត្ថុប៉ះទង្គិច។ នេះមានប្រយោជន៍សម្រាប់ប្រភេទហ្គេមជាច្រើន ហើយអាចជាអ្វីគ្រប់យ៉ាងដែលអ្នកត្រូវការ
ដើម្បីទទួលបានឥរិយាបថដែលអ្នកចង់បាន។

ការលោតត្រឡប់/ការឆ្លុះបញ្ចាំង (Bouncing/reflecting)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ចុះប្រសិនបើអ្នកមិនចង់បានការឆ្លើយតបការប៉ះទង្គិចបែបរអិល? សម្រាប់ឧទាហរណ៍នេះ ("bounce_and_collide.tscn"
នៅក្នុងគម្រោងគំរូ) យើងមានតួអង្គបាញ់គ្រាប់កាំភ្លើង ហើយយើងចង់ឱ្យគ្រាប់កាំភ្លើង
លោតត្រឡប់ពីជញ្ជាំង។

ឧទាហរណ៍នេះប្រើ scenes ចំនួនបី។ Scene មេមាន Player និង Walls។
Bullet និង Wall គឺជា scenes ដាច់ដោយឡែក ដើម្បីឱ្យពួកវាអាចត្រូវបានបង្កើតជា instance។

Player ត្រូវបានគ្រប់គ្រងដោយគ្រាប់ចុច ``w`` និង ``s`` សម្រាប់ទៅមុខ និងថយក្រោយ។ ការតម្រង់
ប្រើព្រួញ mouse។ នេះគឺជាកូដសម្រាប់ Player ដោយប្រើ ``move_and_slide()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var Bullet = preload("res://bullet.tscn")
    var speed = 200

    func get_input():
        # Add these actions in Project Settings -> Input Map.
        var input_dir = Input.get_axis("backward", "forward")
        velocity = transform.x * input_dir * speed
        if Input.is_action_just_pressed("shoot"):
            shoot()

    func shoot():
        # "Muzzle" is a Marker2D placed at the barrel of the gun.
        var b = Bullet.instantiate()
        b.start($Muzzle.global_position, rotation)
        get_tree().root.add_child(b)

    func _physics_process(delta):
        get_input()
        var dir = get_global_mouse_position() - global_position
        # Don't move if too close to the mouse pointer.
        if dir.length() > 5:
            rotation = dir.angle()
            move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private PackedScene _bullet = GD.Load<PackedScene>("res://Bullet.tscn");
        private int _speed = 200;

        public void GetInput()
        {
            // Add these actions in Project Settings -> Input Map.
            float inputDir = Input.GetAxis("backward", "forward");
            Velocity = Transform.X * inputDir * _speed;
            if (Input.IsActionPressed("shoot"))
            {
                Shoot();
            }
        }

        public void Shoot()
        {
            // "Muzzle" is a Marker2D placed at the barrel of the gun.
            var b = (Bullet)_bullet.Instantiate();
            b.Start(GetNode<Node2D>("Muzzle").GlobalPosition, Rotation);
            GetTree().Root.AddChild(b);
        }

        public override void _PhysicsProcess(double delta)
        {
            GetInput();
            var dir = GetGlobalMousePosition() - GlobalPosition;
            // Don't move if too close to the mouse pointer.
            if (dir.Length() > 5)
            {
                Rotation = dir.Angle();
                MoveAndSlide();
            }
        }
    }


និងកូដសម្រាប់ Bullet៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var speed = 750

    func start(_position, _direction):
        rotation = _direction
        position = _position
        velocity = Vector2(speed, 0).rotated(rotation)

    func _physics_process(delta):
        var collision = move_and_collide(velocity * delta)
        if collision:
            velocity = velocity.bounce(collision.get_normal())
            if collision.get_collider().has_method("hit"):
                collision.get_collider().hit()

    func _on_VisibilityNotifier2D_screen_exited():
        # Deletes the bullet when it exits the screen.
        queue_free()

 .. code-tab:: csharp

    using Godot;

    public partial class Bullet : CharacterBody2D
    {
        public int _speed = 750;

        public void Start(Vector2 position, float direction)
        {
            Rotation = direction;
            Position = position;
            Velocity = new Vector2(speed, 0).Rotated(Rotation);
        }

        public override void _PhysicsProcess(double delta)
        {
            var collision = MoveAndCollide(Velocity * (float)delta);
            if (collision != null)
            {
                Velocity = Velocity.Bounce(collision.GetNormal());
                if (collision.GetCollider().HasMethod("Hit"))
                {
                    collision.GetCollider().Call("Hit");
                }
            }
        }

        private void OnVisibilityNotifier2DScreenExited()
        {
            // Deletes the bullet when it exits the screen.
            QueueFree();
        }
    }


សកម្មភាពកើតឡើងនៅក្នុង ``_physics_process()``។ បន្ទាប់ពីប្រើ ``move_and_collide()`` ប្រសិនបើ
ការប៉ះទង្គិចកើតឡើង វត្ថុ ``KinematicCollision2D`` ត្រូវបានត្រឡប់មកវិញ (បើមិនដូច្នោះទេ តម្លៃត្រឡប់
គឺ ``null``)។

ប្រសិនបើមានការប៉ះទង្គិចដែលត្រឡប់មកវិញ យើងប្រើ ``normal`` នៃការប៉ះទង្គិចដើម្បីឆ្លុះបញ្ចាំង
``velocity`` របស់គ្រាប់កាំភ្លើងជាមួយនឹងវិធីសាស្ត្រ ``Vector2.bounce()``។

ប្រសិនបើវត្ថុប៉ះទង្គិច (``collider``) មានវិធីសាស្ត្រ ``hit``
យើងក៏ហៅវាផងដែរ។ នៅក្នុងគម្រោងឧទាហរណ៍ យើងបានបន្ថែមបែបផែនពណ៌ភ្លឹបភ្លែតៗទៅ
Wall ដើម្បីបង្ហាញពីរឿងនេះ។

.. image:: img/k2d_bullet_bounce.gif

ចលនា Platformer
~~~~~~~~~~~~~~~~

ចូរយើងសាកល្បងឧទាហរណ៍ដ៏ពេញនិយមមួយទៀត៖ 2D platformer។ ``move_and_slide()``
គឺល្អបំផុតសម្រាប់ការរៀបចំ character controller ដែលដំណើរការបានយ៉ាងឆាប់រហ័ស។
ប្រសិនបើអ្នកបានទាញយកគម្រោងគំរូ អ្នកអាចរកឃើញវានៅក្នុង "platformer.tscn"។

សម្រាប់ឧទាហរណ៍នេះ យើងនឹងសន្មត់ថាអ្នកមានកម្រិតដែលធ្វើពីវត្ថុ ``StaticBody2D`` មួយ ឬច្រើន។
ពួកវាអាចមានរូបរាង និងទំហំណាមួយក៏បាន។ នៅក្នុងគម្រោងគំរូ យើងកំពុងប្រើ
:ref:`Polygon2D <class_Polygon2D>` ដើម្បីបង្កើតរូបរាងវេទិកា។

នេះគឺជាកូដសម្រាប់តួអ្នកលេង៖


.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var speed = 300.0
    var jump_speed = -400.0

    func _physics_process(delta):
        # Add the gravity.
        velocity += get_gravity() * delta

        # Handle Jump.
        if Input.is_action_just_pressed("jump") and is_on_floor():
            velocity.y = jump_speed

        # Get the input direction.
        var direction = Input.get_axis("ui_left", "ui_right")
        velocity.x = direction * speed

        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class MyCharacterBody2D : CharacterBody2D
    {
        private float _speed = 100.0f;
        private float _jumpSpeed = -400.0f;

        // Get the gravity from the project settings so you can sync with rigid body nodes.

        public override void _PhysicsProcess(double delta)
        {
            Vector2 velocity = Velocity;

            // Add the gravity.
            velocity += GetGravity() * (float)delta;

            // Handle jump.
            if (Input.IsActionJustPressed("jump") && IsOnFloor())
            {
                velocity.Y = _jumpSpeed;
            }

            // Get the input direction.
            float direction = Input.GetAxis("ui_left", "ui_right");
            velocity.X = direction * _speed;

            Velocity = velocity;
            MoveAndSlide();
        }
    }

.. image:: img/k2d_platform.gif

នៅក្នុងកូដនេះ យើងកំពុងប្រើ ``move_and_slide()`` ដូចបានពិពណ៌នាខាងលើ - ដើម្បីផ្លាស់ទីតួ
តាមបណ្តោយវ៉ិចទ័រល្បឿនរបស់វា ដោយរអិលតាមបណ្តោយផ្ទៃប៉ះទង្គិចណាមួយដូចជាដី
ឬវេទិកា។ យើងក៏កំពុងប្រើ ``is_on_floor()`` ដើម្បីពិនិត្យមើលថាតើគួរអនុញ្ញាតឱ្យលោតឬអត់។
បើគ្មានវាទេ អ្នកនឹងអាច "លោត" នៅកណ្តាលអាកាសបាន; ល្អប្រសិនបើអ្នកកំពុងបង្កើត
Flappy Bird ប៉ុន្តែមិនល្អសម្រាប់ហ្គេម platformer ទេ។

មានច្រើនទៀតដែលត្រូវដាក់បញ្ចូលក្នុងតួអង្គ platformer ពេញលេញ៖ ការបង្កើនល្បឿន (acceleration),
double-jumps, coyote-time និងច្រើនទៀត។ កូដខាងលើគ្រាន់តែជាចំណុចចាប់ផ្តើមប៉ុណ្ណោះ។
អ្នកអាចប្រើវាជាមូលដ្ឋានដើម្បីពង្រីកទៅជាឥរិយាបថចលនាណាមួយដែលអ្នកត្រូវការសម្រាប់
គម្រោងផ្ទាល់ខ្លួនរបស់អ្នក។
