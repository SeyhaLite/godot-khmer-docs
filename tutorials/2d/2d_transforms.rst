.. _doc_viewport_and_canvas_transforms:

ការបំប្លែង Viewport និង Canvas
==============================

សេចក្តីផ្តើម
------------

នេះគឺជាទិដ្ឋភាពទូទៅនៃការបំប្លែង 2D ដែលកើតឡើងសម្រាប់ណូត ចាប់ពីពេលដែលពួកវាគូរខ្លឹមសាររបស់ពួកវានៅក្នុងមូលដ្ឋាន (locally) រហូតដល់ពេលដែលពួកវាត្រូវបានគូរទៅលើអេក្រង់។ ទិដ្ឋភាពទូទៅនេះពិភាក្សាអំពីព័ត៌មានលម្អិតកម្រិតទាបបំផុតរបស់ម៉ាស៊ីន។

គោលដៅនៃមេរៀននេះគឺដើម្បីបង្រៀនវិធីបញ្ជូនព្រឹត្តិការណ៍បញ្ចូល (input events) ទៅកាន់ Input ជាមួយនឹងទីតាំងនៅក្នុងប្រព័ន្ធកូអរដោនេត្រឹមត្រូវ។

ការពិពណ៌នាលម្អិតបន្ថែមអំពីប្រព័ន្ធកូអរដោនេ និងការបំប្លែង 2D ទាំងអស់មាននៅក្នុង :ref:`doc_2d_coordinate_systems`។

ការបំប្លែង Canvas (Canvas transform)
-------------------------------------

ដូចដែលបានរៀបរាប់នៅក្នុងមេរៀនមុន :ref:`doc_canvas_layers` រាល់ណូត CanvasItem (សូមចាំថាណូតដែលមានមូលដ្ឋានលើ Node2D និង Control ប្រើ CanvasItem ជាឫសរួមរបស់ពួកវា) នឹងស្ថិតនៅក្នុង *ស្រទាប់ Canvas (Canvas Layer)* មួយ។ រាល់ស្រទាប់ canvas មានការបំប្លែងមួយ (ការប្តូរទីតាំង ការបង្វិល ការពង្រីកបង្រួម ។ល។) ដែលអាចចូលប្រើជា :ref:`Transform2D <class_Transform2D>`។

ដូចដែលបានគ្របដណ្តប់ក្នុងមេរៀនមុនដែរ ណូតត្រូវបានគូរតាមលំនាំដើមនៅស្រទាប់ 0 (Layer 0) នៅក្នុង canvas ដែលភ្ជាប់មកជាមួយ។ ដើម្បីដាក់ណូតនៅក្នុងស្រទាប់ផ្សេង ណូត :ref:`CanvasLayer <class_CanvasLayer>` អាចត្រូវបានប្រើ។

ការបំប្លែង Canvas សកល (Global canvas transform)
-----------------------------------------------

Viewports ក៏មានការបំប្លែង Global Canvas (ដែលជា :ref:`Transform2D <class_Transform2D>` ផងដែរ)។ នេះគឺជាការបំប្លែងមេ (master transform) ហើយវាប៉ះពាល់ដល់ការបំប្លែង *ស្រទាប់ Canvas* នីមួយៗទាំងអស់។ ជាទូទៅ វាត្រូវបានប្រើជាចម្បងនៅក្នុងកម្មវិធីកែសម្រួល CanvasItem របស់ Godot។

ការបំប្លែង Stretch (Stretch transform)
--------------------------------------

ជាចុងក្រោយ viewports មាន *Stretch Transform* ដែលត្រូវបានប្រើនៅពេលប្តូរទំហំ ឬទាញពន្លាតអេក្រង់។ ការបំប្លែងនេះត្រូវបានប្រើនៅខាងក្នុង (ដូចដែលបានពិពណ៌នាក្នុង :ref:`doc_multiple_resolutions`) ប៉ុន្តែក៏អាចត្រូវបានកំណត់ដោយដៃនៅលើ viewport នីមួយៗផងដែរ។

ព្រឹត្តិការណ៍បញ្ចូល (Input events) ត្រូវបានគុណនឹងការបំប្លែងនេះ ប៉ុន្តែខ្វះការបំប្លែងខាងលើ។ ដើម្បីបំប្លែងកូអរដោនេ InputEvent ទៅជាកូអរដោនេ CanvasItem ក្នុងមូលដ្ឋាន មុខងារ
:ref:`CanvasItem.make_input_local() <class_CanvasItem_method_make_input_local>`
ត្រូវបានបន្ថែមដើម្បីភាពងាយស្រួល។

ការបំប្លែង Window (Window transform)
------------------------------------

Viewport ឫសគឺជា :ref:`Window <class_Window>`។ ដើម្បីពង្រីកបង្រួម និងកំណត់ទីតាំងខ្លឹមសាររបស់ *Window* ដូចដែលបានពិពណ៌នាក្នុង :ref:`doc_multiple_resolutions` រាល់ :ref:`Window <class_Window>` មាន *window transform* មួយ។ ឧទាហរណ៍ វាទទួលខុសត្រូវចំពោះរបារខ្មៅនៅសងខាងរបស់ *Window* ដើម្បីឱ្យ *Viewport* ត្រូវបានបង្ហាញជាមួយនឹងសមាមាត្រទំហំ (aspect ratio) ថេរ។

លំដាប់នៃការបំប្លែង (Transform order)
-------------------------------------

ដើម្បីបំប្លែងកូអរដោនេមូលដ្ឋាន (local coordinate) របស់ CanvasItem ទៅជាកូអរដោនេអេក្រង់ពិតប្រាកដ សង្វាក់នៃការបំប្លែងខាងក្រោមត្រូវតែត្រូវបានអនុវត្ត៖

.. image:: img/viewport_transforms3.webp

មុខងារបំប្លែង (Transform functions)
-------------------------------------

រូបភាពខាងលើបង្ហាញពីមុខងារបំប្លែងមួយចំនួនដែលមាន។ ការបំប្លែងទាំងអស់ត្រូវបានតម្រង់ទិសពីស្តាំទៅឆ្វេង នេះមានន័យថាការគុណការបំប្លែងជាមួយកូអរដោនេនឹងផ្តល់លទ្ធផលជាប្រព័ន្ធកូអរដោនេដែលនៅខាងឆ្វេងជាង ហើយការគុណ :ref:`ច្រាសអាហ្វីន (affine inverse) <class_Transform2D_method_affine_inverse>` នៃការបំប្លែងនឹងផ្តល់លទ្ធផលជាប្រព័ន្ធកូអរដោនេដែលនៅខាងស្តាំជាង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called from a CanvasItem.
    canvas_pos = get_global_transform() * local_pos
    local_pos = get_global_transform().affine_inverse() * canvas_pos

 .. code-tab:: csharp

    // Called from a CanvasItem.
    canvasPos = GetGlobalTransform() * localPos;
    localPos = GetGlobalTransform().AffineInverse() * canvasPos;

ជាចុងក្រោយ ដើម្បីបំប្លែងកូអរដោនេមូលដ្ឋានរបស់ CanvasItem ទៅជាកូអរដោនេអេក្រង់ គ្រាន់តែគុណតាមលំដាប់ខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var screen_coord = get_viewport().get_screen_transform() * get_global_transform_with_canvas() * local_pos

 .. code-tab:: csharp

    var screenCoord = GetViewport().GetScreenTransform() * GetGlobalTransformWithCanvas() * localPos;

ទោះជាយ៉ាងណាក៏ដោយ សូមចងចាំថា ជាទូទៅគេមិនចង់ធ្វើការជាមួយកូអរដោនេអេក្រង់ទេ។ វិធីសាស្ត្រដែលត្រូវបានណែនាំគឺគ្រាន់តែធ្វើការនៅក្នុងកូអរដោនេ Canvas
(``CanvasItem.get_global_transform()``) ដើម្បីអនុញ្ញាតឱ្យការផ្លាស់ប្តូរទំហំកម្រិតភាពច្បាស់អេក្រង់ដោយស្វ័យប្រវត្តិដំណើរការបានត្រឹមត្រូវ។

ការបញ្ជូនព្រឹត្តិការណ៍បញ្ចូលផ្ទាល់ខ្លួន
----------------------------------------

ជារឿយៗគេចង់បញ្ជូនព្រឹត្តិការណ៍បញ្ចូលផ្ទាល់ខ្លួនទៅកាន់ហ្គេម។ ជាមួយនឹងចំណេះដឹងខាងលើ ដើម្បីធ្វើកិច្ចការនេះឱ្យបានត្រឹមត្រូវនៅក្នុងបង្អួចដែលកំពុងផ្តោត (focused window) វាត្រូវតែធ្វើតាមវិធីខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var local_pos = Vector2(10, 20) # Local to Control/Node2D.
    var ie = InputEventMouseButton.new()
    ie.button_index = MOUSE_BUTTON_LEFT
    ie.position = get_viewport().get_screen_transform() * get_global_transform_with_canvas() * local_pos
    Input.parse_input_event(ie)

 .. code-tab:: csharp

    var localPos = new Vector2(10,20); // Local to Control/Node2D.
    var ie = new InputEventMouseButton()
    {
        ButtonIndex = MouseButton.Left,
        Position = GetViewport().GetScreenTransform() * GetGlobalTransformWithCanvas() * localPos,
    };
    Input.ParseInputEvent(ie);
