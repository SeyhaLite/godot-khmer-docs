.. _doc_your_first_canvasitem_shader:

Shader 2D ដំបូងរបស់អ្នក
========================

សេចក្តីផ្តើម
------------

Shaders គឺជាកម្មវិធីពិសេសដែលដំណើរការនៅលើ GPU ហើយត្រូវបានប្រើសម្រាប់ការ render ក្រាហ្វិក។ ការ render ទំនើបទាំងអស់ត្រូវបានធ្វើឡើងដោយប្រើ shaders។ សម្រាប់ការពិពណ៌នាលម្អិតបន្ថែមអំពីអ្វីទៅជា shaders សូមមើល :ref:`តើ shaders ជាអ្វី <doc_introduction_to_shaders>`។

មេរៀននេះនឹងផ្តោតលើទិដ្ឋភាពជាក់ស្តែងនៃការសរសេរកម្មវិធី shader ដោយណែនាំអ្នកអំពីដំណើរការសរសេរ shader ជាមួយនឹងអនុគមន៍ vertex និង fragment ទាំងពីរ។ មេរៀននេះគឺសំដៅទៅលើអ្នកចាប់ផ្តើមដំបូងបំផុតជាមួយ shaders។

.. note:: ប្រសិនបើអ្នកមានបទពិសោធន៍សរសេរ shaders រួចហើយ ហើយគ្រាន់តែកំពុងស្វែងរកទិដ្ឋភាពទូទៅអំពីរបៀបដែល shaders ដំណើរការនៅក្នុង Godot សូមមើល :ref:`Shading Reference <toc-shading-reference>`។

ការរៀបចំ (Setup)
----------------

:ref:`CanvasItem shaders <doc_canvas_item_shader>` ត្រូវបានប្រើដើម្បីគូរវត្ថុ 2D ទាំងអស់នៅក្នុង Godot ខណៈដែល :ref:`Spatial <doc_spatial_shader>` shaders ត្រូវបានប្រើដើម្បីគូរវត្ថុ 3D ទាំងអស់។

ដើម្បីប្រើ shader វាត្រូវតែភ្ជាប់នៅខាងក្នុង :ref:`Material <class_Material>` ដែលត្រូវភ្ជាប់ទៅនឹងវត្ថុមួយ។ Materials គឺជាប្រភេទនៃ :ref:`Resource <doc_resources>`។ ដើម្បីគូរវត្ថុច្រើនដោយប្រើ material ដូចគ្នា material ត្រូវតែភ្ជាប់ទៅនឹងវត្ថុនីមួយៗ។

វត្ថុទាំងអស់ដែលកើតចេញពី :ref:`CanvasItem <class_CanvasItem>` មានលក្ខណៈសម្បត្តិ material។ នេះរួមបញ្ចូលទាំង :ref:`GUI elements <class_Control>`, :ref:`Sprite2Ds <class_Sprite2D>`, :ref:`TileMapLayers <class_TileMapLayer>`, :ref:`MeshInstance2Ds <class_MeshInstance2D>` ទាំងអស់ ។ល។ ពួកវាក៏មានជម្រើសដើម្បីទទួលមរតក material របស់ parent របស់ពួកវាផងដែរ។ នេះអាចមានប្រយោជន៍ប្រសិនបើអ្នកមាន nodes មួយចំនួនធំដែលអ្នកចង់ឱ្យប្រើ material ដូចគ្នា។

ដើម្បីចាប់ផ្តើម បង្កើត node Sprite2D មួយ។ :ref:`អ្នកអាចប្រើ CanvasItem ណាមួយក៏បាន <doc_custom_drawing_in_2d>` ដរាបណាវាកំពុងគូរទៅកាន់ canvas ដូច្នេះសម្រាប់មេរៀននេះ យើងនឹងប្រើ Sprite2D ព្រោះវាជា CanvasItem ដែលងាយស្រួលបំផុតដើម្បីចាប់ផ្តើមគូរជាមួយ។

នៅក្នុង Inspector សូមចុចនៅជាប់នឹង "Texture" កន្លែងដែលសរសេរថា "[empty]" ហើយជ្រើសរើស "Load" បន្ទាប់មកជ្រើសរើស "icon.svg"។ សម្រាប់គម្រោងថ្មី នេះគឺជារូបតំណាង Godot។ ឥឡូវនេះអ្នកគួរតែឃើញរូបតំណាងនៅក្នុង viewport។

បន្ទាប់មក មើលចុះក្រោមនៅក្នុង Inspector ក្រោមផ្នែក CanvasItem ចុចនៅជាប់នឹង "Material" ហើយជ្រើសរើស "New ShaderMaterial"។ នេះបង្កើតធនធាន Material ថ្មីមួយ។ ចុចលើរូបស្វ៊ែរដែលលេចឡើង។ បច្ចុប្បន្ន Godot មិនដឹងថាតើអ្នកកំពុងសរសេរ CanvasItem Shader ឬ Spatial Shader នោះទេ ហើយវាមើលជាមុន (preview) នូវលទ្ធផលនៃ spatial shaders។ ដូច្នេះអ្វីដែលអ្នកកំពុងឃើញគឺជាលទ្ធផលនៃ Spatial Shader លំនាំដើម។

.. note::
  Materials ដែលទទួលមរតកពីធនធាន :ref:`class_Material` ដូចជា :ref:`class_StandardMaterial3D` និង :ref:`class_ParticleProcessMaterial` អាចត្រូវបានបំប្លែងទៅជា :ref:`class_ShaderMaterial` ហើយលក្ខណៈសម្បត្តិដែលមានស្រាប់របស់ពួកវានឹងត្រូវបានបំប្លែងទៅជា text shader ដែលភ្ជាប់មកជាមួយ។ ដើម្បីធ្វើដូច្នេះ សូមចុចកណ្តុរស្តាំលើ material នៅក្នុង FileSystem dock ហើយជ្រើសរើស **Convert to ShaderMaterial**។ អ្នកក៏អាចធ្វើដូច្នេះបានដោយចុចកណ្តុរស្តាំលើលក្ខណៈសម្បត្តិណាមួយដែលផ្ទុកឯកសារយោងទៅ material នៅក្នុង inspector។

ចុចនៅជាប់នឹង "Shader" ហើយជ្រើសរើស "New Shader"។ ជាចុងក្រោយ ចុចលើ shader ដែលអ្នកទើបតែបង្កើត ហើយ shader editor នឹងបើកឡើង។ ឥឡូវនេះអ្នករួចរាល់ដើម្បីចាប់ផ្តើមសរសេរ shader ដំបូងរបស់អ្នកហើយ។

CanvasItem shader ដំបូងរបស់អ្នក
-------------------------------

នៅក្នុង Godot, shaders ទាំងអស់ចាប់ផ្តើមដោយបន្ទាត់មួយដែលបញ្ជាក់ពីប្រភេទនៃ shader របស់ពួកវា។ វាប្រើទម្រង់ដូចខាងក្រោម៖

.. code-block:: glsl

  shader_type canvas_item;

ដោយសារយើងកំពុងសរសេរ CanvasItem shader យើងបញ្ជាក់ ``canvas_item`` នៅក្នុងបន្ទាត់ដំបូង។ កូដរបស់យើងទាំងអស់នឹងស្ថិតនៅខាងក្រោមការប្រកាសនេះ។

បន្ទាត់នេះប្រាប់ម៉ាស៊ីនហ្គេមនូវអថេរភ្ជាប់មកជាមួយ និងមុខងារណាខ្លះដែលត្រូវផ្តល់ឱ្យអ្នក។

នៅក្នុង Godot អ្នកអាច override អនុគមន៍បីដើម្បីគ្រប់គ្រងរបៀបដែល shader ដំណើរការ; ``vertex``, ``fragment``, និង ``light``។ មេរៀននេះនឹងណែនាំអ្នកអំពីការសរសេរ shader ជាមួយនឹងអនុគមន៍ vertex និង fragment ទាំងពីរ។ អនុគមន៍ light មានភាពស្មុគស្មាញជាងអនុគមន៍ vertex និង fragment គួរឱ្យកត់សម្គាល់ ដូច្នេះនឹងមិនត្រូវបានគ្របដណ្តប់នៅទីនេះទេ។

អនុគមន៍ fragment ដំបូងរបស់អ្នក
-------------------------------

អនុគមន៍ fragment ដំណើរការសម្រាប់រាល់ pixel នៅក្នុង Sprite2D ហើយកំណត់ថាតើ pixel នោះគួរតែមានពណ៌អ្វី។

ពួកវាត្រូវបានកំណត់ចំពោះ pixels ដែលគ្របដណ្តប់ដោយ Sprite2D មានន័យថាអ្នកមិនអាចប្រើវាដើម្បីឧទាហរណ៍ បង្កើតគែមជុំវិញ (outline) Sprite2D បានទេ។

អនុគមន៍ fragment មូលដ្ឋានបំផុតមិនធ្វើអ្វីក្រៅពីកំណត់ពណ៌តែមួយទៅឱ្យរាល់ pixel ឡើយ។

យើងធ្វើដូច្នេះដោយសរសេរ ``vec4`` ទៅកាន់អថេរភ្ជាប់មកជាមួយ ``COLOR``។ ``vec4`` គឺជាទម្រង់ខ្លីសម្រាប់ការបង្កើត vector ដែលមានលេខ 4។ សម្រាប់ព័ត៌មានបន្ថែមអំពី vectors សូមមើល :ref:`មេរៀន Vector math <doc_vector_math>`។ ``COLOR`` គឺជាអថេរ input ទៅកាន់អនុគមន៍ fragment ផង និងជាលទ្ធផលចុងក្រោយពីវាផងដែរ។

.. code-block:: glsl

  void fragment(){
    COLOR = vec4(0.4, 0.6, 0.9, 1.0);
  }

.. image:: img/blue-box.png

សូមអបអរសាទរ! អ្នកបានធ្វើរួចរាល់ហើយ។ អ្នកបានសរសេរ shader ដំបូងរបស់អ្នកនៅក្នុង Godot ដោយជោគជ័យ។

ឥឡូវនេះចូរយើងធ្វើឱ្យអ្វីៗកាន់តែស្មុគស្មាញបន្តិច។

មាន inputs ជាច្រើនទៅកាន់អនុគមន៍ fragment ដែលអ្នកអាចប្រើសម្រាប់គណនា ``COLOR``។ ``UV`` គឺជាផ្នែកមួយនៃពួកវា។ កូអរដោនេ UV ត្រូវបានបញ្ជាក់នៅក្នុង Sprite2D របស់អ្នក (ដោយអ្នកមិនដឹងខ្លួន!) ហើយពួកវាប្រាប់ shader ពីកន្លែងដែលត្រូវអានពី textures សម្រាប់ផ្នែកនីមួយៗនៃ mesh។

នៅក្នុងអនុគមន៍ fragment អ្នកអាចអានបានតែពី ``UV`` ប៉ុណ្ណោះ ប៉ុន្តែអ្នកអាចប្រើវានៅក្នុងអនុគមន៍ផ្សេងទៀត ឬដើម្បីកំណត់តម្លៃទៅ ``COLOR`` ដោយផ្ទាល់។

``UV`` ប្រែប្រួលចន្លោះពី 0-1 ពីឆ្វេងទៅស្តាំ និងពីលើចុះក្រោម។

.. image:: img/iconuv.png

.. code-block:: glsl

  void fragment() {
    COLOR = vec4(UV, 0.5, 1.0);
  }

.. image:: img/UV.png

ការប្រើប្រាស់ ``TEXTURE`` ដែលភ្ជាប់មកជាមួយ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍ fragment លំនាំដើមអានពី texture នៃ Sprite2D ដែលបានកំណត់ ហើយបង្ហាញវា។

នៅពេលអ្នកចង់កែតម្រូវពណ៌នៅក្នុង Sprite2D អ្នកអាចកែតម្រូវពណ៌ពី texture ដោយដៃដូចនៅក្នុងកូដខាងក្រោម។

.. code-block:: glsl

  void fragment(){
    // This shader will result in a blue-tinted icon
    COLOR.b = 1.0;
  }

Nodes មួយចំនួន ដូចជា Sprite2Ds មានអថេរ texture ជាក់លាក់មួយដែលអាចចូលប្រើបាននៅក្នុង shader ដោយប្រើ ``TEXTURE``។ ប្រសិនបើអ្នកចង់ប្រើ texture របស់ Sprite2D ដើម្បីផ្សំជាមួយពណ៌ផ្សេងទៀត អ្នកអាចប្រើ ``UV`` ជាមួយអនុគមន៍ ``texture`` ដើម្បីចូលប្រើអថេរនេះ។ ប្រើពួកវាដើម្បីគូរ Sprite2D ឡើងវិញជាមួយ texture។

.. code-block:: glsl

  void fragment(){
    COLOR = texture(TEXTURE, UV); // Read from texture again.
    COLOR.b = 1.0; //set blue channel to 1.0
  }

.. image:: img/blue-tex.png

Uniform input
~~~~~~~~~~~~~

Uniform input ត្រូវបានប្រើដើម្បីបញ្ជូនទិន្នន័យទៅក្នុង shader ដែលនឹងដូចគ្នានៅទូទាំង shader ទាំងមូល។

អ្នកអាចប្រើ uniforms ដោយកំណត់ពួកវានៅផ្នែកខាងលើនៃ shader របស់អ្នកដូចនេះ៖

.. code-block:: glsl

  uniform float size;

សម្រាប់ព័ត៌មានបន្ថែមអំពីការប្រើប្រាស់ សូមមើល :ref:`ឯកសារ Shading Language <doc_shading_language>`។

បន្ថែម uniform មួយដើម្បីផ្លាស់ប្តូរបរិមាណពណ៌ខៀវនៅក្នុង Sprite2D របស់យើង។

.. code-block:: glsl

  uniform float blue = 1.0; // you can assign a default value to uniforms

  void fragment(){
    COLOR = texture(TEXTURE, UV); // Read from texture
    COLOR.b = blue;
  }

ឥឡូវនេះអ្នកអាចផ្លាស់ប្តូរបរិមាណពណ៌ខៀវនៅក្នុង Sprite2D ពី editor បាន។ មើលត្រឡប់ទៅ Inspector នៅខាងក្រោមកន្លែងដែលអ្នកបានបង្កើត shader របស់អ្នក។ អ្នកគួរតែឃើញផ្នែកមួយដែលមានឈ្មោះថា "Shader Param"។ បើកផ្នែកនោះ ហើយអ្នកនឹងឃើញ uniform ដែលអ្នកទើបតែប្រកាស។ ប្រសិនបើអ្នកផ្លាស់ប្តូរតម្លៃនៅក្នុង editor វានឹងសរសេរជាន់លើតម្លៃលំនាំដើមដែលអ្នកបានផ្តល់នៅក្នុង shader។

ការធ្វើអន្តរកម្មជាមួយ shaders ពីកូដ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចផ្លាស់ប្តូរ uniforms ពីកូដដោយប្រើអនុគមន៍ ``set_shader_parameter()`` ដែលត្រូវបានហៅនៅលើធនធាន material របស់ node។ ជាមួយ node Sprite2D កូដខាងក្រោមអាចត្រូវបានប្រើដើម្បីកំណត់ uniform ``blue``។

.. tabs::

 .. code-tab:: gdscript

  var blue_value = 1.0
  material.set_shader_parameter("blue", blue_value)

 .. code-tab:: csharp

  var blueValue = 1.0;
  ((ShaderMaterial)Material).SetShaderParameter("blue", blueValue);

សូមកត់សម្គាល់ថាឈ្មោះនៃ uniform គឺជា string។ String ត្រូវតែត្រូវគ្នាបេះបិទនឹងរបៀបដែលវាត្រូវបានសរសេរនៅក្នុង shader រួមទាំងអក្ខរាវិរុទ្ធ និងអក្សរធំ/តូច។

អនុគមន៍ vertex ដំបូងរបស់អ្នក
----------------------------

ឥឡូវនេះយើងមានអនុគមន៍ fragment ហើយ ចូរយើងសរសេរអនុគមន៍ vertex មួយ។

ប្រើអនុគមន៍ vertex ដើម្បីគណនាកន្លែងដែល vertex នីមួយៗគួរតែស្ថិតនៅលើអេក្រង់។

អថេរសំខាន់បំផុតនៅក្នុងអនុគមន៍ vertex គឺ ``VERTEX``។ ដំបូងឡើយ វាបញ្ជាក់កូអរដោនេ vertex នៅក្នុងម៉ូដែលរបស់អ្នក ប៉ុន្តែអ្នកក៏សរសេរទៅកាន់វាដើម្បីកំណត់កន្លែងដែលត្រូវគូរ vertices ទាំងនោះពិតប្រាកដ។ ``VERTEX`` គឺជា ``vec2`` ដែលដំបូងឡើយត្រូវបានបង្ហាញនៅក្នុង local-space (ពោលគឺមិនធៀបនឹងកាមេរ៉ា viewport ឬ parent nodes ទេ)។

អ្នកអាចរំកិល vertices ដោយបូកដោយផ្ទាល់ទៅ ``VERTEX``។

.. code-block:: glsl

  void vertex() {
    VERTEX += vec2(10.0, 0.0);
  }

រួមបញ្ចូលគ្នាជាមួយអថេរភ្ជាប់មកជាមួយ ``TIME`` នេះអាចត្រូវបានប្រើសម្រាប់ចលនាមូលដ្ឋាន (basic animation)។

.. code-block:: glsl

  void vertex() {
    // Animate Sprite2D moving in big circle around its location
    VERTEX += vec2(cos(TIME)*100.0, sin(TIME)*100.0);
  }

សេចក្តីសន្និដ្ឋាន
-----------------

ជាស្នូលរបស់វា shaders ធ្វើអ្វីដែលអ្នកបានឃើញរហូតមកដល់ពេលនេះ ពោលគឺពួកវាគណនា ``VERTEX`` និង ``COLOR``។ វាអាស្រ័យលើអ្នកក្នុងការគិតរកយុទ្ធសាស្ត្រគណិតវិទ្យាស្មុគស្មាញបន្ថែមទៀតសម្រាប់ការកំណត់តម្លៃទៅឱ្យអថេរទាំងនោះ។

សម្រាប់ការបំផុសគំនិត សូមមើលមេរៀន shader កម្រិតខ្ពស់មួយចំនួន ហើយមើលគេហទំព័រផ្សេងទៀតដូចជា `Shadertoy <https://www.shadertoy.com/results?query=&sort=popular&from=10&num=4>`_ និង `The Book of Shaders <https://thebookofshaders.com>`_។
