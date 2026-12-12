.. _doc_using_gridmaps:

ការប្រើប្រាស់ GridMaps
======================

សេចក្តីផ្តើម
------------

:ref:`Gridmaps <class_GridMap>` គឺជាឧបករណ៍សម្រាប់បង្កើតកម្រិតហ្គេម (game levels) 3D
ស្រដៀងទៅនឹងរបៀបដែល :ref:`TileMap <doc_using_tilemaps>`
ដំណើរការនៅក្នុង 2D។ អ្នកចាប់ផ្តើមជាមួយនឹងបណ្តុំនៃ 3D meshes ដែលបានកំណត់ទុកជាមុន
(:ref:`class_MeshLibrary`) ដែលអាចត្រូវបានដាក់នៅលើក្រឡាចត្រង្គ (grid)
ហាក់ដូចជាអ្នកកំពុងសាងសង់កម្រិតហ្គេមជាមួយនឹងដុំ Lego ដែលមានចំនួនគ្មានដែនកំណត់។

ការប៉ះទង្គិច (Collisions) និងការរុករកផ្លូវ (navigation) ក៏អាចត្រូវបានបន្ថែមទៅលើ meshes ផងដែរ
ដូចអ្វីដែលអ្នកធ្វើជាមួយ tiles របស់ tilemap ដែរ។

គម្រោងឧទាហរណ៍
--------------

ដើម្បីរៀនពីរបៀបដែល GridMaps ដំណើរការ សូមចាប់ផ្តើមដោយទាញយកគម្រោងគំរូ៖
`gridmap_starter.zip <https://github.com/godotengine/godot-docs-project-starters/releases/download/latest-4.x/gridmap_starter.zip>`_។

ពន្លា (unzip) គម្រោងនេះ ហើយបន្ថែមវាទៅក្នុង Project Manager ដោយប្រើប៊ូតុង "Import"។
អ្នកអាចនឹងទទួលបានផ្ទាំងលេចឡើងដែលប្រាប់ថាវាត្រូវបម្លែងទៅកំណែ Godot ថ្មីជាងមុន
សូមចុច **Convert project.godot**។

ការបង្កើត MeshLibrary
---------------------

ដើម្បីចាប់ផ្តើម អ្នកត្រូវការ :ref:`class_MeshLibrary` ដែលជាបណ្តុំ
នៃ meshes នីមួយៗដែលអាចប្រើក្នុង gridmap។ បើកឈុត "mesh_library_source.tscn"
ដើម្បីមើលឧទាហរណ៍អំពីរបៀបដំឡើង mesh library។

.. image:: img/gridmap_meshlibrary1.webp

ដូចដែលអ្នកអាចឃើញ ឈុតនេះមានណូដ :ref:`class_Node3D` ជាណូដឫស (root) របស់វា និង
ណូដកូន :ref:`class_MeshInstance3D` មួយចំនួន។

ប្រសិនបើអ្នកមិនត្រូវការរូបវិទ្យា (physics) នៅក្នុងឈុតរបស់អ្នកទេ នោះអ្នករួចរាល់ហើយ។ ទោះជាយ៉ាងណា ក្នុង
ករណីភាគច្រើន អ្នកនឹងចង់កំណត់ collision bodies ទៅឱ្យ meshes ទាំងនោះ។

ការប៉ះទង្គិច (Collisions)
--------------------------

អ្នកអាចកំណត់ :ref:`class_StaticBody3D` និង
:ref:`class_CollisionShape3D` ដោយដៃទៅឱ្យ mesh នីមួយៗ។ ម្យ៉ាងទៀត អ្នកអាចប្រើម៉ឺនុយ "Mesh"
ដើម្បីបង្កើត collision body ដោយស្វ័យប្រវត្តិដោយផ្អែកលើទិន្នន័យ mesh។

.. image:: img/gridmap_create_body.webp

សូមចំណាំថា collision body បែប "Convex" នឹងដំណើរការល្អជាងសម្រាប់ meshes សាមញ្ញ។
សម្រាប់រូបរាងដែលស្មុគស្មាញជាងនេះ សូមជ្រើសរើស "Create Trimesh Static Body"។ នៅពេល mesh នីមួយៗមាន
physics body និង collision shape ដែលបានកំណត់រួចហើយ mesh library របស់អ្នកគឺរួចរាល់សម្រាប់
ការប្រើប្រាស់។

.. image:: img/gridmap_mesh_scene.webp


សម្ភារៈ (Materials)
-------------------

មានតែសម្ភារៈ (materials) ពីខាងក្នុង meshes ប៉ុណ្ណោះដែលត្រូវបានប្រើនៅពេលបង្កើត mesh library។
សម្ភារៈដែលបានកំណត់នៅលើណូដនឹងត្រូវបានមិនអើពើ។

NavigationMeshes
----------------

ដូច mesh instances ទាំងអស់ដែរ ធាតុ MeshLibrary អាចត្រូវបានកំណត់ធនធាន :ref:`class_NavigationMesh`
ដែលអាចបង្កើតដោយដៃ ឬ bake ដូចបានរៀបរាប់ខាងក្រោម។

ដើម្បីបង្កើត NavigationMesh ពីការនាំចេញឈុត MeshLibrary សូមដាក់ណូដកូន
:ref:`class_NavigationRegion3D` នៅខាងក្រោម MeshInstance3D សំខាន់សម្រាប់ធាតុ GridMap។
បន្ថែមធនធាន NavigationMesh ដែលត្រឹមត្រូវទៅឱ្យ NavigationRegion3D និងណូដធរណីមាត្រប្រភពមួយចំនួន
នៅខាងក្រោម រួច bake NavigationMesh។

.. note::

    ជាមួយនឹងក្រឡា grid តូចៗ ជាញឹកញាប់ចាំបាច់ត្រូវកាត់បន្ថយលក្ខណៈសម្បត្តិ NavigationMesh
    សម្រាប់ agent radius និង region minimum size។

.. image:: img/meshlibrary_scene.png

ណូដនៅខាងក្រោម NavigationRegion3D ត្រូវបានមិនអើពើសម្រាប់ការនាំចេញឈុត MeshLibrary ដូច្នេះ
ណូដបន្ថែមអាចត្រូវបានបន្ថែមជាធរណីមាត្រប្រភពសម្រាប់តែការ bake navmesh ប៉ុណ្ណោះ។

.. warning::

    ទំហំក្រឡាដែលបាន bake របស់ NavigationMesh ត្រូវតែត្រូវគ្នានឹងទំហំក្រឡាផែនទី NavigationServer
    ដើម្បីបញ្ចូលគ្នានូវ navigation meshes នៃក្រឡា grid ផ្សេងៗគ្នាបានត្រឹមត្រូវ។

Lightmaps
---------

វាអាចទៅរួចក្នុងការ bake lightmaps ទៅលើ GridMap។ ទិន្នន័យ Lightmap UV2 នឹងត្រូវបានប្រើឡើងវិញ
ពី meshes ប្រសិនបើមានស្រាប់។ ប្រសិនបើមិនមានទិន្នន័យ UV2 ទេ នោះវានឹងត្រូវបាន
បង្កើតដោយស្វ័យប្រវត្តិនៅពេល bake ជាមួយនឹងទំហំ lightmap texel ស្មើ 0.1 ឯកតា។
ដើម្បីបង្កើតទិន្នន័យ UV2 ជាមួយនឹងទំហំ lightmap texel ផ្សេង អ្នកអាចកំណត់
global illumination mode នៅក្នុងផ្ទាំង Import ទៅជា **Static Lightmaps**
ហើយបញ្ជាក់ទំហំ texel នៅទីនោះ។ ជម្រើសនេះត្រូវតែផ្លាស់ប្តូរ *មុនពេល* ឈុត
ត្រូវបានបម្លែងទៅជា MeshLibrary ព្រោះការផ្លាស់ប្តូរវានៅពេលក្រោយនឹងមិនប៉ះពាល់ដល់
ទិន្នន័យ MeshLibrary ដែលមានស្រាប់ឡើយ។

ក្រៅពីចំណុចពិសេសនេះ ដំណើរការ bake lightmap គឺដូចគ្នាទៅនឹងឈុត 3D ផ្សេងទៀតដែរ។
សូមមើល :ref:`doc_using_lightmap_gi` សម្រាប់ព័ត៌មានបន្ថែមអំពីការ bake lightmap។

ទម្រង់ MeshLibrary
------------------

ដើម្បីសង្ខេបលក្ខខណ្ឌតម្រូវជាក់លាក់នៃទម្រង់ MeshLibrary ឈុត MeshLibrary
មាន Node3D ជាណូដឫស និងណូដកូនជាច្រើនដែលនឹងក្លាយជា
ធាតុ MeshLibrary។ ណូដកូននីមួយៗនៃណូដឫសគួរតែ៖

- ជា :ref:`class_MeshInstance3D` ដែលនឹងក្លាយជាធាតុ MeshLibrary។ មានតែ
  mesh រូបភាពនេះប៉ុណ្ណោះដែលនឹងត្រូវបាននាំចេញ។
- មានសម្ភារៈ (material) នៅក្នុងរន្ធ material របស់ mesh *មិនមែន* រន្ធ material របស់
  MeshInstance3D ទេ។
- មានណូដកូន :ref:`class_StaticBody3D` យ៉ាងច្រើនមួយ សម្រាប់ការប៉ះទង្គិច។
  StaticBody3D គួរតែមានណូដកូន :ref:`class_CollisionShape3D` មួយ ឬច្រើន។
- មានណូដកូន :ref:`class_NavigationRegion3D` យ៉ាងច្រើនមួយ សម្រាប់ការរុករកផ្លូវ។
  NavigationRegion3D អាចមានណូដកូន :ref:`class_MeshInstance3D` បន្ថែមមួយ ឬច្រើន
  ដែលអាចត្រូវបាន bake សម្រាប់ការរុករកផ្លូវ ប៉ុន្តែនឹងមិនត្រូវបាននាំចេញជា mesh រូបភាពឡើយ។

មានតែទម្រង់ជាក់លាក់នេះប៉ុណ្ណោះដែលត្រូវបានទទួលស្គាល់។ ប្រភេទណូដផ្សេងទៀតដែលដាក់ជាណូដកូន
នឹងមិនត្រូវបានទទួលស្គាល់ និងនាំចេញឡើយ។ GridMap មិនមែនជាប្រព័ន្ធទូទៅសម្រាប់
ដាក់ *ណូដ* នៅលើក្រឡាចត្រង្គនោះទេ ប៉ុន្តែជាប្រព័ន្ធជាក់លាក់ដែលបានបង្កើនប្រសិទ្ធភាព ដែលរចនាឡើងដើម្បី
ដាក់ *meshes* ជាមួយការប៉ះទង្គិច និងការរុករកផ្លូវ។

ការនាំចេញ MeshLibrary
---------------------

ដើម្បីនាំចេញ library សូមចុចលើ **Scene > Export As... > MeshLibrary...** ហើយរក្សាទុកវា
ជាធនធាន (resource)។

.. image:: img/gridmap_export.webp

អ្នកអាចស្វែងរក MeshLibrary ដែលបាននាំចេញរួចហើយនៅក្នុងគម្រោងដែលមានឈ្មោះថា ``MeshLibrary.tres``។

ការប្រើប្រាស់ GridMap
---------------------

បង្កើតឈុតថ្មីមួយ ហើយបន្ថែមណូដ GridMap។ បន្ថែម mesh library ដោយអូស
ឯកសារធនធានពីផ្ទាំង FileSystem ហើយទម្លាក់វាចូលក្នុងលក្ខណៈសម្បត្តិ **Mesh Library**
នៅក្នុង Inspector។

.. image:: img/gridmap_mesh_library_inspector.webp

លក្ខណៈសម្បត្តិ Inspector
~~~~~~~~~~~~~~~~~~~~~~~~

ការកំណត់ **Physics Material** អនុញ្ញាតឱ្យអ្នកជំនួស physics material សម្រាប់
mesh នីមួយៗនៅក្នុង NavigationMesh។

នៅក្រោម **Cells** លក្ខណៈសម្បត្តិ **Size** គួរតែត្រូវបានកំណត់ទៅទំហំនៃ meshes របស់អ្នក។ អ្នក
អាចទុកវានៅតម្លៃលំនាំដើមសម្រាប់គម្រោងសាកល្បង។ ដោះធីកលក្ខណៈសម្បត្តិ **Center Y**។

ជម្រើស **Collision** អនុញ្ញាតឱ្យអ្នកកំណត់ collision layer, collision mask និង
អាទិភាពសម្រាប់ក្រឡាចត្រង្គទាំងមូល។ សម្រាប់ព័ត៌មានបន្ថែមអំពីរបៀបដែលវាដំណើរការ សូមមើល
ផ្នែក :ref:`doc_physics_index`។

នៅក្រោម **Navigation** មានជម្រើស "Bake Navigation"។ ប្រសិនបើបើក វានឹងបង្កើត
navigation region សម្រាប់ក្រឡានីមួយៗដែលប្រើធាតុ mesh library ដែលមាន navigation mesh។

ប្រសិនបើអ្នកចុចលើ MeshLibrary ខ្លួនឯងនៅក្នុង inspector អ្នកអាចកែសម្រួលការកំណត់សម្រាប់
meshes នីមួយៗ ដូចជា navigation mesh, navigation layers ឬថាតើ mesh នោះ
បង្កើតស្រមោលឬអត់។

.. image:: img/gridmap_mesh_library_settings.webp

ផ្ទាំង GridMap
~~~~~~~~~~~~~~

នៅផ្នែកខាងក្រោមនៃកម្មវិធីកែសម្រួលគឺជាផ្ទាំង GridMap ដែលគួរតែបានបើក
ដោយស្វ័យប្រវត្តិនៅពេលអ្នកបន្ថែមណូដ GridMap។

.. image:: img/gridmap_panel.webp

ពីឆ្វេងទៅស្តាំនៅក្នុងរបារឧបករណ៍៖

- **Transform**: បន្ថែម gizmo ទៅក្នុងឈុត ដែលអនុញ្ញាតឱ្យអ្នកផ្លាស់ប្តូរ
  ទីតាំង និងការបង្វិលដែលទាក់ទងគ្នានៃ gridmap នៅក្នុងឈុត។
- **Selection**: ខណៈពេលសកម្ម អ្នកអាចជ្រើសរើសតំបន់មួយនៅក្នុង viewport ចុចហើយអូស
  ដើម្បីជ្រើសរើសកន្លែងច្រើនជាងមួយនៅលើក្រឡាចត្រង្គ។
- **Erase**: ខណៈពេលសកម្ម ចុចក្នុង viewport ហើយលុប meshes។
- **Paint**: ខណៈពេលសកម្ម ចុចក្នុង viewport ហើយបន្ថែម mesh ណាក៏ដោយដែលកំពុង
  ត្រូវបានជ្រើសរើសនៅក្នុងផ្ទាំង GridMap ទៅក្នុងឈុត។
- **Pick**: ខណៈពេលសកម្ម ការចុចលើ gridmap mesh នៅក្នុង viewport នឹងធ្វើឱ្យ
  វាត្រូវបានជ្រើសរើសនៅក្នុងផ្ទាំង GridMap។
- **Fill**: បំពេញតំបន់ដែលត្រូវបានជ្រើសរើសនៅក្នុង viewport ជាមួយនឹង mesh ណាក៏ដោយ
  ដែលត្រូវបានជ្រើសរើសនៅក្នុងផ្ទាំង GridMap ខាងក្រោម។
- **Move**: រំកិល mesh ឬ meshes ណាក៏ដោយដែលកំពុងត្រូវបានជ្រើសរើសនៅក្នុង viewport។
- **Duplicate**: បង្កើតច្បាប់ចម្លងនៃ mesh ឬ meshes ដែលបានជ្រើសរើសនៅក្នុង
  GridMap។
- **Delete**: ស្រដៀងនឹង erase ប៉ុន្តែសម្រាប់តំបន់ដែលបានជ្រើសរើសទាំងមូល។
- **Cursor Rotate X**: ខណៈពេលឧបករណ៍ paint ត្រូវបានជ្រើសរើស វានឹងបង្វិល mesh
  ដែលនឹងត្រូវគូរនៅលើអ័ក្ស X។ វាក៏នឹងបង្វិលតំបន់ដែលបានជ្រើសរើសផងដែរ ប្រសិនបើពួកវា
  កំពុងត្រូវបានរំកិល។
- **Cursor Rotate Y**: ខណៈពេលឧបករណ៍ paint ត្រូវបានជ្រើសរើស វានឹងបង្វិល mesh
  ដែលនឹងត្រូវគូរនៅលើអ័ក្ស Y។ វាក៏នឹងបង្វិលតំបន់ដែលបានជ្រើសរើសផងដែរ ប្រសិនបើពួកវា
  កំពុងត្រូវបានរំកិល។
- **Cursor Rotate Z**: ខណៈពេលឧបករណ៍ paint ត្រូវបានជ្រើសរើស វានឹងបង្វិល mesh
  ដែលនឹងត្រូវគូរនៅលើអ័ក្ស Z។ វាក៏នឹងបង្វិលតំបន់ដែលបានជ្រើសរើសផងដែរ ប្រសិនបើពួកវា
  កំពុងត្រូវបានរំកិល។
- **Change Grid Floor**: កែសម្រួលជាន់ណាដែលកំពុងធ្វើការ។ អាចត្រូវបាន
  ផ្លាស់ប្តូរដោយប្រើព្រួញ វាយតម្លៃក្នុងប្រអប់ ឬ :kbd:`Ctrl + Mouse wheel`។
- **Filter Meshes**: ប្រើសម្រាប់ស្វែងរក mesh ជាក់លាក់មួយនៅក្នុងផ្ទាំងខាងក្រោម។
- **Zoom**: គ្រប់គ្រងកម្រិតពង្រីកនៅលើ meshes នៅក្នុងផ្ទាំងខាងក្រោម។
- **Layout toggles**: ប៊ូតុងទាំងពីរនេះប្តូររវាងប្លង់ផ្សេងៗគ្នាសម្រាប់ meshes
  នៅក្នុងផ្ទាំងខាងក្រោម។
- **Tools dropdown**: ប៊ូតុងនេះបើកម៉ឺនុយទម្លាក់ចុះដែលមានជម្រើសបន្ថែមមួយចំនួន។

.. image:: img/gridmap_dropdown.webp

ការចុចលើ **Settings** នៅក្នុងម៉ឺនុយទម្លាក់ចុះនោះ នឹងបើកបង្អួចមួយដែលអនុញ្ញាតឱ្យអ្នក
ផ្លាស់ប្តូរ **Pick Distance** ដែលជាចម្ងាយអតិបរមាដែល tiles អាចត្រូវបានដាក់
នៅលើ GridMap ធៀបនឹងទីតាំងកាមេរ៉ា (គិតជាម៉ែត្រ)។

ការប្រើប្រាស់ GridMap ក្នុងកូដ
------------------------------

សូមមើល :ref:`class_GridMap` សម្រាប់ព័ត៌មានលម្អិតអំពី methods និង member variables របស់ណូដ។
