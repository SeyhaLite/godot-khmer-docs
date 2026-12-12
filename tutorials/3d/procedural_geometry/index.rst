:allow_comments: False

.. _doc_procedural_geometry:

ធរណីមាត្របែប Procedural (Procedural geometry)
==============================================

មានវិធីជាច្រើនដើម្បីបង្កើតធរណីមាត្របែប procedural នៅក្នុង Godot។ នៅក្នុងស៊េរីមេរៀននេះ យើងនឹងស្វែងយល់ពីវិធីមួយចំនួនក្នុងចំណោមនោះ។ បច្ចេកទេសនីមួយៗមានអត្ថប្រយោជន៍ និងគុណវិបត្តិផ្ទាល់ខ្លួន ដូច្នេះវាជាការល្អបំផុតក្នុងការយល់ដឹងពីបច្ចេកទេសនីមួយៗ និងរបៀបដែលវាអាចមានប្រយោជន៍ក្នុងស្ថានភាពជាក់លាក់ណាមួយ។

.. toctree::
   :maxdepth: 1
   :name: toc-procedural_geometry

   arraymesh
   meshdatatool
   surfacetool
   immediatemesh

.. note::

      វិធីសាស្ត្របង្កើតធរណីមាត្របែប procedural ទាំងអស់ដែលបានពិពណ៌នានៅទីនេះដំណើរការនៅលើ CPU។ Godot មិនទាន់គាំទ្រការបង្កើតធរណីមាត្រនៅលើ GPU នៅឡើយទេ។

តើធរណីមាត្រ (Geometry) គឺជាអ្វី?
---------------------------------

ធរណីមាត្រគឺជាវិធីនិយាយបែបបច្ចេកទេសសម្រាប់ពាក្យថារូបរាង។ នៅក្នុងក្រាហ្វិកកុំព្យូទ័រ ធរណីមាត្រជាធម្មតាត្រូវបានតំណាងដោយ array នៃទីតាំងដែលហៅថា "vertices"។ នៅក្នុង Godot ធរណីមាត្រត្រូវបានតំណាងដោយ Meshes។

តើ Mesh គឺជាអ្វី?
------------------

អ្វីៗជាច្រើននៅក្នុង Godot មានពាក្យថា mesh នៅក្នុងឈ្មោះរបស់ពួកវា៖ :ref:`Mesh <class_Mesh>`, :ref:`ArrayMesh <class_ArrayMesh>`, :ref:`ImmediateMesh <class_ImmediateMesh>`, :ref:`MeshInstance3D <class_MeshInstance3D>`, :ref:`MultiMesh <class_MultiMesh>` និង :ref:`MultiMeshInstance3D <class_MultiMeshInstance3D>`។ ខណៈពេលដែលពួកវាទាំងអស់សុទ្ធតែទាក់ទងគ្នា ពួកវាមានការប្រើប្រាស់ខុសគ្នាបន្តិចបន្តួច។

Meshes និង ArrayMeshes គឺជាធនធាន (resources) ដែលត្រូវបានគូរដោយប្រើ node MeshInstance3D។ ធនធានដូចជា Meshes និង ArrayMeshes មិនអាចបន្ថែមទៅក្នុង scene ដោយផ្ទាល់បានទេ។ MeshInstance3D តំណាងឱ្យ instance មួយនៃ mesh នៅក្នុង scene របស់អ្នក។ អ្នកអាចប្រើ mesh តែមួយឡើងវិញនៅក្នុង MeshInstance3Ds ច្រើនដើម្បីគូរវានៅផ្នែកផ្សេងៗនៃ scene របស់អ្នកជាមួយនឹង materials ឬការបំប្លែង (scale, rotation, position ជាដើម) ខុសៗគ្នា។

ប្រសិនបើអ្នកនឹងគូរវត្ថុដូចគ្នាច្រើនដង វាអាចមានប្រយោជន៍ក្នុងការប្រើ MultiMesh ជាមួយនឹង MultiMeshInstance3D។ MultiMeshInstance3Ds គូរ meshes រាប់ពាន់ដងដោយចំណាយធនធានតិចបំផុត តាមរយៈការទាញយកប្រយោជន៍ពី hardware instancing។ គុណវិបត្តិនៃការប្រើ MultiMeshInstance3D គឺថាផ្ទៃ (surfaces) នីមួយៗនៃ mesh របស់អ្នកត្រូវបានកំណត់ត្រឹម material តែមួយសម្រាប់ instances ទាំងអស់។ វាប្រើ instance array ដើម្បីរក្សាទុកពណ៌ និងការបំប្លែងខុសៗគ្នាសម្រាប់ instance នីមួយៗ ប៉ុន្តែ instances ទាំងអស់នៃផ្ទៃនីមួយៗប្រើ material ដូចគ្នា។

អ្វីទៅជា Mesh
-------------

Mesh មួយត្រូវបានបង្កើតឡើងពីផ្ទៃ (surfaces) មួយ ឬច្រើន។ ផ្ទៃគឺជា array ដែលបង្កើតឡើងពី sub-arrays ច្រើនដែលផ្ទុក vertices, normals, UVs ជាដើម។ ជាធម្មតា ដំណើរការនៃការបង្កើតផ្ទៃ និង meshes ត្រូវបានលាក់ពីអ្នកប្រើប្រាស់នៅក្នុង :ref:`RenderingServer <class_RenderingServer>` ប៉ុន្តែជាមួយ ArrayMeshes អ្នកប្រើប្រាស់អាចបង្កើត Mesh ដោយដៃដោយបញ្ជូន array ដែលផ្ទុកព័ត៌មានផ្ទៃ។

ផ្ទៃ (Surfaces)
~~~~~~~~~~~~~~~~

ផ្ទៃនីមួយៗមាន material ផ្ទាល់ខ្លួនរបស់វា។ ជាជម្រើស អ្នកអាចជំនួស material សម្រាប់ផ្ទៃទាំងអស់នៅក្នុង Mesh នៅពេលអ្នកប្រើ MeshInstance3D ដោយប្រើលក្ខណសម្បត្តិ :ref:`material_override <class_GeometryInstance3D_property_material_override>`។

Surface array
~~~~~~~~~~~~~

Surface array គឺជា array ដែលមានប្រវែង ``ArrayMesh.ARRAY_MAX``។ ទីតាំងនីមួយៗនៅក្នុង array ត្រូវបានបំពេញដោយ sub-array ដែលផ្ទុកព័ត៌មានសម្រាប់ vertex នីមួយៗ។ ឧទាហរណ៍ array ដែលស្ថិតនៅ ``ArrayMesh.ARRAY_NORMAL`` គឺជា :ref:`PackedVector3Array <class_PackedVector3Array>` នៃ vertex normals។ សូមមើល :ref:`Mesh.ArrayType <enum_Mesh_ArrayType>` សម្រាប់ព័ត៌មានបន្ថែម។

Surface array អាចជាប្រភេទ indexed ឬ non-indexed។ ការបង្កើត non-indexed array គឺងាយស្រួលដូចជាការមិនផ្តល់ array នៅត្រង់លិបិក្រម ``ArrayMesh.ARRAY_INDEX``។ Non-indexed array រក្សាទុកព័ត៌មាន vertex ដាច់ដោយឡែកសម្រាប់រាល់ត្រីកោណ ដែលមានន័យថានៅពេលត្រីកោណពីរប្រើ vertex រួមគ្នា vertex នោះត្រូវបានចម្លងទុកស្ទួននៅក្នុង array។ Indexed surface array រក្សាទុកតែព័ត៌មាន vertex សម្រាប់ vertex ដាច់ដោយឡែកនីមួយៗប៉ុណ្ណោះ ហើយបន្ទាប់មកក៏រក្សាទុក array នៃ indices ដែលគូសបញ្ជាក់ពីរបៀបបង្កើតត្រីកោណពី vertex array។ ជាទូទៅ ការប្រើ indexed array គឺលឿនជាង ប៉ុន្តែវាមានន័យថាអ្នកត្រូវចែករំលែកទិន្នន័យ vertex រវាងត្រីកោណ ដែលមិនមែនជាអ្វីដែលចង់បានជានិច្ចនោះទេ (ឧ. នៅពេលអ្នកចង់បាន normals សម្រាប់ផ្ទៃនីមួយៗ)។

ឧបករណ៍ (Tools)
---------------

Godot ផ្តល់វិធីផ្សេងៗគ្នាក្នុងការចូលប្រើ និងធ្វើការជាមួយធរណីមាត្រ។ ព័ត៌មានបន្ថែមអំពីឧបករណ៍នីមួយៗនឹងត្រូវបានផ្តល់ជូននៅក្នុងមេរៀនខាងក្រោម។

ArrayMesh
~~~~~~~~~

ធនធាន ArrayMesh ពង្រីក Mesh ដើម្បីបន្ថែមអនុគមន៍ជំនួយងាយស្រួលប្រើមួយចំនួន និងសំខាន់បំផុតគឺសមត្ថភាពក្នុងការបង្កើតផ្ទៃ Mesh តាមរយៈការសរសេរ script។

សម្រាប់ព័ត៌មានបន្ថែមអំពី ArrayMesh សូមមើល :ref:`មេរៀន ArrayMesh <doc_arraymesh>`។

MeshDataTool
~~~~~~~~~~~~

MeshDataTool គឺជាធនធានដែលបំប្លែងទិន្នន័យ Mesh ទៅជា arrays នៃ vertices, faces និង edges ដែលអាចត្រូវបានកែប្រែនៅពេលដំណើរការ (runtime)។

សម្រាប់ព័ត៌មានបន្ថែមអំពី MeshDataTool សូមមើល :ref:`មេរៀន MeshDataTool <doc_meshdatatool>`។

SurfaceTool
~~~~~~~~~~~

SurfaceTool អនុញ្ញាតឱ្យបង្កើត Meshes ដោយប្រើ interface បែប immediate mode របស់ OpenGL 1.x។

សម្រាប់ព័ត៌មានបន្ថែមអំពី SurfaceTool សូមមើល :ref:`មេរៀន SurfaceTool <doc_surfacetool>`។

ImmediateMesh
~~~~~~~~~~~~~

ImmediateMesh គឺជា mesh ដែលប្រើ interface បែប immediate mode (ដូច SurfaceTool) ដើម្បីគូរវត្ថុ។ ភាពខុសគ្នារវាង ImmediateMesh និង SurfaceTool គឺថា ImmediateMesh ត្រូវបានគូរដោយផ្ទាល់ជាមួយកូដដោយថាមវន្ត ខណៈដែល SurfaceTool ត្រូវបានប្រើដើម្បីបង្កើត Mesh ដែលអ្នកអាចធ្វើអ្វីក៏បានជាមួយវា។

ImmediateMesh មានប្រយោជន៍សម្រាប់ការបង្កើតគំរូសាកល្បង (prototyping) ដោយសារតែ API ដ៏សាមញ្ញរបស់វា ប៉ុន្តែវាយឺត ពីព្រោះធរណីមាត្រត្រូវបានបង្កើតឡើងវិញរាល់ពេលដែលអ្នកធ្វើការផ្លាស់ប្តូរ។ វាមានប្រយោជន៍បំផុតសម្រាប់ការបន្ថែមធរណីមាត្រសាមញ្ញសម្រាប់ការបំបាត់កំហុសដែលមើលឃើញ (visual debugging) (ឧ. ដោយគូរបន្ទាត់ដើម្បីបង្ហាញ physics raycasts ជាដើម)។

សម្រាប់ព័ត៌មានបន្ថែមអំពី ImmediateMesh សូមមើល :ref:`មេរៀន ImmediateMesh <doc_immediatemesh>`។

តើខ្ញុំគួរប្រើមួយណា?
--------------------

វិធីសាស្ត្រណាដែលអ្នកប្រើគឺអាស្រ័យលើអ្វីដែលអ្នកកំពុងព្យាយាមធ្វើ និងប្រភេទនៃនីតិវិធីដែលអ្នកមានភាពស៊ាំ។

ទាំង SurfaceTool និង ArrayMesh សុទ្ធតែល្អឥតខ្ចោះសម្រាប់ការបង្កើតធរណីមាត្រស្ទិច (meshes) ដែលមិនផ្លាស់ប្តូរតាមពេលវេលា។

ការប្រើ ArrayMesh គឺលឿនជាងការប្រើ SurfaceTool បន្តិច ប៉ុន្តែ API គឺពិបាកជាងបន្តិច។ លើសពីនេះ SurfaceTool មានវិធីសាស្ត្រជំនួយងាយស្រួលមួយចំនួនដូចជា ``generate_normals()`` និង ``index()``។

ImmediateMesh មានដែនកំណត់ច្រើនជាងទាំង ArrayMesh និង SurfaceTool។ ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកត្រូវការឱ្យធរណីមាត្រផ្លាស់ប្តូររៀងរាល់ frame យ៉ាងណាក៏ដោយ វាផ្តល់នូវ interface ដែលងាយស្រួលជាងច្រើន ដែលអាចលឿនជាងការបង្កើត ArrayMesh រៀងរាល់ frame បន្តិច។

MeshDataTool មិនលឿនទេ ប៉ុន្តែវាផ្តល់ឱ្យអ្នកនូវសិទ្ធិចូលប្រើលក្ខណសម្បត្តិគ្រប់ប្រភេទនៃ mesh ដែលអ្នកមិនទទួលបានពីឧបករណ៍ផ្សេងទៀត (edges, faces ជាដើម)។ វាមានប្រយោជន៍មិនគួរឱ្យជឿនៅពេលអ្នកត្រូវការទិន្នន័យប្រភេទនោះដើម្បីបំប្លែង mesh ប៉ុន្តែវាមិនមែនជាគំនិតល្អទេក្នុងការប្រើវា ប្រសិនបើព័ត៌មានបន្ថែមនោះមិនចាំបាច់។ MeshDataTool ត្រូវបានប្រើល្អបំផុត ប្រសិនបើអ្នកនឹងប្រើក្បួនដោះស្រាយ (algorithm) ដែលត្រូវការការចូលប្រើ face array ឬ edge array។
