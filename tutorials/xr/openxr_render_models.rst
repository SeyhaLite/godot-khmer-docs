.. _doc_openxr_render_models:

ម៉ូដែលបង្ហាញ OpenXR (OpenXR Render Models)
==========================================

មូលដ្ឋានគ្រឹះនៃការរចនា API របស់ OpenXR គឺការមិនពឹងផ្អែកលើវេទិកាជាក់លាក់ (platform agnostic) តាមដែលអាចធ្វើទៅបាន។
ឧទាហរណ៍ដ៏ល្អមួយនៃរឿងនេះគឺប្រព័ន្ធ action map របស់ OpenXR ដែល XR runtimes
ត្រូវតែគាំទ្រទម្រង់អន្តរកម្មស្នូល (core interaction profiles) ដើម្បីប្រើជាជម្រើសបម្រុង
ប្រសិនបើមិនមានទម្រង់អន្តរកម្មសម្រាប់ផ្នែករឹងដែលកំពុងប្រើប្រាស់ទេ។
នេះធានាថាកម្មវិធី OpenXR នៅតែបន្តដំណើរការ ទោះបីជានៅពេលប្រើនៅលើ
ផ្នែករឹងដែលមិនទាន់មាននៅពេលកម្មវិធីត្រូវបានចេញផ្សាយ
ឬដែលអ្នកអភិវឌ្ឍកម្មវិធីមិនមានលទ្ធភាពប្រើប្រាស់ក៏ដោយ។

ផលវិបាកនៃរឿងនេះគឺថាអ្នកអភិវឌ្ឍកម្មវិធីមិនដឹងដោយភាពប្រាកដប្រជាថា
ផ្នែករឹងអ្វីកំពុងត្រូវបានប្រើប្រាស់ទេ ព្រោះ XR runtime អាចកំពុងត្រាប់តាម
ផ្នែករឹងផ្សេងទៀត។
ដូច្នេះអ្នកអភិវឌ្ឍកម្មវិធីមិនអាចបង្ហាញអ្វីដែលទាក់ទងនឹងផ្នែករឹងពិតប្រាកដ
ដែលបានប្រើនោះទេ ករណីប្រើប្រាស់ញឹកញាប់បំផុតគឺការបង្ហាញឧបករណ៍បញ្ជាដែលអ្នកប្រើប្រាស់
កំពុងកាន់នៅពេលបច្ចុប្បន្ន។

ការបង្ហាញម៉ូដែលឧបករណ៍បញ្ជាត្រឹមត្រូវ និងការដាក់ទីតាំងម៉ូដែលទាំងនេះ
ឱ្យបានត្រឹមត្រូវ គឺមានសារៈសំខាន់សម្រាប់អារម្មណ៍នៃការជ្រមុជខ្លួនពិតប្រាកដ។

ត្រង់នេះហើយដែល `render models API <https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_EXT_render_models>`_ របស់ OpenXR ចូលមកជួយ។
API នេះអនុញ្ញាតឱ្យយើងសួរ XR runtime រកធនធាន 3D ដែលត្រឹមត្រូវ
សម្រាប់ផ្នែករឹងជាក់ស្តែងដែលកំពុងប្រើប្រាស់។
API នេះក៏អនុញ្ញាតឱ្យយើងសួររកទីតាំងនៃផ្នែករឹងនេះនៅក្នុង
tracking volume និងទីតាំងត្រឹមត្រូវនៃសមាសធាតុរងនៃផ្នែករឹងនេះផងដែរ។

ឧទាហរណ៍ យើងអាចដាក់ទីតាំង និងធ្វើឱ្យ trigger មានចលនាបានត្រឹមត្រូវ ឬបង្ហាញប៊ូតុង
ដែលកំពុងត្រូវបានចុច។

សម្រាប់ runtimes ទាំងឡាយណាដែលគាំទ្រ
`controller data source for hand tracking <https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_EXT_hand_tracking_data_source>`_
យើងក៏អាចដាក់ទីតាំងម្រាមដៃ និងដៃរបស់អ្នកប្រើប្រាស់បានត្រឹមត្រូវតាម
រូបរាងនៃឧបករណ៍បញ្ជាផងដែរ។
សូមកត់សម្គាល់ថាវាដំណើរការរួមគ្នាជាមួយ
`hand joints motion range extension <https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_EXT_hand_joints_motion_range>`_
ដើម្បីការពារការលិចចូលគ្នា (clipping) នៃម្រាមដៃ។

ណូដ OpenXR Render models
-------------------------

ណូដ :ref:`OpenXRRenderModelManager<class_OpenXRRenderModelManager>`
អាចត្រូវបានប្រើដើម្បីធ្វើស្វ័យប្រវត្តិកម្មមុខងារ render models ភាគច្រើន។
ណូដនេះតាមដាន render models សកម្មដែលបច្ចុប្បន្នត្រូវបានផ្តល់ជូន
ដោយ XR runtime។

វានឹងបង្កើតណូដកូនសម្រាប់ render model សកម្មនីមួយៗ ដែលបណ្តាលឱ្យ
render model នោះត្រូវបានបង្ហាញ។

ណូដនេះត្រូវតែមានណូដ :ref:`XROrigin3D<class_XROrigin3D>` ជា
បុព្វបុរស (ancestor)។

ប្រសិនបើ ``tracker`` ត្រូវបានកំណត់ទៅ ``Any`` ណូដរបស់យើងនឹងបង្ហាញ render models ទាំងអស់
ដែលកំពុងត្រូវបានតាមដាន។ ក្នុងករណីនេះ ណូដនេះត្រូវតែជាកូនផ្ទាល់
នៃណូដ :ref:`XROrigin3D<class_XROrigin3D>` របស់យើង។

ប្រសិនបើ ``tracker`` ត្រូវបានកំណត់ទៅ ``None set`` ណូដរបស់យើងនឹងបង្ហាញតែ render models
ដែលមិនមាន tracker ត្រូវបានកំណត់អត្តសញ្ញាណប៉ុណ្ណោះ។ ក្នុងករណីនេះ ណូដនេះ
ក៏ត្រូវតែជាកូនផ្ទាល់នៃណូដ :ref:`XROrigin3D<class_XROrigin3D>` របស់យើងផងដែរ។

ប្រសិនបើ ``tracker`` ត្រូវបានកំណត់ទៅ ``Left Hand`` ឬ ``Right Hand`` ណូដរបស់យើងនឹង
បង្ហាញតែ render models ដែលទាក់ទងនឹងដៃឆ្វេង ឬដៃស្តាំរបស់យើងរៀងៗខ្លួន។
ក្នុងករណីនេះ ណូដរបស់យើងអាចត្រូវបានដាក់ជ្រៅជាងនៅក្នុង scene tree។

.. warning::

    សម្រាប់ XR runtimes ភាគច្រើន នេះមានន័យថា render model តំណាងឱ្យឧបករណ៍បញ្ជា
    ដែលពិតជាកំពុងត្រូវបានកាន់ដោយអ្នកប្រើប្រាស់ ប៉ុន្តែនេះមិនមែនជាការធានាទេ។
    XR runtimes មួយចំនួននឹងតែងតែកំណត់ tracker ទៅដៃឆ្វេង ឬដៃស្តាំ
    ទោះបីជាឧបករណ៍បញ្ជាមិនត្រូវបានកាន់នៅពេលបច្ចុប្បន្ន ប៉ុន្តែកំពុងត្រូវបានតាមដានក៏ដោយ។
    អ្នកគួរតែសាកល្បងរឿងនេះជានិច្ច ព្រោះវានឹងនាំឱ្យមានឥរិយាបថដែលមិនចង់បាន។

ក្នុងករណីនេះ យើងក៏អាចបញ្ជាក់សកម្មភាពសម្រាប់ pose នៅក្នុង action map
ដោយកំណត់លក្ខណៈសម្បត្តិ ``make_local_to_pose`` ទៅជា pose action។
ប្រើវារួមគ្នាជាមួយណូដ :ref:`XRController3D<class_XRController3D>`
ដែលកំពុងប្រើ pose ដូចគ្នា ហើយឥឡូវនេះអ្នកអាចបន្ថែមស្រទាប់មួយដែលអនុញ្ញាតឱ្យ
អ្នកបង្វែរចេញពីទីតាំងដែលបានតាមដាននៃទាំងឧបករណ៍បញ្ជារបស់អ្នក និង
render model ដែលពាក់ព័ន្ធ (សូមមើលឧទាហរណ៍ខាងក្រោម)។

.. note::

    ការរួមបញ្ចូលខាងលើជាមួយការតាមដានដៃបង្កើតបញ្ហា
    ដែលការតាមដានដៃគឺឯករាជ្យទាំងស្រុងពីប្រព័ន្ធ action map។
    អ្នកនឹងត្រូវរួមបញ្ចូល poses នៃការតាមដានដៃ និងការតាមដានឧបករណ៍បញ្ជា
    ដើម្បីកំណត់ offset នៃ render models ឱ្យបានត្រឹមត្រូវ។

    រឿងនេះហួសពីវិសាលភាពនៃឯកសារនេះ។

ឧទាហរណ៍ Render model manager
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចទាញយក `គម្រោងសាកល្បង render models របស់យើង <https://github.com/godotengine/godot-demo-projects/tree/master/xr/openxr_render_models>`_
ដែលអនុវត្តការរៀបចំដែលបានពិពណ៌នាខាងក្រោម។

.. image:: img/openxr_render_models_setup.webp

នៅក្នុងការរៀបចំនេះ យើងឃើញណូដ :ref:`OpenXRRenderModelManager<class_OpenXRRenderModelManager>`
នៅខាងក្រោមណូដ :ref:`XROrigin3D<class_XROrigin3D>` របស់យើងដោយផ្ទាល់។
នៅលើណូដនេះ លក្ខណៈសម្បត្តិ ``target`` របស់យើងត្រូវបានកំណត់ទៅ ``None set`` ហើយនឹងគ្រប់គ្រង
ការបង្ហាញ render models ទាំងអស់ដែលបច្ចុប្បន្នមិនទាក់ទងនឹងឧបករណ៍បញ្ជាដៃឆ្វេង ឬ
ដៃស្តាំរបស់យើងទេ។

បន្ទាប់មកយើងឃើញការរៀបចំដូចគ្នាសម្រាប់ដៃឆ្វេង និងដៃស្តាំរបស់យើង ដូច្នេះយើងនឹងផ្តោតលើ
តែដៃឆ្វេងប៉ុណ្ណោះ។

យើងមាន :ref:`XRController3D<class_XRController3D>` ដែលនឹងតាមដាន
ទីតាំងនៃដៃរបស់យើង។

.. note::

    យើងកំពុងប្រើ ``grip`` pose នៅក្នុងឧទាហរណ៍នេះ។ ``palm`` pose
    អាចសមស្រប និងអាចទាយទុកជាមុនបានជាង ទោះជាយ៉ាងណាក៏ដោយ វាមិនត្រូវបានគាំទ្រ
    ដោយ XR runtimes ទាំងអស់ទេ។ សូមមើលគម្រោងសាកល្បង hand tracking សម្រាប់
    ដំណោះស្រាយក្នុងការប្តូររវាង poses ទាំងនេះដោយផ្អែកលើអ្វីដែលត្រូវបានគាំទ្រ។

ជាកូនរបស់ណូដ យើងមានណូដ :ref:`AnimatableBody3D<class_AnimatableBody3D>`
ដែលតាមដានទីតាំងនៃដៃរបស់យើង **ប៉ុន្តែ** នឹងធ្វើអន្តរកម្ម
ជាមួយវត្ថុរូបវិទ្យាដើម្បីបញ្ឈប់ដៃរបស់អ្នកលេងកុំឱ្យឆ្លងកាត់ជញ្ជាំង។ល។
ណូដនេះមាន collision shape ដែលរុំព័ទ្ធដៃ។

.. note::

    វាជាការសំខាន់ក្នុងការកំណត់ physics priority ដើម្បីឱ្យតក្កវិជ្ជានេះដំណើរការ
    បន្ទាប់ពីតក្កវិជ្ជារូបវិទ្យាណាមួយដែលផ្លាស់ទីណូដ XROrigin3D បើមិនដូច្នោះទេ ដៃ
    នឹងយឺតជាងមួយ frame។

ស្គ្រីបខាងក្រោមបង្ហាញពីការអនុវត្តមូលដ្ឋានសម្រាប់រឿងនេះដែលអ្នកអាចបង្កើត
បន្តទៀត។

.. code-block:: gdscript

    class_name CollisionHands3D
    extends AnimatableBody3D

    func _ready():
        # Make sure these are set correctly.
        top_level = true
        sync_to_physics = false
        process_physics_priority = -90

    func _physics_process(_delta):
        # Follow our parent node around.
        var dest_transform = get_parent().global_transform

        # We just apply rotation for this example.
        global_basis = dest_transform.basis

        # Attempt to move to where our tracked hand is.
        move_and_collide(dest_transform.origin - global_position)


ជាចុងក្រោយ យើងឃើញណូដ :ref:`OpenXRRenderModelManager<class_OpenXRRenderModelManager>` មួយទៀត
ណូដនេះមាន ``target`` កំណត់ទៅដៃដែលសមស្រប និង
``make_local_to_pose`` កំណត់ទៅ pose ត្រឹមត្រូវ។
វានឹងធានាថា render models ដែលទាក់ទងនឹងដៃនេះត្រូវបានបង្ហាញយ៉ាងត្រឹមត្រូវ
និងត្រូវបាន offset ប្រសិនបើកម្មវិធីគ្រប់គ្រងការប៉ះទង្គិច (collision handler) របស់យើងបានផ្លាស់ប្តូរទីតាំង។

.. raw:: html

    <div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; max-width: 100%; height: auto;">
        <iframe src="https://www.youtube-nocookie.com/embed/_gNOd7wQ62M" frameborder="0" allowfullscreen style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"></iframe>
    </div>


ណូដ Render model
-----------------

ណូដ :ref:`OpenXRRenderModel<class_OpenXRRenderModel>` អនុវត្ត
តក្កវិជ្ជាទាំងអស់ដើម្បីបង្ហាញ និងដាក់ទីតាំង render model ដែលបានផ្តល់ដោយ
render models API។

Instances នៃណូដនេះត្រូវបានបន្ថែមដោយណូដ render model manager ដែលយើងបានប្រើ
ខាងលើ ប៉ុន្តែអ្នកអាចធ្វើអន្តរកម្មជាមួយពួកវាដោយផ្ទាល់ប្រសិនបើអ្នកចង់។

នៅពេលណាដែល Godot ទទួលបានព័ត៌មានអំពី render model ថ្មី RID មួយ
ត្រូវបានបង្កើតដើម្បីយោងទៅ render model នោះ។

ដោយកំណត់ RID នោះទៅលក្ខណៈសម្បត្តិ ``render_model`` នៅលើណូដនេះ
ណូដនឹងចាប់ផ្តើមបង្ហាញ render model និងគ្រប់គ្រងទាំង
transform ដែលដាក់ render model នៅកន្លែងត្រឹមត្រូវ និង
ធ្វើឱ្យវត្ថុរងទាំងអស់មានចលនា។

អនុគមន៍ ``get_top_level_path`` នឹងត្រឡប់ top level path
ដែលភ្ជាប់ជាមួយ render model នេះ។ វានឹងចង្អុលទៅ
ដៃឆ្វេង ឬដៃស្តាំ។ ដោយសារ top level path អាចត្រូវបានកំណត់ ឬសម្អាត
អាស្រ័យលើថាតើអ្នកប្រើប្រាស់លើក ឬដាក់ឧបករណ៍បញ្ជាចុះ
អ្នកអាចភ្ជាប់ទៅ signal ``render_model_top_level_path_changes``
ហើយឆ្លើយតបទៅនឹងការផ្លាស់ប្តូរទាំងនេះ។

អាស្រ័យលើការរៀបចំរបស់អ្នកនៃណូដ
:ref:`OpenXRRenderModelManager<class_OpenXRRenderModelManager>`
render models នឹងត្រូវបានដកចេញ ឬបន្ថែមនៅពេល top level path របស់ពួកវាផ្លាស់ប្តូរ។

ការចូលប្រើ Backend (Backend access)
-----------------------------------

ណូដដែលយើងបានរៀបរាប់ខាងលើគ្រប់គ្រងតក្កវិជ្ជាបង្ហាញទាំងអស់
សម្រាប់យើង ប៉ុន្តែវាអាចទៅរួចក្នុងការធ្វើអន្តរកម្មជាមួយទិន្នន័យដែលជំរុញ
រឿងនេះដោយផ្ទាល់ និងបង្កើតការអនុវត្តផ្ទាល់ខ្លួនរបស់អ្នក។

សម្រាប់រឿងនេះ អ្នកអាចចូលប្រើ singleton
:ref:`OpenXRRenderModelExtension<class_OpenXRRenderModelExtension>`។

វត្ថុនេះក៏អនុញ្ញាតឱ្យអ្នកសួរថាតើ render models ត្រូវបាន
គាំទ្រ និងបើកដំណើរការនៅលើឧបករណ៍ដែលកំពុងប្រើប្រាស់បច្ចុប្បន្នដែរឬទេ ដោយ
ហៅអនុគមន៍ ``is_active`` នៅលើវត្ថុនេះ។

តក្កវិជ្ជាដែលភ្ជាប់មកជាមួយអនុវត្ត
`interaction render model API <https://registry.khronos.org/OpenXR/specs/1.1/html/xrspec.html#XR_EXT_interaction_render_model>`_
ដែលរាយបញ្ជី render models ទាំងអស់ដែលទាក់ទងនឹងឧបករណ៍បញ្ជា និងឧបករណ៍ស្រដៀងគ្នា
ដែលមានវត្តមាននៅក្នុង action map។
វានឹងបង្កើត និងដកចេញដោយស្វ័យប្រវត្តិនូវធាតុ render model
ដែលត្រូវបានបង្ហាញតាមរយៈ API នេះ។

នៅពេលផ្នែកបន្ថែមផ្សេងទៀតអាចប្រើបាន ពួកវាអាចត្រូវបានអនុវត្ត
នៅក្នុងកម្មវិធីជំនួយ GDExtension។ កម្មវិធីជំនួយបែបនេះអាចហៅ
``render_model_create`` និង ``render_model_destroy`` ដើម្បី
បង្កើតវត្ថុដែលនឹងផ្តល់សិទ្ធិចូលប្រើ render model នោះ
តាមរយៈ render models API ស្នូល។

អ្នកមិនគួរបំផ្លាញ render model នៅខាងក្រៅតក្កវិជ្ជានេះទេ។

អ្នកអាចភ្ជាប់ទៅ signals ``render_model_added`` និង
``render_model_removed`` ដើម្បីទទួលបានព័ត៌មាននៅពេល render models ថ្មី
ត្រូវបានបន្ថែម ឬដកចេញ។

វិធីសាស្ត្រស្នូលសម្រាប់ធ្វើការជាមួយ API នេះត្រូវបានរាយបញ្ជី
ខាងក្រោម៖

.. list-table:: អនុគមន៍ផ្នែកបន្ថែម Render model
   :header-rows: 1

   * - អនុគមន៍
     - ការពិពណ៌នា
   * - render_model_get_all
     - ផ្តល់នូវ array នៃ RIDs សម្រាប់ render models ទាំងអស់
       ដែលកំពុងត្រូវបានតាមដាន។
   * - render_model_new_scene_instance
     - ផ្តល់នូវឈុតថ្មីដែលមាន meshes ទាំងអស់
       ដែលត្រូវការដើម្បីបង្ហាញ render model។
   * - render_model_get_subaction_paths
     - ផ្តល់នូវបញ្ជីនៃ subaction paths ពី
       action map របស់អ្នកដែលទាក់ទងនឹង render model នេះ។
   * - render_model_get_top_level_path
     - ត្រឡប់ top level path ដែលភ្ជាប់ជាមួយ
       render model នេះ (ប្រសិនបើមាន)។
       ប្រើ signal ``render_model_top_level_path_changed``
       ដើម្បីឆ្លើយតបទៅនឹងការផ្លាស់ប្តូរនេះ។
   * - render_model_get_confidence
     - ត្រឡប់កម្រិតទំនុកចិត្តនៃការតាមដានសម្រាប់ទិន្នន័យតាមដាន
       នៃ render model នេះ។
   * - render_model_get_root_transform
     - ត្រឡប់ root transform សម្រាប់ render model នេះ
       នៅក្នុង reference space បច្ចុប្បន្នរបស់យើង។ វាអាចត្រូវបាន
       ប្រើដើម្បីដាក់ render model នៅក្នុងលំហ។
   * - render_model_get_animatable_node_count
     - ត្រឡប់ចំនួនណូដនៅក្នុងឈុត render model របស់យើង
       ដែលអាចធ្វើឱ្យមានចលនាបាន
   * - render_model_get_animatable_node_name
     - ត្រឡប់ឈ្មោះនៃណូដដែលយើងអាចធ្វើឱ្យមានចលនា។
       សូមចំណាំថាណូដនេះអាចស្ថិតនៅកម្រិតជម្រៅណាមួយ
       នៅក្នុងឈុត។
   * - render_model_is_animatable_node_visible
     - ត្រឡប់ true ប្រសិនបើណូដដែលអាចមានចលនានេះគួរតែ
       អាចមើលឃើញ
   * - render_model_get_animatable_node_transform
     - ត្រឡប់ transform សម្រាប់ណូដដែលអាចមានចលនានេះ។
       នេះគឺជា local transform ដែលអាចអនុវត្តបាន
       ដោយផ្ទាល់។
