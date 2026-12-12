.. _doc_surfacetool:

ការប្រើប្រាស់ SurfaceTool
=========================

:ref:`SurfaceTool <class_surfacetool>` ផ្តល់នូវ interface ដ៏មានប្រយោជន៍សម្រាប់បង្កើតធរណីមាត្រ។ Interface នេះស្រដៀងនឹង class :ref:`ImmediateMesh <class_ImmediateMesh>`។ អ្នកកំណត់គុណលក្ខណៈនីមួយៗសម្រាប់ vertex នីមួយៗ (ឧ. normal, uv, color) ហើយបន្ទាប់មកនៅពេលអ្នកបន្ថែម vertex វានឹងចាប់យកគុណលក្ខណៈទាំងនោះ។

SurfaceTool ក៏ផ្តល់នូវអនុគមន៍ជំនួយដ៏មានប្រយោជន៍មួយចំនួនដូចជា ``index()`` និង ``generate_normals()`` ផងដែរ។

គុណលក្ខណៈត្រូវបានបន្ថែមមុនពេល vertex នីមួយៗត្រូវបានបន្ថែម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var st = SurfaceTool.new()

    st.begin(Mesh.PRIMITIVE_TRIANGLES)

    st.set_normal() # Overwritten by normal below.
    st.set_normal() # Added to next vertex.
    st.set_color() # Added to next vertex.
    st.add_vertex() # Captures normal and color above.
    st.set_normal() # Normal never added to a vertex.

 .. code-tab:: csharp

    st.SetNormal(); // Overwritten by normal below.
    st.SetNormal(); // Added to next vertex.
    st.SetColor(); // Added to next vertex.
    st.AddVertex(); // Captures normal and color above.
    st.SetNormal(); // Normal never added to a vertex.

នៅពេលបញ្ចប់ការបង្កើតធរណីមាត្ររបស់អ្នកជាមួយ :ref:`SurfaceTool <class_surfacetool>` សូមហៅ ``commit()`` ដើម្បីបញ្ចប់ការបង្កើត mesh។ ប្រសិនបើ :ref:`ArrayMesh <class_ArrayMesh>` មួយត្រូវបានបញ្ជូនទៅ ``commit()`` នោះវានឹងបន្ថែមផ្ទៃថ្មីទៅចុងបញ្ចប់នៃ ArrayMesh។ ខណៈដែលប្រសិនបើគ្មានអ្វីត្រូវបានបញ្ជូនចូលទេ ``commit()`` នឹងត្រឡប់ ArrayMesh ថ្មីមួយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Add surface to existing ArrayMesh.
    st.commit(mesh)

    # -- Or Alternatively --

    # Create new ArrayMesh.
    var mesh = st.commit()

 .. code-tab:: csharp

    st.Commit(mesh);
    // Or:
    var mesh = st.Commit();

កូដខាងក្រោមបង្កើតត្រីកោណដោយគ្មាន indices។

.. tabs::
 .. code-tab:: gdscript GDScript

    var st = SurfaceTool.new()

    st.begin(Mesh.PRIMITIVE_TRIANGLES)

    # Prepare attributes for add_vertex.
    st.set_normal(Vector3(0, 0, 1))
    st.set_uv(Vector2(0, 0))
    # Call last for each vertex, adds the above attributes.
    st.add_vertex(Vector3(-1, -1, 0))

    st.set_normal(Vector3(0, 0, 1))
    st.set_uv(Vector2(0, 1))
    st.add_vertex(Vector3(-1, 1, 0))

    st.set_normal(Vector3(0, 0, 1))
    st.set_uv(Vector2(1, 1))
    st.add_vertex(Vector3(1, 1, 0))

    # Commit to a mesh.
    var mesh = st.commit()

 .. code-tab:: csharp

    var st = new SurfaceTool();

    st.Begin(Mesh.PrimitiveType.Triangles);

    // Prepare attributes for AddVertex.
    st.SetNormal(new Vector3(0, 0, 1));
    st.SetUV(new Vector2(0, 0));
    // Call last for each vertex, adds the above attributes.
    st.AddVertex(new Vector3(-1, -1, 0));

    st.SetNormal(new Vector3(0, 0, 1));
    st.SetUV(new Vector2(0, 1));
    st.AddVertex(new Vector3(-1, 1, 0));

    st.SetNormal(new Vector3(0, 0, 1));
    st.SetUV(new Vector2(1, 1));
    st.AddVertex(new Vector3(1, 1, 0));

    // Commit to a mesh.
    var mesh = st.Commit();

អ្នកអាចបន្ថែម index array ជាជម្រើស ដោយហៅ ``add_index()`` និងបន្ថែម vertices ទៅក្នុង index array ដោយដៃ ឬដោយហៅ ``index()`` ម្តង ដែលបង្កើត index array ដោយស្វ័យប្រវត្តិ និងបង្រួម vertex array ដើម្បីលុប vertices ស្ទួនចេញ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Suppose we have a quad defined by 6 vertices as follows
    st.add_vertex(Vector3(-1, 1, 0))
    st.add_vertex(Vector3(1, 1, 0))
    st.add_vertex(Vector3(-1, -1, 0))

    st.add_vertex(Vector3(1, 1, 0))
    st.add_vertex(Vector3(1, -1, 0))
    st.add_vertex(Vector3(-1, -1, 0))

    # We can make the quad more efficient by using an index array and only utilizing 4 vertices:

    st.add_vertex(Vector3(-1, 1, 0))
    st.add_vertex(Vector3(1, 1, 0))
    st.add_vertex(Vector3(-1, -1, 0))
    st.add_vertex(Vector3(1, -1, 0))

    # Creates a quad from four corner vertices.
    # add_index() can be called before or after add_vertex()
    # since it's not an attribute of a vertex itself.
    st.add_index(0)
    st.add_index(1)
    st.add_index(2)

    st.add_index(1)
    st.add_index(3)
    st.add_index(2)

    # Alternatively we can use ``st.index()`` which will create the quad for us and remove the duplicate vertices
    st.index()

 .. code-tab:: csharp

    // Suppose we have a quad defined by 6 vertices as follows.
    st.AddVertex(new Vector3(-1, 1, 0));
    st.AddVertex(new Vector3(1, 1, 0));
    st.AddVertex(new Vector3(-1, -1, 0));

    st.AddVertex(new Vector3(1, 1, 0));
    st.AddVertex(new Vector3(1, -1, 0));
    st.AddVertex(new Vector3(-1, -1, 0));

    // We can make the quad more efficient by using an index array and only utilizing 4 vertices:
    st.AddVertex(new Vector3(-1, -1, 0));
    st.AddVertex(new Vector3(1, 1, 0));
    st.AddVertex(new Vector3(-1, -1, 0));
    st.AddVertex(new Vector3(1, 1, 0));

    // Creates a quad from four corner vertices.
    // AddIndex does not need to be called before AddVertex.
    st.AddIndex(0);
    st.AddIndex(1);
    st.AddIndex(2);

    st.AddIndex(1);
    st.AddIndex(3);
    st.AddIndex(2);

    // Alternatively we can use `st.Index()` which will create the quad for us and remove the duplicate vertices.
    st.Index();

ស្រដៀងគ្នានេះដែរ ប្រសិនបើអ្នកមាន index array ប៉ុន្តែអ្នកចង់ឱ្យ vertex នីមួយៗមានលក្ខណៈដាច់ដោយឡែកពីគ្នា (ឧ. ដោយសារអ្នកចង់ប្រើ normals ឬ colors ដាច់ដោយឡែកក្នុងមួយ face ជំនួសឱ្យក្នុងមួយ vertex) អ្នកអាចហៅ ``deindex()``។

.. tabs::
 .. code-tab:: gdscript GDScript

    st.deindex()

 .. code-tab:: csharp

    st.Deindex();

ប្រសិនបើអ្នកមិនបន្ថែម normals ផ្ទាល់ខ្លួនដោយខ្លួនឯងទេ អ្នកអាចបន្ថែមពួកវាដោយប្រើ ``generate_normals()`` ដែលគួរត្រូវបានហៅបន្ទាប់ពីបង្កើតធរណីមាត្រ និងមុនពេលបញ្ជូន mesh ដោយប្រើ ``commit()`` ឬ ``commit_to_arrays()``។ ការហៅ ``generate_normals(true)`` នឹងត្រឡប់ normals ដែលទទួលបាន។ គួរកត់សម្គាល់ថា ``generate_normals()`` ដំណើរការតែក្នុងករណីដែល primitive type ត្រូវបានកំណត់ទៅ ``Mesh.PRIMITIVE_TRIANGLES`` ប៉ុណ្ណោះ។

អ្នកអាចសម្គាល់ឃើញថា normal mapping ឬលក្ខណសម្បត្តិ material ផ្សេងទៀតមើលទៅខូចនៅលើ mesh ដែលបានបង្កើត។ នេះគឺដោយសារតែ normal mapping **តម្រូវឱ្យ** mesh មាន *tangents* ដែលដាច់ដោយឡែកពី *normals*។ អ្នកអាចបន្ថែម tangents ផ្ទាល់ខ្លួនដោយដៃ ឬបង្កើតពួកវាដោយស្វ័យប្រវត្តិជាមួយ ``generate_tangents()``។ វិធីសាស្ត្រនេះតម្រូវឱ្យ vertex នីមួយៗមាន UVs និង normals កំណត់រួចជាស្រេច។

.. tabs::
 .. code-tab:: gdscript GDScript

    st.generate_normals()
    st.generate_tangents()

    st.commit(mesh)

 .. code-tab:: csharp

    st.GenerateNormals();
    st.GenerateTangents();

តាមលំនាំដើម នៅពេលបង្កើត normals ពួកវានឹងត្រូវបានគណនាដោយផ្អែកលើ vertex នីមួយៗ (ពោលគឺពួកវានឹងជា "smooth normals")។ ប្រសិនបើអ្នកចង់បាន flat vertex normals (ពោលគឺ normal vector តែមួយក្នុងមួយ face) នៅពេលបន្ថែម vertices សូមហៅ ``add_smooth_group(i)`` ដែល ``i`` គឺជាលេខដាច់ដោយឡែកក្នុងមួយ vertex។ ``add_smooth_group()`` ចាំបាច់ត្រូវហៅខណៈពេលកំពុងបង្កើតធរណីមាត្រ ឧ. មុនការហៅ ``add_vertex()``។
