.. _doc_custom_mouse_cursor:

ការកំណត់ទស្សន៍ទ្រនិចម៉ៅស៍ផ្ទាល់ខ្លួន (Customizing the mouse cursor)
======================================================================

អ្នកប្រហែលជាចង់ផ្លាស់ប្តូររូបរាងទស្សន៍ទ្រនិចម៉ៅស៍នៅក្នុងហ្គេមរបស់អ្នក ដើម្បីឱ្យស៊ីគ្នានឹងការរចនាជារួម។ មានវិធីពីរយ៉ាងដើម្បីកំណត់ទស្សន៍ទ្រនិចម៉ៅស៍ផ្ទាល់ខ្លួន៖

1. ប្រើប្រាស់ការកំណត់គម្រោង (Project Settings)។ វិធីនេះងាយស្រួលជាង ប៉ុន្តែមានកម្រិតច្រើនជាង។
2. ប្រើប្រាស់ស្គ្រីប (Script)។ វិធីនេះអាចកែសម្រួលបានច្រើនជាង ប៉ុន្តែទាមទារការសរសេរស្គ្រីប។

.. note::

    អ្នកអាចបង្ហាញទស្សន៍ទ្រនិចម៉ៅស៍បែប "software" ដោយលាក់ទស្សន៍ទ្រនិចម៉ៅស៍ និងផ្លាស់ទី Sprite2D ទៅកាន់ទីតាំងទស្សន៍ទ្រនិចនៅក្នុងវិធីសាស្ត្រ ``_process()`` ប៉ុន្តែវិធីនេះនឹងបន្ថែមភាពយឺតយ៉ាវ (latency) យ៉ាងហោចណាស់មួយហ្វ្រេម បើធៀបនឹងទស្សន៍ទ្រនិចម៉ៅស៍បែប "hardware"។ ដូច្នេះ វាត្រូវបានណែនាំឱ្យប្រើវិធីសាស្ត្រដែលបានពិពណ៌នានៅទីនេះនៅពេលណាដែលអាចធ្វើទៅបាន។

    ប្រសិនបើអ្នកត្រូវតែប្រើវិធីសាស្ត្របែប "software" សូមពិចារណាបន្ថែមជំហានប៉ាន់ស្មាន (extrapolation) ដើម្បីបង្ហាញការបញ្ចូលម៉ៅស៍ពិតប្រាកដឱ្យកាន់តែប្រសើរ។

ការប្រើប្រាស់ការកំណត់គម្រោង (Project Settings)
----------------------------------------------

បើក **Project Settings** ហើយចូលទៅកាន់ **Display > Mouse Cursor**។ អ្នកនឹងឃើញការកំណត់
:ref:`Custom Image <class_ProjectSettings_property_display/mouse_cursor/custom_image>`,
:ref:`Custom Image Hotspot <class_ProjectSettings_property_display/mouse_cursor/custom_image_hotspot>`,
និង :ref:`Tooltip Position Offset <class_ProjectSettings_property_display/mouse_cursor/tooltip_position_offset>`។

.. image:: img/cursor_project_settings.webp

**Custom Image** គឺជារូបភាពដែលអ្នកចង់កំណត់ជាទស្សន៍ទ្រនិចម៉ៅស៍។
**Custom Hotspot** គឺជាចំណុចនៅក្នុងរូបភាពដែលអ្នកចង់ប្រើជាចំណុចចាប់សញ្ញារបស់ទស្សន៍ទ្រនិច។

.. warning::

    រូបភាពផ្ទាល់ខ្លួន **ត្រូវតែ** មានទំហំយ៉ាងច្រើនបំផុត 256×256 ភីកសែល។ ដើម្បីជៀសវាងបញ្ហាក្នុងការបង្ហាញ (rendering) ទំហំ 128×128 ឬតូចជាងនេះត្រូវបានណែនាំ។

    នៅលើប្រព័ន្ធគេហទំព័រ (web) ទំហំរូបភាពទស្សន៍ទ្រនិចអតិបរមាដែលអនុញ្ញាតគឺ 128×128។

ការប្រើប្រាស់ស្គ្រីប (Script)
------------------------------

បង្កើត Node មួយ ហើយភ្ជាប់ស្គ្រីបខាងក្រោមនេះ។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node


    # Load the custom images for the mouse cursor.
    var arrow = load("res://arrow.png")
    var beam = load("res://beam.png")


    func _ready():
        # Changes only the arrow shape of the cursor.
        # This is similar to changing it in the project settings.
        Input.set_custom_mouse_cursor(arrow)

        # Changes a specific shape of the cursor (here, the I-beam shape).
        Input.set_custom_mouse_cursor(beam, Input.CURSOR_IBEAM)

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode : Node
    {
        public override void _Ready()
        {
            // Load the custom images for the mouse cursor.
            var arrow = ResourceLoader.Load("res://arrow.png");
            var beam = ResourceLoader.Load("res://beam.png");

            // Changes only the arrow shape of the cursor.
            // This is similar to changing it in the project settings.
            Input.SetCustomMouseCursor(arrow);

            // Changes a specific shape of the cursor (here, the I-beam shape).
            Input.SetCustomMouseCursor(beam, Input.CursorShape.Ibeam);
        }
    }

.. seealso::

    សូមពិនិត្យមើលឯកសាររបស់ :ref:`Input.set_custom_mouse_cursor() <class_Input_method_set_custom_mouse_cursor>`
    សម្រាប់ព័ត៌មានបន្ថែមអំពីការប្រើប្រាស់ និងចំណុចគួរប្រយ័ត្នតាមប្រព័ន្ធប្រតិបត្តិការនីមួយៗ។

បញ្ជីទស្សន៍ទ្រនិច (Cursor list)
-------------------------------

មានទស្សន៍ទ្រនិចម៉ៅស៍ជាច្រើនដែលអ្នកអាចកំណត់បាន ដែលត្រូវបានកត់ត្រានៅក្នុង enum :ref:`Input.CursorShape <enum_Input_CursorShape>`។ ទស្សន៍ទ្រនិចណាខ្លះដែលអ្នកចង់ប្រើ គឺអាស្រ័យលើករណីប្រើប្រាស់របស់អ្នក។
