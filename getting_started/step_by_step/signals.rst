.. Intention: give the user a first taste of signals. We should write more
   documentation in the scripting/ section.
.. Note: GDScript snippets use one line return instead of two because they're
   really short.

.. meta::
    :keywords: Signal

.. _doc_signals:

ការប្រើប្រាស់ Signals
=====================

នៅក្នុងមេរៀននេះ យើងនឹងពិនិត្យមើល signals។ ពួកវាគឺជាសារដែល nodes បញ្ចេញនៅពេលមានអ្វីមួយជាក់លាក់កើតឡើងចំពោះពួកវា ដូចជាប៊ូតុងត្រូវបានចុច។ Nodes ផ្សេងទៀតអាចភ្ជាប់ទៅកាន់ signal នោះ ហើយហៅ function មួយនៅពេលព្រឹត្តិការណ៍នោះកើតឡើង។

Signals គឺជាយន្តការផ្ទេរភារកិច្ច (delegation mechanism) ដែលបង្កប់ស្រាប់នៅក្នុង Godot ដែលអនុញ្ញាតឱ្យវត្ថុហ្គេមមួយឆ្លើយតបទៅនឹងការផ្លាស់ប្តូរនៅក្នុងវត្ថុមួយទៀត ដោយមិនចាំបាច់ពួកវាយោងទៅគ្នាទៅវិញទៅមកឡើយ។ ការប្រើប្រាស់ signals កំណត់ `coupling <https://en.wikipedia.org/wiki/Coupling_(computer_programming)>`_ និងរក្សាកូដរបស់អ្នកឱ្យមានភាពបត់បែន។

ឧទាហរណ៍ អ្នកអាចមានរបារជីវិត (life bar) នៅលើអេក្រង់ដែលតំណាងឱ្យសុខភាពរបស់អ្នកលេង។ នៅពេលអ្នកលេងរងការខូចខាត ឬប្រើថ្នាំព្យាបាល អ្នកចង់ឱ្យរបារនោះឆ្លុះបញ្ចាំងពីការផ្លាស់ប្តូរ។ ដើម្បីធ្វើដូច្នេះ នៅក្នុង Godot អ្នកនឹងប្រើ signals។

ដូចគ្នានឹង methods (:ref:`class_callable`) ដែរ signals គឺជាប្រភេទ first-class ចាប់តាំងពី Godot 4.0។ នេះមានន័យថាអ្នកអាចបញ្ជូនពួកវាជា method arguments ដោយផ្ទាល់ដោយមិនចាំបាច់បញ្ជូនពួកវាជា strings ទេ ដែលអនុញ្ញាតឱ្យមានការបំពេញកូដស្វ័យប្រវត្តិកាន់តែប្រសើរ និងងាយកើតកំហុសតិចជាងមុន។ សូមមើលឯកសារយោង class :ref:`class_signal` សម្រាប់បញ្ជីនៃអ្វីដែលអ្នកអាចធ្វើជាមួយប្រភេទ Signal ដោយផ្ទាល់។

.. seealso::

    ដូចដែលបានលើកឡើងនៅក្នុងសេចក្តីផ្តើម signals គឺជាទម្រង់នៃ observer pattern របស់ Godot។ អ្នកអាចស្វែងយល់បន្ថែមអំពីវានៅក្នុង `Game Programming Patterns <https://gameprogrammingpatterns.com/observer.html>`__។

ឥឡូវនេះ យើងនឹងប្រើ signal មួយដើម្បីធ្វើឱ្យរូបតំណាង Godot របស់យើងពីមេរៀនមុន (:ref:`doc_scripting_player_input`) ផ្លាស់ទី និងឈប់ដោយចុចប៊ូតុងមួយ។

.. note:: សម្រាប់គម្រោងនេះ យើងនឹងអនុវត្តតាមទម្លាប់ដាក់ឈ្មោះរបស់ Godot។

          - **GDScript**: Classes (nodes) ប្រើ PascalCase, អថេរ និង functions ប្រើ snake_case, និង constants ប្រើ ALL_CAPS (សូមមើល :ref:`doc_gdscript_styleguide`)។

          - **C#**: Classes, export variables និង methods ប្រើ PascalCase, private fields ប្រើ _camelCase, អថេរក្នុងស្រុក និង parameters ប្រើ camelCase (សូមមើល :ref:`doc_c_sharp_styleguide`)។ សូមប្រយ័ត្នក្នុងការវាយឈ្មោះ method ឱ្យបានត្រឹមត្រូវនៅពេលភ្ជាប់ signals។

ការរៀបចំ Scene
--------------

ដើម្បីបន្ថែមប៊ូតុងទៅក្នុងហ្គេមរបស់យើង យើងនឹងបង្កើត scene ថ្មីមួយដែលនឹងរួមបញ្ចូលទាំង :ref:`Button <class_button>` និង scene ``sprite_2d.tscn`` ដែលយើងបានបង្កើតនៅក្នុងមេរៀន :ref:`doc_scripting_first_script`។

បង្កើត scene ថ្មីមួយដោយចូលទៅកាន់ម៉ឺនុយ :menu:`Scene > New Scene`។

.. image:: img/signals_01_new_scene.webp

នៅក្នុងផ្ទាំង Scene ចុចប៊ូតុង :button:`2D Scene`។ នេះនឹងបន្ថែម :ref:`Node2D <class_Node2D>` ជា root របស់យើង។

.. image:: img/signals_02_2d_scene.webp

នៅក្នុងផ្ទាំង FileSystem ចុចហើយអូសឯកសារ ``sprite_2d.tscn`` ដែលអ្នកបានរក្សាទុកពីមុនទៅដាក់លើ Node2D ដើម្បីបង្កើត instance របស់វា។

.. image:: img/signals_03_dragging_scene.webp

យើងចង់បន្ថែម node មួយទៀតជា sibling នៃ Sprite2D។ ដើម្បីធ្វើដូច្នេះ ចុចកណ្តុរស្តាំលើ Node2D ហើយជ្រើសរើស :button:`Add Child Node`។

.. image:: img/signals_04_add_child_node.webp

ស្វែងរក node :ref:`Button <class_button>` ហើយបន្ថែមវា។

.. image:: img/signals_05_add_button.webp

Node នេះតូចជាលំនាំដើម។ ចុចហើយអូសលើចំណុចទាញខាងស្តាំខាងក្រោមនៃ Button នៅក្នុង viewport ដើម្បីផ្លាស់ប្តូរទំហំរបស់វា។

.. image:: img/signals_06_drag_button.png

ប្រសិនបើអ្នកមិនឃើញចំណុចទាញទេ សូមប្រាកដថាឧបករណ៍ជ្រើសរើស (select tool) កំពុងសកម្មនៅក្នុង toolbar។

.. image:: img/signals_07_select_tool.webp

ចុចហើយអូសលើប៊ូតុងខ្លួនឯងដើម្បីផ្លាស់ទីវាឱ្យកាន់តែជិត sprite។

អ្នកក៏អាចសរសេរស្លាកនៅលើ Button ដោយកែសម្រួល property :inspector:`Text` របស់វានៅក្នុង :ui:`Inspector`។ បញ្ចូល ``Toggle motion``។

.. image:: img/signals_08_toggle_motion_text.webp

Scene tree និង viewport របស់អ្នកគួរតែមើលទៅដូចនេះ។

.. image:: img/signals_09_scene_setup.webp

រក្សាទុក scene ដែលទើបបង្កើតថ្មីរបស់អ្នកជា ``node_2d.tscn`` ប្រសិនបើអ្នកមិនទាន់បានធ្វើ។ បន្ទាប់មក អ្នកអាចដំណើរការវាដោយចុច :kbd:`F6` (:kbd:`Cmd + R` នៅលើ macOS)។ នៅពេលនេះ ប៊ូតុងនឹងមើលឃើញ ប៉ុន្តែគ្មានអ្វីកើតឡើងទេប្រសិនបើអ្នកចុចវា។

ការភ្ជាប់ signal នៅក្នុងកម្មវិធីកែសម្រួល
-----------------------------------------

នៅទីនេះ យើងចង់ភ្ជាប់ signal "pressed" របស់ Button ទៅនឹង Sprite2D របស់យើង ហើយយើងចង់ហៅ function ថ្មីមួយដែលនឹងបិទបើកចលនារបស់វា។ យើងត្រូវមានស្គ្រីបមួយភ្ជាប់ទៅនឹង node Sprite2D ដែលយើងមានពីមេរៀនមុន។

អ្នកអាចភ្ជាប់ signals នៅក្នុងផ្ទាំង :ui:`Signals`។ ជ្រើសរើស node Button ហើយនៅផ្នែកខាងស្តាំនៃកម្មវិធីកែសម្រួល ចុចលើផ្ទាំងដែលមានឈ្មោះថា :ui:`Signals` នៅជាប់នឹង :ui:`Inspector`។

.. image:: img/signals_10_node_dock.webp

ផ្ទាំងនេះបង្ហាញបញ្ជីនៃ signals ដែលមាននៅលើ node ដែលបានជ្រើសរើស។

.. image:: img/signals_11_pressed_signals.webp

ចុចពីរដងលើ signal "pressed" ដើម្បីបើកបង្អួចភ្ជាប់ node (node connection window)។

.. image:: img/signals_12_node_connection.webp

នៅទីនោះ អ្នកអាចភ្ជាប់ signal ទៅនឹង node Sprite2D។ Node ត្រូវការ receiver method ដែលជា function ដែល Godot នឹងហៅនៅពេល Button បញ្ចេញ signal។ កម្មវិធីកែសម្រួលបង្កើតមួយសម្រាប់អ្នក។ តាមទម្លាប់ យើងដាក់ឈ្មោះ callback methods ទាំងនេះថា "_on_node_name_signal_name"។ នៅទីនេះ វានឹងទៅជា "_on_button_pressed"។

.. note::

   នៅពេលភ្ជាប់ signals តាមរយៈផ្ទាំង Signals របស់កម្មវិធីកែសម្រួល អ្នកអាចប្រើរបៀបពីរ។ របៀបសាមញ្ញអនុញ្ញាតឱ្យអ្នកភ្ជាប់ទៅកាន់ nodes ដែលមានស្គ្រីបភ្ជាប់ទៅជាមួយប៉ុណ្ណោះ ហើយបង្កើត callback function ថ្មីនៅលើពួកវា។

   .. image:: img/signals_advanced_connection_window.webp

   ទិដ្ឋភាពកម្រិតខ្ពស់ (advanced view) អនុញ្ញាតឱ្យអ្នកភ្ជាប់ទៅកាន់ node ណាមួយ និង built-in function ណាមួយ បន្ថែម arguments ទៅកាន់ callback និងកំណត់ជម្រើសនានា។ អ្នកអាចបិទបើករបៀបនេះនៅផ្នែកខាងឆ្វេងខាងក្រោមនៃបង្អួច ដោយចុចប៊ូតុង :button:`Advanced`។

.. note::

    ប្រសិនបើអ្នកកំពុងប្រើកម្មវិធីកែសម្រួលខាងក្រៅ (ដូចជា VS Code) ការបង្កើតកូដដោយស្វ័យប្រវត្តិនេះអាចនឹងមិនដំណើរការទេ។ ក្នុងករណីនេះ អ្នកត្រូវភ្ជាប់ signal តាមរយៈកូដ ដូចដែលបានពន្យល់នៅក្នុងផ្នែកបន្ទាប់។

ចុចប៊ូតុង :button:`Connect` ដើម្បីបញ្ចប់ការភ្ជាប់ signal ហើយលោតទៅកាន់កន្លែងធ្វើការ :ui:`Script`។ អ្នកគួរតែឃើញ method ថ្មីជាមួយនឹងរូបតំណាងតភ្ជាប់នៅគែមខាងឆ្វេង។

.. image:: img/signals_13_signals_connection_icon.webp

ប្រសិនបើអ្នកចុចលើរូបតំណាងនោះ បង្អួចមួយនឹងលេចឡើង និងបង្ហាញព័ត៌មានអំពីការតភ្ជាប់។ មុខងារនេះអាចប្រើបានតែនៅពេលភ្ជាប់ nodes នៅក្នុងកម្មវិធីកែសម្រួលប៉ុណ្ណោះ។

.. image:: img/signals_14_signals_connection_info.webp

សូមជំនួសបន្ទាត់ដែលមានពាក្យគន្លឹះ ``pass`` ដោយកូដដែលនឹងបិទបើកចលនារបស់ node។

Sprite2D របស់យើងផ្លាស់ទីដោយសារកូដនៅក្នុង function ``_process()``។ Godot ផ្តល់នូវ method មួយដើម្បីបិទបើកដំណើរការ processing៖ :ref:`Node.set_process() <class_Node_method_set_process>`។ Method មួយទៀតនៃ class Node គឺ ``is_processing()`` ត្រឡប់ ``true`` ប្រសិនបើ idle processing កំពុងសកម្ម។ យើងអាចប្រើពាក្យគន្លឹះ ``not`` ដើម្បីបញ្ច្រាសតម្លៃ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_button_pressed():
        set_process(not is_processing())

 .. code-tab:: csharp C#

    // We also specified this function name in PascalCase in the editor's connection window.
    private void OnButtonPressed()
    {
        SetProcess(!IsProcessing());
    }

Function នេះនឹងបិទបើក processing ហើយជាលទ្ធផល នឹងបិទបើកចលនារបស់រូបតំណាងនៅពេលចុចប៊ូតុង។

មុននឹងសាកល្បងហ្គេម យើងត្រូវធ្វើឱ្យ function ``_process()`` របស់យើងសាមញ្ញជាងមុន ដើម្បីផ្លាស់ទី node ដោយស្វ័យប្រវត្តិ និងមិនរង់ចាំការបញ្ចូលពីអ្នកប្រើប្រាស់។ ជំនួសវាដោយកូដខាងក្រោម ដែលយើងបានឃើញកាលពីពីរមេរៀនមុន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _process(delta):
        rotation += angular_speed * delta
        var velocity = Vector2.UP.rotated(rotation) * speed
        position += velocity * delta

 .. code-tab:: csharp C#

    public override void _Process(double delta)
    {
        Rotation += _angularSpeed * (float)delta;
        var velocity = Vector2.Up.Rotated(Rotation) * _speed;
        Position += velocity * (float)delta;
    }

កូដ ``sprite_2d.gd`` ពេញលេញរបស់អ្នកគួរតែមើលទៅដូចខាងក្រោម។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

    var speed = 400
    var angular_speed = PI


    func _process(delta):
        rotation += angular_speed * delta
        var velocity = Vector2.UP.rotated(rotation) * speed
        position += velocity * delta


    func _on_button_pressed():
        set_process(not is_processing())

 .. code-tab:: csharp C#

    using Godot;

    public partial class MySprite2D : Sprite2D
    {
        private float _speed = 400;
        private float _angularSpeed = Mathf.Pi;

        public override void _Process(double delta)
        {
            Rotation += _angularSpeed * (float)delta;
            var velocity = Vector2.Up.Rotated(Rotation) * _speed;
            Position += velocity * (float)delta;
        }

        // We also specified this function name in PascalCase in the editor's connection window.
        private void OnButtonPressed()
        {
            SetProcess(!IsProcessing());
        }
    }

ដំណើរការ scene បច្ចុប្បន្នដោយចុច :kbd:`F6` (:kbd:`Cmd + R` នៅលើ macOS) ហើយចុចប៊ូតុងដើម្បីមើល sprite ចាប់ផ្តើម និងឈប់។

ការភ្ជាប់ signal តាមរយៈកូដ
--------------------------

អ្នកអាចភ្ជាប់ signals តាមរយៈកូដជំនួសឱ្យការប្រើកម្មវិធីកែសម្រួល។ នេះគឺចាំបាច់នៅពេលអ្នកបង្កើត nodes ឬបង្កើត instance នៃ scenes នៅខាងក្នុងស្គ្រីប។

សូមប្រើ node ផ្សេងនៅទីនេះ។ Godot មាន node :ref:`Timer <class_Timer>` ដែលមានប្រយោជន៍សម្រាប់អនុវត្តពេលវេលារង់ចាំជំនាញ (skill cooldown times), ការបញ្ចូលគ្រាប់អាវុធឡើងវិញ និងច្រើនទៀត។

ត្រឡប់ទៅកន្លែងធ្វើការ 2D វិញ។ អ្នកអាចចុចអត្ថបទ "2D" នៅផ្នែកខាងលើនៃបង្អួច ឬចុច :kbd:`Ctrl + F1` (:kbd:`Ctrl + Cmd + 1` នៅលើ macOS)។

នៅក្នុងផ្ទាំង Scene ចុចកណ្តុរស្តាំលើ node Sprite2D ហើយបន្ថែម child node ថ្មីមួយ។ ស្វែងរក Timer ហើយបន្ថែម node ដែលត្រូវគ្នា។ Scene របស់អ្នកឥឡូវនេះគួរតែមើលទៅដូចនេះ។

.. image:: img/signals_15_scene_tree.webp

ដោយជ្រើសរើស node Timer សូមចូលទៅកាន់ :ui:`Inspector` ហើយបើក property :inspector:`Autostart`។

.. image:: img/signals_18_timer_autostart.webp

ចុចរូបតំណាងស្គ្រីបនៅជាប់នឹង Sprite2D ដើម្បីលោតត្រឡប់ទៅកន្លែងធ្វើការសរសេរស្គ្រីបវិញ។

.. image:: img/signals_16_click_script.webp

យើងត្រូវធ្វើប្រតិបត្តិការពីរដើម្បីភ្ជាប់ nodes តាមរយៈកូដ៖

1. ទទួលយកការយោង (reference) ទៅកាន់ Timer ពី Sprite2D។
2. ហៅ method ``connect()`` នៅលើ signal "timeout" របស់ Timer។

.. note:: ដើម្បីភ្ជាប់ទៅកាន់ signal តាមរយៈកូដ អ្នកត្រូវហៅ method ``connect()`` នៃ signal ដែលអ្នកចង់ស្តាប់។ ក្នុងករណីនេះ យើងចង់ស្តាប់ signal "timeout" របស់ Timer។

យើងចង់ភ្ជាប់ signal នៅពេល scene ត្រូវបានបង្កើតជា instance ហើយយើងអាចធ្វើដូច្នេះបានដោយប្រើ built-in function :ref:`Node._ready() <class_Node_private_method__ready>` ដែលត្រូវបានហៅដោយស្វ័យប្រវត្តិដោយម៉ាស៊ីនហ្គេមនៅពេល node ត្រូវបានបង្កើតជា instance ពេញលេញ។

ដើម្បីទទួលបានការយោងទៅកាន់ node ដែលទាក់ទងនឹង node បច្ចុប្បន្ន យើងប្រើ method :ref:`Node.get_node() <class_Node_method_get_node>`។ យើងអាចរក្សាទុកការយោងនៅក្នុងអថេរមួយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        var timer = get_node("Timer")

 .. code-tab:: csharp C#

    public override void _Ready()
    {
        var timer = GetNode<Timer>("Timer");
    }

Function ``get_node()`` មើល children របស់ Sprite2D ហើយទទួលយក nodes តាមឈ្មោះរបស់ពួកវា។ ឧទាហរណ៍ ប្រសិនបើអ្នកបានប្តូរឈ្មោះ node Timer ទៅជា "BlinkingTimer" នៅក្នុងកម្មវិធីកែសម្រួល អ្នកនឹងត្រូវផ្លាស់ប្តូរការហៅទៅជា ``get_node("BlinkingTimer")``។

.. add seealso to a page that explains node features.

ឥឡូវនេះ យើងអាចភ្ជាប់ Timer ទៅនឹង Sprite2D នៅក្នុង function ``_ready()``។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        var timer = get_node("Timer")
        timer.timeout.connect(_on_timer_timeout)

 .. code-tab:: csharp C#

    public override void _Ready()
    {
        var timer = GetNode<Timer>("Timer");
        timer.Timeout += OnTimerTimeout;
    }

បន្ទាត់នេះមានន័យដូច្នេះ៖ យើងភ្ជាប់ signal "timeout" របស់ Timer ទៅនឹង node ដែលស្គ្រីបត្រូវបានភ្ជាប់ទៅជាមួយ។ នៅពេល Timer បញ្ចេញ ``timeout`` យើងចង់ហៅ function ``_on_timer_timeout()`` ដែលយើងត្រូវកំណត់។ សូមបន្ថែមវានៅផ្នែកខាងក្រោមនៃស្គ្រីបរបស់យើង ហើយប្រើវាដើម្បីបិទបើកភាពមើលឃើញ (visibility) នៃ sprite របស់យើង។

.. note:: តាមទម្លាប់ យើងដាក់ឈ្មោះ callback methods ទាំងនេះនៅក្នុង GDScript ជា "_on_node_name_signal_name" និងនៅក្នុង C# ជា "OnNodeNameSignalName"។ នៅទីនេះ វានឹងទៅជា "_on_timer_timeout" សម្រាប់ GDScript និង OnTimerTimeout() សម្រាប់ C#។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _on_timer_timeout():
        visible = not visible

 .. code-tab:: csharp C#

    private void OnTimerTimeout()
    {
        Visible = !Visible;
    }

Property ``visible`` គឺជា boolean ដែលគ្រប់គ្រងភាពមើលឃើញនៃ node របស់យើង។ បន្ទាត់ ``visible = not visible`` បិទបើកតម្លៃ។ ប្រសិនបើ ``visible`` គឺ ``true`` វាក្លាយជា ``false`` ហើយច្រាសមកវិញ។

ប្រសិនបើអ្នកដំណើរការ scene Node2D ឥឡូវនេះ អ្នកនឹងឃើញថា sprite ភ្លឹបភ្លែតៗ នៅចន្លោះពេលមួយវិនាទីម្តង។

ស្គ្រីបពេញលេញ
-------------

នោះហើយជាអ្វីទាំងអស់សម្រាប់គំរូសាកល្បងរូបតំណាង Godot ផ្លាស់ទី និងភ្លឹបភ្លែតៗតូចរបស់យើង! ខាងក្រោមនេះគឺជាឯកសារ ``sprite_2d.gd`` ពេញលេញសម្រាប់ជាឯកសារយោង។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Sprite2D

    var speed = 400
    var angular_speed = PI


    func _ready():
        var timer = get_node("Timer")
        timer.timeout.connect(_on_timer_timeout)


    func _process(delta):
        rotation += angular_speed * delta
        var velocity = Vector2.UP.rotated(rotation) * speed
        position += velocity * delta


    func _on_button_pressed():
        set_process(not is_processing())


    func _on_timer_timeout():
        visible = not visible

 .. code-tab:: csharp C#

    using Godot;

    public partial class MySprite2D : Sprite2D
    {
        private float _speed = 400;
        private float _angularSpeed = Mathf.Pi;

        public override void _Ready()
        {
            var timer = GetNode<Timer>("Timer");
            timer.Timeout += OnTimerTimeout;
        }

        public override void _Process(double delta)
        {
            Rotation += _angularSpeed * (float)delta;
            var velocity = Vector2.Up.Rotated(Rotation) * _speed;
            Position += velocity * (float)delta;
        }

        // We also specified this function name in PascalCase in the editor's connection window.
        private void OnButtonPressed()
        {
            SetProcess(!IsProcessing());
        }

        private void OnTimerTimeout()
        {
            Visible = !Visible;
        }
    }

Signals ផ្ទាល់ខ្លួន (Custom signals)
------------------------------------

.. note:: ផ្នែកនេះគឺជាឯកសារយោងអំពីរបៀបកំណត់ និងប្រើប្រាស់ signals ផ្ទាល់ខ្លួនរបស់អ្នក ហើយមិនបន្តពីគម្រោងដែលបានបង្កើតនៅក្នុងមេរៀនមុនៗទេ។

អ្នកអាចកំណត់ custom signals នៅក្នុងស្គ្រីបមួយ។ ឧទាហរណ៍ថា អ្នកចង់បង្ហាញអេក្រង់ game over នៅពេលសុខភាពរបស់អ្នកលេងធ្លាក់ដល់សូន្យ។ ដើម្បីធ្វើដូច្នេះ អ្នកអាចកំណត់ signal មួយដែលមានឈ្មោះថា "died" ឬ "health_depleted" នៅពេលសុខភាពរបស់ពួកគេឈានដល់ 0។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    signal health_depleted

    var health = 10

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyNode2D : Node2D
    {
        [Signal]
        public delegate void HealthDepletedEventHandler();

        private int _health = 10;
    }

.. note:: ដោយសារ signals តំណាងឱ្យព្រឹត្តិការណ៍ដែលទើបតែកើតឡើង ជាទូទៅយើងប្រើកិរិយាស័ព្ទសកម្មភាពក្នុងអតីតកាល (past tense) នៅក្នុងឈ្មោះរបស់ពួកវា។

Signals របស់អ្នកដំណើរការដូចគ្នានឹង signals ដែលមានស្រាប់ដែរ៖ ពួកវាបង្ហាញនៅក្នុងផ្ទាំង :ui:`Signals` ហើយអ្នកអាចភ្ជាប់ទៅកាន់ពួកវាដូច signal ផ្សេងទៀតដែរ។

.. image:: img/signals_17_custom_signal.webp

ដើម្បីបញ្ចេញ signal នៅក្នុងស្គ្រីបរបស់អ្នក សូមហៅ ``emit()`` នៅលើ signal នោះ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func take_damage(amount):
        health -= amount
        if health <= 0:
            health_depleted.emit()

 .. code-tab:: csharp C#

    public void TakeDamage(int amount)
    {
        _health -= amount;

        if (_health <= 0)
        {
            EmitSignal(SignalName.HealthDepleted);
        }
    }

Signal មួយអាចប្រកាស arguments មួយ ឬច្រើនជាជម្រើស។ បញ្ជាក់ឈ្មោះ argument នៅចន្លោះវង់ក្រចក៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    signal health_changed(old_value, new_value)

    var health = 10

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyNode : Node
    {
        [Signal]
        public delegate void HealthChangedEventHandler(int oldValue, int newValue);

        private int _health = 10;
    }

.. note::

    Signal arguments បង្ហាញនៅក្នុងផ្ទាំង Signals របស់កម្មវិធីកែសម្រួល ហើយ Godot អាចប្រើពួកវាដើម្បីបង្កើត callback functions សម្រាប់អ្នក។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកនៅតែអាចបញ្ចេញចំនួន arguments ប៉ុន្មានក៏បាននៅពេលអ្នកបញ្ចេញ signals។ ដូច្នេះ វាអាស្រ័យលើអ្នកក្នុងការបញ្ចេញតម្លៃឱ្យបានត្រឹមត្រូវ។

ដើម្បីបញ្ចេញតម្លៃរួមជាមួយ signal សូមបន្ថែមពួកវាជា arguments បន្ថែមទៅក្នុង function ``emit()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func take_damage(amount):
        var old_health = health
        health -= amount
        health_changed.emit(old_health, health)

 .. code-tab:: csharp C#

    public void TakeDamage(int amount)
    {
        int oldHealth = _health;
        _health -= amount;
        EmitSignal(SignalName.HealthChanged, oldHealth, _health);
    }

សង្ខេប
------

Node ណាមួយនៅក្នុង Godot បញ្ចេញ signals នៅពេលមានអ្វីមួយជាក់លាក់កើតឡើងចំពោះពួកវា ដូចជាប៊ូតុងត្រូវបានចុច។ Nodes ផ្សេងទៀតអាចភ្ជាប់ទៅកាន់ signals នីមួយៗ ហើយឆ្លើយតបទៅនឹងព្រឹត្តិការណ៍ដែលបានជ្រើសរើស។

Signals មានការប្រើប្រាស់ជាច្រើន។ ជាមួយពួកវា អ្នកអាចឆ្លើយតបទៅនឹង node ដែលចូល ឬចាកចេញពីពិភពហ្គេម ការប៉ះទង្គិច តួអង្គដែលចូល ឬចាកចេញពីតំបន់មួយ ធាតុនៃផ្ទៃប្រើប្រាស់ដែលផ្លាស់ប្តូរទំហំ និងច្រើនទៀត។

ឧទាហរណ៍ :ref:`Area2D <class_Area2D>` ដែលតំណាងឱ្យកាក់មួយ បញ្ចេញ signal ``body_entered`` រាល់ពេលដែល physics body របស់អ្នកលេងចូលទៅក្នុង collision shape របស់វា ដែលអនុញ្ញាតឱ្យអ្នកដឹងនៅពេលអ្នកលេងប្រមូលបានវា។

នៅក្នុងផ្នែកបន្ទាប់ :ref:`doc_your_first_2d_game` អ្នកនឹងបង្កើតហ្គេម 2D ពេញលេញមួយ ហើយយកអ្វីគ្រប់យ៉ាងដែលអ្នកបានរៀនរហូតមកដល់ពេលនេះទៅអនុវត្តជាក់ស្តែង។
