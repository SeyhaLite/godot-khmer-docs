.. _doc_using_jolt_physics:

ការប្រើប្រាស់ Jolt Physics
==========================

សេចក្តីផ្តើម
------------

ម៉ាស៊ីនរូបវិទ្យា Jolt ត្រូវបានបន្ថែមជាជម្រើសជំនួសម៉ាស៊ីនរូបវិទ្យា Godot Physics
ដែលមានស្រាប់នៅក្នុង 4.4។ Jolt ត្រូវបានអភិវឌ្ឍដោយ Jorrit Rouwe ដោយផ្តោតលើហ្គេម និង
កម្មវិធី VR។ ពីមុនវាមានជា extension ប៉ុន្តែឥឡូវនេះត្រូវបានភ្ជាប់មកជាមួយ
Godot តែម្តង។ តាមលំនាំដើម គម្រោងថ្មីៗនឹងប្រើវាជាម៉ាស៊ីនរូបវិទ្យា។

Extension ដែលមានស្រាប់ឥឡូវនេះត្រូវបានចាត់ទុកថានៅក្នុងម៉ូដថែទាំ (maintenance mode)។ នោះមានន័យថាការជួសជុលកំហុស
នឹងត្រូវបានបញ្ចូល ហើយវានឹងត្រូវបានរក្សាឱ្យត្រូវគ្នាជាមួយកំណែថ្មីនៃ Godot រហូតដល់
ម៉ូឌុលដែលភ្ជាប់មកជាមួយមានមុខងារស្មើនឹង extension។ រឿងតែមួយគត់ដែលបាត់នៅ
ចំណុចនេះគឺសន្លាក់ដែលពាក់ព័ន្ធ ដែលអ្នកអាចអាននៅលើទំព័រនេះ។ Extension
អាចរកបាន `នៅទីនេះនៅលើ GitHub <https://github.com/godot-jolt/godot-jolt>`_ និងនៅក្នុង
asset library របស់ Godot។

ដើម្បីផ្លាស់ប្តូរម៉ាស៊ីនរូបវិទ្យា 3D ទៅជា Jolt Physics សូមកំណត់
:ref:`Project Settings > Physics > 3D > Physics Engine<class_ProjectSettings_property_physics/3D/Physics_Engine>`
ទៅ ``Jolt Physics``។ នៅពេលអ្នកបានធ្វើដូច្នេះហើយ ចុចប៊ូតុង **Save & Restart**។
នៅពេល editor បើកម្តងទៀត 3D scenes គួរតែប្រើ Jolt សម្រាប់រូបវិទ្យាហើយ។

ភាពខុសគ្នាគួរឱ្យកត់សម្គាល់ធៀបនឹង Godot Physics
------------------------------------------------

មានភាពខុសគ្នាជាច្រើនរវាងម៉ាស៊ីន Godot Physics ដែលមានស្រាប់ និង Jolt។

លក្ខណៈសម្បត្តិសន្លាក់ (Joint properties)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Interfaces បច្ចុប្បន្នសម្រាប់ 3D joint nodes មិនសូវត្រូវគ្នាទាំងស្រុងជាមួយ interface
នៃសន្លាក់ផ្ទាល់របស់ Jolt ទេ។ ដូច្នេះ មានលក្ខណៈសម្បត្តិសន្លាក់មួយចំនួនដែលមិនត្រូវបាន
គាំទ្រ ជាចម្បងលក្ខណៈសម្បត្តិដែលទាក់ទងនឹងការកំណត់រចនាសម្ព័ន្ធ soft limits របស់សន្លាក់។

លក្ខណៈសម្បត្តិដែលមិនត្រូវបានគាំទ្រគឺ៖

- PinJoint3D: ``bias``, ``damping``, ``impulse_clamp``
- HingeJoint3D: ``bias``, ``softness``, ``relaxation``
- SliderJoint3D: ``angular_\*``, ``\*_limit/softness``, ``\*_limit/restitution``, ``\*_limit/damping``
- ConeTwistJoint3D: ``bias``, ``relaxation``, ``softness``
- Generic6DOFJoint3D: ``*_limit_*/softness``, ``*_limit_*/restitution``, ``*_limit_*/damping``, ``*_limit_*/erp``

បច្ចុប្បន្ន ការព្រមានត្រូវបានបញ្ចេញប្រសិនបើអ្នកកំណត់លក្ខណៈសម្បត្តិទាំងនេះទៅតម្លៃផ្សេងក្រៅពីតម្លៃលំនាំដើមរបស់វា។

សន្លាក់តួតែមួយ (Single-body joints)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅក្នុង Godot អ្នកអាចលុបចោលតួសន្លាក់មួយក្នុងចំណោមតួទាំងពីរសម្រាប់សន្លាក់តួពីរ ហើយមាន
"ពិភពលោក (the world)" ជាតួមួយទៀតប្រកបដោយប្រសិទ្ធភាព។ ទោះជាយ៉ាងណាក៏ដោយ node path ដែលអ្នកភ្ជាប់តួរបស់អ្នក
ទៅ (:ref:`node_a<class_Joint3D_property_node_a>` ធៀបនឹង :ref:`node_b<class_Joint3D_property_node_b>`)
ត្រូវបានមិនអើពើ។ Godot Physics នឹងតែងតែមានឥរិយាបថដូចជាអ្នក
បានភ្ជាប់វាទៅ ``node_a`` ហើយដោយសារ ``node_a`` ក៏ជាអ្វីដែលកំណត់ frame យោង
សម្រាប់ដែនកំណត់សន្លាក់ផងដែរ អ្នកនឹងទទួលបានដែនកំណត់បញ្ច្រាស និងរាងដែនកំណត់ដែលអាចចម្លែក
ជាពិសេសប្រសិនបើដែនកំណត់របស់អ្នកអនុញ្ញាតទាំង linear និង angular degrees of freedom។

Jolt នឹងមានឥរិយាបថដូចជាអ្នកបានភ្ជាប់តួទៅ ``node_b`` ជំនួសវិញ ដោយ ``node_a``
តំណាងឱ្យ "ពិភពលោក"។ មានការកំណត់គម្រោងមួយហៅថា :ref:`Physics > Jolt Physics 3D > Joints > World Node<class_ProjectSettings_property_physics/jolt_physics_3d/joints/world_node>`
ដែលអនុញ្ញាតឱ្យអ្នកបិទ/បើកឥរិយាបថនេះ ប្រសិនបើអ្នកត្រូវការភាពឆបគ្នាសម្រាប់គម្រោងដែលមានស្រាប់។

គែមប៉ះទង្គិច (Collision margins)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Jolt (និងម៉ាស៊ីនរូបវិទ្យាស្រដៀងគ្នាផ្សេងទៀត) ប្រើអ្វីមួយដែល Jolt ហៅថា
"convex radius" ដើម្បីជួយកែលម្អដំណើរការ និងឥរិយាបថនៃប្រភេទ
ការចាប់យកការប៉ះទង្គិចដែល Jolt ពឹងផ្អែកសម្រាប់រាងប៉ោង។ ម៉ាស៊ីនរូបវិទ្យាផ្សេងទៀត
(រួមទាំង Godot) អាចហៅវាថា "collision margins" ជំនួសវិញ។ Godot បង្ហាញ
វាជាលក្ខណៈសម្បត្តិ ``margin`` នៅលើរាល់ class ដែលស្នងពី Shape3D ប៉ុន្តែ Godot Physics
ខ្លួនឯងមិនប្រើវាសម្រាប់អ្វីឡើយ។

អ្វីដែល collision margins ទាំងនេះធ្វើជួនកាលនៅក្នុងម៉ាស៊ីនផ្សេងទៀត (ដូចបានពិពណ៌នាក្នុងឯកសាររបស់ Godot)
គឺបន្ថែម "សំបក" ជុំវិញរាងប្រកបដោយប្រសិទ្ធភាព ដោយបង្កើនទំហំរបស់វាបន្តិច
ខណៈពេលដែលធ្វើឱ្យគែម/ជ្រុងណាមួយមូលផងដែរ។ ទោះជាយ៉ាងណាក៏ដោយ នៅក្នុង Jolt margins ទាំងនេះ
ត្រូវបានប្រើជាមុនដើម្បីបង្រួមរាង ហើយបន្ទាប់មក "សំបក" ត្រូវបានអនុវត្ត ដែលបណ្តាលឱ្យ
គែម/ជ្រុងត្រូវបានធ្វើឱ្យមូលដូចគ្នា ប៉ុន្តែដោយមិនបង្កើនទំហំរបស់រាងឡើយ។

ដើម្បីការពារការត្រូវកែសម្រួលលក្ខណៈសម្បត្តិ margin នេះដោយដៃ ព្រោះតម្លៃលំនាំដើមរបស់វា
អាចជាបញ្ហាសម្រាប់រាងតូចៗ ម៉ូឌុល Jolt បង្ហាញការកំណត់គម្រោង
មួយហៅថា :ref:`Physics > Jolt Physics 3D > Collisions > Collision Margin Fraction<class_ProjectSettings_property_physics/jolt_physics_3d/collisions/collision_margin_fraction>`
ដែលត្រូវបានគុណជាមួយអ័ក្សតូចបំផុតនៃ AABB របស់រាងដើម្បីគណនា
margin ពិតប្រាកដ។ លក្ខណៈសម្បត្តិ margin របស់រាងត្រូវបានប្រើជាដែនកំណត់ខាងលើជំនួសវិញ។

Margins ទាំងនេះគួរតែមានតម្លាភាពសម្រាប់ករណីប្រើប្រាស់ភាគច្រើន ប៉ុន្តែជួនកាល
អាចបណ្តាលឱ្យមាន collision normals ចម្លែកនៅពេលអនុវត្ត shape queries។ អ្នកអាច
បន្ថយការកំណត់គម្រោងដែលបានរៀបរាប់ខាងលើដើម្បីកាត់បន្ថយបញ្ហានេះ រួមទាំង
ការកំណត់វាទៅ ``0.0`` ប៉ុន្តែ margin តូចពេកក៏អាចបណ្តាលឱ្យមានលទ្ធផលប៉ះទង្គិចចម្លែកផងដែរ
ដូច្នេះជាទូទៅមិនត្រូវបានណែនាំទេ។

Baumgarte stabilization
~~~~~~~~~~~~~~~~~~~~~~~

Baumgarte stabilization គឺជាវិធីសាស្ត្រមួយដើម្បីដោះស្រាយតួដែលលុយចូលគ្នា (penetrating bodies) ហើយរុញពួកវាទៅ
ស្ថានភាពដែលពួកវាគ្រាន់តែប៉ះគ្នា។ នៅក្នុង Godot Physics នេះដំណើរការដូចរ៉ឺស័រ។ នេះ
មានន័យថាតួអាចបង្កើនល្បឿន ហើយអាចបណ្តាលឱ្យតួលោតហួស និងបំបែកចេញពីគ្នា
ទាំងស្រុង។ ជាមួយ Jolt stabilization ត្រូវបានអនុវត្តតែចំពោះទីតាំងប៉ុណ្ណោះ ហើយមិនមែនចំពោះ
ល្បឿនរបស់តួទេ។ នេះមានន័យថាវាមិនអាចលោតហួសបានទេ ប៉ុន្តែវាអាចចំណាយពេលយូរជាងដើម្បី
ដោះស្រាយការលុយចូលគ្នា។

កម្លាំងនៃ stabilization នេះអាចត្រូវបានកែសម្រួលដោយប្រើការកំណត់គម្រោង
:ref:`Physics > Jolt Physics 3D > Simulation > Baumgarte Stabilization Factor<class_ProjectSettings_property_physics/jolt_physics_3d/simulation/baumgarte_stabilization_factor>`។
ការកំណត់គម្រោងនេះទៅ ``0.0`` នឹងបិទ Baumgarte stabilization។
ការកំណត់វាទៅ ``1.0`` នឹងដោះស្រាយការលុយចូលគ្នាក្នុង 1 ជំហានធ្វើត្រាប់តាម។ នេះលឿន
ប៉ុន្តែជារឿយៗក៏មិនមានស្ថេរភាពផងដែរ។

Ghost collisions
~~~~~~~~~~~~~~~~

Jolt ប្រើបច្ចេកទេសពីរដើម្បីកាត់បន្ថយ ghost collisions ដែលមានន័យថាការប៉ះទង្គិចជាមួយ
គែមខាងក្នុងនៃរាង/តួដែលបណ្តាលឱ្យមាន collision normals ប្រឆាំងនឹង
ទិសដៅនៃចលនា។

បច្ចេកទេសទីមួយ ហៅថា "active edge detection" សម្គាល់គែមនៃត្រីកោណនៅក្នុង
:ref:`class_ConcavePolygonShape3D` ឬ :ref:`class_HeightMapShape3D` ថាជា "active" ឬ "inactive" ដោយផ្អែកលើ
មុំទៅត្រីកោណជិតខាង។ នៅពេលការប៉ះទង្គិចកើតឡើងជាមួយគែម inactive
collision normal នឹងត្រូវបានជំនួសដោយ normal របស់ត្រីកោណជំនួសវិញ ដើម្បី
កាត់បន្ថយឥទ្ធិពលនៃ ghost collisions។

កម្រិតមុំសម្រាប់ active edge detection នេះអាចកំណត់រចនាសម្ព័ន្ធបានតាមរយៈ
ការកំណត់គម្រោង :ref:`Physics >Jolt Physics 3D > Collisions > Active Edge Threshold<class_ProjectSettings_property_physics/jolt_physics_3d/collisions/active_edge_threshold>`។

បច្ចេកទេសទីពីរ ហៅថា "enhanced internal edge removal" បន្ថែមការត្រួតពិនិត្យពេលដំណើរការ (runtime checks)
ជំនួសវិញ ដើម្បីរកមើលថាតើគែមមួយជា active ឬ inactive ដោយផ្អែកលើចំណុចប៉ះ
នៃតួទាំងពីរ។ នេះមានអត្ថប្រយោជន៍ក្នុងការអនុវត្តមិនត្រឹមតែចំពោះការប៉ះទង្គិចជាមួយ
:ref:`class_ConcavePolygonShape3D` និង :ref:`class_HeightMapShape3D` ប៉ុណ្ណោះទេ ប៉ុន្តែក៏គែមរវាងរាងណាមួយនៅក្នុង
តួតែមួយផងដែរ។

Enhanced internal edge removal អាចត្រូវបានបើក និងបិទសម្រាប់បរិបទផ្សេងៗដែល
វាត្រូវបានអនុវត្ត ដោយប្រើការកំណត់គម្រោង :ref:`Physics >Jolt Physics 3D > Simulation > Use Enhanced Internal Edge Removal<class_ProjectSettings_property_physics/jolt_physics_3d/simulation/use_enhanced_internal_edge_removal>`
និងការកំណត់ស្រដៀងគ្នាសម្រាប់ :ref:`queries<class_ProjectSettings_property_physics/jolt_physics_3d/queries/use_enhanced_internal_edge_removal>`
និង :ref:`motion queries<class_ProjectSettings_property_physics/jolt_physics_3d/motion_queries/use_enhanced_internal_edge_removal>`។

ចំណាំថាទាំង active edge detection និង enhanced internal edge removal មិនអនុវត្តទេ
នៅពេលដោះស្រាយជាមួយ ghost collisions រវាងតួពីរផ្សេងគ្នា។

ការប្រើប្រាស់អង្គចងចាំ (Memory usage)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Jolt ប្រើ stack allocator សម្រាប់ការបែងចែកបណ្តោះអាសន្ននៅក្នុងជំហានធ្វើត្រាប់តាមរបស់វា។
Stack allocator នេះទាមទារការបែងចែកបរិមាណអង្គចងចាំដែលបានកំណត់ជាមុន ដែលអាច
ត្រូវបានកំណត់រចនាសម្ព័ន្ធដោយប្រើការកំណត់គម្រោង :ref:`Physics > Jolt Physics 3D > Limits > Temporary Memory Buffer Size<class_ProjectSettings_property_physics/jolt_physics_3d/limits/temporary_memory_buffer_size>`។

Ray-cast face index
~~~~~~~~~~~~~~~~~~~

លក្ខណៈសម្បត្តិ ``face_index`` ដែលត្រឡប់មកវិញនៅក្នុងលទ្ធផលនៃ :ref:`intersect_ray()<class_PhysicsDirectSpaceState3D_method_intersect_ray>`
និង RayCast3D តាមលំនាំដើមនឹងតែងតែជា ``-1`` ជាមួយ Jolt។ ការកំណត់គម្រោង :ref:`Physics > Jolt Physics 3D > Queries > Enable Ray Cast Face Index<class_ProjectSettings_property_physics/jolt_physics_3d/queries/enable_ray_cast_face_index>`
នឹងបើកពួកវា។

ចំណាំថាការបើកការកំណត់នេះនឹងបង្កើនតម្រូវការអង្គចងចាំរបស់ :ref:`class_ConcavePolygonShape3D`
ប្រហែល 25%។

ការប៉ះ Kinematic RigidBody3D
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលប្រើ Jolt, :ref:`class_RigidBody3D` ដែលត្រូវបានបង្កកជាមួយ :ref:`FREEZE_MODE_KINEMATIC<class_RigidBody3D_constant_FREEZE_MODE_KINEMATIC>`
តាមលំនាំដើមនឹងមិនរាយការណ៍ការប៉ះពីការប៉ះទង្គិចជាមួយ static/kinematic bodies ផ្សេងទៀតទេ
សម្រាប់ហេតុផលដំណើរការ សូម្បីតែនៅពេលកំណត់ :ref:`max_contacts_reported<class_RigidBody3D_property_max_contacts_reported>` មិនមែនសូន្យក៏ដោយ។
ប្រសិនបើអ្នកមាន kinematic bodies ច្រើន/ធំត្រួតលើគ្នាជាមួយ static geometry ស្មុគស្មាញ
ដូចជា :ref:`class_ConcavePolygonShape3D` ឬ :ref:`class_HeightMapShape3D` អ្នកអាច
ខ្ជះខ្ជាយដំណើរការ CPU និងអង្គចងចាំយ៉ាងច្រើនដោយមិនដឹងខ្លួន។

ដោយហេតុផលនេះ ឥរិយាបថនេះគឺជាជម្រើសដែលត្រូវបើកតាមរយៈការកំណត់គម្រោង
:ref:`Physics > Jolt Physics 3D > Simulation > Generate All Kinematic Contacts<class_ProjectSettings_property_physics/jolt_physics_3d/simulation/generate_all_kinematic_contacts>`។

Contact impulses
~~~~~~~~~~~~~~~~

ដោយសារដែនកំណត់ខាងក្នុងរបស់ Jolt contact impulses ដែលផ្តល់ដោយ :ref:`PhysicsDirectBodyState3D.get_contact_impulse()<class_physicsdirectbodystate3d_method_get_contact_impulse>`
ត្រូវបានប៉ាន់ស្មានជាមុនដោយផ្អែកលើរឿងដូចជា contact manifold និងល្បឿន
នៃតួដែលប៉ះទង្គិចគ្នា។ នេះមានន័យថា impulses ដែលបានរាយការណ៍នឹងត្រឹមត្រូវតែ
នៅក្នុងករណីដែលតួទាំងពីរដែលពាក់ព័ន្ធមិនកំពុងប៉ះទង្គិចជាមួយតួផ្សេងទៀតណាមួយឡើយ។

Area3D និង SoftBody3D
~~~~~~~~~~~~~~~~~~~~~

Jolt គាំទ្រប្រភេទអន្តរកម្មដូចគ្នារវាង :ref:`class_SoftBody3D` និង
:ref:`class_Area3D` ដូច Godot Physics ដែរ ដូចជាលក្ខណៈសម្បត្តិខ្យល់ និងទំនាញដែលរកឃើញ
នៅលើ :ref:`class_Area3D`។ ទោះជាយ៉ាងណាក៏ដោយ មិនដូច Godot Physics ទេ Jolt ក៏គាំទ្រ
overlap signals និងវិធីសាស្ត្រផ្សេងៗដែលរកឃើញនៅលើ :ref:`class_Area3D` សម្រាប់ពេលដែល :ref:`class_SoftBody3D`
ចូល ឬចេញពីការត្រួតលើគ្នាជាមួយវា ដូចជា :ref:`body_entered<class_Area3D_signal_body_entered>`។

ដើម្បីត្រឡប់ទៅឥរិយាបថរបស់ Godot Physics វិញ ដែលគ្មាន overlap signals ត្រូវបាន
បញ្ចេញ អ្នកត្រូវកំណត់រចនាសម្ព័ន្ធ :ref:`collision_mask<class_CollisionObject3D_property_collision_mask>` របស់ area
ដើម្បីកុំឱ្យមានការត្រួតលើគ្នាជាមួយ :ref:`collision_layer<class_CollisionObject3D_property_collision_layer>` របស់ soft body។
អ្នកក៏អាចត្រងចេញនូវ :ref:`class_SoftBody3D` ណាមួយនៅក្នុងការភ្ជាប់ signal ដោយខ្លួនឯងផងដែរ។

WorldBoundaryShape3D
~~~~~~~~~~~~~~~~~~~~

:ref:`class_WorldBoundaryShape3D` ដែលមានបំណងតំណាងឱ្យប្លង់គ្មានទីបញ្ចប់ ត្រូវបាន
អនុវត្តខុសគ្នាបន្តិចនៅក្នុង Jolt បើប្រៀបធៀបទៅនឹង Godot Physics។ ម៉ាស៊ីនទាំងពីរមាន
ដែនកំណត់ខាងលើសម្រាប់ទំហំមានប្រសិទ្ធភាពនៃប្លង់នេះ ប៉ុន្តែទំហំនេះគឺ
តូចជាងច្រើននៅពេលប្រើ Jolt ដើម្បីជៀសវាងបញ្ហាភាពជាក់លាក់។

អ្នកអាចកំណត់រចនាសម្ព័ន្ធទំហំនេះដោយប្រើការកំណត់គម្រោង :ref:`Physics > Jolt Physics 3D > Limits > World Boundary Shape Size<class_ProjectSettings_Property_physics/jolt_physics_3d/limits/world_boundary_shape_size>`។

ភាពខុសគ្នាគួរឱ្យកត់សម្គាល់ធៀបនឹង Godot Jolt extension
------------------------------------------------------

ខណៈពេលដែលម៉ូឌុល Jolt ដែលភ្ជាប់មកជាមួយភាគច្រើនគឺជាការចម្លងត្រង់ពី Godot Jolt
extension មានរឿងមួយចំនួនដែលខុសគ្នា។

ការកំណត់គម្រោង (Project settings)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការកំណត់គម្រោងទាំងអស់ត្រូវបានផ្លាស់ទីពីប្រភេទ ``physics/jolt_3d`` ទៅ
``physics/jolt_physics_3d``។

លើសពីនេះ ក៏មានការប្តូរឈ្មោះ និងការរៀបចំរចនាសម្ព័ន្ធឡើងវិញនៃការកំណត់គម្រោងនីមួយៗ
ផងដែរ។ ទាំងនេះរួមមាន៖

- ``sleep/enabled`` ឥឡូវនេះគឺ ``simulation/allow_sleep.``
- ``sleep/velocity_threshold`` ឥឡូវនេះគឺ ``simulation/sleep_velocity_threshold.``
- ``sleep/time_threshold`` ឥឡូវនេះគឺ ``simulation/sleep_time_threshold.``
- ``collisions/use_shape_margins`` ឥឡូវនេះគឺ ``collisions/collision_margin_fraction``
  ដែលតម្លៃ 0 គឺស្មើនឹងការបិទវា។
- ``collisions/use_enhanced_internal_edge_removal`` ឥឡូវនេះគឺ ``simulation/use_enhanced_internal_edge_removal``។
- ``collisions/areas_detect_static_bodies`` ឥឡូវនេះគឺ ``simulation/areas_detect_static_bodies``។
- ``collisions/report_all_kinematic_contacts`` ឥឡូវនេះគឺ ``simulation/generate_all_kinematic_contacts``។
- ``collisions/soft_body_point_margin`` ឥឡូវនេះគឺ ``simulation/soft_body_point_radius``។
- ``collisions/body_pair_cache_enabled`` ឥឡូវនេះគឺ ``simulation/body_pair_contact_cache_enabled``។
- ``collisions/body_pair_cache_distance_threshold`` ឥឡូវនេះគឺ ``simulation/body_pair_contact_cache_distance_threshold``។
- ``collisions/body_pair_cache_angle_threshold`` ឥឡូវនេះគឺ ``simulation/body_pair_contact_cache_angle_threshold``។
- ``continuous_cd/movement_threshold`` ឥឡូវនេះគឺ ``simulation/continuous_cd_movement_threshold``
  ប៉ុន្តែបង្ហាញជាប្រភាគជំនួសឱ្យភាគរយ។
- ``continuous_cd/max_penetration`` ឥឡូវនេះគឺ ``simulation/continuous_cd_max_penetration``
  ប៉ុន្តែបង្ហាញជាប្រភាគជំនួសឱ្យភាគរយ។
- ``kinematics/use_enhanced_internal_edge_removal`` ឥឡូវនេះគឺ ``motion_queries/use_enhanced_internal_edge_removal.``
- ``kinematics/recovery_iterations`` ឥឡូវនេះគឺ ``motion_queries/recovery_iterations``
  ប៉ុន្តែបង្ហាញជាប្រភាគជំនួសឱ្យភាគរយ។
- ``kinematics/recovery_amount`` ឥឡូវនេះគឺ ``motion_queries/recovery_amount.``
- ``queries/use_legacy_ray_casting`` ត្រូវបានលុបចេញ។
- ``solver/position_iterations`` ឥឡូវនេះគឺ ``simulation/position_steps.``
- ``solver/velocity_iterations`` ឥឡូវនេះគឺ ``simulation/velocity_steps.``
- ``solver/position_correction`` ឥឡូវនេះគឺ ``simulation/baumgarte_stabilization_factor``
  ប៉ុន្តែបង្ហាញជាប្រភាគជំនួសឱ្យភាគរយ។
- ``solver/active_edge_threshold`` ឥឡូវនេះគឺ ``collisions/active_edge_threshold.``
- ``solver/bounce_velocity_threshold`` ឥឡូវនេះគឺ ``simulation/bounce_velocity_threshold.``
- ``solver/contact_speculative_distance`` ឥឡូវនេះគឺ ``simulation/speculative_contact_distance.``
- ``solver/contact_allowed_penetration`` ឥឡូវនេះគឺ ``simulation/penetration_slop.``
- ``limits/max_angular_velocity`` ឥឡូវនេះត្រូវបានរក្សាទុកជារ៉ាដ្យង់ (radians) ជំនួសវិញ។
- ``limits/max_temporary_memory`` ឥឡូវនេះគឺ ``limits/temporary_memory_buffer_size.``

Joint nodes
~~~~~~~~~~~

Joint nodes ដែលត្រូវបានបង្ហាញនៅក្នុង Godot Jolt extension (JoltPinJoint3D,
JoltHingeJoint3D, JoltSliderJoint3D, JoltConeTwistJoint3D, និង JoltGeneric6DOFJoint)
មិនត្រូវបានដាក់បញ្ចូលនៅក្នុងម៉ូឌុល Jolt ទេ។

សុវត្ថិភាព Thread (Thread safety)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មិនដូច Godot Jolt extension ទេ ម៉ូឌុល Jolt មាន thread-safety
រួមទាំងការគាំទ្រសម្រាប់ការកំណត់គម្រោង :ref:`Physics > 3D > Run On Separate Thread<class_ProjectSettings_Property_physics/3d/run_on_separate_thread>`។
ទោះជាយ៉ាងណាក៏ដោយ នេះមិនទាន់ត្រូវបានសាកល្បងយ៉ាងហ្មត់ចត់នៅឡើយទេ ដូច្នេះវាគួរតែត្រូវបាន
ចាត់ទុកថាជាការពិសោធន៍ (experimental)។
