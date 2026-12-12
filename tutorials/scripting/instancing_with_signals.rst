.. meta::
    :keywords: Signal

.. _doc_instancing_with_signals:

ការបង្កើត Instance ជាមួយ Signal
================================

Signal ផ្តល់នូវវិធីមួយដើម្បីផ្តាច់ភាពពឹងផ្អែករវាង game objects ដែលអនុញ្ញាតឱ្យអ្នកជៀសវាងការបង្ខំឱ្យមានការរៀបចំ node ជាប់លាប់។ សញ្ញាមួយដែលបង្ហាញថាអ្នកប្រហែលជាត្រូវការ signal គឺនៅពេលដែលអ្នកឃើញខ្លួនឯងប្រើ ``get_parent()``។ ការយោងដោយផ្ទាល់ទៅកាន់ parent របស់ node មានន័យថាអ្នកមិនអាចផ្លាស់ទី node នោះទៅទីតាំងផ្សេងទៀតនៅក្នុង scene tree បានយ៉ាងងាយស្រួលនោះទេ។ នេះអាចជាបញ្ហាជាពិសេសនៅពេលអ្នកកំពុងបង្កើត instance នៃវត្ថុនៅពេលដំណើរការ (runtime) ហើយចង់ដាក់ពួកវានៅទីតាំងណាមួយតាមចិត្តនៅក្នុង scene tree ដែលកំពុងដំណើរការ។

ខាងក្រោមនេះ យើងនឹងពិចារណាឧទាហរណ៍នៃស្ថានភាពបែបនេះ៖ ការបាញ់គ្រាប់កាំភ្លើង។

ឧទាហរណ៍ការបាញ់
----------------

ពិចារណាតួអង្គអ្នកលេងម្នាក់ដែលអាចបង្វិល និងបាញ់ទៅរកទិសដៅកណ្តុរ។ រាល់ពេលដែលប៊ូតុងកណ្តុរត្រូវបានចុច យើងបង្កើត instance នៃគ្រាប់កាំភ្លើងនៅទីតាំងរបស់អ្នកលេង។ សូមមើល :ref:`doc_instancing` សម្រាប់ព័ត៌មានលម្អិត។

យើងនឹងប្រើ ``Area2D`` សម្រាប់គ្រាប់កាំភ្លើង ដែលផ្លាស់ទីជាបន្ទាត់ត្រង់ក្នុងល្បឿន (velocity) ដែលបានកំណត់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Area2D

    var velocity = Vector2.RIGHT

    func _physics_process(delta):
        position += velocity * delta

 .. code-tab:: csharp

    using Godot;

    public partial class Bullet : Area2D
    {
        public Vector2 Velocity { get; set; } = Vector2.Right;

        public override void _PhysicsProcess(double delta)
        {
            Position += Velocity * (float)delta;
        }
    }

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើគ្រាប់កាំភ្លើងត្រូវបានបន្ថែមជាកូនរបស់អ្នកលេង នោះពួកវានឹងនៅតែ "ជាប់" ជាមួយអ្នកលេងនៅពេលដែលគាត់បង្វិល៖

.. image:: img/signals_shoot1.gif

ជំនួសវិញ យើងត្រូវការឱ្យគ្រាប់កាំភ្លើងឯករាជ្យពីចលនារបស់អ្នកលេង - នៅពេលបាញ់ចេញហើយ ពួកវាគួរតែបន្តធ្វើដំណើរជាបន្ទាត់ត្រង់ ហើយអ្នកលេងមិនអាចប៉ះពាល់ពួកវាបានទៀតទេ។ ជំនួសឱ្យការបន្ថែមទៅក្នុង scene tree ជាកូនរបស់អ្នកលេង វាសមហេតុផលជាងក្នុងការបន្ថែមគ្រាប់កាំភ្លើងជាកូននៃ scene ហ្គេម "មេ" (main) ដែលអាចជា parent របស់អ្នកលេង ឬនៅខ្ពស់ជាងនេះទៅទៀតនៅក្នុង tree។

អ្នកអាចធ្វើដូចនេះបានដោយបន្ថែមគ្រាប់កាំភ្លើងទៅ scene មេដោយផ្ទាល់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var bullet_instance = Bullet.instantiate()
    get_parent().add_child(bullet_instance)

 .. code-tab:: csharp

    Node bulletInstance = Bullet.Instantiate();
    GetParent().AddChild(bulletInstance);

ទោះជាយ៉ាងណា នេះនឹងនាំឱ្យមានបញ្ហាផ្សេងទៀត។ ឥឡូវនេះ ប្រសិនបើអ្នកព្យាយាមសាកល្បង scene "Player" របស់អ្នកដោយឯករាជ្យ វានឹងគាំងនៅពេលបាញ់ ព្រោះគ្មាន parent node ដើម្បីចូលប្រើឡើយ។ នេះធ្វើឱ្យកាន់តែពិបាកក្នុងការសាកល្បងកូដអ្នកលេងរបស់អ្នកដោយឯករាជ្យ ហើយក៏មានន័យថា ប្រសិនបើអ្នកសម្រេចចិត្តផ្លាស់ប្តូររចនាសម្ព័ន្ធ node នៃ scene មេរបស់អ្នក នោះ parent របស់អ្នកលេងប្រហែលជាលែងជា node ដែលសមស្របដើម្បីទទួលគ្រាប់កាំភ្លើងទៀតហើយ។

ដំណោះស្រាយចំពោះបញ្ហានេះគឺប្រើ signal ដើម្បី "បញ្ចេញ" (emit) គ្រាប់កាំភ្លើងចេញពីអ្នកលេង។ ពេលនោះអ្នកលេងមិនចាំបាច់ "ដឹង" ថាមានអ្វីកើតឡើងចំពោះគ្រាប់កាំភ្លើងបន្ទាប់ពីនោះទេ - node ណាក៏ដោយដែលភ្ជាប់ទៅ signal អាច "ទទួល" គ្រាប់កាំភ្លើង និងធ្វើសកម្មភាពសមស្របដើម្បីបង្កើតពួកវា (spawn)។

នេះគឺជាកូដសម្រាប់អ្នកលេងដោយប្រើ signal ដើម្បីបញ្ចេញគ្រាប់កាំភ្លើង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

    signal shoot(bullet, direction, location)

    var Bullet = preload("res://bullet.tscn")

    func _input(event):
        if event is InputEventMouseButton:
            if event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
                shoot.emit(Bullet, rotation, position)

    func _process(delta):
        look_at(get_global_mouse_position())

 .. code-tab:: csharp

    using Godot;

    public partial class Player : Sprite2D
    {
        [Signal]
        public delegate void ShootEventHandler(PackedScene bullet, float direction, Vector2 location);

        private PackedScene _bullet = GD.Load<PackedScene>("res://Bullet.tscn");

        public override void _Input(InputEvent @event)
        {
            if (@event is InputEventMouseButton mouseButton)
            {
                if (mouseButton.ButtonIndex == MouseButton.Left && mouseButton.Pressed)
                {
                    EmitSignal(SignalName.Shoot, _bullet, Rotation, Position);
                }
            }
        }

        public override void _Process(double delta)
        {
            LookAt(GetGlobalMousePosition());
        }
    }

នៅក្នុង scene មេ បន្ទាប់មកយើងភ្ជាប់ signal របស់អ្នកលេង (វានឹងបង្ហាញនៅក្នុងផ្ទាំង "Node" នៃ Inspector)

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_player_shoot(Bullet, direction, location):
        var spawned_bullet = Bullet.instantiate()
        add_child(spawned_bullet)
        spawned_bullet.rotation = direction
        spawned_bullet.position = location
        spawned_bullet.velocity = spawned_bullet.velocity.rotated(direction)

 .. code-tab:: csharp

    private void OnPlayerShoot(PackedScene bullet, float direction, Vector2 location)
    {
        var spawnedBullet = bullet.Instantiate<Bullet>();
        AddChild(spawnedBullet);
        spawnedBullet.Rotation = direction;
        spawnedBullet.Position = location;
        spawnedBullet.Velocity = spawnedBullet.Velocity.Rotated(direction);
    }

ឥឡូវនេះ គ្រាប់កាំភ្លើងនឹងរក្សាចលនាផ្ទាល់ខ្លួនរបស់វាដោយឯករាជ្យពីការបង្វិលរបស់អ្នកលេង៖

.. image:: img/signals_shoot2.gif
