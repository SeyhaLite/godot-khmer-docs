.. _doc_drawable_textures:

ការប្រើប្រាស់ DrawableTextures
==============================

DrawableTextures គឺជាប្រភេទមួយនៃ Texture2D ដែលមានមុខងារបន្ថែមសម្រាប់កែប្រែ texture តាមរយៈ GPU។ វាអាចត្រូវបានប្រើសម្រាប់ការបង្កើត texture បែប procedural បែបផែនពេលជាក់ស្តែង (real-time effects) និងអ្វីៗជាច្រើនទៀត។

ការចម្លងរូបភាពចតុកោណកែងមូលដ្ឋាន (Basic rectangle blitting)
------------------------------------------------------------

ប្រតិបត្តិការមូលដ្ឋានបំផុតនៅលើ drawable texture គឺ :ref:`blit_rect() <class_DrawableTexture2D_method_blit_rect>`។
ការ blitting (ការចម្លង) ផ្ទាំង texture មួយទាំងមូលទៅក្នុងចតុកោណកែងដែលបានផ្តល់ឱ្យនៅលើ ``DrawableTexture``។

.. tabs::
 .. code-tab:: gdscript GDScript

    texture.blit_rect(Rect2(20, 50, 60, 60), preload("res://circle.svg"))
    texture.blit_rect(Rect2(20, 50, 60, 60), preload("res://circle.svg"), Color.WHITE, 0)

 .. code-tab:: csharp

    texture.BlitRect(new Rect2I(20, 50, 60, 60), GD.Load<Texture2D>("res://circle.svg"));
    texture.BlitRect(new Rect2I(20, 50, 60, 60), GD.Load<Texture2D>("res://circle.svg"), Colors.White, 0);


កូដខាងលើចម្លង (blit) texture រង្វង់ទៅក្នុងចតុកោណកែង ``(20, 50, 60, 60)`` នៅលើ ``DrawableTexture``។ ``(20, 50)`` គឺជាជ្រុងខាងឆ្វេងផ្នែកខាងលើនៃចតុកោណកែងដែលត្រូវគូរទៅលើ ហើយ ``(60, 60)`` គឺជាទំហំរបស់វា។ ប្រសិនបើអ្នកចង់គូរលើ texture ទាំងមូល គ្រាន់តែកំណត់ប៉ារ៉ាម៉ែត្រ ``rect`` ឱ្យត្រូវនឹងទំហំរបស់ ``DrawableTexture``។

ប៉ារ៉ាម៉ែត្រទីបីនៅក្នុង ``blit_rect()`` គឺជាប៉ារ៉ាម៉ែត្រស្រេចចិត្ត ``modulate``។
នេះគឺជាពណ៌ដែលលទ្ធផលត្រូវបានគុណជាមួយ (នៅក្នុងឥរិយាបថលំនាំដើម)។ វាអាចត្រូវបានប្រើដើម្បីប្តូរពណ៌ ឬសូម្បីតែបាំង (mask) លទ្ធផលដែលបានគូររបស់ ``blit_rect()``។ ឧទាហរណ៍ ការប្រើ modulate នៃ ``Color(0, 0, 1, 0)`` នឹងគូរទៅលើ និងធ្វើបច្ចុប្បន្នភាពតែតម្លៃពណ៌ខៀវនៃភីកសែលនីមួយៗនៅលើ ``DrawableTexture`` ប៉ុណ្ណោះ។

ប៉ារ៉ាម៉ែត្រទីបួនរបស់ ``blit_rect()`` គឺ ``mipmap`` អាចបញ្ជាក់កម្រិត mipmap ដែលត្រូវគូរទៅលើ។ អ្នកត្រូវប្រើវាតែនៅពេលដែលអ្នកចង់គ្រប់គ្រងយ៉ាងលម្អិតលើស្រទាប់ mipmap នីមួយៗប៉ុណ្ណោះ។ សូមចងចាំថា អ្នកមិនចាំបាច់កែសម្រួលទំហំចតុកោណកែងទេ ព្រោះវាត្រូវបានបំប្លែងទៅជាផ្នែកមួយនៃទំហំទាំងមូលរបស់ texture។ ប្រសិនបើអ្នកគ្រាន់តែចង់ធ្វើបច្ចុប្បន្នភាពស្រទាប់ mipmap ទាំងអស់ អ្នកគួរគូរទៅលើ texture ហើយបន្ទាប់មកហៅ ``generate_mipmaps()`` នៅលើវា។

របៀបលាយពណ៌ (Blend modes) និង texture blit shaders
---------------------------------------------------

ដំណើរការគូរសម្រាប់ ``blit_rect()`` និង DrawableTextures ត្រូវបានគ្រប់គ្រងដោយ :ref:`texture blit shader <doc_texture_blit_shader>`។ ទោះបីជាអ្នកប្រើប្រាស់មិនផ្តល់ shader មួយក៏ដោយ ក៏ engine មាន texture blit shader លំនាំដើមដែលវាប្រើដែរ។

.. code-block:: glsl

    // Default texture blit shader.

    shader_type texture_blit;
    render_mode blend_mix;

    uniform sampler2D source_texture0 : hint_blit_source0;
    uniform sampler2D source_texture1 : hint_blit_source1;
    uniform sampler2D source_texture2 : hint_blit_source2;
    uniform sampler2D source_texture3 : hint_blit_source3;

    void blit() {
        // Copies from each whole source texture to a rect on each output texture.
        COLOR0 = texture(source_texture0, UV) * MODULATE;
        COLOR1 = texture(source_texture1, UV) * MODULATE;
        COLOR2 = texture(source_texture2, UV) * MODULATE;
        COLOR3 = texture(source_texture3, UV) * MODULATE;
    }

របៀបលាយពណ៌ (blend mode) ដែលបានបញ្ជាក់នៅក្នុង ``render_mode`` កំណត់ពីរបៀបដែលតម្លៃពណ៌លទ្ធផលត្រូវបានលាយជាមួយពណ៌បច្ចុប្បន្ននៃភីកសែលនៅលើ DrawableTexture។ Engine កំណត់លំនាំដើមទៅជា ``blend_mix`` ប្រសិនបើមិនមាន blend mode ត្រូវបានបញ្ជាក់នៅក្នុង ``render_mode``។ Texture blit shaders ក៏គាំទ្រ ``blend_add`` (បូកបន្ថែម), ``blend_sub`` (ដក), ``blend_mul`` (គុណ) និង ``blend_disabled`` (alpha មិនដើរតួជាភាពថ្លាទេ ហើយត្រូវបានសរសេរដូចដើម)។
របៀបលាយពណ៌ premultiplied alpha *មិនត្រូវបាន* គាំទ្រនៅទីនេះទេ។

វាក៏អាចប្រើ blend mode ខុសពីអ្វីដែលបានបញ្ជាក់នៅក្នុង shader ផងដែរ។
ដើម្បីធ្វើដូច្នេះ អ្នកអាចបង្កើត (instantiate) និងបញ្ជូន :ref:`class_BlitMaterial` ថ្មីនៅក្នុងស្គ្រីប។

.. tabs::
 .. code-tab:: gdscript GDScript

    var blit_material = BlitMaterial.new()
    blit_material.blend_mode = BlitMaterial.BLEND_MODE_DISABLED
    texture.blit_rect(Rect2(0, 0, 200, 200), load("res://icon.svg"), Color.WHITE, 0, blit_material)

 .. code-tab:: csharp

    var blitMaterial = new BlitMaterial
    {
        BlendMode = BlitMaterial.BlendModeEnum.Disabled,
    };
    texture.BlitRect(new Rect2I(0, 0, 200, 200), GD.Load<Texture2D>("res://icon.svg"), Colors.White, 0, blitMaterial);


ប្រសិនបើអ្នកចង់បានឥរិយាបថស្មុគស្មាញជាងនេះ អ្នកអាចសរសេរ texture blit shader ផ្ទាល់ខ្លួនរបស់អ្នក។
បង្កើត shader ថ្មីជាមួយប្រភេទ shader ``texture_blit`` សរសេរកូដ shader របស់អ្នក ហើយផ្ទុកវាទៅក្នុង material ដើម្បីបញ្ជូនទៅកាន់អនុគមន៍។

.. note::

    Material ត្រូវបានបញ្ជូនជាប៉ារ៉ាម៉ែត្រនៃអនុគមន៍ ជាជាងត្រូវបានភ្ជាប់ទៅនឹង resource។ នេះធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការអនុវត្តការគូរច្រើនប្រភេទទៅលើ texture ដូចគ្នា។

ការប្រើប្រាស់ blits ច្រើនក្នុង texture តែមួយ
---------------------------------------------

DrawableTextures ក៏មានវិធីសាស្ត្រ :ref:`blit_rect_multi() <class_DrawableTexture2D_method_blit_rect_multi>` ដែលអនុញ្ញាតឱ្យមានការបញ្ចូល និងលទ្ធផលរហូតដល់ 4 ក្នុងជំហានតែមួយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    texture.blit_rect_multi(
            Rect2(0, 0, 200, 200),
            [preload("res://icon.svg"), preload("res://circle.svg")],
            [other_drawable_texture]
        )

 .. code-tab:: csharp

    texture.BlitRectMulti(
        new Rect2I(0, 0, 200, 200),
        [GD.Load<Texture2D>("res://icon.svg"),
        GD.Load<Texture2D>("res://circle.svg")],
        [otherDrawableTexture]);

ឥរិយាបថលំនាំដើមនៃវិធីសាស្ត្រនេះ គឺគ្រាន់តែផ្គូផ្គងការបញ្ចូល និងលទ្ធផលនីមួយៗតាមលំដាប់លំដោយ។
ឧទាហរណ៍ នេះអាចមានប្រយោជន៍សម្រាប់ការគូរទៅលើ albedo, normal និង height texture ក្នុងពេលដំណាលគ្នា។

ពិតណាស់ ឥរិយាបថនេះក៏អាចត្រូវបានប្ដូរតាមបំណងតាមរយៈ texture blit shader ផងដែរ។
នៅក្នុង shader លទ្ធផលបន្ថែមត្រូវបានសរសេរតាមរយៈ ``COLOR1``, ``COLOR2`` និង ``COLOR3`` (ដោយ ``COLOR0`` ជាលទ្ធផលចម្បង)។ ការបញ្ចូលបន្ថែមអាចត្រូវបានអានជា uniforms ជាមួយ ``hint_blit_source1``, ``hint_blit_source2`` និង ``hint_blit_source3``។

.. _doc_drawable_textures_example_1:

ឧទាហរណ៍ទី ១៖ ការគូររូបសាមញ្ញ
----------------------------

ការប្រើប្រាស់ដ៏ងាយស្រួលបំផុតមួយសម្រាប់ DrawableTextures គឺសម្រាប់ការគូររូប!
សម្រាប់ឧទាហរណ៍នេះ យើងនឹងចាប់ផ្តើមគម្រោងថ្មីមួយ ហើយបង្កើតឈុត UI ថ្មីជាមួយ node Control នៅ root របស់វា។

បន្ទាប់មក អ្នកនឹងត្រូវបង្កើត node :ref:`class_TextureRect` ដែលនឹងក្លាយជាផ្ទាំងគំនូរ (canvas) របស់អ្នកប្រើប្រាស់។ កំណត់ទំហំវាឱ្យសមស្របសម្រាប់អេក្រង់របស់អ្នក ហើយបន្ទាប់មកភ្ជាប់ស្គ្រីបថ្មីមួយទៅវា។ ផ្នែកដើមនៃស្គ្រីបនេះគួរតែចាប់ផ្តើម texture របស់ TextureRect ទៅជា DrawableTexture ថ្មី។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends TextureRect

    func _ready():
        texture = DrawableTexture2D.new()
        # Be careful; if the dimensions of the node are not equal to the size set here,
        # our draw call later will seem to happen at the wrong spot.
        texture.setup(500, 500, DrawableTexture2D.DRAWABLE_FORMAT_RGBA8, false)

 .. code-tab:: csharp

    private DrawableTexture2D _texture = new DrawableTexture2D();

    public override void _Ready()
    {
        // Be careful; if the dimensions of the node are not equal to the size set here,
        // our draw call later will seem to happen at the wrong spot.
        _texture.Setup(500, 500, DrawableTexture2D.DrawableFormat.Rgba8, null, false);
        Texture = _texture;
    }

បន្ទាប់មក យើងត្រូវការ TextureRect ដើម្បីឆ្លើយតបទៅនឹងការចុច និងអូសរបស់អ្នកលេង ដូចជាពួកគេកំពុងគូរអ៊ីចឹង។ ដើម្បីធ្វើដូច្នេះ យើងអាចបដិសេធ (override) វិធីសាស្ត្រ ``_gui_input()`` ពី TextureRect នៅក្នុងស្គ្រីបរបស់យើង ហើយញែកព្រឹត្តិការណ៍ InputMouseButton និង InputMouseMotion៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var drawing = false

    func _gui_input(event):
        if event is InputEventMouseButton:
            # Mouse click/unclick - start/stop drawing.
            drawing = not drawing
        if event is InputEventMouseMotion and drawing:
            # Calculate rect to center our drawn rectangle on mouse position
            # instead of mouse at top left.
            var rect = Rect2(event.position.x - 10, event.position.y - 10, 20, 20)
            texture.blit_rect(rect, null)

 .. code-tab:: csharp

    public bool drawing = false;

    public override void _GuiInput(InputEvent @event)
    {
        if (@event is InputEventMouseButton)
        {
            // Mouse click/unclick - start/stop drawing.
            drawing = !drawing;
        }
        if (@event is InputEventMouseMotion eventMouseMotion && drawing)
        {
            // Calculate rect to center our drawn rectangle on mouse position
            // instead of mouse at top left.
            var rect = new Rect2I(
                (int)(eventMouseMotion.Position.X - 10),
                (int)(eventMouseMotion.Position.Y - 10),
                20, 20);
            _texture.BlitRect(rect, null);
        }
    }

ឥឡូវនេះវាគួរតែគូរការ៉េពណ៌ខ្មៅនៅពេលអ្នកចុច និងអូសជុំវិញ TextureRect។
ដើម្បីឱ្យការគូរមើលទៅធម្មជាតិជាងមុន យើងប្រហែលជាចង់គូររាងរង្វង់ ហើយដាក់ពណ៌វាផងដែរ។

យើងអាចកែសម្រួលអ្វីដែលកំពុងត្រូវបានគូរដោយប្រើ Texture ដើម្បីចម្លងពី និងប៉ារ៉ាម៉ែត្រ modulate។ យើងនឹងប្រើ :download:`texture រង្វង់ពណ៌សធម្មតា <img/circle.svg>` នេះ ដែលយើងផ្ទុកជាប៉ារ៉ាម៉ែត្រ ``texture`` នៅក្នុង ``blit_rect()`` ហើយប្រើពណ៌ក្រហមជាប៉ារ៉ាម៉ែត្រ ``modulate``។

.. tabs::
 .. code-tab:: gdscript

    if event is InputEventMouseMotion and drawing:
        # Calculate rect to center our drawn rectangle on mouse position
        # instead of mouse at top left.
        var rect = Rect2(event.position.x - 10, event.position.y - 10, 20, 20)
        texture.blit_rect(rect, preload("res://circle.svg"), Color.RED)

 .. code-tab:: csharp

    if (@event is InputEventMouseMotion eventMouseMotion && drawing)
    {
        // Calculate rect to center our drawn rectangle on mouse position
        // instead of mouse at top left.
        var rect = new Rect2I(
            (int)(eventMouseMotion.Position.X - 10),
            (int)(eventMouseMotion.Position.Y - 10),
            20, 20);
        _texture.BlitRect(rect, GD.Load<Texture2D>("res://circle.svg"), Colors.Red);
    }

ឥឡូវនេះគំនូរមើលទៅធម្មជាតិ និងមានពណ៌ស្រស់ស្អាតជាងមុន។ ដើម្បីប្ដូរតាមបំណងបន្ថែមទៀត អ្នកអាចភ្ជាប់ node :ref:`class_ColorPickerButton` ទៅនឹងស្គ្រីប ដើម្បីរក្សាទុកជម្រើសពណ៌របស់អ្នកប្រើប្រាស់សម្រាប់ប៉ារ៉ាម៉ែត្រ ``modulate`` នៃ ``blit_rect()``។ អ្នកក៏អាចរក្សាទុកអថេរទំហំជក់ (brush size) ផ្តល់មធ្យោបាយឱ្យអ្នកប្រើប្រាស់កែសម្រួលវា និងបញ្ចូលវាទៅក្នុងការគណនាចតុកោណកែង ដើម្បីឱ្យអ្នកប្រើប្រាស់អាចគូរគំនូសធំ ឬតូចជាងមុន។

.. tabs::
 .. code-tab:: gdscript GDScript

    var drawing = false
    var my_color = Color.RED
    var my_size = 20.0

    func _gui_input(event):
        if event is InputEventMouseButton:
            # Mouse click/unclick - start/stop drawing.
            drawing = not drawing
        if event is InputEventMouseMotion and drawing:
            # Calculate rect to center our drawn rectangle on mouse position
            # instead of mouse at top left.
            var rect = Rect2(event.position.x - my_size / 2, event.position.y - my_size / 2, my_size, my_size)
            texture.blit_rect(rect, preload("res://circle.svg"), my_color)

    func _on_color_picker_button_color_changed(color):
        my_color = color

    func _on_h_slider_value_changed(value):
        my_size = value

 .. code-tab:: csharp

    private bool _drawing = false;
    private Color _myColor = Colors.Red;
    private int _mySize = 20;

    public override void _GuiInput(InputEvent @event)
    {
        if (@event is InputEventMouseButton)
        {
            // Mouse click/unclick - start/stop drawing.
            _drawing = !_drawing;
        }
        if (@event is InputEventMouseMotion eventMouseMotion && _drawing)
        {
            // Calculate rect to center our drawn rectangle on mouse position
            // instead of mouse at top left.
            var rect = new Rect2I(
                (int)(eventMouseMotion.Position.X - _mySize / 2),
                (int)(eventMouseMotion.Position.Y - _mySize / 2),
                _mySize, _mySize);
            _texture.BlitRect(rect, GD.Load<Texture2D>("res://circle.svg"), _myColor);
        }
    }

    public void OnColorPickerButtonColorChanged(Color color)
    {
        _myColor = color;
    }

    public void OnHSliderValueChanged(float value)
    {
        _mySize = (int)value;
    }
