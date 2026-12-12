.. _doc_animation_tree:

ការប្រើប្រាស់ AnimationTree (Using AnimationTree)
=================================================

សេចក្តីផ្តើម
------------

ជាមួយនឹង :ref:`AnimationPlayer <class_AnimationPlayer>` Godot មានប្រព័ន្ធចលនាដែលអាចបត់បែនបានបំផុតមួយដែលអ្នកអាចរកបាននៅក្នុងម៉ាស៊ីនហ្គេមណាមួយ។
វាមានលក្ខណៈពិសេសស្ទើរតែគ្មានគូប្រៀបក្នុងសមត្ថភាពធ្វើចលនាលក្ខណៈសម្បត្តិស្ទើរតែទាំងអស់នៅក្នុង Node ឬធនធានណាមួយ និងត្រេកពិសេសរបស់វាសម្រាប់ transform, bezier, ការហៅអនុគមន៍, សំឡេង និងត្រេកចលនារង (sub-animation tracks)។

ទោះជាយ៉ាងណាក៏ដោយ ការគាំទ្រសម្រាប់ការលាយបញ្ចូលគ្នា (blending) ចលនាទាំងនោះតាមរយៈ ``AnimationPlayer`` មានកម្រិត ព្រោះអ្នកអាចកំណត់បានតែរយៈពេលផ្លាស់ប្តូរ cross-fade ថេរមួយប៉ុណ្ណោះ។

:ref:`AnimationTree <class_AnimationTree>` គឺជា Node ដែលត្រូវបានរចនាឡើងដើម្បីដោះស្រាយការផ្លាស់ប្តូរកម្រិតខ្ពស់។

AnimationTree និង AnimationPlayer
---------------------------------

មុនពេលចាប់ផ្តើម សូមដឹងថា Node ``AnimationTree`` មិនផ្ទុកចលនាផ្ទាល់ខ្លួនរបស់វាទេ។
ផ្ទុយទៅវិញ វាប្រើចលនាដែលមាននៅក្នុង Node ``AnimationPlayer``។ អ្នកបង្កើត កែសម្រួល ឬនាំចូលចលនារបស់អ្នកនៅក្នុង ``AnimationPlayer`` ហើយបន្ទាប់មកប្រើ ``AnimationTree`` ដើម្បីគ្រប់គ្រងការចាក់ឡើងវិញ។

``AnimationPlayer`` និង ``AnimationTree`` អាចប្រើបានទាំងនៅក្នុងឈុត 2D និង 3D។ នៅពេលនាំចូលឈុត 3D និងចលនារបស់វា អ្នកអាចប្រើ
`បច្ច័យឈ្មោះ (name suffixes) <https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html#animation-loop-loop-cycle>`_
ដើម្បីសម្រួលដំណើរការ និងនាំចូលជាមួយនឹងលក្ខណៈសម្បត្តិត្រឹមត្រូវ។ នៅទីបញ្ចប់ ឈុត Godot ដែលបាននាំចូលនឹងមានចលនានៅក្នុង Node ``AnimationPlayer``។
ដោយសារអ្នកកម្រប្រើឈុតដែលបាននាំចូលដោយផ្ទាល់នៅក្នុង Godot (ពួកវាត្រូវបានបង្កើតជា instance ឬបន្តពូជពីវា) អ្នកអាចដាក់ Node ``AnimationTree`` នៅក្នុងឈុតថ្មីរបស់អ្នកដែលមានឈុតដែលបាននាំចូលនោះ។ បន្ទាប់មក ចង្អុល Node ``AnimationTree`` ទៅកាន់ ``AnimationPlayer`` ដែលត្រូវបានបង្កើតនៅក្នុងឈុតដែលបាននាំចូល។

នេះជារបៀបដែលវាត្រូវបានធ្វើនៅក្នុង `ការបង្ហាញ Third Person Shooter <https://godotengine.org/asset-library/asset/2710>`_ សម្រាប់ជាឯកសារយោង៖

.. image:: img/animtree_treeandplayersetup.png

ឈុតថ្មីមួយត្រូវបានបង្កើតសម្រាប់តួអង្គអ្នកលេងដោយមាន ``CharacterBody3D`` ជា root។ នៅខាងក្នុងឈុតនេះ ឯកសារ ``.dae`` (Collada) ដើមត្រូវបានបង្កើតជា instance ហើយ Node ``AnimationTree`` មួយត្រូវបានបង្កើត។

ការបង្កើត tree (Creating a tree)
--------------------------------

ដើម្បីប្រើ ``AnimationTree`` អ្នកត្រូវកំណត់ root Node មួយ។ Animation root node គឺជា class ដែលផ្ទុក និងវាយតម្លៃ sub-node ហើយបញ្ចេញចលនាមួយ។
មាន sub-node ចំនួន 3 ប្រភេទ៖

1. Animation nodes ដែលយោងទៅចលនាមួយពី ``AnimationPlayer`` ដែលបានភ្ជាប់។
2. Animation Root nodes ដែលត្រូវបានប្រើដើម្បីលាយបញ្ចូលគ្នានូវ sub-node ហើយអាចដាក់ជាន់គ្នា (nested) បាន។
3. Animation Blend nodes ដែលត្រូវបានប្រើនៅក្នុង ``AnimationNodeBlendTree`` ដែលជាក្រាហ្វ 2D នៃ Node។ Blend node ទទួលរន្ធបញ្ចូល (input ports) ច្រើន ហើយផ្តល់រន្ធបញ្ចេញ (output port) មួយ។

មានប្រភេទ root node មួយចំនួនដែលអាចប្រើបាន៖

.. image:: img/animtree_rootnodes.png

* ``AnimationNodeAnimation``៖ ជ្រើសរើសចលនាមួយពីបញ្ជី ហើយចាក់វា។ នេះគឺជា root node ដែលសាមញ្ញបំផុត ហើយជាទូទៅមិនត្រូវបានប្រើជា root ទេ។
* ``AnimationNodeBlendTree``៖ ផ្ទុក Node ច្រើនជាកូននៅក្នុងក្រាហ្វ។ មាន blend node ជាច្រើនអាចប្រើបាន ដូចជា mix, blend2, blend3, one shot ។ល។
* ``AnimationNodeBlendSpace1D``៖ អនុញ្ញាតឱ្យលាយបញ្ចូលគ្នាតាមបន្ទាត់ (linear blending) រវាង animation node ពីរ។ គ្រប់គ្រងទីតាំង blend នៅក្នុង blend space 1D ដើម្បីលាយរវាងចលនា។
* ``AnimationNodeBlendSpace2D``៖ អនុញ្ញាតឱ្យលាយបញ្ចូលគ្នាតាមបន្ទាត់រវាង animation node បី។ គ្រប់គ្រងទីតាំង blend នៅក្នុង blend space 2D ដើម្បីលាយរវាងចលនា។
* ``AnimationNodeStateMachine``៖ ផ្ទុក Node ច្រើនជាកូននៅក្នុងក្រាហ្វ។ Node នីមួយៗត្រូវបានប្រើជា state ដោយមានអនុគមន៍ច្រើនសម្រាប់ផ្លាស់ប្តូររវាង state។

Blend tree
----------

នៅពេលអ្នកបង្កើត ``AnimationNodeBlendTree`` អ្នកនឹងទទួលបានក្រាហ្វ 2D ទទេមួយនៅក្នុងបន្ទះខាងក្រោម នៅក្រោមផ្ទាំង AnimationTree។ វាមានតែ Node ``Output`` មួយប៉ុណ្ណោះតាមលំនាំដើម។

.. image:: img/animtree_emptyblendtree.webp

ដើម្បីឱ្យចលនាចាក់បាន Node មួយត្រូវតែភ្ជាប់ទៅនឹង output។ អ្នកអាចបន្ថែម Node ពីម៉ឺនុយ **Add Node..** ឬដោយចុចកណ្តុរស្តាំលើកន្លែងទទេ៖

.. image:: img/animtree_blendnodes.webp

ការតភ្ជាប់ដែលសាមញ្ញបំផុតត្រូវធ្វើគឺការភ្ជាប់ Node ``Animation`` ទៅនឹង output ដោយផ្ទាល់ ដែលវានឹងគ្រាន់តែចាក់ចលនានោះឡើងវិញប៉ុណ្ណោះ។

.. image:: img/animtree_animtooutput.png

ខាងក្រោមនេះគឺជាការពិពណ៌នាអំពី Node ផ្សេងទៀតដែលមាន៖

Blend2 / Blend3
~~~~~~~~~~~~~~~

Node ទាំងនេះនឹងលាយបញ្ចូលគ្នារវាងធាតុបញ្ចូលពីរ ឬបី តាមតម្លៃ blend ដែលកំណត់ដោយអ្នកប្រើប្រាស់៖

.. image:: img/animtree_blend2.gif

ការលាយបញ្ចូលគ្នាអាចប្រើ **filters** ដើម្បីគ្រប់គ្រងដោយឡែកថាតើត្រេកណាខ្លះត្រូវលាយ និងត្រេកណាខ្លះមិនត្រូវលាយ។ វាអាចមានប្រយោជន៍សម្រាប់ការដាក់ចលនាត្រួតលើគ្នា។

.. image:: img/animtree_filtering.png

សម្រាប់ការលាយបញ្ចូលគ្នាដែលស្មុគស្មាញជាងនេះ វាត្រូវបានណែនាំឱ្យប្រើ blend space ជំនួសវិញ។

OneShot
~~~~~~~

Node នេះនឹងប្រតិបត្តិចលនាមួយម្តង ហើយត្រឡប់មកវិញនៅពេលវាចប់។ អ្នកអាចកំណត់រយៈពេល blend តាមបំណងសម្រាប់ការ fade in និង fade out ក៏ដូចជា filter ផងដែរ។

.. image:: img/animtree_oneshot.gif

.. tabs::
 .. code-tab:: gdscript GDScript

    # Play child animation connected to "shot" port.
    animation_tree.set("parameters/OneShot/request", AnimationNodeOneShot.ONE_SHOT_REQUEST_FIRE)
    # Alternative syntax (same result).
    animation_tree["parameters/OneShot/request"] = AnimationNodeOneShot.ONE_SHOT_REQUEST_FIRE

    # Abort child animation connected to "shot" port.
    animation_tree.set("parameters/OneShot/request", AnimationNodeOneShot.ONE_SHOT_REQUEST_ABORT)
    # Alternative syntax (same result).
    animation_tree["parameters/OneShot/request"] = AnimationNodeOneShot.ONE_SHOT_REQUEST_ABORT

    # Get current state (read-only).
    animation_tree.get("parameters/OneShot/active"))
    # Alternative syntax (same result).
    animation_tree["parameters/OneShot/active"]

 .. code-tab:: csharp

    // Play child animation connected to "shot" port.
    animationTree.Set("parameters/OneShot/request", (int)AnimationNodeOneShot.OneShotRequest.Fire);

    // Abort child animation connected to "shot" port.
    animationTree.Set("parameters/OneShot/request", (int)AnimationNodeOneShot.OneShotRequest.Abort);

    // Get current state (read-only).
    animationTree.Get("parameters/OneShot/active");

TimeSeek
~~~~~~~~

Node នេះអនុញ្ញាតឱ្យអ្នករំកិលទៅពេលវេលាមួយក្នុងចលនាដែលភ្ជាប់ទៅរន្ធបញ្ចូល ``in`` របស់វា។ ប្រើ Node នេះដើម្បីចាក់ ``Animation`` ចាប់ពីទីតាំងចាក់ជាក់លាក់មួយ។
សូមចំណាំថាតម្លៃសំណើ seek ត្រូវបានវាស់ជាវិនាទី ដូច្នេះប្រសិនបើអ្នកចង់ចាក់ចលនាចាប់ពីដើម សូមកំណត់តម្លៃទៅ ``0.0`` ឬប្រសិនបើអ្នកចង់ចាក់ចលនាចាប់ពីវិនាទីទី 3 សូមកំណត់តម្លៃទៅ ``3.0``។

.. image:: img/animtree_timeseek.webp

.. tabs::
 .. code-tab:: gdscript GDScript

    # Play child animation from the start.
    animation_tree.set("parameters/TimeSeek/seek_request", 0.0)
    # Alternative syntax (same result).
    animation_tree["parameters/TimeSeek/seek_request"] = 0.0

    # Play child animation from 12 second timestamp.
    animation_tree.set("parameters/TimeSeek/seek_request", 12.0)
    # Alternative syntax (same result).
    animation_tree["parameters/TimeSeek/seek_request"] = 12.0

 .. code-tab:: csharp

    // Play child animation from the start.
    animationTree.Set("parameters/TimeSeek/seek_request", 0.0);

    // Play child animation from 12 second timestamp.
    animationTree.Set("parameters/TimeSeek/seek_request", 12.0);

TimeScale
~~~~~~~~~

Node នេះអនុញ្ញាតឱ្យអ្នកកែប្រែល្បឿននៃចលនាដែលភ្ជាប់ទៅរន្ធបញ្ចូល ``in`` របស់វា។
ល្បឿននៃចលនានឹងត្រូវបានគុណនឹងលេខនៅក្នុងប៉ារ៉ាម៉ែត្រ ``scale``។
ការកំណត់ scale ទៅ ``0.0`` នឹងផ្អាកចលនា។
ការកំណត់ scale ទៅលេខអវិជ្ជមាននឹងចាក់ចលនាថយក្រោយ។

.. image:: img/animtree_timescale.webp

Transition
~~~~~~~~~~

Node នេះគឺជាកំណែសាមញ្ញនៃ StateMachine។ អ្នកភ្ជាប់ចលនាទៅរន្ធបញ្ចូល ហើយសន្ទស្សន៍ state បច្ចុប្បន្នកំណត់ថាចលនាណាមួយត្រូវចាក់។
អ្នកអាចបញ្ជាក់រយៈពេលផ្លាស់ប្តូរ crossfade។ នៅក្នុង Inspector អ្នកអាចផ្លាស់ប្តូរចំនួនរន្ធបញ្ចូល រៀបចំធាតុបញ្ចូលឡើងវិញ ឬលុបធាតុបញ្ចូល។

.. image:: img/animtree_transition.webp

.. tabs::
 .. code-tab:: gdscript GDScript

    # Play child animation connected to "state_2" port.
    animation_tree.set("parameters/Transition/transition_request", "state_2")
    # Alternative syntax (same result).
    animation_tree["parameters/Transition/transition_request"] = "state_2"

    # Get current state name (read-only).
    animation_tree.get("parameters/Transition/current_state")
    # Alternative syntax (same result).
    animation_tree["parameters/Transition/current_state"]

    # Get current state index (read-only).
    animation_tree.get("parameters/Transition/current_index"))
    # Alternative syntax (same result).
    animation_tree["parameters/Transition/current_index"]

 .. code-tab:: csharp

    // Play child animation connected to "state_2" port.
    animationTree.Set("parameters/Transition/transition_request", "state_2");

    // Get current state name (read-only).
    animationTree.Get("parameters/Transition/current_state");

    // Get current state index (read-only).
    animationTree.Get("parameters/Transition/current_index");


StateMachine
~~~~~~~~~~~~

នៅពេលអ្នកបង្កើត ``AnimationNodeStateMachine`` អ្នកទទួលបានក្រាហ្វ 2D ទទេមួយនៅក្នុងបន្ទះខាងក្រោម នៅក្រោមផ្ទាំង AnimationTree។ វាមាន state ``Start`` និង ``End`` តាមលំនាំដើម។

.. image:: img/animtree_emptystatemachine.webp

ដើម្បីបន្ថែម state ចុចកណ្តុរស្តាំ ឬប្រើប៊ូតុង **create new nodes** ដែលមានរូបតំណាងសញ្ញាបូកនៅក្នុងប្រអប់។ អ្នកអាចបន្ថែម animation, blendspace, blendtree ឬសូម្បីតែ StateMachine មួយទៀត។ ដើម្បីកែសម្រួល sub-node ស្មុគស្មាញទាំងនេះ ចុចលើរូបតំណាងខ្មៅដៃនៅខាងស្តាំនៃ state។ ដើម្បីត្រឡប់ទៅ StateMachine ដើមវិញ ចុច **Root** នៅផ្នែកខាងលើខាងឆ្វេងនៃបន្ទះ។

មុនពេល StateMachine អាចធ្វើអ្វីដែលមានប្រយោជន៍បាន state ទាំងអស់ត្រូវតែភ្ជាប់ជាមួយការផ្លាស់ប្តូរ (transitions)។ ដើម្បីបន្ថែមការផ្លាស់ប្តូរ ចុចប៊ូតុង **connect nodes** ដែលជាបន្ទាត់មានព្រួញបែរទៅស្តាំ ហើយអូសរវាង state ពីរ។ អ្នកអាចបង្កើតការផ្លាស់ប្តូរ 2 រវាង state ដោយមួយទៅក្នុងទិសដៅនីមួយៗ។

.. image:: img/animtree_connections.gif

មានការផ្លាស់ប្តូរ 3 ប្រភេទ៖

.. image:: img/animtree_transitiontypes.png

* *Immediate*៖ នឹងប្តូរទៅ state បន្ទាប់ភ្លាមៗ។
* *Sync*៖ នឹងប្តូរទៅ state បន្ទាប់ភ្លាមៗ ប៉ុន្តែនឹងរំកិល state ថ្មីទៅទីតាំងចាក់នៃ state ចាស់។
* *At End*៖ នឹងរង់ចាំឱ្យការចាក់ state បច្ចុប្បន្នបញ្ចប់ រួចប្តូរទៅដើមនៃចលនា state បន្ទាប់។

ការផ្លាស់ប្តូរក៏មានលក្ខណៈសម្បត្តិមួយចំនួនផងដែរ។ ចុចលើការផ្លាស់ប្តូរមួយ ហើយវានឹងបង្ហាញនៅក្នុង inspector៖

.. image:: img/animtree_statemachinetransitionproperties.webp

* *Xfade Time* គឺជារយៈពេលដើម្បី cross-fade រវាង state នេះ និង state បន្ទាប់។
* *Xfade Curve* គឺជាការ cross-fade ដោយធ្វើតាមខ្សែកោង ជាជាងការលាយតាមបន្ទាត់ត្រង់។
* *Reset* កំណត់ថាតើ state ដែលអ្នកកំពុងប្តូរចូលចាក់ពីដើម (true) ឬអត់ (false)។
* *Priority* ត្រូវបានប្រើរួមជាមួយអនុគមន៍ ``travel()`` ពីកូដ (នឹងពន្យល់បន្ថែមពេលក្រោយ)។ ការផ្លាស់ប្តូរដែលមានអាទិភាពទាបជាងត្រូវបានផ្តល់អាទិភាពនៅពេលធ្វើដំណើរឆ្លងកាត់ tree។
* *Switch Mode* គឺជាប្រភេទនៃការផ្លាស់ប្តូរ (មើលខាងលើ)។ វាអាចត្រូវបានផ្លាស់ប្តូរនៅទីនេះបន្ទាប់ពីបង្កើតរួច។
* *Advance Mode* កំណត់មុខងារ advance។ ប្រសិនបើ ``Disabled`` ការផ្លាស់ប្តូរនឹងមិនត្រូវបានប្រើទេ។ ប្រសិនបើ ``Enabled`` ការផ្លាស់ប្តូរនឹងត្រូវបានប្រើតែក្នុងអំឡុងពេល ``travel()`` ប៉ុណ្ណោះ។ ប្រសិនបើ ``Auto`` ការផ្លាស់ប្តូរនឹងត្រូវបានប្រើប្រសិនបើ advance condition និង expression ពិត ឬប្រសិនបើគ្មាន advance conditions/expressions។

Advance Condition និង Advance Expression
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

លក្ខណៈសម្បត្តិ 2 ចុងក្រោយនៅក្នុងការផ្លាស់ប្តូរ StateMachine គឺ ``Advance Condition`` និង ``Advance Expression``។ នៅពេល Advance Mode ត្រូវបានកំណត់ទៅ *Auto* លក្ខណៈសម្បត្តិទាំងនេះកំណត់ថាតើការផ្លាស់ប្តូរនឹងបន្តទៅមុខឬអត់។

Advance Condition គឺជាការពិនិត្យមើល true/false។ អ្នកអាចដាក់ឈ្មោះអថេរផ្ទាល់ខ្លួននៅក្នុងប្រអប់អត្ថបទ ហើយនៅពេល StateMachine ឈានដល់ការផ្លាស់ប្តូរនេះ វានឹងពិនិត្យមើលថាតើអថេររបស់អ្នក *true* ឬអត់។ ប្រសិនបើពិត ការផ្លាស់ប្តូរនឹងបន្ត។ សូមចំណាំថា advance condition ពិនិត្យ **តែ** ថាតើអថេរ *true* ឬអត់ប៉ុណ្ណោះ ហើយវាមិនអាចពិនិត្យភាពមិនពិត (falseness) បានទេ។

នេះធ្វើឱ្យ Advance Condition មានសមត្ថភាពមានកម្រិតណាស់។ ប្រសិនបើអ្នកចង់ធ្វើការផ្លាស់ប្តូរទៅមកដោយផ្អែកលើលក្ខណៈសម្បត្តិមួយ អ្នកនឹងត្រូវបង្កើតអថេរ 2 ដែលមានតម្លៃផ្ទុយគ្នា ហើយពិនិត្យមើលថាតើមួយណាពិត។ នេះជាមូលហេតុដែលនៅក្នុង Godot 4 មុខងារ Advance Expression ត្រូវបានបន្ថែម។

Advance Expression ដំណើរការស្រដៀងនឹង Advance Condition ប៉ុន្តែជំនួសឱ្យការពិនិត្យថាតើអថេរមួយពិតឬអត់ វាវាយតម្លៃ expression ណាមួយ។ Expression គឺជាអ្វីក៏ដោយដែលអ្នកអាចដាក់នៅក្នុងឃ្លា ``if``។ ទាំងនេះគឺជាឧទាហរណ៍នៃ expression ដែលអាចដំណើរការនៅក្នុង Advance Expression៖

* ``is_walking``
* ``is_walking == true`` (ដំណើរការដូចខាងលើ)
* ``is_walking && !is_idle``
* ``velocity > 0``
* ``player.is_on_floor()``

.. warning::

      Expression គឺ **ប្រកាន់អក្សរធំតូច (case-sensitive)**។ ប្រសិនបើអ្នកយោងទៅលក្ខណៈសម្បត្តិរបស់ម៉ាស៊ីនហ្គេម ដូចជា ``velocity`` នៅលើ Node :ref:`class_CharacterBody3D` អ្នកគួរតែប្រើទម្រង់ដាក់ឈ្មោះ ``snake_case``។ ប្រសិនបើអ្នកយោងទៅលក្ខណៈសម្បត្តិរបស់ script អ្នកគួរតែប្រើរចនាប័ទ្មដូចគ្នានឹងអ្វីដែលប្រើក្នុង script ដែលជាទូទៅគឺ ``snake_case`` នៅក្នុង GDScript និង ``PascalCase`` នៅក្នុង C#។

នេះជាឧទាហរណ៍នៃការរៀបចំការផ្លាស់ប្តូរ StateMachine មិនត្រឹមត្រូវដោយប្រើ Advance Condition៖

.. image:: img/animtree_badanimcondition.webp
.. image:: img/animtree_badanimcondition.gif

នេះមិនដំណើរការទេ ព្រោះមានអថេរ ``!`` នៅក្នុង Advance Condition ដែលមិនអាចពិនិត្យបាន។

នេះជាឧទាហរណ៍ដូចគ្នា ដែលរៀបចំបានត្រឹមត្រូវ ដោយប្រើអថេរផ្ទុយគ្នាពីរ៖

.. image:: img/animtree_goodanimcondition.webp
.. image:: img/animtree_goodanimcondition.gif

នេះជាឧទាហរណ៍ដូចគ្នា ប៉ុន្តែប្រើ Advance Expression ជំនួសឱ្យ Advance Condition ដែលលុបបំបាត់តម្រូវការអថេរពីរ៖

.. image:: img/animtree_goodanimexpression.webp
.. image:: img/animtree_goodanimexpression2.webp
.. image:: img/animtree_goodanimexpression.gif

ដើម្បីប្រើ Advance Expressions ត្រូវកំណត់ Advance Expression Base Node ពី Inspector នៃ Node AnimationTree។ តាមលំនាំដើម វាត្រូវបានកំណត់ទៅ Node AnimationTree ខ្លួនឯង ប៉ុន្តែវាត្រូវចង្អុលទៅ Node ណាដែលមាន script ជាមួយអថេរចលនារបស់អ្នក។

.. seealso::

   Advance Expression ត្រូវបានវាយតម្លៃដោយប្រើ class :ref:`class_expression` របស់ Godot។
   សូមមើល :ref:`doc_evaluating_expressions` សម្រាប់ព័ត៌មានបន្ថែមអំពីការសរសេរ expression។

ការធ្វើដំណើរ StateMachine (StateMachine travel)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

មុខងារល្អមួយនៅក្នុងការអនុវត្ត ``StateMachine`` របស់ Godot គឺសមត្ថភាពក្នុងការធ្វើដំណើរ (travel)។ អ្នកអាចបញ្ជាក្រាហ្វឱ្យទៅពី state បច្ចុប្បន្នទៅកាន់ state មួយទៀត ខណៈពេលឆ្លងកាត់ state កណ្តាលទាំងអស់។ នេះត្រូវបានធ្វើតាមរយៈក្បួនដោះស្រាយ A\*។
ប្រសិនបើគ្មានផ្លូវនៃការផ្លាស់ប្តូរចាប់ផ្តើមពី state បច្ចុប្បន្ន និងបញ្ចប់នៅ state គោលដៅទេ ក្រាហ្វនឹងប្តូរភ្លាមៗ (teleport) ទៅកាន់ state គោលដៅ។

ដើម្បីប្រើសមត្ថភាព travel ជាដំបូងអ្នកគួរទាញយកវត្ថុ :ref:`AnimationNodeStateMachinePlayback <class_AnimationNodeStateMachinePlayback>` ពី Node ``AnimationTree`` (វាត្រូវបាន export ជាលក្ខណៈសម្បត្តិ) ហើយបន្ទាប់មកហៅអនុគមន៍មួយក្នុងចំណោមអនុគមន៍ជាច្រើនរបស់វា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var state_machine = animation_tree["parameters/playback"]
    state_machine.travel("SomeState")

 .. code-tab:: csharp

    AnimationNodeStateMachinePlayback stateMachine = (AnimationNodeStateMachinePlayback)animationTree.Get("parameters/playback");
    stateMachine.Travel("SomeState");

StateMachine ត្រូវតែកំពុងដំណើរការមុនពេលអ្នកអាច travel បាន។ ត្រូវប្រាកដថាហៅ ``start()`` ឬភ្ជាប់ Node ទៅ **Start**។

BlendSpace2D និង BlendSpace1D
-----------------------------

``BlendSpace2D`` គឺជា Node សម្រាប់ធ្វើការលាយបញ្ចូលគ្នាកម្រិតខ្ពស់ក្នុងពីរវិមាត្រ។ ចំណុចដែលតំណាងឱ្យចលនាត្រូវបានបន្ថែមទៅក្នុងលំហ 2D ហើយបន្ទាប់មកទីតាំងមួយនៅចន្លោះពួកវាត្រូវបានគ្រប់គ្រងដើម្បីកំណត់ការលាយបញ្ចូលគ្នា៖

.. image:: img/animtree_blendspace2d.gif

អ្នកអាចបញ្ចូលចំណុចទាំងនេះនៅកន្លែងណាក៏បានលើក្រាហ្វ ដោយចុចកណ្តុរស្តាំ ឬប្រើប៊ូតុង **add point** នៅក្នុង toolbar។ នៅពេលបង្កើត ចំណុចមួយទទួលបានឈ្មោះរបស់វាពីចលនាដែលបានជ្រើសរើស ឬប្រភេទ :ref:`AnimationRootNode<class_AnimationRootNode>`។ ចំណុចនេះអាចត្រូវបានប្តូរឈ្មោះដោយចុចលើឈ្មោះរបស់វា ឬផ្លាស់ទីទីតាំងដោយចុច និងអូសឈ្មោះ ឬចំណុចនោះ។
ប្រសិនបើ **Auto Triangles** ត្រូវបានបើក ត្រីកោណលាយបញ្ចូលគ្នារវាងចំណុចដែលបានបញ្ចូលនឹងត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិដោយប្រើ `ការបែងចែកត្រីកោណ Delaunay (Delaunay triangulation) <https://en.wikipedia.org/wiki/Delaunay_triangulation>`__។

.. image:: img/animtree_blendspacepoints.webp

គោលដៅលាយចលនារបស់ Node នេះអាចត្រូវបានបញ្ជាដោយដៃនៅក្នុងកម្មវិធីកែសម្រួលដោយចុច Shift ខណៈពេលអូសប៊ូតុងកណ្តុរខាងឆ្វេង ឬប្រើឧបករណ៍ពិសេស។

``BlendSpace1D`` ដំណើរការដូចគ្នានឹង ``BlendSpace2D`` ដែរ ប៉ុន្តែនៅក្នុងវិមាត្រតែមួយ (បន្ទាត់ផ្តេក)។ ដោយសារត្រីកោណមិនត្រូវបានប្រើ វាអាចដំណើរការជាមួយចំណុច blend តិចជាងបី។

.. image:: img/animtree_blendspace1d.webp

មុខងារធ្វើសមកាលកម្ម (Sync mode)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ទាំង ``BlendSpace1D`` និង ``BlendSpace2D`` មានលក្ខណៈសម្បត្តិ **Sync Mode** ដែលគ្រប់គ្រងរបៀបដែលចលនាដើរទៅមុខនៅពេលពួកវាត្រូវបានលាយបញ្ចូលគ្នា។
វាជំនួសលក្ខណៈសម្បត្តិ boolean ``sync`` ចាស់ ហើយផ្តល់នូវការគ្រប់គ្រងកាន់តែច្បាស់លាស់។

.. image:: img/animtree_syncmode_mutable.webp

មានមុខងារបួនដែលអាចប្រើបាន៖

* **None** (លំនាំដើម)៖ ចលនាដែលមិនសកម្មត្រូវបានបង្កក ហើយមិនដើរទៅមុខទេ។ មានតែចលនាដែលកំពុងសកម្មបច្ចុប្បន្ន (មានទម្ងន់ខ្ពស់បំផុត) ប៉ុណ្ណោះដែលដើរទៅមុខ។
* **Independent**៖ ចលនាដែលមិនសកម្មដើរទៅមុខជាមួយនឹងទម្ងន់ ``0``។ នេះត្រូវគ្នានឹងឥរិយាបថនៃការកំណត់ ``sync = true`` ចាស់។
* **Cyclic Mutable**៖ ចលនាទាំងអស់ត្រូវបានកែសម្រួលមាត្រដ្ឋានពេលវេលា ដើម្បីឱ្យដំណាក់កាលរបស់ពួកវានៅស្របគ្នា។ ប្រវែងវដ្តរួមត្រូវបានគណនាដោយថាមវន្តពីទម្ងន់ blend ដែលកំពុងសកម្ម ដែលមានន័យថាចលនាទោលដែលមិនបានលាយចាក់ក្នុងល្បឿនធម្មតារបស់វា។ វាមានប្រយោជន៍នៅពេលចលនារបស់អ្នកទាំងអស់មានវដ្តតក្កវិជ្ជាដូចគ្នា (ឧ. រង្វិលជុំការធ្វើដំណើរ) ប៉ុន្តែអាចខុសគ្នាបន្តិចបន្តួចក្នុងប្រវែង។
* **Cyclic Constant**៖ ចលនាទាំងអស់ត្រូវបានកែសម្រួលមាត្រដ្ឋានពេលវេលា ដើម្បីបញ្ចប់វដ្តពេញលេញមួយក្នុងរយៈពេល **Cyclic Length** វិនាទីជាក់លាក់ ដោយមិនគិតពីប្រវែងនីមួយៗរបស់ពួកវាឡើយ។ កំណត់លក្ខណៈសម្បត្តិ ``cyclic_length`` ទៅរយៈពេលវដ្តដែលអ្នកចង់បាន (ត្រូវតែធំជាង ``0``)។

.. warning::

   មុខងារធ្វើសមកាលកម្មវដ្ត (Cyclic sync modes) តម្រូវឱ្យចំណុច blend ទាំងអស់ប្រើ :ref:`AnimationNodeAnimation <class_AnimationNodeAnimation>` ដែលមានប្រវែងកំណត់ និងមិនអាចផ្លាស់ប្តូរបាន។ ប្រសិនបើចំណុច blend ណាមួយប្រើប្រភេទ Node ផ្សេង ការព្រមាននឹងត្រូវបានបង្ហាញ ហើយការធ្វើសមកាលកម្មវដ្តនឹងមិនមានប្រសិទ្ធភាពទេ៖

   .. image:: img/animtree_syncmode_warning.webp

.. note::

   នៅពេលប្រើមុខងារវដ្តណាមួយជាមួយចលនាដែលមានប្រវែងខុសៗគ្នា ការអនុវត្ត :ref:`AnimationNodeTimeSeek <class_AnimationNodeTimeSeek>` ទៅលើ output នឹងធ្វើឱ្យខូចការធ្វើសមកាលកម្ម។
   ក្នុងករណីនោះ សូមប្រើ :ref:`AnimationNodeAnimation.use_custom_timeline <class_AnimationNodeAnimation_property_use_custom_timeline>` ដើម្បីធ្វើឱ្យប្រវែងចលនាស្មើគ្នាមុនពេលធ្វើសមកាលកម្ម។

មុខងារលាយបញ្ចូលគ្នា (Blend mode)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

តាមលំនាំដើម ការលាយបញ្ចូលគ្នាកើតឡើងនៅក្នុងមុខងារ *Continuous* ដោយគណនាចន្លោះចំណុចនៅខាងក្នុងត្រីកោណដែលនៅជិតបំផុតនៅក្នុង ``BlendSpace2D`` ឬនៅក្នុងបន្ទាត់រវាងចំណុចនៅក្នុង ``BlendSpace1D``។
ទោះជាយ៉ាងណាក៏ដោយ នេះប្រហែលជាមិនមែនជាជម្រើសល្អបំផុតជានិច្ចទេ។ ឧទាហរណ៍ នៅពេលធ្វើការជាមួយចលនា 2D តាមហ្វ្រេម អ្នកប្រហែលជាចង់ប្តូរទៅមុខងារ *Discrete* ដែលស្ថានភាពកណ្តាលនៃការលាយមិនបង្ហាញនៅក្នុងលទ្ធផលទេ។ ម្យ៉ាងវិញទៀត ប្រសិនបើអ្នកចង់រក្សាទីតាំងចាក់បច្ចុប្បន្ននៅពេលប្តូររវាងចលនា discrete មុខងារ *Carry* អនុញ្ញាតឱ្យអ្នកធ្វើដូច្នេះបាន។ មុខងារទាំងនេះអាចត្រូវបានកំណត់ជាមួយម៉ឺនុយ *Blend*។

.. image:: img/animtree_blendmode.webp

ដើម្បីការលាយបញ្ចូលគ្នាកាន់តែប្រសើរ (For better blending)
------------------------------------------------------------

ដើម្បីឱ្យលទ្ធផលនៃការលាយបញ្ចូលគ្នាមានភាពជាក់លាក់ (អាចផលិតឡើងវិញបាន និងតែងតែស្របគ្នា) តម្លៃលក្ខណៈសម្បត្តិដែលត្រូវលាយត្រូវតែមានតម្លៃចាប់ផ្តើមជាក់លាក់មួយ។
ឧទាហរណ៍ ក្នុងករណីចលនាពីរដែលត្រូវលាយបញ្ចូលគ្នា ប្រសិនបើចលនាមួយមានត្រេកលក្ខណៈសម្បត្តិ ហើយចលនាមួយទៀតមិនមាន ចលនាដែលបានលាយត្រូវបានគណនាដូចជាចលនាចុងក្រោយមានត្រេកលក្ខណៈសម្បត្តិជាមួយនឹងតម្លៃចាប់ផ្តើម។

នៅពេលប្រើត្រេក Position/Rotation/Scale 3D សម្រាប់ឆ្អឹង Skeleton3D តម្លៃចាប់ផ្តើមគឺ Bone Rest។
សម្រាប់លក្ខណៈសម្បត្តិផ្សេងទៀត តម្លៃចាប់ផ្តើមគឺ ``0`` ហើយប្រសិនបើត្រេកនោះមាននៅក្នុងចលនា ``RESET`` តម្លៃនៃ keyframe ដំបូងរបស់វាត្រូវបានប្រើជំនួសវិញ។

ឧទាហរណ៍ AnimationPlayer ខាងក្រោមមានចលនាពីរ ប៉ុន្តែមួយក្នុងចំណោមនោះខ្វះត្រេកលក្ខណៈសម្បត្តិសម្រាប់ Position។

.. image:: img/blending1.webp

នេះមានន័យថាចលនាដែលខ្វះត្រេកនោះនឹងចាត់ទុកទីតាំងទាំងនោះជា ``Vector2(0, 0)``។

.. image:: img/blending2.webp

បញ្ហានេះអាចត្រូវបានដោះស្រាយដោយបន្ថែមត្រេកលក្ខណៈសម្បត្តិសម្រាប់ Position ជាតម្លៃចាប់ផ្តើមទៅក្នុងចលនា ``RESET``។

.. image:: img/blending3.webp

.. image:: img/blending4.webp

.. note:: សូមចងចាំថាចលនា ``RESET`` មានឡើងដើម្បីកំណត់ឥរិយាបថលំនាំដើមនៅពេលផ្ទុកវត្ថុដំបូង។
          វាត្រូវបានសន្មត់ថាមានតែមួយហ្វ្រេមប៉ុណ្ណោះ ហើយមិនត្រូវបានរំពឹងថានឹងត្រូវចាក់ឡើងវិញដោយប្រើបន្ទាត់ពេលវេលាទេ។

សូមចងចាំផងដែរថា ត្រេក Rotation 3D និងត្រេកលក្ខណៈសម្បត្តិសម្រាប់ការបង្វិល 2D ដែលមាន Interpolation Type កំណត់ទៅ Linear Angle ឬ Cubic Angle នឹងការពារការបង្វិលលើសពី 180 ដឺក្រេពីតម្លៃចាប់ផ្តើមនៅពេលលាយចលនា។

វាអាចមានប្រយោជន៍សម្រាប់ Skeleton3D ដើម្បីការពារឆ្អឹងកុំឱ្យចាក់ទម្លុះរាងកាយនៅពេលលាយចលនា។
ដូច្នេះ តម្លៃ Bone Rest របស់ Skeleton3D គួរតែស្ថិតនៅជិតចំណុចកណ្តាលនៃជួរចលនាដែលអាចធ្វើទៅបានបំផុត។
**នេះមានន័យថាសម្រាប់ម៉ូដែលមនុស្ស វាជាការល្អបំផុតក្នុងការនាំចូលពួកវាក្នុងទម្រង់ T-pose**។

.. image:: img/blending5.webp

អ្នកអាចឃើញថាផ្លូវបង្វិលខ្លីបំផុតពី Bone Rests ត្រូវបានផ្តល់អាទិភាព ជាជាងផ្លូវបង្វិលខ្លីបំផុតរវាងចលនា។

ប្រសិនបើអ្នកត្រូវការបង្វិល Skeleton3D ខ្លួនឯងលើសពី 180 ដឺក្រេដោយការលាយចលនាសម្រាប់ចលនាផ្លាស់ទី អ្នកអាចប្រើ Root Motion។

ចលនាឫស (Root motion)
----------------------

នៅពេលធ្វើការជាមួយចលនា 3D បច្ចេកទេសដ៏ពេញនិយមមួយសម្រាប់អ្នកធ្វើចលនាគឺការប្រើឆ្អឹងគ្រោងឆ្អឹងឫស (root skeleton bone) ដើម្បីផ្តល់ចលនាទៅផ្នែកដែលនៅសល់នៃគ្រោងឆ្អឹង។
វាអនុញ្ញាតឱ្យធ្វើចលនាតួអង្គតាមរបៀបដែលជំហានជើងពិតជាត្រូវគ្នានឹងកម្រាលឥដ្ឋខាងក្រោម។ វាក៏អនុញ្ញាតឱ្យមានអន្តរកម្មច្បាស់លាស់ជាមួយវត្ថុនានាក្នុងអំឡុងពេលឈុតភាពយន្ត (cinematics) ផងដែរ។

នៅពេលចាក់ចលនានៅក្នុង Godot វាអាចទៅរួចក្នុងការជ្រើសរើសឆ្អឹងនេះជា *root motion track*។ ការធ្វើដូច្នេះនឹងលុបចោលការបំលែងឆ្អឹងដោយមើលឃើញ (ចលនានឹងនៅនឹងកន្លែង)។

.. image:: img/animtree_rootmotiontrack.webp

បន្ទាប់មក ចលនាពិតប្រាកដអាចត្រូវបានទាញយកតាមរយៈ API របស់ :ref:`AnimationTree <class_AnimationTree>` ជា transform មួយ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Get the motion delta.
    animation_tree.get_root_motion_position()
    animation_tree.get_root_motion_rotation()
    animation_tree.get_root_motion_scale()

    # Get the actual blended value of the animation.
    animation_tree.get_root_motion_position_accumulator()
    animation_tree.get_root_motion_rotation_accumulator()
    animation_tree.get_root_motion_scale_accumulator()

 .. code-tab:: csharp

    // Get the motion delta.
    animationTree.GetRootMotionPosition();
    animationTree.GetRootMotionRotation();
    animationTree.GetRootMotionScale();

    // Get the actual blended value of the animation.
    animationTree.GetRootMotionPositionAccumulator();
    animationTree.GetRootMotionRotationAccumulator();
    animationTree.GetRootMotionScaleAccumulator();

នេះអាចត្រូវបានបញ្ជូនទៅអនុគមន៍ដូចជា :ref:`CharacterBody3D.move_and_slide <class_CharacterBody3D_method_move_and_slide>` ដើម្បីគ្រប់គ្រងចលនារបស់តួអង្គ។

ក៏មាន Node ឧបករណ៍មួយគឺ ``RootMotionView`` ដែលអ្នកអាចដាក់ក្នុងឈុត ដើម្បីដើរតួជាកម្រាលឥដ្ឋផ្ទាល់ខ្លួនសម្រាប់តួអង្គ និងចលនារបស់អ្នក (Node នេះត្រូវបានបិទតាមលំនាំដើមក្នុងអំឡុងពេលលេងហ្គេម)។

.. image:: img/animtree15.gif

ការគ្រប់គ្រងពីកូដ (Controlling from code)
-----------------------------------------

បន្ទាប់ពីបង្កើត tree និងមើលវាជាមុនរួច សំណួរតែមួយគត់ដែលនៅសល់គឺ "តើទាំងអស់នេះត្រូវបានគ្រប់គ្រងពីកូដដោយរបៀបណា?"។

សូមចងចាំថា animation node គ្រាន់តែជាធនធាន (resources) ប៉ុណ្ណោះ ដូច្នេះពួកវាត្រូវបានចែករំលែករវាង instance ទាំងអស់ដែលប្រើពួកវា។
ការកំណត់តម្លៃនៅក្នុង Node ដោយផ្ទាល់នឹងប៉ះពាល់ដល់ instance ទាំងអស់នៃឈុតដែលប្រើ ``AnimationTree`` នេះ។
ជាទូទៅរឿងនេះមិនត្រូវបានចង់បានទេ ប៉ុន្តែមានករណីប្រើប្រាស់ល្អៗមួយចំនួន ឧ. អ្នកអាចចម្លង និងបិទភ្ជាប់ផ្នែកខ្លះនៃ animation tree របស់អ្នក ឬប្រើឡើងវិញនូវ Node ដែលមានប្លង់ស្មុគស្មាញ (ដូចជា StateMachine ឬ blend space) នៅក្នុង animation tree ផ្សេងៗគ្នា។

ទិន្នន័យចលនាពិតប្រាកដត្រូវបានផ្ទុកនៅក្នុង Node ``AnimationTree`` ហើយត្រូវបានចូលប្រើតាមរយៈលក្ខណៈសម្បត្តិ។
ពិនិត្យមើលផ្នែក "Parameters" នៃ Node ``AnimationTree`` ដើម្បីមើលប៉ារ៉ាម៉ែត្រទាំងអស់ដែលអាចកែប្រែបានក្នុងពេលជាក់ស្តែង (real-time)៖

.. image:: img/animtree_parameters.webp

វាងាយស្រួលព្រោះវាធ្វើឱ្យអាចធ្វើចលនាពួកវាពី ``AnimationPlayer`` ឬសូម្បីតែ ``AnimationTree`` ខ្លួនឯង ដែលអនុញ្ញាតឱ្យមានតក្កវិជ្ជាចលនាស្មុគស្មាញខ្លាំង។

ដើម្បីកែប្រែតម្លៃទាំងនេះពីកូដ អ្នកត្រូវតែទទួលបានផ្លូវលក្ខណៈសម្បត្តិ (property path)។ អ្នកអាចរកឃើញពួកវាដោយដាក់ទស្សន៍ទ្រនិចកណ្តុរលើប៉ារ៉ាម៉ែត្រណាមួយ៖

.. image:: img/animtree_propertypath.webp

បន្ទាប់មកអ្នកអាចកំណត់ ឬអានពួកវាបាន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    animation_tree.set("parameters/eye_blend/blend_amount", 1.0)
    # Alternate syntax (same result)
    animation_tree["parameters/eye_blend/blend_amount"] = 1.0

 .. code-tab:: csharp

    animationTree.Set("parameters/eye_blend/blend_amount", 1.0);

.. note::

   Advance Expressions ពី StateMachine នឹងមិនត្រូវបានរកឃើញនៅក្រោម parameters ទេ។
   នេះគឺដោយសារតែពួកវាត្រូវបានរក្សាទុកនៅក្នុង script មួយទៀត ជាជាងនៅក្នុង AnimationTree ខ្លួនឯង។
   Advance :ui:`Conditions` នឹងត្រូវបានរកឃើញនៅក្រោម parameters។

Signals និង Animation Node Observers
------------------------------------

ប្រភេទ animation node មួយចំនួនគាំទ្រប៉ារ៉ាម៉ែត្រ :ref:`class_AnimationNodeObserver` ដែលបញ្ជូនបន្តព្រឹត្តិការណ៍ចលនាតាមរយៈ signal។
ឧទាហរណ៍ :ref:`class_AnimationNodeTransition` អាចត្រូវបានកំណត់រចនាសម្ព័ន្ធជាមួយ :ref:`class_AnimationNodeObserverTransition` ដែលបញ្ចេញ signal នៅពេល state ផ្លាស់ប្តូរចាប់ផ្តើម និងបញ្ចប់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var observer := tree.get("parameters/Transition/observer") as AnimationNodeObserverTransition
    if observer:
        observer.state_started.connect(on_state_started)
        observer.state_finished.connect(on_state_finished)

 .. code-tab:: csharp

    if (tree.Get("parameters/Transition/observer").Obj is AnimationNodeObserverTransition observer)
    {
        observer.StateStarted += OnStateStarted;
        observer.StateFinished += OnStateFinished;
    }
