.. _doc_2d_coordinate_systems:

ប្រព័ន្ធកូអរដោនេ 2D និងការបម្លែង 2D
===================================

សេចក្តីផ្តើម
------------

នេះគឺជាទិដ្ឋភាពទូទៅលម្អិតអំពីប្រព័ន្ធកូអរដោនេ 2D និងការបម្លែង 2D ដែលមានស្រាប់នៅក្នុងម៉ាស៊ីនហ្គេម។
គោលគំនិតជាមូលដ្ឋានត្រូវបានគ្របដណ្តប់នៅក្នុង :ref:`doc_viewport_and_canvas_transforms`។

:ref:`Transform2D <class_Transform2D>` គឺជាម៉ាទ្រីសដែលបម្លែងកូអរដោនេពីប្រព័ន្ធកូអរដោនេមួយ
ទៅប្រព័ន្ធកូអរដោនេមួយទៀត។ ដើម្បីប្រើប្រាស់ពួកវា វាជាការល្អក្នុងការដឹងថាប្រព័ន្ធកូអរដោនេណាខ្លះ
ដែលមាននៅក្នុង Godot។ សម្រាប់ការយល់ដឹងកាន់តែស៊ីជម្រៅ មេរៀន :ref:`doc_matrices_and_transforms`
ផ្តល់នូវការយល់ដឹងអំពីមុខងារមូលដ្ឋានរបស់វា។

ប្រព័ន្ធកូអរដោនេ 2D របស់ Godot
-------------------------------

រូបភាពខាងក្រោមផ្តល់នូវទិដ្ឋភាពទូទៅនៃប្រព័ន្ធកូអរដោនេ 2D របស់ Godot និង node-transforms,
transform-functions និងមុខងារដែលទាក់ទងនឹងប្រព័ន្ធកូអរដោនេដែលមានស្រាប់។ នៅផ្នែកខាងឆ្វេង
គឺជាអេក្រង់ OS Window Manager ហើយនៅផ្នែកខាងស្តាំគឺជា :ref:`CanvasItems <class_CanvasItem>`។
ដើម្បីភាពសាមញ្ញ រូបភាពនេះមិនរួមបញ្ចូល :ref:`SubViewport <class_SubViewport>`,
:ref:`SubViewportContainer <class_SubViewportContainer>`, :ref:`ParallaxLayer<class_ParallaxLayer>`
និង :ref:`ParallaxBackground<class_ParallaxBackground>` ទេ ទោះបីជាពួកវាទាំងអស់ក៏មានឥទ្ធិពលលើការបម្លែងផងដែរ។

រូបភាពនេះផ្អែកលើមែកធាង node ដែលមានទម្រង់ដូចខាងក្រោម៖ ``Root Window (embed Windows)`` ⇒
``Window (don't embed Windows)`` ⇒ ``CanvasLayer`` ⇒ ``CanvasItem`` ⇒ ``CanvasItem`` ⇒
``CanvasItem``។ មានការរួមបញ្ចូលគ្នាដែលស្មុគស្មាញជាងនេះទៀត ដូចជា Window និង SubViewports
ដែលដាក់ជាន់គ្នាយ៉ាងជ្រៅ ប៉ុន្តែឧទាហរណ៍នេះមានបំណងផ្តល់នូវទិដ្ឋភាពទូទៅនៃវិធីសាស្ត្រជាទូទៅ។

.. image:: img/transforms_overview.webp
    :target: ../../_images/transforms_overview.webp

ចុចលើរូបភាពដើម្បីពង្រីក។

- **កូអរដោនេ Item (Item Coordinates)**
    នេះគឺជាប្រព័ន្ធកូអរដោនេមូលដ្ឋាន (local) របស់ :ref:`CanvasItem <class_CanvasItem>`។

- **កូអរដោនេ Parent Item (Parent Item Coordinates)**
    នេះគឺជាប្រព័ន្ធកូអរដោនេមូលដ្ឋានរបស់ *CanvasItem* មេ (parent)។ នៅពេលកំណត់ទីតាំង
    *CanvasItems* នៅក្នុង *Canvas* ជាធម្មតាពួកវាស្នងការបម្លែងពី *CanvasItems* មេរបស់ពួកវា។
    ករណីលើកលែងមួយគឺ
    :ref:`CanvasItems.top_level <class_CanvasItem_property_top_level>`។

- **កូអរដោនេ Canvas (Canvas Coordinates)**
    ដូចដែលបានរៀបរាប់នៅក្នុងមេរៀនមុន :ref:`doc_canvas_layers` មាន canvas ពីរប្រភេទ
    (*Viewport* canvas និង *CanvasLayer* canvas) ហើយទាំងពីរសុទ្ធតែមានប្រព័ន្ធកូអរដោនេ canvas។
    ទាំងនេះត្រូវបានគេហៅផងដែរថា world coordinates។ *Viewport* មួយអាចមាន *Canvases* ច្រើនដែលមានប្រព័ន្ធកូអរដោនេខុសៗគ្នា។

- **កូអរដោនេ Viewport (Viewport Coordinates)**
    នេះគឺជាប្រព័ន្ធកូអរដោនេរបស់ :ref:`Viewport <class_Viewport>`។

- **កូអរដោនេ Camera (Camera Coordinates)**
    នេះត្រូវបានប្រើប្រាស់តែនៅខាងក្នុងសម្រាប់មុខងារដូចជា 3D-camera ray projections ប៉ុណ្ណោះ។

- **កូអរដោនេ Embedder / កូអរដោនេអេក្រង់ (Embedder Coordinates / Screen Coordinates)**
    រាល់ *Viewport* (*Window* ឬ *SubViewport*) នៅក្នុង scene tree ត្រូវបានបង្កប់ (embedded) នៅក្នុង
    node ផ្សេងទៀត ឬនៅក្នុង OS Window Manager។ ចំណុចដើម (origin) នៃប្រព័ន្ធកូអរដោនេនេះគឺដូចគ្នាបេះបិទទៅនឹង
    ជ្រុងខាងលើផ្នែកខាងឆ្វេងនៃ *Window* ឬ *SubViewport* ហើយមាត្រដ្ឋានរបស់វាគឺជាមាត្រដ្ឋានរបស់ embedder ឬ
    OS Window Manager។

    ប្រសិនបើ embedder គឺជា OS Window Manager នោះពួកវាក៏ត្រូវបានគេហៅថា Screen Coordinates ផងដែរ។

- **កូអរដោនេ Embedder ដាច់ខាត / កូអរដោនេអេក្រង់ដាច់ខាត (Absolute Embedder Coordinates / Absolute Screen Coordinates)**
    ចំណុចដើមនៃប្រព័ន្ធកូអរដោនេនេះគឺជាជ្រុងខាងលើផ្នែកខាងឆ្វេងនៃ embedding node ឬអេក្រង់ OS
    Window Manager។ មាត្រដ្ឋានរបស់វាគឺជាមាត្រដ្ឋានរបស់ embedder ឬ OS Window Manager។

    ប្រសិនបើ embedder គឺជា OS Window Manager នោះពួកវាក៏ត្រូវបានគេហៅថា Absolute Screen
    Coordinates ផងដែរ។


ការបម្លែង Node (Node transforms)
--------------------------------

Node នីមួយៗដែលបានរៀបរាប់មានការបម្លែងមួយ ឬច្រើនដែលភ្ជាប់ជាមួយពួកវា ហើយការរួមបញ្ចូលគ្នានៃ
node ទាំងនេះបង្កើតឱ្យមានការបម្លែងរវាងប្រព័ន្ធកូអរដោនេផ្សេងៗគ្នា។ ដោយមានករណីលើកលែងមួយចំនួនតូច
ការបម្លែងទាំងនោះគឺជា :ref:`Transform2D <class_Transform2D>` ហើយបញ្ជីខាងក្រោមបង្ហាញពីព័ត៌មានលម្អិត និង
ឥទ្ធិពលនៃការបម្លែងនីមួយៗ។

- **ការបម្លែង CanvasItem (CanvasItem transform)**
    *CanvasItems* គឺជា *Control*-nodes ឬ *Node2D*-nodes។

    សម្រាប់ *Control* nodes ការបម្លែងនេះរួមមាន :ref:`position <class_Control_property_position>`
    ធៀបនឹងចំណុចដើមរបស់ node មេ និង :ref:`scale <class_Control_property_scale>` ព្រមទាំង
    :ref:`rotation <class_Control_property_rotation>` ជុំវិញ
    :ref:`pivot point <class_Control_property_pivot_offset>`។

    សម្រាប់ *Node2D* nodes :ref:`transform <class_Node2D_property_transform>` រួមមាន
    :ref:`position <class_Node2D_property_position>`, :ref:`rotation <class_Node2D_property_rotation>`,
    :ref:`scale <class_Node2D_property_scale>` និង :ref:`skew <class_Node2D_property_skew>`។

    ការបម្លែងនេះប៉ះពាល់ដល់ item ខ្លួនឯង ហើយជាធម្មតាក៏ប៉ះពាល់ដល់ child-*CanvasItems* ផងដែរ និងក្នុងករណី
    *SubViewportContainer* វាប៉ះពាល់ដល់ *SubViewport* ដែលនៅខាងក្នុង។

- **ការបម្លែង CanvasLayer (CanvasLayer transform)**
    :ref:`transform <class_CanvasLayer_property_transform>` របស់ *CanvasLayer* ប៉ះពាល់ដល់
    *CanvasItems* ទាំងអស់នៅក្នុង *CanvasLayer* នោះ។ វាមិនប៉ះពាល់ដល់ *CanvasLayers* ឬ *Windows* ផ្សេងទៀតនៅក្នុង
    *Viewport* របស់វាទេ។

- **ការបម្លែង CanvasLayer follow viewport (CanvasLayer follow viewport transform)**
    *follow viewport transform* គឺជាការបម្លែងដែលត្រូវបានគណនាដោយស្វ័យប្រវត្តិ ដែលផ្អែកលើ
    :ref:`canvas transform <class_Viewport_property_canvas_transform>` របស់ *Viewport* និង
    :ref:`follow viewport scale <class_CanvasLayer_property_follow_viewport_scale>` របស់ *CanvasLayer*
    ហើយអាចត្រូវបានប្រើ ប្រសិនបើ :ref:`enabled <class_CanvasLayer_property_follow_viewport_enabled>`
    ដើម្បីសម្រេចបាននូវបែបផែន pseudo-3D។ វាប៉ះពាល់ដល់ child nodes ដូចគ្នានឹង *CanvasLayer transform* ដែរ។

- **ការបម្លែង Viewport canvas (Viewport canvas transform)**
    :ref:`canvas transform <class_Viewport_property_canvas_transform>` ប៉ះពាល់ដល់
    *CanvasItems* ទាំងអស់នៅក្នុង default canvas របស់ *Viewport*។ វាក៏ប៉ះពាល់ដល់ *CanvasLayers* ដែលបានបើក
    follow viewport transform ផងដែរ។ :ref:`Camera2D <class_Camera2D>` សកម្មរបស់ *Viewport*
    ដំណើរការដោយផ្លាស់ប្តូរការបម្លែងនេះ។ វាមិនប៉ះពាល់ដល់ *Windows* ដែលបានបង្កប់នៅក្នុង *Viewport* នេះទេ។

- **ការបម្លែង Viewport global canvas (Viewport global canvas transform)**
    *Viewports* ក៏មាន :ref:`global canvas transform <class_Viewport_property_global_canvas_transform>` ផងដែរ។
    នេះគឺជាការបម្លែងមេ (master transform) ហើយប៉ះពាល់ដល់ការបម្លែង *Canvas Layer* និង *Window* ដែលបានបង្កប់ទាំងអស់។
    នេះត្រូវបានប្រើប្រាស់ជាចម្បងនៅក្នុង CanvasItem Editor របស់ Godot។

- **ការបម្លែង Viewport stretch (Viewport stretch transform)**
    ចុងក្រោយ *Viewports* មាន *stretch transform* ដែលត្រូវបានប្រើនៅពេលផ្លាស់ប្តូរទំហំ ឬពង្រីក/បង្រួម (stretching)
    viewport។ ការបម្លែងនេះត្រូវបានប្រើសម្រាប់ :ref:`Windows <class_Window>` ដូចដែលបានពិពណ៌នានៅក្នុង
    :ref:`doc_multiple_resolutions` ប៉ុន្តែក៏អាចត្រូវបានកំណត់ដោយដៃនៅលើ *SubViewports* តាមរយៈ
    :ref:`size <class_SubViewport_property_size>` និង
    :ref:`size_2d_override <class_SubViewport_property_size_2d_override>`។ តម្លៃ
    :ref:`translation <class_Transform2D_method_get_origin>`,
    :ref:`rotation <class_Transform2D_method_get_rotation>` និង
    :ref:`skew <class_Transform2D_method_get_skew>` របស់វាគឺជាតម្លៃលំនាំដើម ហើយវាអាចមានតែ
    :ref:`scale <class_Transform2D_method_get_scale>` ដែលមិនមែនជាតម្លៃលំនាំដើមប៉ុណ្ណោះ។

- **ការបម្លែង Window (Window transform)**
    ដើម្បីកំណត់មាត្រដ្ឋាន និងទីតាំងមាតិការបស់ *Window* ដូចដែលបានពិពណ៌នានៅក្នុង
    :ref:`doc_multiple_resolutions` រាល់ :ref:`Window <class_Window>` នីមួយៗមាន
    *window transform*។ ជាឧទាហរណ៍ វាទទួលខុសត្រូវចំពោះរបារពណ៌ខ្មៅនៅសងខាងនៃ *Window* ដើម្បីឱ្យ
    *Viewport* ត្រូវបានបង្ហាញជាមួយនឹងសមាមាត្រទំហំ (aspect ratio) ថេរ។

- **ទីតាំង Window (Window position)**
    រាល់ *Window* ក៏មាន :ref:`position <class_Window_property_position>` ដើម្បីពិពណ៌នាអំពី
    ទីតាំងរបស់វានៅក្នុង embedder របស់វាផងដែរ។ embedder អាចជា *Viewport* មួយផ្សេងទៀត ឬ OS Window Manager។

- **ការបម្លែង SubViewportContainer shrink (SubViewportContainer shrink transform)**
    :ref:`stretch <class_SubViewportContainer_property_stretch>` រួមជាមួយ
    :ref:`stretch_shrink <class_SubViewportContainer_property_stretch_shrink>` កំណត់សម្រាប់
    *SubViewportContainer* ថាតើ *SubViewport* ដែលនៅខាងក្នុងគួរតែត្រូវបានកំណត់មាត្រដ្ឋានឬអត់ និងដោយមេគុណចំនួនគត់ប៉ុន្មាន
    បើប្រៀបធៀបទៅនឹងទំហំរបស់ container។
