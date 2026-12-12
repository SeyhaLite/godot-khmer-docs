.. _doc_your_first_spatial_shader:

Shader 3D ដំបូងរបស់អ្នក
========================

អ្នកបានសម្រេចចិត្តចាប់ផ្តើមសរសេរ Spatial shader ផ្ទាល់ខ្លួនរបស់អ្នក។ ប្រហែលជាអ្នកបានឃើញល្បិចដ៏ឡូយមួយតាមអ៊ីនធឺណិតដែលត្រូវបានធ្វើឡើងដោយប្រើ shaders ឬអ្នកបានរកឃើញថា :ref:`StandardMaterial3D <class_StandardMaterial3D>` មិនទាន់បំពេញតម្រូវការរបស់អ្នកបានពេញលេញ។ ទោះក្នុងករណីណាក៏ដោយ អ្នកបានសម្រេចចិត្តសរសេរដោយខ្លួនឯង ហើយឥឡូវនេះអ្នកត្រូវស្វែងយល់ថាតើត្រូវចាប់ផ្តើមពីណា។

មេរៀននេះនឹងពន្យល់ពីរបៀបសរសេរ Spatial shader ហើយនឹងគ្របដណ្តប់លើប្រធានបទច្រើនជាងមេរៀន :ref:`CanvasItem <doc_your_first_canvasitem_shader>`។

Spatial shaders មានមុខងារភ្ជាប់មកជាមួយច្រើនជាង CanvasItem shaders។ ការរំពឹងទុកជាមួយ spatial shaders គឺថា Godot បានផ្តល់មុខងារសម្រាប់ករណីប្រើប្រាស់ទូទៅរួចហើយ ហើយអ្វីដែលអ្នកប្រើប្រាស់ត្រូវធ្វើនៅក្នុង shader គឺកំណត់ប៉ារ៉ាម៉ែត្រឱ្យបានត្រឹមត្រូវ។ នេះជាការពិតជាពិសេសសម្រាប់លំហូរការងារ PBR (physically based rendering)។

នេះគឺជាមេរៀនដែលមានពីរផ្នែក។ នៅក្នុងផ្នែកទីមួយនេះ យើងនឹងបង្កើតដី (terrain) ដោយប្រើ vertex displacement ពី heightmap នៅក្នុងអនុគមន៍ vertex។ នៅក្នុង :ref:`ផ្នែកទីពីរ <doc_your_second_spatial_shader>` យើងនឹងយកគោលគំនិតពីមេរៀននេះ ហើយរៀបចំ materials ផ្ទាល់ខ្លួននៅក្នុង fragment shader ដោយសរសេរ shader ទឹកសមុទ្រ។

.. note:: មេរៀននេះសន្មត់ថាអ្នកមានចំណេះដឹងមូលដ្ឋានខ្លះៗអំពី shader ដូចជាប្រភេទទិន្នន័យ (``vec2``, ``float``, ``sampler2D``) និងអនុគមន៍។ ប្រសិនបើអ្នកមិនទាន់ស៊ាំជាមួយគោលគំនិតទាំងនេះទេ វាជាការល្អបំផុតក្នុងការទទួលបានការណែនាំដ៏ទន់ភ្លន់ពី `The Book of Shaders <https://thebookofshaders.com>`_ មុនពេលបញ្ចប់មេរៀននេះ។

កន្លែងដែលត្រូវផ្តល់ material របស់ខ្ញុំ
---------------------------------------

នៅក្នុង 3D វត្ថុត្រូវបានគូរដោយប្រើ :ref:`Meshes <class_Mesh>`។ Meshes គឺជាប្រភេទធនធានដែលរក្សាទុក geometry (រូបរាងនៃវត្ថុរបស់អ្នក) និង materials (ពណ៌ និងរបៀបដែលវត្ថុមានប្រតិកម្មទៅនឹងពន្លឺ) នៅក្នុងឯកតាដែលហៅថា "surfaces"។ Mesh មួយអាចមាន surfaces ច្រើន ឬមានតែមួយ។ ជាធម្មតា អ្នកនឹងនាំចូល mesh ពីកម្មវិធីផ្សេងទៀត (ឧទាហរណ៍ Blender)។ ប៉ុន្តែ Godot ក៏មាន :ref:`PrimitiveMeshes <class_primitivemesh>` មួយចំនួនដែលអនុញ្ញាតឱ្យអ្នកបន្ថែម geometry មូលដ្ឋានទៅកាន់ឈុតឆាកដោយមិនចាំបាច់នាំចូល Meshes ដែរ។

មានប្រភេទ node ជាច្រើនដែលអ្នកអាចប្រើដើម្បីគូរ mesh។ ប្រភេទសំខាន់គឺ :ref:`MeshInstance3D <class_MeshInstance3D>` ប៉ុន្តែអ្នកក៏អាចប្រើ :ref:`GPUParticles3D <class_GPUParticles3D>`, :ref:`MultiMeshes <class_MultiMesh>` (ជាមួយ :ref:`MultiMeshInstance3D <class_MultiMeshInstance3D>`) ឬផ្សេងទៀត។

ជាធម្មតា material ត្រូវបានផ្សារភ្ជាប់ជាមួយ surface ដែលបានផ្តល់ឱ្យនៅក្នុង mesh ប៉ុន្តែ nodes មួយចំនួន ដូចជា MeshInstance3D អនុញ្ញាតឱ្យអ្នក override material សម្រាប់ surface ជាក់លាក់មួយ ឬសម្រាប់ surfaces ទាំងអស់។

ប្រសិនបើអ្នកកំណត់ material នៅលើ surface ឬ mesh ខ្លួនឯង នោះ MeshInstance3Ds ទាំងអស់ដែលចែករំលែក mesh នោះនឹងចែករំលែក material នោះ។ ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកចង់ប្រើ mesh ដូចគ្នាឡើងវិញនៅទូទាំង mesh instances ច្រើន ប៉ុន្តែមាន materials ខុសៗគ្នាសម្រាប់ instance នីមួយៗ នោះអ្នកគួរតែកំណត់ material នៅលើ MeshInstance3D។

សម្រាប់មេរៀននេះ យើងនឹងកំណត់ material របស់យើងនៅលើ mesh ខ្លួនឯង ជាជាងប្រើប្រាស់សមត្ថភាពរបស់ MeshInstance3D ក្នុងការ override materials។

ការរៀបចំ (Setting up)
-----------------------

បន្ថែម node :ref:`MeshInstance3D <class_MeshInstance3D>` ថ្មីមួយទៅកាន់ឈុតឆាករបស់អ្នក។

នៅក្នុងផ្ទាំង inspector កំណត់លក្ខណៈសម្បត្តិ **Mesh** របស់ MeshInstance3D ទៅជាធនធាន :ref:`PlaneMesh <class_planemesh>` ថ្មីមួយ ដោយចុចលើ ``<empty>`` ហើយជ្រើសរើស **New PlaneMesh**។ បន្ទាប់មកពង្រីកធនធានដោយចុចលើរូបភាពនៃ plane ដែលលេចឡើង។

វានឹងបន្ថែម plane មួយទៅកាន់ឈុតឆាករបស់យើង។

បន្ទាប់មក នៅក្នុង viewport ចុចនៅជ្រុងខាងលើខាងឆ្វេងលើប៊ូតុង **Perspective**។ នៅក្នុងម៉ឺនុយដែលលេចឡើង សូមជ្រើសរើស **Display Wireframe**។

នេះនឹងអនុញ្ញាតឱ្យអ្នកមើលឃើញត្រីកោណដែលបង្កើតជា plane។

.. image:: img/plane.webp

ឥឡូវនេះកំណត់ **Subdivide Width** និង **Subdivide Depth** នៃ :ref:`PlaneMesh <class_planemesh>` ទៅ ``32``។

.. image:: img/plane-sub-set.webp

អ្នកអាចឃើញថាឥឡូវនេះមានត្រីកោណច្រើនទៀតនៅក្នុង :ref:`MeshInstance3D<class_MeshInstance3D>`។ នេះនឹងផ្តល់ឱ្យយើងនូវ vertices កាន់តែច្រើនដើម្បីធ្វើការជាមួយ ហើយដូច្នេះអនុញ្ញាតឱ្យយើងបន្ថែមព័ត៌មានលម្អិតបន្ថែមទៀត។

.. image:: img/plane-sub.webp

:ref:`PrimitiveMeshes <class_primitivemesh>` ដូចជា PlaneMesh មានតែ surface មួយប៉ុណ្ណោះ ដូច្នេះជំនួសឱ្យ array នៃ materials មានតែមួយគត់។ កំណត់ **Material** ទៅជា ShaderMaterial ថ្មី បន្ទាប់មកពង្រីក material ដោយចុចលើរូបស្វ៊ែរដែលលេចឡើង។

.. note::
  Materials ដែលទទួលមរតកពីធនធាន :ref:`class_Material` ដូចជា :ref:`class_StandardMaterial3D` និង :ref:`class_ParticleProcessMaterial` អាចត្រូវបានបំប្លែងទៅជា :ref:`class_ShaderMaterial` ហើយលក្ខណៈសម្បត្តិដែលមានស្រាប់របស់ពួកវានឹងត្រូវបានបំប្លែងទៅជា text shader ដែលភ្ជាប់មកជាមួយ។ ដើម្បីធ្វើដូច្នេះ សូមចុចកណ្តុរស្តាំលើ material នៅក្នុង FileSystem dock ហើយជ្រើសរើស **Convert to ShaderMaterial**។ អ្នកក៏អាចធ្វើដូច្នេះបានដោយចុចកណ្តុរស្តាំលើលក្ខណៈសម្បត្តិណាមួយដែលផ្ទុកឯកសារយោងទៅ material នៅក្នុង inspector។

ឥឡូវនេះកំណត់ **Shader** របស់ material ទៅជា Shader ថ្មី ដោយចុច ``<empty>`` ហើយជ្រើសរើស **New Shader...**។ ទុកការកំណត់លំនាំដើម ដាក់ឈ្មោះ shader របស់អ្នក ហើយចុច **Create**។

ចុចលើ shader នៅក្នុង inspector ហើយ shader editor គួរតែលេចឡើងឥឡូវនេះ។ អ្នករួចរាល់ដើម្បីចាប់ផ្តើមសរសេរ Spatial shader ដំបូងរបស់អ្នកហើយ!

វេទមន្តនៃ Shader (Shader magic)
-------------------------------

.. image:: img/shader-editor.webp

shader ថ្មីត្រូវបានបង្កើតរួចជាស្រេចជាមួយនឹងអថេរ ``shader_type``, អនុគមន៍ ``vertex()``, និងអនុគមន៍ ``fragment()``។ រឿងដំបូងដែល Godot shaders ត្រូវការគឺការប្រកាសអំពីប្រភេទនៃ shader របស់ពួកវា។ ក្នុងករណីនេះ ``shader_type`` ត្រូវបានកំណត់ទៅជា ``spatial`` ព្រោះនេះគឺជា spatial shader។

.. code-block:: glsl

  shader_type spatial;

អនុគមន៍ ``vertex()`` កំណត់កន្លែងដែល vertices នៃ :ref:`MeshInstance3D<class_MeshInstance3D>` របស់អ្នកលេចឡើងនៅក្នុងឈុតឆាកចុងក្រោយ។ យើងនឹងប្រើវាដើម្បីកែប្រែកម្ពស់នៃ vertex នីមួយៗ និងធ្វើឱ្យ plane រាបស្មើរបស់យើងមើលទៅដូចជាដីតូចមួយ (little terrain)។

ដោយគ្មានអ្វីនៅក្នុងអនុគមន៍ ``vertex()`` Godot នឹងប្រើ vertex shader លំនាំដើមរបស់វា។ យើងអាចចាប់ផ្តើមធ្វើការផ្លាស់ប្តូរដោយបន្ថែមបន្ទាត់តែមួយ៖

.. code-block:: glsl

  void vertex() {
    VERTEX.y += cos(VERTEX.x) * sin(VERTEX.z);
  }

ដោយបន្ថែមបន្ទាត់នេះ អ្នកគួរតែទទួលបានរូបភាពដូចខាងក្រោម។

.. image:: img/cos.webp

អូខេ ចូរយើងបំបែកវា។ តម្លៃ ``y`` នៃ ``VERTEX`` កំពុងត្រូវបានបង្កើន។ ហើយយើងកំពុងបញ្ជូនសមាសភាគ ``x`` និង ``z`` នៃ ``VERTEX`` ជាអាគុយម៉ង់ទៅឱ្យ :ref:`cos() <shader_func_cos>` និង :ref:`sin() <shader_func_sin>`; នោះផ្តល់ឱ្យយើងនូវរូបរាងដូចរលកនៅទូទាំងអ័ក្ស ``x`` និង ``z``។

អ្វីដែលយើងចង់សម្រេចបានគឺរូបរាងនៃកូនភ្នំតូចៗ; យ៉ាងណាមិញ ``cos()`` និង ``sin()`` មើលទៅដូចភ្នំស្រាប់ទៅហើយ។ យើងធ្វើដូច្នេះដោយពង្រីកមាត្រដ្ឋាន inputs ទៅកាន់អនុគមន៍ ``cos()`` និង ``sin()``។

.. code-block:: glsl

  void vertex() {
    VERTEX.y += cos(VERTEX.x * 4.0) * sin(VERTEX.z * 4.0);
  }

.. image:: img/cos4.webp

វាមើលទៅល្អជាងមុន ប៉ុន្តែវានៅតែស្រួចពេក និងដដែលៗពេក ចូរយើងធ្វើឱ្យវាកាន់តែគួរឱ្យចាប់អារម្មណ៍បន្តិច។

Noise heightmap
---------------

Noise គឺជាឧបករណ៍ដ៏ពេញនិយមមួយសម្រាប់ការបង្កើតរូបរាងដី។ គិតអំពីវាថាស្រដៀងនឹងអនុគមន៍ cosine ដែលអ្នកមានភ្នំដដែលៗ លើកលែងតែជាមួយ noise ភ្នំនីមួយៗមានកម្ពស់ខុសៗគ្នា។

Godot ផ្តល់ធនធាន :ref:`NoiseTexture2D <class_noisetexture2D>` សម្រាប់បង្កើត noise texture ដែលអាចចូលប្រើបានពី shader។

ដើម្បីចូលប្រើ texture នៅក្នុង shader សូមបន្ថែមកូដខាងក្រោមនៅជិតផ្នែកខាងលើនៃ shader របស់អ្នក នៅខាងក្រៅអនុគមន៍ ``vertex()``។

.. code-block:: glsl

  uniform sampler2D noise;

នេះនឹងអនុញ្ញាតឱ្យអ្នកបញ្ជូន noise texture ទៅ shader។ ឥឡូវនេះមើលនៅក្នុង inspector ក្រោម material របស់អ្នក។ អ្នកគួរតែឃើញផ្នែកមួយដែលមានឈ្មោះថា **Shader Parameters**។ ប្រសិនបើអ្នកបើកវា អ្នកនឹងឃើញប៉ារ៉ាម៉ែត្រមួយដែលមានឈ្មោះថា "Noise"។

កំណត់ប៉ារ៉ាម៉ែត្រ **Noise** នេះទៅជា :ref:`NoiseTexture2D <class_noisetexture2D>` ថ្មី។ បន្ទាប់មកនៅក្នុង NoiseTexture2D របស់អ្នក កំណត់លក្ខណៈសម្បត្តិ **Noise** របស់វាទៅជា :ref:`FastNoiseLite <class_fastnoiselite>` ថ្មី។ ថ្នាក់ FastNoiseLite ត្រូវបានប្រើដោយ NoiseTexture2D ដើម្បីបង្កើត heightmap។

នៅពេលដែលអ្នករៀបចំវារួច វាគួរតែមើលទៅដូចនេះ។

.. image:: img/noise-set.webp

ឥឡូវនេះ ចូលប្រើ noise texture ដោយប្រើអនុគមន៍ ``texture()``៖

.. code-block:: glsl

  void vertex() {
    float height = texture(noise, VERTEX.xz / 2.0 + 0.5).x;
    VERTEX.y += height;
  }

:ref:`texture() <shader_func_texture>` យក texture ជាអាគុយម៉ង់ទីមួយ និង ``vec2`` សម្រាប់ទីតាំងនៅលើ texture ជាអាគុយម៉ង់ទីពីរ។ យើងប្រើឆានែល ``x`` និង ``z`` នៃ ``VERTEX`` ដើម្បីកំណត់កន្លែងនៅលើ texture ដែលត្រូវស្វែងរក។

ដោយសារកូអរដោនេ PlaneMesh ស្ថិតនៅក្នុងជួរ ``[-1.0, 1.0]`` (សម្រាប់ទំហំ ``2.0``) ខណៈដែលកូអរដោនេ texture ស្ថិតនៅក្នុង ``[0.0, 1.0]`` ដើម្បីគូសផែនទីកូអរដោនេឡើងវិញ យើងចែកនឹងទំហំនៃ PlaneMesh ដោយ ``2.0`` ហើយបូក ``0.5`` ។

``texture()`` ត្រឡប់ ``vec4`` នៃឆានែល ``r, g, b, a`` នៅទីតាំងនោះ។ ដោយសារ noise texture ជាពណ៌ប្រផេះ (grayscale) តម្លៃទាំងអស់គឺដូចគ្នា ដូច្នេះយើងអាចប្រើឆានែលណាមួយជាកម្ពស់ក៏បាន។ ក្នុងករណីនេះ យើងនឹងប្រើឆានែល ``r`` ឬ ``x``។

.. note::

  ``xyzw`` គឺដូចគ្នាទៅនឹង ``rgba`` នៅក្នុង GLSL ដូច្នេះជំនួសឱ្យ ``texture().x`` ខាងលើ យើងអាចប្រើ ``texture().r``។ សូមមើល `ឯកសារ OpenGL <https://www.khronos.org/opengl/wiki/Data_Type_(GLSL)#Vectors>`_ សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

ដោយប្រើកូដនេះ អ្នកអាចឃើញថា texture បង្កើតភ្នំដែលមើលទៅចៃដន្យ។

.. image:: img/noise.webp

ឥឡូវនេះវាស្រួចពេក យើងចង់ធ្វើឱ្យភ្នំទន់ជាងមុនបន្តិច។ ដើម្បីធ្វើដូច្នេះ យើងនឹងប្រើ uniform។ អ្នកបានប្រើ uniform រួចហើយខាងលើដើម្បីបញ្ជូន noise texture ឥឡូវនេះចូរយើងរៀនពីរបៀបដែលពួកវាដំណើរការ។

Uniforms
--------

:ref:`អថេរ Uniform <doc_shading_language_uniforms>` អនុញ្ញាតឱ្យអ្នកបញ្ជូនទិន្នន័យពីហ្គេមទៅក្នុង shader។ ពួកវាមានប្រយោជន៍ណាស់សម្រាប់ការគ្រប់គ្រងបែបផែន shader។ Uniforms អាចជាប្រភេទទិន្នន័យស្ទើរតែទាំងអស់ដែលអាចប្រើនៅក្នុង shader។ ដើម្បីប្រើ uniform អ្នកប្រកាសវានៅក្នុង :ref:`Shader<class_Shader>` របស់អ្នកដោយប្រើពាក្យគន្លឹះ ``uniform``។

ចូរយើងបង្កើត uniform ដែលផ្លាស់ប្តូរកម្ពស់នៃដី។

.. code-block:: glsl

  uniform float height_scale = 0.5;


Godot អនុញ្ញាតឱ្យអ្នកចាប់ផ្តើម uniform ជាមួយនឹងតម្លៃមួយ; នៅទីនេះ ``height_scale`` ត្រូវបានកំណត់ទៅ ``0.5``។ អ្នកអាចកំណត់ uniforms ពី GDScript ដោយហៅអនុគមន៍ :ref:`set_shader_parameter() <class_ShaderMaterial_method_set_shader_parameter>` នៅលើ material ដែលត្រូវគ្នាទៅនឹង shader។ តម្លៃដែលបញ្ជូនពី GDScript មានអាទិភាពជាងតម្លៃដែលប្រើដើម្បីចាប់ផ្តើមវានៅក្នុង shader។

.. code-block:: gdscript

  # called from the MeshInstance3D
  mesh.material.set_shader_parameter("height_scale", 0.5)

.. note:: ការផ្លាស់ប្តូរ uniforms នៅក្នុង nodes ដែលមានមូលដ្ឋានលើ Spatial គឺខុសពី nodes ដែលមានមូលដ្ឋានលើ CanvasItem។ នៅទីនេះ យើងកំណត់ material នៅខាងក្នុងធនធាន PlaneMesh។ នៅក្នុងធនធាន mesh ផ្សេងទៀត អ្នកប្រហែលជាត្រូវចូលប្រើ material ជាមុនសិនដោយហៅ ``surface_get_material()``។ ខណៈពេលដែលនៅក្នុង MeshInstance3D អ្នកនឹងចូលប្រើ material ដោយប្រើ ``get_surface_material()`` ឬ ``material_override``។

សូមចាំថា string ដែលបញ្ជូនទៅក្នុង ``set_shader_parameter()`` ត្រូវតែត្រូវគ្នានឹងឈ្មោះនៃអថេរ uniform នៅក្នុង shader។ អ្នកអាចប្រើអថេរ uniform នៅកន្លែងណាក៏បាននៅក្នុង shader របស់អ្នក។ នៅទីនេះ យើងនឹងប្រើវាដើម្បីកំណត់តម្លៃកម្ពស់ ជំនួសឱ្យការគុណដោយចៃដន្យនឹង ``0.5``។

.. code-block:: glsl

  VERTEX.y += height * height_scale;

ឥឡូវនេះវាមើលទៅល្អជាងមុនឆ្ងាយណាស់។

.. image:: img/noise-low.webp

ដោយប្រើ uniforms យើងថែមទាំងអាចផ្លាស់ប្តូរតម្លៃរាល់ frame ដើម្បីធ្វើឱ្យកម្ពស់នៃដីមានចលនា។ រួមបញ្ចូលគ្នាជាមួយ :ref:`Tweens <class_Tween>` នេះអាចមានប្រយោជន៍ជាពិសេសសម្រាប់ចលនា។

ការធ្វើអន្តរកម្មជាមួយពន្លឺ
--------------------------

ដំបូង បិទ wireframe។ ដើម្បីធ្វើដូច្នេះ សូមបើកម៉ឺនុយ **Perspective** នៅផ្នែកខាងលើខាងឆ្វេងនៃ viewport ម្តងទៀត ហើយជ្រើសរើស **Display Normal**។ បន្ថែមពីលើនេះ នៅក្នុងរបារឧបករណ៍ឈុតឆាក 3D សូមបិទ preview sunlight។

.. image:: img/normal.webp

សូមកត់សម្គាល់ថាតើពណ៌ mesh ប្រែទៅជារាបស្មើ (flat) យ៉ាងដូចម្តេច។ នេះគឺដោយសារតែពន្លឺនៅលើវាមានលក្ខណៈរាបស្មើ។ ចូរយើងបន្ថែមពន្លឺមួយ!

ជាដំបូង យើងនឹងបន្ថែម :ref:`OmniLight3D<class_OmniLight3D>` ទៅក្នុងឈុតឆាក ហើយអូសវាឡើងលើ ដើម្បីឱ្យវានៅពីលើដី។

.. image:: img/light.webp

អ្នកអាចឃើញពន្លឺប៉ះពាល់ដល់ដី ប៉ុន្តែវាមើលទៅចម្លែក។ បញ្ហាគឺថាពន្លឺកំពុងប៉ះពាល់ដល់ដីដូចជាវាជា plane រាបស្មើ។ នេះគឺដោយសារតែ light shader ប្រើ normals ពី :ref:`Mesh <class_mesh>` ដើម្បីគណនាពន្លឺ។

normals ត្រូវបានរក្សាទុកនៅក្នុង Mesh ប៉ុន្តែយើងកំពុងផ្លាស់ប្តូររូបរាងរបស់ Mesh នៅក្នុង shader ដូច្នេះ normals លែងត្រឹមត្រូវទៀតហើយ។ ដើម្បីដោះស្រាយបញ្ហានេះ យើងអាចគណនា normals ឡើងវិញនៅក្នុង shader ឬប្រើ normal texture ដែលត្រូវគ្នាទៅនឹង noise របស់យើង។ Godot ធ្វើឱ្យវិធីទាំងពីរមានភាពងាយស្រួលសម្រាប់យើង។

អ្នកអាចគណនា normal ថ្មីដោយដៃនៅក្នុងអនុគមន៍ vertex ហើយគ្រាន់តែកំណត់ ``NORMAL``។ ជាមួយនឹងការកំណត់ ``NORMAL`` Godot នឹងធ្វើការគណនាពន្លឺដ៏លំបាកទាំងអស់សម្រាប់យើង។ យើងនឹងគ្របដណ្តប់វិធីសាស្ត្រនេះនៅក្នុងផ្នែកបន្ទាប់នៃមេរៀននេះ សម្រាប់ពេលនេះ យើងនឹងអាន normals ពី texture។

ជំនួសវិញ យើងនឹងពឹងផ្អែកលើ NoiseTexture ម្តងទៀតដើម្បីគណនា normals សម្រាប់យើង។ យើងធ្វើដូច្នេះដោយបញ្ជូន noise texture ទីពីរ។

.. code-block:: glsl

  uniform sampler2D normalmap;

កំណត់ uniform texture ទីពីរនេះទៅ :ref:`NoiseTexture2D <class_noisetexture2D>` មួយផ្សេងទៀតជាមួយ :ref:`FastNoiseLite <class_fastnoiselite>` មួយទៀត។ ប៉ុន្តែលើកនេះ សូមធីក **As Normal Map**។

.. image:: img/normal-set.webp

នៅពេលដែលយើងមាន normals ដែលត្រូវគ្នាទៅនឹង vertex ជាក់លាក់មួយ យើងកំណត់ ``NORMAL`` ប៉ុន្តែប្រសិនបើអ្នកមាន normalmap ដែលមកពី texture សូមកំណត់ normal ដោយប្រើ ``NORMAL_MAP`` នៅក្នុងអនុគមន៍ ``fragment()``។ វិធីនេះ Godot នឹងដោះស្រាយការរុំ texture ជុំវិញ mesh ដោយស្វ័យប្រវត្តិ។

ជាចុងក្រោយ ដើម្បីធានាថាយើងកំពុងអានពីកន្លែងដូចគ្នានៅលើ noise texture និង normalmap texture យើងនឹងបញ្ជូនទីតាំង ``VERTEX.xz`` ពីអនុគមន៍ ``vertex()`` ទៅអនុគមន៍ ``fragment()``។ យើងធ្វើដូច្នេះដោយប្រើ :ref:`varying <doc_shading_language_varyings>`។

នៅខាងលើ ``vertex()`` កំណត់ ``varying vec2`` ដែលមានឈ្មោះថា ``tex_position``។ ហើយនៅខាងក្នុងអនុគមន៍ ``vertex()`` កំណត់ ``VERTEX.xz`` ទៅឱ្យ ``tex_position``។

.. code-block:: glsl

  varying vec2 tex_position;

  void vertex() {
    tex_position = VERTEX.xz / 2.0 + 0.5;
    float height = texture(noise, tex_position).x;
    VERTEX.y += height * height_scale;
  }

ហើយឥឡូវនេះយើងអាចចូលប្រើ ``tex_position`` ពីអនុគមន៍ ``fragment()``។

.. code-block:: glsl

  void fragment() {
    NORMAL_MAP = texture(normalmap, tex_position).xyz;
  }

ជាមួយនឹង normals នៅនឹងកន្លែង ពន្លឺឥឡូវនេះមានប្រតិកម្មទៅនឹងកម្ពស់នៃ mesh ដោយស្វ័យប្រវត្តិ។

.. image:: img/normalmap.webp

យើងថែមទាំងអាចអូសពន្លឺជុំវិញ ហើយពន្លឺនឹងធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិ។

.. image:: img/normalmap2.webp

កូដពេញលេញ
----------

នេះគឺជាកូដពេញលេញសម្រាប់មេរៀននេះ។ អ្នកអាចឃើញថាវាមិនវែងពេកទេ ព្រោះ Godot ដោះស្រាយរឿងលំបាកៗភាគច្រើនសម្រាប់អ្នក។

.. code-block:: glsl

  shader_type spatial;

  uniform float height_scale = 0.5;
  uniform sampler2D noise;
  uniform sampler2D normalmap;

  varying vec2 tex_position;

  void vertex() {
    tex_position = VERTEX.xz / 2.0 + 0.5;
    float height = texture(noise, tex_position).x;
    VERTEX.y += height * height_scale;
  }

  void fragment() {
    NORMAL_MAP = texture(normalmap, tex_position).xyz;
  }

នោះគឺជាអ្វីៗទាំងអស់សម្រាប់ផ្នែកនេះ។ សង្ឃឹមថា ឥឡូវនេះអ្នកយល់ពីមូលដ្ឋានគ្រឹះនៃ vertex shaders នៅក្នុង Godot។ នៅក្នុងផ្នែកបន្ទាប់នៃមេរៀននេះ យើងនឹងសរសេរអនុគមន៍ fragment ដើម្បីអមជាមួយអនុគមន៍ vertex នេះ ហើយយើងនឹងគ្របដណ្តប់លើបច្ចេកទេសកម្រិតខ្ពស់បន្ថែមទៀតដើម្បីប្រែក្លាយដីនេះទៅជាមហាសមុទ្រនៃរលកដែលកំពុងផ្លាស់ទី។
