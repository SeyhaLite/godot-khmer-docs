.. _doc_physics_introduction:

សេចក្តីផ្តើមអំពីរូបវិទ្យា
==========================

នៅក្នុងការអភិវឌ្ឍន៍ហ្គេម អ្នកជារឿយៗត្រូវដឹងនៅពេលដែលវត្ថុពីរនៅក្នុងហ្គេម
កាត់គ្នា ឬប៉ះគ្នា។ នេះត្រូវបានគេស្គាល់ថាជា **ការចាប់យកការប៉ះទង្គិច (collision detection)**។
នៅពេលការប៉ះទង្គិចត្រូវបានរកឃើញ ជាធម្មតាអ្នកចង់ឱ្យមានអ្វីមួយកើតឡើង។ នេះ
ត្រូវបានគេស្គាល់ថាជា **ការឆ្លើយតបការប៉ះទង្គិច (collision response)**។

Godot ផ្តល់នូវវត្ថុប៉ះទង្គិចជាច្រើននៅក្នុង 2D និង 3D ដើម្បីផ្តល់ទាំងការចាប់យកការប៉ះទង្គិច
និងការឆ្លើយតប។ ការព្យាយាមសម្រេចចិត្តថាតើត្រូវប្រើមួយណាសម្រាប់គម្រោងរបស់អ្នកអាចមានភាពច្របូកច្របល់។
អ្នកអាចជៀសវាងបញ្ហា និងសម្រួលដល់ការអភិវឌ្ឍន៍ ប្រសិនបើអ្នកយល់ពីរបៀបដែលវានីមួយៗដំណើរការ
និងគុណសម្បត្តិ និងគុណវិបត្តិរបស់វា។

នៅក្នុងមគ្គុទ្ទេសក៍នេះ អ្នកនឹងរៀនអំពី៖

-   ប្រភេទវត្ថុប៉ះទង្គិចទាំងបួនរបស់ Godot
-   របៀបដែលវត្ថុប៉ះទង្គិចនីមួយៗដំណើរការ
-   ពេលណា និងមូលហេតុអ្វីត្រូវជ្រើសរើសប្រភេទមួយជាងប្រភេទមួយទៀត

.. note:: ឧទាហរណ៍ក្នុងឯកសារនេះនឹងប្រើវត្ថុ 2D។ រាល់វត្ថុរូបវិទ្យា 2D
          និងរាងប៉ះទង្គិចទាំងអស់សុទ្ធតែមានសមមូលដោយផ្ទាល់នៅក្នុង 3D ហើយក្នុងករណីភាគច្រើន
          ពួកវាដំណើរការតាមរបៀបដូចគ្នាបេះបិទ។

.. warning:: រូបវិទ្យានៅក្នុង Godot មិនថាម៉ាស៊ីនរូបវិទ្យាណាក៏ដោយ គឺ **មិនមែន** ជា deterministic ទេ
             ធម្មជាតិនៃភាពជា deterministic របស់ម៉ាស៊ីនរូបវិទ្យាមានភាពស្មុគស្មាញខ្លាំង ហើយទាក់ទងនឹងកត្តាជាច្រើន
             នេះមានន័យថារូបវិទ្យាមិនត្រូវបានធានាថានឹងដំណើរការតាមរបៀបដូចគ្នាសម្រាប់ស្ថានភាពដែលមើលទៅដូចគ្នាបេះបិទនោះទេ។

វត្ថុប៉ះទង្គិច (Collision objects)
----------------------------------

Godot ផ្តល់នូវវត្ថុប៉ះទង្គិចចំនួនបួនប្រភេទ ដែលទាំងអស់សុទ្ធតែពង្រីកពី :ref:`CollisionObject2D <class_CollisionObject2D>`។
បីប្រភេទចុងក្រោយដែលរាយខាងក្រោមគឺជាតួរូបវិទ្យា (physics bodies) ហើយពង្រីកបន្ថែមពី :ref:`PhysicsBody2D <class_PhysicsBody2D>`។

- :ref:`Area2D <class_Area2D>`
    Nodes ``Area2D`` ផ្តល់នូវ **ការចាប់យក (detection)** និង **ឥទ្ធិពល (influence)**។ ពួកវាអាចចាប់យកនៅពេល
    វត្ថុត្រួតលើគ្នា ហើយអាចបញ្ចេញ signals នៅពេលតួចូល ឬចេញ។ ``Area2D``
    ក៏អាចត្រូវបានប្រើដើម្បីជំនួសលក្ខណៈសម្បត្តិរូបវិទ្យា ដូចជាទំនាញ ឬការបន្ថយល្បឿន
    នៅក្នុងតំបន់ដែលបានកំណត់។

- :ref:`StaticBody2D <class_StaticBody2D>`
    Static body គឺជាតួមួយដែលមិនត្រូវបានផ្លាស់ទីដោយម៉ាស៊ីនរូបវិទ្យាទេ។ វាចូលរួម
    នៅក្នុងការចាប់យកការប៉ះទង្គិច ប៉ុន្តែមិនផ្លាស់ទីដើម្បីឆ្លើយតបទៅនឹងការប៉ះទង្គិចឡើយ។ ពួកវា
    ត្រូវបានប្រើជាញឹកញាប់បំផុតសម្រាប់វត្ថុដែលជាផ្នែកមួយនៃបរិស្ថាន ឬដែលមិន
    ត្រូវការឥរិយាបថថាមវន្តណាមួយឡើយ។

- :ref:`RigidBody2D <class_RigidBody2D>`
    នេះគឺជា node ដែលអនុវត្តរូបវិទ្យា 2D ដែលបានធ្វើត្រាប់តាម។ អ្នកមិនគ្រប់គ្រង
    ``RigidBody2D`` ដោយផ្ទាល់ទេ ប៉ុន្តែផ្ទុយទៅវិញអ្នកអនុវត្តកម្លាំងទៅលើវា (ទំនាញ កម្លាំងរុញភ្លាមៗ
    ។ល។) ហើយម៉ាស៊ីនរូបវិទ្យាគណនាចលនាដែលកើតឡើង។
    :ref:`អានបន្ថែមអំពីការប្រើប្រាស់ rigid bodies។ <doc_rigid_body>`

- :ref:`CharacterBody2D <class_CharacterBody2D>`
    តួដែលផ្តល់ការចាប់យកការប៉ះទង្គិច ប៉ុន្តែគ្មានរូបវិទ្យា។ ចលនាទាំងអស់ និង
    ការឆ្លើយតបការប៉ះទង្គិចត្រូវតែត្រូវបានអនុវត្តនៅក្នុងកូដ។

សម្ភារៈរូបវិទ្យា (Physics material)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Static bodies និង rigid bodies អាចត្រូវបានកំណត់រចនាសម្ព័ន្ធឱ្យប្រើ :ref:`PhysicsMaterial
<class_PhysicsMaterial>`។ នេះអនុញ្ញាតឱ្យកែសម្រួលកម្លាំងកកិត និងការលោតត្រឡប់នៃវត្ថុ
ហើយកំណត់ថាតើវាស្រូបយក និង/ឬ គ្រើមឬអត់។

រាងប៉ះទង្គិច (Collision shapes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Physics body អាចផ្ទុកវត្ថុ :ref:`Shape2D <class_Shape2D>` ចំនួនប៉ុន្មានក៏បាន
ជា children។ រាងទាំងនេះត្រូវបានប្រើដើម្បីកំណត់ព្រំដែនប៉ះទង្គិចរបស់វត្ថុ
និងដើម្បីចាប់យកការប៉ះជាមួយវត្ថុផ្សេងទៀត។

.. note:: ដើម្បីចាប់យកការប៉ះទង្គិច យ៉ាងហោចណាស់ ``Shape2D`` មួយត្រូវតែ
          ត្រូវបានភ្ជាប់ទៅនឹងវត្ថុ។

វិធីទូទៅបំផុតដើម្បីភ្ជាប់រាងគឺដោយបន្ថែម :ref:`CollisionShape2D <class_CollisionShape2D>`
ឬ :ref:`CollisionPolygon2D <class_CollisionPolygon2D>` ជា child នៃវត្ថុ។
Nodes ទាំងនេះអនុញ្ញាតឱ្យអ្នកគូររាងដោយផ្ទាល់នៅក្នុងកន្លែងធ្វើការរបស់ editor។

.. important:: សូមប្រយ័ត្នកុំពង្រីក/បង្រួម (scale) រាងប៉ះទង្គិចរបស់អ្នកនៅក្នុង editor។
                លក្ខណៈសម្បត្តិ "Scale" នៅក្នុង Inspector គួរតែនៅ ``(1, 1)``។ នៅពេលផ្លាស់ប្តូរ
                ទំហំនៃរាងប៉ះទង្គិច អ្នកគួរតែប្រើចំណុចទាញទំហំ (size handles) ជានិច្ច **មិនមែន**
                ចំណុចទាញ scale របស់ ``Node2D`` ទេ។ ការ scale រាងអាចបណ្តាលឱ្យមាន
                ឥរិយាបថប៉ះទង្គិចដែលមិននឹកស្មានដល់។

.. image:: img/player_coll_shape.webp

Physics process callback
~~~~~~~~~~~~~~~~~~~~~~~~

ម៉ាស៊ីនរូបវិទ្យាដំណើរការនៅអត្រាថេរ (លំនាំដើមគឺ 60 iterations ក្នុងមួយវិនាទី)។ អត្រានេះ
ជាធម្មតាខុសពី frame rate ដែលប្រែប្រួលអាស្រ័យលើអ្វីដែលត្រូវបានបង្ហាញ និង
ធនធានដែលមាន។

វាសំខាន់ណាស់ដែលកូដទាក់ទងនឹងរូបវិទ្យាទាំងអស់ដំណើរការនៅអត្រាថេរនេះ។ ដូច្នេះ Godot
បែងចែក :ref:`រវាងដំណើរការ physics និង idle <doc_idle_and_physics_processing>`។
កូដដែលដំណើរការរៀងរាល់ frame ត្រូវបានគេហៅថា idle processing ហើយកូដដែលដំណើរការលើរាល់ physics
tick ត្រូវបានគេហៅថា physics processing។ Godot ផ្តល់ callbacks ពីរផ្សេងគ្នា មួយសម្រាប់
អត្រាដំណើរការនីមួយៗទាំងនោះ។

Physics callback, :ref:`Node._physics_process() <class_Node_private_method__physics_process>`
ត្រូវបានហៅមុនជំហានរូបវិទ្យានីមួយៗ។ កូដណាមួយដែលត្រូវការចូលប្រើលក្ខណៈសម្បត្តិរបស់តួគួរតែ
ត្រូវបានដំណើរការនៅទីនេះ។ វិធីសាស្ត្រនេះនឹងត្រូវបានបញ្ជូនប៉ារ៉ាម៉ែត្រ ``delta``
ដែលជាលេខ floating-point ស្មើនឹងពេលវេលាដែលបានកន្លងផុតទៅគិតជា
*វិនាទី* ចាប់តាំងពីជំហានចុងក្រោយ។ នៅពេលប្រើអត្រាធ្វើបច្ចុប្បន្នភាពរូបវិទ្យាលំនាំដើម 60 Hz
ជាធម្មតាវានឹងស្មើនឹង ``0.01666...`` (ប៉ុន្តែមិនតែងតែនោះទេ សូមមើលខាងក្រោម)។

.. note::

    វាត្រូវបានណែនាំឱ្យប្រើប៉ារ៉ាម៉ែត្រ ``delta`` ជានិច្ចនៅពេលដែលពាក់ព័ន្ធនៅក្នុង
    ការគណនារូបវិទ្យារបស់អ្នក ដើម្បីឱ្យហ្គេមមានឥរិយាបថត្រឹមត្រូវ ប្រសិនបើអ្នកផ្លាស់ប្តូរ
    អត្រាធ្វើបច្ចុប្បន្នភាពរូបវិទ្យា ឬប្រសិនបើឧបករណ៍របស់អ្នកលេងមិនអាចតាមទាន់បាន។

.. _doc_physics_introduction_collision_layers_and_masks:

Collision layers និង masks
~~~~~~~~~~~~~~~~~~~~~~~~~~

មុខងារប៉ះទង្គិចដ៏មានអនុភាពបំផុតមួយ ប៉ុន្តែជារឿយៗត្រូវបានយល់ច្រឡំ
គឺប្រព័ន្ធ collision layer។ ប្រព័ន្ធនេះអនុញ្ញាតឱ្យអ្នកបង្កើតអន្តរកម្មស្មុគស្មាញ
រវាងវត្ថុជាច្រើនប្រភេទ។ គោលគំនិតសំខាន់ៗគឺ **layers**
និង **masks**។ ``CollisionObject2D`` នីមួយៗមាន 32 physics layers ផ្សេងគ្នា
ដែលវាអាចធ្វើអន្តរកម្មជាមួយ។

ចូរយើងពិនិត្យមើលលក្ខណៈសម្បត្តិនីមួយៗតាមលំដាប់៖

- collision_layer
    នេះពិពណ៌នាអំពី layers ដែលវត្ថុលេចឡើង **នៅក្នុង**។ តាមលំនាំដើម
    តួទាំងអស់គឺនៅលើ layer ``1``។

- collision_mask
    នេះពិពណ៌នាថាតើ layers ណាខ្លះដែលតួនឹង **ស្កេន (scan)** រកការប៉ះទង្គិច។ ប្រសិនបើ
    វត្ថុមួយមិននៅក្នុង mask layers មួយទេ តួនឹងមិនអើពើវាឡើយ។ តាមលំនាំដើម
    តួទាំងអស់ស្កេន layer ``1``។

លក្ខណៈសម្បត្តិទាំងនេះអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធតាមរយៈកូដ ឬដោយកែសម្រួលពួកវានៅក្នុង Inspector។

ការតាមដានអ្វីដែលអ្នកកំពុងប្រើ layer នីមួយៗសម្រាប់អាចជារឿងពិបាក ដូច្នេះអ្នក
អាចយល់ថាវាមានប្រយោជន៍ក្នុងការដាក់ឈ្មោះឱ្យ layers ដែលអ្នកកំពុងប្រើ។ ឈ្មោះអាច
ត្រូវបានកំណត់នៅក្នុង **Project Settings > Layer Names > 2D Physics**។

.. image:: img/physics_layer_names.webp

ឧទាហរណ៍ GUI
^^^^^^^^^^^

អ្នកមានប្រភេទ node ចំនួនបួននៅក្នុងហ្គេមរបស់អ្នក៖ Walls, Player, Enemy, និង Coin។ ទាំង
Player និង Enemy គួរតែប៉ះទង្គិចជាមួយ Walls។ Node Player គួរតែចាប់យក
ការប៉ះទង្គិចជាមួយទាំង Enemy និង Coin ប៉ុន្តែ Enemy និង Coin គួរតែមិនអើពើគ្នា
ទៅវិញទៅមក។

ចាប់ផ្តើមដោយដាក់ឈ្មោះ layers 1-4 ថា "walls", "player", "enemies", និង "coins" ហើយ
ដាក់ប្រភេទ node នីមួយៗនៅក្នុង layer រៀងៗខ្លួនដោយប្រើលក្ខណៈសម្បត្តិ "Layer"។
បន្ទាប់មកកំណត់លក្ខណៈសម្បត្តិ "Mask" របស់ node នីមួយៗដោយជ្រើសរើស layers ដែលវាគួរ
ធ្វើអន្តរកម្មជាមួយ។ ឧទាហរណ៍ ការកំណត់របស់ Player នឹងមើលទៅដូចនេះ៖

.. image:: img/player_collision_layers.webp
.. image:: img/player_collision_mask.webp

.. _doc_physics_introduction_collision_layer_code_example:

ឧទាហរណ៍កូដ
^^^^^^^^^^^

នៅក្នុងការហៅអនុគមន៍ layers ត្រូវបានបញ្ជាក់ជា bitmask។ កន្លែងដែលអនុគមន៍បើក
layers ទាំងអស់តាមលំនាំដើម layer mask នឹងត្រូវបានផ្តល់ជា ``0xffffffff``។ កូដរបស់អ្នក
អាចប្រើសញ្ញាណគោលពីរ (binary) គោលដប់ប្រាំមួយ (hexadecimal) ឬគោលដប់ (decimal) សម្រាប់ layer masks អាស្រ័យ
លើចំណង់ចំណូលចិត្តរបស់អ្នក។

កូដសមមូលនៃឧទាហរណ៍ខាងលើដែល layers 1, 3 និង 4 ត្រូវបានបើក
នឹងមានដូចខាងក្រោម៖

::

    # Example: Setting mask value for enabling layers 1, 3 and 4

    # Binary - set the bit corresponding to the layers you want to enable (1, 3, and 4) to 1, set all other bits to 0.
    # Note: Layer 32 is the first bit, layer 1 is the last. The mask for layers 4, 3 and 1 is therefore:
    0b00000000_00000000_00000000_00001101
    # (This can be shortened to 0b1101)

    # Hexadecimal equivalent (1101 binary converted to hexadecimal).
    0x000d
    # (This value can be shortened to 0xd.)

    # Decimal - Add the results of 2 to the power of (layer to be enabled - 1).
    # (2^(1-1)) + (2^(3-1)) + (2^(4-1)) = 1 + 4 + 8 = 13
    #
    # We can use the `<<` operator to shift the bit to the left by the layer number we want to enable.
    # This is a faster way to multiply by powers of 2 than `pow()`.
    # Additionally, we use the `|` (binary OR) operator to combine the results of each layer.
    # This ensures we don't add the same layer multiple times, which would behave incorrectly.
    (1 << 1 - 1) | (1 << 3 - 1) | (1 << 4 - 1)

    # The above can alternatively be written as:
    # pow(2, 1 - 1) + pow(2, 3 - 1) + pow(2, 4 - 1)

អ្នកក៏អាចកំណត់ bits ដោយឯករាជ្យដោយហៅ ``set_collision_layer_value(layer_number, value)``
ឬ ``set_collision_mask_value(layer_number, value)`` នៅលើ :ref:`CollisionObject2D <class_CollisionObject2D>` ណាមួយដូចខាងក្រោម៖

::

    # Example: Setting mask value to enable layers 1, 3, and 4.

    var collider: CollisionObject2D = $CollisionObject2D  # Any given collider.
    collider.set_collision_mask_value(1, true)
    collider.set_collision_mask_value(3, true)
    collider.set_collision_mask_value(4, true)

Export annotations អាចត្រូវបានប្រើដើម្បីនាំចេញ bitmasks នៅក្នុង editor ជាមួយនឹង GUI ដែលងាយស្រួលប្រើ៖

::

    @export_flags_2d_physics var layers_2d_physics

Export annotations បន្ថែមអាចរកបានសម្រាប់ render និង navigation layers ទាំងនៅក្នុង 2D និង 3D។ សូមមើល :ref:`doc_gdscript_exports_exporting_bit_flags`។

Area2D
------

Area nodes ផ្តល់នូវ **ការចាប់យក (detection)** និង **ឥទ្ធិពល (influence)**។ ពួកវាអាចចាប់យកនៅពេល
វត្ថុត្រួតលើគ្នា និងបញ្ចេញ signals នៅពេលតួចូល ឬចេញ។ Areas ក៏អាច
ត្រូវបានប្រើដើម្បីជំនួសលក្ខណៈសម្បត្តិរូបវិទ្យា ដូចជាទំនាញ ឬការបន្ថយល្បឿន នៅក្នុង
តំបន់ដែលបានកំណត់។

មានការប្រើប្រាស់សំខាន់ៗចំនួនបីសម្រាប់ :ref:`Area2D <class_Area2D>`៖

- ការជំនួសប៉ារ៉ាម៉ែត្ររូបវិទ្យា (ដូចជាទំនាញ) នៅក្នុងតំបន់ដែលបានផ្តល់ឱ្យ។

- ការចាប់យកនៅពេលតួផ្សេងទៀតចូល ឬចេញពីតំបន់មួយ ឬតួណាខ្លះដែលកំពុងស្ថិតនៅក្នុងតំបន់នោះ។

- ការពិនិត្យមើល areas ផ្សេងទៀតសម្រាប់ការត្រួតលើគ្នា។

តាមលំនាំដើម areas ក៏ទទួលបាន mouse និង touchscreen input ផងដែរ។

StaticBody2D
------------

Static body គឺជាតួមួយដែលមិនត្រូវបានផ្លាស់ទីដោយម៉ាស៊ីនរូបវិទ្យាទេ។ វាចូលរួម
នៅក្នុងការចាប់យកការប៉ះទង្គិច ប៉ុន្តែមិនផ្លាស់ទីដើម្បីឆ្លើយតបទៅនឹងការប៉ះទង្គិចឡើយ។ ទោះជាយ៉ាងណាក៏ដោយ
វាអាចផ្តល់ចលនា ឬការបង្វិលទៅឱ្យតួដែលប៉ះទង្គិច **ហាក់ដូចជា** វាកំពុងផ្លាស់ទី
ដោយប្រើលក្ខណៈសម្បត្តិ ``constant_linear_velocity`` និង ``constant_angular_velocity`` របស់វា។

Nodes ``StaticBody2D`` ត្រូវបានប្រើជាញឹកញាប់បំផុតសម្រាប់វត្ថុដែលជាផ្នែកមួយនៃបរិស្ថាន
ឬដែលមិនត្រូវការឥរិយាបថថាមវន្តណាមួយឡើយ។

ឧទាហរណ៍ការប្រើប្រាស់សម្រាប់ ``StaticBody2D``៖

-   វេទិកា (រួមទាំងវេទិកាផ្លាស់ទី)
-   ខ្សែក្រវាត់ដឹកជញ្ជូន (Conveyor belts)
-   ជញ្ជាំង និងឧបសគ្គផ្សេងទៀត

RigidBody2D
-----------

នេះគឺជា node ដែលអនុវត្តរូបវិទ្យា 2D ដែលបានធ្វើត្រាប់តាម។ អ្នកមិនគ្រប់គ្រង
:ref:`RigidBody2D <class_RigidBody2D>` ដោយផ្ទាល់ទេ។ ផ្ទុយទៅវិញ អ្នកអនុវត្តកម្លាំង
ទៅលើវា ហើយម៉ាស៊ីនរូបវិទ្យាគណនាចលនាដែលកើតឡើង រួមទាំង
ការប៉ះទង្គិចជាមួយតួផ្សេងទៀត និងការឆ្លើយតបការប៉ះទង្គិច ដូចជាការលោតត្រឡប់
ការបង្វិល ។ល។

អ្នកអាចកែប្រែឥរិយាបថរបស់ rigid body តាមរយៈលក្ខណៈសម្បត្តិដូចជា "Mass",
"Friction", ឬ "Bounce" ដែលអាចត្រូវបានកំណត់នៅក្នុង Inspector។

ឥរិយាបថរបស់តួក៏រងផលប៉ះពាល់ដោយលក្ខណៈសម្បត្តិរបស់ពិភពលោកផងដែរ ដូចដែលបានកំណត់នៅក្នុង
**Project Settings > Physics** ឬដោយការចូលទៅក្នុង :ref:`Area2D <class_Area2D>`
ដែលកំពុងជំនួសលក្ខណៈសម្បត្តិរូបវិទ្យាសកល។

នៅពេល rigid body ឈប់សម្រាក ហើយមិនបានផ្លាស់ទីមួយរយៈ វានឹងចូលទៅដេក (goes to sleep)។
តួដែលកំពុងដេកដើរតួដូច static body ហើយកម្លាំងរបស់វាមិនត្រូវបានគណនាដោយ
ម៉ាស៊ីនរូបវិទ្យាទេ។ តួនឹងភ្ញាក់ឡើងវិញនៅពេលកម្លាំងត្រូវបានអនុវត្ត ដោយសារ
ការប៉ះទង្គិច ឬតាមរយៈកូដ។

ការប្រើប្រាស់ RigidBody2D
~~~~~~~~~~~~~~~~~~~~~~~~~

អត្ថប្រយោជន៍មួយនៃការប្រើ rigid body គឺថាឥរិយាបថជាច្រើនអាចទទួលបាន
"ដោយឥតគិតថ្លៃ" ដោយមិនចាំបាច់សរសេរកូដណាមួយឡើយ។ ឧទាហរណ៍ ប្រសិនបើអ្នកកំពុងបង្កើតហ្គេមបែប
"Angry Birds" ដែលមានប្លុកធ្លាក់ អ្នកគ្រាន់តែត្រូវបង្កើត
RigidBody2Ds ហើយកែសម្រួលលក្ខណៈសម្បត្តិរបស់ពួកវា។ ការដាក់ត្រួតលើគ្នា ការធ្លាក់ និងការលោតត្រឡប់នឹង
ត្រូវបានគណនាដោយស្វ័យប្រវត្តិដោយម៉ាស៊ីនរូបវិទ្យា។

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកពិតជាចង់មានការគ្រប់គ្រងខ្លះលើតួ អ្នកគួរតែប្រុងប្រយ័ត្ន -
ការផ្លាស់ប្តូរ ``position``, ``linear_velocity``, ឬលក្ខណៈសម្បត្តិរូបវិទ្យាផ្សេងទៀត
នៃ rigid body អាចបណ្តាលឱ្យមានឥរិយាបថដែលមិននឹកស្មានដល់។ ប្រសិនបើអ្នកត្រូវការផ្លាស់ប្តូរ
លក្ខណៈសម្បត្តិដែលទាក់ទងនឹងរូបវិទ្យាណាមួយ អ្នកគួរតែប្រើ callback :ref:`_integrate_forces() <class_RigidBody2D_private_method__integrate_forces>`
ជំនួសឱ្យ ``_physics_process()``។ នៅក្នុង callback នេះ អ្នកអាចចូលប្រើ
:ref:`PhysicsDirectBodyState2D <class_PhysicsDirectBodyState2D>` របស់តួ
ដែលអនុញ្ញាតឱ្យផ្លាស់ប្តូរលក្ខណៈសម្បត្តិដោយសុវត្ថិភាព និងធ្វើសមកាលកម្មពួកវាជាមួយ
ម៉ាស៊ីនរូបវិទ្យា។

ឧទាហរណ៍ នេះគឺជាកូដសម្រាប់យានអវកាសបែប "Asteroids"៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends RigidBody2D

    var thrust = Vector2(0, -250)
    var torque = 20000

    func _integrate_forces(state):
        if Input.is_action_pressed("ui_up"):
            state.apply_force(thrust.rotated(rotation))
        else:
            state.apply_force(Vector2())
        var rotation_direction = 0
        if Input.is_action_pressed("ui_right"):
            rotation_direction += 1
        if Input.is_action_pressed("ui_left"):
            rotation_direction -= 1
        state.apply_torque(rotation_direction * torque)

 .. code-tab:: csharp

    using Godot;

    public partial class Spaceship : RigidBody2D
    {
        private Vector2 _thrust = new Vector2(0, -250);
        private float _torque = 20000;

        public override void _IntegrateForces(PhysicsDirectBodyState2D state)
        {
            if (Input.IsActionPressed("ui_up"))
            {
                state.ApplyForce(_thrust.Rotated(Rotation));
            }
            else
            {
                state.ApplyForce(new Vector2());
            }

            var rotationDir = 0;
            if (Input.IsActionPressed("ui_right"))
            {
                rotationDir += 1;
            }
            if (Input.IsActionPressed("ui_left"))
            {
                rotationDir -= 1;
            }
            state.ApplyTorque(rotationDir * _torque);
        }
    }

ចំណាំថាយើងមិនកំពុងកំណត់លក្ខណៈសម្បត្តិ ``linear_velocity`` ឬ ``angular_velocity``
ដោយផ្ទាល់ទេ ប៉ុន្តែផ្ទុយទៅវិញកំពុងអនុវត្តកម្លាំង (``thrust`` និង ``torque``) ទៅលើ
តួ ហើយទុកឱ្យម៉ាស៊ីនរូបវិទ្យាគណនាចលនាដែលកើតឡើង។

.. note:: នៅពេល rigid body ចូលទៅដេក អនុគមន៍ ``_integrate_forces()``
          នឹងមិនត្រូវបានហៅទេ។ ដើម្បីជំនួសឥរិយាបថនេះ អ្នកនឹង
          ត្រូវរក្សាតួឱ្យភ្ញាក់ដោយបង្កើតការប៉ះទង្គិច អនុវត្តកម្លាំង
          ទៅលើវា ឬដោយបិទលក្ខណៈសម្បត្តិ :ref:`can_sleep <class_RigidBody2D_property_can_sleep>`។
          ត្រូវដឹងថាវាអាចមានឥទ្ធិពលអវិជ្ជមានលើដំណើរការ។

ការរាយការណ៍ការប៉ះ (Contact reporting)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

តាមលំនាំដើម rigid bodies មិនតាមដានការប៉ះទេ ព្រោះវាអាច
ត្រូវការអង្គចងចាំយ៉ាងច្រើន ប្រសិនបើមានតួជាច្រើននៅក្នុង scene។ ដើម្បីបើក
ការរាយការណ៍ការប៉ះ សូមកំណត់លក្ខណៈសម្បត្តិ :ref:`max_contacts_reported <class_RigidBody2D_property_max_contacts_reported>`
ទៅតម្លៃមិនមែនសូន្យ។ បន្ទាប់មកការប៉ះអាចទទួលបានតាមរយៈ
:ref:`PhysicsDirectBodyState2D.get_contact_count() <class_PhysicsDirectBodyState2D_method_get_contact_count>`
និងអនុគមន៍ពាក់ព័ន្ធ។

ការត្រួតពិនិត្យការប៉ះតាមរយៈ signals អាចត្រូវបានបើកតាមរយៈលក្ខណៈសម្បត្តិ :ref:`contact_monitor <class_RigidBody2D_property_contact_monitor>`។
សូមមើល :ref:`RigidBody2D <class_RigidBody2D>` សម្រាប់បញ្ជី signals ដែលមាន។

CharacterBody2D
---------------

តួ :ref:`CharacterBody2D <class_CharacterBody2D>` ចាប់យកការប៉ះទង្គិចជាមួយ
តួផ្សេងទៀត ប៉ុន្តែមិនរងផលប៉ះពាល់ដោយលក្ខណៈសម្បត្តិរូបវិទ្យាដូចជាទំនាញ ឬកម្លាំងកកិតទេ។
ផ្ទុយទៅវិញ ពួកវាត្រូវតែត្រូវបានគ្រប់គ្រងដោយអ្នកប្រើប្រាស់តាមរយៈកូដ។ ម៉ាស៊ីនរូបវិទ្យានឹង
មិនផ្លាស់ទី character body ឡើយ។

នៅពេលផ្លាស់ទី character body អ្នកមិនគួរកំណត់ ``position`` របស់វាដោយផ្ទាល់ទេ។
ផ្ទុយទៅវិញ អ្នកប្រើវិធីសាស្ត្រ ``move_and_collide()`` ឬ ``move_and_slide()``។
វិធីសាស្ត្រទាំងនេះផ្លាស់ទីតួតាមបណ្តោយវ៉ិចទ័រដែលបានផ្តល់ឱ្យ ហើយវានឹងឈប់ភ្លាមៗ
ប្រសិនបើការប៉ះទង្គិចត្រូវបានរកឃើញជាមួយតួផ្សេងទៀត។ បន្ទាប់ពីតួបានប៉ះទង្គិច
ការឆ្លើយតបការប៉ះទង្គិចណាមួយត្រូវតែសរសេរកូដដោយដៃ។

ការឆ្លើយតបការប៉ះទង្គិចរបស់តួអង្គ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បន្ទាប់ពីការប៉ះទង្គិច អ្នកប្រហែលជាចង់ឱ្យតួលោតត្រឡប់ រអិលតាមជញ្ជាំង
ឬផ្លាស់ប្តូរលក្ខណៈសម្បត្តិនៃវត្ថុដែលវាបានបុក។ វិធីដែលអ្នកដោះស្រាយការឆ្លើយតបការប៉ះទង្គិច
អាស្រ័យលើវិធីសាស្ត្រណាមួយដែលអ្នកបានប្រើដើម្បីផ្លាស់ទី CharacterBody2D។

:ref:`move_and_collide <class_PhysicsBody2D_method_move_and_collide>`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

នៅពេលប្រើ ``move_and_collide()`` អនុគមន៍ត្រឡប់វត្ថុ
:ref:`KinematicCollision2D <class_KinematicCollision2D>` ដែលមាន
ព័ត៌មានអំពីការប៉ះទង្គិច និងតួដែលប៉ះទង្គិច។ អ្នកអាចប្រើព័ត៌មាននេះ
ដើម្បីកំណត់ការឆ្លើយតប។

ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ស្វែងរកចំណុចនៅក្នុងលំហដែលការប៉ះទង្គិច
បានកើតឡើង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends PhysicsBody2D

    var velocity = Vector2(250, 250)

    func _physics_process(delta):
        var collision_info = move_and_collide(velocity * delta)
        if collision_info:
            var collision_point = collision_info.get_position()

 .. code-tab:: csharp

    using Godot;

    public partial class Body : PhysicsBody2D
    {
        private Vector2 _velocity = new Vector2(250, 250);

        public override void _PhysicsProcess(double delta)
        {
            var collisionInfo = MoveAndCollide(_velocity * (float)delta);
            if (collisionInfo != null)
            {
                var collisionPoint = collisionInfo.GetPosition();
            }
        }
    }

ឬដើម្បីលោតត្រឡប់ពីវត្ថុដែលប៉ះទង្គិច៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends PhysicsBody2D

    var velocity = Vector2(250, 250)

    func _physics_process(delta):
        var collision_info = move_and_collide(velocity * delta)
        if collision_info:
            velocity = velocity.bounce(collision_info.get_normal())

 .. code-tab:: csharp

    using Godot;

    public partial class Body : PhysicsBody2D
    {
        private Vector2 _velocity = new Vector2(250, 250);

        public override void _PhysicsProcess(double delta)
        {
            var collisionInfo = MoveAndCollide(_velocity * (float)delta);
            if (collisionInfo != null)
            {
                _velocity = _velocity.Bounce(collisionInfo.GetNormal());
            }
        }
    }

:ref:`move_and_slide <class_CharacterBody2D_method_move_and_slide>`
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ការរអិលគឺជាការឆ្លើយតបការប៉ះទង្គិចទូទៅមួយ; ស្រមៃមើលអ្នកលេងផ្លាស់ទីតាមជញ្ជាំង
នៅក្នុងហ្គេម top-down ឬរត់ឡើងចុះជម្រាលនៅក្នុង platformer។ ខណៈពេលដែលវា
អាចទៅរួចក្នុងការសរសេរកូដការឆ្លើយតបនេះដោយខ្លួនឯងបន្ទាប់ពីប្រើ ``move_and_collide()``
``move_and_slide()`` ផ្តល់នូវវិធីងាយស្រួលដើម្បីអនុវត្តចលនារអិល
ដោយមិនចាំបាច់សរសេរកូដច្រើនឡើយ។

.. warning:: ``move_and_slide()`` រួមបញ្ចូលជំហានពេលវេលាដោយស្វ័យប្រវត្តិនៅក្នុង
             ការគណនារបស់វា ដូច្នេះអ្នក **មិនគួរ** គុណវ៉ិចទ័រល្បឿន
             នឹង ``delta`` ទេ។ នេះ **មិន** អនុវត្តចំពោះ ``gravity`` ទេ ព្រោះវាជា
             សំទុះ ហើយអាស្រ័យលើពេលវេលា និងត្រូវការគុណនឹង
             ``delta``។

ឧទាហរណ៍ ប្រើកូដខាងក្រោមដើម្បីធ្វើឱ្យតួអង្គអាចដើរតាម
ដី (រួមទាំងជម្រាល) និងលោតនៅពេលឈរលើដី៖

.. tabs::
 .. code-tab:: gdscript GDScript

    extends CharacterBody2D

    var run_speed = 350
    var jump_speed = -1000
    var gravity = 2500

    func get_input():
        velocity.x = 0
        var right = Input.is_action_pressed('ui_right')
        var left = Input.is_action_pressed('ui_left')
        var jump = Input.is_action_just_pressed('ui_select')

        if is_on_floor() and jump:
            velocity.y = jump_speed
        if right:
            velocity.x += run_speed
        if left:
            velocity.x -= run_speed

    func _physics_process(delta):
        velocity.y += gravity * delta
        get_input()
        move_and_slide()

 .. code-tab:: csharp

    using Godot;

    public partial class Body : CharacterBody2D
    {
        private float _runSpeed = 350;
        private float _jumpSpeed = -1000;
        private float _gravity = 2500;

        private void GetInput()
        {
            var velocity = Velocity;
            velocity.X = 0;

            var right = Input.IsActionPressed("ui_right");
            var left = Input.IsActionPressed("ui_left");
            var jump = Input.IsActionPressed("ui_select");

            if (IsOnFloor() && jump)
            {
                velocity.Y = _jumpSpeed;
            }
            if (right)
            {
                velocity.X += _runSpeed;
            }
            if (left)
            {
                velocity.X -= _runSpeed;
            }

            Velocity = velocity;
        }

        public override void _PhysicsProcess(double delta)
        {
            var velocity = Velocity;
            velocity.Y += _gravity * (float)delta;
            Velocity = velocity;
            GetInput();
            MoveAndSlide();
        }
    }


សូមមើល :ref:`doc_kinematic_character_2d` សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីការប្រើប្រាស់ ``move_and_slide()``
រួមទាំងគម្រោង demo ដែលមានកូដលម្អិត។
