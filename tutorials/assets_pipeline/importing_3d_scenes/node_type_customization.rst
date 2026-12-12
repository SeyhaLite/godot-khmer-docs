.. _doc_importing_3d_scenes_node_type_customization:

ការកំណត់ប្រភេទ Node តាមបំណងដោយប្រើបច្ច័យឈ្មោះ
===============================================

ជាញឹកញាប់ នៅពេលកែសម្រួលឈុត មានកិច្ចការទូទៅមួយចំនួនដែលត្រូវធ្វើបន្ទាប់ពីនាំចេញ៖

- ការបន្ថែមការរកឃើញការប៉ះទង្គិច (collision detection) ទៅវត្ថុ។
- ការកំណត់វត្ថុជា navigation meshes។
- ការលុប nodes ដែលមិនត្រូវបានប្រើនៅក្នុង game engine (ដូចជាពន្លឺជាក់លាក់ដែលប្រើសម្រាប់ការបង្កើតម៉ូដែល)។

ដើម្បីសម្រួលលំហូរការងារនេះ Godot ផ្តល់ជូននូវបច្ច័យ (suffixes) ជាច្រើនដែលអាចបន្ថែមទៅក្នុងឈ្មោះរបស់វត្ថុនៅក្នុងកម្មវិធីបង្កើតម៉ូដែល 3D របស់អ្នក។ នៅពេលនាំចូល Godot នឹងរកឃើញបច្ច័យនៅក្នុងឈ្មោះវត្ថុ ហើយនឹងអនុវត្តសកម្មភាពដោយស្វ័យប្រវត្តិ។

.. warning::

    បច្ច័យទាំងអស់ដែលពិពណ៌នាខាងក្រោមអាចប្រើជាមួយ ``-``, ``$`` និង ``_`` ហើយ **មិនប្រកាន់អក្សរតូចធំ (case-insensitive)** ទេ។

ការបដិសេធមិនប្រើ (Opting out)
-----------------------------

ប្រសិនបើអ្នកមិនចង់ឱ្យ Godot អនុវត្តសកម្មភាពណាមួយដែលពិពណ៌នាខាងក្រោមទេ អ្នកអាចកំណត់ជម្រើសនាំចូល ``nodes/use_node_type_suffixes`` ទៅជា ``false``។
វានឹងបិទបច្ច័យប្រភេទ node ទាំងអស់ ដែលរក្សា nodes ឱ្យនៅប្រភេទដូចដែលឯកសារដើមបានបង្ហាញ។ ទោះជាយ៉ាងណាក៏ដោយ បច្ច័យ ``-noimp`` នឹងនៅតែត្រូវបានគោរព ក៏ដូចជាបច្ច័យមិនមែន node ដូចជា ``-vcol`` ឬ ``-loop`` ផងដែរ។

ជាជម្រើសផ្សេងទៀត អ្នកអាចបដិសេធមិនប្រើបច្ច័យឈ្មោះទាំងអស់ទាំងស្រុងដោយកំណត់ជម្រើសនាំចូល ``nodes/use_name_suffixes`` ទៅជា ``false``។ វានឹងបញ្ឈប់កូដនាំចូលឈុតទូទៅទាំងស្រុងពីការមើលបច្ច័យឈ្មោះ។
ទោះជាយ៉ាងណាក៏ដោយ កូដនាំចូលជាក់លាក់តាមទម្រង់អាចនៅតែមើលបច្ច័យឈ្មោះ ដូចជាកម្មវិធីនាំចូល glTF ពិនិត្យមើលបច្ច័យ ``-loop`` ជាដើម។

ការបិទជម្រើសទាំងនេះធ្វើឱ្យឯកសារដែលបាននាំចូលក្នុងកម្មវិធីកែសម្រួលកាន់តែស្រដៀងទៅនឹងឯកសារដើម និងកាន់តែស្រដៀងទៅនឹងការនាំចូលឯកសារនៅពេលដំណើរការ (runtime)។
សម្រាប់លំហូរការងារនាំចូលដែលដំណើរការនៅពេលដំណើរការ ផ្តល់លទ្ធផលដែលអាចទស្សន៍ទាយបានច្រើនជាង និងមានតែឥរិយាបថដែលបានកំណត់យ៉ាងច្បាស់លាស់ សូមពិចារណាកំណត់ជម្រើសទាំងនេះទៅជា ``false`` ហើយប្រើ :ref:`class_GLTFDocumentExtension` ជំនួសវិញ។

លុប nodes និង animations (-noimp)
----------------------------------

Nodes និង animations ដែលមានបច្ច័យ ``-noimp`` នឹងត្រូវបានលុបនៅពេលនាំចូល ដោយមិនគិតពីប្រភេទរបស់វាឡើយ។ ពួកវានឹងមិនបង្ហាញនៅក្នុងឈុតដែលបាននាំចូលទេ។

នេះគឺសមមូលនឹងការបើក **Skip Import** សម្រាប់ node មួយនៅក្នុងប្រអប់ Advanced Import Settings។

បង្កើត collisions (-col, -convcol, -colonly, -convcolonly)
-----------------------------------------------------------

ជម្រើស ``-col`` នឹងដំណើរការតែសម្រាប់វត្ថុ Mesh ប៉ុណ្ណោះ។ ប្រសិនបើវាត្រូវបានរកឃើញ child static collision node នឹងត្រូវបានបន្ថែម ដោយប្រើធរណីមាត្រដូចគ្នានឹង mesh។ វានឹងបង្កើត triangle mesh collision shape ដែលជាជម្រើសយឺត ប៉ុន្តែត្រឹមត្រូវសម្រាប់ការរកឃើញការប៉ះទង្គិច។ ជម្រើសនេះជាធម្មតាគឺជាអ្វីដែលអ្នកចង់បានសម្រាប់ធរណីមាត្រកម្រិត (ប៉ុន្តែសូមមើល ``-colonly`` ខាងក្រោមផងដែរ)។

ជម្រើស ``-convcol`` នឹងបង្កើត :ref:`class_ConvexPolygonShape3D` ជំនួសឱ្យ :ref:`class_ConcavePolygonShape3D`។ មិនដូច triangle meshes ដែលអាចផត (concave) បាននោះទេ រូបរាងប៉ោង (convex shape) អាចតំណាងឱ្យរូបរាងដែលមិនមានមុំផតណាមួយបានយ៉ាងត្រឹមត្រូវប៉ុណ្ណោះ (ពីរ៉ាមីតគឺប៉ោង ប៉ុន្តែប្រអប់ប្រហោងគឺផត)។ ដោយសារហេតុនេះ convex collision shapes ជាទូទៅមិនស័ក្តិសមសម្រាប់ធរណីមាត្រកម្រិតទេ។ នៅពេលតំណាងឱ្យ meshes ដែលសាមញ្ញគ្រប់គ្រាន់ convex collision shapes អាចផ្តល់នូវដំណើរការល្អប្រសើរជាងបើប្រៀបធៀបទៅនឹង triangle collision shape។ ជម្រើសនេះគឺល្អបំផុតសម្រាប់វត្ថុសាមញ្ញ ឬថាមវន្តដែលត្រូវការការរកឃើញការប៉ះទង្គិចដែលត្រឹមត្រូវស្ទើរតែទាំងស្រុង។

ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណីទាំងពីរ ធរណីមាត្រដែលមើលឃើញអាចស្មុគស្មាញពេក ឬមិនរលូនគ្រប់គ្រាន់សម្រាប់ collisions។ វាអាចបង្កើតបញ្ហារូបវិទ្យា (physics glitches) និងធ្វើឱ្យ engine យឺតដោយមិនចាំបាច់។

ដើម្បីដោះស្រាយបញ្ហានេះ មាន modifier ``-colonly``។ វានឹងលុប mesh នៅពេលនាំចូល ហើយនឹងបង្កើត :ref:`class_StaticBody3D` collision ជំនួសវិញ។
វាជួយឱ្យ visual mesh និង collision ពិតប្រាកដត្រូវបានបំបែកចេញពីគ្នា។

ជម្រើស ``-convcolonly`` ដំណើរការតាមរបៀបស្រដៀងគ្នា ប៉ុន្តែនឹងបង្កើត :ref:`class_ConvexPolygonShape3D` ជំនួសវិញដោយប្រើ convex decomposition។

ជាមួយឯកសារ Collada ជម្រើស ``-colonly`` ក៏អាចត្រូវបានប្រើជាមួយវត្ថុ empty របស់ Blender ផងដែរ។ នៅពេលនាំចូល វានឹងបង្កើត :ref:`class_StaticBody3D` ដែលមាន collision node ជា child។ Collision node នឹងមានរូបរាងមួយក្នុងចំណោមរូបរាងដែលបានកំណត់ជាមុន អាស្រ័យលើប្រភេទគូរ empty របស់ Blender៖

.. figure:: img/importing_3d_scenes_blender_empty_draw_types.webp
   :align: center
   :alt: ការជ្រើសរើសប្រភេទគូរសម្រាប់ Empty នៅពេលបង្កើតនៅក្នុង Blender

   ការជ្រើសរើសប្រភេទគូរសម្រាប់ Empty នៅពេលបង្កើតនៅក្នុង Blender

- Single arrow នឹងបង្កើត :ref:`class_SeparationRayShape3D`។
- Cube នឹងបង្កើត :ref:`class_BoxShape3D`។
- Image នឹងបង្កើត :ref:`class_WorldBoundaryShape3D`។
- Sphere (និងប្រភេទផ្សេងទៀតដែលមិនមានក្នុងបញ្ជី) នឹងបង្កើត :ref:`class_SphereShape3D`។

នៅពេលដែលអាចធ្វើទៅបាន **សូមព្យាយាមប្រើ primitive collision shapes ពីរបី** ជំនួសឱ្យ triangle mesh ឬ convex shapes។ Primitive shapes ជារឿយៗមានដំណើរការ និងភាពជឿជាក់ល្អបំផុត។

.. note::

    ដើម្បីឱ្យមើលឃើញកាន់តែច្បាស់នៅលើកម្មវិធីកែសម្រួលរបស់ Blender អ្នកអាចកំណត់ជម្រើស "X-Ray"
    នៅលើ collision empties និងកំណត់ពណ៌ដាច់ដោយឡែកសម្រាប់ពួកវាដោយផ្លាស់ប្តូរ
    **Edit > Preferences > Themes > 3D Viewport > Empty**។

    ប្រសិនបើប្រើ Blender 2.79 ឬចាស់ជាងនេះ សូមអនុវត្តតាមជំហានទាំងនេះជំនួសវិញ៖
    **User Preferences > Themes > 3D View > Empty**។

.. seealso::

    សូមមើល :ref:`doc_collision_shapes_3d` សម្រាប់ទិដ្ឋភាពទូទៅដ៏ទូលំទូលាយនៃ collision shapes។

បង្កើត Occluder (-occ, -occonly)
---------------------------------

ប្រសិនបើ mesh មួយត្រូវបាននាំចូលដោយមានបច្ច័យ ``-occ`` node :ref:`class_occluder3D` មួយនឹងត្រូវបានបង្កើតឡើងដោយផ្អែកលើធរណីមាត្ររបស់ mesh វាមិនជំនួស mesh ទេ។
Mesh node ដែលមានបច្ច័យ ``-occonly`` នឹងត្រូវបានបម្លែងទៅជា :ref:`class_occluder3D` នៅពេលនាំចូល។

បង្កើត navigation (-navmesh)
----------------------------

Mesh node ដែលមានបច្ច័យ ``-navmesh`` នឹងត្រូវបានបម្លែងទៅជា navigation mesh។
វត្ថុ Mesh ដើមនឹងត្រូវបានលុបនៅពេលនាំចូល។

បង្កើត VehicleBody (-vehicle)
-------------------------------

Mesh node ដែលមានបច្ច័យ ``-vehicle`` នឹងត្រូវបាននាំចូលជា child ទៅកាន់ node :ref:`class_VehicleBody3D`។

បង្កើត VehicleWheel (-wheel)
------------------------------

Mesh node ដែលមានបច្ច័យ ``-wheel`` នឹងត្រូវបាននាំចូលជា child ទៅកាន់ node :ref:`class_VehicleWheel3D`។

Rigid Body (-rigid)
-------------------

Mesh node ដែលមានបច្ច័យ ``-rigid`` នឹងត្រូវបាននាំចូលជា :ref:`class_RigidBody3D`។

Animation loop (-loop, -cycle)
------------------------------

ឈុត animation នៅក្នុងឯកសារ 3D ប្រភពដែលចាប់ផ្តើម ឬបញ្ចប់ដោយពាក្យ ``loop`` ឬ ``cycle``
នឹងត្រូវបាននាំចូលជា Godot :ref:`class_Animation` ដោយមានការកំណត់ loop flag។
**មិនដូចបច្ច័យផ្សេងទៀតដែលបានពិពណ៌នាខាងលើទេ វាមិនតម្រូវឱ្យមានសញ្ញាត្រេ (-) ឡើយ។**

នៅក្នុង Blender វាត្រូវការការប្រើប្រាស់ NLA Editor និងដាក់ឈ្មោះ Action ជាមួយបុព្វបទ ឬបច្ច័យ ``loop`` ឬ ``cycle``។

Material alpha (-alpha)
-----------------------

សម្ភារៈ (material) ដែលមានបច្ច័យ ``-alpha`` នឹងត្រូវបាននាំចូលជាមួយរបៀបថ្លា (transparency mode)
:ref:`TRANSPARENCY_ALPHA<class_BaseMaterial3D_constant_TRANSPARENCY_ALPHA>`។

Material vertex color (-vcol)
-----------------------------

សម្ភារៈ (material) ដែលមានបច្ច័យ ``-vcol`` នឹងត្រូវបាននាំចូលជាមួយ flags
:ref:`FLAG_ALBEDO_FROM_VERTEX_COLOR<class_BaseMaterial3D_constant_FLAG_ALBEDO_FROM_VERTEX_COLOR>` និង
:ref:`FLAG_SRGB_VERTEX_COLOR<class_BaseMaterial3D_constant_FLAG_SRGB_VERTEX_COLOR>` ត្រូវបានកំណត់។
