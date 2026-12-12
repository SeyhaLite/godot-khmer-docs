.. _doc_viewports:

ការប្រើប្រាស់ Viewports
=======================

សេចក្តីផ្តើម
-------------

សូមគិតថា :ref:`Viewport <class_Viewport>` គឺជាអេក្រង់មួយដែលហ្គេមត្រូវបានបញ្ចាំងទៅលើ។ ដើម្បីមើលឃើញហ្គេម យើងត្រូវមានផ្ទៃមួយសម្រាប់គូរវា។ ផ្ទៃនោះគឺជា Root Viewport។

.. image:: img/subviewportnode.webp

:ref:`SubViewports <class_SubViewport>` គឺជាប្រភេទមួយនៃ Viewport ដែលអាចបន្ថែមទៅក្នុងឈុត (scene) ដើម្បីឱ្យមានផ្ទៃច្រើនសម្រាប់គូរ។ នៅពេលយើងគូរទៅលើ SubViewport យើងហៅវាថាជា render target។ យើងអាចចូលប្រើមាតិការបស់ render target ដោយចូលប្រើ :ref:`texture <class_Viewport_method_get_texture>` ដែលត្រូវគ្នារបស់វា។
ដោយប្រើ SubViewport ជា render target យើងអាចបង្ហាញឈុតច្រើនក្នុងពេលដំណាលគ្នា ឬយើងអាចបង្ហាញទៅលើ :ref:`ViewportTexture <class_ViewportTexture>` ដែលត្រូវបានអនុវត្តទៅលើវត្ថុមួយក្នុងឈុត ឧទាហរណ៍ដូចជា skybox ដែលមានចលនា។

:ref:`SubViewports <class_SubViewport>` មានករណីប្រើប្រាស់ជាច្រើន រួមមាន៖

- ការបង្ហាញវត្ថុ 3D នៅក្នុងហ្គេម 2D
- ការបង្ហាញធាតុ 2D នៅក្នុងហ្គេម 3D
- ការបង្ហាញ texture ដែលមានចលនា (បត់បែនជាង :ref:`drawable textures <doc_drawable_textures>` ប៉ុន្តែប្រើធនធានច្រើនជាង)
- ការបង្កើត texture បែប procedural នៅពេលដំណើរការ (runtime)
- ការបង្ហាញកាមេរ៉ាច្រើនក្នុងឈុតតែមួយ

អ្វីដែលករណីប្រើប្រាស់ទាំងអស់នេះមានដូចគ្នា គឺអ្នកត្រូវបានផ្តល់សមត្ថភាពក្នុងការគូរវត្ថុទៅលើ texture ដូចជាវាជាអេក្រង់មួយផ្សេងទៀត ហើយបន្ទាប់មកអាចជ្រើសរើសអ្វីដែលត្រូវធ្វើជាមួយ texture លទ្ធផលនោះ។

ប្រភេទមួយទៀតនៃ Viewports នៅក្នុង Godot គឺ :ref:`Windows <class_Window>`។ ពួកវាអនុញ្ញាតឱ្យមាតិការបស់វាត្រូវបានបញ្ចាំងទៅលើបង្អួច (window)។ ខណៈពេលដែល Root Viewport គឺជា Window ពួកវាមានភាពបត់បែនតិចជាង។ ប្រសិនបើអ្នកចង់ប្រើ texture របស់ Viewport អ្នកនឹងត្រូវធ្វើការជាមួយ :ref:`SubViewports <class_SubViewport>` ស្ទើរតែគ្រប់ពេល។

ការបញ្ចូល (Input)
------------------

:ref:`Viewports <class_Viewport>` ក៏ទទួលខុសត្រូវចំពោះការបញ្ជូនព្រឹត្តិការណ៍បញ្ចូល (input events) ដែលត្រូវបានកែតម្រូវ និងធ្វើមាត្រដ្ឋានយ៉ាងត្រឹមត្រូវទៅកាន់ node កូនរបស់វាផងដែរ។ តាមលំនាំដើម :ref:`SubViewports <class_SubViewport>` មិនទទួលការបញ្ចូលដោយស្វ័យប្រវត្តិទេ លុះត្រាតែវាទទួលបានពី node មេផ្ទាល់របស់វាគឺ :ref:`SubViewportContainer <class_SubViewportContainer>`។ ក្នុងករណីនេះ ការបញ្ចូលអាចត្រូវបានបិទជាមួយលក្ខណៈសម្បត្តិ :ref:`Disable Input <class_Viewport_property_gui_disable_input>`។

.. image:: img/input.webp

សម្រាប់ព័ត៌មានបន្ថែមអំពីរបៀបដែល Godot ដោះស្រាយការបញ្ចូល សូមអាន :ref:`មេរៀនអំពី Input Event <doc_inputevent>`។

អ្នកស្តាប់ (Listener)
---------------------

Godot គាំទ្រសំឡេង 3D (ទាំងក្នុង node 2D និង 3D)។ ព័ត៌មានបន្ថែមអំពីរឿងនេះអាចរកបាននៅក្នុង :ref:`មេរៀនអំពី Audio Streams <doc_audio_streams>`។ ដើម្បីឱ្យសំឡេងប្រភេទនេះអាចស្តាប់ឮ :ref:`Viewport <class_Viewport>` ត្រូវតែបើកដំណើរការជា listener (សម្រាប់ 2D ឬ 3D)។
ប្រសិនបើអ្នកកំពុងប្រើ :ref:`SubViewport <class_SubViewport>` ដើម្បីបង្ហាញ :ref:`World3D <class_World3D>` ឬ :ref:`World2D <class_World2D>` របស់អ្នក កុំភ្លេចបើកដំណើរការវា!

កាមេរ៉ា (2D & 3D)
------------------

នៅពេលប្រើ :ref:`Camera3D <class_Camera3D>` ឬ :ref:`Camera2D <class_Camera2D>` វានឹងបង្ហាញនៅលើ :ref:`class_Viewport` មេដែលនៅជិតបំផុតជានិច្ច (ឆ្ពោះទៅកាន់ root)។
ឧទាហរណ៍ នៅក្នុងឋានានុក្រមខាងក្រោម៖

.. image:: img/cameras.webp

តាមលំនាំដើម SubViewports ប្រើ *ពិភពលោក (world)* ដូចគ្នានឹង root Viewport។ នេះមានន័យថាប្រសិនបើអ្នកមានកាមេរ៉ាច្រើនក្នុងពិភពលោកតែមួយ ពួកវាទាំងអស់នឹងបង្ហាញវត្ថុដូចគ្នា។ អ្នកអាចកែសម្រួលឥរិយាបថនេះដោយប្រើ :ref:`world <doc_viewports_worlds>` ដាច់ដោយឡែកសម្រាប់ SubViewport ដែលនឹងការពារវាមិនឱ្យបង្ហាញវត្ថុនៅក្នុងពិភពលោករបស់ root Viewport (និងច្រាសមកវិញ)។

ក្នុងឧទាហរណ៍ខាងលើ ``CameraA`` នឹងបង្ហាញនៅលើ Root :ref:`class_Viewport` ហើយវានឹងគូរ ``MeshA``។ ``CameraB`` នឹងត្រូវបានចាប់យកដោយ :ref:`class_SubViewport` រួមជាមួយ ``MeshB``។
ដោយសារ ``MeshB`` ជាផ្នែកមួយនៃឋានានុក្រមឈុត វានឹងនៅតែត្រូវបានគូរទៅលើ Root Viewport។ ស្រដៀងគ្នានេះដែរ ``MeshA`` នឹងអាចមើលឃើញពី SubViewport ព្រោះវាប្រើពិភពលោកដូចគ្នានឹង root Viewport។ ប្រសិនបើយើងធ្វើឱ្យ SubViewport ប្រើពិភពលោកផ្ទាល់ខ្លួនរបស់វា នោះ ``MeshA`` នឹងត្រូវបានលាក់នៅក្នុង SubViewport ហើយ ``MeshB`` នឹងត្រូវបានលាក់នៅក្នុង Root Viewport។

អាចមានកាមេរ៉ាសកម្មតែមួយប៉ុណ្ណោះក្នុងមួយ :ref:`Viewport <class_Viewport>` ដូច្នេះប្រសិនបើមានច្រើនជាងមួយ សូមប្រាកដថាកាមេរ៉ាដែលចង់បានមានលក្ខណៈសម្បត្តិ :ref:`current <class_Camera3D_property_current>` ត្រូវបានកំណត់ ឬធ្វើឱ្យវាក្លាយជាកាមេរ៉ាបច្ចុប្បន្នដោយហៅ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    camera.make_current()

 .. code-tab:: csharp

    camera.MakeCurrent();

តាមលំនាំដើម កាមេរ៉ានឹងបង្ហាញវត្ថុទាំងអស់នៅក្នុងពិភពលោករបស់វា។ ក្នុង 3D កាមេរ៉ាអាចប្រើលក្ខណៈសម្បត្តិ :ref:`cull_mask <class_Camera3D_property_cull_mask>` របស់វារួមផ្សំជាមួយលក្ខណៈសម្បត្តិ :ref:`layer <class_VisualInstance3D_property_layers>` របស់ :ref:`VisualInstance3D <class_VisualInstance3D>` ដើម្បីកំណត់ថាវត្ថុណាខ្លះត្រូវបានបង្ហាញ។

ការធ្វើមាត្រដ្ឋាន និងការទាញពង្រីក (Scale & stretching)
-------------------------------------------------------

:ref:`SubViewports <class_SubViewport>` មានលក្ខណៈសម្បត្តិ :ref:`size <class_SubViewport_property_size>` ដែលតំណាងឱ្យទំហំរបស់ SubViewport គិតជាភីកសែល។ សម្រាប់ SubViewports ដែលជាកូនរបស់ :ref:`SubViewportContainers <class_SubViewportContainer>` តម្លៃទាំងនេះត្រូវបានជំនួស (overridden) ប៉ុន្តែសម្រាប់ SubViewports ផ្សេងទៀតទាំងអស់ តម្លៃនេះកំណត់គុណភាពបង្ហាញ (resolution) របស់ពួកវា។

វាក៏អាចធ្វើមាត្រដ្ឋានមាតិកា 2D និងធ្វើឱ្យគុណភាពបង្ហាញរបស់ :ref:`SubViewport <class_SubViewport>` ខុសពីតម្លៃដែលបានបញ្ជាក់ក្នុងទំហំ ដោយហៅ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    sub_viewport.set_size_2d_override(Vector2i(width, height)) # Custom size for 2D.
    sub_viewport.set_size_2d_override_stretch(true) # Enable stretch for custom size.

 .. code-tab:: csharp

    subViewport.Size2DOverride = new Vector2I(width, height); // Custom size for 2D.
    subViewport.Size2DOverrideStretch = true; // Enable stretch for custom size.

សម្រាប់ព័ត៌មានអំពីការធ្វើមាត្រដ្ឋាន និងការទាញពង្រីកជាមួយ Root Viewport សូមចូលមើល :ref:`មេរៀនអំពី Multiple Resolutions <doc_multiple_resolutions>`។

.. _doc_viewports_worlds:

ពិភពលោក (Worlds)
------------------

សម្រាប់ 3D :ref:`Viewport <class_Viewport>` មួយនឹងមាន :ref:`World3D <class_World3D>`។ ជាទូទៅ នេះគឺជាសកលលោកដែលភ្ជាប់រូបវិទ្យា (physics) និងការបង្ហាញរូបភាព (rendering) ចូលគ្នា។
node ដែលផ្អែកលើ Node3D នឹងចុះឈ្មោះដោយប្រើ World3D របស់ Viewport ដែលនៅជិតបំផុត។
តាមលំនាំដើម Viewport ដែលទើបបង្កើតថ្មីមិនមាន World3D ទេ ប៉ុន្តែប្រើដូចគ្នានឹង Viewport មេរបស់វា។ Root Viewport តែងតែមាន World3D មួយ ដែលជាកន្លែងដែលវត្ថុត្រូវបានបង្ហាញទៅតាមលំនាំដើម។

:ref:`World3D <class_World3D>` អាចត្រូវបានកំណត់នៅក្នុង :ref:`Viewport <class_Viewport>` ដោយប្រើលក្ខណៈសម្បត្តិ :ref:`World 3D <class_Viewport_property_world_3d>` ដែលនឹងបំបែក node កូនទាំងអស់នៃ :ref:`Viewport <class_Viewport>` នេះ ហើយនឹងការពារពួកវាមិនឱ្យមានអន្តរកម្មជាមួយ World3D របស់ Viewport មេ។ នេះមានប្រយោជន៍ជាពិសេសក្នុងស្ថានភាពដែល ឧទាហរណ៍ អ្នកប្រហែលជាចង់បង្ហាញតួអង្គ 3D ដាច់ដោយឡែកដាក់ត្រួតលើហ្គេម (ដូចជានៅក្នុង StarCraft)។

ជាជំនួយសម្រាប់ស្ថានភាពដែលអ្នកចង់បង្កើត :ref:`Viewports <class_Viewport>` ដែលបង្ហាញវត្ថុតែមួយ ហើយមិនចង់បង្កើត :ref:`World3D <class_World3D>` នោះ Viewport មានជម្រើសក្នុងការប្រើ :ref:`Own World3D <class_Viewport_property_own_world_3d>` របស់វា។ នេះមានប្រយោជន៍នៅពេលអ្នកចង់បង្កើត (instantiate) តួអង្គ ឬវត្ថុ 3D នៅក្នុង :ref:`World2D <class_World2D>`។

សម្រាប់ 2D :ref:`Viewport <class_Viewport>` នីមួយៗតែងតែមាន :ref:`World2D <class_World2D>` ផ្ទាល់ខ្លួនរបស់វា។
នេះគ្រប់គ្រាន់ហើយក្នុងករណីភាគច្រើន ប៉ុន្តែក្នុងករណីដែលចង់ចែករំលែកពួកវា គេអាចធ្វើដូច្នេះបានដោយកំណត់ :ref:`world_2d <class_Viewport_property_world_2d>` នៅលើ Viewport តាមរយៈកូដ។

សម្រាប់ឧទាហរណ៍អំពីរបៀបដែលវាដំណើរការ សូមមើលគម្រោងសាកល្បង `3D in 2D <https://github.com/godotengine/godot-demo-projects/tree/master/viewport/3d_in_2d>`_ និង `2D in 3D <https://github.com/godotengine/godot-demo-projects/tree/master/viewport/2d_in_3d>`_ រៀងគ្នា។

ការចាប់យករូបភាព (Capture)
--------------------------

វាអាចស្នើសុំការចាប់យកមាតិការបស់ :ref:`Viewport <class_Viewport>` បាន។ សម្រាប់ Root Viewport នេះមានប្រសិទ្ធភាពដូចជាការថតអេក្រង់ (screen capture)។ នេះត្រូវបានធ្វើដោយប្រើកូដខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

   # Retrieve the captured Image using get_image().
   var img = get_viewport().get_texture().get_image()
   # Convert Image to ImageTexture.
   var tex = ImageTexture.create_from_image(img)
   # Set sprite texture.
   sprite.texture = tex

 .. code-tab:: csharp

    // Retrieve the captured Image using get_image().
    var img = GetViewport().GetTexture().GetImage();
    // Convert Image to ImageTexture.
    var tex = ImageTexture.CreateFromImage(img);
    // Set sprite texture.
    sprite.Texture = tex;

ប៉ុន្តែប្រសិនបើអ្នកប្រើវានៅក្នុង ``_ready()`` ឬពីស៊ុម (frame) ដំបូងនៃការចាប់ផ្តើម :ref:`Viewport <class_Viewport>` អ្នកនឹងទទួលបាន texture ទទេ ព្រោះមិនមានអ្វីត្រូវយកជា texture នៅឡើយទេ។ អ្នកអាចដោះស្រាយវាដោយប្រើ (ឧទាហរណ៍)៖

.. tabs::
 .. code-tab:: gdscript GDScript

   # Wait until the frame has finished before getting the texture.
   await RenderingServer.frame_post_draw
   # You can get the image after this.

 .. code-tab:: csharp

    // Wait until the frame has finished before getting the texture.
    await ToSignal(RenderingServer.Singleton, RenderingServer.SignalName.FramePostDraw);
    // You can get the image after this.

Viewport Container
------------------

ប្រសិនបើ :ref:`SubViewport <class_SubViewport>` គឺជាកូនរបស់ :ref:`SubViewportContainer <class_SubViewportContainer>` វានឹងក្លាយជាសកម្ម ហើយបង្ហាញអ្វីៗគ្រប់យ៉ាងដែលវាមាននៅខាងក្នុង។ ប្លង់មើលទៅដូចនេះ៖

.. image:: img/container.webp

:ref:`SubViewport <class_SubViewport>` នឹងគ្របដណ្តប់ផ្ទៃទាំងស្រុងនៃ :ref:`SubViewportContainer <class_SubViewportContainer>` មេរបស់វា ប្រសិនបើ :ref:`Stretch <class_SubViewportContainer_property_stretch>` ត្រូវបានកំណត់ជា ``true`` នៅក្នុង SubViewportContainer។

.. note::

    ទំហំរបស់ :ref:`SubViewportContainer <class_SubViewportContainer>` មិនអាចតូចជាងទំហំរបស់ :ref:`SubViewport <class_SubViewport>` បានទេ។

ការបង្ហាញរូបភាព (Rendering)
----------------------------

ដោយសារ :ref:`Viewport <class_Viewport>` គឺជាច្រកចូលទៅកាន់ផ្ទៃបង្ហាញរូបភាពមួយផ្សេងទៀត វាបង្ហាញលក្ខណៈសម្បត្តិបង្ហាញរូបភាពមួយចំនួនដែលអាចខុសពីការកំណត់គម្រោង (project settings)។ អ្នកអាចជ្រើសរើសប្រើកម្រិត :ref:`MSAA <class_Viewport_property_msaa_2d>` ខុសគ្នាសម្រាប់ Viewport នីមួយៗ។ ឥរិយាបថលំនាំដើមគឺ ``Disabled``។

ប្រសិនបើអ្នកដឹងថា :ref:`Viewport <class_Viewport>` នឹងត្រូវប្រើសម្រាប់តែ 2D ប៉ុណ្ណោះ អ្នកអាចបើក :ref:`Disable 3D <class_Viewport_property_disable_3d>`។ Godot នឹងកម្រិតរបៀបដែល Viewport ត្រូវបានគូរ។
ការបិទ 3D គឺលឿនជាងបន្តិច និងប្រើប្រាស់អង្គចងចាំតិចជាងបើធៀបនឹងការបើក 3D។ វាជាគំនិតល្អក្នុងការបិទ 3D ប្រសិនបើ viewport របស់អ្នកមិនបង្ហាញអ្វីជា 3D ទេ។

.. note::

    ប្រសិនបើអ្នកត្រូវការបង្ហាញស្រមោល 3D នៅក្នុង viewport សូមប្រាកដថាកំណត់លក្ខណៈសម្បត្តិ :ref:`positional_shadow_atlas_size <class_Viewport_property_positional_shadow_atlas_size>` របស់ viewport ទៅតម្លៃខ្ពស់ជាង ``0``។
    បើមិនដូច្នោះទេ ស្រមោលនឹងមិនត្រូវបានបង្ហាញទេ។ តាមលំនាំដើម ការកំណត់គម្រោងដែលត្រូវគ្នាត្រូវបានកំណត់ជា ``4096`` នៅលើវេទិកា desktop និង ``2048`` នៅលើវេទិកាទូរសព្ទចល័ត។

Godot ក៏ផ្តល់មធ្យោបាយនៃការប្ដូរតាមបំណងនូវរបៀបដែលអ្វីៗគ្រប់យ៉ាងត្រូវបានគូរនៅខាងក្នុង :ref:`Viewports <class_Viewport>` ដោយប្រើ :ref:`Debug Draw <class_Viewport_property_debug_draw>`។
Debug Draw អនុញ្ញាតឱ្យអ្នកបញ្ជាក់របៀបមួយដែលកំណត់ពីរបៀបដែល Viewport នឹងបង្ហាញវត្ថុដែលបានគូរនៅខាងក្នុងវា។ Debug Draw គឺ ``Disabled`` តាមលំនាំដើម។ ជម្រើសផ្សេងទៀតមួយចំនួនគឺ ``Unshaded``, ``Overdraw`` និង ``Wireframe``។ សម្រាប់បញ្ជីពេញលេញ សូមយោងទៅលើ :ref:`ឯកសារ Viewport <class_Viewport_property_debug_draw>`។

-  **Debug Draw = Disabled** (លំនាំដើម)៖ ឈុតត្រូវបានគូរជាធម្មតា។

  .. image:: img/default_scene.webp

-  **Debug Draw = Unshaded**៖ Unshaded គូរឈុតដោយមិនប្រើព័ត៌មានពន្លឺ ដូច្នេះវត្ថុទាំងអស់លេចឡើងមានពណ៌រាបស្មើតាមពណ៌ albedo របស់វា។

  .. image:: img/unshaded.webp

-  **Debug Draw = Overdraw**៖ Overdraw គូរ mesh ឱ្យថ្លាពាក់កណ្តាលជាមួយការលាយបន្ថែម (additive blend) ដូច្នេះអ្នកអាចមើលឃើញពីរបៀបដែល mesh ត្រួតលើគ្នា។

  .. image:: img/overdraw.webp

-  **Debug Draw = Wireframe**៖ Wireframe គូរឈុតដោយប្រើតែគែមនៃត្រីកោណនៅក្នុង mesh ប៉ុណ្ណោះ។

  .. image:: img/wireframe.webp

.. note::

    របៀប Debug Draw បច្ចុប្បន្ន **មិនត្រូវបាន** គាំទ្រនៅពេលប្រើវិធីសាស្ត្របង្ហាញរូបភាព Compatibility ទេ។ ពួកវានឹងលេចឡើងជារបៀបគូរធម្មតា។

Render target
-------------

នៅពេលបង្ហាញទៅលើ :ref:`SubViewport <class_SubViewport>` អ្វីដែលនៅខាងក្នុងនឹងមិនអាចមើលឃើញនៅក្នុងកម្មវិធីកែសម្រួលឈុត (scene editor) ទេ។ ដើម្បីបង្ហាញមាតិកា អ្នកត្រូវគូរ :ref:`ViewportTexture <class_ViewportTexture>` របស់ SubViewport នៅកន្លែងណាមួយ។
នេះអាចត្រូវបានស្នើសុំតាមរយៈកូដដោយប្រើ (ឧទាហរណ៍)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # This gives us the ViewportTexture.
    var tex = viewport.get_texture()
    sprite.texture = tex

 .. code-tab:: csharp

    // This gives us the ViewportTexture.
    var tex = viewport.GetTexture();
    sprite.Texture = tex;

ឬវាអាចត្រូវបានកំណត់នៅក្នុងកម្មវិធីកែសម្រួលដោយជ្រើសរើស "New ViewportTexture"

.. image:: img/texturemenu.webp

ហើយបន្ទាប់មកជ្រើសរើស :ref:`Viewport <class_Viewport>` ដែលអ្នកចង់ប្រើ។

.. image:: img/texturepath.webp

រាល់ស៊ុម (frame) texture របស់ :ref:`Viewport <class_Viewport>` ត្រូវបានសម្អាតចោលជាមួយពណ៌សម្អាតលំនាំដើម (ឬពណ៌ថ្លា ប្រសិនបើ :ref:`Transparent BG <class_Viewport_property_transparent_bg>` ត្រូវបានកំណត់ជា ``true``)។ នេះអាចត្រូវបានផ្លាស់ប្តូរដោយកំណត់ :ref:`Clear Mode <class_SubViewport_property_render_target_clear_mode>` ទៅជា ``Never`` ឬ ``Next Frame``។
ដូចឈ្មោះបញ្ជាក់អ៊ីចឹង Never មានន័យថា texture នឹងមិនត្រូវបានសម្អាតឡើយ ខណៈពេលដែល Next Frame នឹងសម្អាត texture នៅលើស៊ុមបន្ទាប់ ហើយបន្ទាប់មកកំណត់ខ្លួនវាទៅជា Never។

តាមលំនាំដើម ការបង្ហាញឡើងវិញនៃ :ref:`SubViewport <class_SubViewport>` កើតឡើងនៅពេលដែល :ref:`ViewportTexture <class_ViewportTexture>` របស់វាត្រូវបានគូរនៅក្នុងស៊ុមមួយ។ ប្រសិនបើមើលឃើញ វានឹងត្រូវបានបង្ហាញ បើមិនដូច្នោះទេ វានឹងមិនត្រូវបានបង្ហាញឡើយ។ ឥរិយាបថនេះអាចត្រូវបានផ្លាស់ប្តូរដោយកំណត់ :ref:`Update Mode <class_SubViewport_property_render_target_update_mode>` ទៅជា ``Never``, ``Once``, ``Always`` ឬ ``When Parent Visible``។
Never និង Always នឹងមិនបង្ហាញឡើងវិញ ឬបង្ហាញឡើងវិញជានិច្ច រៀងគ្នា។ Once នឹងបង្ហាញឡើងវិញនៅស៊ុមបន្ទាប់ ហើយប្តូរទៅជា Never នៅពេលក្រោយ។ នេះអាចត្រូវបានប្រើដើម្បីធ្វើបច្ចុប្បន្នភាព Viewport ដោយដៃ។
ភាពបត់បែននេះអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់បង្ហាញរូបភាពម្តង ហើយបន្ទាប់មកប្រើ texture ដោយមិនចាំបាច់ចំណាយធនធានបង្ហាញរាល់ស៊ុម។

.. note::

    សូមប្រាកដថាបានពិនិត្យមើលគម្រោងសាកល្បង Viewport។ ពួកវាមាននៅក្នុងថត viewport នៃបណ្ណសារគម្រោងសាកល្បង ឬនៅ
    https://github.com/godotengine/godot-demo-projects/tree/master/viewport ។
