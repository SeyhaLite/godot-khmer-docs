.. _doc_tscn_file_format:

ទម្រង់ឯកសារ TSCN
================

ទម្រង់ឯកសារ TSCN (text scene) តំណាងឱ្យមែកធាងឈុត (scene tree) តែមួយនៅក្នុង Godot។ មិនដូចឯកសារគោលពីរ SCN ទេ ឯកសារ TSCN មានគុណសម្បត្តិដែលភាគច្រើនអាចអានយល់ដោយមនុស្ស និងងាយស្រួលសម្រាប់ប្រព័ន្ធគ្រប់គ្រងកំណែ (version control systems) ក្នុងការគ្រប់គ្រង។

ទម្រង់ឯកសារ ESCN (exported scene) គឺដូចគ្នាបេះបិទទៅនឹងទម្រង់ឯកសារ TSCN ប៉ុន្តែត្រូវបានប្រើដើម្បីបង្ហាញប្រាប់ Godot ថាឯកសារនេះត្រូវបាននាំចេញពីកម្មវិធីផ្សេងទៀត ហើយមិនគួរត្រូវបានកែសម្រួលដោយអ្នកប្រើប្រាស់ពីខាងក្នុង Godot ឡើយ។
មិនដូចឯកសារ SCN និង TSCN ទេ នៅពេលនាំចូល (import) ឯកសារ ESCN ត្រូវបានចងក្រងទៅជាឯកសារគោលពីរ SCN ដែលរក្សាទុកនៅក្នុងថត ``.godot/imported/``។
វិធីនេះជួយកាត់បន្ថយទំហំទិន្នន័យ និងបង្កើនល្បឿននៃការផ្ទុក ដោយសារទម្រង់គោលពីរផ្ទុកបានលឿនជាងទម្រង់ផ្អែកលើអត្ថបទ។

ដើម្បីធ្វើឱ្យឯកសារកាន់តែតូច លក្ខណសម្បត្តិដែលមានតម្លៃស្មើនឹងតម្លៃលំនាំដើមមិនត្រូវបានរក្សាទុកនៅក្នុងឯកសារឈុត/ធនធានទេ។ អ្នកអាចសរសេរពួកវាដោយដៃបាន ប៉ុន្តែពួកវានឹងត្រូវបានបោះបង់ចោលនៅពេលរក្សាទុកឯកសារ។

សម្រាប់អ្នកដែលកំពុងស្វែងរកការពិពណ៌នាពេញលេញ ការញែក (parsing) ត្រូវបានគ្រប់គ្រងនៅក្នុងឯកសារ
`resource_format_text.cpp <https://github.com/godotengine/godot/blob/master/scene/resources/resource_format_text.cpp>`_
នៅក្នុងថ្នាក់ ``ResourceFormatLoaderText``។

.. note::

    ទម្រង់ឯកសារឈុត និងធនធានបានផ្លាស់ប្តូរយ៉ាងខ្លាំងនៅក្នុង Godot 4 ដោយមានការដាក់បញ្ចូល UIDs ផ្អែកលើខ្សែអក្សរ (string-based) ដើម្បីជំនួស IDs ជាចំនួនគត់កើនឡើង។

    ទិន្នន័យ Mesh, skeleton និង animation ក៏ត្រូវបានរក្សាទុកខុសគ្នាផងដែរ បើធៀបនឹង Godot 3។
    អ្នកអាចអានអំពីការផ្លាស់ប្តូរមួយចំនួននៅក្នុងអត្ថបទនេះ៖
    `Animation data rework for 4.0 <https://godotengine.org/article/animation-data-redesign-40/>`__

    ឈុត និងធនធានដែលរក្សាទុកជាមួយ Godot 4.x មាន ``format=3`` នៅក្នុងបឋមកថា (header) របស់ពួកវា ខណៈដែល Godot 3.x ប្រើ ``format=2`` ជំនួសវិញ។

រចនាសម្ព័ន្ធឯកសារ
-----------------

មានផ្នែកសំខាន់ៗចំនួនប្រាំនៅក្នុងឯកសារ TSCN៖

0. ការពិពណ៌នាឯកសារ (File descriptor)
1. ធនធានខាងក្រៅ (External resources)
2. ធនធានខាងក្នុង (Internal resources)
3. Nodes
4. ការតភ្ជាប់ (Connections)

ការពិពណ៌នាឯកសារមានទម្រង់ដូចជា ``[gd_scene format=3 uid="uid://cecaux1sm7mo0"]`` ហើយគួរតែជាធាតុដំបូងគេនៅក្នុងឯកសារ។ ចំណាំថាឈុតដែលបានរក្សាទុកមុន Godot 4.6 ក៏នឹងមានគុណលក្ខណៈ ``load_steps=<int>`` នៅក្នុងការពិពណ៌នាឯកសារផងដែរ។ គុណលក្ខណៈនេះឥឡូវលែងប្រើហើយ (deprecated) ហើយគួរតែមិនអើពើប្រសិនបើមាន។

``uid`` គឺជាឧបករណ៍សម្គាល់តែមួយគត់ផ្អែកលើខ្សែអក្សរដែលតំណាងឱ្យឈុត។ វាត្រូវបានប្រើដោយម៉ាស៊ីនហ្គេមដើម្បីតាមដានឯកសារដែលត្រូវបានផ្លាស់ប្តូរទីតាំង ទោះបីជានៅពេលកម្មវិធីកែសម្រួលត្រូវបានបិទក៏ដោយ។ ស្គ្រីបក៏អាចផ្ទុកធនធានផ្អែកលើ UID ដោយប្រើបុព្វបទផ្លូវ ``uid://`` ដើម្បីជៀសវាងការពឹងផ្អែកលើផ្លូវប្រព័ន្ធឯកសារ។ វិធីនេះធ្វើឱ្យវាអាចផ្លាស់ទីឯកសារនៅក្នុងគម្រោងបាន ប៉ុន្តែនៅតែអាចផ្ទុកវានៅក្នុងស្គ្រីបដោយមិនចាំបាច់កែប្រែស្គ្រីបឡើយ។ Godot មិនប្រើឯកសារខាងក្រៅដើម្បីតាមដាន IDs ទេ ដែលមានន័យថាមិនចាំបាច់មានទីតាំងរក្សាទុកទិន្នន័យមេតាកណ្តាលនៅក្នុងគម្រោងឡើយ។ សូមមើល `pull request នេះ <https://github.com/godotengine/godot/pull/50786>`__
សម្រាប់ព័ត៌មានលម្អិត។

ផ្នែកទាំងនេះគួរតែបង្ហាញតាមលំដាប់លំដោយ ប៉ុន្តែវាអាចពិបាកក្នុងការបែងចែកពួកវា។
ភាពខុសគ្នាតែមួយគត់រវាងពួកវាគឺធាតុដំបូងនៅក្នុងចំណងជើងសម្រាប់ធាតុទាំងអស់នៅក្នុងផ្នែកនោះ។ ឧទាហរណ៍ ចំណងជើងនៃធនធានខាងក្រៅទាំងអស់គួរតែចាប់ផ្តើមដោយ ``[ext_resource ...]``។

ឯកសារ TSCN អាចមានមតិយោបល់មួយបន្ទាត់ (single-line comments) ដែលចាប់ផ្តើមដោយសញ្ញាក្បៀសចំណុច (``;``)។
ទោះយ៉ាងណាក៏ដោយ មតិយោបល់នឹងត្រូវបានបោះបង់ចោលនៅពេលរក្សាទុកឯកសារដោយប្រើកម្មវិធីកែសម្រួល Godot។
ចន្លោះទទេ (whitespace) នៅក្នុងឯកសារ TSCN មិនមានសារៈសំខាន់ទេ (លើកលែងតែនៅក្នុងខ្សែអក្សរ) ប៉ុន្តែចន្លោះទទេដែលលើសនឹងត្រូវបានបោះបង់ចោលនៅពេលរក្សាទុកឯកសារ។

ធាតុនៅក្នុងឯកសារ
~~~~~~~~~~~~~~~~~~

ចំណងជើងមានទម្រង់ដូចជា
``[<resource_type> key1=value1 key2=value2 key3=value3 ...]``
ដែល resource_type គឺជាផ្នែកមួយនៃ៖

- ``ext_resource``
- ``sub_resource``
- ``node``
- ``connection``

នៅខាងក្រោមចំណងជើងនីមួយៗមានគូ ``key = value`` ចំនួនសូន្យ ឬច្រើន។
តម្លៃអាចជាប្រភេទទិន្នន័យស្មុគស្មាញដូចជា Arrays, Transforms, Colors និងផ្សេងៗទៀត។ ឧទាហរណ៍ Node3D មើលទៅដូចនេះ៖

::

    [node name="Cube" type="Node3D" unique_id=224283918]
    transform = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 2, 3)

មែកធាងឈុត (The scene tree)
---------------------------

មែកធាងឈុតត្រូវបានបង្កើតឡើងពី… nodes! ចំណងជើងនៃ node នីមួយៗមានឈ្មោះ មេ (parent) ID តែមួយគត់ (ប្រើដើម្បីតាមដាន nodes ទោះបីជាពួកវាត្រូវបានផ្លាស់ទី ឬប្តូរឈ្មោះក៏ដោយ) និងភាគច្រើនមានប្រភេទ (type)។ ឧទាហរណ៍៖ ``[node name="PlayerCamera" type="Camera" parent="Player/Head" unique_id=1697057368]``

ចំណាំថា ``unique_id`` មានតែនៅក្នុងឈុតដែលបានរក្សាទុកជាមួយ Godot 4.6 ឬថ្មីជាងនេះប៉ុណ្ណោះ។
ដូច្នេះ វាមិនត្រូវបានធានាថាមានវត្តមានជានិច្ចនោះទេ។

ពាក្យគន្លឹះត្រឹមត្រូវផ្សេងទៀតរួមមាន៖

 - ``instance``
 - ``instance_placeholder``
 - ``owner``
 - ``index`` (កំណត់លំដាប់នៃការបង្ហាញនៅក្នុងមែកធាង; ប្រសិនបើអវត្តមាន nodes ដែលបានទទួលមរតកនឹងមានអាទិភាពជាង nodes ធម្មតា)
 - ``groups``
 - ``node_paths`` (រាយឈ្មោះលក្ខណសម្បត្តិដែលបាននាំចេញជាប្រភេទ Node ប៉ុន្តែត្រូវបានយោងជា NodePath នៅក្នុងឯកសារ)

node ដំបូងនៅក្នុងឯកសារ ដែលជាឫសឈុត (scene root) ផងដែរនោះ **មិនត្រូវ** មានធាតុ ``parent="Path/To/Node"`` នៅក្នុងចំណងជើងរបស់វាឡើយ។ ឯកសារឈុតទាំងអស់គួរតែមានឫសឈុត *តែមួយ* គត់។ ប្រសិនបើមិនមានទេ Godot នឹងបរាជ័យក្នុងការនាំចូលឯកសារ។
ផ្លូវមេ (parent path) នៃ nodes ផ្សេងទៀតគួរតែជាផ្លូវពេញ (absolute) ប៉ុន្តែមិនគួរមានឈ្មោះរបស់ឫសឈុតឡើយ។ ប្រសិនបើ node ជាកូនផ្ទាល់របស់ឫសឈុត ផ្លូវគួរតែជា ``"."``។ ខាងក្រោមនេះជាឧទាហរណ៍មែកធាងឈុត (ប៉ុន្តែគ្មានខ្លឹមសារ node)៖

::

    [node name="Player" type="Node3D" unique_id=1155673912]                    ; The scene root
    [node name="Arm" type="Node3D" parent="." unique_id=1010797352]            ; Parented to the scene root
    [node name="Hand" type="Node3D" parent="Arm" unique_id=536436825]          ; Child of "Arm"
    [node name="Finger" type="Node3D" parent="Arm/Hand" unique_id=1732647084]  ; Child of "Hand"

.. tip::

    ដើម្បីធ្វើឱ្យរចនាសម្ព័ន្ធឯកសារកាន់តែងាយស្រួលយល់ អ្នកអាចរក្សាទុកឯកសារដែលមាន node ឬធនធានណាមួយ ហើយបន្ទាប់មកពិនិត្យមើលវាដោយខ្លួនឯងនៅក្នុងកម្មវិធីកែសម្រួលខាងក្រៅ។ អ្នកក៏អាចធ្វើការផ្លាស់ប្តូរបន្តិចម្តងៗនៅក្នុងកម្មវិធីកែសម្រួល Godot ហើយបើកកម្មវិធីកែសម្រួលអត្ថបទខាងក្រៅលើឯកសារ ``.tscn`` ឬ ``.tres`` ដោយបើកមុខងារ auto-reload ដើម្បីមើលអ្វីដែលផ្លាស់ប្តូរ។

ខាងក្រោមនេះជាឧទាហរណ៍នៃឈុតដែលមានបាល់ផ្អែកលើ RigidBody3D ជាមួយនឹង collision រូបភាព (mesh + light) និងកាមេរ៉ាដែលភ្ជាប់ជាកូនរបស់ RigidBody3D៖

::

    [gd_scene format=3 uid="uid://cecaux1sm7mo0"]

    [sub_resource type="SphereShape3D" id="SphereShape3D_tj6p1"]

    [sub_resource type="SphereMesh" id="SphereMesh_4w3ye"]

    [sub_resource type="StandardMaterial3D" id="StandardMaterial3D_k54se"]
    albedo_color = Color(1, 0.639216, 0.309804, 1)

    [node name="Ball" type="RigidBody3D" unique_id=1358867382]

    [node name="CollisionShape3D" type="CollisionShape3D" parent="." unique_id=1279975976]
    shape = SubResource("SphereShape3D_tj6p1")

    [node name="MeshInstance3D" type="MeshInstance3D" parent="." unique_id=558852834]
    mesh = SubResource("SphereMesh_4w3ye")
    surface_material_override/0 = SubResource("StandardMaterial3D_k54se")

    [node name="OmniLight3D" type="OmniLight3D" parent="." unique_id=1581292810 node_paths=PackedStringArray("follow_node")]
    light_color = Color(1, 0.698039, 0.321569, 1)
    omni_range = 10.0
    follow_node = NodePath("..")

    [node name="Camera3D" type="Camera3D" parent="." unique_id=795715540]
    transform = Transform3D(1, 0, 0, 0, 0.939693, 0.34202, 0, -0.34202, 0.939693, 0, 1, 3)

NodePath
~~~~~~~~

រចនាសម្ព័ន្ធមែកធាងមិនគ្រប់គ្រាន់ដើម្បីតំណាងឱ្យឈុតទាំងមូលទេ។ Godot ប្រើរចនាសម្ព័ន្ធ ``NodePath(Path/To/Node)`` ដើម្បីយោងទៅកាន់ node ផ្សេងទៀត ឬគុណលក្ខណៈរបស់ node នៅកន្លែងណាមួយក្នុងមែកធាងឈុត។ ផ្លូវគឺទាក់ទងទៅនឹង node បច្ចុប្បន្ន ដោយ ``NodePath(".")`` ចង្អុលទៅ node បច្ចុប្បន្ន និង ``NodePath("")`` មិនចង្អុលទៅ node ណាមួយឡើយ។

ឧទាហរណ៍ MeshInstance3D ប្រើ ``NodePath()`` ដើម្បីចង្អុលទៅ skeleton របស់វា។
ស្រដៀងគ្នានេះដែរ ផ្លូវចលនា (Animation tracks) ប្រើ ``NodePath()`` ដើម្បីចង្អុលទៅលក្ខណសម្បត្តិរបស់ node ដែលត្រូវធ្វើចលនា។

NodePath ក៏អាចចង្អុលទៅលក្ខណសម្បត្តិមួយដោយប្រើបច្ច័យ ``:property_name`` ហើយថែមទាំងអាចចង្អុលទៅសមាសភាគជាក់លាក់សម្រាប់ប្រភេទ vector, transform និង color ទៀតផង។ វាត្រូវបានប្រើដោយធនធាន Animation ដើម្បីចង្អុលទៅលក្ខណសម្បត្តិជាក់លាក់ដែលត្រូវធ្វើចលនា។ ឧទាហរណ៍ ``NodePath("MeshInstance3D:scale.x")`` ចង្អុលទៅសមាសភាគ ``x`` នៃលក្ខណសម្បត្តិ Vector3 ``scale`` នៅក្នុង MeshInstance3D។

ឧទាហរណ៍ លក្ខណសម្បត្តិ ``skeleton`` នៅក្នុង node MeshInstance3D ដែលមានឈ្មោះថា ``mesh`` ចង្អុលទៅមេរបស់វា គឺ ``Armature01``៖

::

    [node name="mesh" type="MeshInstance3D" parent="Armature01" unique_id=1638249225]
    skeleton = NodePath("..")

Skeleton3D
~~~~~~~~~~

node :ref:`class_Skeleton3D` ទទួលមរតកពី node Node3D ប៉ុន្តែក៏អាចមានបញ្ជីឆ្អឹង (bones) ដែលពិពណ៌នាជាគូ key-value ក្នុងទម្រង់
``bones/<id>/<attribute> = value``។ គុណលក្ខណៈរបស់ឆ្អឹងមានដូចជា៖

- ``position``: Vector3
- ``rotation``: Quaternion
- ``scale``: Vector3

គុណលក្ខណៈទាំងនេះសុទ្ធតែជាជម្រើស។ ឧទាហរណ៍ ឆ្អឹងមួយអាចកំណត់ត្រឹមតែ ``position`` ឬ ``rotation`` ដោយមិនកំណត់លក្ខណសម្បត្តិផ្សេងទៀតឡើយ។

ខាងក្រោមនេះជាឧទាហរណ៍នៃ skeleton node ដែលមានឆ្អឹងពីរ៖

::

    [node name="Skeleton3D" type="Skeleton3D" parent="PlayerModel/Robot_Skeleton" index="0" unique_id=542985694]
    bones/1/position = Vector3(0.114471, 2.19771, -0.197845)
    bones/1/rotation = Quaternion(0.191422, -0.0471201, -0.00831942, 0.980341)
    bones/2/position = Vector3(-2.59096e-05, 0.236002, 0.000347473)
    bones/2/rotation = Quaternion(-0.0580488, 0.0310587, -0.0085914, 0.997794)
    bones/2/scale = Vector3(0.9276, 0.9276, 0.9276)

BoneAttachment3D
~~~~~~~~~~~~~~~~

node :ref:`class_BoneAttachment3D` គឺជា node កណ្តាលមួយដើម្បីពិពណ៌នាអំពី node មួយចំនួនដែលភ្ជាប់ជាកូនទៅនឹងឆ្អឹងតែមួយនៅក្នុង Skeleton node។ BoneAttachment មានលក្ខណសម្បត្តិ ``bone_name = "name of bone"`` ក៏ដូចជាលក្ខណសម្បត្តិសម្រាប់លិបិក្រមឆ្អឹងដែលត្រូវគ្នា។

ឧទាហរណ៍នៃ node :ref:`class_Marker3D` ដែលភ្ជាប់ជាកូនទៅនឹងឆ្អឹងនៅក្នុង Skeleton៖

::

    [node name="GunBone" type="BoneAttachment3D" parent="PlayerModel/Robot_Skeleton/Skeleton3D" index="5" unique_id=63481392]
    transform = Transform3D(0.333531, 0.128981, -0.933896, 0.567174, 0.763886, 0.308015, 0.753209, -0.632331, 0.181604, -0.323915, 1.07098, 0.0497144)
    bone_name = "hand.R"
    bone_idx = 55

    [node name="ShootFrom" type="Marker3D" parent="PlayerModel/Robot_Skeleton/Skeleton3D/GunBone" unique_id=679926736]
    transform = Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0.4, 0)

AnimationPlayer
~~~~~~~~~~~~~~~

node :ref:`class_AnimationPlayer` ដំណើរការជាមួយបណ្ណាល័យចលនា (animation libraries) មួយ ឬច្រើនដែលរក្សាទុកក្នុងធនធាន :ref:`class_AnimationLibrary`។ បណ្ណាល័យចលនាគឺជាបណ្តុំនៃធនធាន :ref:`class_Animation` នីមួយៗ ដែលរចនាសម្ព័ន្ធរបស់វាត្រូវបានចងក្រងជាឯកសារ :ref:`នៅទីនេះ <doc_tscn_animation>`។

ការបំបែករវាងចលនាខ្លួនឯង និងបណ្ណាល័យចលនានេះត្រូវបានធ្វើឡើងនៅក្នុង Godot 4 ដើម្បីឱ្យចលនាអាចត្រូវបាននាំចូលដាច់ដោយឡែកពី 3D meshes ដែលជាលំហូរការងារទូទៅនៅក្នុងកម្មវិធីចលនា 3D។ សូមមើល `pull request ដើម <https://github.com/godotengine/godot/pull/59980>`__ សម្រាប់ព័ត៌មានលម្អិត។

ប្រសិនបើឈ្មោះបណ្ណាល័យទទេ នោះវាដើរតួជាប្រភពចលនាតែមួយគត់សម្រាប់ AnimationPlayer នេះ។ វាអនុញ្ញាតឱ្យប្រើ ``<animation_name>`` ដោយផ្ទាល់ដើម្បីចាក់ចលនាពីស្គ្រីប។ ប្រសិនបើអ្នកដាក់ឈ្មោះបណ្ណាល័យ នោះអ្នកត្រូវតែចាក់វាជា ``<library_name>/<animation_name>``។ វិធីនេះធានានូវភាពឆបគ្នាថយក្រោយ (backwards compatibility) និងរក្សាលំហូរការងារដែលមានស្រាប់ ប្រសិនបើអ្នកមិនចង់ប្រើបណ្ណាល័យចលនាច្រើន។

ធនធាន (Resources)
-----------------

ធនធានគឺជាសមាសភាគដែលបង្កើតជា nodes។ ឧទាហរណ៍ node MeshInstance3D នឹងមានធនធាន ArrayMesh ភ្ជាប់មកជាមួយ។ ធនធាន ArrayMesh អាចស្ថិតនៅខាងក្នុង ឬខាងក្រៅឯកសារ TSCN។

ការយោងទៅកាន់ធនធានត្រូវបានគ្រប់គ្រងដោយ IDs តែមួយគត់ផ្អែកលើខ្សែអក្សរនៅក្នុងចំណងជើងរបស់ធនធាន។ វាខុសពីលក្ខណសម្បត្តិ ``uid`` ដែលធនធានខាងក្រៅនីមួយៗក៏មានដែរ (ប៉ុន្តែ subresources មិនមានទេ)។

ធនធានខាងក្រៅ និងធនធានខាងក្នុងត្រូវបានយោងដោយប្រើ ``ExtResource("id")`` និង ``SubResource("id")`` រៀងៗខ្លួន។ ដោយសារមានវិធីសាស្ត្រផ្សេងគ្នាក្នុងការយោងទៅធនធានខាងក្នុង និងខាងក្រៅ អ្នកអាចមាន ID ដូចគ្នាសម្រាប់ទាំងធនធានខាងក្នុង និងខាងក្រៅ។

ឧទាហរណ៍ ដើម្បីយោងទៅកាន់ធនធាន
``[ext_resource type="Material" uid="uid://c4cp0al3ljsjv" path="res://material.tres" id="1_7bt6s"]``
អ្នកនឹងប្រើ ``ExtResource("1_7bt6s")``។

ធនធានខាងក្រៅ
~~~~~~~~~~~~

ធនធានខាងក្រៅគឺជាតំណភ្ជាប់ទៅកាន់ធនធានដែលមិនមាននៅក្នុងឯកសារ TSCN ខ្លួនឯងផ្ទាល់។ ធនធានខាងក្រៅមានផ្លូវ (path) ប្រភេទ (type) UID (ប្រើដើម្បីផ្គូផ្គងទីតាំងប្រព័ន្ធឯកសាររបស់វាទៅនឹងឧបករណ៍សម្គាល់តែមួយគត់) និង ID (ប្រើដើម្បីយោងទៅធនធាននៅក្នុងឯកសារឈុត)។

Godot តែងតែបង្កើតផ្លូវពេញដែលទាក់ទងនឹងថតធនធាន ហើយដូច្នេះត្រូវបាននាំមុខដោយ ``res://`` ប៉ុន្តែផ្លូវដែលទាក់ទងនឹងទីតាំងរបស់ឯកសារ TSCN ក៏ត្រឹមត្រូវដែរ។

ឧទាហរណ៍នៃធនធានខាងក្រៅមួយចំនួនគឺ៖

::

    [ext_resource type="Texture2D" uid="uid://ccbm14ebjmpy1" path="res://gradient.tres" id="2_eorut"]
    [ext_resource type="Material" uid="uid://c4cp0al3ljsjv" path="material.tres" id="1_7bt6s"]

ដូចឯកសារ TSCN ដែរ ឯកសារ TRES អាចមានមតិយោបល់មួយបន្ទាត់ដែលចាប់ផ្តើមដោយសញ្ញាក្បៀសចំណុច (``;``)។ ទោះយ៉ាងណាក៏ដោយ មតិយោបល់នឹងត្រូវបានបោះបង់ចោលនៅពេលរក្សាទុកធនធានដោយប្រើកម្មវិធីកែសម្រួល Godot។
ចន្លោះទទេនៅក្នុងឯកសារ TRES មិនមានសារៈសំខាន់ទេ (លើកលែងតែនៅក្នុងខ្សែអក្សរ) ប៉ុន្តែចន្លោះទទេដែលលើសនឹងត្រូវបានបោះបង់ចោលនៅពេលរក្សាទុកឯកសារ។

ធនធានខាងក្នុង
~~~~~~~~~~~~~

ឯកសារ TSCN អាចមាន meshes សម្ភារៈ (materials) និងទិន្នន័យផ្សេងទៀត។ ទាំងនេះត្រូវបានផ្ទុកនៅក្នុងផ្នែក *ធនធានខាងក្នុង* នៃឯកសារ។ ចំណងជើងសម្រាប់ធនធានខាងក្នុងមើលទៅស្រដៀងនឹងធនធានខាងក្រៅ លើកលែងតែវាមិនមានផ្លូវ (path)។ ធនធានខាងក្នុងក៏មានគូ ``key=value`` នៅក្រោមចំណងជើងនីមួយៗផងដែរ។ ឧទាហរណ៍ រូបរាង collision ជា capsule មើលទៅដូចនេះ៖

::

    [sub_resource type="CapsuleShape3D" id="CapsuleShape3D_fdxgg"]
    radius = 1.0
    height = 3.0

ធនធានខាងក្នុងមួយចំនួនមានតំណភ្ជាប់ទៅកាន់ធនធានខាងក្នុងផ្សេងទៀត (ដូចជា mesh ដែលមាន material)។ ក្នុងករណីនេះ ធនធានដែលត្រូវបានយោងត្រូវតែបង្ហាញខ្លួន *មុន* ការយោងទៅវា។ នេះមានន័យថាលំដាប់លំដោយមានសារៈសំខាន់នៅក្នុងផ្នែកធនធានខាងក្នុងនៃឯកសារ។

ArrayMesh
~~~~~~~~~

ArrayMesh មានផ្ទៃ (surfaces) ជាច្រើនដែលផ្ទុកនៅក្នុងអារេ ``_surfaces`` (សម្គាល់សញ្ញា underscore នៅខាងមុខ)។ ទិន្នន័យរបស់ផ្ទៃនីមួយៗត្រូវបានរក្សាទុកនៅក្នុង dictionary ដែលមាន keys ដូចខាងក្រោម៖

- ``aabb``: ប្រអប់ព្រំដែនតម្រឹមតាមអ័ក្សដែលបានគណនាសម្រាប់ភាពមើលឃើញ (axis-aligned bounding box)។
- ``attribute_data``: ទិន្នន័យគុណលក្ខណៈ vertex ដូចជា normals, tangents, ពណ៌ vertex, UV1, UV2 និងទិន្នន័យ vertex ផ្ទាល់ខ្លួន។
- ``bone_aabbs``: ប្រអប់ព្រំដែនតម្រឹមតាមអ័ក្សនៃឆ្អឹងនីមួយៗសម្រាប់ភាពមើលឃើញ។
- ``format``: ទម្រង់ buffer របស់ផ្ទៃ។
- ``index_count``: ចំនួន indices នៅក្នុងផ្ទៃ។ វាត្រូវតែត្រូវគ្នានឹងទំហំរបស់ ``index_data``។
- ``index_data``: ទិន្នន័យ index ដែលកំណត់ថា vertices ណាខ្លះពី ``vertex_data`` ត្រូវបានគូរ។
- ``lods``: បំរែបំរួលកម្រិតនៃព័ត៌មានលម្អិត (Level of detail) ដែលរក្សាទុកជាអារេ។ កម្រិត LOD នីមួយៗតំណាងឱ្យតម្លៃពីរនៅក្នុងអារេ។ តម្លៃដំបូងគឺភាគរយនៃទំហំអេក្រង់ដែលកម្រិត LOD សមស្របបំផុត (ប្រវែងគែម); តម្លៃទីពីរគឺបញ្ជីនៃ indices ដែលគួរតែត្រូវបានគូរសម្រាប់កម្រិត LOD ដែលបានផ្តល់ឱ្យ។
- ``material``: សម្ភារៈ (material) ដែលប្រើនៅពេលគូរផ្ទៃ។
- ``name``: ឈ្មោះរបស់ផ្ទៃ។ វាអាចត្រូវបានប្រើនៅក្នុងស្គ្រីប និងត្រូវបាននាំចូលពីកម្មវិធី 3D DCCs។
- ``primitive``: ប្រភេទ primitive របស់ផ្ទៃ ដែលត្រូវគ្នានឹង enum ``Mesh.PrimitiveType`` របស់ Godot។ ``0`` = points, ``1`` = lines, ``2`` = line strip, ``3`` = triangles (ទូទៅបំផុត), ``4`` = triangle strip។
- ``skin_data``: ទិន្នន័យទម្ងន់ឆ្អឹង (Bone weight data)។
- ``vertex_count``: ចំនួន vertices នៅក្នុងផ្ទៃ។ វាត្រូវតែត្រូវគ្នានឹងទំហំរបស់ ``vertex_data``។
- ``vertex_data``: ទិន្នន័យទីតាំង vertex។

ខាងក្រោមនេះជាឧទាហរណ៍នៃ ArrayMesh ដែលរក្សាទុកទៅក្នុងឯកសារ ``.tres`` ផ្ទាល់ខ្លួនរបស់វា។ ផ្នែកខ្លះត្រូវបានកាត់បន្ថយដោយ ``...`` ដើម្បីភាពខ្លី៖

::

    [gd_resource type="ArrayMesh" format=3 uid="uid://dww8o7hsqrhx5"]

    [ext_resource type="Material" path="res://player/model/playerobot.tres" id="1_r3bjq"]

    [resource]
    resource_name = "player_Sphere_016"
    _surfaces = [{
    "aabb": AABB(-0.207928, 1.21409, -0.14545, 0.415856, 0.226569, 0.223374),
    "attribute_data": PackedByteArray(63, 121, ..., 117, 63),
    "bone_aabbs": [AABB(0, 0, 0, -1, -1, -1), ..., AABB(-0.207928, 1.21409, -0.14545, 0.134291, 0.226569, 0.223374)],
    "format": 7191,
    "index_count": 1224,
    "index_data": PackedByteArray(30, 0, ..., 150, 4),
    "lods": [0.0382013, PackedByteArray(33, 1, ..., 150, 4)],
    "material": ExtResource("1_r3bjq"),
    "name": "playerobot",
    "primitive": 3,
    "skin_data": PackedByteArray(15, 0, ..., 0, 0),
    "vertex_count": 1250,
    "vertex_data": PackedByteArray(196, 169, ..., 11, 38)
    }]
    blend_shape_mode = 0

.. _doc_tscn_animation:

Animation
~~~~~~~~~

ចលនានីមួយៗមានលក្ខណសម្បត្តិដូចខាងក្រោម៖

- ``length``: រយៈពេលនៃចលនាគិតជាវិនាទី។ ចំណាំថា keyframes អាចត្រូវបានដាក់នៅខាងក្រៅចន្លោះ ``[0; length]`` ប៉ុន្តែពួកវាអាចគ្មានប្រសិទ្ធភាពអាស្រ័យលើរបៀប interpolation ដែលបានជ្រើសរើស។
- ``loop_mode``: ``0`` = គ្មានការវិលជុំ (no looping), ``1`` = វិលជុំបន្ត (wrap-around looping), ``2`` = វិលជុំកំណត់ព្រំដែន (clamped looping)។
- ``step``: ទំហំជំហានដែលត្រូវប្រើនៅពេលកែសម្រួលចលនានេះនៅក្នុងកម្មវិធីកែសម្រួល។ វាត្រូវបានប្រើតែនៅក្នុងកម្មវិធីកែសម្រួលប៉ុណ្ណោះ; វាមិនប៉ះពាល់ដល់ការចាក់ចលនាតាមវិធីណាមួយឡើយ។

ផ្លូវ (track) នីមួយៗត្រូវបានពិពណ៌នាដោយបញ្ជីនៃគូ key-value ក្នុងទម្រង់
``tracks/<id>/<attribute>``។ ផ្លូវនីមួយៗរួមមាន៖

- ``type``: ប្រភេទនៃផ្លូវ។ វាកំណត់ថាតើលក្ខណសម្បត្តិប្រភេទណាខ្លះអាចត្រូវបានធ្វើចលនាដោយផ្លូវនេះ និងរបៀបដែលវានឹងត្រូវបានបង្ហាញដល់អ្នកប្រើប្រាស់នៅក្នុងកម្មវិធីកែសម្រួល។
  ប្រភេទត្រឹមត្រូវគឺ ``value`` (ផ្លូវលក្ខណសម្បត្តិទូទៅ), ``position_3d``,
  ``rotation_3d``, ``scale_3d``, ``blend_shape`` (ផ្លូវចលនា 3D ដែលបានបង្កើនប្រសិទ្ធភាព),
  ``method`` (ផ្លូវហៅវិធីសាស្ត្រ), ``bezier`` (ផ្លូវខ្សែកោង Bezier),
  ``audio`` (ផ្លូវចាក់សំឡេង), ``animation`` (ផ្លូវដែលចាក់ចលនាផ្សេងទៀត)។
- ``imported``: ``true`` ប្រសិនបើផ្លូវត្រូវបានបង្កើតពីឈុត 3D ដែលបាននាំចូល, ``false`` ប្រសិនបើវាត្រូវបានបង្កើតដោយដៃដោយអ្នកប្រើប្រាស់នៅក្នុងកម្មវិធីកែសម្រួល Godot ឬដោយប្រើស្គ្រីប។
- ``enabled``: ``true`` ប្រសិនបើផ្លូវមានប្រសិទ្ធភាព, ``false`` ប្រសិនបើវាត្រូវបានបិទនៅក្នុងកម្មវិធីកែសម្រួល។
- ``path``: ផ្លូវទៅកាន់លក្ខណសម្បត្តិរបស់ node ដែលនឹងរងផលប៉ះពាល់ដោយផ្លូវនេះ។ លក្ខណសម្បត្តិត្រូវបានសរសេរនៅពីក្រោយផ្លូវ node ដោយមានសញ្ញាបំបែក ``:``។
- ``interp``: របៀប interpolation ដែលត្រូវប្រើ។ ``0`` = nearest, ``1`` = linear, ``2`` = cubic, ``3`` = linear angle, ``4`` = cubic angle។
- ``loop_wrap``: ``true`` ប្រសិនបើផ្លូវត្រូវបានរចនាឡើងដើម្បីវិលជុំនៅពេលចលនាកំពុងវិលជុំ, ``false`` ប្រសិនបើផ្លូវកំណត់ព្រំដែនទៅ keyframes ដំបូង/ចុងក្រោយ។
- ``keys``: តម្លៃនៃផ្លូវចលនា។ រចនាសម្ព័ន្ធរបស់គុណលក្ខណៈនេះអាស្រ័យលើ ``type``។

ខាងក្រោមនេះជាឈុតដែលមាន AnimationPlayer ដែលបង្រួមទំហំគូបតាមពេលវេលាដោយប្រើផ្លូវលក្ខណសម្បត្តិទូទៅ។ លំហូរការងារ AnimationLibrary មិនត្រូវបានប្រើទេ ដូច្នេះបណ្ណាល័យចលនាមានឈ្មោះទទេ (ប៉ុន្តែចលនានៅតែត្រូវបានផ្តល់ឈ្មោះថា ``scale_down``)។ ចំណាំថាផ្លូវ ``RESET`` មិនត្រូវបានបង្កើតនៅក្នុង AnimationPlayer នេះទេដើម្បីភាពខ្លី៖

::

    [gd_scene format=3 uid="uid://cdyt3nktp6y6"]

    [sub_resource type="Animation" id="Animation_r2qdp"]
    resource_name = "scale_down"
    length = 1.5
    loop_mode = 2
    step = 0.05
    tracks/0/type = "value"
    tracks/0/imported = false
    tracks/0/enabled = true
    tracks/0/path = NodePath("Box:scale")
    tracks/0/interp = 1
    tracks/0/loop_wrap = true
    tracks/0/keys = {
    "times": PackedFloat32Array(0, 1),
    "transitions": PackedFloat32Array(1, 1),
    "update": 0,
    "values": [Vector3(1, 1, 1), Vector3(0, 0, 0)]
    }

    [sub_resource type="AnimationLibrary" id="AnimationLibrary_4qx36"]
    _data = {
    "scale_down": SubResource("Animation_r2qdp")
    }

    [sub_resource type="BoxMesh" id="BoxMesh_u688r"]

    [node name="Node3D" type="Node3D" unique_id=2076735200]

    [node name="AnimationPlayer" type="AnimationPlayer" parent="." unique_id=2139773137]
    autoplay = "scale_down"
    libraries = {
    "": SubResource("AnimationLibrary_4qx36")
    }

    [node name="Box" type="MeshInstance3D" parent="." unique_id=711004519]
    mesh = SubResource("BoxMesh_u688r")

សម្រាប់ផ្លូវលក្ខណសម្បត្តិទូទៅ ``value``, ``keys`` គឺជា dictionary ដែលមានអារេចំនួន 3 ដែលមានទីតាំងនៅក្នុង ``times`` (PackedFloat32Array), តម្លៃ easing នៅក្នុង ``transitions`` (PackedFloat32Array) និងតម្លៃនៅក្នុង ``values`` (Array)។ មានលក្ខណសម្បត្តិ ``update`` បន្ថែម ដែលជាចំនួនគត់ដែលមានតម្លៃ ``0`` = continuous, ``1`` = discrete, ``2`` = capture។

ខាងក្រោមនេះជាធនធាន Animation ទីពីរដែលប្រើប្រាស់ផ្លូវ 3D Position និង 3D Rotation។ ផ្លូវទាំងនេះ (បន្ថែមពីលើផ្លូវ 3D Scale) ជំនួសផ្លូវ Transform ពី Godot 3។ ពួកវាត្រូវបានបង្កើនប្រសិទ្ធភាពសម្រាប់ការចាក់លឿន និងអាចត្រូវបានបង្ហាប់ជាជម្រើស។

គុណវិបត្តិនៃប្រភេទផ្លូវដែលបានបង្កើនប្រសិទ្ធភាពទាំងនេះគឺពួកវាមិនអាចប្រើតម្លៃ easing ផ្ទាល់ខ្លួនបានទេ។ ជំនួសវិញ keyframes ទាំងអស់ប្រើ linear interpolation។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកនៅតែអាចជ្រើសរើសប្រើ nearest ឬ cubic interpolation សម្រាប់ keyframes ទាំងអស់នៅក្នុងផ្លូវដែលបានផ្តល់ឱ្យ ដោយផ្លាស់ប្តូររបៀប interpolation របស់ផ្លូវ។

::

    [sub_resource type="Animation" id="Animation_r2qdp"]
    resource_name = "move_and_rotate"
    length = 1.5
    loop_mode = 2
    step = 0.05
    tracks/0/type = "position_3d"
    tracks/0/imported = false
    tracks/0/enabled = true
    tracks/0/path = NodePath("Box")
    tracks/0/interp = 1
    tracks/0/loop_wrap = true
    tracks/0/keys = PackedFloat32Array(0, 1, 0, 0, 0, 1.5, 1, 1.5, 1, 0)
    tracks/1/type = "rotation_3d"
    tracks/1/imported = false
    tracks/1/enabled = true
    tracks/1/path = NodePath("Box")
    tracks/1/interp = 1
    tracks/1/loop_wrap = true
    tracks/1/keys = PackedFloat32Array(0, 1, 0.211, -0.047, 0.211, 0.953, 1.5, 1, 0.005, 0.976, -0.216, 0.022)

សម្រាប់ផ្លូវ 3D position, rotation និង scale, ``keys`` គឺជា PackedFloat32Array ដែលមានតម្លៃទាំងអស់រក្សាទុកជាលំដាប់។

នៅក្នុងមគ្គុទ្ទេសក៍រូបភាពខាងក្រោម ``T`` គឺជាពេលវេលារបស់ keyframe គិតជាវិនាទីចាប់ពីការចាប់ផ្តើមនៃចលនា, ``E`` គឺជា transition របស់ keyframe (បច្ចុប្បន្នតែងតែជា ``1``)។ សម្រាប់ផ្លូវ 3D position និង scale, ``X``, ``Y``, ``Z`` គឺជាកូអរដោនេរបស់ Vector3។ សម្រាប់ផ្លូវ 3D rotation, ``X``, ``Y``, ``Z`` និង ``W`` គឺជាកូអរដោនេរបស់ Quaternion។

::

    # For 3D position and scale, which use Vector3:
    tracks/<id>/keys = PackedFloat32Array(T, E,   X, Y, Z,      T, E,   X, Y, Z, ...)

    # For 3D rotation, which use Quaternion:
    tracks/<id>/keys = PackedFloat32Array(T, E,   X, Y, Z, W,      T, E,   X, Y, Z, W, ...)
