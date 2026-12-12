.. _doc_soft_body:

ការប្រើប្រាស់ SoftBody3D
========================

តួទន់ (Soft bodies ឬ *soft-body dynamics*) ធ្វើត្រាប់តាមចលនា ការផ្លាស់ប្តូររូបរាង និង
លក្ខណៈសម្បត្តិរូបវន្តផ្សេងទៀតនៃវត្ថុដែលអាចបត់បែនបាន។ ឧទាហរណ៍ វាអាចត្រូវបានប្រើដើម្បីធ្វើត្រាប់តាម
ក្រណាត់ ឬដើម្បីបង្កើតតួអង្គដែលមើលទៅប្រាកដនិយមជាងមុន។

ការពិចារណាលើម៉ាស៊ីនរូបវិទ្យា
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការគាំទ្រសម្រាប់ soft bodies ជាទូទៅមានភាពរឹងមាំជាងនៅក្នុង Jolt Physics បើប្រៀបធៀបទៅនឹង GodotPhysics3D។
អ្នកអាចប្តូរម៉ាស៊ីនរូបវិទ្យាដោយផ្លាស់ប្តូរ **Physics > 3D > Physics Engine**
នៅក្នុង Project Settings។ គម្រោងដែលបានបង្កើតនៅក្នុង Godot 4.6 និងក្រោយមកទៀតប្រើ Jolt Physics
តាមលំនាំដើម ប៉ុន្តែគម្រោងដែលមានស្រាប់នឹងត្រូវប្តូរដោយដៃ។

លើសពីនេះ :ref:`អន្តរប៉ូលកម្មរូបវិទ្យា <doc_physics_interpolation>` បច្ចុប្បន្ន
មិនប៉ះពាល់ដល់ soft bodies ទេ។ ប្រសិនបើអ្នកចង់ឱ្យការធ្វើត្រាប់តាម soft body មើលទៅរលូនជាងមុននៅ
អត្រា frame ខ្ពស់ អ្នកនឹងត្រូវបង្កើនការកំណត់គម្រោង **Physics > Common > Physics Ticks per Second**
ដែលនឹងត្រូវចំណាយលើដំណើរការ (performance)។

ការរៀបចំមូលដ្ឋាន
~~~~~~~~~~~~~~~~

Node :ref:`SoftBody3D <class_SoftBody3D>` ត្រូវបានប្រើសម្រាប់ការធ្វើត្រាប់តាម soft body។
មិនដូច physics body nodes ផ្សេងទៀតដូចជា :ref:`RigidBody3D <class_RigidBody3D>`
ឬ :ref:`StaticBody3D <class_StaticBody3D>` ទេ វា **មិន** មាន child node
:ref:`CollisionShape3D <class_CollisionShape3D>` ឬ :ref:`MeshInstance3D <class_MeshInstance3D>` ឡើយ។ ផ្ទុយទៅវិញ រាងប៉ះទង្គិចត្រូវបានទាញយកចេញពី mesh ដែលបានភ្ជាប់ទៅនឹង node។
Mesh នេះក៏ត្រូវបានប្រើដោយផ្ទាល់សម្រាប់ការបង្ហាញ (rendering) ផងដែរ ដែលមានន័យថាអ្នកមិនចាំបាច់
បង្កើត child nodes ណាមួយសម្រាប់ការរៀបចំដែលដំណើរការ និងមើលឃើញនោះទេ។

យើងនឹងបង្កើតគូបលោតមួយដើម្បីបង្ហាញពីការរៀបចំ soft body។

បង្កើត scene ថ្មីមួយដែលមាន node Node3D ជា root។ បន្ទាប់មក បង្កើត node SoftBody3D។
បន្ថែម BoxMesh នៅក្នុងលក្ខណៈសម្បត្តិ **Mesh** របស់ node នៅក្នុង inspector
ហើយបង្កើន subdivision នៃ mesh សម្រាប់ការធ្វើត្រាប់តាម។

កម្រិត subdivision កំណត់កម្រិតភាពជាក់លាក់នៃការបត់បែន (deformation)
ដោយតម្លៃខ្ពស់ជាងអនុញ្ញាតឱ្យមានការបត់បែនតូចៗ និងលម្អិតជាងមុន
ដោយត្រូវចំណាយលើដំណើរការ។ នៅក្នុងឧទាហរណ៍នេះ យើងនឹងកំណត់វាទៅ 3 នៅលើអ័ក្សនីមួយៗ៖

.. figure:: img/soft_body_box_mesh.webp
   :align: center
   :alt: ការកែសម្រួលលក្ខណៈសម្បត្តិ BoxMesh នៅក្នុង inspector

   ការកែសម្រួលលក្ខណៈសម្បត្តិ BoxMesh នៅក្នុង inspector

ឥឡូវនេះ កំណត់ប៉ារ៉ាម៉ែត្រដើម្បីទទួលបានប្រភេទ soft body ដែលអ្នកចង់បាន។
ព្យាយាមរក្សា **Simulation Precision** ឱ្យលើសពី 5; បើមិនដូច្នោះទេ
soft body អាចនឹងដួលរលំ។

.. figure:: img/soft_body_inspector.webp
   :align: center
   :alt: ការកែសម្រួលលក្ខណៈសម្បត្តិការធ្វើត្រាប់តាម SoftBody3D នៅក្នុង inspector

   ការកែសម្រួលលក្ខណៈសម្បត្តិការធ្វើត្រាប់តាម SoftBody3D នៅក្នុង inspector

.. note::

    ដោះស្រាយប៉ារ៉ាម៉ែត្រមួយចំនួនដោយប្រុងប្រយ័ត្ន ព្រោះតម្លៃខ្លះអាចនាំឱ្យមានលទ្ធផលចម្លែក។
    ឧទាហរណ៍ ប្រសិនបើរាងមិនបិទជិតទាំងស្រុង ហើយអ្នកកំណត់សម្ពាធ (pressure)
    ទៅតម្លៃធំជាង ``0.0`` នោះ soft body នឹងហោះជុំវិញដូចថង់ប្លាស្ទិក
    ក្រោមខ្យល់បក់ខ្លាំង។

ដំណើរការ scene ដើម្បីមើលការធ្វើត្រាប់តាម។ នេះគឺជាឧទាហរណ៍នៃអ្វីដែលវាគួរមើលទៅ៖

.. video:: video/soft_body_box_simulation.webm
    :alt: ឧទាហរណ៍ការធ្វើត្រាប់តាមប្រអប់ Soft body
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

.. tip::

    ដើម្បីកែលម្អលទ្ធផលនៃការធ្វើត្រាប់តាម សូមបង្កើន **Simulation Precision**។
    នេះអាចផ្តល់នូវការកែលម្អយ៉ាងសំខាន់ ដោយត្រូវចំណាយលើដំណើរការ។

    ម្យ៉ាងទៀត អ្នកអាចបង្កើនការកំណត់គម្រោង **Physics > Common > Physics Ticks per Second**
    ដែលវាក៏នឹងប៉ះពាល់ដល់គុណភាពនៃការធ្វើត្រាប់តាម soft body ផងដែរ។

ការធ្វើត្រាប់តាមអាវធំ (Cloak simulation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ចូរយើងបង្កើតអាវធំ (cloak) នៅក្នុង Platformer 3D demo។

.. note::

    អ្នកអាចទាញយក Platformer 3D demo នៅលើ
    `GitHub <https://github.com/godotengine/godot-demo-projects/tree/master/3d/platformer>`_
    ឬ `Asset Library <https://godotengine.org/asset-library/asset/2748>`_។

បើក scene ``player/player.tscn`` បន្ថែម node ``SoftBody3D`` នៅក្រោម root node
បន្ទាប់មកភ្ជាប់ resource PlaneMesh ទៅវានៅក្នុងលក្ខណៈសម្បត្តិ **Mesh** របស់វា។

បើកលក្ខណៈសម្បត្តិរបស់ PlaneMesh ហើយកំណត់ទំហំទៅ ``(0.5, 1.0)``
បន្ទាប់មកកំណត់ **Subdivide Width** និង **Subdivide Depth** ទៅ ``5``។ កែសម្រួល
ទីតាំង និងការបង្វិលរបស់ node SoftBody3D ដើម្បីឱ្យប្លង់មើលទៅនៅជិត
ខ្នងរបស់តួអង្គ។ អ្នកគួរតែទទួលបានអ្វីមួយដូចនេះ៖

.. figure:: img/soft_body_cloak_subdivide.webp
   :align: center
   :alt: ការបែងចែក PlaneMesh និងដាក់វានៅលើខ្នងរបស់តួអង្គ

   ការបែងចែក PlaneMesh និងដាក់វានៅលើខ្នងរបស់តួអង្គ

.. tip::

    Subdivision បង្កើត mesh ដែលបែងចែកលម្អិតជាងមុនសម្រាប់ការធ្វើត្រាប់តាមកាន់តែប្រសើរ។
    ទោះជាយ៉ាងណាក៏ដោយ កម្រិត subdivision ខ្ពស់ជាងនឹងប៉ះពាល់ដល់ដំណើរការ។ ព្យាយាម
    រកតុល្យភាពរវាងដំណើរការ និងគុណភាព។ នេះអាស្រ័យលើចំនួន
    នៃការធ្វើត្រាប់តាម soft body ដែលអ្នករំពឹងថានឹងសកម្មក្នុងពេលតែមួយ
    ក៏ដូចជាចម្ងាយរវាងកាមេរ៉ា និង soft body។

បន្ថែម node :ref:`BoneAttachment3D <class_BoneAttachment3D>` នៅក្រោម skeleton
node ហើយជ្រើសរើសឆ្អឹង Neck ដើម្បីភ្ជាប់អាវធំទៅនឹងគ្រោងឆ្អឹងតួអង្គ។

.. note::

    Node BoneAttachment3D ត្រូវបានប្រើដើម្បីភ្ជាប់វត្ថុទៅនឹងឆ្អឹងនៃ armature។
    វត្ថុដែលបានភ្ជាប់នឹងដើរតាមចលនារបស់ឆ្អឹង។ ឧទាហរណ៍ អាវុធដែលតួអង្គ
    កាន់អាចត្រូវបានភ្ជាប់តាមវិធីនេះ។

    **កុំ** ផ្លាស់ទី node SoftBody3D នៅក្រោម node BoneAttachment3D នៅពេលនេះ។
    ផ្ទុយទៅវិញ យើងនឹងកំណត់រចនាសម្ព័ន្ធ *ចំណុចភ្ជាប់ (pinned points)* របស់វាឱ្យដើរតាម node BoneAttachment3D។

.. figure:: img/soft_body_cloak_bone_attach.webp
   :align: center
   :alt: ការកំណត់រចនាសម្ព័ន្ធ node BoneAttachment3D នៅក្នុង inspector

   ការកំណត់រចនាសម្ព័ន្ធ node BoneAttachment3D នៅក្នុង inspector

ដើម្បីបង្កើតចំណុចភ្ជាប់ សូមជ្រើសរើស vertices ខាងលើនៅក្នុង node SoftBody3D។ ចំណុចភ្ជាប់
លេចឡើងជាពណ៌ខៀវនៅក្នុង 3D editor viewport៖

.. figure:: img/soft_body_cloak_pinned.webp
   :align: center
   :alt: ការភ្ជាប់ចំណុចរបស់ SoftBody3D នៅក្នុង inspector

   ការភ្ជាប់ចំណុចរបស់ SoftBody3D នៅក្នុង inspector

សន្លាក់ភ្ជាប់ (pinned joints) អាចត្រូវបានរកឃើញនៅក្នុងផ្នែក **Attachments** របស់ SoftBody3D
ដែលស្ថិតនៅក្រោមផ្នែក **Collision** ដែលត្រូវពង្រីកជាមុនសិន។
ជ្រើសរើស node BoneAttachment3D ជា **Spatial Attachment Path** សម្រាប់
សន្លាក់ភ្ជាប់នីមួយៗ។ ឥឡូវនេះ សន្លាក់ភ្ជាប់ត្រូវបានភ្ជាប់ទៅនឹងកហើយ។

.. tip::

    ដើម្បីភ្ជាប់លក្ខណៈសម្បត្តិឱ្យលឿនជាងមុន អ្នកអាចអូស និងទម្លាក់ node BoneAttachment3D
    ពីផ្ទាំង scene tree ទៅក្នុងប្រអប់លក្ខណៈសម្បត្តិ **Spatial Attachment Path**។

ចំណាំថាអ្នកប្រហែលជាត្រូវដកការជ្រើសរើស រួចជ្រើសរើស node SoftBody3D ម្តងទៀតដើម្បីឱ្យ
ផ្នែក **Attachments** លេចឡើង។

.. figure:: img/soft_body_cloak_pinned_attach.webp
   :align: center
   :alt: ការកំណត់រចនាសម្ព័ន្ធចំណុចភ្ជាប់ដើម្បីភ្ជាប់ទៅនឹង node BoneAttachment3D នៅក្នុង SoftBody3D inspector

   ការកំណត់រចនាសម្ព័ន្ធចំណុចភ្ជាប់ដើម្បីភ្ជាប់ទៅនឹង node BoneAttachment3D នៅក្នុង SoftBody3D inspector

ជំហានចុងក្រោយគឺដើម្បីជៀសវាងការកាត់សាច់គ្នា (clipping) ដោយបន្ថែម CharacterBody3D ``Player`` (root node របស់ scene)
ទៅក្នុងលក្ខណៈសម្បត្តិ **Parent Collision Ignore** របស់ SoftBody3D។

.. figure:: img/soft_body_cloak_ignore.webp
   :align: center
   :alt: ការរៀបចំករណីលើកលែងការប៉ះទង្គិចនៅក្នុង SoftBody3D inspector

   ការរៀបចំករណីលើកលែងការប៉ះទង្គិចនៅក្នុង SoftBody3D inspector

ចាក់ scene ហើយអាវធំគួរតែធ្វើត្រាប់តាមបានត្រឹមត្រូវ។

.. figure:: img/soft_body_cloak_finish.webp
   :align: center
   :alt: លទ្ធផលចុងក្រោយនៅពេលដំណើរការ scene មេរបស់គម្រោង

   លទ្ធផលចុងក្រោយនៅពេលដំណើរការ scene មេរបស់គម្រោង

នេះគ្របដណ្តប់លើការកំណត់មូលដ្ឋាននៃការធ្វើត្រាប់តាម soft body។ សាកល្បងជាមួយប៉ារ៉ាម៉ែត្រ
ដើម្បីសម្រេចបាននូវបែបផែនដែលអ្នកកំពុងស្វែងរកនៅពេលបង្កើតហ្គេមរបស់អ្នក។

.. note::

    អាវធំនឹងមិនលេចឡើងទេនៅពេលមើលពីមុំជាក់លាក់មួយចំនួន ដោយសារ backface culling។
    ដើម្បីដោះស្រាយបញ្ហានេះ អ្នកអាចបិទ backface culling ដោយភ្ជាប់ StandardMaterial3D ថ្មីមួយ
    បន្ទាប់មកកំណត់ cull mode របស់វាទៅជា **Disabled**។ នេះនឹងធ្វើឱ្យសម្ភារៈបង្ហាញ
    ផ្ទៃទាំងសងខាងនៃប្លង់។

ការប្រើប្រាស់ meshes ដែលបាននាំចូល
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ជម្រើស **Save to File** នៅក្នុងប្រអប់ Advanced Import Settings អនុញ្ញាតឱ្យអ្នក
រក្សាទុក mesh ទៅជាឯកសារ resource ដាច់ដោយឡែក ដែលអ្នកអាចភ្ជាប់ទៅនឹង
nodes SoftBody3D។

អ្នកក៏ប្រហែលជាចង់បិទការបង្កើត LOD ឬផ្លាស់ប្តូរជម្រើសការបង្កើត LOD
នៅពេលនាំចូល mesh សម្រាប់ប្រើជាមួយ SoftBody3D។ ការកំណត់នាំចូលលំនាំដើម
នឹងបង្កើត LOD ដែលបញ្ចូលគ្នានូវផ្ទៃដែលនៅជាប់គ្នាដែលស្ទើរតែរាបស្មើ
ធៀបនឹងគ្នាទៅវិញទៅមក សូម្បីតែនៅចម្ងាយបង្ហាញជិតខ្លាំងក៏ដោយ។ នេះដំណើរការល្អសម្រាប់
static meshes ប៉ុន្តែជារឿយៗមិនចង់បានសម្រាប់ប្រើជាមួយ SoftBody3D ទេ ប្រសិនបើអ្នកចង់ឱ្យ
ផ្ទៃទាំងនេះអាចពត់ និងផ្លាស់ទីធៀបនឹងគ្នាទៅវិញទៅមក ជំនួសឱ្យការត្រូវបានបង្ហាញជាប្លង់តែមួយ។

សូមមើល :ref:`doc_importing_3d_scenes_import_configuration` និង :ref:`doc_mesh_lod`
សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។
