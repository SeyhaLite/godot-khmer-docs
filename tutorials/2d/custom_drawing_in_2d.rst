.. _doc_custom_drawing_in_2d:

ការគូរផ្ទាល់ខ្លួននៅក្នុង 2D
===========================

សេចក្តីផ្តើម
------------

Godot មានណូតសម្រាប់គូរ sprites, polygons, particles, អត្ថបទ និងតម្រូវការអភិវឌ្ឍន៍ហ្គេមទូទៅជាច្រើនទៀត។ ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកត្រូវការអ្វីមួយជាក់លាក់ដែលមិនត្រូវបានគ្របដណ្តប់ដោយណូតស្តង់ដារ អ្នកអាចធ្វើឱ្យណូត 2D ណាមួយ (ឧទាហរណ៍ ណូតដែលមានមូលដ្ឋានលើ :ref:`Control <class_Control>` ឬ :ref:`Node2D <class_Node2D>`) គូរនៅលើអេក្រង់ដោយប្រើពាក្យបញ្ជាផ្ទាល់ខ្លួន។

ការគូរផ្ទាល់ខ្លួននៅក្នុងណូត 2D គឺ *ពិតជា* មានប្រយោជន៍ណាស់។ នេះគឺជាករណីប្រើប្រាស់មួយចំនួន៖

-  ការគូររូបរាង ឬតក្កវិជ្ជាដែលណូតដែលមានស្រាប់មិនអាចធ្វើបាន ដូចជារូបភាពដែលមានដាន (trails) ឬ polygon មានចលនាពិសេស។
-  ការគូរវត្ថុសាមញ្ញៗមួយចំនួនធំ ដូចជាក្រឡាចត្រង្គ ឬក្តារសម្រាប់ហ្គេម 2D។ ការគូរផ្ទាល់ខ្លួនជៀសវាងបន្ទុកនៃការប្រើប្រាស់ណូតមួយចំនួនធំ ដែលអាចកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ និងបង្កើនដំណើរការ។
-  ការបង្កើត UI control ផ្ទាល់ខ្លួន។ មាន controls ជាច្រើនដែលអាចប្រើបាន ប៉ុន្តែនៅពេលអ្នកមានតម្រូវការមិនធម្មតា អ្នកទំនងជាត្រូវការ control ផ្ទាល់ខ្លួន។

.. seealso::

    អ្នកអាចស្វែងរកឧទាហរណ៍នៃវិធីសាស្ត្រទាំងនេះនៅក្នុងសកម្មភាពជាក់ស្តែងនៅក្នុង
    `គម្រោងគំរូ Custom Drawing in 2D <https://github.com/godotengine/godot-demo-projects/tree/master/2d/custom_drawing>`__។

ការគូរ (Drawing)
----------------

បន្ថែមស្គ្រីបទៅណូតណាមួយដែលកើតចេញពី :ref:`CanvasItem <class_CanvasItem>`
ដូចជា :ref:`Control <class_Control>` ឬ :ref:`Node2D <class_Node2D>`។ បន្ទាប់មកសរសេរជាន់លើមុខងារ
:ref:`_draw()<class_CanvasItem_private_method__draw>`។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    func _draw():
        pass  # Your draw commands here.

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        public override void _Draw()
        {
            // Your draw commands here.
        }
    }

ពាក្យបញ្ជាគូរត្រូវបានពិពណ៌នានៅក្នុងឯកសារយោងថ្នាក់ :ref:`CanvasItem <class_CanvasItem>`។ មានពាក្យបញ្ជាទាំងនោះជាច្រើន ហើយយើងនឹងឃើញពួកវាខ្លះនៅក្នុងឧទាហរណ៍ខាងក្រោម។

ការធ្វើបច្ចុប្បន្នភាព (Updating)
--------------------------------

មុខងារ :ref:`_draw <class_CanvasItem_private_method__draw>` ត្រូវបានហៅតែម្តងគត់ ហើយបន្ទាប់មកពាក្យបញ្ជាគូរត្រូវបានរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ (cached) និងចងចាំ ដូច្នេះការហៅបន្ថែមទៀតគឺមិនចាំបាច់ទេ។

ប្រសិនបើការគូរឡើងវិញត្រូវបានទាមទារដោយសារអថេរ ឬអ្វីផ្សេងទៀតបានផ្លាស់ប្តូរ សូមហៅ :ref:`CanvasItem.queue_redraw <class_CanvasItem_method_queue_redraw>`
នៅក្នុងណូតដូចគ្នានោះ នោះការហៅ ``_draw()`` ថ្មីមួយនឹងកើតឡើង។

នេះគឺជាឧទាហរណ៍ស្មុគស្មាញជាងមុនបន្តិច ដែលយើងមានអថេរ texture ដែលអាចត្រូវបានកែប្រែគ្រប់ពេលវេលា ហើយដោយប្រើ
:ref:`setter<doc_gdscript_basics_setters_getters>` វាបង្ខំឱ្យគូរ texture ឡើងវិញនៅពេលកែប្រែ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    @export var texture : Texture2D:
        set(value):
            texture = value
            queue_redraw()

    func _draw():
        draw_texture(texture, Vector2())

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private Texture2D _texture;

        [Export]
        public Texture2D Texture
        {
            get
            {
                return _texture;
            }

            set
            {
                _texture = value;
                QueueRedraw();
            }
        }

        public override void _Draw()
        {
            DrawTexture(_texture, new Vector2());
        }
    }

ដើម្បីមើលវានៅក្នុងសកម្មភាព អ្នកអាចកំណត់ texture ឱ្យជារូបតំណាង Godot នៅលើកម្មវិធីកែសម្រួលដោយអូស និងទម្លាក់ ``icon.svg`` លំនាំដើមពីផ្ទាំង ``FileSystem`` ទៅកាន់លក្ខណៈសម្បត្តិ Texture នៅលើផ្ទាំង ``Inspector``។
នៅពេលផ្លាស់ប្តូរតម្លៃលក្ខណៈសម្បត្តិ ``Texture`` ខណៈពេលស្គ្រីបមុនកំពុងដំណើរការ texture ក៏នឹងផ្លាស់ប្តូរដោយស្វ័យប្រវត្តិផងដែរ។

ក្នុងករណីខ្លះ យើងប្រហែលជាត្រូវគូរឡើងវិញរៀងរាល់ស៊ុម។ សម្រាប់រឿងនេះ សូមហៅ :ref:`queue_redraw <class_CanvasItem_method_queue_redraw>`
ពីវិធីសាស្ត្រ :ref:`_process <class_Node_private_method__process>` ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    func _draw():
        pass  # Your draw commands here.

    func _process(_delta):
        queue_redraw()

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        public override void _Draw()
        {
            // Your draw commands here.
        }

        public override void _Process(double delta)
        {
            QueueRedraw();
        }
    }

កូអរដោនេ និងការតម្រឹមទទឹងបន្ទាត់
---------------------------------

Drawing API ប្រើប្រព័ន្ធកូអរដោនេរបស់ CanvasItem មិនមែនជាកូអរដោនេភីកសែលចាំបាច់ទេ។ នេះមានន័យថា ``_draw()`` ប្រើលំហកូអរដោនេដែលបានបង្កើតបន្ទាប់ពីអនុវត្តការបំប្លែងរបស់ CanvasItem។ បន្ថែមពីនេះ អ្នកអាចអនុវត្តការបំប្លែងផ្ទាល់ខ្លួននៅពីលើវាដោយប្រើ
:ref:`draw_set_transform<class_CanvasItem_method_draw_set_transform>` ឬ
:ref:`draw_set_transform_matrix<class_CanvasItem_method_draw_set_transform_matrix>`។

នៅពេលប្រើ :ref:`draw_line <class_CanvasItem_method_draw_line>` អ្នកគួរតែពិចារណាទទឹងនៃបន្ទាត់។ នៅពេលប្រើទទឹងដែលជាទំហំសេស ទីតាំងនៃចំណុចចាប់ផ្តើម និងចំណុចបញ្ចប់គួរតែត្រូវបានរំកិលដោយ ``0.5`` ដើម្បីរក្សាបន្ទាត់ឱ្យនៅចំកណ្តាល ដូចដែលបានបង្ហាញខាងក្រោម។

.. image:: img/draw_line.png

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        draw_line(Vector2(1.5, 1.0), Vector2(1.5, 4.0), Color.GREEN, 1.0)
        draw_line(Vector2(4.0, 1.0), Vector2(4.0, 4.0), Color.GREEN, 2.0)
        draw_line(Vector2(7.5, 1.0), Vector2(7.5, 4.0), Color.GREEN, 3.0)

 .. code-tab:: csharp

    public override void _Draw()
    {
        DrawLine(new Vector2(1.5f, 1.0f), new Vector2(1.5f, 4.0f), Colors.Green, 1.0f);
        DrawLine(new Vector2(4.0f, 1.0f), new Vector2(4.0f, 4.0f), Colors.Green, 2.0f);
        DrawLine(new Vector2(7.5f, 1.0f), new Vector2(7.5f, 4.0f), Colors.Green, 3.0f);
    }

ដូចគ្នានេះដែរចំពោះវិធីសាស្ត្រ :ref:`draw_rect <class_CanvasItem_method_draw_rect>`
ជាមួយ ``filled = false``។

.. image:: img/draw_rect.png

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        draw_rect(Rect2(1.0, 1.0, 3.0, 3.0), Color.GREEN)
        draw_rect(Rect2(5.5, 1.5, 2.0, 2.0), Color.GREEN, false, 1.0)
        draw_rect(Rect2(9.0, 1.0, 5.0, 5.0), Color.GREEN)
        draw_rect(Rect2(16.0, 2.0, 3.0, 3.0), Color.GREEN, false, 2.0)

 .. code-tab:: csharp

    public override void _Draw()
    {
        DrawRect(new Rect2(1.0f, 1.0f, 3.0f, 3.0f), Colors.Green);
        DrawRect(new Rect2(5.5f, 1.5f, 2.0f, 2.0f), Colors.Green, false, 1.0f);
        DrawRect(new Rect2(9.0f, 1.0f, 5.0f, 5.0f), Colors.Green);
        DrawRect(new Rect2(16.0f, 2.0f, 3.0f, 3.0f), Colors.Green, false, 2.0f);
    }

ការគូរដោយបន្ទន់គែម (Antialiased drawing)
------------------------------------------

Godot ផ្តល់ប៉ារ៉ាម៉ែត្រវិធីសាស្ត្រនៅក្នុង :ref:`draw_line<class_CanvasItem_method_draw_line>`
ដើម្បីបើក antialiasing ប៉ុន្តែមិនមែនគ្រប់វិធីសាស្ត្រគូរផ្ទាល់ខ្លួនទាំងអស់ផ្តល់ប៉ារ៉ាម៉ែត្រ ``antialiased`` នេះទេ។

សម្រាប់វិធីសាស្ត្រគូរផ្ទាល់ខ្លួនដែលមិនផ្តល់ប៉ារ៉ាម៉ែត្រ ``antialiased`` អ្នកអាចបើក 2D MSAA ជំនួសវិញ ដែលប៉ះពាល់ដល់ការបង្ហាញរូបភាពនៅក្នុង viewport ទាំងមូល។ នេះផ្តល់នូវការបន្ទន់គែមគុណភាពខ្ពស់ ប៉ុន្តែមានតម្លៃដំណើរការខ្ពស់ជាង និងមានតែលើធាតុជាក់លាក់ប៉ុណ្ណោះ។ សូមមើល :ref:`doc_2d_antialiasing` សម្រាប់ព័ត៌មានបន្ថែម។

នេះគឺជាការប្រៀបធៀបនៃបន្ទាត់ដែលមានទទឹងអប្បបរមា (``width=-1``) ដែលគូរជាមួយ
``antialiased=false``, ``antialiased=true`` និង ``antialiased=false`` ដោយបើក 2D MSAA 2x, 4x និង 8x។

.. image:: img/draw_antialiasing_options.webp

ឧបករណ៍ (Tools)
---------------

ការគូរណូតផ្ទាល់ខ្លួនរបស់អ្នកក៏អាចត្រូវបានចង់បានផងដែរខណៈពេលដំណើរការពួកវានៅក្នុងកម្មវិធីកែសម្រួល។ នេះអាចត្រូវបានប្រើជាការមើលជាមុន ឬការមើលឃើញនៃមុខងារ ឬឥរិយាបថមួយចំនួន។

ដើម្បីធ្វើដូច្នេះ អ្នកអាចប្រើ :ref:`tool annotation<doc_gdscript_tool_mode>`
នៅលើទាំង GDScript និង C#។ សូមមើល
:ref:`ឧទាហរណ៍ខាងក្រោម<doc_draw_show_drawing_while_editing_example>` និង
:ref:`doc_running_code_in_the_editor` សម្រាប់ព័ត៌មានបន្ថែម។

.. _doc_draw_custom_example_1:

ឧទាហរណ៍ទី 1៖ ការគូររូបរាងផ្ទាល់ខ្លួន
------------------------------------

ឥឡូវនេះ យើងនឹងប្រើមុខងារគូរផ្ទាល់ខ្លួនរបស់ Godot Engine ដើម្បីគូរអ្វីមួយដែល Godot មិនផ្តល់មុខងារឱ្យ។ យើងនឹងបង្កើតឡូហ្គោ Godot ឡើងវិញ ប៉ុន្តែដោយប្រើកូដ—ដោយប្រើតែមុខងារគូរប៉ុណ្ណោះ។

អ្នកនឹងត្រូវសរសេរកូដមុខងារមួយដើម្បីអនុវត្តរឿងនេះ ហើយគូរវាដោយខ្លួនឯង។

.. note::

    សេចក្តីណែនាំខាងក្រោមប្រើសំណុំនៃកូអរដោនេថេរដែលអាចតូចពេកសម្រាប់អេក្រង់កម្រិតភាពច្បាស់ខ្ពស់ (ធំជាង 1080p)។ ប្រសិនបើនោះជាករណីរបស់អ្នក ហើយគំនូរតូចពេក សូមពិចារណាបង្កើនមាត្រដ្ឋានបង្អួចរបស់អ្នកនៅក្នុងការកំណត់គម្រោង
    :ref:`Display > Window > Stretch > Scale<class_ProjectSettings_property_display/window/stretch/scale>`
    ដើម្បីកែតម្រូវគម្រោងទៅកម្រិតភាពច្បាស់ខ្ពស់ជាងមុន (មាត្រដ្ឋាន 2 ឬ 4 មានទំនោរដំណើរការល្អ)។

ការគូររូបរាងពហុកោណផ្ទាល់ខ្លួន
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ខណៈពេលដែលមានណូតជាក់លាក់ដើម្បីគូរពហុកោណផ្ទាល់ខ្លួន (
:ref:`Polygon2D <class_Polygon2D>`) ក្នុងករណីនេះយើងនឹងប្រើមុខងារគូរកម្រិតទាបទាំងស្រុងដើម្បីផ្សំវានៅលើណូតតែមួយ និងអាចបង្កើតរូបរាងស្មុគស្មាញជាងនេះនៅពេលក្រោយ។

ដំបូង យើងនឹងកំណត់សំណុំនៃចំណុច -ឬកូអរដោនេ X និង Y- ដែលនឹងបង្កើតជាមូលដ្ឋាននៃរូបរាងរបស់យើង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    var coords_head : Array = [
        [ 22.952, 83.271 ],  [ 28.385, 98.623 ],
        [ 53.168, 107.647 ], [ 72.998, 107.647 ],
        [ 99.546, 98.623 ],  [ 105.048, 83.271 ],
        [ 105.029, 55.237 ], [ 110.740, 47.082 ],
        [ 102.364, 36.104 ], [ 94.050, 40.940 ],
        [ 85.189, 34.445 ],  [ 85.963, 24.194 ],
        [ 73.507, 19.930 ],  [ 68.883, 28.936 ],
        [ 59.118, 28.936 ],  [ 54.494, 19.930 ],
        [ 42.039, 24.194 ],  [ 42.814, 34.445 ],
        [ 33.951, 40.940 ],  [ 25.637, 36.104 ],
        [ 17.262, 47.082 ],  [ 22.973, 55.237 ]
    ]

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode2D : Node2D
    {
        private float[,] _coordsHead =
        {
            { 22.952f, 83.271f },  { 28.385f, 98.623f },
            { 53.168f, 107.647f }, { 72.998f, 107.647f },
            { 99.546f, 98.623f },  { 105.048f, 83.271f },
            { 105.029f, 55.237f }, { 110.740f, 47.082f },
            { 102.364f, 36.104f }, { 94.050f, 40.940f },
            { 85.189f, 34.445f },  { 85.963f, 24.194f },
            { 73.507f, 19.930f },  { 68.883f, 28.936f },
            { 59.118f, 28.936f },  { 54.494f, 19.930f },
            { 42.039f, 24.194f },  { 42.814f, 34.445f },
            { 33.951f, 40.940f },  { 25.637f, 36.104f },
            { 17.262f, 47.082f },  { 22.973f, 55.237f }
        };
    }

ទម្រង់នេះ ខណៈពេលដែលមានលក្ខណៈបង្រួម មិនមែនជាទម្រង់ដែល Godot យល់ដើម្បីគូរពហុកោណនោះទេ។ នៅក្នុងសេណារីយ៉ូផ្សេង យើងអាចត្រូវផ្ទុកកូអរដោនេទាំងនេះពីឯកសារ ឬគណនាទីតាំងខណៈពេលកម្មវិធីកំពុងដំណើរការ ដូច្នេះការបំប្លែងខ្លះអាចត្រូវការ។

ដើម្បីបំប្លែងកូអរដោនេទាំងនេះទៅជាទម្រង់ត្រឹមត្រូវ យើងនឹងបង្កើតវិធីសាស្ត្រថ្មី ``float_array_to_Vector2Array()``។ បន្ទាប់មកយើងនឹងសរសេរជាន់លើមុខងារ ``_ready()`` ដែល Godot នឹងហៅតែម្តងគត់ -នៅពេលចាប់ផ្តើមដំណើរការ- ដើម្បីផ្ទុកកូអរដោនេទាំងនោះទៅក្នុងអថេរមួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var head : PackedVector2Array

    func float_array_to_Vector2Array(coords : Array) -> PackedVector2Array:
        # Convert the array of floats into a PackedVector2Array.
        var array : PackedVector2Array = []
        for coord in coords:
            array.append(Vector2(coord[0], coord[1]))
        return array

    func _ready():
        head = float_array_to_Vector2Array(coords_head);

 .. code-tab:: csharp

    private Vector2[] _head;

    private Vector2[] FloatArrayToVector2Array(float[,] coords)
    {
        // Convert the array of floats into an array of Vector2.
        int size = coords.GetUpperBound(0);
        Vector2[] array = new Vector2[size + 1];
        for (int i = 0; i <= size; i++)
        {
            array[i] = new Vector2(coords[i, 0], coords[i, 1]);
        }
        return array;
    }

    public override void _Ready()
    {
        _head = FloatArrayToVector2Array(_coordsHead);
    }

ដើម្បីគូររូបរាងដំបូងរបស់យើងជាចុងក្រោយ យើងនឹងប្រើវិធីសាស្ត្រ
:ref:`draw_polygon <class_CanvasItem_method_draw_polygon>`
ហើយបញ្ជូនចំណុច (ជា array នៃកូអរដោនេ Vector2) និងពណ៌របស់វា ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        # We are going to paint with this color.
        var godot_blue : Color = Color("478cbf")
        # We pass the PackedVector2Array to draw the shape.
        draw_polygon(head, [ godot_blue ])

 .. code-tab:: csharp

    public override void _Draw()
    {
        // We are going to paint with this color.
        Color godotBlue = new Color("478cbf");
        // We pass the array of Vector2 to draw the shape.
        DrawPolygon(_head, [godotBlue]);
    }

នៅពេលដំណើរការវា អ្នកគួរតែឃើញអ្វីមួយដូចនេះ៖

.. image:: img/draw_godot_logo_polygon.webp

សូមកត់សម្គាល់ថាផ្នែកខាងក្រោមនៃឡូហ្គោមើលទៅជាកំណាត់ៗ - នេះគឺដោយសារតែចំនួនចំណុចតិចតួចត្រូវបានប្រើដើម្បីកំណត់ផ្នែកនោះ។ ដើម្បីធ្វើត្រាប់តាមខ្សែកោងរលូន យើងអាចបន្ថែមចំណុចបន្ថែមទៀតទៅក្នុង array របស់យើង ឬប្រហែលជាប្រើមុខងារគណិតវិទ្យាដើម្បី interpolate ខ្សែកោង និងបង្កើតរូបរាងរលូនពីកូដ (សូមមើល
:ref:`ឧទាហរណ៍ទី 2<doc_draw_custom_example_2>`)។

ពហុកោណនឹងតែងតែ **ភ្ជាប់ចំណុចដែលបានកំណត់ចុងក្រោយរបស់វាទៅនឹងចំណុចដំបូងរបស់វា** ដើម្បីឱ្យមានរូបរាងបិទជិត។

ការគូរបន្ទាត់តភ្ជាប់គ្នា
~~~~~~~~~~~~~~~~~~~~~~~~

ការគូរលំដាប់នៃបន្ទាត់តភ្ជាប់គ្នាដែលមិនបិទដើម្បីបង្កើតជាពហុកោណ គឺស្រដៀងគ្នាខ្លាំងទៅនឹងវិធីសាស្ត្រមុន។ យើងនឹងប្រើសំណុំនៃបន្ទាត់តភ្ជាប់គ្នាដើម្បីគូរមាត់របស់ឡូហ្គោ Godot។

ដំបូង យើងនឹងកំណត់បញ្ជីកូអរដោនេដែលបង្កើតជារូបរាងមាត់ ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var coords_mouth = [
        [ 22.817, 81.100 ], [ 38.522, 82.740 ],
        [ 39.001, 90.887 ], [ 54.465, 92.204 ],
        [ 55.641, 84.260 ], [ 72.418, 84.177 ],
        [ 73.629, 92.158 ], [ 88.895, 90.923 ],
        [ 89.556, 82.673 ], [ 105.005, 81.100 ]
    ]

 .. code-tab:: csharp

    private float[,] _coordsMouth =
    {
        { 22.817f, 81.100f }, { 38.522f, 82.740f },
        { 39.001f, 90.887f }, { 54.465f, 92.204f },
        { 55.641f, 84.260f }, { 72.418f, 84.177f },
        { 73.629f, 92.158f }, { 88.895f, 90.923f },
        { 89.556f, 82.673f }, { 105.005f, 81.100f }
    };

យើងនឹងផ្ទុកកូអរដោនេទាំងនេះទៅក្នុងអថេរមួយ ហើយកំណត់អថេរបន្ថែមមួយទៀតជាមួយនឹងកម្រាស់បន្ទាត់ដែលអាចកំណត់រចនាសម្ព័ន្ធបាន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var mouth : PackedVector2Array
    var _mouth_width : float = 4.4

    func _ready():
        head = float_array_to_Vector2Array(coords_head);
        mouth = float_array_to_Vector2Array(coords_mouth);

 .. code-tab:: csharp

    private Vector2[] _mouth;
    private float _mouthWidth = 4.4f;

    public override void _Ready()
    {
        _head = FloatArrayToVector2Array(_coordsHead);
        _mouth = FloatArrayToVector2Array(_coordsMouth);
    }

ហើយជាចុងក្រោយ យើងនឹងប្រើវិធីសាស្ត្រ
:ref:`draw_polyline <class_CanvasItem_method_draw_polyline>` ដើម្បីគូរបន្ទាត់ពិតប្រាកដ ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        # We will use white to draw the line.
        var white : Color = Color.WHITE
        var godot_blue : Color = Color("478cbf")

        draw_polygon(head, [ godot_blue ])

        # We draw the while line on top of the previous shape.
        draw_polyline(mouth, white, _mouth_width)


 .. code-tab:: csharp

    public override void _Draw()
    {
        // We will use white to draw the line.
        Color white = Colors.White;
        Color godotBlue = new Color("478cbf");

        DrawPolygon(_head, [godotBlue]);

        // We draw the while line on top of the previous shape.
        DrawPolyline(_mouth, white, _mouthWidth);
    }

អ្នកគួរតែទទួលបានលទ្ធផលដូចខាងក្រោម៖

.. image:: img/draw_godot_logo_polyline.webp

មិនដូច ``draw_polygon()`` ទេ polylines អាចមានពណ៌តែមួយគត់សម្រាប់ចំណុចទាំងអស់របស់វា (អាគុយម៉ង់ទីពីរ)។ វិធីសាស្ត្រនេះមានអាគុយម៉ង់ 2 បន្ថែមទៀត៖ ទទឹងនៃបន្ទាត់ (ដែលតូចបំផុតតាមលំនាំដើម) និងការបើក ឬបិទ antialiasing (វាត្រូវបានបិទតាមលំនាំដើម)។

លំដាប់នៃការហៅ ``_draw`` គឺសំខាន់- ដូចគ្នានឹងទីតាំង Node នៅលើឋានានុក្រមមែកធាងដែរ រូបរាងផ្សេងៗគ្នានឹងត្រូវបានគូរពីលើចុះក្រោម ដែលនាំឱ្យរូបរាងចុងក្រោយបាំងរូបរាងមុនៗប្រសិនបើពួកវាត្រួតលើគ្នា។ ក្នុងករណីនេះ យើងចង់ឱ្យមាត់គូរពីលើក្បាល ដូច្នេះយើងដាក់វានៅពេលក្រោយ។

សូមសម្គាល់ពីរបៀបដែលយើងអាចកំណត់ពណ៌តាមវិធីផ្សេងៗគ្នា ទាំងជាមួយកូដ hexadecimal ឬឈ្មោះពណ៌ដែលបានកំណត់ទុកជាមុន។ សូមពិនិត្យមើលថ្នាក់ :ref:`Color <class_Color>` សម្រាប់ថេរ និងវិធីផ្សេងទៀតដើម្បីកំណត់ Colors។

ការគូររង្វង់
~~~~~~~~~~~~

ដើម្បីបង្កើតភ្នែក យើងនឹងបន្ថែមការហៅ 4 បន្ថែមទៀតដើម្បីគូររូបរាងភ្នែក ក្នុងទំហំ ពណ៌ និងទីតាំងផ្សេងៗគ្នា។

ដើម្បីគូររង្វង់មួយ អ្នកកំណត់ទីតាំងរបស់វាដោយផ្អែកលើចំណុចកណ្តាលរបស់វាដោយប្រើវិធីសាស្ត្រ
:ref:`draw_circle <class_CanvasItem_method_draw_circle>`។ ប៉ារ៉ាម៉ែត្រទីមួយគឺជា :ref:`Vector2<class_Vector2>` ដែលមានកូអរដោនេនៃចំណុចកណ្តាលរបស់វា ប៉ារ៉ាម៉ែត្រទីពីរគឺកាំរបស់វា និងទីបីគឺពណ៌របស់វា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        var white : Color = Color.WHITE
        var godot_blue : Color = Color("478cbf")
        var gray : Color = Color("414042")

        draw_polygon(head, [ godot_blue ])
        draw_polyline(mouth, white, _mouth_width)

        # Four circles for the 2 eyes: 2 white, 2 gray.
        draw_circle(Vector2(42.479, 65.4825), 9.3905, white)
        draw_circle(Vector2(85.524, 65.4825), 9.3905, white)
        draw_circle(Vector2(43.423, 65.92), 6.246, gray)
        draw_circle(Vector2(84.626, 66.008), 6.246, gray)

 .. code-tab:: csharp


    public override void _Draw()
    {
        Color white = Colors.White;
        Color godotBlue = new Color("478cbf");
        Color gray = new Color("414042");

        DrawPolygon(_head, [godotBlue]);
        DrawPolyline(_mouth, white, _mouthWidth);

        // Four circles for the 2 eyes: 2 white, 2 gray.
        DrawCircle(new Vector2(42.479f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(85.524f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(43.423f, 65.92f), 6.246f, gray);
        DrawCircle(new Vector2(84.626f, 66.008f), 6.246f, gray);
    }

នៅពេលប្រតិបត្តិវា អ្នកគួរតែមានអ្វីមួយដូចនេះ៖

.. image:: img/draw_godot_logo_circle.webp


សម្រាប់ធ្នូដែលមិនពេញ និងមិនបានបំពេញ (ផ្នែកនៃរូបរាងរង្វង់រវាងមុំជាក់លាក់ណាមួយ) អ្នកអាចប្រើវិធីសាស្ត្រ
:ref:`draw_arc <class_CanvasItem_method_draw_arc>`។

ការគូរបន្ទាត់
~~~~~~~~~~~~~

ដើម្បីគូររូបរាងចុងក្រោយ (ច្រមុះ) យើងនឹងប្រើបន្ទាត់មួយដើម្បីប៉ាន់ស្មានវា។

:ref:`draw_line <class_CanvasItem_method_draw_line>` អាចត្រូវបានប្រើដើម្បីគូរកំណាត់បន្ទាត់តែមួយដោយផ្តល់កូអរដោនេចាប់ផ្តើម និងបញ្ចប់របស់វាជាអាគុយម៉ង់ ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        var white : Color = Color.WHITE
        var godot_blue : Color = Color("478cbf")
        var gray : Color = Color("414042")

        draw_polygon(head, [ godot_blue ])
        draw_polyline(mouth, white, _mouth_width)
        draw_circle(Vector2(42.479, 65.4825), 9.3905, white)
        draw_circle(Vector2(85.524, 65.4825), 9.3905, white)
        draw_circle(Vector2(43.423, 65.92), 6.246, gray)
        draw_circle(Vector2(84.626, 66.008), 6.246, gray)

        # Draw a short but thick white vertical line for the nose.
        draw_line(Vector2(64.273, 60.564), Vector2(64.273, 74.349), white, 5.8)

 .. code-tab:: csharp

    public override void _Draw()
    {
        Color white = Colors.White;
        Color godotBlue = new Color("478cbf");
        Color gray = new Color("414042");

        DrawPolygon(_head, [godotBlue]);
        DrawPolyline(_mouth, white, _mouthWidth);
        DrawCircle(new Vector2(42.479f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(85.524f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(43.423f, 65.92f), 6.246f, gray);
        DrawCircle(new Vector2(84.626f, 66.008f), 6.246f, gray);

        // Draw a short but thick white vertical line for the nose.
        DrawLine(new Vector2(64.273f, 60.564f), new Vector2(64.273f, 74.349f),
                 white, 5.8f);
    }

ឥឡូវនេះអ្នកគួរតែអាចឃើញរូបរាងខាងក្រោមនៅលើអេក្រង់៖

.. image:: img/draw_godot_logo_line.webp

សូមចំណាំថា ប្រសិនបើបន្ទាត់ជាច្រើនដែលមិនតភ្ជាប់គ្នានឹងត្រូវបានគូរក្នុងពេលតែមួយ អ្នកអាចទទួលបានដំណើរការបន្ថែមដោយគូរពួកវាទាំងអស់ក្នុងការហៅតែមួយ ដោយប្រើវិធីសាស្ត្រ :ref:`draw_multiline <class_CanvasItem_method_draw_multiline>`។

ការគូរអត្ថបទ
~~~~~~~~~~~~

ខណៈពេលដែលការប្រើប្រាស់ណូត :ref:`Label <class_Label>` គឺជាវិធីទូទៅបំផុតដើម្បីបន្ថែមអត្ថបទទៅក្នុងកម្មវិធីរបស់អ្នក មុខងារ ``_draw`` កម្រិតទាបរួមបញ្ចូលមុខងារដើម្បីបន្ថែមអត្ថបទទៅក្នុងការគូរ Node ផ្ទាល់ខ្លួនរបស់អ្នក។ យើងនឹងប្រើវាដើម្បីបន្ថែមឈ្មោះ "GODOT" នៅក្រោមក្បាលមនុស្សយន្ត។

យើងនឹងប្រើវិធីសាស្ត្រ :ref:`draw_string <class_CanvasItem_method_draw_string>` ដើម្បីធ្វើវា ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var default_font : Font = ThemeDB.fallback_font;

    func _draw():
        var white : Color = Color.WHITE
        var godot_blue : Color = Color("478cbf")
        var gray : Color = Color("414042")

        draw_polygon(head, [ godot_blue ])
        draw_polyline(mouth, white, _mouth_width)
        draw_circle(Vector2(42.479, 65.4825), 9.3905, white)
        draw_circle(Vector2(85.524, 65.4825), 9.3905, white)
        draw_circle(Vector2(43.423, 65.92), 6.246, gray)
        draw_circle(Vector2(84.626, 66.008), 6.246, gray)
        draw_line(Vector2(64.273, 60.564), Vector2(64.273, 74.349), white, 5.8)

        # Draw GODOT text below the logo with the default font, size 22.
        draw_string(default_font, Vector2(20, 130), "GODOT",
                    HORIZONTAL_ALIGNMENT_CENTER, 90, 22)

 .. code-tab:: csharp

    private Font _defaultFont = ThemeDB.FallbackFont;

    public override void _Draw()
    {
        Color white = Colors.White;
        Color godotBlue = new Color("478cbf");
        Color gray = new Color("414042");

        DrawPolygon(_head, [godotBlue]);
        DrawPolyline(_mouth, white, _mouthWidth);
        DrawCircle(new Vector2(42.479f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(85.524f, 65.4825f), 9.3905f, white);
        DrawCircle(new Vector2(43.423f, 65.92f), 6.246f, gray);
        DrawCircle(new Vector2(84.626f, 66.008f), 6.246f, gray);
        DrawLine(new Vector2(64.273f, 60.564f), new Vector2(64.273f, 74.349f),
                 white, 5.8f);

        // Draw GODOT text below the logo with the default font, size 22.
        DrawString(_defaultFont, new Vector2(20f, 130f), "GODOT",
                   HorizontalAlignment.Center, 90, 22);
    }

នៅទីនេះដំបូងយើងផ្ទុកទៅក្នុងអថេរ defaultFont នូវពុម្ពអក្សរ theme លំនាំដើមដែលបានកំណត់រចនាសម្ព័ន្ធ (ពុម្ពអក្សរផ្ទាល់ខ្លួនអាចត្រូវបានកំណត់ជំនួសវិញ) ហើយបន្ទាប់មកយើងបញ្ជូនប៉ារ៉ាម៉ែត្រខាងក្រោម៖ ពុម្ពអក្សរ ទីតាំង អត្ថបទ ការតម្រឹមផ្តេក ទទឹង និងទំហំពុម្ពអក្សរ។

អ្នកគួរតែឃើញដូចខាងក្រោមនៅលើអេក្រង់របស់អ្នក៖

.. image:: img/draw_godot_logo_text.webp

ប៉ារ៉ាម៉ែត្របន្ថែម ក៏ដូចជាវិធីសាស្ត្រផ្សេងទៀតដែលទាក់ទងនឹងអត្ថបទ និងតួអក្សរ អាចរកបាននៅលើឯកសារយោងថ្នាក់ :ref:`CanvasItem <class_CanvasItem>`។

.. _doc_draw_show_drawing_while_editing_example:

បង្ហាញគំនូរខណៈពេលកែសម្រួល
~~~~~~~~~~~~~~~~~~~~~~~~~

ខណៈពេលដែលកូដរហូតមកដល់ពេលនេះអាចគូរឡូហ្គោនៅលើបង្អួចដែលកំពុងដំណើរការ វានឹងមិនបង្ហាញនៅលើ ``2D view`` នៅលើកម្មវិធីកែសម្រួលទេ។ ក្នុងករណីខ្លះ អ្នកក៏ចង់បង្ហាញ Node2D ឬ control ផ្ទាល់ខ្លួនរបស់អ្នកនៅលើកម្មវិធីកែសម្រួលផងដែរ ដើម្បីកំណត់ទីតាំង និងពង្រីកបង្រួមវាឱ្យបានត្រឹមត្រូវ ដូចណូតផ្សេងទៀតភាគច្រើនធ្វើដែរ។

ដើម្បីបង្ហាញឡូហ្គោដោយផ្ទាល់នៅលើកម្មវិធីកែសម្រួល (ដោយមិនចាំបាច់ដំណើរការវា) អ្នកអាចប្រើចំណារពន្យល់ :ref:`@tool<doc_gdscript_tool_mode>` ដើម្បីស្នើសុំឱ្យការគូរផ្ទាល់ខ្លួននៃណូតលេចឡើងផងដែរខណៈពេលកំពុងកែសម្រួល ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends Node2D

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MyNode2D : Node2D

អ្នកនឹងត្រូវរក្សាទុកឈុតរបស់អ្នក បង្កើតគម្រោងរបស់អ្នកឡើងវិញ (សម្រាប់តែ C# ប៉ុណ្ណោះ) ហើយផ្ទុកឈុតបច្ចុប្បន្នឡើងវិញដោយដៃនៅជម្រើសម៉ឺនុយ ``Scene > Reload Saved Scene``
ដើម្បីធ្វើឱ្យណូតបច្ចុប្បន្នស្រស់ឡើងវិញនៅក្នុងទិដ្ឋភាព ``2D`` នៅពេលដំបូងដែលអ្នកបន្ថែម ឬលុបចំណារពន្យល់ ``@tool``។

ចលនា (Animation)
~~~~~~~~~~~~~~~~~

ប្រសិនបើយើងចង់ធ្វើឱ្យរូបរាងផ្ទាល់ខ្លួនផ្លាស់ប្តូរនៅពេលដំណើរការ (runtime) យើងអាចកែប្រែវិធីសាស្ត្រដែលបានហៅ ឬអាគុយម៉ង់របស់វានៅពេលប្រតិបត្តិ ឬអនុវត្តការបំប្លែង។

ឧទាហរណ៍ ប្រសិនបើយើងចង់ឱ្យរូបរាងផ្ទាល់ខ្លួនដែលយើងទើបតែរចនាបង្វិល យើងអាចបន្ថែមអថេរ និងកូដខាងក្រោមទៅក្នុងវិធីសាស្ត្រ ``_ready`` និង ``_process``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    @export var rotation_speed : float = 1  # In radians per second.

    func _ready():
        rotation = 0
        ...

    func _process(delta: float):
        rotation -= rotation_speed * delta

 .. code-tab:: csharp

    [Export]
    public float RotationSpeed { get; set; } = 1.0f;  // In radians per second.

    public override void _Ready()
    {
        Rotation = 0;
        ...
    }

    public override void _Process(double delta)
    {
        Rotation -= RotationSpeed * (float)delta;
    }

បញ្ហាជាមួយកូដខាងលើគឺថា ដោយសារយើងបានបង្កើតចំណុចប្រហាក់ប្រហែលនៅលើចតុកោណកែងដែលចាប់ផ្តើមពីជ្រុងខាងលើខាងឆ្វេង កូអរដោនេ ``(0, 0)`` ហើយលាតសន្ធឹងទៅខាងស្តាំ និងចុះក្រោម យើងឃើញថាការបង្វិលត្រូវបានធ្វើដោយប្រើជ្រុងខាងលើខាងឆ្វេងជាចំណុចស្នូល។ ការផ្លាស់ប្តូរការបំប្លែងទីតាំងនៅលើណូតនឹងមិនជួយយើងនៅទីនេះទេ ព្រោះការបំប្លែងការបង្វិលត្រូវបានអនុវត្តមុនគេ។

ខណៈពេលដែលយើងអាចសរសេរកូអរដោនេនៃចំណុចទាំងអស់ឡើងវិញឱ្យនៅចំកណ្តាល ``(0, 0)`` រួមទាំងកូអរដោនេអវិជ្ជមាន នោះនឹងជាការងារច្រើនណាស់។

វិធីមួយដែលអាចដោះស្រាយបញ្ហានេះបាន គឺត្រូវប្រើវិធីសាស្ត្រកម្រិតទាប
:ref:`draw_set_transform<class_CanvasItem_method_draw_set_transform>`
ដើម្បីដោះស្រាយបញ្ហានេះ ដោយបំប្លែងចំណុចទាំងអស់នៅក្នុងលំហផ្ទាល់ខ្លួនរបស់ CanvasItem ហើយបន្ទាប់មកផ្លាស់ទីវាត្រឡប់ទៅកន្លែងដើមរបស់វាវិញជាមួយនឹងការបំប្លែងណូតធម្មតា ទាំងនៅក្នុងកម្មវិធីកែសម្រួល ឬនៅក្នុងកូដ ដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript


    func _ready():
        rotation = 0
        position = Vector2(60, 60)
        ...

    func _draw():
        draw_set_transform(Vector2(-60, -60))
        ...

 .. code-tab:: csharp

    public override void _Ready()
    {
        Rotation = 0;
        Position = new Vector2(60, 60);
        ...
    }

    public override void _Draw()
    {
        DrawSetTransform(new Vector2(-60.0f, -60.0f));
        ...
    }

នេះគឺជាលទ្ធផល ដោយបង្វិលជុំវិញចំណុចស្នូលឥឡូវនេះនៅ ``(60, 60)``៖

.. image:: img/draw_godot_rotation.webp

ប្រសិនបើអ្វីដែលយើងចង់ធ្វើឱ្យមានចលនាគឺជាលក្ខណៈសម្បត្តិនៅខាងក្នុងការហៅ ``_draw()`` យើងត្រូវចងចាំហៅ ``queue_redraw()`` ដើម្បីបង្ខំឱ្យធ្វើឱ្យស្រស់ ព្រោះបើមិនដូច្នោះទេវានឹងមិនត្រូវបានធ្វើបច្ចុប្បន្នភាពនៅលើអេក្រង់ឡើយ។

ឧទាហរណ៍ នេះគឺជារបៀបដែលយើងអាចធ្វើឱ្យមនុស្សយន្តមើលទៅដូចជាកំពុងបើក និងបិទមាត់របស់វា ដោយផ្លាស់ប្តូរទទឹងនៃបន្ទាត់មាត់របស់វាតាមខ្សែកោងស៊ីនុសូអ៊ីដ (:ref:`sin<class_@globalscope_method_sin>`)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _mouth_width : float = 4.4
    var _max_width : float = 7
    var _time : float = 0

    func _process(delta : float):
        _time += delta
        _mouth_width = abs(sin(_time) * _max_width)
        queue_redraw()

    func _draw():
        ...
        draw_polyline(mouth, white, _mouth_width)
        ...

 .. code-tab:: csharp

    private float _mouthWidth = 4.4f;
    private float _maxWidth = 7f;
    private float _time = 0f;

    public override void _Process(double delta)
    {
        _time += (float)delta;
        _mouthWidth = Mathf.Abs(Mathf.Sin(_time) * _maxWidth);
        QueueRedraw();
    }

    public override void _Draw()
    {
        ...
        DrawPolyline(_mouth, white, _mouthWidth);
        ...
    }

វានឹងមើលទៅស្រដៀងនឹងនេះនៅពេលដំណើរការ៖

.. image:: img/draw_godot_mouth_animation.webp

សូមចំណាំថា ``_mouth_width`` គឺជាលក្ខណៈសម្បត្តិដែលកំណត់ដោយអ្នកប្រើប្រាស់ដូចលក្ខណៈសម្បត្តិផ្សេងទៀតដែរ ហើយវា ឬលក្ខណៈសម្បត្តិផ្សេងទៀតដែលប្រើជាអាគុយម៉ង់គូរ អាចត្រូវបានធ្វើឱ្យមានចលនាដោយប្រើវិធីសាស្ត្រស្តង់ដារ និងកម្រិតខ្ពស់ជាងមុនដូចជាណូត :ref:`Tween<class_Tween>` ឬ :ref:`AnimationPlayer<class_AnimationPlayer>`។ ភាពខុសគ្នាតែមួយគត់គឺថាការហៅ ``queue_redraw()`` គឺត្រូវការជាចាំបាច់ដើម្បីអនុវត្តការផ្លាស់ប្តូរទាំងនោះ ដើម្បីឱ្យពួកវាបង្ហាញនៅលើអេក្រង់។

.. _doc_draw_custom_example_2:

ឧទាហរណ៍ទី 2៖ ការគូរបន្ទាត់ថាមវន្ត
---------------------------------

ឧទាហរណ៍មុនមានប្រយោជន៍ក្នុងការរៀនពីរបៀបគូរ និងកែប្រែណូតជាមួយរូបរាង និងចលនាផ្ទាល់ខ្លួន។ នេះអាចមានអត្ថប្រយោជន៍មួយចំនួន ដូចជាការប្រើប្រាស់កូអរដោនេ និងវ៉ិចទ័រពិតប្រាកដសម្រាប់ការគូរ ជាជាង bitmaps -ដែលមានន័យថាពួកវានឹងពង្រីកបង្រួមបានល្អនៅពេលបំប្លែងនៅលើអេក្រង់។ ក្នុងករណីខ្លះ លទ្ធផលស្រដៀងគ្នាអាចត្រូវបានសម្រេចដោយការផ្សំមុខងារកម្រិតខ្ពស់ជាងមុនជាមួយណូតដូចជា
:ref:`sprites<class_Sprite2D>` ឬ
:ref:`AnimatedSprites<class_AnimatedSprite2D>` ដែលផ្ទុកធនធាន SVG (ដែលជារូបភាពដែលកំណត់ដោយវ៉ិចទ័រផងដែរ) និងណូត
:ref:`AnimationPlayer<class_AnimationPlayer>`។

ក្នុងករណីផ្សេងទៀត វានឹងមិនអាចទៅរួចទេ ព្រោះយើងនឹងមិនដឹងថាតំណាងក្រាហ្វិកជាលទ្ធផលនឹងទៅជាយ៉ាងណាមុនពេលដំណើរការកូដ។ នៅទីនេះយើងនឹងឃើញពីរបៀបគូរបន្ទាត់ថាមវន្តដែលកូអរដោនេរបស់វាមិនត្រូវបានគេដឹងជាមុន ហើយត្រូវបានប៉ះពាល់ដោយការបញ្ចូលរបស់អ្នកប្រើប្រាស់។

ការគូរបន្ទាត់ត្រង់រវាង 2 ចំណុច
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ឧបមាថាយើងចង់គូរបន្ទាត់ត្រង់រវាង 2 ចំណុច ចំណុចទីមួយនឹងត្រូវបានកំណត់ថេរនៅជ្រុងខាងលើខាងឆ្វេង ``(0, 0)`` ហើយចំណុចទីពីរនឹងត្រូវបានកំណត់ដោយទីតាំងទ្រនិចនៅលើអេក្រង់។

យើងអាចគូរបន្ទាត់ថាមវន្តរវាង 2 ចំណុចនោះដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    var point1 : Vector2 = Vector2(0, 0)
    var width : int = 10
    var color : Color = Color.GREEN

    var _point2 : Vector2

    func _process(_delta):
        var mouse_position = get_viewport().get_mouse_position()
        if mouse_position != _point2:
            _point2 = mouse_position
            queue_redraw()

    func _draw():
        draw_line(point1, _point2, color, width)

 .. code-tab:: csharp

    using Godot;
    using System;

    public partial class MyNode2DLine : Node2D
    {
        public Vector2 Point1 { get; set; } = new Vector2(0f, 0f);
        public int Width { get; set; } = 10;
        public Color Color { get; set; } = Colors.Green;

        private Vector2 _point2;

        public override void _Process(double delta)
        {
            Vector2 mousePosition = GetViewport().GetMousePosition();
            if (mousePosition != _point2)
            {
                _point2 = mousePosition;
                QueueRedraw();
            }
        }

        public override void _Draw()
        {
            DrawLine(Point1, _point2, Color, Width);
        }
    }

នៅក្នុងឧទាហរណ៍នេះ យើងទទួលបានទីតាំងនៃម៉ៅស៍នៅក្នុង viewport លំនាំដើមរៀងរាល់ស៊ុមជាមួយវិធីសាស្ត្រ
:ref:`get_mouse_position <class_Viewport_method_get_mouse_position>`។ ប្រសិនបើទីតាំងបានផ្លាស់ប្តូរចាប់តាំងពីសំណើគូរចុងក្រោយ (ការបង្កើនប្រសិទ្ធភាពតូចមួយដើម្បីជៀសវាងការគូរឡើងវិញនៅរៀងរាល់ស៊ុម)- យើងនឹងកំណត់ពេលគូរឡើងវិញ។ វិធីសាស្ត្រ ``_draw()`` របស់យើងមានតែមួយបន្ទាត់ប៉ុណ្ណោះ៖ ស្នើសុំឱ្យគូរបន្ទាត់ពណ៌បៃតងដែលមានទទឹង 10 ភីកសែលរវាងជ្រុងខាងលើខាងឆ្វេង និងទីតាំងដែលទទួលបាននោះ។

ទទឹង ពណ៌ និងទីតាំងនៃចំណុចចាប់ផ្តើមអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធជាមួយនឹងលក្ខណៈសម្បត្តិដែលត្រូវគ្នា។

វាគួរតែមើលទៅដូចនេះនៅពេលដំណើរការ៖

.. image:: img/draw_line_between_2_points.webp

ការគូរធ្នូរវាង 2 ចំណុច
~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍ខាងលើដំណើរការ ប៉ុន្តែយើងប្រហែលជាចង់ភ្ជាប់ 2 ចំណុចនោះជាមួយនឹងរូបរាង ឬមុខងារផ្សេង ក្រៅពីបន្ទាត់ត្រង់។

ឥឡូវចូរយើងសាកល្បងបង្កើតធ្នូ (ផ្នែកមួយនៃបរិមាត្ររង្វង់) រវាងចំណុចទាំងពីរ។

ការ Export ចំណុចចាប់ផ្តើមបន្ទាត់ កំណាត់ (segments) ទទឹង ពណ៌ និង antialiasing នឹងអនុញ្ញាតឱ្យយើងកែប្រែលក្ខណៈសម្បត្តិទាំងនោះយ៉ាងងាយស្រួលដោយផ្ទាល់ពីផ្ទាំង inspector របស់កម្មវិធីកែសម្រួល៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends Node2D

    @export var point1 : Vector2 = Vector2(0, 0)
    @export_range(1, 1000) var segments : int = 100
    @export var width : int = 10
    @export var color : Color = Color.GREEN
    @export var antialiasing : bool = false

    var _point2 : Vector2

 .. code-tab:: csharp

    using Godot;
    using System;

    public partial class MyNode2DLine : Node2D
    {
        [Export]
        public Vector2 Point1 { get; set; } = new Vector2(0f, 0f);
        [Export]
        public float Length { get; set; } = 350f;
        [Export(PropertyHint.Range, "1,1000,")]
        public int Segments { get; set; } = 100;
        [Export]
        public int Width { get; set; } = 10;
        [Export]
        public Color Color { get; set; } = Colors.Green;
        [Export]
        public bool AntiAliasing { get; set; } = false;

        private Vector2 _point2;
    }

.. image:: img/draw_dynamic_exported_properties.webp

ដើម្បីគូរធ្នូ យើងអាចប្រើវិធីសាស្ត្រ
:ref:`draw_arc<class_CanvasItem_method_draw_arc>`។ មានធ្នូជាច្រើនដែលឆ្លងកាត់ 2 ចំណុច ដូច្នេះយើងនឹងជ្រើសរើសសម្រាប់ឧទាហរណ៍នេះនូវពាក់កណ្តាលរង្វង់ដែលមានចំណុចកណ្តាលរបស់វានៅចំណុចកណ្តាលរវាងចំណុចដំបូងទាំង 2។

ការគណនាធ្នូនេះនឹងស្មុគស្មាញជាងក្នុងករណីបន្ទាត់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _draw():
        # Average points to get center.
        var center : Vector2 = Vector2((_point2.x + point1.x) / 2,
                                       (_point2.y + point1.y) / 2)
        # Calculate the rest of the arc parameters.
        var radius : float = point1.distance_to(_point2) / 2
        var start_angle : float = (_point2 - point1).angle()
        var end_angle : float = (point1 - _point2).angle()
        if end_angle < 0:  # end_angle is likely negative, normalize it.
            end_angle += TAU

        # Finally, draw the arc.
        draw_arc(center, radius, start_angle, end_angle, segments, color,
                 width, antialiasing)

 .. code-tab:: csharp

    public override void _Draw()
    {
        // Average points to get center.
        Vector2 center = new Vector2((_point2.X + Point1.X) / 2.0f,
                                        (_point2.Y + Point1.Y) / 2.0f);
        // Calculate the rest of the arc parameters.
        float radius = Point1.DistanceTo(_point2) / 2.0f;
        float startAngle = (_point2 - Point1).Angle();
        float endAngle = (Point1 - _point2).Angle();
        if (endAngle < 0.0f)  // endAngle is likely negative, normalize it.
        {
            endAngle += Mathf.Tau;
        }

        // Finally, draw the arc.
        DrawArc(center, radius, startAngle, endAngle, Segments, Color,
                Width, AntiAliasing);
    }

ចំណុចកណ្តាលនៃពាក់កណ្តាលរង្វង់នឹងជាចំណុចកណ្តាលរវាងចំណុចទាំងពីរ។
កាំនឹងជាពាក់កណ្តាលចម្ងាយរវាងចំណុចទាំងពីរ។
មុំចាប់ផ្តើម និងមុំបញ្ចប់នឹងជាមុំនៃវ៉ិចទ័រពី point1 ទៅ point2 និងផ្ទុយមកវិញ។
សូមចំណាំថាយើងត្រូវធ្វើឱ្យ ``end_angle`` មានតម្លៃវិជ្ជមាន ព្រោះប្រសិនបើ ``end_angle`` តូចជាង ``start_angle`` ធ្នូនឹងត្រូវបានគូរច្រាសទ្រនិចនាឡិកា ដែលយើងមិនចង់បានក្នុងករណីនេះទេ (ធ្នូនឹងផ្កាប់ចុះក្រោម)។

លទ្ធផលគួរតែមានរូបរាងដូចនេះ ដោយធ្នូកោងចុះក្រោម និងនៅចន្លោះចំណុច៖

.. image:: img/draw_arc_between_2_points.webp

សូមរីករាយក្នុងការសាកល្បងជាមួយប៉ារ៉ាម៉ែត្រនៅក្នុង inspector ដើម្បីទទួលបានលទ្ធផលផ្សេងៗគ្នា៖ ផ្លាស់ប្តូរពណ៌ ទទឹង antialiasing និងបង្កើនចំនួន segments ដើម្បីបង្កើនភាពរលូននៃខ្សែកោង ដោយត្រូវចំណាយលើដំណើរការបន្ថែម។
