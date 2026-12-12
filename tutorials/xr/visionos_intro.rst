.. _doc_visionos_intro:

XR នៅលើ visionOS
----------------

ដើម្បីប្រើប្រាស់របៀប XR នៅលើ visionOS សូមចាប់ផ្តើមដោយ :ref:`ការរៀបចំ XR <doc_setting_up_xr>`៖

-  បើកដំណើរការ **XR shaders**។
-  បន្ថែម :ref:`class_XROrigin3D`។
-  បន្ថែម :ref:`class_XRCamera3D`។

អ្នកអាចចាប់ផ្តើមចំណុចប្រទាក់ visionOS XR ស្រដៀងគ្នាទៅនឹង
:ref:`class_XRInterface` ផ្សេងទៀតដែរ។ នៅក្នុង viewport របស់អ្នក សូមបើក ``use_xr``
បើក ``use_hdr_2d`` និងកំណត់ ``vrs_mode`` ទៅជា ``Viewport.VRS_XR``។

.. code-block:: gdscript

    func _ready() -> void:
        var interface = XRServer.find_interface("visionOS")
        if interface and interface.initialize():
            var viewport: Viewport = get_viewport()
            viewport.use_hdr_2d = true
            viewport.vrs_mode = Viewport.VRS_XR
            viewport.use_xr = true

ការតាមដានដៃ និងឧបករណ៍បញ្ជា (Hand and controller tracking)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចបើកដំណើរការការតាមដានដៃ និងឧបករណ៍បញ្ជានៅក្នុងការកំណត់គម្រោង។
visionOS នឹងបង្ហាញប្រអប់សួររកការអនុញ្ញាតនៅពេលហ្គេមត្រូវបានបើកដំណើរការ។ អ្នក
អាចកែសម្រួលសាររបស់ប្រអប់សួរនោះនៅក្នុងការកំណត់នាំចេញ ដើម្បីពន្យល់ពីមូលហេតុដែលហ្គេមរបស់អ្នកត្រូវការការតាមដានដៃ
ឬឧបករណ៍បញ្ជា។

ណូដ Godot សម្រាប់ប្រើការតាមដានឧបករណ៍បញ្ជា និងដៃគឺដូចគ្នាទៅនឹង XRInterfaces ផ្សេងទៀតដែរ៖
:ref:`class_XRController3D`, :ref:`class_XRHandTracker`,
និង :ref:`class_XRHandModifier3D`។

ផ្ទៃខាងក្រោយថ្លា (Transparent background)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលប្រើ **Mixed** immersion ហ្គេមត្រូវបានបង្ហាញជា alpha-premultiplied នៅលើបរិយាកាសជាក់ស្តែងរបស់អ្នក។
ដើម្បីទទួលបានផ្ទៃខាងក្រោយថ្លាពេញលេញ សូមប្រើពណ៌ផ្ទៃខាងក្រោយខ្មៅដែលមានតម្លៃ alpha ស្មើ 0។
ពណ៌ណាមួយក្រៅពីពណ៌ខ្មៅនឹងបង្ហាញជា additive នៅលើ passthrough ទោះបីជា alpha ស្មើ 0 ក៏ដោយ។

.. image:: img/visionos_transparent_background.webp

នេះគឺជាឧទាហរណ៍នៃរបៀបផ្ទៃខាងក្រោយផ្សេងៗគ្នា៖

.. table::
   :widths: auto

   +--------------------------+----------------------------+
   | ពណ៌ផ្ទៃខាងក្រោយ          | លទ្ធផល                     |
   +--------------------------+----------------------------+
   | Color(0, 0, 0, 0)        | Passthrough                |
   +--------------------------+----------------------------+
   | Color(0, 0, 0, 1)        | ខ្មៅស្រអាប់ (Opaque Black) |
   +--------------------------+----------------------------+
   | Color(0, 0, 0, 0.9)      | Passthrough ស្រអាប់បន្តិច  |
   +--------------------------+----------------------------+
   | Color(0.5, 0.25, 0, 0.5) | ទឹកក្រូចថ្លាពាក់កណ្តាល     |
   +--------------------------+----------------------------+
   | Color(1.0, 0.5, 0, 0)    | ទឹកក្រូច additive          |
   +--------------------------+----------------------------+

ប្រសិនបើអ្នកកំពុងប្រើផ្ទៃខាងក្រោយមានពណ៌ (ទាំងពណ៌រាបស្មើ ឬផ្ទៃមេឃផ្ទាល់ខ្លួន) សូមប្រាកដថា
ត្រូវ :ref:`សរសេរទៅកាន់ depth buffer <doc_visionos_sky_depth_write>`។

Mobile renderer
~~~~~~~~~~~~~~~

របៀប immersive នៅលើ visionOS គាំទ្រតែ Mobile renderer ប៉ុណ្ណោះ។ ហ្គេមនឹង
ត្រឡប់ទៅប្រើ Mobile renderer ដោយស្វ័យប្រវត្តិ ទោះបីជាគម្រោងរបស់អ្នកត្រូវបានកំណត់រចនាសម្ព័ន្ធឱ្យប្រើ Forward+ ក៏ដោយ។

ទោះជាយ៉ាងណាក៏ដោយ អ្នកប្រហែលជាចង់បង្កើន :ref:`គុណភាពនៃស្រមោល <doc_lights_and_shadows_shadow_filter_mode>`
នៅក្នុង **Project Settings** ព្រោះគុណភាពលំនាំដើមរបស់ Godot សម្រាប់ស្រមោលគឺទាបជាងនៅលើឧបករណ៍ចល័ត។

Depth Re-projection
~~~~~~~~~~~~~~~~~~~

visionOS ប្រើ depth buffer នៃឈុតដែលបានបង្ហាញរបស់អ្នកដើម្បី re-project frames
នៅពេលដែលហ្គេមមិនបង្ហាញតាមអត្រា refresh rate របស់អេក្រង់។ សូមប្រុងប្រយ័ត្នចំពោះរឿងនេះនៅពេល
បង្ហាញវត្ថុថ្លា៖ សរសេរទៅកាន់ depth buffer សម្រាប់ផ្នែកស្រអាប់ដែល
គួរតែត្រូវបាន re-projected ប៉ុន្តែកុំសរសេរទៅកាន់ depth buffer សម្រាប់វត្ថុថ្លា ឬមើលមិនឃើញ
ដែលស្រអាប់តិចជាងផ្ទៃខាងក្រោយរបស់វា។

សម្រាប់វត្ថុថ្លានៅលើផ្ទៃខាងក្រោយ passthrough (ដូចជា particles ឬ
:ref:`glow <doc_environment_and_post_processing_glow>`) សូមប្រាកដថាយ៉ាងហោចណាស់មានស្រទាប់មួយ
កំពុងសរសេរ depth ដើម្បីជៀសវាងការធ្វើឱ្យ :ref:`មាតិកាត្រូវបានបោះបង់ចោល <doc_visionos_sky_depth_write>`។

ការដោះស្រាយបញ្ហា (Troubleshooting)
-----------------------------------

.. _doc_visionos_sky_depth_write:

វត្ថុរាងជាដុំៗជុំវិញគែម (Block-shaped artifacts around edges)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. image:: img/visionos_edge_blocks.webp

ប្រសិនបើអ្នកឃើញរូបរាងដុំៗជុំវិញគែម នោះគឺដោយសារតែ sky shader របស់ Godot
មិនសរសេរទៅកាន់ depth ហើយ visionOS បង្ហាញតែមាតិកាណាដែលបានសរសេរ depth ប៉ុណ្ណោះ។

ដោះស្រាយបញ្ហានេះដោយធ្វើតាមវិធីមួយក្នុងចំណោមវិធីខាងក្រោម៖

1. ធ្វើឱ្យផ្ទៃមេឃមានពណ៌ខ្មៅ ប្រសិនបើអ្នកចង់បានផ្ទៃខាងក្រោយថ្លា។
2. បន្ថែម full-screen quad ដែលសរសេរ depth ទៅកាន់ផ្ទៃខាងក្រោយ ប្រសិនបើអ្នកចង់បង្ហាញផ្ទៃមេឃនិម្មិត
   (ស្រអាប់ ឬថ្លាពាក់កណ្តាល)។

ដើម្បីសរសេរ depth ទៅកាន់ផ្ទៃមេឃ សូមបន្ថែម :ref:`class_MeshInstance3D` ជាមួយ
shader ខាងក្រោម៖

.. code-block:: glsl
    :caption: depth.gdshader

    shader_type spatial;
    render_mode unshaded, fog_disabled, depth_draw_always, blend_add;

    // visionOS interprets a depth of 0 as having no content.
    #define DEPTH_BIAS 0.00000001

    // between 0 (transparent background) and 1 (opaque background).
    uniform float alpha: hint_range(0, 1) = 1.0;

    void vertex() {
        POSITION = vec4(VERTEX.xy, DEPTH_BIAS, 1.0);
    }

    void fragment() {
        ALBEDO = vec3(0);
        ALPHA = alpha;
    }

និង geometry ខាងក្រោម៖

.. table::
   :widths: auto

   +--+----------------+--+--+----------------+--+
   |  | depth_geometry |  |  | depth_material |  |
   +--+----------------+--+--+----------------+--+

.. |depth_geometry| image:: img/visionos_quad_geometry.webp
.. |depth_material| image:: img/visionos_quad_material.webp

វត្ថុនេះធ្វើដូចខាងក្រោម៖

-  បង្ហាញនៅក្នុង ``[-1.0; 1.0]`` ក្នុង screen space។
-  សរសេរ depth ទៅ ``0.00000001`` និង alpha ទៅ ``1.0`` (ឬ alpha ផ្សេងទៀតប្រសិនបើអ្នកចង់បានភាពថ្លាពាក់កណ្តាល)។
-  បង្ហាញជាវត្ថុថ្លាដំបូងគេ។
-  មិនត្រូវបាន culled ឡើយ។

វាស្រដៀងនឹងការធ្វើ :ref:`post-processing <doc_advanced_postprocessing>` នៅក្នុង Godot ប៉ុន្តែគ្រាន់តែ
សរសេរ depth និង alpha ប៉ុណ្ណោះ។

Camera near plane
~~~~~~~~~~~~~~~~~

visionOS (និងជាពិសេស `CompositorServices <https://developer.apple.com/documentation/compositorservices>`_)
តម្រូវឱ្យ near plane នៃ :ref:`class_XRCamera3D` មានតម្លៃយ៉ាងហោចណាស់ 0.1 ម៉ែត្រ។

ប្រសិនបើអ្នកប្រើតម្លៃទាបជាង 0.1 ឈុតនឹងមិនបង្ហាញទេ។ ដើម្បីដោះស្រាយបញ្ហានេះ៖

- បង្កើនតម្លៃ near នៃ *XRCamera3D* របស់អ្នកឱ្យស្មើ ``0.1`` ឬធំជាងនេះ។
- គិតគូរពី *world_scale* (រួមទាំងកំហុសភាពជាក់លាក់ floating-point)៖ ``znear = 0.1 * world_scale + margin``។
- សូមប្រាកដថា *XRCamera3D* គឺជាកាមេរ៉ាបច្ចុប្បន្ន ព្រោះ Godot ទាញយក near/far planes
  ពីកាមេរ៉ានៅលើ viewport របស់អ្នក ដែលអាចមិនមែនជា *XRCamera3D*។ អ្នកអាចពិនិត្យមើលកាមេរ៉ាបច្ចុប្បន្ន
  ដោយប្រើ ``get_viewport().get_camera_3d()``។

គាំងបន្ទាប់ពីជាប់គាំងរយៈពេល 2 វិនាទី (Crash after freezing for 2 seconds)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅលើ visionOS ប្រព័ន្ធប្រតិបត្តិការនឹងបិទកម្មវិធី CompositorServices ប្រសិនបើពួកវាជាប់គាំងលើសពី 2 វិនាទី (លើកលែងតែនៅលើ
frame ដំបូង)។

បច្ចុប្បន្ន Godot មិនគាំទ្រការផ្ទុក shaders នៅផ្ទៃខាងក្រោយដោយមិនធ្វើឱ្យ render thread ជាប់គាំងនោះទេ;
អ្នកអាចដោះស្រាយកំហុសនេះដោយផ្ទុក shaders ទាំងអស់របស់អ្នកជាមុននៅក្នុងឈុតដំបូងនៃ
ហ្គេម Godot របស់អ្នក។

.. attention::

    ដែនកំណត់ពេលវេលា 2 វិនាទីមិនអនុវត្តទេនៅពេលកម្មវិធីត្រូវបានភ្ជាប់ទៅ Xcode។ ដូច្នេះសូមប្រាកដថា
    អ្នកបានសាកល្បងហ្គេមរបស់អ្នកដោយមិនចាំបាច់បើកដំណើរការពី Xcode មុនពេលចែករំលែកវាជាមួយអ្នកដទៃ ជាពិសេស
    ប្រសិនបើវាមានរយៈពេលផ្ទុកយូរ។
