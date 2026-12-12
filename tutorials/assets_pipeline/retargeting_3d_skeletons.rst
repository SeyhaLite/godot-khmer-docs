.. _doc_retargeting_3d_skeletons:

ការតម្រង់ទិសដៅ Skeletons 3D ឡើងវិញ (Retargeting 3D Skeletons)
================================================================

ដើម្បីចែករំលែក animations រវាង Skeletons ច្រើន
------------------------------------------------

Godot មាន tracks Position/Rotation/Scale 3D (ដែលឯកសារនេះហៅថា "Transform" tracks)
ជាមួយ Nodepaths ទៅកាន់ឆ្អឹងសម្រាប់ Skeleton bone animation។ នេះមានន័យថាអ្នកមិនអាច
ចែករំលែក animations រវាង Skeletons ច្រើនដោយគ្រាន់តែប្រើឈ្មោះឆ្អឹងដូចគ្នានោះទេ។

Godot អនុញ្ញាតឱ្យឆ្អឹងនីមួយៗមានទំនាក់ទំនង parent-child ហើយអាចមាន rotation
និង scale ក៏ដូចជា position ដែលមានន័យថាឆ្អឹងដែលមានឈ្មោះដូចគ្នានៅតែអាច
មានតម្លៃ Transform ខុសគ្នា។

Skeleton រក្សាទុកតម្លៃ Transform ដែលចាំបាច់សម្រាប់ឥរិយាបថលំនាំដើមជា Bone Rest។
ប្រសិនបើ Bone Pose ស្មើនឹង Bone Rest វាមានន័យថា Skeleton ស្ថិតនៅក្នុងឥរិយាបថលំនាំដើម។

.. note:: Godot 3 និង Godot 4 មានឥរិយាបថ Bone Pose ខុសគ្នា។
          នៅក្នុង Godot 3, Bone Pose គឺទាក់ទងទៅនឹង Bone Rest ប៉ុន្តែនៅក្នុង Godot 4
          វារួមបញ្ចូល Bone Rest។ សូមមើល
          `អត្ថបទនេះ <https://godotengine.org/article/animation-data-redesign-40>`__
          សម្រាប់ព័ត៌មានបន្ថែម។

ម៉ូដែល Skeletal មាន Bone Rests ខុសៗគ្នាអាស្រ័យលើបរិស្ថានដែល
ពួកវាត្រូវបាននាំចេញ។ ឧទាហរណ៍ ឆ្អឹងនៃម៉ូដែល glTF ដែលនាំចេញពី Blender
មាន "Edit Bone Orientation" ជា Bone Rest rotation។ ទោះជាយ៉ាងណាក៏ដោយ មានម៉ូដែល skeletal
ដែលគ្មាន Bone Rest rotations ណាមួយឡើយ ដូចជាម៉ូដែល glTF ដែលនាំចេញពី Maya។

ដើម្បីចែករំលែក animations នៅក្នុង Godot ចាំបាច់ត្រូវផ្គូផ្គង Bone Rests ក៏ដូចជា Bone Names
ដើម្បីលុប tracks ដែលមិនចង់បានក្នុងករណីខ្លះ។ អ្នកអាចធ្វើវាបានដោយប្រើកម្មវិធីនាំចូលឈុត។

ជម្រើសសម្រាប់ Retargeting
-------------------------

Bone Map
~~~~~~~~

នៅពេលអ្នកជ្រើសរើស node Skeleton3D នៅក្នុងម៉ឺនុយនាំចូលឈុតកម្រិតខ្ពស់ ម៉ឺនុយមួយនឹងបង្ហាញឡើង
នៅផ្នែកខាងស្តាំដែលមានផ្នែក "Retarget"។ ផ្នែក Retarget មានលក្ខណៈសម្បត្តិតែមួយគត់គឺ ``bone_map``។

.. image:: img/retargeting1.webp

ដោយជ្រើសរើស Skeleton node ជាមុនសិន សូមរៀបចំ :ref:`class_bonemap` និង :ref:`class_skeletonprofile` ថ្មីមួយ។
Godot មានការកំណត់ជាមុនហៅថា :ref:`class_skeletonprofilehumanoid` សម្រាប់ម៉ូដែលមនុស្ស (humanoid)។
មេរៀននេះដំណើរការដោយសន្មត់ថាអ្នកកំពុងប្រើ :ref:`class_skeletonprofilehumanoid`។

.. note:: ប្រសិនបើអ្នកត្រូវការ profile ដែលខុសពី :ref:`class_skeletonprofilehumanoid` អ្នកអាចនាំចេញ
          :ref:`class_skeletonprofile` ពីកម្មវិធីកែសម្រួលដោយជ្រើសរើស Skeleton3D ហើយប្រើម៉ឺនុយ **Skeleton3D** នៅក្នុងរបារឧបករណ៍របស់ 3D viewport។

នៅពេលអ្នកប្រើ :ref:`class_skeletonprofilehumanoid` ការផ្គូផ្គងដោយស្វ័យប្រវត្តិ (auto-mapping) នឹងត្រូវបានអនុវត្តនៅពេល
:ref:`class_skeletonprofile` ត្រូវបានកំណត់។ ប្រសិនបើ auto-mapping មិនដំណើរការល្អ អ្នកអាចផ្គូផ្គងឆ្អឹងដោយដៃបាន។

.. image:: img/retargeting2.webp

ការផ្គូផ្គងទំនាក់ទំនង parent-child ដែលបាត់ ស្ទួន ឬមិនត្រឹមត្រូវណាមួយ នឹងត្រូវបានបង្ហាញ
ដោយប៊ូតុងពណ៌ស្វាយ / ក្រហម (អាស្រ័យលើការកំណត់កម្មវិធីកែសម្រួល)។ វាមិនរារាំងដំណើរការនាំចូលទេ
ប៉ុន្តែវាព្រមានថា animations ប្រហែលជាមិនត្រូវបានចែករំលែកយ៉ាងត្រឹមត្រូវឡើយ។

.. note:: ការផ្គូផ្គងដោយស្វ័យប្រវត្តិប្រើការផ្គូផ្គងលំនាំ (pattern matching) សម្រាប់ឈ្មោះឆ្អឹង។ ដូច្នេះយើងណែនាំ
          ឱ្យប្រើឈ្មោះភាសាអង់គ្លេសទូទៅសម្រាប់ឆ្អឹង។

បន្ទាប់ពីអ្នករៀបចំ ``bone_map`` រួច ជម្រើសជាច្រើនអាចរកបាននៅក្នុងផ្នែកខាងក្រោម។

.. image:: img/retargeting3.webp

Remove Tracks
~~~~~~~~~~~~~

ប្រសិនបើអ្នកនាំចូលធនធានជា :ref:`class_animationlibrary` ដែលនឹងត្រូវបានចែករំលែក យើងណែនាំឱ្យបើកជម្រើសទាំងនេះ។
ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកនាំចូលធនធានជាឈុត ជម្រើសទាំងនេះគួរតែត្រូវបានបិទក្នុងករណីខ្លះ។
ឧទាហរណ៍ ប្រសិនបើអ្នកនាំចូលតួអង្គដែលមានគ្រឿងបន្ថែមមានចលនា (animated accessories)
ជម្រើសទាំងនេះអាចបណ្តាលឱ្យគ្រឿងបន្ថែមមិនមានចលនា។

Except Bone Transform
^^^^^^^^^^^^^^^^^^^^^

លុប tracks ណាមួយលើកលែងតែ bone Transform track ចេញពី animations។

Unimportant Positions
^^^^^^^^^^^^^^^^^^^^^

លុប Position tracks ក្រៅពី ``root_bone`` និង ``scale_base_bone``
ដែលបានកំណត់ក្នុង :ref:`class_skeletonprofile` ចេញពី animations។ នៅក្នុង :ref:`class_skeletonprofilehumanoid`
នេះមានន័យថាលុប Position tracks ក្រៅពី "Root" និង "Hips"។
ចាប់តាំងពី Godot 4 មក animations រួមបញ្ចូល Bone Rest នៅក្នុងតម្លៃ Transform។ ប្រសិនបើអ្នកបិទជម្រើសនេះ
animation អាចផ្លាស់ប្តូររូបរាងរាងកាយដោយមិនអាចទស្សន៍ទាយបាន។

Unmapped Bones
^^^^^^^^^^^^^^

លុប unmapped bone Transform tracks ចេញពី animations។

Bone Renamer
~~~~~~~~~~~~

Rename Bones
^^^^^^^^^^^^

ប្តូរឈ្មោះឆ្អឹងដែលបានផ្គូផ្គង។

Unique Node
^^^^^^^^^^^

ធ្វើឱ្យ Skeleton ក្លាយជា node តែមួយគត់ដែលមានឈ្មោះបានបញ្ជាក់នៅក្នុង ``skeleton_name``។
វាអនុញ្ញាតឱ្យ animation track paths ត្រូវបានបង្រួបបង្រួមដោយឯករាជ្យពីឋានានុក្រមឈុត (scene hierarchy)។

Rest Fixer
~~~~~~~~~~

ឥរិយាបថយោងដែលបានកំណត់ក្នុង :ref:`class_skeletonprofilehumanoid` មានច្បាប់ដូចខាងក្រោម៖

* មនុស្ស (humanoid) ស្ថិតក្នុងឥរិយាបថ T-pose
* មនុស្ស (humanoid) បែរមុខទៅ +Z នៅក្នុងប្រព័ន្ធកូអរដោនេដៃស្តាំ Y-UP
* មនុស្ស (humanoid) មិនគួរមាន Transform ជា Node ទេ
* តម្រង់អ័ក្ស +Y ពីសន្លាក់មេ (parent joint) ទៅសន្លាក់កូន (child joint)
* ការបង្វិល +X បត់សន្លាក់ដូចសាច់ដុំកន្ត្រាក់

ច្បាប់ទាំងនេះគឺជានិយមន័យដ៏ងាយស្រួលសម្រាប់ blend animation និង Inverse Kinematics (IK)។
ប្រសិនបើម៉ូដែលរបស់អ្នកមិនត្រូវគ្នានឹងនិយមន័យនេះទេ អ្នកត្រូវជួសជុលវាជាមួយនឹងជម្រើសទាំងនេះ។

Apply Node Transforms
^^^^^^^^^^^^^^^^^^^^^

ប្រសិនបើធនធានមិនត្រូវបាននាំចេញយ៉ាងត្រឹមត្រូវសម្រាប់ការចែករំលែកទេ Skeleton ដែលបាននាំចូលអាចមាន
Transform ជា Node មួយ។ ឧទាហរណ៍ glTF ដែលនាំចេញពី Blender ដោយគ្មានការអនុវត្ត "Apply Transform"
គឺជាករណីមួយបែបនេះ។ វាមើលទៅដូចជាម៉ូដែលត្រូវគ្នានឹងនិយមន័យ
ប៉ុន្តែ Transforms ខាងក្នុងគឺខុសពីនិយមន័យ។
ជម្រើសនេះជួសជុលម៉ូដែលបែបនេះដោយអនុវត្ត Transforms នៅពេលនាំចូល។

.. note:: ប្រសិនបើឈុតដែលបាននាំចូលមានវត្ថុផ្សេងក្រៅពី Skeletons ជម្រើសនេះអាចមានផលប៉ះពាល់អវិជ្ជមាន។

Normalize Position Tracks
^^^^^^^^^^^^^^^^^^^^^^^^^

Position track ត្រូវបានប្រើភាគច្រើនសម្រាប់ចលនាម៉ូដែល ប៉ុន្តែការចែករំលែក animation ផ្លាស់ទី
រវាងម៉ូដែលដែលមានកម្ពស់ខុសគ្នា អាចបណ្តាលឱ្យមើលទៅដូចជារអិល
ដោយសារភាពខុសគ្នានៃប្រវែងជំហាន។ ជម្រើសនេះធ្វើនិយ័តកម្ម (normalizes) តម្លៃ Position track
ដោយផ្អែកលើកម្ពស់ ``scale_base_bone``។ កម្ពស់ ``scale_base_bone`` ត្រូវបានរក្សាទុក
នៅក្នុង Skeleton ជា ``motion_scale`` ហើយតម្លៃ Position track ដែលបានធ្វើនិយ័តកម្មត្រូវបាន
គុណនឹងតម្លៃនោះនៅពេលចាក់។ ប្រសិនបើជម្រើសនេះត្រូវបានបិទ Position tracks
មិនត្រូវបានធ្វើនិយ័តកម្មទេ ហើយ ``motion_scale`` របស់ Skeleton ត្រូវបាននាំចូលជានិច្ចជា ``1.0``។

ជាមួយ :ref:`class_skeletonprofilehumanoid`, ``scale_base_bone`` គឺ "Hips" ដូច្នេះកម្ពស់របស់ Hips ត្រូវបានប្រើជា ``motion_scale``។

Overwrite Axis
^^^^^^^^^^^^^^

បង្រួបបង្រួម Bone Rests របស់ម៉ូដែលដោយសរសេរជាន់ពីលើវា ដើម្បីឱ្យត្រូវនឹងឥរិយាបថយោងដែលបានកំណត់ក្នុង :ref:`class_skeletonprofile`។

.. note:: នេះគឺជាជម្រើសដ៏សំខាន់បំផុតសម្រាប់ការចែករំលែក animations នៅក្នុង Godot 4
          ប៉ុន្តែសូមប្រយ័ត្នថាជម្រើសនេះអាចបង្កើតលទ្ធផលមិនល្អខ្លាំង **ប្រសិនបើ Bone Rest ដើមដែលបានកំណត់ពីខាងក្រៅមានសារៈសំខាន់**។
          ប្រសិនបើអ្នកចង់ចែករំលែក animations ដោយរក្សា Bone Rest ដើម
          សូមពិចារណាប្រើ `Realtime Retarget Module <https://github.com/TokageItLab/realtime_retarget>`__។

Fix Silhouette
^^^^^^^^^^^^^^

ព្យាយាមធ្វើឱ្យទម្រង់រាង (silhouette) របស់ម៉ូដែលត្រូវគ្នានឹងឥរិយាបថយោងដែលបានកំណត់ក្នុង :ref:`class_skeletonprofile`
ដូចជា T-Pose។ វាមិនអាចជួសជុលទម្រង់រាងដែលខុសគ្នាខ្លាំងពេកបានទេ ហើយវាប្រហែលជាមិនដំណើរការសម្រាប់ការជួសជុល bone roll ឡើយ។

ជាមួយ :ref:`class_skeletonprofilehumanoid` ជម្រើសនេះមិនចាំបាច់បើកសម្រាប់ម៉ូដែល T-pose ទេ
ប៉ុន្តែគួរតែត្រូវបានបើកសម្រាប់ម៉ូដែល A-pose។ ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណីនោះ លទ្ធផលជើងដែលបានជួសជុល
អាចមិនល្អអាស្រ័យលើកម្ពស់កែងជើងរបស់ម៉ូដែល ដូច្នេះវាអាចចាំបាច់ត្រូវបន្ថែម
ឈ្មោះឆ្អឹង :ref:`class_skeletonprofile` ដែលអ្នកមិនចង់ជួសជុលទៅក្នុងអារេ ``filter`` ដូចក្នុងឧទាហរណ៍ខាងក្រោម។

.. image:: img/retargeting4.webp

ម្យ៉ាងទៀត សម្រាប់ម៉ូដែលដែលមានជង្គង់ ឬជើងកោង វាអាចចាំបាច់ត្រូវកែតម្រូវកម្ពស់ ``scale_base_bone``។
សម្រាប់រឿងនោះ អ្នកអាចប្រើជម្រើស ``base_height_adjustment``។
