.. _doc_controllers_gamepads_joysticks:

ឧបករណ៍បញ្ជាហ្គេម Gamepad និង Joystick
======================================

Godot គាំទ្រម៉ូដែលឧបករណ៍បញ្ជាហ្គេម (controller) រាប់រយប្រភេទដោយស្វ័យប្រវត្តិ។
ឧបករណ៍បញ្ជាត្រូវបានគាំទ្រនៅលើ Windows, macOS, Linux, Android, iOS និង Web។

.. note::

    ចាប់តាំងពី Godot 4.5 មក ម៉ាស៊ីនហ្គេម (engine) ពឹងផ្អែកលើ `SDL 3 <https://www.libsdl.org/index.php>`__
    សម្រាប់ការគាំទ្រឧបករណ៍បញ្ជានៅលើ Windows, macOS និង Linux។ នេះមានន័យថាបញ្ជីឧបករណ៍បញ្ជាដែលគាំទ្រ និងឥរិយាបថរបស់វា គួរតែត្រូវគ្នាស្ទើរតែទាំងស្រុងទៅនឹងអ្វីដែលមាននៅក្នុងហ្គេម និងម៉ាស៊ីនហ្គេមផ្សេងទៀតដែលប្រើប្រាស់ SDL 3។ ចំណាំថា SDL ត្រូវបានប្រើសម្រាប់តែការបញ្ចូលប៉ុណ្ណោះ មិនមែនសម្រាប់ការបង្ហាញបង្អួច ឬសំឡេងទេ។

    មុន Godot 4.5 ម៉ាស៊ីនហ្គេមបានប្រើកូដគាំទ្រឧបករណ៍បញ្ជាផ្ទាល់ខ្លួនរបស់វា។
    នេះអាចបណ្តាលឱ្យឧបករណ៍បញ្ជាមួយចំនួនដំណើរការមិនត្រឹមត្រូវ។
    កូដផ្ទាល់ខ្លួននេះនៅតែត្រូវបានប្រើដើម្បីគាំទ្រឧបករណ៍បញ្ជានៅលើ Android និង Web
    ដូច្នេះវាអាចបណ្តាលឱ្យមានបញ្ហាកើតឡើងតែនៅលើវេទិកាទាំងនោះប៉ុណ្ណោះ។

ចំណាំថា ឧបករណ៍ឯកទេសបន្ថែមទៀតដូចជា ចង្កូតឡាន (steering wheels) ឈ្នាន់ជើង (rudder pedals) និង
`HOTAS <https://en.wikipedia.org/wiki/HOTAS>`__ មិនសូវត្រូវបានសាកល្បងទេ ហើយប្រហែលជាមិនដំណើរការដូចការរំពឹងទុកជានិច្ចឡើយ។ ការបដិសេធ force feedback សម្រាប់ឧបករណ៍ទាំងនោះក៏មិនទាន់ត្រូវបានអនុវត្តនៅឡើយដែរ។ ប្រសិនបើអ្នកមានឧបករណ៍ទាំងនោះមួយ សូមកុំស្ទាក់ស្ទើរក្នុងការ
`រាយការណ៍កំហុសនៅលើ GitHub <https://github.com/godotengine/godot/blob/master/CONTRIBUTING.md#reporting-bugs>`__។

នៅក្នុងមគ្គុទ្ទេសក៍នេះ អ្នកនឹងរៀន៖

- **របៀបសរសេរតក្កវិជ្ជាបញ្ចូលរបស់អ្នកដើម្បីគាំទ្រទាំងការបញ្ចូលពីក្តារចុច និងឧបករណ៍បញ្ជាហ្គេម។**
- **របៀបដែលឧបករណ៍បញ្ជាហ្គេមអាចមានឥរិយាបថខុសពីការបញ្ចូលពីក្តារចុច/ម៉ៅស៍។**
- **ការដោះស្រាយបញ្ហាជាមួយឧបករណ៍បញ្ជាហ្គេមនៅក្នុង Godot។**

.. seealso::

    អ្នកអាចសាកល្បងឧបករណ៍បញ្ជាហ្គេមរបស់អ្នកនៅក្នុង
    `គម្រោងសាកល្បង Joypads <https://github.com/godotengine/godot-demo-projects/tree/master/misc/joypads>`__។

ការគាំទ្រការបញ្ចូលជាសកល (Supporting universal input)
-----------------------------------------------------

សូមអរគុណដល់ប្រព័ន្ធសកម្មភាពបញ្ចូល (input action system) របស់ Godot ដែលធ្វើឱ្យវាអាចគាំទ្រទាំងការបញ្ចូលពីក្តារចុច និងឧបករណ៍បញ្ជាហ្គេម ដោយមិនចាំបាច់សរសេរផ្លូវកូដដាច់ដោយឡែកពីគ្នាឡើយ។
ជំនួសឱ្យការកំណត់គ្រាប់ចុច ឬប៊ូតុងឧបករណ៍បញ្ជាដោយផ្ទាល់នៅក្នុងស្គ្រីបរបស់អ្នក អ្នកគួរតែបង្កើត *សកម្មភាពបញ្ចូល* (input actions) នៅក្នុង Project Settings ដែលបន្ទាប់មកនឹងយោងទៅលើការបញ្ចូលគ្រាប់ចុច និងឧបករណ៍បញ្ជាដែលបានកំណត់។

សកម្មភាពបញ្ចូលត្រូវបានពន្យល់យ៉ាងលម្អិតនៅលើទំព័រ :ref:`doc_inputevent`។

.. note::

    ខុសពីការបញ្ចូលពីក្តារចុច ការគាំទ្រទាំងការបញ្ចូលពីម៉ៅស៍ និងឧបករណ៍បញ្ជាហ្គេមសម្រាប់សកម្មភាពមួយ (ដូចជាការមើលជុំវិញនៅក្នុងហ្គេមបាញ់ប្រហារមនុស្សទីមួយ) នឹងតម្រូវឱ្យមានផ្លូវកូដខុសៗគ្នា ព្រោះទាំងនេះត្រូវតែដោះស្រាយដោយឡែកពីគ្នា។

តើខ្ញុំគួរប្រើវិធីសាស្ត្រ Input singleton មួយណា?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មានវិធី ៣ យ៉ាងដើម្បីទទួលបានការបញ្ចូលតាមបែបអាណាឡូក (analog-aware)៖

- នៅពេលអ្នកមានអ័ក្សពីរ (ដូចជាចលនា joystick ឬ WASD) ហើយចង់ឱ្យអ័ក្សទាំងពីរដំណើរការជាការបញ្ចូលតែមួយ សូមប្រើ ``Input.get_vector()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # `velocity` will be a Vector2 between `Vector2(-1.0, -1.0)` and `Vector2(1.0, 1.0)`.
    # This handles deadzone in a correct way for most use cases.
    # The resulting deadzone will have a circular shape as it generally should.
    var velocity = Input.get_vector("move_left", "move_right", "move_forward", "move_back")

    # The line below is similar to `get_vector()`, except that it handles
    # the deadzone in a less optimal way. The resulting deadzone will have
    # a square-ish shape when it should ideally have a circular shape.
    var velocity = Vector2(
            Input.get_action_strength("move_right") - Input.get_action_strength("move_left"),
            Input.get_action_strength("move_back") - Input.get_action_strength("move_forward")
    ).limit_length(1.0)

 .. code-tab:: csharp

    // `velocity` will be a Vector2 between `Vector2(-1.0, -1.0)` and `Vector2(1.0, 1.0)`.
    // This handles deadzone in a correct way for most use cases.
    // The resulting deadzone will have a circular shape as it generally should.
    Vector2 velocity = Input.GetVector("move_left", "move_right", "move_forward", "move_back");

    // The line below is similar to `get_vector()`, except that it handles
    // the deadzone in a less optimal way. The resulting deadzone will have
    // a square-ish shape when it should ideally have a circular shape.
    Vector2 velocity = new Vector2(
            Input.GetActionStrength("move_right") - Input.GetActionStrength("move_left"),
            Input.GetActionStrength("move_back") - Input.GetActionStrength("move_forward")
    ).LimitLength(1.0);

- នៅពេលអ្នកមានអ័ក្សមួយដែលអាចទៅបានទាំងសងខាង (ដូចជាដងបង្កើនល្បឿននៅលើ flight stick) ឬនៅពេលអ្នកចង់គ្រប់គ្រងអ័ក្សដាច់ដោយឡែកពីគ្នារៀងៗខ្លួន សូមប្រើ ``Input.get_axis()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # `walk` will be a floating-point number between `-1.0` and `1.0`.
    var walk = Input.get_axis("move_left", "move_right")

    # The line above is a shorter form of:
    var walk = Input.get_action_strength("move_right") - Input.get_action_strength("move_left")

 .. code-tab:: csharp

    // `walk` will be a floating-point number between `-1.0` and `1.0`.
    float walk = Input.GetAxis("move_left", "move_right");

    // The line above is a shorter form of:
    float walk = Input.GetActionStrength("move_right") - Input.GetActionStrength("move_left");

- សម្រាប់ប្រភេទផ្សេងទៀតនៃការបញ្ចូលអាណាឡូក ដូចជាការគ្រប់គ្រងប៊ូតុងកេះ (trigger) ឬការគ្រប់គ្រងទិសដៅតែមួយក្នុងពេលតែមួយ សូមប្រើ ``Input.get_action_strength()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # `strength` will be a floating-point number between `0.0` and `1.0`.
    var strength = Input.get_action_strength("accelerate")

 .. code-tab:: csharp

    // `strength` will be a floating-point number between `0.0` and `1.0`.
    float strength = Input.GetActionStrength("accelerate");

សម្រាប់ការបញ្ចូលឌីជីថល/ប៊ូលីនដែលមិនមែនជាអាណាឡូក (មានតែតម្លៃ "បានចុច" ឬ "មិនបានចុច") ដូចជាប៊ូតុងឧបករណ៍បញ្ជាហ្គេម ប៊ូតុងម៉ៅស៍ ឬគ្រាប់ចុចក្តារចុច សូមប្រើ ``Input.is_action_pressed()``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # `jumping` will be a boolean with a value of `true` or `false`.
    var jumping = Input.is_action_pressed("jump")

 .. code-tab:: csharp

    // `jumping` will be a boolean with a value of `true` or `false`.
    bool jumping = Input.IsActionPressed("jump");

.. note::

    ប្រសិនបើអ្នកត្រូវដឹងថាតើការបញ្ចូលមួយ *ទើបតែ* ត្រូវបានចុចនៅក្នុងហ្វ្រេមមុនឬអត់ សូមប្រើ ``Input.is_action_just_pressed()`` ជំនួសឱ្យ ``Input.is_action_pressed()``។ ខុសពី ``Input.is_action_pressed()`` ដែលត្រឡប់តម្លៃ ``true`` ដរាបណាការបញ្ចូលត្រូវបានចុចឱ្យជាប់ ``Input.is_action_just_pressed()`` នឹងត្រឡប់តម្លៃ ``true`` សម្រាប់តែមួយហ្វ្រេមប៉ុណ្ណោះ បន្ទាប់ពីប៊ូតុងត្រូវបានចុច។

រំញ័រ (Vibration)
------------------

រំញ័រ (ត្រូវបានគេហៅផងដែរថា *haptic feedback*) អាចត្រូវបានប្រើដើម្បីបង្កើនអារម្មណ៍នៃការលេងហ្គេម។ ឧទាហរណ៍ នៅក្នុងហ្គេមប្រណាំងឡាន អ្នកអាចបង្ហាញពីផ្ទៃផ្លូវដែលឡានកំពុងបើកបរតាមរយៈរំញ័រ ឬបង្កើតរំញ័រភ្លាមៗនៅពេលបុក។

ប្រើវិធីសាស្ត្រ :ref:`start_joy_vibration<class_Input_method_start_joy_vibration>` របស់ Input singleton ដើម្បីចាប់ផ្តើមញ័រ gamepad។ ប្រើ :ref:`stop_joy_vibration<class_Input_method_stop_joy_vibration>` ដើម្បីបញ្ឈប់រំញ័រមុនពេលកំណត់ (មានប្រយោជន៍ប្រសិនបើមិនមានរយៈពេលត្រូវបានកំណត់នៅពេលចាប់ផ្តើម)។

នៅលើឧបករណ៍ចល័ត អ្នកក៏អាចប្រើ :ref:`vibrate_handheld<class_Input_method_vibrate_handheld>` ដើម្បីញ័រឧបករណ៍ដោយផ្ទាល់ផងដែរ (ដោយឯករាជ្យពី gamepad)។ នៅលើ Android នេះតម្រូវឱ្យបើកសិទ្ធិ ``VIBRATE`` នៅក្នុងការកំណត់ Android export preset មុនពេលនាំចេញគម្រោង។

.. note::

   រំញ័រអាចបង្កភាពមិនស្រួលសម្រាប់អ្នកលេងមួយចំនួន។ សូមប្រាកដថាអ្នកផ្តល់ជូនរបាររំកិល (slider) នៅក្នុងហ្គេម ដើម្បីបិទរំញ័រ ឬកាត់បន្ថយកម្រិតខ្លាំងរបស់វា។

ភាពខុសគ្នារវាងការបញ្ចូលក្តារចុច/ម៉ៅស៍ និងឧបករណ៍បញ្ជាហ្គេម
--------------------------------------------------------------

ប្រសិនបើអ្នកធ្លាប់ប្រើការគ្រប់គ្រងការបញ្ចូលក្តារចុច និងម៉ៅស៍ អ្នកប្រហែលជាភ្ញាក់ផ្អើលនឹងរបៀបដែលឧបករណ៍បញ្ជាហ្គេមដោះស្រាយស្ថានភាពជាក់លាក់មួយចំនួន។

តំបន់ងាប់ (Dead zone)
~~~~~~~~~~~~~~~~~~~~~~

ខុសពីក្តារចុច និងម៉ៅស៍ ឧបករណ៍បញ្ជាហ្គេមផ្តល់នូវអ័ក្សដែលមានការបញ្ចូល *អាណាឡូក*។ គុណសម្បត្តិនៃការបញ្ចូលអាណាឡូក គឺវាផ្តល់ភាពបត់បែនបន្ថែមសម្រាប់សកម្មភាព។
ខុសពីការបញ្ចូលឌីជីថលដែលអាចផ្តល់បានតែកម្លាំង ``0.0`` និង ``1.0`` ការបញ្ចូលអាណាឡូកអាចផ្តល់កម្លាំង *ណាមួយ* ចន្លោះពី ``0.0`` ដល់ ``1.0``។ គុណវិបត្តិគឺថា បើគ្មានប្រព័ន្ធ deadzone ទេ កម្លាំងនៃអ័ក្សអាណាឡូកនឹងមិនដែលស្មើ ``0.0`` ឡើយ ដោយសាររបៀបដែលឧបករណ៍បញ្ជាត្រូវបានផលិតឡើង។ ជំនួសមកវិញ វានឹងនៅសេសសល់តម្លៃទាបមួយដូចជា ``0.062``។ បាតុភូតនេះត្រូវបានគេស្គាល់ថាជា *drifting* ហើយអាចកត់សម្គាល់ឃើញកាន់តែច្បាស់នៅលើឧបករណ៍បញ្ជាចាស់ ឬមានបញ្ហា។

ចូរយើងយកហ្គេមប្រណាំងឡានជាឧទាហរណ៍ជាក់ស្តែង។ សូមអរគុណដល់ការបញ្ចូលអាណាឡូក យើងអាចបង្វែរចង្កូតឡានយឺតៗទៅទិសដៅមួយឬទិសដៅផ្សេងទៀត។ ទោះជាយ៉ាងណាក៏ដោយ បើគ្មានប្រព័ន្ធ deadzone ទេ ឡាននឹងបង្វែរចង្កូតដោយខ្លួនឯងយឺតៗ ទោះបីជាអ្នកលេងមិនបានប៉ះ joystick ក៏ដោយ។ នេះគឺដោយសារតែកម្លាំងអ័ក្សទិសដៅនឹងមិនស្មើ ``0.0`` នៅពេលដែលយើងរំពឹងថាវាស្មើនោះទេ។ ដោយសារយើងមិនចង់ឱ្យឡានរបស់យើងបើកបត់ដោយខ្លួនឯងក្នុងករណីនេះ យើងកំណត់តម្លៃ "dead zone" ស្មើ ``0.2`` ដែលនឹងមិនអើពើរាល់ការបញ្ចូលទាំងឡាយណាដែលមានកម្លាំងទាបជាង ``0.2``។ តម្លៃ dead zone ដ៏ល្អបំផុតគឺខ្ពស់ល្មមដើម្បីមិនអើពើការបញ្ចូលដែលបង្កឡើងដោយ joystick drifting ប៉ុន្តែទាបល្មមដើម្បីកុំឱ្យរំលងការបញ្ចូលពិតប្រាកដពីអ្នកលេង។

Godot មានប្រព័ន្ធ deadzone ភ្ជាប់មកជាមួយស្រេចដើម្បីដោះស្រាយបញ្ហានេះ។ តម្លៃលំនាំដើមគឺ ``0.5`` ប៉ុន្តែអ្នកអាចកែសម្រួលវាសម្រាប់សកម្មភាពនីមួយៗនៅក្នុងផ្ទាំង Input Map នៃ Project Settings។ សម្រាប់ ``Input.get_vector()`` deadzone អាចត្រូវបានកំណត់ជាប៉ារ៉ាម៉ែត្រទី ៥ តាមជម្រើស។ ប្រសិនបើមិនបានកំណត់ទេ វានឹងគណនាតម្លៃ deadzone មធ្យមពីសកម្មភាពទាំងអស់នៅក្នុងវ៉ិចទ័រ។

ព្រឹត្តិការណ៍ "Echo"
~~~~~~~~~~~~~~~~~~~~

ខុសពីការបញ្ចូលពីក្តារចុច ការចុចប៊ូតុងឧបករណ៍បញ្ជាហ្គេមឱ្យជាប់ ដូចជាទិសដៅ D-pad នឹង **មិន** បង្កើតព្រឹត្តិការណ៍បញ្ចូលដដែលៗតាមចន្លោះពេលកំណត់ (ដែលគេស្គាល់ផងដែរថាជាព្រឹត្តិការណ៍ "echo") ឡើយ។ នេះគឺដោយសារតែប្រព័ន្ធប្រតិបត្តិការមិនដែលផ្ញើព្រឹត្តិការណ៍ "echo" សម្រាប់ការបញ្ចូលឧបករណ៍បញ្ជាហ្គេមតាំងពីដំបូងមកម្ល៉េះ។

ប្រសិនបើអ្នកចង់ឱ្យប៊ូតុងឧបករណ៍បញ្ជាហ្គេមផ្ញើព្រឹត្តិការណ៍ echo អ្នកនឹងត្រូវបង្កើត object :ref:`class_InputEvent` ដោយកូដ ហើយបកស្រាយវាដោយប្រើ
:ref:`Input.parse_input_event() <class_Input_method_parse_input_event>`
តាមចន្លោះពេលទៀងទាត់។ នេះអាចសម្រេចបានដោយជំនួយពី node :ref:`class_Timer`។

ការផ្តោតអារម្មណ៍បង្អួច (Window focus)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. note::

   គម្រោងដែលបង្កើតនៅលើ Godot 4.8 ឬថ្មីជាងនេះ មាន **Ignore Joypad on Unfocused Application**
   ត្រូវបានកំណត់ជា ``true`` តាមលំនាំដើម។

ខុសពីការបញ្ចូលពីក្តារចុច ការបញ្ចូលពីឧបករណ៍បញ្ជាហ្គេមអាចត្រូវបានមើលឃើញដោយបង្អួច **ទាំងអស់** នៅលើប្រព័ន្ធប្រតិបត្តិការ រួមទាំងបង្អួចដែលមិនបានផ្តោតអារម្មណ៍ (unfocused windows) ផងដែរ។

ខណៈពេលដែលវាមានប្រយោជន៍សម្រាប់
`មុខងារបំបែកអេក្រង់ភាគីទីបី (third-party split screen) <https://nucleus-coop.github.io/>`__
វាក៏អាចមានផលប៉ះពាល់អវិជ្ជមានផងដែរ។ អ្នកលេងអាចផ្ញើការបញ្ចូលឧបករណ៍បញ្ជាហ្គេមដោយចៃដន្យទៅកាន់គម្រោងដែលកំពុងដំណើរការ ខណៈពេលកំពុងធ្វើអន្តរកម្មជាមួយបង្អួចផ្សេងទៀត។

ប្រសិនបើអ្នកចង់មិនអើពើព្រឹត្តិការណ៍បញ្ចូលឧបករណ៍បញ្ជាហ្គេមនៅពេលដែលគម្រោងមិនត្រូវបានផ្តោតអារម្មណ៍ សូមកំណត់ :ref:`ProjectSettings.input_devices/joypads/ignore_joypad_on_unfocused_application<class_ProjectSettings_property_input_devices/joypads/ignore_joypad_on_unfocused_application>` ទៅជា ``true``។
ម្យ៉ាងវិញទៀត អ្នកក៏អាចកំណត់ :ref:`Input.ignore_joypad_on_unfocused_application <class_Input_property_ignore_joypad_on_unfocused_application>` ទៅជា ``true`` ផងដែរ។

ការការពារការសន្សំសំចៃថាមពល (Power saving prevention)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ខុសពីការបញ្ចូលក្តារចុច និងម៉ៅស៍ ការបញ្ចូលពីឧបករណ៍បញ្ជាហ្គេម **មិន** រារាំងមុខងារដេក (sleep) និងវិធានការសន្សំសំចៃថាមពល (ដូចជាការបិទអេក្រង់បន្ទាប់ពីរយៈពេលកំណត់ណាមួយបានកន្លងផុតទៅ) ទេ។

ដើម្បីដោះស្រាយបញ្ហានេះ Godot បើកដំណើរការការការពារការសន្សំសំចៃថាមពលតាមលំនាំដើម នៅពេលដែលគម្រោងកំពុងដំណើរការ។ ប្រសិនបើអ្នកសម្គាល់ឃើញថាប្រព័ន្ធកំពុងបិទអេក្រង់របស់វានៅពេលលេងជាមួយ gamepad សូមពិនិត្យមើលតម្លៃនៃ **Display > Window > Energy Saving > Keep Screen On** នៅក្នុង Project Settings។

ការដោះស្រាយបញ្ហា (Troubleshooting)
----------------------------------

.. seealso::

    អ្នកអាចមើលបញ្ជីនៃ
    `បញ្ហាដែលបានដឹងជាមួយនឹងការគាំទ្រឧបករណ៍បញ្ជាហ្គេម <https://github.com/godotengine/godot/issues?q=is%3Aopen+is%3Aissue+label%3Atopic%3Ainput+gamepad>`__
    នៅលើ GitHub។

ឧបករណ៍បញ្ជាហ្គេមរបស់ខ្ញុំមិនត្រូវបានស្គាល់ដោយ Godot ទេ។
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដំបូង សូមពិនិត្យមើលថាឧបករណ៍បញ្ជាហ្គេមរបស់អ្នកត្រូវបានស្គាល់ដោយកម្មវិធីផ្សេងទៀត។ អ្នកអាចប្រើគេហទំព័រ `Gamepad Tester <https://hardwaretester.com/gamepad>`__ ដើម្បីបញ្ជាក់ថាឧបករណ៍បញ្ជារបស់អ្នកត្រូវបានស្គាល់។

នៅលើ Windows Godot គាំទ្រឧបករណ៍បញ្ជាហ្គេមរហូតដល់ ៤ គ្រឿងប៉ុណ្ណោះក្នុងពេលតែមួយ។ នេះគឺដោយសារតែ Godot ប្រើ XInput API ដែលត្រូវបានកំណត់ត្រឹមការគាំទ្រឧបករណ៍បញ្ជា ៤ គ្រឿងក្នុងពេលតែមួយ។ ឧបករណ៍បញ្ជាបន្ថែមលើសពីកម្រិតនេះត្រូវបាន Godot មិនអើពើ។

ឧបករណ៍បញ្ជាហ្គេមរបស់ខ្ញុំមានប៊ូតុង ឬអ័ក្សដែលកំណត់ទីតាំងមិនត្រឹមត្រូវ។
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដំបូង ប្រសិនបើឧបករណ៍បញ្ជាហ្គេមរបស់អ្នកផ្តល់កម្មវិធីអាប់ដេត firmware សូមប្រាកដថាបានដំណើរការវាដើម្បីទទួលបានការជួសជុលចុងក្រោយបំផុតពីក្រុមហ៊ុនផលិត។ ឧទាហរណ៍ ឧបករណ៍បញ្ជា Xbox One និង Xbox Series អាចអាប់ដេត firmware របស់ពួកវាដោយប្រើ
`កម្មវិធី Xbox Accessories <https://www.microsoft.com/en-us/p/xbox-accessories/9nblggh30xj3>`__។
(កម្មវិធីនេះដំណើរការតែនៅលើ Windows ប៉ុណ្ណោះ ដូច្នេះអ្នកត្រូវប្រើម៉ាស៊ីន Windows ឬម៉ាស៊ីននិម្មិត Windows ដែលមានការគាំទ្រ USB ដើម្បីអាប់ដេត firmware របស់ឧបករណ៍បញ្ជា។)
បន្ទាប់ពីអាប់ដេត firmware របស់ឧបករណ៍បញ្ជារួច សូមផ្តាច់ការផ្គូផ្គង (unpair) ឧបករណ៍បញ្ជា ហើយផ្គូផ្គងវាម្តងទៀតជាមួយកុំព្យូទ័ររបស់អ្នក ប្រសិនបើអ្នកកំពុងប្រើឧបករណ៍បញ្ជាក្នុងម៉ូដឥតខ្សែ។

ប្រសិនបើប៊ូតុងត្រូវបានកំណត់ទីតាំងមិនត្រឹមត្រូវ នេះអាចបណ្តាលមកពីការកំណត់ទីតាំង (mapping) ដែលមានកំហុសពីមូលដ្ឋានទិន្នន័យឧបករណ៍បញ្ជាហ្គេម SDL ដែលប្រើដោយ Godot ឬ
`មូលដ្ឋានទិន្នន័យឧបករណ៍បញ្ជាហ្គេម Godot <https://github.com/godotengine/godot/blob/master/core/input/godotcontrollerdb.txt>`__។
ក្នុងករណីនេះ អ្នកនឹងត្រូវបង្កើតការកំណត់ទីតាំងផ្ទាល់ខ្លួន (custom mapping) សម្រាប់ឧបករណ៍បញ្ជារបស់អ្នក។

.. Nintorch: Currently Godot's Input.add_joy_mapping() is broken, it will add a new mapping
   on top of an already existing mapping from SDL (if it exists), so I'm not sure it
   should be used as an example at the moment. See GH-118606 in Godot's main repository
   for more information.

   One option is to use the mapping wizard
   in the `official Joypads demo <https://godotengine.org/asset-library/asset/2785>`__.

មានវិធីជាច្រើនដើម្បីបង្កើតការកំណត់ទីតាំង។
ជម្រើសមួយគឺចាប់ផ្តើម Steam ក្នុងម៉ូដ Big Picture កំណត់រចនាសម្ព័ន្ធឧបករណ៍បញ្ជា ហើយបន្ទាប់មករកមើលក្នុង ``config/config.vdf``
នៅក្នុងថតដំឡើង Steam សម្រាប់ធាតុ ``SDL_GamepadBind``។
ជម្រើសមួយទៀតគឺប្រើ `កម្មវិធី testcontroller របស់ SDL <https://www.libsdl.org/tmp/testcontroller.zip>`__
(តំណភ្ជាប់នេះផ្តល់តែឯកសារដំណើរការសម្រាប់ Windows ប៉ុណ្ណោះ)។
នៅពេលអ្នកមានការកំណត់ទីតាំងដែលដំណើរការសម្រាប់ឧបករណ៍បញ្ជារបស់អ្នកហើយ អ្នកអាចសាកល្បងវាដោយកំណត់អថេរបរិស្ថាន ``SDL_GAMECONTROLLERCONFIG`` មុនពេលដំណើរការ Godot៖

.. tabs::
 .. code-tab:: bash Linux/macOS

    export SDL_GAMECONTROLLERCONFIG="your:mapping:here"
    ./path/to/godot.x86_64

 .. code-tab:: bat Windows (cmd)

    set SDL_GAMECONTROLLERCONFIG=your:mapping:here
    path\to\godot.exe

 .. code-tab:: powershell Windows (PowerShell)

    $env:SDL_GAMECONTROLLERCONFIG="your:mapping:here"
    path\to\godot.exe

.. Nintorch: See the comment above on why this is commented out.
   To test mappings on non-desktop platforms or to distribute your project with
   additional controller mappings, you can add them by calling
   :ref:`Input.add_joy_mapping() <class_Input_method_add_joy_mapping>`
   as early as possible in a script's ``_ready()`` function.

នៅពេលអ្នកពេញចិត្តនឹងការកំណត់ទីតាំងផ្ទាល់ខ្លួនហើយ អ្នកអាចរួមចំណែកវាសម្រាប់កំណែ Godot បន្ទាប់ដោយបើក pull request នៅលើ
`មូលដ្ឋានទិន្នន័យឧបករណ៍បញ្ជាហ្គេម Godot <https://github.com/godotengine/godot/blob/master/core/input/godotcontrollerdb.txt>`__
ឬបង្កើត issue នៅក្នុង `ឃ្លាំងកូដ Godot <https://github.com/godotengine/godot/issues>`__។

ដោយសារ Godot ប្រើប្រាស់ SDL 3 សម្រាប់ការបញ្ចូលឧបករណ៍បញ្ជាហ្គេម សូមពិចារណារួមចំណែកការកំណត់ទីតាំងសម្រាប់បណ្ណាល័យ SDL ផងដែរ ដោយបើក pull request នៅលើ
`មូលដ្ឋានទិន្នន័យ gamepad ផ្លូវការរបស់ SDL <https://github.com/libsdl-org/SDL/blob/main/src/joystick/SDL_gamepad_db.h>`__
ឬបង្កើត issue នៅក្នុង `ឃ្លាំងកូដ SDL <https://github.com/libsdl-org/SDL/issues>`__។

.. note::

    ចំណាំថា មានឧបករណ៍បញ្ជាហ្គេម "ទូទៅ" (generic) នៅលើទីផ្សារ (ជាធម្មតាលក្ខណៈសម្បត្តិ
    ``Input.get_joy_info(device)["raw_name"]`` របស់ពួកវាមានខ្សែអក្សរ ``"USB Gamepad"``)
    ហើយឧបករណ៍បញ្ជាទូទៅផ្សេងៗគ្នាអាចប្រើ chipset ដូចគ្នា ប៉ុន្តែពួកវាមានទីតាំងប៊ូតុងខុសគ្នា
    ដូច្នេះការបង្កើតការកំណត់ទីតាំងសម្រាប់ឧបករណ៍បញ្ជាមួយក្នុងចំណោមនោះ ទំនងជានឹងប៉ះទង្គិចជាមួយឧបករណ៍ផ្សេងទៀត
    ព្រោះម៉ាស៊ីនហ្គេមគ្មានវិធីបែងចែករវាងឧបករណ៍បញ្ជាដែលមាន chipset ដូចគ្នាទេ។

ឧបករណ៍បញ្ជាហ្គេមរបស់ខ្ញុំដំណើរការលើវេទិកាមួយ ប៉ុន្តែមិនដំណើរការលើវេទិកាផ្សេងទៀតទេ។
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Linux
^^^^^

ប្រសិនបើអ្នកកំពុងប្រើ binary ម៉ាស៊ីនហ្គេមដែល compile ដោយខ្លួនឯង សូមប្រាកដថាវាត្រូវបាន compile ដោយមានការគាំទ្រ udev។ នេះត្រូវបានបើកតាមលំនាំដើម ប៉ុន្តែវាអាចបិទការគាំទ្រ udev ដោយបញ្ជាក់ ``udev=no`` នៅលើបន្ទាត់ពាក្យបញ្ជា SCons។ ប្រសិនបើអ្នកកំពុងប្រើ binary ម៉ាស៊ីនហ្គេមដែលផ្តល់ដោយ Linux distribution សូមពិនិត្យមើលឱ្យច្បាស់ថាតើវាត្រូវបាន compile ដោយមានការគាំទ្រ udev ឬអត់។

ឧបករណ៍បញ្ជាហ្គេមនៅតែអាចដំណើរការដោយគ្មានការគាំទ្រ udev ប៉ុន្តែវាមិនសូវគួរឱ្យទុកចិត្តទេ ព្រោះការសួររកស្ថានភាពជាទៀងទាត់ (regular polling) ត្រូវតែប្រើដើម្បីពិនិត្យរកឧបករណ៍បញ្ជាដែលត្រូវបានភ្ជាប់ ឬផ្តាច់អំឡុងពេលលេងហ្គេម (hotplugging)។

Android
^^^^^^^

ដូចដែលបានពិពណ៌នានៅផ្នែកខាងលើនៃទំព័រ ការគាំទ្រឧបករណ៍បញ្ជាហ្គេមនៅលើវេទិកាចល័តពឹងផ្អែកលើការអនុវត្តផ្ទាល់ខ្លួនជំនួសឱ្យការប្រើ SDL សម្រាប់ការបញ្ចូល។ នេះមានន័យថាការគាំទ្រឧបករណ៍បញ្ជាអាចមិនសូវគួរឱ្យទុកចិត្តដូចនៅលើវេទិកាកុំព្យូទ័រលើតុទេ។

ការគាំទ្រសម្រាប់ការបញ្ចូលឧបករណ៍បញ្ជាហ្គេមផ្អែកលើ SDL នៅលើវេទិកាចល័តត្រូវបានគ្រោងទុកសម្រាប់កំណែនាពេលអនាគត។

Web
^^^

ការគាំទ្រឧបករណ៍បញ្ជាហ្គេមនៅលើ Web ជារឿយៗមិនសូវគួរឱ្យទុកចិត្តបើធៀបនឹងវេទិកា "native"។
គុណភាពនៃការគាំទ្រឧបករណ៍បញ្ជាមានទំនោរប្រែប្រួលខ្លាំងតាមកម្មវិធីរុករក (browsers)។ ជាលទ្ធផល អ្នកប្រហែលជាត្រូវណែនាំអ្នកលេងរបស់អ្នកឱ្យប្រើកម្មវិធីរុករកផ្សេង ប្រសិនបើពួកគេមិនអាចធ្វើឱ្យឧបករណ៍បញ្ជារបស់ពួកគេដំណើរការបាន។

ដូចគ្នានឹងវេទិកាចល័តដែរ ការគាំទ្រសម្រាប់ការបញ្ចូលឧបករណ៍បញ្ជាហ្គេមផ្អែកលើ SDL នៅលើវេទិកា Web ត្រូវបានគ្រោងទុកសម្រាប់កំណែនាពេលអនាគត។
