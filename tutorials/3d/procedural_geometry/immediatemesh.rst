.. _doc_immediatemesh:

ការប្រើប្រាស់ ImmediateMesh
===========================

:ref:`ImmediateMesh <class_ImmediateMesh>` គឺជាឧបករណ៍ដ៏ងាយស្រួលមួយដើម្បីបង្កើតធរណីមាត្រថាមវន្ត (dynamic geometry) ដោយប្រើ API បែប OpenGL 1.x។ ដែលធ្វើឱ្យវាទាំងងាយស្រួលប្រើ និងមានប្រសិទ្ធភាពសម្រាប់ mesh ដែលត្រូវការធ្វើបច្ចុប្បន្នភាពរៀងរាល់ frame។

ការបង្កើតធរណីមាត្រស្មុគស្មាញ (vertices រាប់ពាន់) ជាមួយឧបករណ៍នេះគឺមិនមានប្រសិទ្ធភាពទេ ទោះបីជាវាត្រូវបានធ្វើតែម្តងក៏ដោយ។ ផ្ទុយទៅវិញ វាត្រូវបានរចនាឡើងដើម្បីបង្កើតធរណីមាត្រសាមញ្ញដែលផ្លាស់ប្តូររៀងរាល់ frame។

ដំបូង អ្នកត្រូវបង្កើត :ref:`MeshInstance3D <class_meshinstance3d>` ហើយបន្ថែម :ref:`ImmediateMesh <class_ImmediateMesh>` ទៅឱ្យវានៅក្នុង Inspector។

បន្ទាប់មក បន្ថែម script ទៅឱ្យ MeshInstance3D។ កូដសម្រាប់ ImmediateMesh គួរតែដាក់នៅក្នុងអនុគមន៍ ``_process()`` ប្រសិនបើអ្នកចង់ឱ្យវាធ្វើបច្ចុប្បន្នភាពរៀងរាល់ frame ឬនៅក្នុងអនុគមន៍ ``_ready()`` ប្រសិនបើអ្នកចង់បង្កើត mesh តែម្តងហើយមិនធ្វើបច្ចុប្បន្នភាពវា។ ប្រសិនបើអ្នកបង្កើតផ្ទៃ (surface) តែម្តងប៉ុណ្ណោះ ImmediateMesh មានប្រសិទ្ធភាពដូច mesh ប្រភេទផ្សេងទៀតដែរ ព្រោះ mesh ដែលបានបង្កើតត្រូវបានរក្សាទុកក្នុង cache និងប្រើឡើងវិញ។

ដើម្បីចាប់ផ្តើមបង្កើតធរណីមាត្រ អ្នកត្រូវហៅ ``surface_begin()``។ ``surface_begin()`` ទទួលយក ``PrimitiveType`` ជាអាគុយម៉ង់។ ``PrimitiveType`` ណែនាំ GPU អំពីរបៀបរៀបចំ primitive ដោយផ្អែកលើ vertices ដែលបានផ្តល់ឱ្យ ថាតើវាជាត្រីកោណ បន្ទាត់ ចំណុច ជាដើម។ បញ្ជីពេញលេញអាចរកបាននៅក្រោមទំព័រឯកសារយោង class :ref:`Mesh <class_mesh>`។

នៅពេលដែលអ្នកបានហៅ ``surface_begin()`` ហើយ អ្នកត្រៀមខ្លួនរួចជាស្រេចដើម្បីចាប់ផ្តើមបន្ថែម vertices។ អ្នកបន្ថែម vertices ម្តងមួយៗ។ ដំបូងអ្នកបន្ថែមគុណលក្ខណៈជាក់លាក់របស់ vertex ដូចជា normals ឬ UVs ដោយប្រើ ``surface_set_****()`` (ឧ. ``surface_set_normal()``)។ បន្ទាប់មកអ្នកហៅ ``surface_add_vertex()`` ដើម្បីបន្ថែម vertex ដែលមានគុណលក្ខណៈទាំងនោះ។ ឧទាហរណ៍៖

.. tabs::
  .. code-tab:: gdscript GDScript

    # Add a vertex with normal and uv.
    surface_set_normal(Vector3(0, 1, 0))
    surface_set_uv(Vector2(1, 1))
    surface_add_vertex(Vector3(0, 0, 1))

មានតែគុណលក្ខណៈដែលបានបន្ថែមមុនការហៅ ``surface_add_vertex()`` ប៉ុណ្ណោះដែលនឹងត្រូវបានបញ្ចូលក្នុង vertex នោះ។ ប្រសិនបើអ្នកបន្ថែមគុណលក្ខណៈមួយពីរដងមុនពេលហៅ ``surface_add_vertex()`` មានតែការហៅលើកទីពីរប៉ុណ្ណោះដែលនឹងត្រូវបានប្រើ។

ជាចុងក្រោយ នៅពេលដែលអ្នកបានបន្ថែម vertices ទាំងអស់របស់អ្នករួចហើយ សូមហៅ ``surface_end()`` ដើម្បីផ្តល់សញ្ញាថាអ្នកបានបញ្ចប់ការបង្កើតផ្ទៃ។ អ្នកអាចហៅ ``surface_begin()`` និង ``surface_end()`` ច្រើនដងដើម្បីបង្កើតផ្ទៃច្រើនសម្រាប់ mesh។

កូដឧទាហរណ៍ខាងក្រោមគូរត្រីកោណតែមួយនៅក្នុងអនុគមន៍ ``_ready()``។

.. tabs::
  .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    func _ready():
        # Begin draw.
        mesh.surface_begin(Mesh.PRIMITIVE_TRIANGLES)

        # Prepare attributes for add_vertex.
        mesh.surface_set_normal(Vector3(0, 0, 1))
        mesh.surface_set_uv(Vector2(0, 0))
        # Call last for each vertex, adds the above attributes.
        mesh.surface_add_vertex(Vector3(-1, -1, 0))

        mesh.surface_set_normal(Vector3(0, 0, 1))
        mesh.surface_set_uv(Vector2(0, 1))
        mesh.surface_add_vertex(Vector3(-1, 1, 0))

        mesh.surface_set_normal(Vector3(0, 0, 1))
        mesh.surface_set_uv(Vector2(1, 1))
        mesh.surface_add_vertex(Vector3(1, 1, 0))

        # End drawing.
        mesh.surface_end()

ImmediateMesh ក៏អាចត្រូវបានប្រើឆ្លងកាត់ frames ផងដែរ។ រាល់ពេលដែលអ្នកហៅ ``surface_begin()`` និង ``surface_end()`` អ្នកកំពុងបន្ថែមផ្ទៃថ្មីទៅក្នុង ImmediateMesh។ ប្រសិនបើអ្នកចង់បង្កើត mesh ឡើងវិញពីដំបូងរៀងរាល់ frame សូមហៅ ``clear_surfaces()`` មុនពេលហៅ ``surface_begin()``។

.. tabs::
  .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    func _process(delta):

        # Clean up before drawing.
        mesh.clear_surfaces()

        # Begin draw.
        mesh.surface_begin(Mesh.PRIMITIVE_TRIANGLES)

        # Draw mesh.

        # End drawing.
        mesh.surface_end()

កូដខាងលើនឹងបង្កើត និងគូរផ្ទៃតែមួយដោយថាមវន្តរៀងរាល់ frame។
