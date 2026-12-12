.. _doc_advanced_postprocessing:

Post-processing កម្រិតខ្ពស់
===========================

សេចក្តីផ្តើម
------------

មេរៀននេះពិពណ៌នាអំពីវិធីសាស្ត្រកម្រិតខ្ពស់សម្រាប់ post-processing នៅក្នុង Godot។ ជាពិសេស វានឹងពន្យល់ពីរបៀបសរសេរ post-processing shader ដែលប្រើ depth buffer។ អ្នកគួរតែស្គាល់អំពី post-processing ជាទូទៅរួចហើយ និងជាពិសេសវិធីសាស្ត្រដែលបានរៀបរាប់នៅក្នុង :ref:`មេរៀន custom post-processing <doc_custom_postprocessing>`។

Full screen quad
----------------

វិធីមួយដើម្បីបង្កើតបែបផែន post-processing ផ្ទាល់ខ្លួនគឺការប្រើ viewport។ ទោះជាយ៉ាងណាក៏ដោយ មានគុណវិបត្តិសំខាន់ពីរនៃការប្រើ Viewport៖

1. មិនអាចចូលប្រើ depth buffer បានទេ
2. បែបផែននៃ post-processing shader មិនអាចមើលឃើញនៅក្នុង editor ឡើយ

ដើម្បីដោះស្រាយដែនកំណត់លើការប្រើ depth buffer សូមប្រើ :ref:`MeshInstance3D <class_MeshInstance3D>` ជាមួយ primitive :ref:`QuadMesh <class_QuadMesh>`។ វិធីនេះអនុញ្ញាតឱ្យយើងប្រើ shader និងចូលប្រើ depth texture នៃឈុតឆាក។ បន្ទាប់មក ប្រើ vertex shader ដើម្បីធ្វើឱ្យ quad គ្របដណ្តប់លើអេក្រង់គ្រប់ពេលវេលា ដើម្បីឱ្យបែបផែន post-processing ត្រូវបានអនុវត្តគ្រប់ពេល រួមទាំងនៅក្នុង editor ផងដែរ។

ជាដំបូង បង្កើត MeshInstance3D ថ្មីមួយ ហើយកំណត់ mesh របស់វាទៅជា QuadMesh។ វានឹងបង្កើត quad ដែលស្ថិតនៅចំកណ្តាលទីតាំង ``(0, 0, 0)`` ជាមួយទទឹង និងកម្ពស់ ``1``។ កំណត់ទទឹង និងកម្ពស់ទៅ ``2`` ហើយបើក **Flip Faces**។ ឥឡូវនេះ quad កាន់កាប់ទីតាំងមួយនៅក្នុង world space ត្រង់ចំណុចដើម (origin)។ ទោះជាយ៉ាងណាក៏ដោយ យើងចង់ឱ្យវាផ្លាស់ទីតាមកាមេរ៉ា ដើម្បីឱ្យវាគ្របដណ្តប់អេក្រង់ទាំងមូលជានិច្ច។ ដើម្បីធ្វើដូច្នេះ យើងនឹងរំលងការបំប្លែងកូអរដោនេ (coordinate transforms) ដែលបកប្រែទីតាំង vertex ឆ្លងកាត់ coordinate spaces ផ្សេងៗ ហើយចាត់ទុក vertices ដូចជាពួកវាស្ថិតនៅក្នុង clip space រួចទៅហើយ។

vertex shader រំពឹងថាកូអរដោនេនឹងត្រូវបានបញ្ចេញក្នុង clip space ដែលជាកូអរដោនេមានតម្លៃចាប់ពី ``-1`` នៅផ្នែកខាងឆ្វេង និងខាងក្រោមនៃអេក្រង់ ដល់ ``1`` នៅផ្នែកខាងលើ និងខាងស្តាំនៃអេក្រង់។ នេះជាមូលហេតុដែល QuadMesh ត្រូវតែមានកម្ពស់ និងទទឹង ``2``។ Godot ដោះស្រាយការបំប្លែងពី model ទៅ view space ទៅ clip space នៅពីក្រោយឆាក ដូច្នេះយើងត្រូវបន្សាបឥទ្ធិពលនៃការបំប្លែងរបស់ Godot។ យើងធ្វើដូច្នេះដោយកំណត់ ``POSITION`` ដែលភ្ជាប់មកជាមួយទៅទីតាំងដែលយើងចង់បាន។ ``POSITION`` រំលងការបំប្លែងដែលភ្ជាប់មកជាមួយ ហើយកំណត់ទីតាំង vertex នៅក្នុង clip space ដោយផ្ទាល់។

.. code-block:: glsl

  shader_type spatial;
  // Prevent the quad from being affected by lighting and fog. This also improves performance.
  render_mode unshaded, fog_disabled;

  void vertex() {
    POSITION = vec4(VERTEX.xy, 1.0, 1.0);
  }

.. note:: នៅក្នុងកំណែ Godot មុន 4.3 កូដនេះបានណែនាំឱ្យប្រើ ``POSITION = vec4(VERTEX, 1.0);`` ដែលសន្មត់ដោយប្រយោលថា clip-space near plane ស្ថិតនៅ ``0.0``។ ឥឡូវនេះកូដនោះមិនត្រឹមត្រូវទេ ហើយនឹងមិនដំណើរការនៅក្នុងកំណែ 4.3+ ឡើយ ដោយសារយើងប្រើ "reversed-z" depth buffer ដែល near plane ស្ថិតនៅ ``1.0``។

ទោះបីជាមាន vertex shader នេះក៏ដោយ quad នៅតែបាត់។ នេះគឺដោយសារតែ frustum culling ដែលត្រូវបានធ្វើនៅលើ CPU។ Frustum culling ប្រើ camera matrix និង AABBs នៃ Meshes ដើម្បីកំណត់ថាតើ Mesh នឹងអាចមើលឃើញ *មុនពេល* បញ្ជូនវាទៅ GPU ឬអត់។ CPU មិនដឹងអំពីអ្វីដែលយើងកំពុងធ្វើជាមួយ vertices នោះទេ ដូច្នេះវាសន្មត់ថាកូអរដោនេដែលបានបញ្ជាក់សំដៅទៅលើទីតាំង world មិនមែនទីតាំង clip space ទេ ដែលបណ្តាលឱ្យ Godot កាត់ quad ចោល (culling) នៅពេលយើងបែរចេញពីចំណុចកណ្តាលនៃឈុតឆាក។ ដើម្បីកុំឱ្យ quad ត្រូវបានកាត់ចោល មានជម្រើសមួយចំនួន៖

1. បន្ថែម QuadMesh ជា child ទៅកាន់កាមេរ៉ា ដើម្បីឱ្យកាមេរ៉ាតម្រង់ទៅរកវាជានិច្ច
2. កំណត់លក្ខណៈសម្បត្តិ Geometry ``extra_cull_margin`` ឱ្យធំបំផុតតាមដែលអាចធ្វើបាននៅក្នុង QuadMesh

ជម្រើសទីពីរធានាថា quad អាចមើលឃើញនៅក្នុង editor ខណៈពេលដែលជម្រើសទីមួយធានាថាវានឹងនៅតែមើលឃើញទោះបីជាកាមេរ៉ាផ្លាស់ទីចេញពី cull margin ក៏ដោយ។ អ្នកក៏អាចប្រើជម្រើសទាំងពីរផងដែរ។

Depth texture
-------------

ដើម្បីអានពី depth texture ជាដំបូងយើងត្រូវបង្កើត texture uniform ដែលកំណត់ទៅ depth buffer ដោយប្រើ ``hint_depth_texture``។

.. code-block:: glsl

  uniform sampler2D depth_texture : hint_depth_texture;

នៅពេលកំណត់រួច depth texture អាចត្រូវបានអានដោយប្រើអនុគមន៍ ``texture()``។

.. code-block:: glsl

  float depth = texture(depth_texture, SCREEN_UV).x;

.. note:: ស្រដៀងគ្នាទៅនឹងការចូលប្រើ screen texture ការចូលប្រើ depth texture អាចធ្វើទៅបានតែនៅពេលអានពី viewport បច្ចុប្បន្នប៉ុណ្ណោះ។ depth texture មិនអាចចូលប្រើពី viewport ផ្សេងទៀតដែលអ្នកបាន render ទៅនោះទេ។

តម្លៃដែលត្រឡប់ដោយ ``depth_texture`` គឺស្ថិតនៅចន្លោះ ``1.0`` និង ``0.0`` (ត្រូវគ្នាទៅនឹង near និង far plane រៀងគ្នា ដោយសារការប្រើប្រាស់ "reverse-z" depth buffer) ហើយវាមិនមែនជាលីនេអ៊ែរ (nonlinear) ទេ។ នៅពេលបង្ហាញ depth ដោយផ្ទាល់ពី ``depth_texture`` អ្វីៗគ្រប់យ៉ាងនឹងមើលទៅស្ទើរតែខ្មៅ លុះត្រាតែវានៅជិតខ្លាំង ដោយសារភាពមិនមែនលីនេអ៊ែរនោះ។ ដើម្បីធ្វើឱ្យតម្លៃ depth ត្រូវគ្នាជាមួយកូអរដោនេ world ឬ model យើងត្រូវធ្វើឱ្យតម្លៃនោះទៅជាលីនេអ៊ែរ (linearize)។ នៅពេលយើងអនុវត្ត projection matrix ទៅលើទីតាំង vertex តម្លៃ z ត្រូវបានធ្វើឱ្យមិនមែនលីនេអ៊ែរ ដូច្នេះដើម្បីធ្វើឱ្យវាលីនេអ៊ែរ យើងគុណវាជាមួយច្រាសនៃ projection matrix (inverse of the projection matrix) ដែលនៅក្នុង Godot អាចចូលប្រើបានតាមរយៈអថេរ ``INV_PROJECTION_MATRIX``។

ជាដំបូង យកកូអរដោនេ screen space ហើយបំប្លែងពួកវាទៅជា normalized device coordinates (NDC)។ NDC មានតម្លៃពី ``-1.0`` ដល់ ``1.0`` ក្នុងទិសដៅ ``x`` និង ``y`` និងពី ``0.0`` ដល់ ``1.0`` ក្នុងទិសដៅ ``z`` នៅពេលប្រើ Vulkan backend។ បង្កើត NDC ឡើងវិញដោយប្រើ ``SCREEN_UV`` សម្រាប់អ័ក្ស ``x`` និង ``y`` និងតម្លៃ depth សម្រាប់ ``z``។


.. code-block:: glsl

  void fragment() {
    float depth = texture(depth_texture, SCREEN_UV).x;
    vec3 ndc = vec3(SCREEN_UV * 2.0 - 1.0, depth);
  }

.. note::

  មេរៀននេះសន្មត់ថាប្រើប្រាស់ renderers Forward+ ឬ Mobile ដែលទាំងពីរប្រើ Vulkan NDCs ជាមួយជួរ Z នៃ ``[0.0, 1.0]``។ ផ្ទុយទៅវិញ Compatibility renderer ប្រើ OpenGL NDCs ជាមួយជួរ Z នៃ ``[-1.0, 1.0]``។ សម្រាប់ Compatibility renderer សូមជំនួសការគណនា NDC ដោយកូដនេះវិញ៖

  .. code-block:: glsl

    vec3 ndc = vec3(SCREEN_UV, depth) * 2.0 - 1.0;

  អ្នកក៏អាចប្រើ ``CURRENT_RENDERER`` និង ``RENDERER_COMPATIBILITY`` ដែលភ្ជាប់មកជាមួយសម្រាប់ shader ដែលនឹងដំណើរការនៅក្នុង renderers ទាំងអស់៖

  .. code-block:: glsl

    #if CURRENT_RENDERER == RENDERER_COMPATIBILITY
    vec3 ndc = vec3(SCREEN_UV, depth) * 2.0 - 1.0;
    #else
    vec3 ndc = vec3(SCREEN_UV * 2.0 - 1.0, depth);
    #endif

បំប្លែង NDC ទៅជា view space ដោយគុណ NDC ជាមួយ ``INV_PROJECTION_MATRIX``។ សូមចាំថា view space ផ្តល់ទីតាំងធៀបនឹងកាមេរ៉ា ដូច្នេះតម្លៃ ``z`` នឹងផ្តល់ឱ្យយើងនូវចម្ងាយទៅកាន់ចំណុចនោះ។

.. code-block:: glsl

  void fragment() {
    ...
    vec4 view = INV_PROJECTION_MATRIX * vec4(ndc, 1.0);
    view.xyz /= view.w;
    float linear_depth = -view.z;
  }

ដោយសារកាមេរ៉ាកំពុងបែរមុខទៅទិសដៅអវិជ្ជមាន ``z`` ទីតាំងនឹងមានតម្លៃ ``z`` អវិជ្ជមាន។ ដើម្បីទទួលបានតម្លៃ depth ដែលអាចប្រើបាន យើងត្រូវដាក់សញ្ញាដកឱ្យ ``view.z``។

ទីតាំង world អាចត្រូវបានបង្កើតពី depth buffer ដោយប្រើកូដខាងក្រោម ដោយប្រើ ``INV_VIEW_MATRIX`` ដើម្បីបំប្លែងទីតាំងពី view space ទៅជា world space។

.. code-block:: glsl

  void fragment() {
    ...
    vec4 world = INV_VIEW_MATRIX * INV_PROJECTION_MATRIX * vec4(ndc, 1.0);
    vec3 world_position = world.xyz / world.w;
  }

ឧទាហរណ៍ shader
--------------

នៅពេលដែលយើងបន្ថែមបន្ទាត់មួយដើម្បីបញ្ចេញទៅកាន់ ``ALBEDO`` យើងនឹងមាន shader ពេញលេញមួយដែលមើលទៅដូចនេះ។ shader នេះអនុញ្ញាតឱ្យអ្នកមើលឃើញ linear depth ឬកូអរដោនេ world space អាស្រ័យលើបន្ទាត់ណាមួយដែលត្រូវបាន comment ចេញ។

.. code-block:: glsl

  shader_type spatial;
  // Prevent the quad from being affected by lighting and fog. This also improves performance.
  render_mode unshaded, fog_disabled;

  uniform sampler2D depth_texture : hint_depth_texture;

  void vertex() {
    POSITION = vec4(VERTEX.xy, 1.0, 1.0);
  }

  void fragment() {
    float depth = texture(depth_texture, SCREEN_UV).x;
    vec3 ndc = vec3(SCREEN_UV * 2.0 - 1.0, depth);
    vec4 view = INV_PROJECTION_MATRIX * vec4(ndc, 1.0);
    view.xyz /= view.w;
    float linear_depth = -view.z;

    vec4 world = INV_VIEW_MATRIX * INV_PROJECTION_MATRIX * vec4(ndc, 1.0);
    vec3 world_position = world.xyz / world.w;

    // Visualize linear depth
    ALBEDO.rgb = vec3(fract(linear_depth));

    // Visualize world coordinates
    //ALBEDO.rgb = fract(world_position).xyz;
  }

ការបង្កើនប្រសិទ្ធភាព (Optimization)
------------------------------------

អ្នកអាចទទួលបានអត្ថប្រយោជន៍ពីការប្រើប្រាស់ត្រីកោណធំតែមួយ ជំនួសឱ្យការប្រើ full screen quad។ មូលហេតុសម្រាប់រឿងនេះត្រូវបានពន្យល់ `នៅទីនេះ <https://michaldrobot.com/2014/04/01/gcn-execution-patterns-in-full-screen-passes>`_។ ទោះជាយ៉ាងណាក៏ដោយ អត្ថប្រយោជន៍គឺតូចណាស់ ហើយមានប្រយោជន៍តែនៅពេលដំណើរការ fragment shaders ដែលស្មុគស្មាញជាពិសេសប៉ុណ្ណោះ។

កំណត់ Mesh នៅក្នុង MeshInstance3D ទៅជា :ref:`ArrayMesh <class_ArrayMesh>`។ ArrayMesh គឺជាឧបករណ៍ដែលអនុញ្ញាតឱ្យអ្នកបង្កើត Mesh យ៉ាងងាយស្រួលពី Arrays សម្រាប់ vertices, normals, colors ។ល។

ឥឡូវនេះ ភ្ជាប់ស្គ្រីបទៅនឹង MeshInstance3D ហើយប្រើកូដខាងក្រោម៖

::

  extends MeshInstance3D

  func _ready():
    # Create a single triangle out of vertices:
    var verts = PackedVector3Array()
    verts.append(Vector3(-1.0, -1.0, 0.0))
    verts.append(Vector3(3.0, -1.0, 0.0))
    verts.append(Vector3(-1.0, 3.0, 0.0))

    # Create an array of arrays.
    # This could contain normals, colors, UVs, etc.
    var mesh_array = []
    mesh_array.resize(Mesh.ARRAY_MAX) #required size for ArrayMesh Array
    mesh_array[Mesh.ARRAY_VERTEX] = verts #position of vertex array in ArrayMesh Array

    # Create mesh from mesh_array:
    mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, mesh_array)

.. note:: ត្រីកោណត្រូវបានបញ្ជាក់នៅក្នុង normalized device coordinates។ សូមចាំថា NDC មានតម្លៃពី ``-1.0`` ដល់ ``1.0`` ទាំងក្នុងទិសដៅ ``x`` និង ``y``។ នេះធ្វើឱ្យអេក្រង់មានទទឹង ``2`` ឯកតា និងកម្ពស់ ``2`` ឯកតា។ ដើម្បីគ្របដណ្តប់អេក្រង់ទាំងមូលដោយត្រីកោណតែមួយ សូមប្រើត្រីកោណដែលមានទទឹង ``4`` ឯកតា និងកម្ពស់ ``4`` ឯកតា ពោលគឺទ្វេដងនៃកម្ពស់ និងទទឹងរបស់វា។

ផ្តល់ vertex shader ដូចគ្នាពីខាងលើ ហើយអ្វីៗទាំងអស់គួរតែមើលទៅដូចគ្នាបេះបិទ។

គុណវិបត្តិតែមួយគត់នៃការប្រើ ArrayMesh ធៀបនឹងការប្រើ QuadMesh គឺថា ArrayMesh មិនអាចមើលឃើញនៅក្នុង editor ទេ ព្រោះត្រីកោណមិនត្រូវបានបង្កើតឡើងរហូតដល់ឈុតឆាកត្រូវបានដំណើរការ។ ដើម្បីដោះស្រាយបញ្ហានោះ សូមបង្កើត Mesh ត្រីកោណតែមួយនៅក្នុងកម្មវិធី modeling ហើយប្រើវានៅក្នុង MeshInstance3D ជំនួសវិញ។
