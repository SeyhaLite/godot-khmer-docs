.. _doc_arraymesh:

ការប្រើប្រាស់ ArrayMesh
=======================

មេរៀននេះនឹងបង្ហាញពីមូលដ្ឋានគ្រឹះនៃការប្រើប្រាស់ :ref:`ArrayMesh <class_arraymesh>`។

ដើម្បីធ្វើដូច្នេះ យើងនឹងប្រើអនុគមន៍ :ref:`add_surface_from_arrays() <class_ArrayMesh_method_add_surface_from_arrays>` ដែលទទួលយកប៉ារ៉ាម៉ែត្ររហូតដល់ប្រាំ។ ប៉ារ៉ាម៉ែត្រពីរដំបូងគឺចាំបាច់ ខណៈប៉ារ៉ាម៉ែត្របីចុងក្រោយគឺជាជម្រើស (optional)។

ប៉ារ៉ាម៉ែត្រទីមួយគឺ ``PrimitiveType`` ដែលជាគោលគំនិតរបស់ OpenGL ដែលណែនាំ GPU អំពីរបៀបរៀបចំ primitive ដោយផ្អែកលើ vertices ដែលបានផ្តល់ឱ្យ ពោលគឺថាតើពួកវាតំណាងឱ្យត្រីកោណ បន្ទាត់ ចំណុច ជាដើម។ សូមមើល :ref:`Mesh.PrimitiveType <enum_Mesh_PrimitiveType>` សម្រាប់ជម្រើសដែលមាន។

ប៉ារ៉ាម៉ែត្រទីពីរ ``arrays`` គឺជា Array ពិតប្រាកដដែលរក្សាទុកព័ត៌មានរបស់ mesh។ Array នេះគឺជា Godot array ធម្មតាដែលត្រូវបានបង្កើតដោយសញ្ញាដង្កៀបទទេ ``[]``។ វាផ្ទុក ``Packed**Array`` (ឧ. PackedVector3Array, PackedInt32Array ជាដើម) សម្រាប់ប្រភេទព័ត៌មាននីមួយៗដែលនឹងត្រូវប្រើដើម្បីបង្កើតផ្ទៃ (surface)។

ធាតុទូទៅនៃ ``arrays`` ត្រូវបានរាយខាងក្រោម រួមជាមួយនឹងទីតាំងដែលពួកវាត្រូវតែមាននៅក្នុង ``arrays``។ សូមមើល :ref:`Mesh.ArrayType <enum_Mesh_ArrayType>` សម្រាប់បញ្ជីពេញលេញ។


.. list-table::
    :class: wrap-normal
    :width: 100%
    :widths: auto
    :header-rows: 1

    * - លិបិក្រម (Index)
      - Mesh.ArrayType Enum
      - ប្រភេទ Array

    * - 0
      - ``ARRAY_VERTEX``
      - :ref:`PackedVector3Array <class_PackedVector3Array>` ឬ :ref:`PackedVector2Array <class_PackedVector2Array>`

    * - 1
      - ``ARRAY_NORMAL``
      - :ref:`PackedVector3Array <class_PackedVector3Array>`

    * - 2
      - ``ARRAY_TANGENT``
      - :ref:`PackedFloat32Array <class_PackedFloat32Array>` ឬ :ref:`PackedFloat64Array <class_PackedFloat64Array>` នៃក្រុម floats ចំនួន 4។ floats 3 ដំបូងកំណត់ tangent ហើយ float ចុងក្រោយកំណត់ទិសដៅ binormal ជា -1 ឬ 1។

    * - 3
      - ``ARRAY_COLOR``
      - :ref:`PackedColorArray <class_PackedColorArray>`

    * - 4
      - ``ARRAY_TEX_UV``
      - :ref:`PackedVector2Array <class_PackedVector2Array>` ឬ :ref:`PackedVector3Array <class_PackedVector3Array>`

    * - 5
      - ``ARRAY_TEX_UV2``
      - :ref:`PackedVector2Array <class_PackedVector2Array>` ឬ :ref:`PackedVector3Array <class_PackedVector3Array>`

    * - 10
      - ``ARRAY_BONES``
      - :ref:`PackedFloat32Array <class_PackedFloat32Array>` នៃក្រុម floats ចំនួន 4 ឬ :ref:`PackedInt32Array <class_PackedInt32Array>` នៃក្រុម ints ចំនួន 4។ ក្រុមនីមួយៗរាយលិបិក្រមនៃឆ្អឹង (bones) ចំនួន 4 ដែលប៉ះពាល់ដល់ vertex មួយ។

    * - 11
      - ``ARRAY_WEIGHTS``
      - :ref:`PackedFloat32Array <class_PackedFloat32Array>` ឬ :ref:`PackedFloat64Array <class_PackedFloat64Array>` នៃក្រុម floats ចំនួន 4។ float នីមួយៗរាយបរិមាណទម្ងន់ដែលឆ្អឹងត្រូវគ្នានៅក្នុង ``ARRAY_BONES`` មាននៅលើ vertex មួយ។

    * - 12
      - ``ARRAY_INDEX``
      - :ref:`PackedInt32Array <class_PackedInt32Array>`

ក្នុងករណីភាគច្រើននៅពេលបង្កើត mesh យើងកំណត់វាដោយទីតាំង vertex របស់វា។ ដូច្នេះជាធម្មតា array នៃ vertices (នៅលិបិក្រម 0) គឺចាំបាច់ ខណៈដែល index array (នៅលិបិក្រម 12) គឺជាជម្រើស ហើយនឹងត្រូវប្រើតែក្នុងករណីដែលបានបញ្ចូលប៉ុណ្ណោះ។ វាក៏អាចបង្កើត mesh ដោយប្រើតែ index array និងគ្មាន vertex array ផងដែរ ប៉ុន្តែនោះគឺហួសពីវិសាលភាពនៃមេរៀននេះ។

Arrays ផ្សេងទៀតទាំងអស់ផ្ទុកព័ត៌មានអំពី vertices។ ពួកវាជាជម្រើស ហើយនឹងត្រូវប្រើតែក្នុងករណីដែលបានបញ្ចូលប៉ុណ្ណោះ។ Arrays មួយចំនួនទាំងនេះ (ឧ. ``ARRAY_COLOR``) ប្រើធាតុមួយក្នុងមួយ vertex ដើម្បីផ្តល់ព័ត៌មានបន្ថែមអំពី vertices។ ពួកវាត្រូវតែមានទំហំដូចគ្នានឹង vertex array។ Arrays ផ្សេងទៀត (ឧ. ``ARRAY_TANGENT``) ប្រើធាតុបួនដើម្បីពិពណ៌នា vertex តែមួយ។ ទាំងនេះត្រូវតែធំជាង vertex array បួនដងគត់។

សម្រាប់ការប្រើប្រាស់ធម្មតា ប៉ារ៉ាម៉ែត្របីចុងក្រោយនៅក្នុង :ref:`add_surface_from_arrays() <class_arraymesh_method_add_surface_from_arrays>` ជាធម្មតាត្រូវបានទុកឱ្យទទេ។

ការដំឡើង ArrayMesh
------------------

នៅក្នុង editor សូមបង្កើត :ref:`MeshInstance3D <class_meshinstance3d>` ហើយបន្ថែម :ref:`ArrayMesh <class_arraymesh>` ទៅឱ្យវានៅក្នុង Inspector។ ជាធម្មតា ការបន្ថែម ArrayMesh នៅក្នុង editor មិនមានប្រយោជន៍ទេ ប៉ុន្តែក្នុងករណីនេះវាអនុញ្ញាតឱ្យយើងចូលប្រើ ArrayMesh ពីកូដដោយមិនចាំបាច់បង្កើតថ្មី។

បន្ទាប់មក បន្ថែម script ទៅឱ្យ MeshInstance3D។

នៅក្រោម ``_ready()`` សូមបង្កើត Array ថ្មីមួយ។

.. tabs::
  .. code-tab:: gdscript GDScript

    var surface_array = []

  .. code-tab:: csharp C#

    Godot.Collections.Array surfaceArray = [];

នេះនឹងជា array ដែលយើងរក្សាទុកព័ត៌មានផ្ទៃរបស់យើង - វានឹងផ្ទុក arrays ទិន្នន័យទាំងអស់ដែលផ្ទៃត្រូវការ។ Godot នឹងរំពឹងថាវាមានទំហំ ``Mesh.ARRAY_MAX`` ដូច្នេះសូមផ្លាស់ប្តូរទំហំវាឱ្យសមស្រប។

.. tabs::
 .. code-tab:: gdscript GDScript

    var surface_array = []
    surface_array.resize(Mesh.ARRAY_MAX)

 .. code-tab:: csharp C#

    Godot.Collections.Array surfaceArray = [];
    surfaceArray.Resize((int)Mesh.ArrayType.Max);

បន្ទាប់មកបង្កើត arrays សម្រាប់ប្រភេទទិន្នន័យនីមួយៗដែលអ្នកនឹងប្រើ។

.. tabs::
 .. code-tab:: gdscript GDScript

    var verts = PackedVector3Array()
    var uvs = PackedVector2Array()
    var normals = PackedVector3Array()
    var indices = PackedInt32Array()

 .. code-tab:: csharp C#

    List<Vector3> verts = [];
    List<Vector2> uvs = [];
    List<Vector3> normals = [];
    List<int> indices = [];

នៅពេលដែលអ្នកបានបំពេញ arrays ទិន្នន័យរបស់អ្នកជាមួយនឹងធរណីមាត្ររបស់អ្នកហើយ អ្នកអាចបង្កើត mesh ដោយបន្ថែម array នីមួយៗទៅក្នុង ``surface_array`` ហើយបន្ទាប់មកបញ្ជូន (commit) ទៅ mesh។

.. tabs::
 .. code-tab:: gdscript GDScript

    surface_array[Mesh.ARRAY_VERTEX] = verts
    surface_array[Mesh.ARRAY_TEX_UV] = uvs
    surface_array[Mesh.ARRAY_NORMAL] = normals
    surface_array[Mesh.ARRAY_INDEX] = indices

    # No blendshapes, lods, or compression used.
    mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, surface_array)

 .. code-tab:: csharp C#

    surfaceArray[(int)Mesh.ArrayType.Vertex] = verts.ToArray();
    surfaceArray[(int)Mesh.ArrayType.TexUV] = uvs.ToArray();
    surfaceArray[(int)Mesh.ArrayType.Normal] = normals.ToArray();
    surfaceArray[(int)Mesh.ArrayType.Index] = indices.ToArray();

    var arrMesh = Mesh as ArrayMesh;
    if (arrMesh != null)
    {
        // No blendshapes, lods, or compression used.
        arrMesh.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles, surfaceArray);
    }

.. note:: នៅក្នុងឧទាហរណ៍នេះ យើងបានប្រើ ``Mesh.PRIMITIVE_TRIANGLES`` ប៉ុន្តែអ្នកអាចប្រើ primitive type ណាមួយដែលមានពី mesh បាន។

បញ្ចូលគ្នា កូដពេញលេញមើលទៅដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    func _ready():
        var surface_array = []
        surface_array.resize(Mesh.ARRAY_MAX)

        # PackedVector**Arrays for mesh construction.
        var verts = PackedVector3Array()
        var uvs = PackedVector2Array()
        var normals = PackedVector3Array()
        var indices = PackedInt32Array()

        #######################################
        ## Insert code here to generate mesh ##
        #######################################

        # Assign arrays to surface array.
        surface_array[Mesh.ARRAY_VERTEX] = verts
        surface_array[Mesh.ARRAY_TEX_UV] = uvs
        surface_array[Mesh.ARRAY_NORMAL] = normals
        surface_array[Mesh.ARRAY_INDEX] = indices

        # Create mesh surface from mesh array.
        # No blendshapes, lods, or compression used.
        mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, surface_array)

 .. code-tab:: csharp C#

    public partial class MyMeshInstance3D : MeshInstance3D
    {
        public override void _Ready()
        {
            Godot.Collections.Array surfaceArray = [];
            surfaceArray.Resize((int)Mesh.ArrayType.Max);

            // C# arrays cannot be resized or expanded, so use Lists to create geometry.
            List<Vector3> verts = [];
            List<Vector2> uvs = [];
            List<Vector3> normals = [];
            List<int> indices = [];

            /***********************************
            * Insert code here to generate mesh.
            * *********************************/

            // Convert Lists to arrays and assign to surface array
            surfaceArray[(int)Mesh.ArrayType.Vertex] = verts.ToArray();
            surfaceArray[(int)Mesh.ArrayType.TexUV] = uvs.ToArray();
            surfaceArray[(int)Mesh.ArrayType.Normal] = normals.ToArray();
            surfaceArray[(int)Mesh.ArrayType.Index] = indices.ToArray();

            var arrMesh = Mesh as ArrayMesh;
            if (arrMesh != null)
            {
                // Create mesh surface from mesh array
                // No blendshapes, lods, or compression used.
                arrMesh.AddSurfaceFromArrays(Mesh.PrimitiveType.Triangles, surfaceArray);
            }
        }
    }


កូដដែលនៅចំកណ្តាលអាចជាអ្វីក៏បានដែលអ្នកចង់បាន។ ខាងក្រោមនេះយើងនឹងបង្ហាញកូដឧទាហរណ៍មួយចំនួនសម្រាប់បង្កើតរូបរាង ដោយចាប់ផ្តើមជាមួយចតុកោណកែង។

ការបង្កើតចតុកោណកែង
------------------

ដោយសារយើងកំពុងប្រើ ``Mesh.PRIMITIVE_TRIANGLES`` ដើម្បីបង្ហាញ យើងនឹងបង្កើតចតុកោណកែងដោយប្រើត្រីកោណ។

ចតុកោណកែងត្រូវបានបង្កើតឡើងដោយត្រីកោណពីរដែលប្រើ vertices បួនរួមគ្នា។ សម្រាប់ឧទាហរណ៍របស់យើង យើងនឹងបង្កើតចតុកោណកែងដែលមានចំណុចកំពូលខាងឆ្វេងនៅ ``(0, 0, 0)`` ជាមួយទទឹង និងបណ្តោយស្មើមួយ ដូចបង្ហាញខាងក្រោម៖

.. image:: img/array_mesh_rectangle_as_triangles.webp
  :scale: 33%
  :alt: ចតុកោណកែងដែលបង្កើតឡើងពីត្រីកោណពីរដែលប្រើ vertices បួនរួមគ្នា។

ដើម្បីគូរចតុកោណកែងនេះ សូមកំណត់កូអរដោណេនៃ vertex នីមួយៗនៅក្នុង array ``verts``។

.. tabs::
  .. code-tab:: gdscript GDScript

    verts = PackedVector3Array([
            Vector3(0, 0, 0),
            Vector3(0, 0, 1),
            Vector3(1, 0, 0),
            Vector3(1, 0, 1),
        ])

  .. code-tab:: csharp C#

    verts.AddRange(new Vector3[]
    {
        new Vector3(0, 0, 0),
        new Vector3(0, 0, 1),
        new Vector3(1, 0, 0),
        new Vector3(1, 0, 1),
    });

Array ``uvs`` ជួយពិពណ៌នាថាតើផ្នែកណានៃ texture គួរតែដាក់នៅលើ mesh។ តម្លៃមានចន្លោះពី 0 ដល់ 1។ អាស្រ័យលើ texture របស់អ្នក អ្នកប្រហែលជាចង់ផ្លាស់ប្តូរតម្លៃទាំងនេះ។

.. tabs::
  .. code-tab:: gdscript GDScript

    uvs = PackedVector2Array([
            Vector2(0, 0),
            Vector2(1, 0),
            Vector2(0, 1),
            Vector2(1, 1),
        ])

  .. code-tab:: csharp C#

    uvs.AddRange(new Vector2[]
    {
        new Vector2(0, 0),
        new Vector2(1, 0),
        new Vector2(0, 1),
        new Vector2(1, 1),
    });

Array ``normals`` ត្រូវបានប្រើដើម្បីពិពណ៌នាទិសដៅដែល vertices បែរមុខទៅ ហើយត្រូវបានប្រើក្នុងការគណនាពន្លឺ។ សម្រាប់ឧទាហរណ៍នេះ យើងនឹងកំណត់លំនាំដើមទៅទិសដៅ ``Vector3.UP``។

.. tabs::
  .. code-tab:: gdscript GDScript

    normals = PackedVector3Array([
            Vector3.UP,
            Vector3.UP,
            Vector3.UP,
            Vector3.UP,
        ])

  .. code-tab:: csharp C#

    normals.AddRange(new Vector3[]
    {
        Vector3.Up,
        Vector3.Up,
        Vector3.Up,
        Vector3.Up,
    });

Array ``indices`` កំណត់លំដាប់ដែល vertices ត្រូវបានគូរ។ Godot បង្ហាញរូបភាពតាមទិសដៅ *ស្របទ្រនិចនាឡិកា* (clockwise) ដែលមានន័យថាយើងត្រូវបញ្ជាក់ vertices នៃត្រីកោណដែលយើងចង់គូរតាមលំដាប់ស្របទ្រនិចនាឡិកា។

ឧទាហរណ៍ ដើម្បីគូរត្រីកោណដំបូង យើងនឹងចង់គូរ vertices ``(0, 0, 0)``, ``(1, 0, 0)`` និង ``(0, 0, 1)`` តាមលំដាប់នោះ។ នេះគឺដូចគ្នានឹងការគូរ ``vert[0]``, ``vert[2]`` និង ``vert[1]`` ពោលគឺលិបិក្រម 0, 2 និង 1 នៅក្នុង array ``verts``។ តម្លៃលិបិក្រមទាំងនេះគឺជាអ្វីដែល array ``indices`` កំណត់។

.. list-table::
   :header-rows: 1
   :widths: auto

   * - លិបិក្រម (Index)
     - ``verts[Index]``
     - ``uvs[Index]``
     - ``normals[Index]``

   * - 0
     - (0, 0, 0)
     - (0, 0)
     - Vector3.UP

   * - 1
     - (0, 0, 1)
     - (1, 0)
     - Vector3.UP

   * - 2
     - (1, 0, 0)
     - (0, 1)
     - Vector3.UP

   * - 3
     - (1, 0, 1)
     - (1, 1)
     - Vector3.UP

.. tabs::
  .. code-tab:: gdscript GDScript

    indices = PackedInt32Array([
            0, 2, 1, # Draw the first triangle.
            2, 3, 1, # Draw the second triangle.
        ])

  .. code-tab:: csharp C#

    indices.AddRange(new int[]
    {
        0, 2, 1, // Draw the first triangle.
        2, 3, 1, // Draw the second triangle.
    });

បញ្ចូលគ្នា កូដបង្កើតចតុកោណកែងមើលទៅដូចនេះ៖

.. tabs::
  .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    func _ready():

      # Insert setting up the PackedVector**Arrays here.

      verts = PackedVector3Array([
              Vector3(0, 0, 0),
              Vector3(0, 0, 1),
              Vector3(1, 0, 0),
              Vector3(1, 0, 1),
          ])

      uvs = PackedVector2Array([
              Vector2(0, 0),
              Vector2(1, 0),
              Vector2(0, 1),
              Vector2(1, 1),
          ])

      normals = PackedVector3Array([
              Vector3.UP,
              Vector3.UP,
              Vector3.UP,
              Vector3.UP,
          ])

      indices = PackedInt32Array([
              0, 2, 1,
              2, 3, 1,
          ])

      # Insert committing to the ArrayMesh here.

  .. code-tab:: csharp C#

    using System.Collections.Generic;

    public partial class MeshInstance3d : MeshInstance3D
    {
      public override void _Ready()
      {
          // Insert setting up the surface array and lists here.

          verts.AddRange(new Vector3[]
          {
              new Vector3(0, 0, 0),
              new Vector3(0, 0, 1),
              new Vector3(1, 0, 0),
              new Vector3(1, 0, 1),
          });

          uvs.AddRange(new Vector2[]
          {
              new Vector2(0, 0),
              new Vector2(1, 0),
              new Vector2(0, 1),
              new Vector2(1, 1),
          });

          normals.AddRange(new Vector3[]
          {
              Vector3.Up,
              Vector3.Up,
              Vector3.Up,
              Vector3.Up,
          });

          indices.AddRange(new int[]
          {
              0, 2, 1,
              2, 3, 1,
          });

          // Insert committing to the ArrayMesh here.
      }
    }

សម្រាប់ឧទាហរណ៍ស្មុគស្មាញជាងនេះ សូមមើលផ្នែកបង្កើតស្វ៊ែរខាងក្រោម។

ការបង្កើតស្វ៊ែរ
---------------

នេះគឺជាកូដគំរូសម្រាប់បង្កើតស្វ៊ែរ។ ទោះបីជាកូដត្រូវបានបង្ហាញជា GDScript ក៏ដោយ មិនមានអ្វីដែលជាក់លាក់សម្រាប់ Godot អំពីវិធីសាស្ត្របង្កើតវាឡើយ។ ការអនុវត្តនេះមិនមានអ្វីទាក់ទងជាពិសេសជាមួយ ArrayMeshes ទេ ហើយគ្រាន់តែជាវិធីសាស្ត្រទូទៅក្នុងការបង្កើតស្វ៊ែរប៉ុណ្ណោះ។ ប្រសិនបើអ្នកមានបញ្ហាក្នុងការយល់ដឹងពីវា ឬចង់ស្វែងយល់បន្ថែមអំពី procedural geometry ជាទូទៅ អ្នកអាចប្រើមេរៀនណាមួយដែលអ្នករកឃើញនៅលើអ៊ីនធឺណិត។

.. tabs::
 .. code-tab:: gdscript GDScript

    extends MeshInstance3D

    var rings = 50
    var radial_segments = 50
    var radius = 1

    func _ready():

        # Insert setting up the PackedVector**Arrays here.

        # Vertex indices.
        var thisrow = 0
        var prevrow = 0
        var point = 0

        # Loop over rings.
        for i in range(rings + 1):
            var v = float(i) / rings
            var w = sin(PI * v)
            var y = cos(PI * v)

            # Loop over segments in ring.
            for j in range(radial_segments + 1):
                var u = float(j) / radial_segments
                var x = sin(u * PI * 2.0)
                var z = cos(u * PI * 2.0)
                var vert = Vector3(x * radius * w, y * radius, z * radius * w)
                verts.append(vert)
                normals.append(vert.normalized())
                uvs.append(Vector2(u, v))
                point += 1

                # Create triangles in ring using indices.
                if i > 0 and j > 0:
                    indices.append(prevrow + j - 1)
                    indices.append(prevrow + j)
                    indices.append(thisrow + j - 1)

                    indices.append(prevrow + j)
                    indices.append(thisrow + j)
                    indices.append(thisrow + j - 1)

            prevrow = thisrow
            thisrow = point

      # Insert committing to the ArrayMesh here.

 .. code-tab:: csharp C#

    public partial class MyMeshInstance3D : MeshInstance3D
    {
        private int _rings = 50;
        private int _radialSegments = 50;
        private float _radius = 1;

        public override void _Ready()
        {
            // Insert setting up the surface array and lists here.

            // Vertex indices.
            var thisRow = 0;
            var prevRow = 0;
            var point = 0;

            // Loop over rings.
            for (var i = 0; i < _rings + 1; i++)
            {
                var v = ((float)i) / _rings;
                var w = Mathf.Sin(Mathf.Pi * v);
                var y = Mathf.Cos(Mathf.Pi * v);

                // Loop over segments in ring.
                for (var j = 0; j < _radialSegments + 1; j++)
                {
                    var u = ((float)j) / _radialSegments;
                    var x = Mathf.Sin(u * Mathf.Pi * 2);
                    var z = Mathf.Cos(u * Mathf.Pi * 2);
                    var vert = new Vector3(x * _radius * w, y * _radius, z * _radius * w);
                    verts.Add(vert);
                    normals.Add(vert.Normalized());
                    uvs.Add(new Vector2(u, v));
                    point += 1;

                    // Create triangles in ring using indices.
                    if (i > 0 && j > 0)
                    {
                        indices.Add(prevRow + j - 1);
                        indices.Add(prevRow + j);
                        indices.Add(thisRow + j - 1);

                        indices.Add(prevRow + j);
                        indices.Add(thisRow + j);
                        indices.Add(thisRow + j - 1);
                    }
                }

                prevRow = thisRow;
                thisRow = point;
            }

            // Insert committing to the ArrayMesh here.
        }
    }

ការរក្សាទុក
-----------

ជាចុងក្រោយ យើងអាចប្រើ class :ref:`ResourceSaver <class_resourcesaver>` ដើម្បីរក្សាទុក ArrayMesh។ នេះមានប្រយោជន៍នៅពេលអ្នកចង់បង្កើត mesh ហើយបន្ទាប់មកប្រើវានៅពេលក្រោយដោយមិនចាំបាច់បង្កើតវាឡើងវិញ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Saves mesh to a .tres file with compression enabled.
    ResourceSaver.save(mesh, "res://sphere.tres", ResourceSaver.FLAG_COMPRESS)

 .. code-tab:: csharp C#

    // Saves mesh to a .tres file with compression enabled.
    ResourceSaver.Save(Mesh, "res://sphere.tres", ResourceSaver.SaverFlags.Compress);
