.. Intention: only introduce one necessary input method at this point. The
   Inputs section of the docs should provide more guides comparing the various
   tools you have to manage the complexity of user input.

.. _doc_scripting_player_input:

ការស្តាប់ការបញ្ចូលពីអ្នកលេង (Listening to player input)
=======================================================

បន្តពីមេរៀនមុន :ref:`doc_scripting_first_script` សូមពិនិត្យមើលមុខងារសំខាន់មួយទៀតនៃហ្គេមណាមួយ៖ ការផ្តល់ការគ្រប់គ្រងដល់អ្នកលេង។ ដើម្បីបន្ថែមមុខងារនេះ យើងត្រូវកែប្រែកូដ ``sprite_2d.gd`` របស់យើង។

.. image:: img/scripting_first_script_moving_with_input.gif

អ្នកមានឧបករណ៍សំខាន់ពីរដើម្បីដំណើរការការបញ្ចូលរបស់អ្នកលេងនៅក្នុង Godot៖

1. Input callbacks ដែលមានស្រាប់ ជាចម្បង ``_unhandled_input()``។ ដូចគ្នានឹង ``_process()`` ដែរ វាគឺជា built-in virtual function ដែល Godot ហៅរៀងរាល់ពេលដែលអ្នកលេងចុចគ្រាប់ចុចមួយ។ វាជាឧបករណ៍ដែលអ្នកចង់ប្រើដើម្បីឆ្លើយតបទៅនឹងព្រឹត្តិការណ៍ដែលមិនកើតឡើងរៀងរាល់ frame ដូចជាការចុច :kbd:`Space` ដើម្បីលោត។ ដើម្បីស្វែងយល់បន្ថែមអំពី input callbacks សូមមើល :ref:`doc_inputevent`។
2. ``Input`` singleton។ Singleton គឺជា object ដែលអាចចូលប្រើបានជាសកល (globally accessible)។ Godot ផ្តល់សិទ្ធិចូលប្រើវាជាច្រើននៅក្នុងស្គ្រីប។ វាជាឧបករណ៍ត្រឹមត្រូវដើម្បីពិនិត្យមើលការបញ្ចូលរៀងរាល់ frame។

យើងនឹងប្រើ ``Input`` singleton នៅទីនេះ ព្រោះយើងត្រូវដឹងថាតើអ្នកលេងចង់បត់ ឬផ្លាស់ទីរៀងរាល់ frame ដែរឬទេ។

សម្រាប់ការបត់ យើងគួរប្រើអថេរថ្មីមួយ៖ ``direction``។ នៅក្នុង function ``_process()`` របស់យើង សូមជំនួសបន្ទាត់ ``rotation += angular_speed * delta`` ដោយកូដខាងក្រោម។

.. tabs::
 .. code-tab:: gdscript GDScript

    var direction = 0
    if Input.is_action_pressed("ui_left"):
        direction = -1
    if Input.is_action_pressed("ui_right"):
        direction = 1

    rotation += angular_speed * direction * delta

 .. code-tab:: csharp C#

    var direction = 0;
    if (Input.IsActionPressed("ui_left"))
    {
        direction = -1;
    }
    if (Input.IsActionPressed("ui_right"))
    {
        direction = 1;
    }

    Rotation += _angularSpeed * direction * (float)delta;

អថេរក្នុងស្រុក ``direction`` របស់យើង គឺជាមេគុណដែលតំណាងឱ្យទិសដៅដែលអ្នកលេងចង់បត់។ តម្លៃ ``0`` មានន័យថាអ្នកលេងមិនបានចុចគ្រាប់ចុចព្រួញឆ្វេង ឬស្តាំទេ។ តម្លៃ ``1`` មានន័យថាអ្នកលេងចង់បត់ស្តាំ ហើយ ``-1`` មានន័យថាពួកគេចង់បត់ឆ្វេង។

ដើម្បីបង្កើតតម្លៃទាំងនេះ យើងណែនាំលក្ខខណ្ឌ (conditional statements) និងការប្រើប្រាស់ ``Input``។ លក្ខខណ្ឌចាប់ផ្តើមដោយពាក្យគន្លឹះ ``if`` នៅក្នុង GDScript ហើយបញ្ចប់ដោយសញ្ញាចុចពីរ (colon)។ លក្ខខណ្ឌគឺជាកន្សោមជាក់លាក់រវាងពាក្យគន្លឹះ និងសញ្ញាចុចពីរនៅចុងបន្ទាត់។

ដើម្បីពិនិត្យមើលថាតើគ្រាប់ចុចមួយត្រូវបានចុចនៅក្នុង frame នេះឬអត់ យើងហៅ ``Input.is_action_pressed()``។ Method នេះទទួលយកខ្សែអក្សរ (text string) ដែលតំណាងឱ្យសកម្មភាពបញ្ចូល (input action) ហើយត្រឡប់ ``true`` ប្រសិនបើសកម្មភាពត្រូវបានចុច, ``false`` ប្រសិនបើមិនត្រូវបានចុច។

សកម្មភាពទាំងពីរដែលយើងប្រើខាងលើ, "ui_left" និង "ui_right", ត្រូវបានកំណត់ជាមុននៅក្នុងរាល់គម្រោង Godot។ ពួកវាដំណើរការរៀងគ្នានៅពេលអ្នកលេងចុចព្រួញឆ្វេង និងស្តាំនៅលើក្តារចុច ឬឆ្វេង និងស្តាំនៅលើ D-pad របស់ gamepad។

.. note:: អ្នកអាចមើល និងកែសម្រួលសកម្មភាពបញ្ចូលនៅក្នុងគម្រោងរបស់អ្នកដោយចូលទៅកាន់ :menu:`Project > Project Settings` ហើយចុចលើផ្ទាំង :ui:`Input Map`។

ជាចុងក្រោយ យើងប្រើ ``direction`` ជាមេគុណនៅពេលយើងធ្វើបច្ចុប្បន្នភាព ``rotation`` របស់ node៖ ``rotation += angular_speed * direction * delta``។

ដាក់ comment លើបន្ទាត់ ``var velocity = Vector2.UP.rotated(rotation) * speed`` និង ``position += velocity * delta`` ដូចនេះ៖

.. tabs::

 .. code-tab:: gdscript GDScript

    #var velocity = Vector2.UP.rotated(rotation) * speed

    #position += velocity * delta

 .. code-tab:: csharp C#

    //var velocity = Vector2.Up.Rotated(Rotation) * _speed;

    //Position += velocity * (float)delta;

នេះនឹងមិនអើពើកូដដែលបានផ្លាស់ទីទីតាំងរូបតំណាងជារង្វង់ដោយគ្មានការបញ្ចូលពីអ្នកប្រើប្រាស់ពីលំហាត់មុន។

ប្រសិនបើអ្នកដំណើរការ scene ជាមួយកូដនេះ រូបតំណាងគួរតែវិលនៅពេលអ្នកចុច :kbd:`Left` និង :kbd:`Right`។

ការផ្លាស់ទីនៅពេលចុច "up"
---------------------------

ដើម្បីផ្លាស់ទីតែនៅពេលចុចគ្រាប់ចុចមួយ យើងត្រូវកែប្រែកូដដែលគណនាល្បឿន (velocity)។ ដក comment ចេញពីកូដ ហើយជំនួសបន្ទាត់ដែលចាប់ផ្តើមដោយ ``var velocity`` ជាមួយកូដខាងក្រោម។

.. tabs::
 .. code-tab:: gdscript GDScript

    var velocity = Vector2.ZERO
    if Input.is_action_pressed("ui_up"):
        velocity = Vector2.UP.rotated(rotation) * speed

 .. code-tab:: csharp C#

    var velocity = Vector2.Zero;
    if (Input.IsActionPressed("ui_up"))
    {
        velocity = Vector2.Up.Rotated(Rotation) * _speed;
    }

យើងចាប់ផ្តើម ``velocity`` ជាមួយតម្លៃ ``Vector2.ZERO`` ដែលជា constant មួយទៀតនៃប្រភេទ ``Vector`` ដែលមានស្រាប់ ដែលតំណាងឱ្យវ៉ិចទ័រ 2D ដែលមានប្រវែង 0។

ប្រសិនបើអ្នកលេងចុចសកម្មភាព "ui_up" បន្ទាប់មកយើងធ្វើបច្ចុប្បន្នភាពតម្លៃរបស់ velocity ដែលធ្វើឱ្យ sprite ផ្លាស់ទីទៅមុខ។

ស្គ្រីបពេញលេញ
-------------

ខាងក្រោមនេះគឺជាឯកសារ ``sprite_2d.gd`` ពេញលេញសម្រាប់ជាឯកសារយោង។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

    var speed = 400
    var angular_speed = PI


    func _process(delta):
        var direction = 0
        if Input.is_action_pressed("ui_left"):
            direction = -1
        if Input.is_action_pressed("ui_right"):
            direction = 1

        rotation += angular_speed * direction * delta

        var velocity = Vector2.ZERO
        if Input.is_action_pressed("ui_up"):
            velocity = Vector2.UP.rotated(rotation) * speed

        position += velocity * delta

 .. code-tab:: csharp C#

    using Godot;

    public partial class MySprite2D : Sprite2D
    {
        private float _speed = 400;
        private float _angularSpeed = Mathf.Pi;

        public override void _Process(double delta)
        {
            var direction = 0;
            if (Input.IsActionPressed("ui_left"))
            {
                direction = -1;
            }
            if (Input.IsActionPressed("ui_right"))
            {
                direction = 1;
            }

            Rotation += _angularSpeed * direction * (float)delta;

            var velocity = Vector2.Zero;
            if (Input.IsActionPressed("ui_up"))
            {
                velocity = Vector2.Up.Rotated(Rotation) * _speed;
            }

            Position += velocity * (float)delta;
        }
    }

ប្រសិនបើអ្នកដំណើរការ scene ឥឡូវនេះអ្នកគួរតែអាចបង្វិលដោយប្រើគ្រាប់ចុចព្រួញឆ្វេង និងស្តាំ ហើយផ្លាស់ទីទៅមុខដោយចុច :kbd:`Up`។

.. image:: img/scripting_first_script_moving_with_input.gif

សង្ខេប
------

សរុបមក រាល់ស្គ្រីបនៅក្នុង Godot តំណាងឱ្យ class មួយ ហើយពង្រីក class ដែលមានស្រាប់មួយរបស់ម៉ាស៊ីនហ្គេម។ ប្រភេទ node ដែល classes របស់អ្នកទទួលមរតក ផ្តល់ឱ្យអ្នកនូវសិទ្ធិចូលប្រើ properties ដូចជា ``rotation`` និង ``position`` នៅក្នុងករណី sprite របស់យើង។ អ្នកក៏ទទួលមរតក functions ជាច្រើនផងដែរ ដែលយើងមិនបានប្រើនៅក្នុងឧទាហរណ៍នេះ។

នៅក្នុង GDScript អថេរដែលអ្នកដាក់នៅផ្នែកខាងលើនៃឯកសារគឺជា properties នៃ class របស់អ្នក ដែលហៅផងដែរថា member variables។ ក្រៅពីអថេរ អ្នកអាចកំណត់ functions ដែលភាគច្រើននឹងក្លាយជា methods នៃ classes របស់អ្នក។

Godot ផ្តល់នូវ virtual functions ជាច្រើនដែលអ្នកអាចកំណត់ដើម្បីភ្ជាប់ class របស់អ្នកជាមួយម៉ាស៊ីនហ្គេម។ ទាំងនេះរួមមាន ``_process()`` ដើម្បីអនុវត្តការផ្លាស់ប្តូរទៅលើ node រៀងរាល់ frame និង ``_unhandled_input()`` ដើម្បីទទួលព្រឹត្តិការណ៍បញ្ចូលដូចជាការចុចគ្រាប់ចុច និងប៊ូតុងពីអ្នកប្រើប្រាស់។ មានច្រើនទៀត។

``Input`` singleton អនុញ្ញាតឱ្យអ្នកឆ្លើយតបទៅនឹងការបញ្ចូលរបស់អ្នកលេងនៅកន្លែងណាក៏បានក្នុងកូដរបស់អ្នក។ ជាពិសេស អ្នកនឹងបានប្រើវានៅក្នុង loop ``_process()``។

នៅក្នុងមេរៀនបន្ទាប់ :ref:`doc_signals` យើងនឹងបន្តពីទំនាក់ទំនងរវាងស្គ្រីប និង nodes ដោយឱ្យ nodes របស់យើងបង្កឱ្យកូដដំណើរការនៅក្នុងស្គ្រីប។
