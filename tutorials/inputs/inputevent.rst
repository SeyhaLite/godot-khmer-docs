.. _doc_inputevent:

ការប្រើប្រាស់ InputEvent
========================

តើវាជាអ្វី?
-----------

ការគ្រប់គ្រងការបញ្ចូលជាធម្មតាមានភាពស្មុគស្មាញ មិនថាប្រព័ន្ធប្រតិបត្តិការ ឬវេទិកាណាក៏ដោយ។ ដើម្បីជួយសម្រួលបញ្ហានេះបន្តិច ប្រភេទទិន្នន័យភ្ជាប់មកជាមួយពិសេសមួយត្រូវបានផ្តល់ជូន គឺ :ref:`InputEvent <class_InputEvent>`។
ប្រភេទទិន្នន័យនេះអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធដើម្បីផ្ទុកប្រភេទព្រឹត្តិការណ៍បញ្ចូលជាច្រើន។ ព្រឹត្តិការណ៍បញ្ចូលធ្វើដំណើរឆ្លងកាត់ម៉ាស៊ីនហ្គេម (engine) ហើយអាចទទួលបាននៅទីតាំងជាច្រើន អាស្រ័យលើគោលបំណង។

ខាងក្រោមនេះជាឧទាហរណ៍រហ័សមួយ ដើម្បីបិទហ្គេមរបស់អ្នកប្រសិនបើគ្រាប់ចុច escape ត្រូវបានចុច៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _unhandled_input(event):
        if event is InputEventKey:
            if event.pressed and event.keycode == KEY_ESCAPE:
                get_tree().quit()

 .. code-tab:: csharp

    public override void _UnhandledInput(InputEvent @event)
    {
        if (@event is InputEventKey eventKey)
        {
            if (eventKey.Pressed && eventKey.Keycode == Key.Escape)
            {
                GetTree().Quit();
            }
        }
    }

ទោះជាយ៉ាងណាក៏ដោយ វាស្អាត និងមានភាពបត់បែនជាងក្នុងការប្រើប្រាស់មុខងារ :ref:`InputMap <class_InputMap>` ដែលបានផ្តល់ជូន ដែលអនុញ្ញាតឱ្យអ្នកកំណត់សកម្មភាពបញ្ចូល (input actions) និងផ្តល់គ្រាប់ចុចផ្សេងៗទៅឱ្យពួកវា។ តាមវិធីនេះ អ្នកអាចកំណត់គ្រាប់ចុចច្រើនសម្រាប់សកម្មភាពតែមួយ (ឧ. គ្រាប់ចុច escape នៅលើក្តារចុច និងប៊ូតុង start នៅលើ gamepad)។
បន្ទាប់មក អ្នកអាចផ្លាស់ប្តូរការកំណត់នេះបានយ៉ាងងាយស្រួលនៅក្នុង Project Settings ដោយមិនចាំបាច់កែប្រែកូដរបស់អ្នកឡើយ ហើយថែមទាំងអាចបង្កើតមុខងារកំណត់គ្រាប់ចុចលើវា ដើម្បីឱ្យហ្គេមរបស់អ្នកអាចផ្លាស់ប្តូរគ្រាប់ចុចបញ្ជាក្នុងពេលដំណើរការហ្គេម (runtime) ទៀតផង!

អ្នកអាចរៀបចំ InputMap របស់អ្នកនៅក្រោម **Project > Project Settings > Input Map** ហើយបន្ទាប់មកប្រើប្រាស់សកម្មភាពទាំងនោះដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _process(delta):
        if Input.is_action_pressed("ui_right"):
            # Move right.

 .. code-tab:: csharp

    public override void _Process(double delta)
    {
        if (Input.IsActionPressed("ui_right"))
        {
            // Move right.
        }
    }

តើវាដំណើរការយ៉ាងដូចម្តេច?
--------------------------

រាល់ព្រឹត្តិការណ៍បញ្ចូលទាំងអស់មានប្រភពចេញពីអ្នកប្រើប្រាស់/អ្នកលេង (ទោះបីជាវាអាចបង្កើត InputEvent ហើយបញ្ជូនវាត្រឡប់ទៅម៉ាស៊ីនហ្គេមវិញ ដែលមានប្រយោជន៍សម្រាប់កាយវិការប៉ះក៏ដោយ)។ DisplayServer សម្រាប់វេទិកានីមួយៗនឹងអានព្រឹត្តិការណ៍ពីប្រព័ន្ធប្រតិបត្តិការ បន្ទាប់មកបញ្ជូនវាទៅកាន់ :ref:`Window <class_Window>` ដើម (root Window)។

:ref:`Viewport <class_Viewport>` របស់បង្អួចធ្វើការងារជាច្រើនជាមួយការបញ្ចូលដែលទទួលបាន តាមលំដាប់លំដោយ៖

.. image:: img/input_event_flow.webp

1. ប្រសិនបើ Viewport កំពុងបង្កប់បង្អួចផ្សេងទៀត (embedding Windows) នោះ Viewport នឹងព្យាយាមបកស្រាយព្រឹត្តិការណ៍ក្នុងតួនាទីជាកម្មវិធីគ្រប់គ្រងបង្អួច (ឧ. សម្រាប់ការប្តូរទំហំ ឬការផ្លាស់ទីបង្អួច)។
2. បន្ទាប់មក ប្រសិនបើបង្អួចដែលបានបង្កប់ (embedded Window) កំពុងត្រូវបានផ្តោតអារម្មណ៍ (focused) ព្រឹត្តិការណ៍ត្រូវបានផ្ញើទៅកាន់បង្អួចនោះ និងដំណើរការនៅក្នុង Viewport របស់បង្អួចនោះ ហើយបន្ទាប់មកត្រូវបានចាត់ទុកថាបានដោះស្រាយរួចរាល់ (handled)។ ប្រសិនបើគ្មានបង្អួចដែលបានបង្កប់ណាមួយត្រូវបានផ្តោតអារម្មណ៍ទេ ព្រឹត្តិការណ៍ត្រូវបានផ្ញើទៅកាន់ node នៃ viewport បច្ចុប្បន្នតាមលំដាប់ខាងក្រោម។
3. ដំបូងបង្អស់ អនុគមន៍ស្តង់ដារ :ref:`Node._input() <class_Node_private_method__input>`
   នឹងត្រូវបានហៅនៅក្នុង node ណាមួយដែលបដិសេធវា (overrides it) (ហើយមិនបានបិទដំណើរការបញ្ចូលជាមួយ :ref:`Node.set_process_input() <class_Node_method_set_process_input>` ទេ)។
   ប្រសិនបើអនុគមន៍ណាមួយប្រើប្រាស់ (consumes) ព្រឹត្តិការណ៍នេះ វាអាចហៅ :ref:`Viewport.set_input_as_handled() <class_Viewport_method_set_input_as_handled>` ហើយព្រឹត្តិការណ៍នឹងមិនសាយភាយបន្តទៀតទេ។ នេះធានាថាអ្នកអាចត្រងព្រឹត្តិការណ៍ដែលចាប់អារម្មណ៍ទាំងអស់ សូម្បីតែមុន GUI ក៏ដោយ។
   សម្រាប់ការបញ្ចូលក្នុងការលេងហ្គេម (gameplay input) :ref:`Node._unhandled_input() <class_Node_private_method__unhandled_input>` ជាទូទៅគឺសមស្របជាង ព្រោះវាអនុញ្ញាតឱ្យ GUI ចាប់យកព្រឹត្តិការណ៍ជាមុន។
4. ទីពីរ វានឹងព្យាយាមបញ្ជូនការបញ្ចូលទៅកាន់ GUI ហើយមើលថាតើ control ណាមួយអាចទទួលវាបានឬអត់។ ប្រសិនបើមាន :ref:`Control <class_Control>` នឹងត្រូវបានហៅតាមរយៈអនុគមន៍និម្មិត :ref:`Control._gui_input() <class_Control_private_method__gui_input>` ហើយសញ្ញា "gui_input" នឹងត្រូវបានបញ្ចេញ (អនុគមន៍នេះអាចត្រូវបានអនុវត្តឡើងវិញដោយស្គ្រីបតាមរយៈការទទួលមរតកពីវា)។ ប្រសិនបើ control ចង់ "ប្រើប្រាស់" ព្រឹត្តិការណ៍ វានឹងហៅ :ref:`Control.accept_event() <class_Control_method_accept_event>` ហើយព្រឹត្តិការណ៍នឹងមិនសាយភាយបន្តទៀតទេ។ ប្រើលក្ខណៈសម្បត្តិ :ref:`Control.mouse_filter <class_Control_property_mouse_filter>` ដើម្បីគ្រប់គ្រងថាតើ :ref:`Control <class_Control>` ត្រូវបានជូនដំណឹងអំពីព្រឹត្តិការណ៍ម៉ៅស៍តាមរយៈ callback :ref:`Control._gui_input() <class_Control_private_method__gui_input>` ដែរឬទេ និងថាតើព្រឹត្តិការណ៍ទាំងនេះត្រូវបានបញ្ជូនបន្តទៀតឬអត់។
5. ប្រសិនបើមកដល់ពេលនេះមិនទាន់មានអ្នកណាប្រើប្រាស់ព្រឹត្តិការណ៍ទេ callback :ref:`Node._shortcut_input() <class_Node_private_method__shortcut_input>` នឹងត្រូវបានហៅប្រសិនបើបាន override (និងមិនត្រូវបានបិទដោយ :ref:`Node.set_process_shortcut_input() <class_Node_method_set_process_shortcut_input>`)។
   នេះកើតឡើងតែសម្រាប់ :ref:`InputEventKey <class_InputEventKey>`, :ref:`InputEventShortcut <class_InputEventShortcut>` និង :ref:`InputEventJoypadButton <class_InputEventJoypadButton>` ប៉ុណ្ណោះ។
   ប្រសិនបើអនុគមន៍ណាមួយប្រើប្រាស់ព្រឹត្តិការណ៍នេះ វាអាចហៅ :ref:`Viewport.set_input_as_handled() <class_Viewport_method_set_input_as_handled>` ហើយព្រឹត្តិការណ៍នឹងមិនសាយភាយបន្តទៀតទេ។ callback shortcut input គឺល្អបំផុតសម្រាប់ដោះស្រាយព្រឹត្តិការណ៍ដែលមានបំណងប្រើជាផ្លូវកាត់ (shortcuts)។
6. ប្រសិនបើមកដល់ពេលនេះមិនទាន់មានអ្នកណាប្រើប្រាស់ព្រឹត្តិការណ៍ទេ callback :ref:`Node._unhandled_key_input() <class_Node_private_method__unhandled_key_input>` នឹងត្រូវបានហៅប្រសិនបើបាន override (និងមិនត្រូវបានបិទដោយ :ref:`Node.set_process_unhandled_key_input() <class_Node_method_set_process_unhandled_key_input>`)។
   នេះកើតឡើងតែប្រសិនបើព្រឹត្តិការណ៍នោះជា :ref:`InputEventKey <class_InputEventKey>` ប៉ុណ្ណោះ។
   ប្រសិនបើអនុគមន៍ណាមួយប្រើប្រាស់ព្រឹត្តិការណ៍នេះ វាអាចហៅ :ref:`Viewport.set_input_as_handled() <class_Viewport_method_set_input_as_handled>` ហើយព្រឹត្តិការណ៍នឹងមិនសាយភាយបន្តទៀតទេ។ callback unhandled key input គឺល្អបំផុតសម្រាប់ព្រឹត្តិការណ៍គ្រាប់ចុចក្តារចុច។
7. ប្រសិនបើមកដល់ពេលនេះមិនទាន់មានអ្នកណាប្រើប្រាស់ព្រឹត្តិការណ៍ទេ callback :ref:`Node._unhandled_input() <class_Node_private_method__unhandled_input>` នឹងត្រូវបានហៅប្រសិនបើបាន override (និងមិនត្រូវបានបិទដោយ :ref:`Node.set_process_unhandled_input() <class_Node_method_set_process_unhandled_input>`)។
   ប្រសិនបើអនុគមន៍ណាមួយប្រើប្រាស់ព្រឹត្តិការណ៍នេះ វាអាចហៅ :ref:`Viewport.set_input_as_handled() <class_Viewport_method_set_input_as_handled>` ហើយព្រឹត្តិការណ៍នឹងមិនសាយភាយបន្តទៀតទេ។ callback unhandled input គឺល្អបំផុតសម្រាប់ព្រឹត្តិការណ៍លេងហ្គេមពេញអេក្រង់ ដើម្បីកុំឱ្យពួកវាត្រូវបានទទួលនៅពេលដែល GUI កំពុងសកម្ម។
8. ប្រសិនបើមិនមានអ្នកណាត្រូវការព្រឹត្តិការណ៍មកដល់ពេលនេះទេ ហើយ :ref:`Object Picking <class_viewport_property_physics_object_picking>` ត្រូវបានបើក ព្រឹត្តិការណ៍ត្រូវបានប្រើសម្រាប់ការជ្រើសរើស object (object picking)។ សម្រាប់ root viewport នេះក៏អាចត្រូវបានបើកនៅក្នុង :ref:`Project Settings <class_ProjectSettings_property_physics/common/enable_object_picking>` ផងដែរ។
   ក្នុងករណីឈុត 3D ប្រសិនបើ :ref:`Camera3D <class_Camera3D>` ត្រូវបានភ្ជាប់ទៅ Viewport កាំរស្មីមួយទៅកាន់ពិភពរូបវិទ្យា (ក្នុងទិសដៅកាំរស្មីពីការចុច) នឹងត្រូវបានបាញ់ចេញ។ ប្រសិនបើកាំរស្មីនេះប៉ះនឹង object មួយ វានឹងហៅអនុគមន៍ :ref:`CollisionObject3D._input_event() <class_CollisionObject3D_private_method__input_event>` នៅក្នុង object រូបវិទ្យាដែលពាក់ព័ន្ធ។
   ក្នុងករណីឈុត 2D តាមគោលគំនិតគឺកើតឡើងដូចគ្នាជាមួយ :ref:`CollisionObject2D._input_event() <class_CollisionObject2D_private_method__input_event>`។

នៅពេលផ្ញើព្រឹត្តិការណ៍ទៅកាន់ node កូន និង node តំណវង្សរបស់វា viewport នឹងធ្វើដូច្នេះ ដូចដែលបានបង្ហាញក្នុងក្រាហ្វិកខាងក្រោម តាមលំដាប់ reverse depth-first ដោយចាប់ផ្តើមពី node នៅផ្នែកខាងក្រោមនៃ scene tree ហើយបញ្ចប់នៅ root node។ Windows និង SubViewports ត្រូវបានលើកលែងពីដំណើរការនេះ។

.. image:: img/input_event_scene_flow.webp

.. note::

   លំដាប់នេះមិនអនុវត្តចំពោះ :ref:`Control._gui_input() <class_Control_private_method__gui_input>` ទេ ដែលប្រើវិធីសាស្ត្រផ្សេងដោយផ្អែកលើទីតាំងព្រឹត្តិការណ៍ ឬ Control ដែលកំពុងផ្តោតអារម្មណ៍។ ព្រឹត្តិការណ៍ **ម៉ៅស៍** របស់ GUI ក៏ធ្វើដំណើរឡើងតាម scene tree ផងដែរ ដោយស្ថិតក្រោមការរឹតត្បិតរបស់ :ref:`Control.mouse_filter <class_Control_property_mouse_filter>` ដែលបានពិពណ៌នាខាងលើ។ ទោះជាយ៉ាងណាក៏ដោយ ដោយសារព្រឹត្តិការណ៍ទាំងនេះកំណត់គោលដៅលើ Control ជាក់លាក់ មានតែបុព្វបុរសផ្ទាល់ (direct ancestors) នៃ Control node គោលដៅប៉ុណ្ណោះដែលទទួលបានព្រឹត្តិការណ៍នេះ។ ព្រឹត្តិការណ៍ **ក្តារចុច និង joypad** របស់ GUI *មិន* ធ្វើដំណើរឡើងតាម scene tree ទេ ហើយអាចត្រូវបានគ្រប់គ្រងដោយ Control ដែលទទួលបានពួកវាប៉ុណ្ណោះ។ បើមិនដូច្នោះទេ ពួកវានឹងត្រូវបានបញ្ជូនបន្តជាព្រឹត្តិការណ៍មិនមែន GUI តាមរយៈ :ref:`Node._unhandled_input() <class_Node_private_method__unhandled_input>`។

ដោយសារ Viewports មិនផ្ញើព្រឹត្តិការណ៍ទៅកាន់ :ref:`SubViewports <class_SubViewport>` ផ្សេងទៀតទេ វិធីសាស្ត្រមួយក្នុងចំណោមវិធីសាស្ត្រខាងក្រោមត្រូវតែប្រើ៖

1. ប្រើ :ref:`SubViewportContainer <class_SubViewportContainer>` ដែលផ្ញើព្រឹត្តិការណ៍ដោយស្វ័យប្រវត្តិទៅកាន់ :ref:`SubViewports <class_SubViewport>` កូនរបស់វា បន្ទាប់ពី :ref:`Node._input() <class_Node_private_method__input>` ឬ :ref:`Control._gui_input() <class_Control_private_method__gui_input>`។
2. អនុវត្តការសាយភាយព្រឹត្តិការណ៍ (event propagation) ដោយផ្អែកលើតម្រូវការនីមួយៗ។

ស្របតាមការរចនាផ្អែកលើ node របស់ Godot នេះអនុញ្ញាតឱ្យ node កូនឯកទេសគ្រប់គ្រង និងប្រើប្រាស់ព្រឹត្តិការណ៍ជាក់លាក់ ខណៈពេលដែលបុព្វបុរសរបស់ពួកវា និងចុងក្រោយគឺ scene root អាចផ្តល់នូវឥរិយាបថទូទៅជាងនេះប្រសិនបើចាំបាច់។

រចនាសម្ព័ន្ធនៃ InputEvent (Anatomy of an InputEvent)
-----------------------------------------------------

:ref:`InputEvent <class_InputEvent>` គឺគ្រាន់តែជាប្រភេទមូលដ្ឋានដែលភ្ជាប់មកជាមួយប៉ុណ្ណោះ វាមិនតំណាងឱ្យអ្វីជាក់លាក់ទេ ហើយមានផ្ទុកតែព័ត៌មានមូលដ្ឋានមួយចំនួនដូចជា event ID (ដែលកើនឡើងសម្រាប់ព្រឹត្តិការណ៍នីមួយៗ) លេខសន្ទស្សន៍ឧបករណ៍ (device index) ជាដើម។

មានប្រភេទឯកទេសជាច្រើននៃ InputEvent ដែលត្រូវបានពិពណ៌នាក្នុងតារាងខាងក្រោម៖

+-------------------------------------------------------------------+----------------------------------------------------------------------+
| ព្រឹត្តិការណ៍ (Event)                                             | ការពិពណ៌នា (Description)                                             |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEvent <class_InputEvent>`                              | ព្រឹត្តិការណ៍បញ្ចូលទទេ។                                              |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventKey <class_InputEventKey>`                        | មានផ្ទុក keycode និងតម្លៃ Unicode ព្រមទាំងគ្រាប់ចុចបន្សំ។            |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventMouseButton <class_InputEventMouseButton>`        | មានផ្ទុកព័ត៌មានការចុច ដូចជាប៊ូតុង គ្រាប់ចុចបន្សំ ជាដើម។              |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventMouseMotion <class_InputEventMouseMotion>`        | មានផ្ទុកព័ត៌មានចលនា ដូចជាទីតាំងធៀប ទីតាំងដាច់ខាត និងល្បឿន។           |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventJoypadMotion <class_InputEventJoypadMotion>`      | មានផ្ទុកព័ត៌មានអ័ក្សអាណាឡូករបស់ Joystick/Joypad។                     |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventJoypadButton <class_InputEventJoypadButton>`      | មានផ្ទុកព័ត៌មានប៊ូតុងរបស់ Joystick/Joypad។                           |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventScreenTouch <class_InputEventScreenTouch>`        | មានផ្ទុកព័ត៌មានការប៉ះ/លែងអេក្រង់ច្រើនចំណុច។ (មានតែលើឧបករណ៍ចល័ត)      |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventScreenDrag <class_InputEventScreenDrag>`          | មានផ្ទុកព័ត៌មានការអូសលើអេក្រង់ច្រើនចំណុច។ (មានតែលើឧបករណ៍ចល័ត)        |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventMagnifyGesture <class_InputEventMagnifyGesture>`  | មានផ្ទុកទីតាំង កត្តាពង្រីកបង្រួម ព្រមទាំងគ្រាប់ចុចបន្សំ។             |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventPanGesture <class_InputEventPanGesture>`          | មានផ្ទុកទីតាំង គម្លាត delta ព្រមទាំងគ្រាប់ចុចបន្សំ។                  |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventMIDI <class_InputEventMIDI>`                      | មានផ្ទុកព័ត៌មានទាក់ទងនឹង MIDI។                                       |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventShortcut <class_InputEventShortcut>`              | មានផ្ទុកផ្លូវកាត់ (shortcut)។                                        |
+-------------------------------------------------------------------+----------------------------------------------------------------------+
| :ref:`InputEventAction <class_InputEventAction>`                  | មានផ្ទុកសកម្មភាពទូទៅ។ ព្រឹត្តិការណ៍ទាំងនេះជារឿយៗត្រូវបានបង្កើតដោយ    |
|                                                                   | អ្នកសរសេរកម្មវិធីជាទិន្នន័យត្រឡប់។ (ព័ត៌មានបន្ថែមខាងក្រោម)           |
+-------------------------------------------------------------------+----------------------------------------------------------------------+

សកម្មភាពបញ្ចូល (Input actions)
------------------------------

សកម្មភាពបញ្ចូល គឺជាការប្រមូលផ្តុំនៃ InputEvents ចាប់ពីសូន្យ ឬច្រើន ចូលទៅក្នុងឈ្មោះដែលងាយយល់ (ឧទាហរណ៍ សកម្មភាពលំនាំដើម "ui_left" ប្រមូលផ្តុំទាំងការបញ្ចូល joypad ខាងឆ្វេង និងគ្រាប់ចុចព្រួញឆ្វេងរបស់ក្តារចុច)។ ពួកវាមិនត្រូវបានតម្រូវឱ្យតំណាងឱ្យ InputEvent មួយទេ ប៉ុន្តែមានប្រយោជន៍ព្រោះវាសង្ខេបការបញ្ចូលផ្សេងៗនៅពេលសរសេរកម្មវិធីតក្កវិជ្ជាហ្គេម។

នេះអនុញ្ញាតឱ្យ៖

-  កូដដូចគ្នាដំណើរការលើឧបករណ៍ផ្សេងៗគ្នាដែលមានការបញ្ចូលផ្សេងៗគ្នា (ឧ. ក្តារចុចនៅលើ PC, Joypad នៅលើកុងសូល)។
-  ការបញ្ចូលអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធឡើងវិញនៅពេលដំណើរការ (runtime)។
-  សកម្មភាពអាចត្រូវបានដំណើរការតាមរយៈកម្មវិធីនៅពេលដំណើរការ (runtime)។

សកម្មភាពអាចត្រូវបានបង្កើតពីម៉ឺនុយ Project Settings នៅក្នុងផ្ទាំង **Input Map** ហើយភ្ជាប់ព្រឹត្តិការណ៍បញ្ចូលទៅឱ្យវា។

ព្រឹត្តិការណ៍ណាមួយមានវិធីសាស្ត្រ :ref:`InputEvent.is_action() <class_InputEvent_method_is_action>`,
:ref:`InputEvent.is_pressed() <class_InputEvent_method_is_pressed>` និង :ref:`InputEvent.is_echo() <class_InputEvent_method_is_echo>`។

ម្យ៉ាងវិញទៀត អ្នកប្រហែលជាចង់បញ្ជូនសកម្មភាពត្រឡប់ទៅឱ្យហ្គេមវិញពីកូដហ្គេម (ឧទាហរណ៍ល្អមួយនៃរឿងនេះគឺការចាប់សញ្ញាកាយវិការប៉ះ)។
singleton Input មានវិធីសាស្ត្រមួយសម្រាប់រឿងនេះ៖
:ref:`Input.parse_input_event() <class_input_method_parse_input_event>`។ ជាធម្មតាអ្នកនឹងប្រើវាដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var ev = InputEventAction.new()
    # Set as ui_left, pressed.
    ev.action = "ui_left"
    ev.pressed = true
    # Feedback.
    Input.parse_input_event(ev)

 .. code-tab:: csharp

    var ev = new InputEventAction();
    // Set as ui_left, pressed.
    ev.Action = "ui_left";
    ev.Pressed = true;
    // Feedback.
    Input.ParseInputEvent(ev);


.. seealso::

   សូមមើល :ref:`doc_first_3d_game_input_actions` សម្រាប់មេរៀនស្តីពីការបន្ថែមសកម្មភាពបញ្ចូលនៅក្នុង Project Settings។

InputMap
--------

ការកែសម្រួល និងការកំណត់ការបញ្ចូលឡើងវិញពីកូដ គឺជារឿងដែលត្រូវការជាញឹកញាប់។ ប្រសិនបើលំហូរការងារទាំងមូលរបស់អ្នកពឹងផ្អែកលើសកម្មភាព singleton :ref:`InputMap <class_InputMap>` គឺល្អបំផុតសម្រាប់ការកំណត់ឡើងវិញ ឬបង្កើតសកម្មភាពផ្សេងៗនៅពេលដំណើរការ (runtime)។ singleton នេះមិនត្រូវបានរក្សាទុកទេ (ត្រូវតែកែប្រែដោយដៃ) ហើយស្ថានភាពរបស់វាត្រូវបានដំណើរការពីការកំណត់គម្រោង (project.godot)។ ដូច្នេះ ប្រព័ន្ធឌីណាមិកប្រភេទនេះត្រូវការរក្សាទុកការកំណត់តាមវិធីដែលអ្នកសរសេរកម្មវិធីយល់ថាសមស្របបំផុត។
