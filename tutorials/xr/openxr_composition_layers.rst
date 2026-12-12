.. _doc_openxr_composition_layers:

ស្រទាប់ផ្សំ OpenXR (OpenXR composition layers)
==============================================

សេចក្តីផ្តើម
------------

នៅក្នុងហ្គេម XR ជាទូទៅអ្នកចង់បង្កើតអន្តរកម្មអ្នកប្រើប្រាស់ដែលកើតឡើងនៅក្នុងលំហ 3D
ហើយពាក់ព័ន្ធនឹងអ្នកប្រើប្រាស់ប៉ះវត្ថុដូចជាពួកគេកំពុងប៉ះវាជារបស់ពិតក្នុងជីវិត។

ទោះជាយ៉ាងណាក៏ដោយ ជួនកាលការបង្កើតចំណុចប្រទាក់ 2D បែបប្រពៃណីគឺជៀសមិនរួចទេ។
នៅក្នុង XR អ្នកមិនអាចគ្រាន់តែបន្ថែមសមាសធាតុ 2D ទៅក្នុងឈុតរបស់អ្នកបានទេ។
Godot ត្រូវការព័ត៌មានជម្រៅ (depth information) ដើម្បីដាក់ធាតុទាំងនេះឱ្យបានត្រឹមត្រូវ ដើម្បីឱ្យពួកវាបង្ហាញនៅ
កន្លែងដែលមានផាសុកភាពសម្រាប់អ្នកប្រើប្រាស់។
សូម្បីតែមានព័ត៌មានជម្រៅក៏ដោយ ក៏មានកាសដែលមានអេក្រង់ទ្រេត (slanted displays) ដែលធ្វើឱ្យមិនអាច
ឱ្យបំពង់បង្ហាញ 2D ស្តង់ដារបង្ហាញធាតុ 2D បានត្រឹមត្រូវនោះទេ។

ដំណោះស្រាយគឺបង្ហាញ UI ទៅកាន់ :ref:`SubViewport <class_subviewport>`
ហើយបង្ហាញលទ្ធផលនៃរឿងនេះដោយប្រើ :ref:`ViewportTexture <class_viewporttexture>` នៅលើ 3D mesh។
:ref:`QuadMesh <class_quadmesh>` គឺជាជម្រើសសមស្របសម្រាប់រឿងនេះ។

.. note::
    សូមមើលគម្រោងឧទាហរណ៍ `GUI in 3D <https://github.com/godotengine/godot-demo-projects/tree/master/viewport/gui_in_3d>`_
    សម្រាប់ឧទាហរណ៍នៃវិធីសាស្ត្រនេះ។

បញ្ហាជាមួយការបង្ហាញ viewport តាមវិធីនេះគឺថាលទ្ធផលដែលបាន render
ត្រូវបានយកគំរូសម្រាប់ការបង្ខូចទ្រង់ទ្រាយកែវលែន (lens distortion) ដោយ XR runtime ហើយការបាត់បង់គុណភាពដែលកើតឡើង
អាចធ្វើឱ្យអក្សរ UI ពិបាកអាន។

OpenXR ផ្តល់ដំណោះស្រាយចំពោះបញ្ហានេះតាមរយៈស្រទាប់ផ្សំ (composition layers)។
ជាមួយនឹង composition layers វាអាចទៅរួចសម្រាប់មាតិកានៃ viewport ត្រូវបានបញ្ចាំង
លើផ្ទៃបន្ទាប់ពីការបង្ខូចទ្រង់ទ្រាយកែវលែន ដែលផ្តល់នូវលទ្ធផលចុងក្រោយដែលមានគុណភាពខ្ពស់ជាងមុនឆ្ងាយ។

.. note::
    ដោយសារមិនមែនគ្រប់ XR runtimes ទាំងអស់គាំទ្រប្រភេទ composition layer ទាំងអស់នោះទេ
    Godot អនុវត្តដំណោះស្រាយបម្រុងដែលយើងបង្ហាញ viewport
    ជាផ្នែកនៃឈុតធម្មតា ប៉ុន្តែមានដែនកំណត់គុណភាពដែលបានរៀបរាប់ខាងលើ។

.. warning::
    នៅពេលដែល composition layer ត្រូវបានគាំទ្រ
    គឺ XR runtime ជាអ្នកបង្ហាញ subviewport។
    នេះមានន័យថា UI អាចមើលឃើញតែនៅក្នុងកាសប៉ុណ្ណោះ
    វានឹងមិនអាចចូលប្រើបានដោយ Godot ទេ ដូច្នេះវា
    នឹងមិនត្រូវបានបង្ហាញនៅពេលអ្នកមានទិដ្ឋភាពអ្នកទស្សនានៅលើកុំព្យូទ័រលើតុឡើយ។

បច្ចុប្បន្នមានណូដចំនួន 3 ដែលបង្ហាញមុខងារនេះ៖

- :ref:`OpenXRCompositionLayerCylinder <class_OpenXRCompositionLayerCylinder>` បង្ហាញមាតិកានៃ SubViewport នៅផ្នែកខាងក្នុងនៃស៊ីឡាំង (ឬ "ចំណិត" នៃស៊ីឡាំង)។
- :ref:`OpenXRCompositionLayerEquirect <class_OpenXRCompositionLayerEquirect>` បង្ហាញមាតិកានៃ SubViewport នៅផ្នែកខាងក្នុងនៃស្វ៊ែរ (ឬ "ចំណិត" នៃស្វ៊ែរ)។
- :ref:`OpenXRCompositionLayerQuad <class_OpenXRCompositionLayerQuad>` បង្ហាញមាតិកានៃ SubViewport នៅលើចតុកោណកែងរាបស្មើ។

ការរៀបចំ SubViewport
---------------------

ជំហានដំបូងគឺការបន្ថែម SubViewport សម្រាប់ 2D UI របស់យើង
វាមិនតម្រូវឱ្យមានជំហានជាក់លាក់ណាមួយទេ។
សម្រាប់ឧទាហរណ៍របស់យើង យើងកំណត់ viewport ជាថ្លា (transparent)។

ឥឡូវនេះអ្នកអាចបង្កើត 2D UI ដោយបន្ថែមណូដកូនទៅកាន់ SubViewport ដូចដែលអ្នកតែងតែធ្វើ។
វាត្រូវបានណែនាំឱ្យរក្សាទុក 2D UI នៅក្នុងឈុតរង (subscene) វាធ្វើឱ្យការរៀបចំប្លង់របស់អ្នកកាន់តែងាយស្រួល។

.. image:: img/openxr_composition_layer_subviewport.webp

.. warning::
    របៀបធ្វើបច្ចុប្បន្នភាព "When Visible" នឹងមិនដំណើរការទេ ព្រោះ Godot មិនអាចកំណត់ថាតើ
    viewport អាចមើលឃើញដោយអ្នកប្រើប្រាស់ឬអត់។
    នៅពេលកំណត់ viewport របស់យើងទៅឱ្យ composition layer Godot នឹងកែសម្រួលវាដោយស្វ័យប្រវត្តិ។

ការបន្ថែម composition layer
-----------------------------

ជំហានទីពីរគឺការបន្ថែម composition layer របស់យើង។
យើងអាចបន្ថែមណូដ composition layer ត្រឹមត្រូវជាណូដកូននៃ
ណូដ :ref:`XROrigin3D <class_xrorigin3d>` របស់យើង។
នេះមានសារៈសំខាន់ខ្លាំងណាស់ ព្រោះ XR runtime ដាក់ទីតាំងអ្វីៗគ្រប់យ៉ាងទាក់ទងទៅនឹង origin របស់យើង។

យើងចង់ដាក់ទីតាំង composition layer ដើម្បីឱ្យវានៅកម្ពស់ភ្នែក និងចម្ងាយប្រហែល 1 ទៅ 1.5 ម៉ែត្រ
ពីអ្នកលេង។

ឥឡូវនេះយើងកំណត់ SubViewport ទៅលក្ខណៈសម្បត្តិ ``Layer Viewport`` ហើយបើកដំណើរការ Alpha Blend។

.. image:: img/openxr_composition_layer_quad.webp

.. note::
    ដោយសារអ្នកលេងអាចដើរចេញពីចំណុច origin
    អ្នកនឹងចង់ដាក់ទីតាំង composition layer ឡើងវិញនៅពេលអ្នកលេង recenter ទិដ្ឋភាព។
    ការប្រើប្រាស់ reference space ``Local Floor`` នឹងអនុវត្តតក្កវិជ្ជានេះដោយស្វ័យប្រវត្តិ។

ការធ្វើឱ្យចំណុចប្រទាក់ដំណើរការ
--------------------------------

រហូតមកដល់ពេលនេះ យើងគ្រាន់តែបង្ហាញ UI របស់យើងប៉ុណ្ណោះ ដើម្បីធ្វើឱ្យវាដំណើរការ យើងត្រូវបន្ថែមកូដខ្លះ។
សម្រាប់ឧទាហរណ៍នេះ យើងនឹងរក្សាអ្វីៗឱ្យសាមញ្ញ ហើយ
ធ្វើឱ្យឧបករណ៍បញ្ជាមួយដំណើរការជាទ្រនិចចង្អុល (pointer)។
បន្ទាប់មកយើងនឹងក្លែងធ្វើសកម្មភាពកណ្តុរ (mouse actions) ជាមួយទ្រនិចចង្អុលនេះ។

កូដនេះក៏តម្រូវឱ្យមានណូដ ``MeshInstance3D`` ដែលមានឈ្មោះថា ``Pointer`` ត្រូវបានបន្ថែម
ជាកូនទៅកាន់ណូដ ``OpenXRCompositionLayerQuad`` របស់យើងផងដែរ។
យើងកំណត់រចនាសម្ព័ន្ធ ``SphereMesh`` ដែលមានកាំ ``0.01`` ម៉ែត្រ។
យើងនឹងប្រើវាជាជំនួយដើម្បីមើលឃើញកន្លែងដែលអ្នកប្រើប្រាស់កំពុងចង្អុល។

អនុគមន៍ចម្បងដែលជំរុញមុខងារនេះគឺអនុគមន៍ ``intersects_ray``
នៅលើណូដ composition layer របស់យើង។
អនុគមន៍នេះទទួលយកទីតាំងសកល និងទិសដៅនៃទ្រនិចចង្អុលរបស់យើង ហើយត្រឡប់
UV ដែលកាំរស្មីរបស់យើងកាត់ viewport របស់យើង។
វាត្រឡប់ ``Vector2(-1.0, -1.0)`` ប្រសិនបើយើងមិនកំពុងចង្អុលទៅ viewport របស់យើងទេ។

យើងចាប់ផ្តើមដោយការរៀបចំអថេរមួយចំនួន អ្វីដែលសំខាន់នៅទីនេះគឺ export variables
ដែលកំណត់អត្តសញ្ញាណណូដឧបករណ៍បញ្ជារបស់យើងដែលយើងប្រើដើម្បីចង្អុលទៅអេក្រង់របស់យើង។

.. code:: gdscript

    extends OpenXRCompositionLayerQuad

    const NO_INTERSECTION = Vector2(-1.0, -1.0)

    @export var controller : XRController3D
    @export var button_action : String = "trigger_click"

    var was_pressed : bool = false
    var was_intersect : Vector2 = NO_INTERSECTION

    ...

បន្ទាប់មកយើងកំណត់អនុគមន៍ជំនួយមួយដែលយកតម្លៃដែលបានត្រឡប់ពី ``intersects_ray``
ហើយផ្តល់ឱ្យយើងនូវទីតាំងសកលសម្រាប់ចំណុចប្រសព្វនោះ។
ការអនុវត្តនេះដំណើរការសម្រាប់តែណូដ ``OpenXRCompositionLayerQuad`` របស់យើងប៉ុណ្ណោះ។

.. code:: gdscript

    ...

    func _intersect_to_global_pos(intersect : Vector2) -> Vector3:
        if intersect != NO_INTERSECTION:
            var local_pos : Vector2 = (intersect - Vector2(0.5, 0.5)) * quad_size
            return global_transform * Vector3(local_pos.x, -local_pos.y, 0.0)
        else:
            return Vector3()

    ...

យើងក៏កំណត់អនុគមន៍ជំនួយមួយដែលយកតម្លៃ ``intersect`` របស់យើង ហើយ
ត្រឡប់ទីតាំងរបស់យើងនៅក្នុងប្រព័ន្ធកូអរដោនេមូលដ្ឋាននៃ viewport៖

.. code:: gdscript

    ...

    func _intersect_to_viewport_pos(intersect : Vector2) -> Vector2i:
        if layer_viewport and intersect != NO_INTERSECTION:
            var pos : Vector2 = intersect * Vector2(layer_viewport.size)
            return Vector2i(pos)
        else:
            return Vector2i(-1, -1)

    ...

តក្កវិជ្ជាចម្បងកើតឡើងនៅក្នុងអនុគមន៍ ``_process`` របស់យើង។
នៅទីនេះយើងចាប់ផ្តើមដោយលាក់ទ្រនិចចង្អុលរបស់យើង
បន្ទាប់មកយើងពិនិត្យមើលថាតើយើងមានឧបករណ៍បញ្ជា និង viewport ត្រឹមត្រូវឬអត់
ហើយយើងហៅ ``intersects_ray`` ជាមួយទីតាំង និងទិសដៅនៃឧបករណ៍បញ្ជារបស់យើង៖

.. code:: gdscript

    ...

    # Called every frame. 'delta' is the elapsed time since the previous frame.
    func _process(_delta):
        # Hide our pointer, we'll make it visible if we're interacting with the viewport.
        $Pointer.visible = false

        if controller and layer_viewport:
            var controller_t : Transform3D = controller.global_transform
            var intersect : Vector2 = intersects_ray(controller_t.origin, -controller_t.basis.z)

    ...

បន្ទាប់មកយើងពិនិត្យមើលថាតើយើងកំពុងប្រសព្វជាមួយ viewport របស់យើងឬអត់។
ប្រសិនបើដូច្នោះ យើងពិនិត្យមើលថាតើប៊ូតុងរបស់យើងត្រូវបានចុចឬអត់ ហើយដាក់ទ្រនិចចង្អុលរបស់យើងនៅចំណុចប្រសព្វរបស់យើង។

.. code:: gdscript

    ...

            if intersect != NO_INTERSECTION:
                var is_pressed : bool = controller.is_button_pressed(button_action)

                # Place our pointer where we're pointing
                var pos : Vector3 = _intersect_to_global_pos(intersect)
                $Pointer.visible = true
                $Pointer.global_position = pos

    ...

ប្រសិនបើយើងបានប្រសព្វនៅក្នុងការហៅ process មុនរបស់យើង ហើយទ្រនិចចង្អុលរបស់យើងបានផ្លាស់ទី
យើងរៀបចំវត្ថុ :ref:`InputEventMouseMotion <class_InputEventMouseMotion>`
ដើម្បីក្លែងធ្វើការផ្លាស់ទីកណ្តុររបស់យើង ហើយបញ្ជូនវាទៅ viewport របស់យើងសម្រាប់ដំណើរការបន្ថែម។

.. code:: gdscript

    ...

                if was_intersect != NO_INTERSECTION and intersect != was_intersect:
                    # Pointer moved
                    var event : InputEventMouseMotion = InputEventMouseMotion.new()
                    var from : Vector2 = _intersect_to_viewport_pos(was_intersect)
                    var to : Vector2 = _intersect_to_viewport_pos(intersect)
                    if was_pressed:
                        event.button_mask = MOUSE_BUTTON_MASK_LEFT
                    event.relative = to - from
                    event.position = to
                    layer_viewport.push_input(event)

    ...

ប្រសិនបើយើងទើបតែលែងប៊ូតុងរបស់យើង យើងក៏រៀបចំ
វត្ថុ :ref:`InputEventMouseButton <class_InputEventMouseButton>`
ដើម្បីក្លែងធ្វើការលែងប៊ូតុង ហើយបញ្ជូនវាទៅ viewport របស់យើងសម្រាប់ដំណើរការបន្ថែម។

.. code:: gdscript

    ...

                if not is_pressed and was_pressed:
                    # Button was let go?
                    var event : InputEventMouseButton = InputEventMouseButton.new()
                    event.button_index = 1
                    event.pressed = false
                    event.position = _intersect_to_viewport_pos(intersect)
                    layer_viewport.push_input(event)

    ...

ឬប្រសិនបើយើងទើបតែចុចប៊ូតុងរបស់យើង យើងរៀបចំ
វត្ថុ :ref:`InputEventMouseButton <class_InputEventMouseButton>`
ដើម្បីក្លែងធ្វើការចុចប៊ូតុង ហើយបញ្ជូនវាទៅ viewport របស់យើងសម្រាប់ដំណើរការបន្ថែម។

.. code:: gdscript

    ...

                elif is_pressed and not was_pressed:
                    # Button was pressed?
                    var event : InputEventMouseButton = InputEventMouseButton.new()
                    event.button_index = 1
                    event.button_mask = MOUSE_BUTTON_MASK_LEFT
                    event.pressed = true
                    event.position = _intersect_to_viewport_pos(intersect)
                    layer_viewport.push_input(event)

    ...

បន្ទាប់មកយើងចងចាំស្ថានភាពរបស់យើងសម្រាប់ frame បន្ទាប់។

.. code:: gdscript

    ...

                was_pressed = is_pressed
                was_intersect = intersect

    ...

ជាចុងក្រោយ ប្រសិនបើយើងមិនកំពុងប្រសព្វទេ យើងសម្អាតស្ថានភាពរបស់យើង។

.. code:: gdscript

    ...

            else:
                was_pressed = false
                was_intersect = NO_INTERSECTION


ការចោះប្រហោង (Hole punching)
----------------------------

ដោយសារ composition layer ត្រូវបានផ្សំនៅលើលទ្ធផល render
វាអាចត្រូវបាន render នៅពីមុខវត្ថុដែលតាមពិតទៅនៅខាងមុខ viewport។

ដោយការបើកដំណើរការ hole punch អ្នកណែនាំ Godot ឱ្យ render វត្ថុថ្លាមួយ
នៅកន្លែងដែល viewport របស់យើងត្រូវបានបង្ហាញ។
វាធ្វើដូចនេះតាមរបៀបដែលបំពេញ depth buffer និងសម្អាតលទ្ធផល rendering បច្ចុប្បន្ន។
អ្វីៗដែលនៅពីក្រោយ viewport របស់យើងឥឡូវនេះនឹងត្រូវបានសម្អាត
ខណៈពេលដែលអ្វីៗដែលនៅខាងមុខ viewport របស់យើងនឹងត្រូវបាន render ដូចធម្មតា។

អ្នកក៏ត្រូវកំណត់ ``Sort Order`` ទៅជាតម្លៃអវិជ្ជមានផងដែរ
XR compositor ឥឡូវនេះនឹងគូរ viewport មុនគេ ហើយបន្ទាប់មកដាក់លទ្ធផល rendering របស់យើងពីលើ។

.. figure:: img/openxr_composition_layer_hole_punch.webp
   :align: center

   ករណីប្រើប្រាស់បង្ហាញពីរបៀបដែលដៃរបស់អ្នកប្រើប្រាស់ត្រូវបានបិទបាំងមិនត្រឹមត្រូវ
   ដោយ composition layer នៅពេលដែល hole punching មិនត្រូវបានប្រើ។
