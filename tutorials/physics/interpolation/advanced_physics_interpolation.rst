.. _doc_advanced_physics_interpolation:

អន្តរប៉ូលកម្មរូបវិទ្យាកម្រិតខ្ពស់
=================================

ទោះបីជាការណែនាំពីមុននឹងផ្តល់លទ្ធផលជាទីគាប់ចិត្តនៅក្នុងហ្គេមជាច្រើនក៏ដោយ
នៅក្នុងករណីខ្លះ អ្នកនឹងចង់ឈានទៅមួយជំហានទៀតដើម្បីទទួលបានលទ្ធផលល្អបំផុត
និងបទពិសោធន៍រលូនបំផុតតាមដែលអាចធ្វើទៅបាន។

ករណីលើកលែងចំពោះអន្តរប៉ូលកម្មរូបវិទ្យាដោយស្វ័យប្រវត្តិ
-----------------------------------------------------

សូម្បីតែនៅពេលអន្តរប៉ូលកម្មរូបវិទ្យាសកម្មក៏ដោយ ក៏អាចមានស្ថានភាពក្នុងតំបន់មួយចំនួនដែល
អ្នកនឹងទទួលបានអត្ថប្រយោជន៍ពីការបិទអន្តរប៉ូលកម្មស្វ័យប្រវត្តិសម្រាប់
:ref:`Node<class_Node>` មួយ (ឬមែកធាងនៃ :ref:`SceneTree<class_SceneTree>`) ហើយ
មានការគ្រប់គ្រងលម្អិតជាងមុនក្នុងការអនុវត្តអន្តរប៉ូលកម្មដោយដៃ។

នេះអាចធ្វើទៅបានដោយប្រើលក្ខណៈសម្បត្តិ :ref:`Node.physics_interpolation_mode<class_Node_property_physics_interpolation_mode>`
ដែលមាននៅក្នុង Nodes ទាំងអស់។ ឧទាហរណ៍ ប្រសិនបើអ្នកបិទអន្តរប៉ូលកម្ម
សម្រាប់ Node មួយ children នឹងរងផលប៉ះពាល់ជាបន្តបន្ទាប់ផងដែរ (ព្រោះតាមលំនាំដើមពួកវា
ស្នងការកំណត់ពី parent)។ នេះមានន័យថាអ្នកអាចបិទអន្តរប៉ូលកម្មយ៉ាងងាយស្រួលសម្រាប់
subscene ទាំងមូល។

.. figure:: img/physics_interpolation_mode.webp

គួរកត់សម្គាល់ថា ទាំងនៅក្នុង 2D និង 3D អន្តរប៉ូលកម្មរូបវិទ្យាត្រូវបានអនុវត្ត
លើ **local transform** នៃ instance នីមួយៗ។ កំឡុងពេល rendering, interpolated local
transforms ត្រូវបានបញ្ជូនចុះទៅ children។

នេះមានន័យថាប្រសិនបើ parent មាន ``physics_interpolation_mode`` កំណត់ទៅ ``On``
ប៉ុន្តែ child ត្រូវបានកំណត់ទៅ ``Off`` នោះ transform ដែលបានស្នងរបស់ child នឹងនៅតែត្រូវបាន
ធ្វើអន្តរប៉ូលកម្មប្រសិនបើ parent កំពុងផ្លាស់ទី។ *មានតែ local transform របស់ child ប៉ុណ្ណោះដែល
មិនត្រូវបានធ្វើអន្តរប៉ូលកម្ម។* ដូច្នេះការគ្រប់គ្រងឥរិយាបថ on/off នៃ nodes ទាមទារ
ការគិតគូរ និងការរៀបចំផែនការខ្លះ។

.. note::

          មុនពេល Godot 4.5 parent nodes មិនបានបញ្ជូន physics-interpolated
          transforms ទៅកាន់ children នៅក្នុង scene tree ទេ។ នេះអាចបណ្តាលឱ្យមានការរអាក់រអួល ("clunking")
          នៅក្នុង child ដំបូងដែលមាន ``physics_interpolation_mode`` ជា ``Off``។
          ដោយសារបញ្ហានេះ មេរៀនដំបូងៗជារឿយៗណែនាំឱ្យបញ្ជាក់
          កាមេរ៉ាដែលមិនធ្វើអន្តរប៉ូលកម្មនៅក្នុង global space (ឧទាហរណ៍ដោយការកំណត់
          :ref:`Node3D.top_level<class_Node3D_property_top_level>`)។
          ឥរិយាបថនេះត្រូវបានជួសជុលនៅក្នុង Godot 4.5។

ស្ថានភាពទូទៅបំផុតដែលអ្នកប្រហែលជាចង់អនុវត្តអន្តរប៉ូលកម្មផ្ទាល់ខ្លួនរបស់អ្នកគឺ
កាមេរ៉ា (Cameras)។

កាមេរ៉ា (Cameras)
~~~~~~~~~~~~~~~~~~

:ref:`class_Camera3D` អាចប្រើអន្តរប៉ូលកម្មស្វ័យប្រវត្តិដូច node
ដទៃទៀតដែរ។ ទោះជាយ៉ាងណាក៏ដោយ ដើម្បីទទួលបានលទ្ធផលល្អបំផុត ក្នុងករណីជាច្រើនវាត្រូវបានណែនាំឱ្យអ្នកប្រើ
វិធីសាស្ត្រដោយដៃសម្រាប់ការធ្វើអន្តរប៉ូលកម្មកាមេរ៉ា ជាពិសេសនៅអត្រា physics tick ទាប។

នេះគឺដោយសារអ្នកមើលងាយរងផលប៉ះពាល់ខ្លាំងចំពោះចលនាកាមេរ៉ា។ ឧទាហរណ៍
Camera3D ដែលតម្រឹមឡើងវិញបន្តិចរៀងរាល់ 1/10 នៃវិនាទី (នៅអត្រា 10tps tick) នឹង
ជារឿយៗអាចកត់សម្គាល់បាន។ អ្នកអាចទទួលបានលទ្ធផលរលូនជាងមុនឆ្ងាយដោយការផ្លាស់ទីកាមេរ៉ារៀងរាល់
frame នៅក្នុង ``_process`` ហើយដើរតាមគោលដៅដែលបានធ្វើអន្តរប៉ូលកម្មដោយដៃ។

អន្តរប៉ូលកម្មកាមេរ៉ាដោយដៃ
~~~~~~~~~~~~~~~~~~~~~~~~~

ឧទាហរណ៍ធម្មតា
^^^^^^^^^^^^^

ឧទាហរណ៍ធម្មតានៃវិធីសាស្ត្រផ្ទាល់ខ្លួនគឺការប្រើអនុគមន៍ ``look_at`` នៅក្នុង
Camera3D រៀងរាល់ frame ក្នុង ``_process()`` ដើម្បីមើលទៅ target node (ដូចជាអ្នកលេង)។

ប៉ុន្តែមានបញ្ហាមួយ។ ប្រសិនបើយើងប្រើ ``get_global_transform()`` បែបប្រពៃណីនៅលើ
"target" node របស់ Camera3D នោះ transform នេះនឹងផ្តោត Camera3D លើគោលដៅ *នៅ
physics tick បច្ចុប្បន្ន* ប៉ុណ្ណោះ។ នេះ *មិនមែន* ជាអ្វីដែលយើងចង់បានទេ ព្រោះកាមេរ៉ានឹងលោត
ទៅមកនៅលើរាល់ physics tick នៅពេលគោលដៅផ្លាស់ទី។ ទោះបីជាកាមេរ៉ាអាចត្រូវបាន
ធ្វើបច្ចុប្បន្នភាពរៀងរាល់ frame ក៏ដោយ វាមិនជួយផ្តល់ចលនារលូនទេ ប្រសិនបើ *គោលដៅ*
ផ្លាស់ប្តូរតែរៀងរាល់ physics tick។

get_global_transform_interpolated()
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

អ្វីដែលយើងពិតជាចង់ផ្តោតកាមេរ៉ាទៅលើ គឺមិនមែនជាទីតាំងនៃគោលដៅនៅលើ
physics tick ទេ ប៉ុន្តែជាទីតាំង *ដែលបានធ្វើអន្តរប៉ូលកម្ម (interpolated)* ពោលគឺទីតាំងដែល
គោលដៅនឹងត្រូវបានបង្ហាញ (rendered)។

យើងអាចធ្វើដូចនេះបានដោយប្រើអនុគមន៍ :ref:`Node3D.get_global_transform_interpolated<class_Node3D_method_get_global_transform_interpolated>`។
នេះដំណើរការដូចគ្នាបេះបិទនឹងការទទួលបាន :ref:`Node3D.global_transform<class_Node3D_property_global_transform>`
ប៉ុន្តែវាផ្តល់ឱ្យអ្នកនូវ *interpolated* transform (ក្នុងអំឡុងពេលហៅ ``_process()``)។

.. important:: ``get_global_transform_interpolated()`` គួរតែត្រូវបានប្រើតែម្តង ឬ
               ពីរដងប៉ុណ្ណោះសម្រាប់ករណីពិសេសដូចជាកាមេរ៉ា។ វា **មិនគួរ** ត្រូវបានប្រើ
               ពាសពេញកូដរបស់អ្នកទេ (ទាំងសម្រាប់ហេតុផលដំណើរការ និង
               ដើម្បីផ្តល់ការលេងហ្គេមត្រឹមត្រូវ)។

.. note:: ក្រៅពីករណីលើកលែងដូចជាកាមេរ៉ា ក្នុងករណីភាគច្រើន តក្កវិជ្ជាហ្គេមរបស់អ្នក
          គួរតែនៅក្នុង ``_physics_process()``។ នៅក្នុងតក្កវិជ្ជាហ្គេម អ្នកគួរតែហៅ
          ``get_global_transform()`` ឬ ``get_transform()`` ដែលនឹងផ្តល់
          physics transform បច្ចុប្បន្ន (នៅក្នុង global ឬ local space រៀងគ្នា) ដែល
          ជាធម្មតាជាអ្វីដែលអ្នកនឹងចង់បានសម្រាប់កូដលេងហ្គេម។

ឧទាហរណ៍ script កាមេរ៉ាដោយដៃ
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

នេះគឺជាឧទាហរណ៍មូលដ្ឋាននៃកាមេរ៉ាដែលដើរតាមគោលដៅដែលបានធ្វើអន្តរប៉ូលកម្ម៖

.. code-block:: gdscript

    extends Camera3D

    # Node that the camera will follow
    var _target

    # We will smoothly lerp to follow the target
    # rather than follow exactly
    var _target_pos : Vector3 = Vector3()

    func _ready() -> void:
        # Find the target node
        _target = get_node("../Player")

        # Turn off automatic physics interpolation for the Camera3D, manually.
        # This can alternatively be done in the Inspector.
        set_physics_interpolation_mode(Node.PHYSICS_INTERPOLATION_MODE_OFF)

    func _process(delta: float) -> void:
        # Find the current interpolated transform of the target
        var tr : Transform = _target.get_global_transform_interpolated()

        # Provide some delayed smoothed lerping towards the target position
        _target_pos = lerp(_target_pos, tr.origin, min(delta, 1.0))

        # Our interpolated target, and a vector pointing up.
        look_at(_target_pos, Vector3(0, 1, 0))

ការមើលដោយប្រើ Mouse (Mouse look)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Mouse look គឺជាវិធីទូទៅបំផុតក្នុងការគ្រប់គ្រងកាមេរ៉ា។ ប៉ុន្តែមានបញ្ហាមួយ។
មិនដូច keyboard input ដែលអាចត្រូវបានយកគំរូតាមកាលកំណត់នៅលើ physics tick នោះទេ ព្រឹត្តិការណ៍
ចលនា mouse អាចចូលមកជាបន្តបន្ទាប់។ កាមេរ៉ានឹងត្រូវបានរំពឹងថានឹងឆ្លើយតប និង
ដើរតាមចលនា mouse ទាំងនេះនៅលើ frame បន្ទាប់ ជំនួសឱ្យការរង់ចាំរហូតដល់
physics tick បន្ទាប់។

នៅក្នុងស្ថានភាពនេះ វាអាចប្រសើរជាងក្នុងការបិទអន្តរប៉ូលកម្មរូបវិទ្យាសម្រាប់ camera
node (ដោយប្រើ :ref:`Node.physics_interpolation_mode<class_Node_property_physics_interpolation_mode>`)
ហើយអនុវត្ត mouse input ដោយផ្ទាល់ទៅលើការបង្វិលកាមេរ៉ា ជំនួសឱ្យការអនុវត្តវានៅក្នុង
``_physics_process``។

ជារឿយៗ ជាពិសេសជាមួយកាមេរ៉ា និង camera rigs អ្នកនឹងចង់ប្រើការរួមបញ្ចូលគ្នានៃ
អន្តរប៉ូលកម្ម និងការមិនធ្វើអន្តរប៉ូលកម្ម ដូចនៅក្នុងឧទាហរណ៍ទាំងនេះ៖

- កាមេរ៉ា First person៖ ស្នងទីតាំងដែលបានធ្វើអន្តរប៉ូលកម្មរូបវិទ្យារបស់ parent physics
  body ប៉ុន្តែអនុវត្តការបង្វិល *ដោយគ្មាន* អន្តរប៉ូលកម្ម ដោយប្រើ mouse។
- កាមេរ៉ា Third person៖ កំណត់ទីតាំងគោលដៅ (កន្លែងដែលវាកំពុងមើលទៅ) ដោយហៅ
  :ref:`Node3D.get_global_transform_interpolated <class_Node3D_method_get_global_transform_interpolated>`
  ប៉ុន្តែផ្លាស់ទីកាមេរ៉ាជាមួយ mouse និង *ដោយគ្មាន* អន្តរប៉ូលកម្ម។

ជាធម្មតាអ្នកអាចធ្វើបែបនេះជាមួយ subscene ដែលរៀបចំដូចនេះ៖
*(កន្លែងដែល ``physics_interpolation_mode`` ត្រូវបានបញ្ជាក់ក្នុងដង្កៀបការ៉េ)*

.. code-block:: text

   PhysicsBody3D ["On"] (or inheriting "On")
   └── Node3D ["Off"] acting as a "rig" used to control yaw
       ├── MeshInstance3D ["Inherit"] for visuals
       └── Camera3D ["Inherit"] used to control pitch

ជាមួយនឹងការរៀបចំនេះ children ទាំងអស់នៃ "rig" node នឹងស្នង
ទីតាំងរលូនពី parent ``PhysicsBody3D`` ប៉ុន្តែអាចឆ្លើយតបភ្លាមៗទៅនឹង
ចលនា mouse ព្រោះ local transforms នឹងមិនត្រូវបានធ្វើអន្តរប៉ូលកម្មទេ។

មានការផ្លាស់ប្តូរ និងវ៉ារ្យ៉ង់ជាច្រើននៃប្រភេទកាមេរ៉ា ប៉ុន្តែវាគួរតែច្បាស់ថា
ក្នុងករណីជាច្រើន ការបិទអន្តរប៉ូលកម្មរូបវិទ្យាស្វ័យប្រវត្តិ និងការគ្រប់គ្រងរឿងនេះ
ដោយខ្លួនអ្នកអាចផ្តល់លទ្ធផលល្អប្រសើរជាងមុន។

ការបិទអន្តរប៉ូលកម្មនៅលើ nodes ផ្សេងទៀត
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ទោះបីជាកាមេរ៉ាគឺជាឧទាហរណ៍ទូទៅបំផុតក៏ដោយ មានករណីមួយចំនួនដែលអ្នក
ប្រហែលជាចង់ឱ្យ nodes ផ្សេងទៀតគ្រប់គ្រងអន្តរប៉ូលកម្មរបស់ពួកវាដោយខ្លួនឯង ឬមិនធ្វើអន្តរប៉ូលកម្ម។
ឧទាហរណ៍ សូមពិចារណាលើអ្នកលេងនៅក្នុងហ្គេមមើលពីលើ (top view game) ដែលការបង្វិលរបស់គាត់ត្រូវបានគ្រប់គ្រងដោយ
mouse look។ ការបិទអន្តរប៉ូលកម្មរូបវិទ្យាអនុញ្ញាតឱ្យការបង្វិលរបស់អ្នកលេងត្រូវគ្នានឹង
mouse ក្នុងពេលវេលាជាក់ស្តែង។ នេះនឹងត្រូវគ្នាទៅនឹង "rig" នៅក្នុងឧទាហរណ៍មុន ប៉ុន្តែ
ដោយគ្មានកាមេរ៉ាជា child។

MultiMeshes
~~~~~~~~~~~

ទោះបីជា visual Nodes ភាគច្រើនដើរតាមគំរូ single Node single visual instance ក៏ដោយ
MultiMeshes អាចគ្រប់គ្រង instances ជាច្រើនពី Node តែមួយ។ ដូច្នេះ ពួកវាមាន
អនុគមន៍បន្ថែមមួយចំនួនសម្រាប់គ្រប់គ្រងមុខងារអន្តរប៉ូលកម្មនៅលើមូលដ្ឋាន
*per-instance*។ អ្នកគួរតែស្វែងយល់ពីអនុគមន៍ទាំងនេះ ប្រសិនបើអ្នកកំពុងប្រើ
interpolated MultiMeshes។

- :ref:`MultiMesh.reset_instance_physics_interpolation<class_MultiMesh_method_reset_instance_physics_interpolation>`
- :ref:`MultiMesh.set_buffer_interpolated<class_MultiMesh_method_set_buffer_interpolated>`

ព័ត៌មានលម្អិតពេញលេញមាននៅក្នុងឯកសារ :ref:`MultiMesh<class_MultiMesh>`។
