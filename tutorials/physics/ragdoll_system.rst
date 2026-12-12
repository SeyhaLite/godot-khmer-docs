.. _doc_ragdoll_system:

ប្រព័ន្ធ Ragdoll
================

សេចក្តីផ្តើម
------------

Godot គាំទ្ររូបវិទ្យា ragdoll។ Ragdolls ពឹងផ្អែកលើការធ្វើត្រាប់តាមរូបវិទ្យាដើម្បីបង្កើត
ចលនា procedural ដែលប្រាកដនិយម។ ពួកវាត្រូវបានប្រើសម្រាប់ចលនាស្លាប់នៅក្នុងហ្គេមជាច្រើន។

នៅក្នុងមេរៀននេះ យើងនឹងប្រើប្រាស់ Platformer 3D demo ដើម្បីរៀបចំ ragdoll។

.. note::

    អ្នកអាចទាញយក Platformer 3D demo នៅលើ
    `GitHub <https://github.com/godotengine/godot-demo-projects/tree/master/3d/platformer>`_
    ឬប្រើប្រាស់ `Asset Library <https://godotengine.org/asset-library/asset/2748>`_។

    អ្នកក៏អាចមើលឧទាហរណ៍នៃការរៀបចំ ragdoll ពេញលេញនៅក្នុង
    `Ragdoll Physics demo <https://github.com/godotengine/godot-demo-projects/tree/master/3d/ragdoll_physics>`_ ផងដែរ។

ការរៀបចំ Ragdoll
----------------

ការបង្កើតឆ្អឹងរូបវន្ត (Physical bones)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដូចមុខងារជាច្រើនទៀតនៅក្នុងម៉ាស៊ីនដែរ មាន nodes ចំនួនពីរដែលត្រូវបានប្រើ
ដើម្បីរៀបចំ ragdoll៖

- Node :ref:`PhysicalBoneSimulator3D <class_PhysicalBoneSimulator3D>` មួយ។
  Node នេះគឺជា parent នៃឆ្អឹងរូបវន្តទាំងអស់ ហើយទទួលខុសត្រូវ
  ក្នុងការគ្រប់គ្រងការធ្វើត្រាប់តាម។
- Child :ref:`PhysicalBone3D <class_PhysicalBone3D>` មួយ ឬច្រើន។
  Node នីមួយៗតំណាងឱ្យឆ្អឹងតែមួយនៅក្នុង ragdoll។

បើក platformer demo នៅក្នុង Godot រួចបើក scene ``player/player.tscn``។
ជ្រើសរើស node ``Skeleton3D``។ ប៊ូតុង skeleton មួយនឹងលេចឡើងនៅផ្នែកខាងលើនៃ
3D editor viewport៖

.. figure:: img/ragdoll_system_create_physical_skeleton.webp
   :align: center
   :alt: ការបង្កើតគ្រោងឆ្អឹងរូបវន្តនៅក្នុង editor

   ការបង្កើតគ្រោងឆ្អឹងរូបវន្តនៅក្នុង editor

ចុចវា ហើយជ្រើសរើសជម្រើស :menu:`Create Physical Skeleton`។ Godot នឹងបង្កើត
nodes PhysicalBone3D និងរាងប៉ះទង្គិចសម្រាប់ឆ្អឹងនីមួយៗនៅក្នុងគ្រោងឆ្អឹង និង
pin joints ដើម្បីភ្ជាប់ពួកវាជាមួយគ្នា៖

.. figure:: img/ragdoll_system_skeleton_scene_tree.webp
   :align: center
   :alt: Scene tree នៃ scene អ្នកលេងបន្ទាប់ពីបង្កើតគ្រោងឆ្អឹងរូបវន្ត

   Scene tree នៃ scene អ្នកលេងបន្ទាប់ពីបង្កើតគ្រោងឆ្អឹងរូបវន្ត

ឆ្អឹងមួយចំនួនដែលបានបង្កើតមិនចាំបាច់ទេ ដូចជាឆ្អឹង ``MASTER`` នៅក្នុង scene នេះ។
យើងនឹងសម្អាតគ្រោងឆ្អឹងដោយលុបពួកវាចេញ។

សម្អាត និងបង្កើនប្រសិទ្ធភាពគ្រោងឆ្អឹង
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សម្រាប់ PhysicalBone3D នីមួយៗដែលម៉ាស៊ីនត្រូវធ្វើត្រាប់តាម វាត្រូវចំណាយលើដំណើរការ (performance cost)។
អ្នកនឹងចង់លុបឆ្អឹងទាំងអស់ដែលតូចពេកមិនអាចបង្កើតភាពខុសគ្នានៅក្នុងការធ្វើត្រាប់តាម
ក៏ដូចជាឆ្អឹងជំនួយ (utility bones) ទាំងអស់ផងដែរ។

ឧទាហរណ៍ ប្រសិនបើយើងយករូបរាងមនុស្ស អ្នកមិនចាំបាច់មានឆ្អឹងរូបវន្តសម្រាប់ម្រាមដៃនីមួយៗទេ។
អ្នកអាចប្រើឆ្អឹងតែមួយសម្រាប់ដៃទាំងមូលជំនួសវិញ ឬមួយសម្រាប់បាតដៃ មួយសម្រាប់មេដៃ
និងមួយចុងក្រោយសម្រាប់ម្រាមដៃបួនផ្សេងទៀត។

លុប nodes PhysicalBone3D ទាំងនេះចេញ៖ ``MASTER``, ``waist``, ``neck``, ``headtracker``។
នេះផ្តល់ឱ្យយើងនូវគ្រោងឆ្អឹងដែលបានបង្កើនប្រសិទ្ធភាព និងធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការគ្រប់គ្រង ragdoll។

កែសម្រួលសន្លាក់ និងលក្ខខណ្ឌកំណត់ (Adjust joints and constraints)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលអ្នកបានកែសម្រួលរាងប៉ះទង្គិចរួចហើយ ragdoll របស់អ្នកស្ទើរតែរួចរាល់ហើយ។ ឥឡូវនេះ អ្នកត្រូវ
កែសម្រួល pin joints ដើម្បីទទួលបានការធ្វើត្រាប់តាមកាន់តែប្រសើរ។ Nodes PhysicalBone3D មាន
unconstrained pin joint ដែលភ្ជាប់មកជាមួយតាមលំនាំដើម។ ដើម្បីផ្លាស់ប្តូរ pin joint
សូមជ្រើសរើស node PhysicalBone3D ហើយផ្លាស់ប្តូរប្រភេទ constraint នៅក្នុងផ្នែក :menu:`Joint`
នៃ inspector។ នៅទីនោះ អ្នកអាចផ្លាស់ប្តូរទិសដៅ និងដែនកំណត់របស់ constraint។

សន្លាក់ (Joints) ក៏មាន gizmo ដែលមើលឃើញនៅក្នុង 3D editor ផងដែរ ដូច្នេះអ្នកអាចមើលឃើញ constraints
របស់ពួកវាកំពុងដំណើរការ។

.. figure:: img/ragdoll_system_adjust_joints_inspector.webp
   :align: center
   :alt: ការកែសម្រួលសន្លាក់នៅក្នុង inspector បន្ទាប់ពីជ្រើសរើស node PhysicalBone3D

   ការកែសម្រួលសន្លាក់នៅក្នុង inspector បន្ទាប់ពីជ្រើសរើស node PhysicalBone3D

.. tip::

    ដើម្បីទទួលបានទិដ្ឋភាពកាន់តែប្រសើរនៅពេលកែសម្រួលសន្លាក់ និងរាងប៉ះទង្គិច អ្នកអាចធ្វើដូចខាងក្រោម៖

    - លាក់ nodes PhysicalBone3D ដែលអ្នកមិនកំពុងធ្វើការជាមួយ ដើម្បីឱ្យអ្នកអាចផ្តោត
      លើ nodes ដែលអ្នកកំពុងកែសម្រួល។
    - លាក់ MeshInstance3D របស់តួអង្គដោយចុចរូបតំណាងភ្នែកនៅជាប់នឹងវា
      នៅក្នុងផ្ទាំង scene tree។
    - លាក់ Skeleton3D gizmos ដើម្បីកុំឱ្យត្រីកោណពណ៌ទឹកក្រូចដែលតំណាងឱ្យគ្រោងឆ្អឹង
      បាំង viewport ខណៈពេលទុកផ្នែកដែលនៅសល់ឱ្យមើលឃើញ។
      ដើម្បីធ្វើដូច្នេះ សូមចុច :menu:`View > Gizmos > Skeleton3D` នៅផ្នែកខាងលើនៃ 3D editor
      viewport រហូតដល់រូបតំណាងភ្នែកលេចឡើងបិទ។
    - បិទបរិយាកាសមើលជាមុន (preview environment) ដោយចុចរូបតំណាងផែនដីនៅផ្នែកខាងលើនៃ
      3D editor viewport។
    - កំណត់ការកំណត់គម្រោង **Default Clear Color** ទៅជាពណ៌ខ្មៅសុទ្ធនៅក្នុង Project Settings។
      នេះមានប្រសិទ្ធភាពតែក្នុងករណីដែល preview environment ត្រូវបានបិទប៉ុណ្ណោះ។
    - ផ្លាស់ប្តូរ debug draw mode ដោយប្រើប៊ូតុង :menu:`Perspective`
      នៅជ្រុងខាងលើផ្នែកខាងឆ្វេងនៃ 3D editor viewport។ ជម្រើស :menu:`Display Wireframe`
      និង :menu:`Display Overdraw` មានប្រយោជន៍ជាពិសេសនៅពេលកែសម្រួល
      រាងប៉ះទង្គិច ព្រោះពួកវាអនុញ្ញាតឱ្យអ្នកមើលឃើញឆ្លងកាត់ mesh ដើម។
    - ប្រើ orthographic camera ដោយចុចប៊ូតុង :button:`X`/:button:`Y`/:button:`Z`
      នៅជ្រុងខាងលើផ្នែកខាងស្តាំនៃ 3D editor viewport។

នេះគឺជាបញ្ជីសន្លាក់ដែលមាន៖

- **None:** មិនអនុវត្ត constraint ណាមួយឡើយ។
- **ConeJoint:** Ball-and-socket។ មានប្រយោជន៍សម្រាប់ស្មា ត្រគាក ក។
- **HingeJoint:** ផ្តល់នូវ angular constraint; គិតទៅវាដូចជាត្រចៀកទ្វារ។
  មានប្រយោជន៍សម្រាប់កែងដៃ និងជង្គង់។
- **PinJoint:** រក្សាតួពីរឱ្យភ្ជាប់គ្នា *(លំនាំដើម)*។
  នាំឱ្យមានការ "ខ្ញាំចូលគ្នា" (crumpling) នៃឆ្អឹង ដូច្នេះវាត្រូវបានណែនាំឱ្យប្រើប្រភេទសន្លាក់ផ្សេងទៀត
  សម្រាប់តួអង្គភាគច្រើនជំនួសវិញ។
- **SliderJoint:** រំកិលឆ្អឹងមួយតាមបណ្តោយឆ្អឹងមួយទៀតនៅលើអ័ក្សជាក់លាក់មួយ។
- **6DOFJoint:** សន្លាក់ដែលមានអនុភាពបំផុត ផ្តល់ទាំង linear និង angular constraints
  ប៉ុន្តែក៏ស្មុគស្មាញបំផុតក្នុងការកំណត់រចនាសម្ព័ន្ធផងដែរ។

ប្រសិនបើមិនប្រាកដ សូមចាប់ផ្តើមជាមួយ HingeJoint និង ConeJoint ព្រោះពួកវាគ្របដណ្តប់ករណីប្រើប្រាស់ភាគច្រើន៖

- សម្រាប់ HingeJoint ត្រូវប្រាកដថាបើក **Angular Limit** នៅក្នុងផ្នែក
  :menu:`Joint Constraints` នៃ inspector។ បន្ទាប់ពីបើកវា
  អ្នកអាចមើលឃើញមុំដែលវាត្រូវបានកំណត់នៅក្នុង viewport។
  អ្នកអាចបង្វិល PhysicalBone3D ដើម្បីផ្លាស់ប្តូរអ័ក្សដែលសន្លាក់
  ត្រូវបានកំណត់ បន្ទាប់មកកែសម្រួលមុំ។
- សម្រាប់ ConeJoint ជាធម្មតាល្អបំផុតគឺកំណត់ **Swing Span** ចន្លោះពី 20 ទៅ
  90 ដឺក្រេ និង **Twist Span** ចន្លោះពី 20 ទៅ 45 ដឺក្រេ។

កែសម្រួលរាងប៉ះទង្គិច (Adjust collision shapes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

កិច្ចការបន្ទាប់គឺការកែសម្រួលរាងប៉ះទង្គិច និងទំហំនៃឆ្អឹងរូបវន្ត
ឱ្យត្រូវនឹងផ្នែកនៃរាងកាយដែលឆ្អឹងនីមួយៗគួរធ្វើត្រាប់តាម។

វាត្រូវបានណែនាំឱ្យកែសម្រួលរាងប៉ះទង្គិច *បន្ទាប់ពី* កែសម្រួលសន្លាក់ និង constraints
ព្រោះការបង្វិលសន្លាក់ក៏នឹងបង្វិលរាងប៉ះទង្គិចផងដែរ។ ដើម្បីជៀសវាងការ
ត្រូវកែសម្រួលរាងប៉ះទង្គិចពីរដង វាល្អប្រសើរជាងក្នុងការកែសម្រួលសន្លាក់ជាមុនសិន។

ចំណាំថាវាអាចទៅរួចក្នុងការមានរាងប៉ះទង្គិចច្រើនជា child នៃ node
PhysicalBone3D មួយ។ នេះអាចមានប្រយោជន៍ដើម្បីតំណាងឱ្យរាងស្មុគស្មាញជាពិសេស
នៃអវយវៈដែលរឹងមាំ។

.. tip::

    ដើម្បីផ្អាកការចាក់ animation ខណៈពេលកែសម្រួល ragdoll សូមជ្រើសរើស
    node ``AnimationTree`` ហើយបិទលក្ខណៈសម្បត្តិ **Active** នៅក្នុង Inspector។
    ចងចាំថាត្រូវបើកវាម្តងទៀតនៅពេលអ្នករួចរាល់ ព្រោះវាគ្រប់គ្រងការចាក់ animation
    ក្នុងអំឡុងពេលលេងហ្គេម។

.. figure:: img/ragdoll_system_adjust_collision_shapes.webp
   :align: center
   :alt: ការកែសម្រួលរាងប៉ះទង្គិចនៅក្នុង 3D editor

   ការកែសម្រួលរាងប៉ះទង្គិចនៅក្នុង 3D editor

នេះគឺជាលទ្ធផលចុងក្រោយ៖

.. figure:: img/ragdoll_system_result.webp
   :align: center
   :alt: លទ្ធផលបន្ទាប់ពីកែសម្រួលសន្លាក់ និងរាងប៉ះទង្គិច (mesh អ្នកលេងត្រូវបានលាក់ដើម្បីងាយស្រួលមើល)

   លទ្ធផលបន្ទាប់ពីកែសម្រួលសន្លាក់ និងរាងប៉ះទង្គិច (mesh អ្នកលេងត្រូវបានលាក់ដើម្បីងាយស្រួលមើល)

ធ្វើត្រាប់តាម Ragdoll (Simulate the ragdoll)
--------------------------------------------

ឥឡូវនេះ ragdoll រួចរាល់សម្រាប់ប្រើប្រាស់ហើយ។ ដើម្បីចាប់ផ្តើមការធ្វើត្រាប់តាម និងចាក់ចលនា ragdoll
អ្នកត្រូវហៅវិធីសាស្ត្រ
:ref:`PhysicalBoneSimulator3D.physical_bones_start_simulation() <class_PhysicalBoneSimulator3D_method_physical_bones_start_simulation>`។
ភ្ជាប់ script ទៅនឹង node :ref:`PhysicalBoneSimulator3D <class_PhysicalBoneSimulator3D>`
ដែលជា parent នៃ nodes PhysicalBone3D ទាំងអស់នៅក្នុង scene របស់យើង បន្ទាប់មកហៅវានៅក្នុងវិធីសាស្ត្រ
``_ready`` របស់ script៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        physical_bones_start_simulation()

 .. code-tab:: csharp

    public override void _Ready()
    {
        PhysicalBonesStartSimulation();
    }

ដើម្បីបញ្ឈប់ការធ្វើត្រាប់តាម សូមហៅវិធីសាស្ត្រ
:ref:`PhysicalBoneSimulator3D.physical_bones_stop_simulation() <class_PhysicalBoneSimulator3D_method_physical_bones_stop_simulation>`។

.. video:: video/ragdoll_system_full_simulation.webm
    :alt: ការធ្វើត្រាប់តាមពេញលេញនៃប្រព័ន្ធ ragdoll ដោយអ្នកលេងដួលទៅលើដី
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

អ្នកក៏អាចកំណត់ការធ្វើត្រាប់តាមទៅត្រឹមតែឆ្អឹងពីរបីប៉ុណ្ណោះ។ នេះអាចមានប្រយោជន៍
ដើម្បីបង្កើតបែបផែនដូចជាអវយវៈ ragdoll ឬវត្ថុភ្ជាប់ដែលអាចធ្វើអន្តរកម្ម
ជាមួយពិភពលោក។ ដើម្បីធ្វើដូច្នេះ សូមបញ្ជូនឈ្មោះឆ្អឹង (*មិនមែន* ឈ្មោះ node
PhysicalBone3D ទេ) ជាប៉ារ៉ាម៉ែត្រ។ ដើម្បីមើលឈ្មោះឆ្អឹង សូមមើលលក្ខណៈសម្បត្តិ
**Bone Name** នៅក្នុង inspector បន្ទាប់ពីជ្រើសរើស node PhysicalBone3D។

.. tip::

    នៅពេលប្រើគ្រោងឆ្អឹងរូបវន្តដែលបង្កើតដោយស្វ័យប្រវត្តិដូចបានបង្ហាញក្នុងមេរៀននេះ
    ឈ្មោះឆ្អឹងក៏មាននៅក្នុងឈ្មោះ node ផងដែរ។ ឧទាហរណ៍ នៅក្នុង
    ``Physical Bone l-arm``, ``l-arm`` គឺជាឈ្មោះឆ្អឹង។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        physical_bones_start_simulation(["l-arm", "r-arm"])

 .. code-tab:: csharp

    public override void _Ready()
    {
        PhysicalBonesStartSimulation(["l-arm", "r-arm"]);
    }

ចំណាំថាឈ្មោះឆ្អឹងដែលមិនមាននឹងមិនបោះពុម្ពកំហុស ឬការព្រមានណាមួយឡើយ។ ប្រសិនបើ
គ្មានអ្វីកើតឡើងនៅពេលចាប់ផ្តើមការធ្វើត្រាប់តាម (ឬប្រសិនបើរាងកាយទាំងមូលក្លាយជា ragdoll
ជំនួសឱ្យតែឆ្អឹងជាក់លាក់) សូមពិនិត្យមើលបញ្ជីឆ្អឹងដែលបានផ្តល់ឱ្យម្តងទៀត។

នេះគឺជាឧទាហរណ៍នៃការធ្វើត្រាប់តាម ragdoll មួយផ្នែក៖

.. video:: video/ragdoll_system_partial_simulation.webm
    :alt: ការធ្វើត្រាប់តាមមួយផ្នែកនៃប្រព័ន្ធ ragdoll ដោយដៃរលាស់ខណៈពេលអ្នកលេងកំពុងដើរ
    :autoplay:
    :loop:
    :muted:
    :align: default
    :width: 100%

.. tip::

    ដើម្បីគ្រប់គ្រងថាតើការធ្វើត្រាប់តាម ragdoll មួយផ្នែកប៉ះពាល់ដល់ចលនាទូទៅខ្លាំងប៉ុណ្ណា
    អ្នកអាចកែសម្រួលលក្ខណៈសម្បត្តិ **Influence** នៅក្នុង node
    :ref:`PhysicalBoneSimulator3D <class_PhysicalBoneSimulator3D>` ដែលជា
    parent នៃ nodes PhysicalBone3D ទាំងអស់។ តាមលំនាំដើម វាត្រូវបានកំណត់ទៅ ``1.0`` ដែលមានន័យថា
    ការធ្វើត្រាប់តាម ragdoll ជំនួសចលនាដែលនៅសល់ទាំងស្រុង។

Collision layer និង mask
~~~~~~~~~~~~~~~~~~~~~~~~

ត្រូវប្រាកដថាអ្នករៀបចំ collision layers និង masks របស់អ្នកឱ្យបានត្រឹមត្រូវ ដើម្បីកុំឱ្យ
capsule របស់ CharacterBody3D មករារាំងការធ្វើត្រាប់តាមរូបវិទ្យា។
ចងចាំថាកែសម្រួល collision layer និង mask នៅក្នុង scene កាក់ផងដែរ
ដើម្បីឱ្យអ្នកលេងនៅតែអាចប្រមូលកាក់បាន៖

.. figure:: img/ragdoll_system_collision_layers_masks.webp
   :align: center
   :alt: Layers និង masks ត្រូវតែកែសម្រួលទៅតម្លៃទាំងនេះនៅក្នុង inspector សម្រាប់ node នីមួយៗ

   Layers និង masks ត្រូវតែកែសម្រួលទៅតម្លៃទាំងនេះនៅក្នុង inspector សម្រាប់ node នីមួយៗ

អ្នកអាចរកឃើញ GridMap នៅក្នុង 3D platformer demo ក្នុង ``stage/grid_map.scn``។
Node Area3D របស់កាក់ (ដែល layers និង masks ត្រូវតែកែសម្រួលលើវា)
អាចរកបាននៅ ``coin/coin.tscn``។

.. tip::

    ដើម្បីជ្រើសរើស nodes PhysicalBone3D ទាំងអស់យ៉ាងឆាប់រហ័ស សូមបញ្ចូល ``t:PhysicalBone3D`` នៅក្នុង
    របារស្វែងរកនៅផ្នែកខាងលើនៃផ្ទាំង scene tree។ នេះត្រង scene tree
    ឱ្យបង្ហាញតែ nodes PhysicalBone3D ប៉ុណ្ណោះ ដែលអនុញ្ញាតឱ្យអ្នកជ្រើសរើសពួកវាទាំងអស់ក្នុងពេលតែមួយ
    ដោយប្រើ :kbd:`Shift + Left mouse button` នៅលើធាតុដំបូង និងចុងក្រោយ។

ប្រសិនបើមិនធ្វើដូច្នេះទេ ការប៉ះទង្គិចនឹងមានឥរិយាបថមិនត្រឹមត្រូវ ព្រោះអ្នកលេងនឹងប៉ះទង្គិច
ជាមួយ ragdoll (ដែលមិនសកម្ម) របស់ខ្លួនឯង។ នេះអាចបណ្តាលឱ្យអ្នកលេង
លោតជុំវិញយ៉ាងខ្លាំង ឬជាប់គាំង។

ដូច RigidBody3D ដែរ PhysicalBone3D គាំទ្រករណីលើកលែងការប៉ះទង្គិចតាមរយៈកូដ
ដោយប្រើវិធីសាស្ត្រ :ref:`physical_bones_add_collision_exception() <class_PhysicalBoneSimulator3D_method_physical_bones_add_collision_exception>`
និង :ref:`physical_bones_remove_collision_exception() <class_PhysicalBoneSimulator3D_method_physical_bones_remove_collision_exception>`។
នេះអាចត្រូវបានប្រើដើម្បីការពារការប៉ះទង្គិចជាមួយវត្ថុជាក់លាក់មួយ
ដោយមិនពឹងផ្អែកលើ layers និង masks។

.. seealso::

    សម្រាប់ព័ត៌មានបន្ថែម សូមមើល :ref:`doc_physics_introduction_collision_layers_and_masks`។
