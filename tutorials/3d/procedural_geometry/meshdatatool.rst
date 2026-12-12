.. _doc_meshdatatool:

ការប្រើប្រាស់ MeshDataTool
==========================

:ref:`MeshDataTool <class_meshdatatool>` មិនត្រូវបានប្រើដើម្បីបង្កើតធរណីមាត្រទេ។ ប៉ុន្តែវាមានប្រយោជន៍សម្រាប់ការកែប្រែធរណីមាត្រដោយថាមវន្ត ឧទាហរណ៍ ប្រសិនបើអ្នកចង់សរសេរ script ដើម្បី tessellate សម្រួល ឬធ្វើឱ្យ meshes ខូចទ្រង់ទ្រាយ (deform)។

MeshDataTool មិនលឿនដូចការកែប្រែ arrays ដោយផ្ទាល់ដោយប្រើ :ref:`ArrayMesh <class_arraymesh>` នោះទេ។ ទោះជាយ៉ាងណាក៏ដោយ វាផ្តល់ព័ត៌មាន និងឧបករណ៍កាន់តែច្រើនដើម្បីធ្វើការជាមួយ meshes ជាង ArrayMesh។ នៅពេល MeshDataTool ត្រូវបានប្រើ វាគណនាទិន្នន័យ mesh ដែលមិនមាននៅក្នុង ArrayMeshes ដូចជា faces និង edges ដែលចាំបាច់សម្រាប់ក្បួនដោះស្រាយ mesh មួយចំនួន។ ប្រសិនបើអ្នកមិនត្រូវការព័ត៌មានបន្ថែមនេះទេ នោះការប្រើ ArrayMesh អាចប្រសើរជាង។

.. note:: MeshDataTool អាចប្រើបានតែលើ Meshes ដែលប្រើ PrimitiveType ``Mesh.PRIMITIVE_TRIANGLES`` ប៉ុណ្ណោះ។

យើងចាប់ផ្តើម MeshDataTool ពី ArrayMesh មួយដោយហៅ :ref:`create_from_surface() <class_meshdatatool_method_create_from_surface>`។ ប្រសិនបើមានទិន្នន័យដែលបានចាប់ផ្តើមរួចហើយនៅក្នុង MeshDataTool ការហៅ ``create_from_surface()`` នឹងសម្អាតវាឱ្យអ្នក។ ជាជម្រើស អ្នកអាចហៅ :ref:`clear() <class_meshdatatool_method_clear>` ដោយខ្លួនឯងមុនពេលប្រើ MeshDataTool ឡើងវិញ។

នៅក្នុងឧទាហរណ៍ខាងក្រោម សន្មត់ថា ArrayMesh មួយឈ្មោះ ``mesh`` ត្រូវបានបង្កើតរួចហើយ។ សូមមើល :ref:`មេរៀន ArrayMesh <doc_arraymesh>` សម្រាប់ឧទាហរណ៍នៃការបង្កើត mesh។

.. tabs::
 .. code-tab:: gdscript GDScript

    var mdt = MeshDataTool.new()
    mdt.create_from_surface(mesh, 0)

 .. code-tab:: csharp C#

    var mdt = new MeshDataTool();
    mdt.CreateFromSurface(mesh, 0);

``create_from_surface()`` ប្រើ vertex arrays ពី ArrayMesh ដើម្បីគណនា arrays បន្ថែមចំនួនពីរ មួយសម្រាប់ edges និងមួយសម្រាប់ faces សរុបទាំងអស់មាន arrays ចំនួនបី។

Edge គឺជាការតភ្ជាប់រវាង vertices ពីរណាមួយ។ Edge នីមួយៗនៅក្នុង edge array ផ្ទុកសេចក្តីយោងទៅកាន់ vertices ពីរដែលវាផ្សំឡើង និង faces រហូតដល់ពីរដែលវាស្ថិតនៅក្នុង។

Face គឺជាត្រីកោណដែលបង្កើតឡើងពី vertices បី និង edges ត្រូវគ្នាចំនួនបី។ Face នីមួយៗនៅក្នុង face array ផ្ទុកសេចក្តីយោងទៅកាន់ vertices បី និង edges បីដែលវាផ្សំឡើង។

Vertex array ផ្ទុកព័ត៌មាន edge, face, normal, color, tangent, uv, uv2, bone និង weight ដែលភ្ជាប់ជាមួយ vertex នីមួយៗ។

ដើម្បីចូលប្រើព័ត៌មានពី arrays ទាំងនេះ អ្នកប្រើអនុគមន៍ដែលមានទម្រង់ ``get_****()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    mdt.get_vertex_count() # Returns the number of vertices in the vertex array.
    mdt.get_vertex_faces(0) # Returns an array of faces that contain vertex[0].
    mdt.get_face_normal(1) # Calculates and returns the face normal of the second face.
    mdt.get_edge_vertex(10, 1) # Returns the second vertex comprising the edge at index 10.

 .. code-tab:: csharp C#

    mdt.GetVertexCount(); // Returns the number of vertices in the vertex array.
    mdt.GetVertexFaces(0); // Returns an array of faces that contain vertex[0].
    mdt.GetFaceNormal(1); // Calculates and returns the face normal of the second face.
    mdt.GetEdgeVertex(10, 1); // Returns the second vertex comprising the edge at index 10.

អ្វីដែលអ្នកជ្រើសរើសធ្វើជាមួយអនុគមន៍ទាំងនេះគឺអាស្រ័យលើអ្នក។ ករណីប្រើប្រាស់ទូទៅមួយគឺការរត់កាត់ vertices ទាំងអស់ ហើយបំប្លែងពួកវាតាមវិធីណាមួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    for i in range(mdt.get_vertex_count()):
        var vert = mdt.get_vertex(i)
        vert *= 2.0 # Scales the vertex by doubling its size.
        mdt.set_vertex(i, vert)

 .. code-tab:: csharp C#

    for (var i = 0; i < mdt.GetVertexCount(); i++)
    {
        Vector3 vert = mdt.GetVertex(i);
        vert *= 2.0f; // Scales the vertex by doubling its size.
        mdt.SetVertex(i, vert);
    }

ការកែប្រែទាំងនេះមិនត្រូវបានធ្វើនៅនឹងកន្លែង (in place) នៅលើ ArrayMesh ទេ។ ប្រសិនបើអ្នកកំពុងធ្វើបច្ចុប្បន្នភាព ArrayMesh ដែលមានស្រាប់ដោយថាមវន្ត ដំបូងត្រូវលុបផ្ទៃដែលមានស្រាប់មុនពេលបន្ថែមផ្ទៃថ្មីដោយប្រើ :ref:`commit_to_surface() <class_meshdatatool_method_commit_to_surface>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    mesh.clear_surfaces() # Deletes all of the mesh's surfaces.
    mdt.commit_to_surface(mesh)

 .. code-tab:: csharp C#

    mesh.ClearSurfaces(); // Deletes all of the mesh's surfaces.
    mdt.CommitToSurface(mesh);

ខាងក្រោមនេះគឺជាឧទាហរណ៍ពេញលេញដែលប្រែ mesh រាងស្វ៊ែរឈ្មោះ ``mesh`` ទៅជាដុំរូបរាងខូចទ្រង់ទ្រាយដោយចៃដន្យ ពេញលេញជាមួយនឹង normals និងពណ៌ vertex ដែលបានធ្វើបច្ចុប្បន្នភាព។ សូមមើល :ref:`មេរៀន ArrayMesh <doc_arraymesh>` សម្រាប់របៀបបង្កើត mesh មូលដ្ឋាន។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    var fnl = FastNoiseLite.new()
    var mdt = MeshDataTool.new()

    func _ready():
        fnl.frequency = 0.7

        mdt.create_from_surface(mesh, 0)

        for i in range(mdt.get_vertex_count()):
            var vertex = mdt.get_vertex(i).normalized()
            # Scale the vertices using noise.
            vertex = vertex * (fnl.get_noise_3dv(vertex) * 0.5 + 0.75)
            mdt.set_vertex(i, vertex)

        # Calculate the vertex normals, face-by-face.
        for i in range(mdt.get_face_count()):
            # Get the index in the vertex array.
            var a = mdt.get_face_vertex(i, 0)
            var b = mdt.get_face_vertex(i, 1)
            var c = mdt.get_face_vertex(i, 2)
            # Get the vertex position using the vertex index.
            var ap = mdt.get_vertex(a)
            var bp = mdt.get_vertex(b)
            var cp = mdt.get_vertex(c)
            # Calculate the normal of the face.
            var n = (bp - cp).cross(ap - bp).normalized()
            # Add this face normal to the current vertex normals.
            # This will not result in perfect normals, but it will be close.
            mdt.set_vertex_normal(a, n + mdt.get_vertex_normal(a))
            mdt.set_vertex_normal(b, n + mdt.get_vertex_normal(b))
            mdt.set_vertex_normal(c, n + mdt.get_vertex_normal(c))

        # Run through the vertices one last time to normalize their normals and
        # set the vertex colors to these new normals.
        for i in range(mdt.get_vertex_count()):
            var v = mdt.get_vertex_normal(i).normalized()
            mdt.set_vertex_normal(i, v)
            mdt.set_vertex_color(i, Color(v.x, v.y, v.z))

        mesh.clear_surfaces()
        mdt.commit_to_surface(mesh)

 .. code-tab:: csharp C#

    using Godot;

    public partial class MyMeshInstance3D : MeshInstance3D
    {
        MeshDataTool mdt = new MeshDataTool();
        FastNoiseLite fnl = new FastNoiseLite();

        public override void _Ready()
        {
            fnl.Frequency = 0.7f;

            ArrayMesh mesh = Mesh as ArrayMesh; // The mesh assigned the MeshInstance3D needs to be an ArrayMesh.
            mdt.CreateFromSurface(mesh, 0);

            for (var i = 0; i < mdt.GetVertexCount(); i++)
            {
                Vector3 vertex = mdt.GetVertex(i).Normalized();
                // Scale the vertices using noise.
                vertex = vertex * (fnl.GetNoise3Dv(vertex) * 0.5f + 0.75f);
                mdt.SetVertex(i, vertex);
            }

            // Calculate the vertex normals, face-by-face.
            for (var i = 0; i < mdt.GetFaceCount(); i++)
            {
                // Get the index in the vertex array.
                var a = mdt.GetFaceVertex(i, 0);
                var b = mdt.GetFaceVertex(i, 1);
                var c = mdt.GetFaceVertex(i, 2);
                // Get the vertex position using the vertex index.
                var ap = mdt.GetVertex(a);
                var bp = mdt.GetVertex(b);
                var cp = mdt.GetVertex(c);
                // Calculate the normal of the face.
                var n = (bp - cp).Cross(ap - bp).Normalized();
                // Add this face normal to the current vertex normals.
                // This will not result in perfect normals, but it will be close.
                mdt.SetVertexNormal(a, n + mdt.GetVertexNormal(a));
                mdt.SetVertexNormal(b, n + mdt.GetVertexNormal(b));
                mdt.SetVertexNormal(c, n + mdt.GetVertexNormal(c));
            }

            // Run through the vertices one last time to normalize their normals and
            // set the vertex colors to these new normals.
            for (var i = 0; i < mdt.GetVertexCount(); i++)
            {
                var v = mdt.GetVertexNormal(i).Normalized();
                mdt.SetVertexNormal(i, v);
                mdt.SetVertexColor(i, new Color(v.X, v.Y, v.Z));
            }

            mesh.ClearSurfaces();
            mdt.CommitToSurface(mesh);
        }
    }
