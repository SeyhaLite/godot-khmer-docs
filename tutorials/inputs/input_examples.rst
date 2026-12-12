.. _doc_input_examples:

ឧទាហរណ៍អំពីការបញ្ចូល (Input examples)
======================================

សេចក្តីផ្តើម
------------

នៅក្នុងមេរៀននេះ អ្នកនឹងរៀនពីរបៀបប្រើប្រាស់ប្រព័ន្ធ :ref:`InputEvent <class_InputEvent>` របស់ Godot ដើម្បីចាប់យកការបញ្ចូលពីអ្នកលេង។ មានប្រភេទនៃការបញ្ចូលជាច្រើនដែលហ្គេមរបស់អ្នកអាចប្រើប្រាស់ ដូចជា ក្តារចុច (keyboard) ឧបករណ៍បញ្ជាហ្គេម (gamepad) ម៉ៅស៍ (mouse) ជាដើម ហើយក៏មានវិធីជាច្រើនដើម្បីបំប្លែងការបញ្ចូលទាំងនោះទៅជាសកម្មភាពនៅក្នុងហ្គេមរបស់អ្នកផងដែរ។ ឯកសារនេះនឹងបង្ហាញអ្នកពីសេណារីយ៉ូទូទៅបំផុតមួយចំនួន ដែលអ្នកអាចប្រើជាចំណុចចាប់ផ្តើមសម្រាប់គម្រោងផ្ទាល់ខ្លួនរបស់អ្នក។

.. note:: សម្រាប់ទិដ្ឋភាពលម្អិតអំពីរបៀបដែលប្រព័ន្ធព្រឹត្តិការណ៍បញ្ចូល (input event system) របស់ Godot ដំណើរការ
          សូមមើល :ref:`doc_inputevent`។

ព្រឹត្តិការណ៍ ធៀបនឹង ការសួររកស្ថានភាព (Events versus polling)
--------------------------------------------------------------

ជួនកាលអ្នកចង់ឱ្យហ្គេមរបស់អ្នកឆ្លើយតបទៅនឹងព្រឹត្តិការណ៍បញ្ចូលជាក់លាក់ណាមួយ ដូចជាការចុចប៊ូតុង "លោត" (jump) ជាដើម។ សម្រាប់ស្ថានភាពផ្សេងទៀត អ្នកប្រហែលជាចង់ឱ្យអ្វីមួយកើតឡើងដរាបណាគ្រាប់ចុចត្រូវបានចុចឱ្យជាប់ ដូចជាការផ្លាស់ទី។ ក្នុងករណីដំបូង អ្នកអាចប្រើអនុគមន៍ ``_input()`` ដែលនឹងត្រូវបានហៅរាល់ពេលដែលមានព្រឹត្តិការណ៍បញ្ចូលកើតឡើង។ ក្នុងករណីទីពីរ Godot ផ្តល់នូវ singleton :ref:`Input <class_Input>` ដែលអ្នកអាចប្រើដើម្បីសួររកស្ថានភាពនៃការបញ្ចូល។

ឧទាហរណ៍៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event.is_action_pressed("jump"):
            jump()


    func _physics_process(delta):
        if Input.is_action_pressed("move_right"):
            # Move as long as the key/button is pressed.
            position.x += speed * delta

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event.IsActionPressed("jump"))
        {
            Jump();
        }
    }

    public override void _PhysicsProcess(double delta)
    {
        if (Input.IsActionPressed("move_right"))
        {
            // Move as long as the key/button is pressed.
            position.X += speed * (float)delta;
        }
    }

នេះផ្តល់ឱ្យអ្នកនូវភាពបត់បែនក្នុងការលាយបញ្ចូលគ្នានូវប្រភេទនៃការដំណើរការការបញ្ចូលដែលអ្នកធ្វើ។

សម្រាប់ផ្នែកដែលនៅសល់នៃមេរៀននេះ យើងនឹងផ្តោតលើការចាប់យកព្រឹត្តិការណ៍នីមួយៗនៅក្នុង ``_input()``។

ព្រឹត្តិការណ៍បញ្ចូល (Input events)
----------------------------------

ព្រឹត្តិការណ៍បញ្ចូល គឺជា object ដែលទទួលមរតកពី :ref:`InputEvent <class_InputEvent>`។
អាស្រ័យលើប្រភេទព្រឹត្តិការណ៍ object នោះនឹងមានលក្ខណៈសម្បត្តិ (properties) ជាក់លាក់ដែលទាក់ទងនឹងព្រឹត្តិការណ៍នោះ។ ដើម្បីមើលថាតើព្រឹត្តិការណ៍ទាំងនោះមានទម្រង់បែបណា សូមបន្ថែម Node មួយ ហើយភ្ជាប់ស្គ្រីបខាងក្រោមនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node


    func _input(event):
        print(event.as_text())

 .. code-tab:: csharp

    using Godot;

    public partial class Node : Godot.Node
    {
        public override void _Input(InputEvent @event)
        {
            GD.Print(@event.AsText());
        }
    }

នៅពេលអ្នកចុចគ្រាប់ចុច រំកិលម៉ៅស៍ និងធ្វើការបញ្ចូលផ្សេងទៀត អ្នកនឹងឃើញព្រឹត្តិការណ៍នីមួយៗរំកិលឡើងក្នុងបង្អួចលទ្ធផល (output window)។ ខាងក្រោមនេះជាឧទាហរណ៍នៃលទ្ធផល៖

::

    A
    Mouse motion at position ((971, 5)) with velocity ((0, 0))
    Right Mouse Button
    Mouse motion at position ((870, 243)) with velocity ((0.454937, -0.454937))
    Left Mouse Button
    Mouse Wheel Up
    A
    B
    Shift
    Alt+Shift
    Alt
    Shift+T
    Mouse motion at position ((868, 242)) with velocity ((-2.134768, 2.134768))

ដូចដែលអ្នកអាចឃើញ លទ្ធផលគឺខុសគ្នាខ្លាំងសម្រាប់ប្រភេទផ្សេងៗគ្នានៃការបញ្ចូល។ ព្រឹត្តិការណ៍គ្រាប់ចុចក្តារចុចថែមទាំងត្រូវបានបោះពុម្ពជានិមិត្តសញ្ញាគ្រាប់ចុចរបស់វាទៀតផង។ ឧទាហរណ៍ ចូរយើងពិចារណាលើ :ref:`InputEventMouseButton <class_InputEventMouseButton>`។
វាទទួលមរតកពីថ្នាក់ (classes) ខាងក្រោមនេះ៖

- :ref:`InputEvent <class_InputEvent>` - ថ្នាក់មូលដ្ឋានសម្រាប់ព្រឹត្តិការណ៍បញ្ចូលទាំងអស់
- :ref:`InputEventWithModifiers <class_InputEventWithModifiers>` - បន្ថែមសមត្ថភាពក្នុងការពិនិត្យមើលថាតើគ្រាប់ចុចបន្សំ (modifiers) ត្រូវបានចុចឬអត់ ដូចជា :kbd:`Shift` ឬ :kbd:`Alt`។
- :ref:`InputEventMouse <class_InputEventMouse>` - បន្ថែមលក្ខណៈសម្បត្តិព្រឹត្តិការណ៍ម៉ៅស៍ ដូចជា ``position``
- :ref:`InputEventMouseButton <class_InputEventMouseButton>` - មានលេខសន្ទស្សន៍នៃប៊ូតុងដែលត្រូវបានចុច ថាតើវាជាការចុចពីរដង (double-click) ឬអត់ ។ល។

.. tip:: វាជាគំនិតល្អក្នុងការបើកឯកសារយោងថ្នាក់ (class reference) ទុកចោល ខណៈពេលអ្នកកំពុងធ្វើការជាមួយព្រឹត្តិការណ៍ ដើម្បីឱ្យអ្នកអាចពិនិត្យមើលលក្ខណៈសម្បត្តិ និងវិធីសាស្ត្រដែលមានសម្រាប់ប្រភេទព្រឹត្តិការណ៍នោះ។

អ្នកអាចជួបប្រទះកំហុស ប្រសិនបើអ្នកព្យាយាមចូលប្រើលក្ខណៈសម្បត្តិនៅលើប្រភេទបញ្ចូលដែលមិនមានលក្ខណៈសម្បត្តិនោះ ឧទាហរណ៍ដូចជាការហៅ ``position`` នៅលើ ``InputEventKey``។ ដើម្បីជៀសវាងបញ្ហានេះ សូមប្រាកដថាអ្នកបានសាកល្បងប្រភេទព្រឹត្តិការណ៍ជាមុនសិន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event is InputEventMouseButton:
            print("mouse button event at ", event.position)

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventMouseButton mouseEvent)
        {
            GD.Print("mouse button event at ", mouseEvent.Position);
        }
    }

.. _doc_input_examples_input_map:

InputMap
--------

:ref:`InputMap <class_InputMap>` គឺជាវិធីដែលមានភាពបត់បែនបំផុតដើម្បីគ្រប់គ្រងការបញ្ចូលច្រើនប្រភេទ។ អ្នកប្រើវាដោយបង្កើត *សកម្មភាព* (actions) បញ្ចូលដែលមានឈ្មោះ ដែលអ្នកអាចកំណត់ព្រឹត្តិការណ៍បញ្ចូលចំនួនប៉ុន្មានក៏បានទៅឱ្យវា ដូចជាការចុចគ្រាប់ចុច ឬការចុចម៉ៅស៍។
ដើម្បីមើលពួកវា និងបន្ថែមសកម្មភាពផ្ទាល់ខ្លួនរបស់អ្នក សូមបើក Project -> Project Settings ហើយជ្រើសរើសផ្ទាំង InputMap៖

.. image:: img/inputs_inputmap.webp

.. tip::

    គម្រោង Godot ថ្មីរួមបញ្ចូលសកម្មភាពលំនាំដើមមួយចំនួនដែលត្រូវបានកំណត់រួចជាស្រេច។
    ដើម្បីមើលពួកវា សូមបើក :button:`Show Built-in Actions` នៅក្នុងផ្ទាំង InputMap។

    ទោះបីជាមិនតម្រូវជាដាច់ខាតក៏ដោយ វាត្រូវបានណែនាំឱ្យប្រើទម្រង់ដាក់ឈ្មោះ ``snake_case``
    សម្រាប់ឈ្មោះសកម្មភាពបញ្ចូល។

ការចាប់យកសកម្មភាព (Capturing actions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលអ្នកបានកំណត់សកម្មភាពរបស់អ្នករួចហើយ អ្នកអាចដំណើរការពួកវានៅក្នុងស្គ្រីបរបស់អ្នកដោយប្រើ ``is_action_pressed()`` និង ``is_action_released()`` តាមរយៈការបញ្ជូនឈ្មោះនៃសកម្មភាពដែលអ្នកកំពុងស្វែងរក៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event.is_action_pressed("my_action"):
            print("my_action occurred!")

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event.IsActionPressed("my_action"))
        {
            GD.Print("my_action occurred!");
        }
    }

ព្រឹត្តិការណ៍ក្តារចុច (Keyboard events)
-----------------------------------------

ព្រឹត្តិការណ៍ក្តារចុចត្រូវបានចាប់យកនៅក្នុង :ref:`InputEventKey <class_InputEventKey>`។
ខណៈពេលដែលវាត្រូវបានណែនាំឱ្យប្រើសកម្មភាពបញ្ចូលជំនួសវិញ ក៏អាចមានករណីដែលអ្នកចង់ពិនិត្យមើលព្រឹត្តិការណ៍គ្រាប់ចុចដោយឡែកផងដែរ។ សម្រាប់ឧទាហរណ៍នេះ ចូរយើងពិនិត្យមើលគ្រាប់ចុច :kbd:`T`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event is InputEventKey and event.pressed:
            if event.keycode == KEY_T:
                print("T was pressed")

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventKey keyEvent && keyEvent.Pressed)
        {
            if (keyEvent.Keycode == Key.T)
            {
                GD.Print("T was pressed");
            }
        }
    }

.. tip:: សូមមើល :ref:`@GlobalScope_Key <enum_@GlobalScope_Key>` សម្រាប់បញ្ជីនៃថេរ keycode។

.. warning::

    ដោយសារបញ្ហា *keyboard ghosting* មិនមែនគ្រប់ការចុចគ្រាប់ចុចទាំងអស់សុទ្ធតែអាចត្រូវបានកត់ត្រានៅពេលតែមួយនោះទេ ប្រសិនបើអ្នកចុចគ្រាប់ចុចច្រើនពេកក្នុងពេលដំណាលគ្នា។ ដោយសារទីតាំងរបស់វានៅលើក្តារចុច គ្រាប់ចុចមួយចំនួនងាយនឹងជួបប្រទះ ghosting ជាងគ្រាប់ចុចផ្សេងទៀត។ ក្តារចុចខ្លះមានមុខងារ antighosting នៅកម្រិតផ្នែករឹង ប៉ុន្តែជាទូទៅមុខងារនេះមិនមាននៅលើក្តារចុចតម្លៃទាប និងក្តារចុចកុំព្យូទ័រយួរដៃទេ។

    ជាលទ្ធផល វាត្រូវបានណែនាំឱ្យប្រើប្លង់ក្តារចុចលំនាំដើមដែលត្រូវបានរចនាឡើងដើម្បីដំណើរការល្អនៅលើក្តារចុចដែលគ្មាន antighosting។ សូមមើល `សំណួរ Gamedev Stack Exchange នេះ <https://gamedev.stackexchange.com/a/109002>`__ សម្រាប់ព័ត៌មានបន្ថែម។

គ្រាប់ចុចបន្សំក្តារចុច (Keyboard modifiers)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

លក្ខណៈសម្បត្តិគ្រាប់ចុចបន្សំត្រូវបានទទួលមរតកពី
:ref:`InputEventWithModifiers <class_InputEventWithModifiers>`។ នេះអនុញ្ញាតឱ្យអ្នកពិនិត្យមើលបន្សំគ្រាប់ចុចដោយប្រើលក្ខណៈសម្បត្តិ boolean។ ឧបមាថាអ្នកចង់ឱ្យរឿងមួយកើតឡើងនៅពេលចុច :kbd:`T` ប៉ុន្តែចង់ឱ្យរឿងផ្សេងកើតឡើងនៅពេលចុច :kbd:`Shift + T`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event is InputEventKey and event.pressed:
            if event.keycode == KEY_T:
                if event.shift_pressed:
                    print("Shift+T was pressed")
                else:
                    print("T was pressed")

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventKey keyEvent && keyEvent.Pressed)
        {
            switch (keyEvent.Keycode)
            {
                case Key.T:
                    GD.Print(keyEvent.ShiftPressed ? "Shift+T was pressed" : "T was pressed");
                    break;
            }
        }
    }

.. tip:: សូមមើល :ref:`@GlobalScope_Key <enum_@GlobalScope_Key>` សម្រាប់បញ្ជីនៃថេរ keycode។

ព្រឹត្តិការណ៍ម៉ៅស៍ (Mouse events)
-----------------------------------

ព្រឹត្តិការណ៍ម៉ៅស៍មានប្រភពចេញពីថ្នាក់ :ref:`InputEventMouse <class_InputEventMouse>` ហើយត្រូវបានបែងចែកជាពីរប្រភេទ៖ :ref:`InputEventMouseButton <class_InputEventMouseButton>` និង :ref:`InputEventMouseMotion <class_InputEventMouseMotion>`។ ចំណាំថា នេះមានន័យថាព្រឹត្តិការណ៍ម៉ៅស៍ទាំងអស់នឹងមានលក្ខណៈសម្បត្តិ ``position``។

ប៊ូតុងម៉ៅស៍ (Mouse buttons)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការចាប់យកប៊ូតុងម៉ៅស៍គឺស្រដៀងគ្នាខ្លាំងទៅនឹងការគ្រប់គ្រងព្រឹត្តិការណ៍គ្រាប់ចុច។ :ref:`@GlobalScope_MouseButton <enum_@GlobalScope_MouseButton>`
មានបញ្ជីនៃថេរ ``MOUSE_BUTTON_*`` សម្រាប់ប៊ូតុងនីមួយៗដែលអាចមាន ដែលនឹងត្រូវបានរាយការណ៍នៅក្នុងលក្ខណៈសម្បត្តិ ``button_index`` របស់ព្រឹត្តិការណ៍។ ចំណាំថា កង់រមូរ (scrollwheel) ក៏ត្រូវបានរាប់ជាប៊ូតុងផងដែរ — និយាយឱ្យច្បាស់គឺប៊ូតុងពីរ ដោយទាំង ``MOUSE_BUTTON_WHEEL_UP`` និង ``MOUSE_BUTTON_WHEEL_DOWN`` គឺជាព្រឹត្តិការណ៍ដាច់ដោយឡែកពីគ្នា។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        if event is InputEventMouseButton:
            if event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
                print("Left button was clicked at ", event.position)
            if event.button_index == MOUSE_BUTTON_WHEEL_UP and event.pressed:
                print("Wheel up")

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        if (@event is InputEventMouseButton mouseEvent && mouseEvent.Pressed)
        {
            switch (mouseEvent.ButtonIndex)
            {
                case MouseButton.Left:
                    GD.Print($"Left button was clicked at {mouseEvent.Position}");
                    break;
                case MouseButton.WheelUp:
                    GD.Print("Wheel up");
                    break;
            }
        }
    }

ចលនាម៉ៅស៍ (Mouse motion)
~~~~~~~~~~~~~~~~~~~~~~~~~

ព្រឹត្តិការណ៍ :ref:`InputEventMouseMotion <class_InputEventMouseMotion>` កើតឡើងរាល់ពេលដែលម៉ៅស៍ផ្លាស់ទី។ អ្នកអាចស្វែងរកចម្ងាយនៃការផ្លាស់ទីតាមរយៈលក្ខណៈសម្បត្តិ ``relative``។

ខាងក្រោមនេះគឺជាឧទាហរណ៍នៃការប្រើប្រាស់ព្រឹត្តិការណ៍ម៉ៅស៍ដើម្បីអូសនិងទម្លាក់ (drag-and-drop) node :ref:`Sprite2D <class_Sprite2D>` មួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node


    var dragging = false
    var click_radius = 32 # Size of the sprite.


    func _input(event):
        if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
            if (event.position - $Sprite2D.position).length() < click_radius:
                # Start dragging if the click is on the sprite.
                if not dragging and event.pressed:
                    dragging = true
            # Stop dragging if the button is released.
            if dragging and not event.pressed:
                dragging = false

        if event is InputEventMouseMotion and dragging:
            # While dragging, move the sprite with the mouse.
            $Sprite2D.position = event.position

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private bool _dragging = false;
        private int _clickRadius = 32; // Size of the sprite.

        public override void _Input(InputEvent @event)
        {
            Sprite2D sprite = GetNodeOrNull<Sprite2D>("Sprite2D");
            if (sprite == null)
            {
                return; // No suitable node was found.
            }

            if (@event is InputEventMouseButton mouseEvent && mouseEvent.ButtonIndex == MouseButton.Left)
            {
                if ((mouseEvent.Position - sprite.Position).Length() < _clickRadius)
                {
                    // Start dragging if the click is on the sprite.
                    if (!_dragging && mouseEvent.Pressed)
                    {
                        _dragging = true;
                    }
                }
                // Stop dragging if the button is released.
                if (_dragging && !mouseEvent.Pressed)
                {
                    _dragging = false;
                }
            }
            else
            {
                if (@event is InputEventMouseMotion motionEvent && _dragging)
                {
                    // While dragging, move the sprite with the mouse.
                    sprite.Position = motionEvent.Position;
                }
            }
        }
    }

ព្រឹត្តិការណ៍ប៉ះអេក្រង់ (Touch events)
--------------------------------------

ប្រសិនបើអ្នកកំពុងប្រើឧបករណ៍អេក្រង់ប៉ះ (touchscreen) អ្នកអាចបង្កើតព្រឹត្តិការណ៍ប៉ះអេក្រង់បាន។
:ref:`InputEventScreenTouch <class_InputEventScreenTouch>` គឺសមមូលនឹងព្រឹត្តិការណ៍ចុចម៉ៅស៍ ហើយ :ref:`InputEventScreenDrag <class_InputEventScreenDrag>` ដំណើរការស្រដៀងគ្នាខ្លាំងទៅនឹងចលនាម៉ៅស៍។

.. tip:: ដើម្បីសាកល្បងព្រឹត្តិការណ៍ប៉ះអេក្រង់របស់អ្នកនៅលើឧបករណ៍ដែលគ្មានអេក្រង់ប៉ះ សូមបើក Project Settings ហើយចូលទៅកាន់ផ្នែក "Input Devices/Pointing"។ បើកដំណើរការ "Emulate Touch From Mouse" នោះគម្រោងរបស់អ្នកនឹងបកប្រែការចុច និងចលនាម៉ៅស៍ទៅជាព្រឹត្តិការណ៍ប៉ះអេក្រង់។
