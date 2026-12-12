.. _doc_2d_sprite_animation:

ចលនា Sprite 2D (2D sprite animation)
====================================

សេចក្តីផ្តើម
------------

នៅក្នុងមេរៀននេះ អ្នកនឹងរៀនពីរបៀបបង្កើតតួអង្គមានចលនា 2D
ជាមួយថ្នាក់ AnimatedSprite2D និង AnimationPlayer។
ជាធម្មតា នៅពេលអ្នកបង្កើត ឬទាញយកតួអង្គមានចលនា
វានឹងមកក្នុងទម្រង់មួយក្នុងចំណោមទម្រង់ពីរ៖ ជារូបភាពនីមួយៗដាច់ដោយឡែកពីគ្នា ឬជា sprite sheet តែមួយ
ដែលមានស៊ុមចលនាទាំងអស់។
ទាំងពីរនេះអាចធ្វើឱ្យមានចលនានៅក្នុង Godot ជាមួយថ្នាក់ AnimatedSprite2D។

ដំបូង យើងនឹងប្រើ :ref:`AnimatedSprite2D <class_AnimatedSprite2D>` ដើម្បីធ្វើឱ្យបណ្តុំនៃរូបភាពនីមួយៗមានចលនា។
បន្ទាប់មក យើងនឹងធ្វើឱ្យ sprite sheet មានចលនាដោយប្រើថ្នាក់នេះ។
ជាចុងក្រោយ យើងនឹងរៀនវិធីមួយទៀតដើម្បីធ្វើឱ្យ sprite sheet មានចលនា
ជាមួយ :ref:`AnimationPlayer <class_AnimationPlayer>` និងលក្ខណៈសម្បត្តិ *Animation*
របស់ :ref:`Sprite2D <class_Sprite2D>`។

.. note:: ស្នាដៃសិល្បៈសម្រាប់ឧទាហរណ៍ខាងក្រោមដោយ https://opengameart.org/users/ansimuz និង tgfcoder។

រូបភាពនីមួយៗជាមួយ AnimatedSprite2D
-----------------------------------

ក្នុងស្ថានភាពនេះ អ្នកមានបណ្តុំនៃរូបភាព ដែលរូបភាពនីមួយៗមានស៊ុមចលនាមួយរបស់តួអង្គរបស់អ្នក។ សម្រាប់ឧទាហរណ៍នេះ យើងនឹងប្រើចលនាខាងក្រោម៖

.. image:: img/2d_animation_run_preview.gif

អ្នកអាចទាញយករូបភាពនៅទីនេះ៖
`2d_sprite_animation_assets.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/2d_sprite_animation_assets.zip>`_

ពន្លារូបភាព (Unzip) ហើយដាក់វាទៅក្នុងថតគម្រោងរបស់អ្នក។ រៀបចំមែកធាងឈុត (scene tree) របស់អ្នកជាមួយណូតខាងក្រោម៖

.. image:: img/2d_animation_tree1.webp

.. note:: ណូតឫសក៏អាចជា :ref:`Area2D <class_Area2D>` ឬ
          :ref:`RigidBody2D <class_RigidBody2D>` ផងដែរ។ ចលនានឹងនៅតែត្រូវបានបង្កើតតាមរបៀបដូចគ្នា។ នៅពេលចលនាត្រូវបានបញ្ចប់ អ្នកអាចផ្តល់រូបរាង (shape) ទៅឱ្យ CollisionShape2D។ សូមមើល
          :ref:`Physics Introduction <doc_physics_introduction>` សម្រាប់ព័ត៌មានបន្ថែម។

ឥឡូវជ្រើសរើស ``AnimatedSprite2D`` បន្ទាប់មករកមើលផ្ទាំង SpriteFrames នៅផ្នែកខាងក្រោមនៃកម្មវិធីកែសម្រួល៖

.. image:: img/2d_animation_spriteframes.webp

ពី FileSystem dock នៅផ្នែកខាងឆ្វេង អូសរូបភាពទាំង 8 ចូលទៅក្នុងផ្នែកកណ្តាលនៃផ្ទាំង SpriteFrames។ នៅផ្នែកខាងឆ្វេង ប្តូរឈ្មោះចលនាពី "default" ទៅជា "run"។

.. image:: img/2d_animation_spriteframes_done.webp

ប្រើប៊ូតុង "Play" នៅផ្នែកខាងលើខាងស្តាំនៃប្រអប់បញ្ចូល *Filter Animations* ដើម្បីមើលចលនាជាមុន។
ឥឡូវអ្នកគួរតែឃើញចលនាកំពុងចាក់នៅក្នុង viewport។
ទោះជាយ៉ាងណាក៏ដោយ វារៀងយឺតបន្តិច។ ដើម្បីកែតម្រូវបញ្ហានេះ
ប្តូរការកំណត់ *Speed (FPS)* នៅក្នុងផ្ទាំង SpriteFrames ទៅ 10។

អ្នកអាចបន្ថែមចលនាបន្ថែមទៀតដោយចុចប៊ូតុង "Add Animation" ហើយបន្ថែមរូបភាពបន្ថែម។

ការគ្រប់គ្រងចលនា
~~~~~~~~~~~~~~~~

នៅពេលចលនាត្រូវបានបញ្ចប់ អ្នកអាចគ្រប់គ្រងចលនាតាមរយៈកូដដោយប្រើវិធីសាស្ត្រ ``play()`` និង ``stop()``។ នេះគឺជាឧទាហរណ៍ខ្លីមួយដើម្បីចាក់ចលនានៅពេលគ្រាប់ចុចព្រួញខាងស្តាំត្រូវបានចុចសង្កត់ ហើយបញ្ឈប់វានៅពេលគ្រាប់ចុចត្រូវបានលែង។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @onready var _animated_sprite = $AnimatedSprite2D

    func _process(_delta):
        if Input.is_action_pressed("ui_right"):
            _animated_sprite.play("run")
        else:
            _animated_sprite.stop()

 .. code-tab:: csharp

    using Godot;

    public partial class Character : CharacterBody2D
    {
        private AnimatedSprite2D _animatedSprite;

        public override void _Ready()
        {
            _animatedSprite = GetNode<AnimatedSprite2D>("AnimatedSprite2D");
        }

        public override void _Process(double delta)
        {
            if (Input.IsActionPressed("ui_right"))
            {
                _animatedSprite.Play("run");
            }
            else
            {
                _animatedSprite.Stop();
            }
        }
    }


Sprite sheet ជាមួយ AnimatedSprite2D
------------------------------------

អ្នកក៏អាចធ្វើឱ្យមានចលនាយ៉ាងងាយស្រួលពី sprite sheet ជាមួយថ្នាក់ ``AnimatedSprite2D``។
យើងនឹងប្រើ sprite sheet ជាកម្មសិទ្ធិសាធារណៈនេះ៖

.. image:: img/2d_animation_frog_spritesheet.png

ចុចកណ្តុរស្តាំលើរូបភាពហើយជ្រើសរើស "Save Image As" ដើម្បីទាញយកវា
ហើយបន្ទាប់មកចម្លងរូបភាពនោះទៅក្នុងថតគម្រោងរបស់អ្នក។

រៀបចំមែកធាងឈុតរបស់អ្នកតាមរបៀបដូចគ្នាដែលអ្នកបានធ្វើពីមុននៅពេលប្រើរូបភាពនីមួយៗ។
ជ្រើសរើស ``AnimatedSprite2D`` ហើយនៅក្នុងលក្ខណៈសម្បត្តិ *SpriteFrames* របស់វា ជ្រើសរើស "New SpriteFrames"។

ចុចលើធនធាន SpriteFrames ថ្មី។
លើកនេះ នៅពេលផ្ទាំងខាងក្រោមបង្ហាញឡើង ជ្រើសរើស "Add frames from a Sprite Sheet"។

.. image:: img/2d_animation_add_from_spritesheet.webp

អ្នកនឹងត្រូវបានស្នើសុំឱ្យបើកឯកសារមួយ។ ជ្រើសរើស sprite sheet របស់អ្នក។

បង្អួចថ្មីមួយនឹងបើកឡើង ដោយបង្ហាញ sprite sheet របស់អ្នក។
រឿងដំបូងដែលអ្នកនឹងត្រូវធ្វើគឺផ្លាស់ប្តូរចំនួនរូបភាពបញ្ឈរ និងផ្តេកនៅក្នុង sprite sheet របស់អ្នក។
នៅក្នុង sprite sheet នេះ យើងមានរូបភាពបួនតាមទិសផ្តេក និងរូបភាពពីរតាមទិសបញ្ឈរ។

.. image:: img/2d_animation_spritesheet_select_rows.webp

បន្ទាប់មក ជ្រើសរើសស៊ុមពី sprite sheet ដែលអ្នកចង់បញ្ចូលក្នុងចលនារបស់អ្នក។
យើងនឹងជ្រើសរើសស៊ុមខាងលើទាំងបួន បន្ទាប់មកចុច "Add 4 frames" ដើម្បីបង្កើតចលនា។

.. image:: img/2d_animation_spritesheet_selectframes.webp

ឥឡូវអ្នកនឹងឃើញចលនារបស់អ្នកនៅក្រោមបញ្ជីចលនាក្នុងផ្ទាំងខាងក្រោម។
ចុចពីរដងលើ default ដើម្បីប្តូរឈ្មោះចលនាទៅជា jump។

.. image:: img/2d_animation_spritesheet_animation.webp

ជាចុងក្រោយ ចុចប៊ូតុងចាក់ (play) នៅលើកម្មវិធីកែសម្រួល SpriteFrames ដើម្បីមើលកង្កែបរបស់អ្នកលោត!

.. image:: img/2d_animation_play_spritesheet_animation.webp


Sprite sheet ជាមួយ AnimationPlayer
-----------------------------------

វិធីមួយទៀតដែលអ្នកអាចធ្វើឱ្យមានចលនានៅពេលប្រើ sprite sheet គឺត្រូវប្រើណូត
:ref:`Sprite2D <class_Sprite2D>` ស្តង់ដារដើម្បីបង្ហាញ texture ហើយបន្ទាប់មកធ្វើឱ្យការផ្លាស់ប្តូរពី texture មួយទៅ texture មួយទៀតមានចលនាជាមួយ :ref:`AnimationPlayer <class_AnimationPlayer>`។

ពិចារណា sprite sheet នេះ ដែលមាន 6 ស៊ុមនៃចលនា៖

.. image:: img/2d_animation_player-run.png

ចុចកណ្តុរស្តាំលើរូបភាពហើយជ្រើសរើស "Save Image As" ដើម្បីទាញយក បន្ទាប់មកចម្លងរូបភាពទៅក្នុងថតគម្រោងរបស់អ្នក។

គោលដៅរបស់យើងគឺបង្ហាញរូបភាពទាំងនេះជាបន្តបន្ទាប់ជាលក្ខណៈវិលជុំ (loop)។ ចាប់ផ្តើមដោយរៀបចំមែកធាងឈុតរបស់អ្នក៖

.. image:: img/2d_animation_tree2.webp

.. note:: ណូតឫសក៏អាចជា :ref:`Area2D <class_Area2D>` ឬ
          :ref:`RigidBody2D <class_RigidBody2D>` ផងដែរ។ ចលនានឹងនៅតែត្រូវបានបង្កើតតាមរបៀបដូចគ្នា។ នៅពេលចលនាត្រូវបានបញ្ចប់ អ្នកអាចផ្តល់រូបរាង (shape) ទៅឱ្យ CollisionShape2D។ សូមមើល
          :ref:`Physics Introduction <doc_physics_introduction>` សម្រាប់ព័ត៌មានបន្ថែម។

អូស spritesheet ចូលទៅក្នុងលក្ខណៈសម្បត្តិ *Texture* របស់ Sprite នោះអ្នកនឹងឃើញ sheet ទាំងមូលបង្ហាញនៅលើអេក្រង់។ ដើម្បីកាត់វាទៅជាស៊ុមនីមួយៗ សូមពង្រីកផ្នែក *Animation* នៅក្នុង Inspector ហើយកំណត់ *Hframes* ទៅ ``6``។
*Hframes* និង *Vframes* គឺជាចំនួនស៊ុមផ្តេក និងបញ្ឈរនៅក្នុង sprite sheet របស់អ្នក។

.. image:: img/2d_animation_setframes.webp

ឥឡូវសាកល្បងផ្លាស់ប្តូរតម្លៃនៃលក្ខណៈសម្បត្តិ *Frame*។ អ្នកនឹងឃើញថាវាមានចន្លោះពី ``0`` ដល់ ``5`` ហើយរូបភាពដែលបង្ហាញដោយ Sprite2D ផ្លាស់ប្តូរទៅតាមនោះ។
នេះគឺជាលក្ខណៈសម្បត្តិដែលយើងនឹងធ្វើឱ្យមានចលនា។

ជ្រើសរើស ``AnimationPlayer`` ហើយចុចប៊ូតុង "Animation" បន្ទាប់មកចុច "New"។ ដាក់ឈ្មោះចលនាថ្មីថា "walk"។ កំណត់ប្រវែងចលនាទៅ ``0.6`` ហើយចុចប៊ូតុង "Loop" ដើម្បីឱ្យចលនារបស់យើងធ្វើឡើងវិញ។

.. image:: img/2d_animation_new_animation.webp

ឥឡូវជ្រើសរើសណូត ``Sprite2D`` ហើយចុចរូបតំណាងកូនសោ (key icon) ដើម្បីបន្ថែម track ថ្មី។

.. image:: img/2d_animation_new_track.webp

បន្តបន្ថែមស៊ុមនៅចំណុចនីមួយៗក្នុងបន្ទាត់ពេលវេលា (``0.1`` វិនាទីតាមលំនាំដើម) រហូតដល់អ្នកមានស៊ុមទាំងអស់ពី 0 ដល់ 5។ អ្នកនឹងឃើញស៊ុមពិតជាបង្ហាញឡើងនៅក្នុង animation track៖

.. image:: img/2d_animation_full_animation.webp

ចុច "Play" នៅលើចលនាដើម្បីមើលថាតើវាមើលទៅដូចម្តេច។

.. image:: img/2d_animation_running.gif

ការគ្រប់គ្រងចលនា AnimationPlayer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដូចគ្នានឹង AnimatedSprite2D ដែរ អ្នកអាចគ្រប់គ្រងចលនាតាមរយៈកូដដោយប្រើវិធីសាស្ត្រ ``play()`` និង ``stop()``។ ម្តងទៀត នេះគឺជាឧទាហរណ៍មួយដើម្បីចាក់ចលនានៅពេលគ្រាប់ចុចព្រួញខាងស្តាំត្រូវបានចុចសង្កត់ ហើយបញ្ឈប់វានៅពេលគ្រាប់ចុចត្រូវបានលែង។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    @onready var _animation_player = $AnimationPlayer

    func _process(_delta):
        if Input.is_action_pressed("ui_right"):
            _animation_player.play("walk")
        else:
            _animation_player.stop()

 .. code-tab:: csharp

    using Godot;

    public partial class Character : CharacterBody2D
    {
        private AnimationPlayer _animationPlayer;

        public override void _Ready()
        {
            _animationPlayer = GetNode<AnimationPlayer>("AnimationPlayer");
        }

        public override void _Process(double delta)
        {
            if (Input.IsActionPressed("ui_right"))
            {
                _animationPlayer.Play("walk");
            }
            else
            {
                _animationPlayer.Stop();
            }
        }
    }

.. note:: ប្រសិនបើធ្វើបច្ចុប្បន្នភាពទាំងចលនា និងលក្ខណៈសម្បត្តិដាច់ដោយឡែកមួយក្នុងពេលតែមួយ
          (ឧទាហរណ៍ ហ្គេម platformer អាចធ្វើបច្ចុប្បន្នភាពលក្ខណៈសម្បត្តិ ``h_flip``/``v_flip`` របស់ sprite
          នៅពេលតួអង្គបែរខ្លួនខណៈពេលចាប់ផ្តើមចលនា 'បែរខ្លួន')
          វាសំខាន់ណាស់ក្នុងការចងចាំថា ``play()`` មិនត្រូវបានអនុវត្តភ្លាមៗនោះទេ។
          ផ្ទុយទៅវិញ វាត្រូវបានអនុវត្តនៅពេលបន្ទាប់ដែល :ref:`AnimationPlayer <class_AnimationPlayer>` ត្រូវបានដំណើរការ។
          វាអាចបញ្ចប់នៅលើស៊ុមបន្ទាប់ ដែលបណ្តាលឱ្យមានស៊ុម 'ភ្លាត់ (glitch)'
          ដែលការផ្លាស់ប្តូរលក្ខណៈសម្បត្តិត្រូវបានអនុវត្ត ប៉ុន្តែចលនាមិនត្រូវបានអនុវត្តទេ។
          ប្រសិនបើបញ្ហានេះកើតឡើង បន្ទាប់ពីហៅ ``play()`` អ្នកអាចហៅ ``advance(0)``
          ដើម្បីធ្វើបច្ចុប្បន្នភាពចលនាភ្លាមៗ។

សេចក្តីសង្ខេប
-------------

ឧទាហរណ៍ទាំងនេះបង្ហាញពីថ្នាក់ពីរដែលអ្នកអាចប្រើនៅក្នុង Godot សម្រាប់ចលនា 2D។
``AnimationPlayer`` មានភាពស្មុគស្មាញជាង ``AnimatedSprite2D`` បន្តិច
ប៉ុន្តែវាផ្តល់នូវមុខងារបន្ថែម ដោយសារអ្នកក៏អាចធ្វើឱ្យលក្ខណៈសម្បត្តិផ្សេងទៀតដូចជាទីតាំង ឬមាត្រដ្ឋានមានចលនាផងដែរ។
ថ្នាក់ ``AnimationPlayer`` ក៏អាចត្រូវបានប្រើជាមួយ ``AnimatedSprite2D`` ផងដែរ។
សូមសាកល្បងដើម្បីមើលថាអ្វីដែលដំណើរការល្អបំផុតសម្រាប់តម្រូវការរបស់អ្នក។
