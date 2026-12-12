.. _doc_controller_features:

មុខងាររបស់ឧបករណ៍បញ្ជាហ្គេម (Controller features)
=================================================

Godot គាំទ្រមុខងារជាក់លាក់របស់ឧបករណ៍បញ្ជាហ្គេម (controller) ដែលអាចបង្កើនបទពិសោធន៍លេងហ្គេមឱ្យកាន់តែប្រសើរ។ ទំព័រនេះពិពណ៌នាអំពីមុខងារទាំងនេះ របៀបដែលហ្គេមមានស្រាប់បានប្រើប្រាស់ពួកវា និងរបៀបដែលអ្នកអាចចាប់ផ្តើមប្រើប្រាស់ពួកវានៅក្នុង Godot។

.. warning::

    មុខងារឧបករណ៍បញ្ជាទាំងនេះបច្ចុប្បន្នត្រូវបានគាំទ្រតែនៅលើ Windows, macOS, iOS និង Linux ប៉ុណ្ណោះ។

.. warning::

    លុះត្រាតែអ្នកផ្សព្វផ្សាយហ្គេមរបស់អ្នកជាពិសេសថាតម្រូវឱ្យមានឧបករណ៍បញ្ជាជាក់លាក់
    សូមចងចាំថាគ្មានការធានាថាអ្នកលេងនឹងមានឧបករណ៍បញ្ជាដែលមានមុខងារណាមួយឡើយ។

    ជាលទ្ធផល យើងស្នើឱ្យប្រើមុខងារទាំងនេះដើម្បីបង្កើនបទពិសោធន៍លេងហ្គេមសម្រាប់អ្នកលេងដែលឧបករណ៍បញ្ជារបស់ពួកគេគាំទ្រវា ដោយមិនធ្វើឱ្យប៉ះពាល់ដល់អ្នកដែលមិនមានឧបករណ៍បញ្ជាហ្គេមឡើយ។

.. seealso::

    អ្នកអាចសាកល្បងមុខងារកម្រិតខ្ពស់នៃឧបករណ៍បញ្ជារបស់អ្នកនៅក្នុង
    `គម្រោងសាកល្បង Joypads <https://github.com/godotengine/godot-demo-projects/tree/master/misc/joypads>`__។

.. _doc_controller_features_led_color:


ពណ៌ភ្លើង LED (LED color)
-------------------------

ហ្គេមអាចប្រើភ្លើង LED នៅលើឧបករណ៍បញ្ជាមួយចំនួន ដើម្បីបំពេញបន្ថែមការលេងហ្គេមនៅលើអេក្រង់យ៉ាងស្រទន់ ដោយផ្តល់នូវរូបភាពដែលត្រូវគ្នានៅក្នុងដៃរបស់អ្នកលេង។ ខាងក្រោមនេះជាឧទាហរណ៍គួរឱ្យកត់សម្គាល់មួយចំនួន៖

- នៅក្នុងហ្គេម *Hades* ពណ៌នៃភ្លើងត្រូវគ្នានឹងទេវតាដែលអ្នកកំពុងទទួលបានពរជ័យ (boon) ពី។
- នៅក្នុងហ្គេម *Resident Evil 2* ពណ៌នៃភ្លើងបង្ហាញពីសុខភាពរបស់អ្នក (ពណ៌បៃតងសម្រាប់ពេញ ពណ៌លឿងសម្រាប់មធ្យម ពណ៌ក្រហមសម្រាប់ទាប)។
- នៅក្នុងហ្គេម *Star Wars Jedi: Fallen Order* ពណ៌នៃភ្លើងត្រូវគ្នានឹងពណ៌ lightsaber របស់អ្នក។

ប្រើវិធីសាស្ត្រ :ref:`Input.set_joy_light()<class_Input_method_set_joy_light>` ដើម្បីកំណត់ពណ៌នៃភ្លើង LED របស់ឧបករណ៍បញ្ជាដែលបានផ្តល់ឱ្យ។

ដើម្បីកំណត់ថាតើឧបករណ៍បញ្ជាដែលបានផ្តល់ឱ្យគាំទ្រការកំណត់ភ្លើង LED ឬអត់ សូមប្រើវិធីសាស្ត្រ :ref:`Input.has_joy_light()<class_Input_method_has_joy_light>`។ ឧបករណ៍បញ្ជា PlayStation DualShock និង DualSense ត្រូវបានគេស្គាល់ថាគាំទ្រភ្លើង LED។

វិធីសាស្ត្រ ``_process()`` ខាងក្រោមកំណត់ពណ៌ LED ទៅតាមប៊ូតុងដែលកំពុងត្រូវបានចុច ហើយបិទវាប្រសិនបើគ្មានប៊ូតុងណាមួយត្រូវបានចុចទេ៖

.. code-block::

    func _process(_delta):
        var color := Color.BLACK

        if Input.is_joy_button_pressed(0, JOY_BUTTON_A):
            color = Color.BLUE
        elif Input.is_joy_button_pressed(0, JOY_BUTTON_X):
            color = Color.MAGENTA
        elif Input.is_joy_button_pressed(0, JOY_BUTTON_B):
            color = Color.RED
        elif Input.is_joy_button_pressed(0, JOY_BUTTON_Y):
            color = Color.GREEN

        Input.set_joy_light(0, color)


ឧទាហរណ៍ខាងក្រោមផ្លាស់ប្តូរពណ៌ LED យ៉ាងរលូនតាមរយៈពណ៌ចម្រុះក្នុងរង្វិលជុំ៖

.. code-block::

    var hue = 0.0

    func _process(delta):
        var col = Color.from_hsv(hue, 1.0, 1.0)
        Input.set_joy_light(0, col)
        hue += delta * 0.1

ឧទាហរណ៍ខាងក្រោមធ្វើឱ្យភ្លើង LED ភ្លឹបភ្លែតៗពណ៌ក្រហមចំនួនបីដង នៅពេលប៊ូតុងខាងត្បូង (Cross/X នៅលើឧបករណ៍បញ្ជា PlayStation) ត្រូវបានចុច៖

.. code-block::

    var blink_tween: Tween = null

    func _process(_delta):
        var ready_to_blink = not blink_tween or not blink_tween.is_running()
        if Input.is_joy_button_pressed(0, JOY_BUTTON_A) and ready_to_blink:
            do_blink()

    func do_blink():
        if blink_tween:
            blink_tween.kill()

        blink_tween = create_tween()
        blink_tween.tween_callback(func(): Input.set_joy_light(0, Color.RED))
        blink_tween.tween_interval(0.2)
        blink_tween.tween_callback(func(): Input.set_joy_light(0, Color.BLACK))
        blink_tween.tween_interval(0.2)
        blink_tween.set_loops(3)

.. _doc_controller_features_motion_sensors:

ឧបករណ៍ចាប់សញ្ញាចលនា (gyroscope និង accelerometer)
---------------------------------------------------

ជាមួយនឹងការគ្រប់គ្រងចលនា ហ្គេមអាចតាមដានការបង្វិល និងចលនារូបវន្តរបស់ឧបករណ៍បញ្ជា។
នេះអាចត្រូវបានប្រើដើម្បីអនុញ្ញាតឱ្យអ្នកលេងបង្វិលកាមេរ៉ាក្នុងហ្គេមដោយរំកិលឧបករណ៍បញ្ជារបស់ពួកគេ ឬក្រឡុកឧបករណ៍បញ្ជារបស់ពួកគេដើម្បីអនុវត្តសកម្មភាពពិសេសមួយ។

មានម៉ាកឧបករណ៍បញ្ជាជាច្រើនដែលបានបញ្ចូលឧបករណ៍ចាប់សញ្ញា gyroscope និង accelerometer ទៅក្នុងឧបករណ៍បញ្ជាទំនើបរបស់ពួកគេ ដែលម៉ាកធំបំផុតពីរគឺ PlayStation និង Nintendo។
ចំណាំថាឧបករណ៍បញ្ជា Xbox មិនមានឧបករណ៍ចាប់សញ្ញាចលនានៅខាងក្នុងនោះទេ។

ដើម្បីពិនិត្យមើលថាតើឧបករណ៍បញ្ជាដែលបានភ្ជាប់មានឧបករណ៍ចាប់សញ្ញាចលនាឬអត់ សូមប្រើ :ref:`Input.has_joy_motion_sensors()<class_Input_method_has_joy_motion_sensors>`។

ឧបករណ៍ចាប់សញ្ញាចលនាត្រូវបានបិទតាមលំនាំដើម ដើម្បីជៀសវាងការអស់ថ្មឧបករណ៍បញ្ជានៅពេលហ្គេមមិនប្រើមុខងារទាំងនោះ។
ដើម្បីបើកពួកវា សូមហៅ :ref:`Input.set_joy_motion_sensors_enabled()<class_Input_method_set_joy_motion_sensors_enabled>`។

ចំណាំថាអ័ក្សនៃតម្លៃដែលឧបករណ៍ចាប់សញ្ញាចលនារបស់ឧបករណ៍បញ្ជារាយការណ៍ គឺតែងតែធៀបទៅនឹងទិសដៅធម្មជាតិរបស់ឧបករណ៍បញ្ជា។
ខាងក្រោមនេះជារូបភាពនៃការកំណត់អ័ក្សដើម្បីឱ្យកាន់តែច្បាស់៖

.. image:: img/controller_axes.webp

តម្លៃ gyroscope របស់ឧបករណ៍បញ្ជាបង្ហាញពីការបង្វិលជុំវិញអ័ក្សរៀងៗខ្លួន៖

- តម្លៃ X នៃទិន្នន័យ gyroscope បង្ហាញពីការបង្វិលជុំវិញអ័ក្ស X (pitch)។
- តម្លៃ Y នៃទិន្នន័យ gyroscope បង្ហាញពីការបង្វិលជុំវិញអ័ក្ស Y (yaw)។
- តម្លៃ Z នៃទិន្នន័យ gyroscope បង្ហាញពីការបង្វិលជុំវិញអ័ក្ស Z (roll)។

accelerometer របស់ឧបករណ៍បញ្ជានឹងផ្តល់តម្លៃតាមវិធីដូចខាងក្រោមរៀងៗខ្លួន៖

- ចលនាទៅឆ្វេង និងស្តាំ ត្រូវបានរាយការណ៍ជា **+X** និង **-X**។
- ចលនាចុះក្រោម និងឡើងលើ ត្រូវបានរាយការណ៍ជា **+Y** និង **-Y**។
- ចលនាឆ្ងាយពី និងមករកអ្នកប្រើប្រាស់ ត្រូវបានរាយការណ៍ជា **+Z** និង **-Z**។

Gyroscope
~~~~~~~~~

**gyroscope** គឺជាប្រភេទឧបករណ៍ចាប់សញ្ញាដែលចាប់យកការបង្វិលរបស់ឧបករណ៍បញ្ជា។
ខាងក្រោមនេះជាឧទាហរណ៍គួរឱ្យកត់សម្គាល់មួយចំនួននៃការប្រើប្រាស់ gyroscope នៅក្នុងហ្គេម៖

- នៅក្នុងហ្គេម *Helldivers 2*, *Horizon Forbidden West*, *Star Wars: Dark Forces Remaster* និង *Fortnite*
  ការផ្អៀងឧបករណ៍បញ្ជាធ្វើឱ្យកាមេរ៉ាបង្វិលទៅតាមនោះ ("gyro aiming")។
  `វីដេអូនេះដោយ *Daven On The Moon* <https://www.youtube.com/watch?v=Vlfg9yku2hY>`_ បង្ហាញ និងពិភាក្សាអំពី gyro aiming យ៉ាងលម្អិតបន្ថែមទៀត។
- នៅក្នុងហ្គេម *Death Stranding* BB អាចត្រូវបានលួងលោមដោយការបង្វិលឧបករណ៍បញ្ជាថ្នមៗ។

ចំណាំថា មុននឹងប្រើប្រាស់ទិន្នន័យរបស់ gyroscope យើងត្រូវ *ក្រិតខ្នាត* (calibrate) វាជាមុនសិន។
នេះគឺដូចជារបៀបដែលជញ្ជីងថ្លឹងទម្ងន់ត្រូវការការក្រិតខ្នាតដើម្បីប្រាប់វាថាតើ "សូន្យ" គឺជាអ្វី។
ដូចជញ្ជីងថ្លឹងទម្ងន់ដែរ មានតែ gyroscope ដែលបានក្រិតខ្នាតត្រឹមត្រូវប៉ុណ្ណោះទើបផ្តល់ការអានទិន្នន័យបានត្រឹមត្រូវ។
អំឡុងពេលក្រិតខ្នាត អ្នកប្រើប្រាស់ដាក់ឧបករណ៍បញ្ជានៅលើផ្ទៃរាបស្មើមួយ។
បន្ទាប់មក ឧបករណ៍បញ្ជាកំណត់ថាតើតម្លៃអ្វីខ្លះដែល gyroscope របស់វារាយការណ៍នៅពេលដែលវាមិនកម្រើកទាល់តែសោះ ("bias" របស់វា) ហើយប្រើព័ត៌មាននេះដើម្បីធ្វើឱ្យទិន្នន័យបង្វិលរបស់វាកាន់តែត្រឹមត្រូវ។

Godot គាំទ្រវិធីសាស្ត្រពីរយ៉ាងសម្រាប់ការក្រិតខ្នាត gyroscope៖

**ការក្រិតខ្នាតឧបករណ៍ចាប់សញ្ញាដោយស្វ័យប្រវត្តិ (Automatic sensor calibration)**

នៅក្នុង Godot 4.8 និងថ្មីជាងនេះ ការក្រិតខ្នាតឧបករណ៍ចាប់សញ្ញាដោយស្វ័យប្រវត្តិគឺអាចប្រើបាន និងត្រូវបានបើកតាមលំនាំដើម។ នេះលុបបំបាត់តម្រូវការសម្រាប់ជំហានក្រិតខ្នាតដោយដៃ ដែលអ្នកប្រើប្រាស់ត្រូវដាក់ឧបករណ៍បញ្ជានៅលើផ្ទៃរាបស្មើសម្រាប់ការក្រិតខ្នាតដោយដៃ។

ការក្រិតខ្នាតដោយស្វ័យប្រវត្តិមានភាពងាយស្រួល ប៉ុន្តែវាអាចមានភាពជាក់លាក់តិចជាងការក្រិតខ្នាតដោយដៃ ជាពិសេសជាមួយនឹងចលនាយឺតៗ ឬតិចតួច។ ដូច្នេះ ការបិទការក្រិតខ្នាតដោយស្វ័យប្រវត្តិនៅតែជាជម្រើសល្អក្នុងករណីខ្លះ។ ដើម្បីទទួលបានអត្ថប្រយោជន៍ពីវិធីទាំងពីរ អ្នកអាចធ្វើដូចនេះ៖

- បើកការក្រិតខ្នាតដោយស្វ័យប្រវត្តិនៅពេលដែលម៉ឺនុយត្រូវបានបើក។
- បិទការក្រិតខ្នាតដោយស្វ័យប្រវត្តិនៅគ្រប់ពេលវេលាផ្សេងទៀត រួមទាំងអំឡុងពេលលេងហ្គេមធម្មតា ដើម្បីកុំឱ្យវារំខានដល់ការតម្រង់គោលដៅរបស់អ្នកលេងខណៈពេលពួកគេកំពុងតម្រង់។

ការក្រិតខ្នាតដោយស្វ័យប្រវត្តិអាចត្រូវបានបិទឬបើកដោយប្រើ
:ref:`Input.set_joy_motion_sensors_auto_calibration_enabled() <class_Input_method_set_joy_motion_sensors_auto_calibration_enabled>`
ហើយអ្នកអាចពិនិត្យមើលថាតើវាត្រូវបានបើកឬអត់ដោយប្រើ
:ref:`Input.is_joy_motion_sensors_auto_calibration_enabled() <class_Input_method_is_joy_motion_sensors_auto_calibration_enabled>`។

ឧទាហរណ៍ខាងក្រោមបង្វិល object មួយដោយប្រើឧបករណ៍ចាប់សញ្ញា gyroscope របស់ឧបករណ៍បញ្ជា ដោយពឹងផ្អែកលើការក្រិតខ្នាតដោយស្វ័យប្រវត្តិលំនាំដើម។

.. code-block::

    const GYRO_SENSITIVITY = 10.0

    func _ready():
        # In this example, we only use the first connected joypad (ID 0).
        if 0 not in Input.get_connected_joypads():
            return

        if not Input.has_joy_motion_sensors(0):
            return

        # We must enable the motion sensors before using them.
        Input.set_joy_motion_sensors_enabled(0, true)

    func _process(delta):
        move_object(delta)

    func move_object(delta):
        var node: Node3D = ... # Put your object here.

        var gyro := Input.get_joy_gyroscope(0)
        node.rotation.x -= -gyro.y * GYRO_SENSITIVITY * delta  # Use rotation around the Y axis (yaw) here.
        node.rotation.y += -gyro.x * GYRO_SENSITIVITY * delta  # Use rotation around the X axis (pitch) here.

**ការក្រិតខ្នាតឧបករណ៍ចាប់សញ្ញាដោយដៃ (Manual sensor calibration)**

ឧទាហរណ៍ខាងក្រោមបង្វិល object មួយដោយប្រើឧបករណ៍ចាប់សញ្ញា gyroscope របស់ឧបករណ៍បញ្ជា ដោយមានការគាំទ្រសម្រាប់ការក្រិតខ្នាតដោយដៃ។
អ្នកក៏អាចចូលមើលឧទាហរណ៍នេះដោយមើលឯកសារ
:ref:`Input.start_joy_motion_sensors_calibration() <class_Input_method_start_joy_motion_sensors_calibration>`។

.. code-block::

    const GYRO_SENSITIVITY = 10.0

    func _ready():
        # In this example, we only use the first connected joypad (ID 0).
        if 0 not in Input.get_connected_joypads():
            return

        if not Input.has_joy_motion_sensors(0):
            return

        # We must enable the motion sensors before using them.
        Input.set_joy_motion_sensors_enabled(0, true)

        # (Tell the users here that they need to put their joypads on a flat surface and wait for confirmation.)

        # Start the calibration process.
        calibrate_motion()

    func _process(delta):
        # Only move the object if the joypad motion sensors are calibrated.
        if Input.is_joy_motion_sensors_calibrated(0):
            move_object(delta)

    func calibrate_motion():
        Input.start_joy_motion_sensors_calibration(0)

        # Wait for some time.
        await get_tree().create_timer(1.0).timeout

        Input.stop_joy_motion_sensors_calibration(0)
        # The joypad is now calibrated.

    func move_object(delta):
        var node: Node3D = ... # Put your object here.

        var gyro := Input.get_joy_gyroscope(0)
        node.rotation.x -= -gyro.y * GYRO_SENSITIVITY * delta  # Use rotation around the Y axis (yaw) here.
        node.rotation.y += -gyro.x * GYRO_SENSITIVITY * delta  # Use rotation around the X axis (pitch) here.

មុននឹងប្រើប្រាស់ទិន្នន័យរបស់ gyroscope ដំបូងយើងក្រិតខ្នាតវាដោយហៅ
:ref:`Input.start_joy_motion_sensors_calibration() <class_Input_method_start_joy_motion_sensors_calibration>`
និង :ref:`Input.stop_joy_motion_sensors_calibration() <class_Input_method_stop_joy_motion_sensors_calibration>`។

សូមមើល `អត្ថបទនៅលើ GyroWiki <http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse>`__
សម្រាប់ព័ត៌មានអំពីរបៀបប្រើការបញ្ចូល gyroscope ជាម៉ៅស៍។

បន្ទាប់ពី gyroscope របស់ឧបករណ៍បញ្ជាត្រូវបានបើក និងក្រិតខ្នាតត្រឹមត្រូវហើយ អ្នកអាចអានតម្លៃដែលវារាយការណ៍ដោយប្រើ :ref:`Input.get_joy_gyroscope()<class_Input_method_get_joy_gyroscope>`។

Accelerometer
~~~~~~~~~~~~~

.. warning::

    កុំប្រើទិន្នន័យ accelerometer ដើម្បីស្វែងរកទីតាំងរបស់ឧបករណ៍បញ្ជានៅក្នុងលំហ 3D;
    ជាទូទៅ accelerometer មិនមានភាពជាក់លាក់គ្រប់គ្រាន់សម្រាប់រឿងនេះទេ។

**accelerometer** គឺជាប្រភេទឧបករណ៍ចាប់សញ្ញាដែលចាប់យកសំទុះរបស់ឧបករណ៍បញ្ជាគិតជា m/s²។
ឧទាហរណ៍ វាអាចចាប់សញ្ញាថាតើអ្នកលេងលើកឧបករណ៍បញ្ជារបស់ពួកគេឡើងលឿន ផ្លាស់ទីវាទៅចំហៀង ឬក្រឡុកវាឬអត់។

សំទុះដែល accelerometer ចាប់យករួមបញ្ចូលទំនាញផែនដីតាមលំនាំដើម។
ដើម្បីទទួលបាន *តែ* សំទុះដែលផ្តល់ដោយអ្នកប្រើប្រាស់ សូមដកទំនាញផែនដីចេញពីសំទុះដែលចាប់បាន៖

.. code-block::

    Input.get_joy_accelerometer(device) - Input.get_joy_gravity(device)

ដោយសាររបៀបដែល accelerometer ដំណើរការតាមរូបវិទ្យា បន្ទាប់ពីចលនាក្នុងទិសដៅមួយឈប់ ពួកវានឹងរាយការណ៍ភ្លាមៗអំពីចលនាក្នុងទិសដៅផ្ទុយ។
បន្ទាប់ពីចាប់បានចលនាក្នុងទិសដៅមួយ អ្នកប្រហែលជាចង់មិនអើពើការអានបន្ថែមទៀតក្នុងរយៈពេលខ្លីមួយ ដើម្បីជៀសវាងការចាប់យកចលនាផ្ទុយនេះ។

ឧទាហរណ៍ខាងក្រោមបោះពុម្ពចលនាឧបករណ៍បញ្ជានៅពេលដែលវាត្រូវបានផ្លាស់ទីយ៉ាងលឿនដោយប្រើ accelerometer របស់វា។
ប្រសិនបើកម្រិតរសើប (sensitivity) មិនសូវត្រូវចិត្តអ្នកទេ អ្នកអាចកែសម្រួលថេរ ``THRESHOLD`` ឬអ្នកអាចជំនួសវាដោយប្រើតម្លៃផ្សេងនៅក្នុងកូដខាងក្រោម។

.. code-block::

    var detect_accelerometer = true

    # Change to make the game detect movement at different thresholds.
    # With a lower value, smaller movements will be detected, and with a
    # larger value, only big movements will be detected.
    const THRESHOLD = 10.0

    func _ready():
        # In this example, we only use the first connected joypad (ID 0).
        if 0 not in Input.get_connected_joypads():
            return

        if not Input.has_joy_motion_sensors(0):
            return

        # We must enable the motion sensors before using them.
        Input.set_joy_motion_sensors_enabled(0, true)

    func _process(delta):
        if Input.has_joy_motion_sensors(0):
            accelerometer_example()

    func accelerometer_example():
        if not detect_accelerometer:
            return

        var acceleration = Input.get_joy_accelerometer(0) - Input.get_joy_gravity(0)
        if acceleration.length() > THRESHOLD:
            if acceleration.x > THRESHOLD:
                print("Moved left")
            elif acceleration.x < -THRESHOLD:
                print("Moved right")
            if acceleration.y < -THRESHOLD:
                print("Moved up")
            elif acceleration.y > THRESHOLD:
                print("Moved down")
            if acceleration.z < -THRESHOLD:
                print("Moved closer to the player")
            elif acceleration.z > THRESHOLD:
                print("Moved away from the player")

            # After detecting movement in one direction, the accelerometer sensor
            # will briefly report movement in the opposite direction, even though the controller only moved once.
            # So we need to ignore these reported values for a short amount of time.
            detect_accelerometer = false
            await get_tree().create_timer(0.5, false).timeout
            detect_accelerometer = true

.. _doc_controller_features_touchpad:

បន្ទះប៉ះ (Touchpad)
-------------------

ហ្គេមអាចប្រើបន្ទះប៉ះ (touchpad) នៅលើឧបករណ៍បញ្ជាមួយចំនួនដើម្បីផ្តល់វិធីបន្ថែមក្នុងការធ្វើអន្តរកម្មជាមួយហ្គេម។ នេះត្រូវបានប្រើជាចម្បងសម្រាប់ការរុករកម៉ឺនុយ ការគ្រប់គ្រងទស្សន៍ទ្រនិចក្នុងហ្គេម ឬការធ្វើអន្តរកម្មជាមួយផែនទី។

ខាងក្រោមនេះជាឧទាហរណ៍គួរឱ្យកត់សម្គាល់មួយចំនួននៃការប្រើប្រាស់ touchpad នៅក្នុងហ្គេម៖

- នៅក្នុងហ្គេម *Deep Rock Galactic* touchpad អាចត្រូវបានអូសក្នុងទិសដៅផ្សេងៗដើម្បីប្តូរអាវុធ/ឧបករណ៍។ អ្នកក៏អាចប្រើវាដើម្បីបង្វិលផែនទី 3D ផងដែរ។
- នៅក្នុងហ្គេម *Final Fantasy XIV* touchpad អាចត្រូវបានប្រើជាបន្ទះម៉ៅស៍ (mouse pad)។

បន្ទះប៉ះអាចគាំទ្រការបញ្ចូលប៉ះច្រើនចំណុច (multitouch) ដោយចំនួនចំណុចប៉ះអតិបរមាក្នុងពេលដំណាលគ្នាប្រែប្រួលអាស្រ័យលើឧបករណ៍បញ្ជា។ ឧបករណ៍បញ្ជាមួយចំនួនក៏អាចមានបន្ទះប៉ះច្រើនផងដែរ។ ឧទាហរណ៍ DualShock 4, DualSense និង DualSense Edge ទាំងអស់សុទ្ធតែគាំទ្រការរាយការណ៍ចំណុចប៉ះ ២ ក្នុងពេលដំណាលគ្នា ដែលអនុញ្ញាតឱ្យបង្កើតកាយវិការអូស/ច្បិចម្រាមដៃពីរ។ Steam Controller (2026) មានបន្ទះប៉ះពីរ ប៉ុន្តែមានតែម្រាមដៃមួយប៉ុណ្ណោះដែលត្រូវបានរាយការណ៍សម្រាប់បន្ទះប៉ះនីមួយៗ (ម្រាមដៃបន្ថែមនឹងគិតមធ្យមភាគទីតាំងប៉ះ)។

ការចុចបន្ទះប៉ះផ្ញើព្រឹត្តិការណ៍ចុចប៊ូតុងស្តង់ដារ ដែលត្រូវបានស្គាល់ថាជា :ref:`JOY_BUTTON_TOUCHPAD <class_@GlobalScope_constant_JOY_BUTTON_TOUCHPAD>`។
នៅក្នុងហ្គេម ការចុចបន្ទះប៉ះជាទូទៅត្រូវបានប្រើដើម្បីបើក/បិទម៉ឺនុយផែនទី។

ប្រើវិធីសាស្ត្រ :ref:`Input.get_joy_num_touchpads() <class_Input_method_get_joy_num_touchpads>` ដើម្បីរកមើលថាតើការបញ្ចូលបន្ទះប៉ះត្រូវបានគាំទ្រដោយឧបករណ៍បញ្ជាឬអត់។ ប្រសិនបើគាំទ្រ ចំនួនដែលបានរាយការណ៍នឹងធំជាង ``0``។

ដើម្បីទទួលបានទីតាំងនៃការចុចបន្ទះប៉ះ សូមប្រើ
:ref:`Input.get_joy_touchpad_finger_position() <class_Input_method_get_joy_touchpad_finger_position>`
ជាមួយនឹងលេខសម្គាល់ម្រាមដៃ (finger IDs) ដែលត្រឡប់ដោយ
:ref:`Input.get_joy_touchpad_fingers() <class_Input_method_get_joy_touchpad_fingers>`។
កូអរដោនេត្រូវបានផ្តល់ឱ្យក្នុងលំហ normalized ដោយ ``(0, 0)`` តំណាងឱ្យជ្រុងខាងលើឆ្វេង និង ``(1, 1)`` តំណាងឱ្យជ្រុងខាងក្រោមស្តាំនៃបន្ទះប៉ះ។ ប្រសិនបើលេខសម្គាល់បន្ទះប៉ះ ឬម្រាមដៃមិនត្រឹមត្រូវត្រូវបានប្រើ វិធីសាស្ត្រនឹងត្រឡប់តម្លៃ ``(-1, -1)``។
សូមចងចាំថា បន្ទះប៉ះជាទូទៅមិនមានសមាមាត្ររាងការ៉េទេ ដូច្នេះត្រូវប្រាកដថាគិតគូរពីចំណុចនេះនៅពេលបកស្រាយកូអរដោនេបន្ទះប៉ះ។

បន្ទះប៉ះមួយចំនួនក៏អាចត្រឡប់សម្ពាធដែលសង្កត់ដោយម្រាមដៃនីមួយៗផងដែរ ដោយប្រើ
:ref:`Input.get_joy_touchpad_finger_pressure() <class_Input_method_get_joy_touchpad_finger_pressure>`។
Steam Controller (2026) គាំទ្រការរាយការណ៍សម្ពាធបន្ទះប៉ះ ប៉ុន្តែ DualShock 4, DualSense និង DualSense Edge មិនគាំទ្រការរាយការណ៍សម្ពាធបន្ទះប៉ះទេ (វានឹងត្រូវបានរាយការណ៍ជានិច្ចថា ``1.0``)។

កូដឧទាហរណ៍នេះប្តូរទំហំ sprite មួយទៅតាមកាយវិការច្បិចម្រាមដៃពីរដែលធ្វើឡើងនៅលើបន្ទះប៉ះ៖

.. code-block::

    @onready var sprite = $Sprite

    var last_distance = 0.0

    func _process(delta):
        # We only use joypad 0 in this example and it needs to have at least one touchpad.
        if 0 not in Input.get_connected_joypads() or Input.get_joy_num_touchpads(0) == 0:
            return

        # Get the current fingers on the touchpad.
        var fingers = Input.get_joy_touchpad_fingers(0)

        # If both fingers are on the touchpad, calculate the size difference since the last frame.
        if 0 in fingers and 1 in fingers:
            var pos1 = Input.get_joy_touchpad_finger_position(0, 0)
            var pos2 = Input.get_joy_touchpad_finger_position(0, 1)
            var distance = pos1.distance_to(pos2)
            if last_distance != 0.0:
                var size_multiplier = distance / last_distance
                sprite.scale *= size_multiplier
            last_distance = distance
        else:
            # Otherwise, don't check the distance, since we can't calculate it from no fingers or just one finger.
            last_distance = 0.0

.. note::

    នៅលើប្រព័ន្ធប្រតិបត្តិការមួយចំនួន ការប្រើប្រាស់បន្ទះប៉ះក៏នឹងផ្លាស់ទីទស្សន៍ទ្រនិចម៉ៅស៍របស់ប្រព័ន្ធដោយស្វ័យប្រវត្តិផងដែរ ហើយការចុចបន្ទះប៉ះនឹងផ្ញើការចុចប៊ូតុងម៉ៅស៍ខាងឆ្វេង។

    ឥរិយាបថនេះមិនអាចត្រូវបានគ្រប់គ្រងដោយ Godot ទេ ហើយអាចនាំឱ្យទស្សន៍ទ្រនិចម៉ៅស៍ចាកចេញពីបង្អួចហ្គេមនៅពេលលេងក្នុងម៉ូដបង្អួច (windowed mode)។ បញ្ហានេះអាចដោះស្រាយបានដោយកំណត់ម៉ូដម៉ៅស៍ទៅជា :ref:`Input.MOUSE_MODE_CAPTURED <class_Input_constant_MOUSE_MODE_CAPTURED>`
    ឬ :ref:`Input.MOUSE_MODE_CONFINED_HIDDEN <class_Input_constant_MOUSE_MODE_CONFINED_HIDDEN>`
    ដើម្បីកុំឱ្យការចុចបន្ទះប៉ះបណ្តាលឱ្យបង្អួចហ្គេមបាត់បង់ការផ្តោតអារម្មណ៍ដោយចៃដន្យ។
