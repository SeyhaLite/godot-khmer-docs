.. _doc_custom_gui_controls:

Control GUI ផ្ទាល់ខ្លួន
=======================

Control ច្រើនម្ល៉េះ...
----------------------

ប៉ុន្តែនៅតែមិនដែលគ្រប់គ្រាន់ទេ។ ការបង្កើត control ផ្ទាល់ខ្លួនរបស់អ្នកដែលដំណើរការតាមរបៀបដែលអ្នកចង់បាន គឺជាចំណង់ចំណូលចិត្តរបស់អ្នកសរសេរកម្មវិធី GUI ស្ទើរតែគ្រប់រូប។ Godot ផ្តល់ជូននូវ control ជាច្រើន ប៉ុន្តែពួកវាប្រហែលជាមិនដំណើរការដូចអ្វីដែលអ្នកចង់បានទាំងស្រុងនោះទេ។ មុននឹងទាក់ទងអ្នកអភិវឌ្ឍន៍ជាមួយនឹង pull request ដើម្បីគាំទ្ររបាររមូរអង្កត់ទ្រូង យ៉ាងហោចណាស់វាជាការល្អក្នុងការដឹងពីរបៀបបង្កើត control ទាំងនេះយ៉ាងងាយស្រួលពីស្គ្រីប។

ការគូរ
------

សម្រាប់ការគូរ វាត្រូវបានណែនាំឱ្យពិនិត្យមើលមេរៀន :ref:`doc_custom_drawing_in_2d`។
គោលការណ៍ដូចគ្នានេះត្រូវបានអនុវត្ត។ មានអនុគមន៍មួយចំនួនដែលគួរនិយាយដល់ដោយសារតែប្រយោជន៍របស់វានៅពេលគូរ ដូច្នេះពួកវានឹងត្រូវបានលម្អិតនៅបន្ទាប់៖

ការពិនិត្យមើលទំហំរបស់ control
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មិនដូចណូដ 2D ទេ "ទំហំ" (size) មានសារៈសំខាន់ជាមួយ control ព្រោះវាជួយរៀបចំពួកវាក្នុងប្លង់ត្រឹមត្រូវ។ សម្រាប់ការនេះ លក្ខណៈសម្បត្តិ :ref:`Control.size <class_Control_property_size>` ត្រូវបានផ្តល់ជូន។ ការពិនិត្យមើលវាកំឡុងពេល ``_draw()`` គឺចាំបាច់ណាស់ដើម្បីធានាថាអ្វីៗគ្រប់យ៉ាងស្ថិតនៅក្នុងព្រំដែន។

ការពិនិត្យមើល focus
~~~~~~~~~~~~~~~~~~~~

Control មួយចំនួន (ដូចជាប៊ូតុង ឬកម្មវិធីកែសម្រួលអត្ថបទ) អាចផ្តល់ input focus សម្រាប់ការបញ្ចូលតាមក្ដារចុច ឬ joypad។ ឧទាហរណ៍នៃរឿងនេះគឺការវាយបញ្ចូលអត្ថបទ ឬការចុចប៊ូតុង។ នេះត្រូវបានគ្រប់គ្រងដោយលក្ខណៈសម្បត្តិ :ref:`Control.focus_mode <class_Control_property_focus_mode>`។ នៅពេលគូរ ហើយប្រសិនបើ control គាំទ្រ input focus វាតែងតែចង់បានឱ្យបង្ហាញសញ្ញាសម្គាល់ណាមួយ (ការបន្លិច ប្រអប់ ។ល។) ដើម្បីបង្ហាញថានេះគឺជា control ដែលកំពុងមាន focus បច្ចុប្បន្ន។ ដើម្បីពិនិត្យមើលស្ថានភាពនេះ វិធីសាស្ត្រ :ref:`Control.has_focus() <class_Control_method_has_focus>` មានស្រាប់។ ឧទាហរណ៍

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        if has_focus():
             draw_selected()
        else:
             draw_normal()

 .. code-tab:: csharp

    public override void _Draw()
    {
        if (HasFocus())
        {
            DrawSelected()
        }
        else
        {
            DrawNormal();
        }
    }

ការកំណត់ទំហំ
-------------

ដូចដែលបានរៀបរាប់ពីមុន ទំហំមានសារៈសំខាន់ចំពោះ control។ នេះអនុញ្ញាតឱ្យពួកវារៀបចំប្លង់បានត្រឹមត្រូវ នៅពេលដាក់ចូលទៅក្នុងក្រឡាចត្រង្គ (grids), container ឬដាក់យុថ្កា (anchored)។
Control ភាគច្រើនផ្តល់នូវ *ទំហំអប្បបរមា* (minimum size) ដើម្បីជួយរៀបចំប្លង់ពួកវាឱ្យបានត្រឹមត្រូវ។ ឧទាហរណ៍ ប្រសិនបើ control ត្រូវបានដាក់បញ្ឈរលើគ្នាដោយប្រើ :ref:`VBoxContainer <class_VBoxContainer>` ទំហំអប្បបរមានឹងធានាថា control ផ្ទាល់ខ្លួនរបស់អ្នកមិនត្រូវបានសង្កត់រួមតូចដោយ control ផ្សេងទៀតនៅក្នុង container ឡើយ។

ដើម្បីផ្តល់ callback នេះ គ្រាន់តែ override
:ref:`Control._get_minimum_size() <class_Control_private_method__get_minimum_size>`
ឧទាហរណ៍៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _get_minimum_size():
        return Vector2(30, 30)

 .. code-tab:: csharp

    public override Vector2 _GetMinimumSize()
    {
        return new Vector2(20, 20);
    }

ម្យ៉ាងទៀត កំណត់វាដោយប្រើអនុគមន៍៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        set_custom_minimum_size(Vector2(30, 30))

 .. code-tab:: csharp

    public override void _Ready()
    {
        CustomMinimumSize = new Vector2(20, 20);
    }

ការបញ្ចូល (Input)
-----------------

Control ផ្តល់នូវជំនួយការមួយចំនួនដើម្បីធ្វើឱ្យការគ្រប់គ្រងព្រឹត្តិការណ៍បញ្ចូលកាន់តែងាយស្រួលជាងណូដធម្មតា។

ព្រឹត្តិការណ៍បញ្ចូល
~~~~~~~~~~~~~~~~~~~

មានមេរៀនមួយចំនួនអំពីការបញ្ចូលមុនមេរៀននេះ ប៉ុន្តែវាមានតម្លៃក្នុងការនិយាយថា control មានវិធីសាស្ត្របញ្ចូលពិសេសមួយដែលដំណើរការតែនៅពេល៖

-  ទ្រនិចម៉ៅស៍ស្ថិតនៅលើ control។
-  ប៊ូតុងត្រូវបានចុចលើ control នេះ (control តែងតែចាប់យកការបញ្ចូលរហូតដល់ប៊ូតុងត្រូវបានលែង)
-  Control ផ្តល់ focus តាមក្ដារចុច/joypad តាមរយៈ :ref:`Control.focus_mode <class_Control_property_focus_mode>`។

អនុគមន៍នេះគឺ
:ref:`Control._gui_input() <class_Control_private_method__gui_input>`។
ដើម្បីប្រើវា សូម override វានៅក្នុង control របស់អ្នក។ មិនចាំបាច់កំណត់ processing ណាមួយឡើយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Control

    func _gui_input(event):
       if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.pressed:
           print("Left mouse button was pressed!")

 .. code-tab:: csharp

    public override void _GuiInput(InputEvent @event)
    {
        if (@event is InputEventMouseButton mbe && mbe.ButtonIndex == MouseButton.Left && mbe.Pressed)
        {
            GD.Print("Left mouse button was pressed!");
        }
    }

សម្រាប់ព័ត៌មានបន្ថែមអំពីព្រឹត្តិការណ៍ខ្លួនឯង សូមមើលមេរៀន :ref:`doc_inputevent`។

ការជូនដំណឹង (Notifications)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Control ក៏មានការជូនដំណឹងមានប្រយោជន៍ជាច្រើនដែលមិនមាន callback ដាច់ដោយឡែក ប៉ុន្តែអាចត្រូវបានពិនិត្យជាមួយវិធីសាស្ត្រនិម្មិត :ref:`_notification() <class_Object_private_method__notification>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _notification(what):
        match what:
            NOTIFICATION_MOUSE_ENTER:
                pass # Mouse entered the area of this control or any child control.
            NOTIFICATION_MOUSE_EXIT:
                pass # Mouse exited the area of this control or any child control.
            NOTIFICATION_MOUSE_ENTER_SELF:
                pass # Mouse entered the area of this control.
            NOTIFICATION_MOUSE_EXIT_SELF:
                pass # Mouse exited the area of this control.
            NOTIFICATION_FOCUS_ENTER:
                pass # Control gained focus.
            NOTIFICATION_FOCUS_EXIT:
                pass # Control lost focus.
            NOTIFICATION_SCROLL_BEGIN:
                pass # Control is in a ScrollContainer that has started scrolling with a touch event.
                # Interacting with the scroll bar, using the mouse wheel or keyboard to scroll
                # do not send this notification.
            NOTIFICATION_SCROLL_END:
                pass # Control is in a ScrollContainer that has stopped scrolling with a touch event.
                # Interacting with the scroll bar, using the mouse wheel or keyboard to scroll
                # do not send this notification.
            NOTIFICATION_THEME_CHANGED:
                pass # Theme used to draw the control changed.
                # Redrawing with `queue_redraw()` is recommended if using a theme.
            NOTIFICATION_VISIBILITY_CHANGED:
                pass # Control became visible or invisible;
                # Check its new visibility with the `visible` property.
            NOTIFICATION_RESIZED:
                pass # Control changed size; check new size with the `size` property.
            NOTIFICATION_LAYOUT_DIRECTION_CHANGED:
                pass # Control changed its layout direction from left-to-right to right-to-left or vice versa.
                # Check its new layout direction with the `layout_direction` property.

 .. code-tab:: csharp

    public override void _Notification(int what)
    {
        switch (what)
        {
            case NotificationMouseEnter:
                // Mouse entered the area of this control or any child control.
                break;

            case NotificationMouseExit:
                // Mouse exited the area of this control or any child control.
                break;

            case NotificationMouseEnterSelf:
                // Mouse entered the area of this control.
                break;

            case NotificationMouseExitSelf:
                // Mouse exited the area of this control.
                break;

            case NotificationFocusEnter:
                // Control gained focus.
                break;

            case NotificationFocusExit:
                // Control lost focus.
                break;

            case NotificationScrollBegin:
                // Control is in a ScrollContainer that has started scrolling with a touch event.
                // Interacting with the scroll bar, using the mouse wheel or keyboard to scroll
                // do not send this notification.
                break;

            case NotificationScrollEnd:
                // Control is in a ScrollContainer that has stopped scrolling with a touch event.
                // Interacting with the scroll bar, using the mouse wheel or keyboard to scroll
                // do not send this notification.
                break;

            case NotificationThemeChanged:
                // Theme used to draw the control changed;
                // Redrawing with `QueueRedraw()` is recommended if using a theme.
                break;

            case NotificationVisibilityChanged:
                // Control became visible or invisible;
                // Check its new visibility with the `Visible` property.
                break;

            case NotificationResized:
                // Control changed size; check new size with the `Size` property.
                break;

            case NotificationLayoutDirectionChanged:
                // Control changed its layout direction from left-to-right to right-to-left or vice versa.
                // Check its new layout direction with the `LayoutDirection` property.
                break;
        }
    }
