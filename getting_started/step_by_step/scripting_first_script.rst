..
    Intention:

    - Giving a *short* and sweet hands-on intro to GDScript. The page should
      focus on working in the code editor.
    - We assume the reader has programming foundations. If you don't, consider
      taking the course we recommend in the :ref:`introduction to Godot page <doc_introduction_learning_programming>`.

    Techniques:

    - Creating a sprite.
    - Creating a script.
    - _init() and _process().
    - Moving an object on screen.

.. _doc_scripting_first_script:

ការបង្កើតស្គ្រីបដំបូងរបស់អ្នក
=============================

នៅក្នុងមេរៀននេះ អ្នកនឹងសរសេរកូដស្គ្រីបដំបូងរបស់អ្នកដើម្បីធ្វើឱ្យរូបតំណាង Godot វិលជារង្វង់។ ដូចដែលយើងបានលើកឡើង :ref:`នៅក្នុងសេចក្តីផ្តើម <doc_introduction_learning_programming>` យើងសន្មត់ថាអ្នកមានមូលដ្ឋានគ្រឹះនៃការសរសេរកម្មវិធីរួចហើយ។

មេរៀននេះត្រូវបានសរសេរសម្រាប់ GDScript ហើយកូដ C# ដែលត្រូវគ្នាត្រូវបានដាក់បញ្ចូលនៅក្នុងផ្ទាំងមួយទៀតនៃប្លុកកូដនីមួយៗដើម្បីភាពងាយស្រួល។

.. video:: video/scripting_first_script_rotating_godot.webm
   :alt: រូបតំណាង Godot កំពុងវិលជារង្វង់
   :autoplay:
   :loop:
   :muted:
   :align: default

.. seealso:: ដើម្បីស្វែងយល់បន្ថែមអំពី GDScript, keywords និងវាក្យសម្ព័ន្ធរបស់វា សូមចូលទៅកាន់ផ្នែក :ref:`doc_gdscript`។ ដើម្បីស្វែងយល់បន្ថែមអំពី C# សូមចូលទៅកាន់ផ្នែក :ref:`doc_c_sharp`។

ការរៀបចំគម្រោង
---------------

សូម :ref:`បង្កើតគម្រោងថ្មី <doc_creating_and_importing_projects>` ដើម្បីចាប់ផ្តើមពីដំបូង។ គម្រោងរបស់អ្នកគួរតែមានរូបភាពមួយ៖ រូបតំណាង Godot ដែលយើងតែងតែប្រើសម្រាប់ការបង្កើតគំរូដើមនៅក្នុងសហគមន៍។

.. image:: img/scripting_first_script_icon.svg

យើងត្រូវបង្កើត node Sprite2D មួយដើម្បីបង្ហាញវានៅក្នុងហ្គេម។ នៅក្នុងផ្ទាំង :ui:`Scene` ចុចប៊ូតុង :button:`Other Node`។

.. image:: img/scripting_first_script_click_other_node.webp

វាយ "Sprite2D" នៅក្នុងរបារស្វែងរកដើម្បីច្រោះ nodes ហើយចុចពីរដងលើ Sprite2D ដើម្បីបង្កើត node នោះ។

.. image:: img/scripting_first_script_add_sprite_node.webp

ផ្ទាំង :ui:`Scene` របស់អ្នកឥឡូវនេះគួរតែមានតែ node Sprite2D មួយប៉ុណ្ណោះ។

.. image:: img/scripting_first_script_scene_tree.webp

Node Sprite2D ត្រូវការ texture មួយដើម្បីបង្ហាញ។ នៅក្នុង :ui:`Inspector` នៅខាងស្តាំ អ្នកអាចឃើញថា property :inspector:`Texture` សរសេរថា ``<empty>``។ ដើម្បីបង្ហាញរូបតំណាង Godot ចុចហើយអូសឯកសារ ``icon.svg`` ពីផ្ទាំង FileSystem ទៅដាក់លើប្រអប់ Texture។

.. image:: img/scripting_first_script_setting_texture.webp

.. note::

    អ្នកអាចបង្កើត nodes Sprite2D ដោយស្វ័យប្រវត្តិដោយអូស និងទម្លាក់រូបភាពនៅលើ viewport។

បន្ទាប់មក ចុចហើយអូសរូបតំណាងនៅក្នុង viewport ដើម្បីដាក់វានៅចំកណ្តាលទិដ្ឋភាពហ្គេម។

.. image:: img/scripting_first_script_centering_sprite.webp

ការបង្កើតស្គ្រីបថ្មី
--------------------

ដើម្បីបង្កើត និងភ្ជាប់ស្គ្រីបថ្មីទៅនឹង node របស់យើង សូមចុចកណ្តុរស្តាំលើ Sprite2D នៅក្នុងផ្ទាំង Scene ហើយជ្រើសរើស :button:`Attach Script`។

.. image:: img/scripting_first_script_attach_script.webp

បង្អួច :ui:`Attach Node Script` បង្ហាញឡើង។ វាអនុញ្ញាតឱ្យអ្នកជ្រើសរើសភាសារបស់ស្គ្រីប និងផ្លូវឯកសារ ក្នុងចំណោមជម្រើសផ្សេងៗទៀត។

ផ្លាស់ប្តូរប្រអប់ :ui:`Template` ពី ``Node: Default`` ទៅជា ``Object: Empty`` ដើម្បីចាប់ផ្តើមជាមួយឯកសារទទេស្អាត។ ទុកជម្រើសផ្សេងទៀតតាមតម្លៃលំនាំដើមរបស់វា ហើយចុចប៊ូតុង :button:`Create` ដើម្បីបង្កើតស្គ្រីប។

.. image:: img/scripting_first_script_attach_node_script.webp

.. note::

    ឈ្មោះស្គ្រីប C# ត្រូវតែត្រូវគ្នានឹងឈ្មោះ class របស់វា។ ក្នុងករណីនេះ អ្នកគួរតែដាក់ឈ្មោះឯកសារថា ``MySprite2D.cs``។

កន្លែងធ្វើការ :ui:`Script` គួរតែបង្ហាញឡើងជាមួយឯកសារ ``sprite_2d.gd`` ថ្មីរបស់អ្នកដែលបានបើក និងបន្ទាត់កូដខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

 .. code-tab:: csharp C#

    using Godot;
    using System;

    public partial class MySprite2D : Sprite2D
    {
    }

ឯកសារ GDScript នីមួយៗគឺជា class មួយដោយប្រយោល។ ពាក្យគន្លឹះ ``extends`` កំណត់ class ដែលស្គ្រីបនេះទទួលមរតក ឬពង្រីក។ ក្នុងករណីនេះ វាគឺ ``Sprite2D`` ដែលមានន័យថាស្គ្រីបរបស់យើងនឹងទទួលបានសិទ្ធិចូលប្រើ properties និង functions ទាំងអស់នៃ node Sprite2D រួមទាំង classes ដែលវាពង្រីកផងដែរ ដូចជា ``Node2D``, ``CanvasItem``, និង ``Node``។

.. note:: នៅក្នុង GDScript ប្រសិនបើអ្នកលុបបន្ទាត់ដែលមានពាក្យគន្លឹះ ``extends`` ចេញ class របស់អ្នកនឹងពង្រីក :ref:`RefCounted <class_RefCounted>` ដោយស្វ័យប្រវត្តិ ដែល Godot ប្រើដើម្បីគ្រប់គ្រងអង្គចងចាំនៃកម្មវិធីរបស់អ្នក។

Properties ដែលទទួលមរតករួមមាន properties ដែលអ្នកអាចឃើញនៅក្នុងផ្ទាំង :ui:`Inspector` ដូចជា ``texture`` នៃ node របស់យើង។

.. note::

    តាមលំនាំដើម :ui:`Inspector` បង្ហាញ properties របស់ node ជាទម្រង់ "Title Case" ដែលមានពាក្យអក្សរធំខាងដើមបំបែកដោយដកឃ្លា។ នៅក្នុងកូដ GDScript properties ទាំងនេះស្ថិតក្នុងទម្រង់ "snake_case" ដែលជាអក្សរតូចទាំងអស់ដោយពាក្យនីមួយៗបំបែកដោយសញ្ញាបន្ទាត់ក្រោម (underscore)។

    អ្នកអាចដាក់ទស្សន៍ទ្រនិចលើឈ្មោះ property ណាមួយនៅក្នុង :ui:`Inspector` ដើម្បីមើលការពិពណ៌នា និងឈ្មោះសម្គាល់របស់វានៅក្នុងកូដ។

សួស្តីពិភពលោក! (Hello, world!)
-------------------------------

ស្គ្រីបរបស់យើងបច្ចុប្បន្នមិនធ្វើអ្វីទេ។ សូមធ្វើឱ្យវាបោះពុម្ពអត្ថបទ "Hello, world!" ទៅកាន់បន្ទះខាងក្រោម Output ដើម្បីចាប់ផ្តើម។

បន្ថែមកូដខាងក្រោមទៅក្នុងស្គ្រីបរបស់អ្នក៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _init():
        print("Hello, world!")

 .. code-tab:: csharp C#

    public MySprite2D()
    {
        GD.Print("Hello, world!");
    }


សូមបំបែកវាមើល។ ពាក្យគន្លឹះ ``func`` កំណត់ function ថ្មីមួយដែលមានឈ្មោះថា ``_init``។ នេះគឺជាឈ្មោះពិសេសសម្រាប់ constructor នៃ class របស់យើង។ ម៉ាស៊ីនហ្គេមហៅ ``_init()`` នៅលើ object ឬ node នីមួយៗនៅពេលបង្កើតវានៅក្នុងអង្គចងចាំ ប្រសិនបើអ្នកកំណត់ function នេះ។

.. note:: GDScript គឺជាភាសាដែលផ្អែកលើការដកឃ្លា (indent-based language)។ Tab នៅខាងដើមបន្ទាត់ដែលសរសេរថា ``print()`` គឺចាំបាច់ដើម្បីឱ្យកូដដំណើរការ។ ប្រសិនបើអ្នកលុបវាចោល ឬមិនដកឃ្លាបន្ទាត់ឱ្យបានត្រឹមត្រូវ កម្មវិធីកែសម្រួលនឹងគូសបញ្ជាក់វាជាពណ៌ក្រហម ហើយបង្ហាញសារកំហុសខាងក្រោម៖ "Indented block expected"។

រក្សាទុក scene ជា ``sprite_2d.tscn`` ប្រសិនបើអ្នកមិនទាន់បានធ្វើ រួចចុច :kbd:`F6` (:kbd:`Cmd + R` នៅលើ macOS) ដើម្បីដំណើរការវា។ មើលបន្ទះខាងក្រោម :ui:`Output` ដែលលាតឡើង។ វាគួរតែបង្ហាញ "Hello, world!"។

.. image:: img/scripting_first_script_print_hello_world.webp

លុប function ``_init()`` ចេញ ដូច្នេះអ្នកនៅសល់តែបន្ទាត់ ``extends Sprite2D`` ប៉ុណ្ណោះ។

ការវិលជុំវិញខ្លួន
-----------------

ដល់ពេលធ្វើឱ្យ node របស់យើងផ្លាស់ទី និងវិលហើយ។ ដើម្បីធ្វើដូច្នេះ យើងនឹងបន្ថែម member variables ពីរទៅក្នុងស្គ្រីបរបស់យើង៖ ល្បឿនចលនាគិតជា pixels ក្នុងមួយវិនាទី និងល្បឿនមុំគិតជា radians ក្នុងមួយវិនាទី។ បន្ថែមដូចខាងក្រោមបន្ទាប់ពីបន្ទាត់ ``extends Sprite2D``។

.. tabs::
 .. code-tab:: gdscript GDScript

    var speed = 400
    var angular_speed = PI

 .. code-tab:: csharp C#

    private int _speed = 400;
    private float _angularSpeed = Mathf.Pi;

Member variables ស្ថិតនៅផ្នែកខាងលើនៃស្គ្រីប បន្ទាប់ពីបន្ទាត់ "extends" ណាមួយ ប៉ុន្តែមុន functions។ រាល់ instance នៃ node ដែលមានស្គ្រីបនេះភ្ជាប់ទៅជាមួយ នឹងមានច្បាប់ចម្លងផ្ទាល់ខ្លួននៃ properties ``speed`` និង ``angular_speed``។

.. note:: មុំនៅក្នុង Godot ដំណើរការជា radians តាមលំនាំដើម ប៉ុន្តែអ្នកមាន functions និង properties ដែលមានស្រាប់ ប្រសិនបើអ្នកចង់គណនាមុំជាដឺក្រេជំនួសវិញ។

ដើម្បីផ្លាស់ទីរូបតំណាងរបស់យើង យើងត្រូវធ្វើបច្ចុប្បន្នភាពទីតាំង និងការបង្វិលរបស់វារៀងរាល់ frame នៅក្នុង game loop។ យើងអាចប្រើ virtual function ``_process()`` នៃ class ``Node``។ ប្រសិនបើអ្នកកំណត់វានៅក្នុង class ណាមួយដែលពង្រីក class Node ដូចជា Sprite2D, Godot នឹងហៅ function នេះរៀងរាល់ frame ហើយបញ្ជូន argument មួយដែលមានឈ្មោះថា ``delta`` ដែលជាពេលវេលាដែលបានកន្លងផុតទៅចាប់តាំងពី frame ចុងក្រោយ។

.. note::

    ហ្គេមដំណើរការដោយបង្ហាញរូបភាពជាច្រើនក្នុងមួយវិនាទី ដែលរូបភាពនីមួយៗហៅថា frame ហើយពួកវាធ្វើដូច្នេះនៅក្នុង loop។ យើងវាស់អត្រាដែលហ្គេមបង្កើតរូបភាពគិតជា Frames Per Second (FPS)។ ហ្គេមភាគច្រើនមានគោលដៅ 60 FPS ទោះបីជាអ្នកអាចឃើញតួលេខដូចជា 30 FPS នៅលើឧបករណ៍ចល័តដែលយឺតជាង ឬ 90 ទៅ 240 សម្រាប់ហ្គេម virtual reality ក៏ដោយ។

    ម៉ាស៊ីនហ្គេម និងអ្នកអភិវឌ្ឍន៍ហ្គេមខិតខំអស់ពីសមត្ថភាពដើម្បីធ្វើបច្ចុប្បន្នភាពពិភពហ្គេម និងបង្ហាញរូបភាពនៅចន្លោះពេលថេរ ប៉ុន្តែតែងតែមានការប្រែប្រួលបន្តិចបន្តួចនៅក្នុងពេលវេលា render frame។ នោះហើយជាមូលហេតុដែលម៉ាស៊ីនហ្គេមផ្តល់ឱ្យយើងនូវតម្លៃពេលវេលា delta នេះ ដែលធ្វើឱ្យចលនារបស់យើងឯករាជ្យពី framerate របស់យើង។

នៅផ្នែកខាងក្រោមនៃស្គ្រីប កំណត់ function៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _process(delta):
        rotation += angular_speed * delta

 .. code-tab:: csharp C#

    public override void _Process(double delta)
    {
        Rotation += _angularSpeed * (float)delta;
    }

ពាក្យគន្លឹះ ``func`` កំណត់ function ថ្មីមួយ។ បន្ទាប់ពីវា យើងត្រូវសរសេរឈ្មោះរបស់ function និង arguments ដែលវាទទួលនៅក្នុងវង់ក្រចក។ សញ្ញាចុចពីរ (colon) បញ្ចប់ការកំណត់ ហើយប្លុកដែលដកឃ្លាបន្ទាប់គឺជាខ្លឹមសារ ឬការណែនាំរបស់ function។

.. note:: សូមសម្គាល់ពីរបៀបដែល ``_process()`` ដូចគ្នានឹង ``_init()`` ដែរ ចាប់ផ្តើមដោយសញ្ញាបន្ទាត់ក្រោម (underscore) នៅខាងមុខ។ តាមទម្លាប់ virtual functions របស់ Godot ពោលគឺ built-in functions ដែលអ្នកអាច override ដើម្បីទំនាក់ទំនងជាមួយម៉ាស៊ីនហ្គេម ចាប់ផ្តើមដោយសញ្ញាបន្ទាត់ក្រោម។

បន្ទាត់នៅខាងក្នុង function, ``rotation += angular_speed * delta``, បង្កើនការបង្វិលនៃ sprite របស់យើងរៀងរាល់ frame។ នៅទីនេះ ``rotation`` គឺជា property ដែលទទួលមរតកពី class ``Node2D`` ដែល ``Sprite2D`` ពង្រីក។ វាគ្រប់គ្រងការបង្វិលនៃ node របស់យើង ហើយដំណើរការជាមួយ radians។

.. tip:: នៅក្នុងកម្មវិធីកែសម្រួលកូដ អ្នកអាចចុច :kbd:`Ctrl + Click` (:kbd:`Cmd + Click` នៅលើ macOS) លើ property ឬ function ដែលមានស្រាប់ណាមួយដូចជា ``position``, ``rotation``, ឬ ``_process`` ដើម្បីបើកឯកសារដែលត្រូវគ្នានៅក្នុងផ្ទាំងថ្មី។

ដំណើរការ scene ដើម្បីមើលរូបតំណាង Godot វិលនៅនឹងកន្លែង។

.. video:: video/scripting_first_script_godot_turning_in_place.webm
   :alt: រូបតំណាង Godot កំពុងវិលនៅនឹងកន្លែង
   :autoplay:
   :loop:
   :muted:
   :align: default

.. note:: នៅក្នុង C# សូមសម្គាល់ថា argument ``delta`` ដែលទទួលដោយ ``_Process()`` គឺជា ``double``។ ដូច្នេះ យើងត្រូវបម្លែងវាទៅជា ``float`` នៅពេលយើងអនុវត្តវាទៅលើ rotation។

ការផ្លាស់ទីទៅមុខ
~~~~~~~~~~~~~~~~

ឥឡូវនេះ សូមធ្វើឱ្យ node ផ្លាស់ទី។ បន្ថែមបន្ទាត់ទាំងពីរខាងក្រោមនៅខាងក្នុង function ``_process()`` ដោយធានាថាបន្ទាត់ថ្មីត្រូវបានដកឃ្លាដូចគ្នាទៅនឹងបន្ទាត់ ``rotation += angular_speed * delta`` នៅខាងមុខពួកវា។

.. tabs::
 .. code-tab:: gdscript GDScript

    var velocity = Vector2.UP.rotated(rotation) * speed

    position += velocity * delta

 .. code-tab:: csharp C#

    var velocity = Vector2.Up.Rotated(Rotation) * _speed;

    Position += velocity * (float)delta;

ដូចដែលយើងបានឃើញរួចហើយ ពាក្យគន្លឹះ ``var`` កំណត់អថេរថ្មីមួយ។ ប្រសិនបើអ្នកដាក់វានៅផ្នែកខាងលើនៃស្គ្រីប វាកំណត់ property នៃ class។ នៅខាងក្នុង function វាកំណត់អថេរក្នុងស្រុក (local variable)៖ វាមានតែនៅក្នុងវិសាលភាពនៃ function ប៉ុណ្ណោះ។

យើងកំណត់អថេរក្នុងស្រុកមួយដែលមានឈ្មោះថា ``velocity`` ដែលជាវ៉ិចទ័រ 2D ដែលតំណាងឱ្យទាំងទិសដៅ និងល្បឿន។ ដើម្បីធ្វើឱ្យ node ផ្លាស់ទីទៅមុខ យើងចាប់ផ្តើមពី constant ``Vector2.UP`` របស់ class Vector2 ដែលជាវ៉ិចទ័រចង្អុលឡើងលើ ហើយបង្វិលវាដោយហៅ method ``rotated()`` របស់ Vector2។ កន្សោមនេះ, ``Vector2.UP.rotated(rotation)``, គឺជាវ៉ិចទ័រដែលចង្អុលទៅមុខធៀបនឹងរូបតំណាងរបស់យើង។ គុណនឹង property ``speed`` របស់យើង វាផ្តល់ឱ្យយើងនូវល្បឿន (velocity) ដែលយើងអាចប្រើដើម្បីផ្លាស់ទី node ទៅមុខ។

យើងបូក ``velocity * delta`` ទៅនឹង ``position`` របស់ node ដើម្បីផ្លាស់ទីវា។ Position ខ្លួនឯងគឺជាប្រភេទ :ref:`Vector2 <class_Vector2>` ដែលជាប្រភេទទិន្នន័យមានស្រាប់នៅក្នុង Godot ដែលតំណាងឱ្យវ៉ិចទ័រ 2D។

ដំណើរការ scene ដើម្បីមើលក្បាល Godot រត់ជារង្វង់។

.. video:: video/scripting_first_script_rotating_godot.webm
   :alt: រូបតំណាង Godot កំពុងវិលជារង្វង់
   :autoplay:
   :loop:
   :muted:
   :align: default

.. note:: ការផ្លាស់ទី node បែបនោះមិនគិតពីការប៉ះទង្គិចជាមួយជញ្ជាំង ឬឥដ្ឋឡើយ។ នៅក្នុង :ref:`doc_your_first_2d_game` អ្នកនឹងរៀនវិធីសាស្ត្រមួយទៀតក្នុងការផ្លាស់ទីវត្ថុខណៈពេលរកឃើញការប៉ះទង្គិច (collisions)។

Node របស់យើងបច្ចុប្បន្នផ្លាស់ទីដោយខ្លួនឯង។ នៅក្នុងផ្នែកបន្ទាប់ :ref:`doc_scripting_player_input` យើងនឹងប្រើការបញ្ចូលពីអ្នកលេង (player input) ដើម្បីគ្រប់គ្រងវា។

ស្គ្រីបពេញលេញ
-------------

ខាងក្រោមនេះគឺជាឯកសារ ``sprite_2d.gd`` ពេញលេញសម្រាប់ជាឯកសារយោង។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

    var speed = 400
    var angular_speed = PI


    func _process(delta):
        rotation += angular_speed * delta

        var velocity = Vector2.UP.rotated(rotation) * speed

        position += velocity * delta

 .. code-tab:: csharp C#

    using Godot;
    using System;

    public partial class MySprite2D : Sprite2D
    {
        private int _speed = 400;
        private float _angularSpeed = Mathf.Pi;

        public override void _Process(double delta)
        {
            Rotation += _angularSpeed * (float)delta;
            var velocity = Vector2.Up.Rotated(Rotation) * _speed;

            Position += velocity * (float)delta;
        }
    }
