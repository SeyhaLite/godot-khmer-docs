.. _doc_mouse_and_input_coordinates:

កូអរដោនេម៉ៅស៍ និងការបញ្ចូល (Mouse and input coordinates)
==========================================================

អំពីមេរៀននេះ
------------

មូលហេតុនៃមេរៀនខ្លីនេះ គឺដើម្បីបំភ្លឺកំហុសទូទៅជាច្រើនអំពីកូអរដោនេការបញ្ចូល ការទទួលបានទីតាំងម៉ៅស៍ និងកម្រិតបង្ហាញអេក្រង់ ជាដើម។

កូអរដោនេបង្ហាញរបស់ផ្នែករឹង (Hardware display coordinates)
---------------------------------------------------------

ការប្រើប្រាស់កូអរដោនេផ្នែករឹងគឺសមហេតុផលក្នុងករណីសរសេរ UI ស្មុគស្មាញដែលត្រូវដំណើរការលើកុំព្យូទ័រ (PC) ដូចជា កម្មវិធីកែសម្រួល (editors) ហ្គេម MMO ឧបករណ៍ផ្សេងៗ ។ល។ ទោះជាយ៉ាងណាក៏ដោយ វាមិនសូវសមហេតុផលទេនៅក្រៅវិសាលភាពនោះ។

កូអរដោនេបង្ហាញរបស់ Viewport (Viewport display coordinates)
----------------------------------------------------------

Godot ប្រើប្រាស់ viewport ដើម្បីបង្ហាញមាតិកា ហើយ viewport អាចត្រូវបានពង្រីកឬបង្រួមតាមជម្រើសជាច្រើន (សូមមើលមេរៀន :ref:`doc_multiple_resolutions`)។ ដូច្នេះ សូមប្រើអនុគមន៍នៅក្នុង node ដើម្បីទទួលបានកូអរដោនេម៉ៅស៍ និងទំហំ viewport ឧទាហរណ៍៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _input(event):
        # Mouse in viewport coordinates.
        if event is InputEventMouseButton:
            print("Mouse Click/Unclick at: ", event.position)
        elif event is InputEventMouseMotion:
            print("Mouse Motion at: ", event.position)

        # Print the size of the viewport.
        print("Viewport Resolution is: ", get_viewport().get_visible_rect().size)

 .. code-tab:: csharp

    public override void _Input(InputEvent @event)
    {
        // Mouse in viewport coordinates.
        if (@event is InputEventMouseButton eventMouseButton)
        {
            GD.Print("Mouse Click/Unclick at: ", eventMouseButton.Position);
        }
        else if (@event is InputEventMouseMotion eventMouseMotion)
        {
            GD.Print("Mouse Motion at: ", eventMouseMotion.Position);
        }

        // Print the size of the viewport.
        GD.Print("Viewport Resolution is: ", GetViewport().GetVisibleRect().Size);
    }

ម្យ៉ាងវិញទៀត យើងក៏អាចសួរ viewport ដោយផ្ទាល់ដើម្បីទទួលបានទីតាំងម៉ៅស៍ផងដែរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    get_viewport().get_mouse_position()

 .. code-tab:: csharp

    GetViewport().GetMousePosition();

.. note::

    នៅពេលដែលម៉ូដម៉ៅស៍ត្រូវបានកំណត់ជា ``Input.MOUSE_MODE_CAPTURED`` តម្លៃ ``event.position``
    ពី ``InputEventMouseMotion`` គឺជាចំណុចកណ្តាលនៃអេក្រង់។
    សូមប្រើ ``event.relative`` ជំនួសឱ្យ ``event.position`` និង ``event.velocity``
    ដើម្បីដំណើរការចលនាម៉ៅស៍ និងការផ្លាស់ប្តូរទីតាំង។

    នៅពេលបង្កើតមុខងារដូចជាការមើលជុំវិញដោយម៉ៅស៍ (mouselook) វាត្រូវបានណែនាំឱ្យប្រើ
    ``event.screen_relative`` និង ``event.screen_velocity`` ជំនួសឱ្យ ``event.relative``
    និង ``event.velocity`` ដើម្បីឱ្យចលនាម៉ៅស៍ដំណើរការដូចគ្នានៅគ្រប់
    :ref:`កម្រិតបង្ហាញច្រើនប្រភេទ <doc_multiple_resolutions>`។
