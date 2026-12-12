.. _doc_gdscript_styleguide:

មគ្គុទ្ទេសក៍រចនាប័ទ្ម GDScript
==============================

មគ្គុទ្ទេសក៍រចនាប័ទ្មនេះរាយបញ្ជីទម្លាប់ដើម្បីសរសេរ GDScript ឱ្យបានស្អាតស្អំ។ គោលដៅគឺដើម្បី
លើកទឹកចិត្តឱ្យសរសេរកូដស្អាត ងាយស្រួលអាន និងលើកកម្ពស់ភាពស៊ីសង្វាក់គ្នានៅទូទាំងគម្រោង
ការពិភាក្សា និងមេរៀនបង្រៀន។ សង្ឃឹមថានេះក៏នឹងគាំទ្រដល់ការអភិវឌ្ឍ
ឧបករណ៍ធ្វើទម្រង់ដោយស្វ័យប្រវត្តិ (auto-formatting tools) ផងដែរ។

ដោយសារ GDScript មានភាពស្រដៀងនឹង Python មគ្គុទ្ទេសក៍នេះត្រូវបានបំផុសគំនិតដោយមគ្គុទ្ទេសក៍រចនាប័ទ្មសរសេរកម្មវិធី
`PEP 8 <https://www.python.org/dev/peps/pep-0008/>`__ របស់ Python។

មគ្គុទ្ទេសក៍រចនាប័ទ្មមិនមែនជាសៀវភៅច្បាប់តឹងរ៉ឹងពេកនោះទេ។ ពេលខ្លះ អ្នកប្រហែលជាមិនអាច
អនុវត្តតាមគោលការណ៍ណែនាំមួយចំនួនខាងក្រោមបានទេ។ នៅពេលរឿងនោះកើតឡើង សូមប្រើការវិនិច្ឆ័យដ៏ល្អបំផុតរបស់អ្នក
ហើយសួរអ្នកអភិវឌ្ឍន៍ផ្សេងទៀតសម្រាប់យោបល់។

ជាទូទៅ ការរក្សាកូដរបស់អ្នកឱ្យមានភាពស៊ីសង្វាក់គ្នានៅក្នុងគម្រោងរបស់អ្នក និងនៅក្នុងក្រុមរបស់អ្នក
គឺសំខាន់ជាងការអនុវត្តតាមមគ្គុទ្ទេសក៍នេះគ្រប់ចំណុចទាំងអស់។

.. note::

    កម្មវិធីកែសម្រួលស្គ្រីបភ្ជាប់មកជាមួយរបស់ Godot ប្រើប្រាស់ទម្លាប់ទាំងនេះជាច្រើន
    តាមលំនាំដើម។ អនុញ្ញាតឱ្យវាជួយអ្នក។

ខាងក្រោមនេះគឺជាឧទាហរណ៍ថ្នាក់ពេញលេញដោយផ្អែកលើគោលការណ៍ណែនាំទាំងនេះ៖

::

    class_name StateMachine
    extends Node
    ## Hierarchical State machine for the player.
    ##
    ## Initializes states and delegates engine callbacks ([method Node._physics_process],
    ## [method Node._unhandled_input]) to the state.

    signal state_changed(previous, new)

    enum Transition {
        ENTER,
        EXIT,
    }

    const DEFAULT_VALUE = 0

    @export var initial_state: Node
    var is_active = true:
        set = set_is_active

    @onready var _state = initial_state:
        set = set_state
    @onready var _state_name = _state.name


    func _init():
        add_to_group("state_machine")


    func _enter_tree():
        print("this happens before the ready method!")


    func _ready():
        state_changed.connect(_on_state_changed)
        _state.enter()


    func _unhandled_input(event):
        _state.unhandled_input(event)


    func _physics_process(delta):
        _state.physics_process(delta)


    func transition_to(target_state_path, msg={}):
        if not has_node(target_state_path):
            return

        var target_state = get_node(target_state_path)
        assert(target_state.is_composite == false)

        _state.exit()
        self._state = target_state
        _state.enter(msg)
        Events.player_state_changed.emit(_state.name)


    func set_is_active(value):
        is_active = value
        set_physics_process(value)
        set_process_unhandled_input(value)
        set_block_signals(not value)


    func set_state(value):
        _state = value
        _state_name = _state.name


    func _on_state_changed(previous, new):
        print("state changed")
        state_changed.emit()


    class State:
        var foo = DEFAULT_VALUE

        func _init():
            print("Hello!")

.. _formatting:

ការធ្វើទម្រង់ (Formatting)
--------------------------

ការអ៊ិនកូដ និងតួអក្សរពិសេស
~~~~~~~~~~~~~~~~~~~~~~~~~~

* ប្រើតួអក្សរ line feed (**LF**) ដើម្បីចុះបន្ទាត់ មិនមែន CRLF ឬ CR ទេ។ *(លំនាំដើមរបស់កម្មវិធីកែសម្រួល)*
* ប្រើតួអក្សរ line feed មួយនៅចុងបញ្ចប់នៃឯកសារនីមួយៗ។ *(លំនាំដើមរបស់កម្មវិធីកែសម្រួល)*
* ប្រើការអ៊ិនកូដ **UTF-8** ដោយគ្មាន `byte order mark <https://en.wikipedia.org/wiki/Byte_order_mark>`_។ *(លំនាំដើមរបស់កម្មវិធីកែសម្រួល)*
* ប្រើ **Tabs** ជំនួសឱ្យដកឃ្លា (spaces) សម្រាប់ការចូលបន្ទាត់ (indentation)។ *(លំនាំដើមរបស់កម្មវិធីកែសម្រួល)*

ការចូលបន្ទាត់ (Indentation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

កម្រិតចូលបន្ទាត់នីមួយៗគួរតែធំជាងប្លុកដែលផ្ទុកវាចំនួនមួយកម្រិត។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    for i in range(10):
        print("hello")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    for i in range(10):
      print("hello")

    for i in range(10):
            print("hello")

ប្រើកម្រិតចូលបន្ទាត់ ២ ដើម្បីបែងចែកបន្ទាត់បន្ត (continuation lines) ចេញពី
ប្លុកកូដធម្មតា។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    effect.interpolate_property(sprite, "transform/scale",
            sprite.get_scale(), Vector2(2.0, 2.0), 0.3,
            Tween.TRANS_QUAD, Tween.EASE_OUT)

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    effect.interpolate_property(sprite, "transform/scale",
        sprite.get_scale(), Vector2(2.0, 2.0), 0.3,
        Tween.TRANS_QUAD, Tween.EASE_OUT)

ករណីលើកលែងចំពោះច្បាប់នេះគឺ អារេ វចនានុក្រម និង enums។ ប្រើកម្រិតចូលបន្ទាត់តែមួយ
ដើម្បីបែងចែកបន្ទាត់បន្ត៖

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var party = [
        "Godot",
        "Godette",
        "Steve",
    ]

    var character_dict = {
        "Name": "Bob",
        "Age": 27,
        "Job": "Mechanic",
    }

    enum Tile {
        BRICK,
        FLOOR,
        SPIKE,
        TELEPORT,
    }

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var party = [
            "Godot",
            "Godette",
            "Steve",
    ]

    var character_dict = {
            "Name": "Bob",
            "Age": 27,
            "Job": "Mechanic",
    }

    enum Tile {
            BRICK,
            FLOOR,
            SPIKE,
            TELEPORT,
    }

សញ្ញាក្បៀសនៅចុងបញ្ចប់ (Trailing comma)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រើសញ្ញាក្បៀសនៅចុងបញ្ចប់លើបន្ទាត់ចុងក្រោយក្នុងអារេ វចនានុក្រម និង enums។ នេះ
នាំឱ្យមានការកែសម្រួលរចនាសម្ព័ន្ធកាន់តែងាយស្រួល និង diffs កាន់តែស្អាតនៅក្នុងការគ្រប់គ្រងកំណែ (version control)
ព្រោះបន្ទាត់ចុងក្រោយមិនចាំបាច់ត្រូវបានកែប្រែនៅពេលបន្ថែមធាតុថ្មីឡើយ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var array = [
        1,
        2,
        3,
    ]

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var array = [
        1,
        2,
        3
    ]

សញ្ញាក្បៀសនៅចុងបញ្ចប់មិនចាំបាច់ទេនៅក្នុងបញ្ជីតែមួយបន្ទាត់ ដូច្នេះកុំបន្ថែមវាក្នុងករណីនេះ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var array = [1, 2, 3]

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var array = [1, 2, 3,]

បន្ទាត់ទទេ
~~~~~~~~~~

ព័ទ្ធជុំវិញនិយមន័យអនុគមន៍ និងថ្នាក់ដោយបន្ទាត់ទទេពីរ៖

::

    func heal(amount):
        health += amount
        health = min(health, max_health)
        health_changed.emit(health)


    func take_damage(amount, effect=null):
        health -= amount
        health = max(0, health)
        health_changed.emit(health)

ប្រើបន្ទាត់ទទេមួយនៅខាងក្នុងអនុគមន៍ដើម្បីបំបែកផ្នែកតក្កវិជ្ជា។

.. note::

    យើងប្រើបន្ទាត់តែមួយរវាងនិយមន័យថ្នាក់ និងអនុគមន៍នៅក្នុងឯកសារយោងថ្នាក់ និង
    នៅក្នុងបំណែកកូដខ្លីៗនៅក្នុងឯកសារនេះ។

ប្រវែងបន្ទាត់
~~~~~~~~~~~~~

រក្សាបន្ទាត់កូដនីមួយៗឱ្យនៅក្រោម 100 តួអក្សរ។

ប្រសិនបើអ្នកអាច សូមព្យាយាមរក្សាបន្ទាត់ឱ្យនៅក្រោម 80 តួអក្សរ។ នេះជួយឱ្យអានកូដបានស្រួល
នៅលើអេក្រង់តូច និងនៅពេលបើកស្គ្រីបពីរទន្ទឹមគ្នានៅក្នុងកម្មវិធីកែសម្រួលអត្ថបទខាងក្រៅ។
ឧទាហរណ៍ នៅពេលមើល differential revision។

មួយសេចក្តីថ្លែងការណ៍ក្នុងមួយបន្ទាត់
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ជៀសវាងការរួមបញ្ចូលសេចក្តីថ្លែងការណ៍ច្រើននៅលើបន្ទាត់តែមួយ រួមទាំងសេចក្តីថ្លែងការណ៍លក្ខខណ្ឌ
ដើម្បីប្រកាន់ខ្ជាប់តាមគោលការណ៍ណែនាំរចនាប័ទ្ម GDScript សម្រាប់ភាពងាយស្រួលអាន។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    if position.x > width:
        position.x = 0

    if flag:
        print("flagged")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    if position.x > width: position.x = 0

    if flag: print("flagged")

ករណីលើកលែងតែមួយគត់ចំពោះច្បាប់នោះគឺ ternary operator៖

::

    next_state = "idle" if is_on_floor() else "fall"

ធ្វើទម្រង់សេចក្តីថ្លែងការណ៍ច្រើនបន្ទាត់សម្រាប់ភាពងាយស្រួលអាន
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលអ្នកមានសេចក្តីថ្លែងការណ៍ ``if`` វែងជាពិសេស ឬកន្សោម ternary ត្រួតគ្នា
ការរុំពួកវាលើបន្ទាត់ច្រើនធ្វើឱ្យកាន់តែងាយស្រួលអាន។ ដោយសារបន្ទាត់បន្ត
នៅតែជាផ្នែកនៃកន្សោមដដែល កម្រិតចូលបន្ទាត់ ២ គួរតែត្រូវបានប្រើជំនួសឱ្យមួយ។

GDScript អនុញ្ញាតឱ្យរុំសេចក្តីថ្លែងការណ៍ដោយប្រើបន្ទាត់ច្រើនតាមរយៈវង់ក្រចក ឬ
សញ្ញា backslash។ វង់ក្រចកត្រូវបានពេញចិត្តជាងនៅក្នុងមគ្គុទ្ទេសក៍រចនាប័ទ្មនេះ ព្រោះវាធ្វើឱ្យ
ការកែសម្រួលរចនាសម្ព័ន្ធកាន់តែងាយស្រួល។ ជាមួយសញ្ញា backslash អ្នកត្រូវតែប្រាកដថាបន្ទាត់ចុងក្រោយ
មិនដែលមានសញ្ញា backslash នៅចុងបញ្ចប់ឡើយ។ ជាមួយវង់ក្រចក អ្នកមិនចាំបាច់
បារម្ភអំពីបន្ទាត់ចុងក្រោយដែលមាន backslash នៅចុងបញ្ចប់នោះទេ។

នៅពេលរុំកន្សោមលក្ខខណ្ឌលើបន្ទាត់ច្រើន ពាក្យគន្លឹះ ``and``/``or``
គួរតែដាក់នៅដើមបន្ទាត់បន្ត មិនមែននៅចុងបញ្ចប់នៃបន្ទាត់មុនឡើយ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var angle_degrees = 135
    var quadrant = (
            "northeast" if angle_degrees <= 90
            else "southeast" if angle_degrees <= 180
            else "southwest" if angle_degrees <= 270
            else "northwest"
    )

    var position = Vector2(250, 350)
    if (
            position.x > 200 and position.x < 400
            and position.y > 300 and position.y < 400
    ):
        pass

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var angle_degrees = 135
    var quadrant = "northeast" if angle_degrees <= 90 else "southeast" if angle_degrees <= 180 else "southwest" if angle_degrees <= 270 else "northwest"

    var position = Vector2(250, 350)
    if position.x > 200 and position.x < 400 and position.y > 300 and position.y < 400:
        pass

ជៀសវាងវង់ក្រចកដែលមិនចាំបាច់
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ជៀសវាងវង់ក្រចកនៅក្នុងកន្សោម និងសេចក្តីថ្លែងការណ៍លក្ខខណ្ឌ។ លុះត្រាតែ
ចាំបាច់សម្រាប់លំដាប់នៃប្រមាណវិធី ឬការរុំលើបន្ទាត់ច្រើន
ពួកវាគ្រាន់តែកាត់បន្ថយភាពងាយស្រួលអានប៉ុណ្ណោះ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    if is_colliding():
        queue_free()

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    if (is_colliding()):
        queue_free()

.. _boolean_operators:

សញ្ញាប្រមាណវិធីប៊ូលីន (Boolean operators)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ចូលចិត្តប្រើកំណែពាក្យអង់គ្លេសធម្មតានៃសញ្ញាប្រមាណវិធីប៊ូលីន ព្រោះពួកវាងាយស្រួលយល់បំផុត៖

- ប្រើ ``and`` ជំនួសឱ្យ ``&&``។
- ប្រើ ``or`` ជំនួសឱ្យ ``||``។
- ប្រើ ``not`` ជំនួសឱ្យ ``!``។

អ្នកក៏អាចប្រើវង់ក្រចកជុំវិញសញ្ញាប្រមាណវិធីប៊ូលីនដើម្បីជម្រះភាពមិនច្បាស់លាស់ណាមួយ។
នេះអាចធ្វើឱ្យកន្សោមវែងៗកាន់តែងាយស្រួលអាន។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    if (foo and bar) or not baz:
        print("condition is true")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    if foo && bar || !baz:
        print("condition is true")

គម្លាតចំណារពន្យល់
~~~~~~~~~~~~~~~~~

ចំណារពន្យល់ធម្មតា (``#``) និងចំណារពន្យល់ឯកសារ (``##``) គួរតែចាប់ផ្តើមដោយ
ដកឃ្លាមួយ ប៉ុន្តែមិនមែនកូដដែលអ្នកបិទ (comment out) នោះទេ។ លើសពីនេះ ចំណារពន្យល់តំបន់កូដ
(``#region``/``#endregion``) ត្រូវតែអនុវត្តតាមវាក្យសម្ព័ន្ធជាក់លាក់នោះ ដូច្នេះពួកវាមិនគួរ
ចាប់ផ្តើមដោយដកឃ្លាឡើយ។

ការប្រើដកឃ្លាសម្រាប់ចំណារពន្យល់ធម្មតា និងចំណារពន្យល់ឯកសារជួយបែងចែកចំណារពន្យល់អត្ថបទ
ចេញពីកូដដែលត្រូវបានបិទ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    # This is a comment.
    #print("This is disabled code")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    #This is a comment.
    # print("This is disabled code")

.. note::

    នៅក្នុងកម្មវិធីកែសម្រួលស្គ្រីប ដើម្បីបិទ/បើកការដាក់ចំណារពន្យល់លើកូដដែលបានជ្រើសរើស សូមចុច
    :kbd:`Ctrl + K`។ ផ្លូវកាត់នេះបន្ថែម/ដកចេញសញ្ញា ``#`` តែមួយនៅពីមុខកូដណាមួយ
    នៅលើបន្ទាត់ដែលបានជ្រើសរើស។

ចូលចិត្តសរសេរចំណារពន្យល់នៅលើបន្ទាត់ផ្ទាល់ខ្លួនរបស់វា ជាជាងចំណារពន្យល់ក្នុងបន្ទាត់តែមួយ
(ចំណារពន្យល់ដែលសរសេរនៅលើបន្ទាត់ដូចគ្នានឹងកូដ)។ ចំណារពន្យល់ក្នុងបន្ទាត់តែមួយត្រូវបានប្រើល្អបំផុតសម្រាប់
ចំណារពន្យល់ខ្លីៗ ជាធម្មតាត្រឹមតែពីរបីពាក្យប៉ុណ្ណោះ៖

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    # This is a long comment that would make the line below too long if written inline.
    print("Example") # Short comment.

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    print("Example") # This is a long comment that would make this line too long if written inline.

ចន្លោះទទេ (Whitespace)
~~~~~~~~~~~~~~~~~~~~~~

តែងតែប្រើដកឃ្លាមួយនៅជុំវិញសញ្ញាប្រមាណវិធី និងបន្ទាប់ពីសញ្ញាក្បៀស។ ម្យ៉ាងទៀត ជៀសវាងដកឃ្លាបន្ថែម
នៅក្នុងការយោងវចនានុក្រម និងការហៅអនុគមន៍។ ករណីលើកលែងមួយចំពោះរឿងនេះគឺសម្រាប់
ការប្រកាសវចនានុក្រមតែមួយបន្ទាត់ ដែលដកឃ្លាគួរតែត្រូវបានបន្ថែមបន្ទាប់ពី
សញ្ញាដង្កៀបបើក និងមុនសញ្ញាដង្កៀបបិទ។ នេះធ្វើឱ្យវចនានុក្រមកាន់តែងាយស្រួល
បែងចែកដោយភ្នែកចេញពីអារេ ព្រោះតួអក្សរ ``[]`` មើលទៅស្រដៀងនឹង ``{}`` ជាមួយពុម្ពអក្សរភាគច្រើន។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    position.x = 5
    position.y = target_position.y + 10
    dict["key"] = 5
    my_array = [4, 5, 6]
    my_dictionary = { key = "value" }
    print("foo")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    position.x=5
    position.y = mpos.y+10
    dict ["key"] = 5
    myarray = [4,5,6]
    my_dictionary = {key = "value"}
    print ("foo")

កុំប្រើដកឃ្លាដើម្បីតម្រឹមកន្សោមបញ្ឈរឡើយ៖

::

    x        = 100
    y        = 100
    velocity = 500

សញ្ញាសម្រង់ (Quotes)
~~~~~~~~~~~~~~~~~~~~

ប្រើសញ្ញាសម្រង់ទ្វេ (double quotes) លុះត្រាតែសញ្ញាសម្រង់ទោល (single quotes) ធ្វើឱ្យអាចគេច (escape)
តួអក្សរតិចជាងមុននៅក្នុងខ្សែអក្សរដែលបានផ្តល់ឱ្យ។ សូមមើលឧទាហរណ៍ខាងក្រោម៖

::

    # Normal string.
    print("hello world")

    # Use double quotes as usual to avoid escapes.
    print("hello 'world'")

    # Use single quotes as an exception to the rule to avoid escapes.
    print('hello "world"')

    # Both quote styles would require 2 escapes; prefer double quotes if it's a tie.
    print("'hello' \"world\"")

លេខ (Numbers)
~~~~~~~~~~~~~

កុំលុបចោលលេខសូន្យនាំមុខ ឬលេខសូន្យនៅចុងបញ្ចប់នៅក្នុងលេខទសភាគ (floating-point numbers)។ បើមិនដូច្នោះទេ
វាធ្វើឱ្យពួកវាមិនសូវងាយអាន និងពិបាកបែងចែកពីចំនួនគត់នៅពេលក្រឡេកមើល។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var float_number = 0.234
    var other_float_number = 13.0

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var float_number = .234
    var other_float_number = 13.

ប្រើអក្សរតូចសម្រាប់អក្សរនៅក្នុងលេខគោលដប់ប្រាំមួយ (hexadecimal numbers) ព្រោះកម្ពស់ទាបរបស់វាធ្វើឱ្យ
លេខកាន់តែងាយស្រួលអាន។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var hex_number = 0xfb8c0b

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var hex_number = 0xFB8C0B

ទាញយកអត្ថប្រយោជន៍ពីសញ្ញាបន្ទាត់ក្រោម (underscores) របស់ GDScript នៅក្នុងលេខដើម្បីធ្វើឱ្យលេខធំៗកាន់តែ
ងាយស្រួលអាន។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    var large_number = 1_234_567_890
    var large_hex_number = 0xffff_f8f8_0000
    var large_bin_number = 0b1101_0010_1010
    # Numbers lower than 1000000 generally don't need separators.
    var small_number = 12345

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    var large_number = 1234567890
    var large_hex_number = 0xfffff8f80000
    var large_bin_number = 0b110100101010
    # Numbers lower than 1000000 generally don't need separators.
    var small_number = 12_345

.. _naming_conventions:

ទម្លាប់ដាក់ឈ្មោះ (Naming conventions)
-------------------------------------

ទម្លាប់ដាក់ឈ្មោះទាំងនេះអនុវត្តតាមរចនាប័ទ្ម Godot Engine។ ការបំពានលើទម្លាប់ទាំងនេះនឹងធ្វើឱ្យ
កូដរបស់អ្នកប៉ះទង្គិចជាមួយទម្លាប់ដាក់ឈ្មោះដែលភ្ជាប់មកជាមួយ ដែលនាំឱ្យមានកូដមិនស៊ីសង្វាក់គ្នា។
ខាងក្រោមជាតារាងសង្ខេប៖

+-----------------+----------------+----------------------------------------------------+
| ប្រភេទ          | ទម្លាប់        | ឧទាហរណ៍                                            |
+=================+================+====================================================+
| ឈ្មោះឯកសារ      | snake_case     | ``yaml_parser.gd``                                 |
+-----------------+----------------+----------------------------------------------------+
| ឈ្មោះថ្នាក់     | PascalCase     | ``class_name YAMLParser``                          |
+-----------------+----------------+----------------------------------------------------+
| ឈ្មោះណូដ        | PascalCase     | ``Camera3D``, ``Player``                           |
+-----------------+----------------+----------------------------------------------------+
| អនុគមន៍         | snake_case     | ``func load_level():``                             |
+-----------------+----------------+----------------------------------------------------+
| អថេរ            | snake_case     | ``var particle_effect``                            |
+-----------------+----------------+----------------------------------------------------+
| សញ្ញា (Signals) | snake_case     | ``signal door_opened``                             |
+-----------------+----------------+----------------------------------------------------+
| ចំនួនថេរ        | CONSTANT_CASE  | ``const MAX_SPEED = 200``                          |
+-----------------+----------------+----------------------------------------------------+
| ឈ្មោះ Enum      | PascalCase     | ``enum Element``                                   |
+-----------------+----------------+----------------------------------------------------+
| សមាជិក Enum     | CONSTANT_CASE  | ``{EARTH, WATER, AIR, FIRE}``                      |
+-----------------+----------------+----------------------------------------------------+

ឈ្មោះឯកសារ
~~~~~~~~~~

ប្រើ snake_case សម្រាប់ឈ្មោះឯកសារ។ សម្រាប់ថ្នាក់ដែលមានឈ្មោះ សូមបំប្លែងឈ្មោះថ្នាក់ PascalCase
ទៅជា snake_case៖

::

    # This file should be saved as `weapon.gd`.
    class_name Weapon
    extends Node

::

    # This file should be saved as `yaml_parser.gd`.
    class_name YAMLParser
    extends Object

នេះគឺស៊ីសង្វាក់គ្នាជាមួយនឹងរបៀបដែលឯកសារ C++ ត្រូវបានដាក់ឈ្មោះនៅក្នុងកូដប្រភពរបស់ Godot។ នេះ
ក៏ជៀសវាងបញ្ហាប្រកាន់អក្សរតូចធំ (case sensitivity) ដែលអាចកើតឡើងនៅពេលនាំចេញគម្រោង
ពី Windows ទៅកាន់វេទិកាផ្សេងទៀតផងដែរ។

ថ្នាក់ និងណូដ
~~~~~~~~~~~~~

ប្រើ PascalCase សម្រាប់ឈ្មោះថ្នាក់ និងណូដ៖

::

    extends CharacterBody3D

ក៏ប្រើ PascalCase ផងដែរនៅពេលផ្ទុកថ្នាក់ទៅក្នុងចំនួនថេរ ឬអថេរ៖

::

    const Weapon = preload("res://weapon.gd")

អនុគមន៍ និងអថេរ
~~~~~~~~~~~~~~~

ប្រើ snake\_case ដើម្បីដាក់ឈ្មោះអនុគមន៍ និងអថេរ៖

::

    var particle_effect
    func load_level():

បន្ថែមសញ្ញាបន្ទាត់ក្រោមតែមួយ (\_) នៅខាងមុខវិធីសាស្ត្រ/អនុគមន៍និម្មិតដែលអ្នកប្រើប្រាស់ត្រូវតែ
សរសេរជាន់លើ (override), អនុគមន៍ឯកជន និងអថេរឯកជន៖

::

    var _counter = 0
    func _recalculate_path():

សញ្ញា (Signals)
~~~~~~~~~~~~~~~

ប្រើអតីតកាល (past tense) ដើម្បីដាក់ឈ្មោះសញ្ញា៖

::

    signal door_opened
    signal score_changed

ចំនួនថេរ និង enums
~~~~~~~~~~~~~~~~~~

សរសេរចំនួនថេរដោយប្រើ CONSTANT\_CASE ពោលគឺជាអក្សរធំទាំងអស់ដោយមាន
សញ្ញាបន្ទាត់ក្រោម (\_) ដើម្បីបំបែកពាក្យ៖

::

    const MAX_SPEED = 200

ប្រើ PascalCase សម្រាប់ *ឈ្មោះ* enum ហើយរក្សាវាជាឯកវចនៈ ព្រោះពួកវាតំណាងឱ្យប្រភេទមួយ។ ប្រើ CONSTANT\_CASE សម្រាប់សមាជិករបស់ពួកវា ព្រោះពួកវា
គឺជាចំនួនថេរ៖

::

    enum Element {
        EARTH,
        WATER,
        AIR,
        FIRE,
    }

សរសេរ enums ដោយដាក់ធាតុនីមួយៗនៅលើបន្ទាត់ផ្ទាល់ខ្លួនរបស់វា។ នេះអនុញ្ញាតឱ្យបន្ថែមចំណារពន្យល់ឯកសារនៅពីលើធាតុនីមួយៗ
បានកាន់តែងាយស្រួល ហើយក៏ធ្វើឱ្យមាន diffs កាន់តែស្អាតនៅក្នុងការគ្រប់គ្រងកំណែនៅពេលធាតុត្រូវបានបន្ថែម ឬដកចេញ។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    enum Element {
        EARTH,
        WATER,
        AIR,
        FIRE,
    }

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    enum Element { EARTH, WATER, AIR, FIRE }

លំដាប់កូដ (Code order)
----------------------

ផ្នែកនេះផ្តោតលើលំដាប់កូដ។ សម្រាប់ការធ្វើទម្រង់ សូមមើល
:ref:`formatting`។ សម្រាប់ទម្លាប់ដាក់ឈ្មោះ សូមមើល :ref:`naming_conventions`។

យើងណែនាំឱ្យរៀបចំកូដ GDScript តាមវិធីនេះ៖

::

    01. @tool, @icon, @static_unload
    02. class_name
    03. extends
    04. ## doc comment

    05. signals
    06. enums
    07. constants
    08. static variables
    09. @export variables
    10. remaining regular variables
    11. @onready variables

    12. _static_init()
    13. remaining static methods
    14. overridden built-in virtual methods:
        1. _init()
        2. _enter_tree()
        3. _ready()
        4. _process()
        5. _physics_process()
        6. remaining virtual methods
    15. overridden custom methods
    16. remaining methods
    17. inner classes

ហើយដាក់វិធីសាស្ត្រ និងអថេររបស់ថ្នាក់តាមលំដាប់ខាងក្រោម អាស្រ័យលើ access modifiers របស់ពួកវា៖

::

    1. public
    2. private

យើងបានកែលម្អលំដាប់ដើម្បីធ្វើឱ្យកូដងាយស្រួលអានពីលើចុះក្រោម ដើម្បី
ជួយអ្នកអភិវឌ្ឍន៍ដែលអានកូដជាលើកដំបូងឱ្យយល់ពីរបៀបដែលវាដំណើរការ និង
ដើម្បីជៀសវាងកំហុសដែលទាក់ទងនឹងលំដាប់នៃការប្រកាសអថេរ។

លំដាប់កូដនេះអនុវត្តតាមវិធានមូលដ្ឋានចំនួនបួន៖

1. លក្ខណៈសម្បត្តិ និងសញ្ញាមកមុន បន្ទាប់មកវិធីសាស្ត្រ។
2. Public មកមុន private។
3. Virtual callbacks មកមុនចំណុចប្រទាក់របស់ថ្នាក់។
4. អនុគមន៍សាងសង់ និងចាប់ផ្តើមរបស់វត្ថុ គឺ ``_init`` និង
   ``_ready`` មកមុនអនុគមន៍ដែលកែប្រែវត្ថុនៅពេលដំណើរការ។

ការប្រកាសថ្នាក់ (Class declaration)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើកូដត្រូវបានបម្រុងទុកឱ្យដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល សូមដាក់ចំណារពន្យល់ ``@tool`` នៅលើ
បន្ទាត់ដំបូងនៃស្គ្រីប។

តាមពីក្រោយដោយ ``@icon`` ជាជម្រើស បន្ទាប់មក ``class_name`` ប្រសិនបើចាំបាច់។ អ្នកអាចបំប្លែង
ឯកសារ GDScript ទៅជាប្រភេទសកលនៅក្នុងគម្រោងរបស់អ្នកដោយប្រើ ``class_name``។ សម្រាប់ព័ត៌មានបន្ថែម
សូមមើល :ref:`doc_gdscript_basics_class_name`។ ប្រសិនបើថ្នាក់ត្រូវបានបម្រុងទុកឱ្យធ្វើជា
:ref:`ថ្នាក់អរូបី (abstract class) <doc_gdscript_basics_abstract_class>`
សូមបន្ថែម ``@abstract`` *មុន* ពាក្យគន្លឹះ ``class_name``។

បន្ទាប់មក បន្ថែមពាក្យគន្លឹះ ``extends`` ប្រសិនបើថ្នាក់ extend ពីប្រភេទភ្ជាប់មកជាមួយ។

បន្ទាប់ពីនោះ អ្នកគួរតែមាន :ref:`ចំណារពន្យល់ឯកសារ <doc_gdscript_documentation_comments>`
ជាជម្រើសរបស់ថ្នាក់។ អ្នកអាចប្រើវាដើម្បីពន្យល់ពីតួនាទីនៃថ្នាក់របស់អ្នកទៅកាន់មិត្តរួមក្រុមរបស់អ្នក របៀបដែលវាដំណើរការ
និងរបៀបដែលអ្នកអភិវឌ្ឍន៍ផ្សេងទៀតគួរប្រើវាជាដើម។

::

    @abstract
    class_name MyNode
    extends Node
    ## A brief description of the class's role and functionality.
    ##
    ## The description of the script, what it can do,
    ## and any further detail.

សម្រាប់ថ្នាក់ខាងក្នុង សូមប្រើការប្រកាសតែមួយបន្ទាត់៖

::

    ## A brief description of the class's role and functionality.
    ##
    ## The description of the script, what it can do,
    ## and any further detail.
    @abstract class MyNode extends Node:
        pass

សញ្ញា និងលក្ខណៈសម្បត្តិ
~~~~~~~~~~~~~~~~~~~~~~~

សរសេរការប្រកាសសញ្ញា តាមពីក្រោយដោយលក្ខណៈសម្បត្តិ ពោលគឺអថេរសមាជិក
បន្ទាប់ពី docstring។

Enums គួរតែមកបន្ទាប់ពីសញ្ញា ព្រោះអ្នកអាចប្រើពួកវាជា export hints សម្រាប់
លក្ខណៈសម្បត្តិផ្សេងទៀត។

បន្ទាប់មក សរសេរចំនួនថេរ អថេរដែលបាននាំចេញ អថេរ public, private និង onready
តាមលំដាប់នោះ។

::

    signal player_spawned(position)

    enum Job {
        KNIGHT,
        WIZARD,
        ROGUE,
        HEALER,
        SHAMAN,
    }

    const MAX_LIVES = 3

    @export var job: Job = Job.KNIGHT
    @export var max_health = 50
    @export var attack = 5

    var health = max_health:
        set(new_health):
            health = new_health

    var _speed = 300.0

    @onready var sword = get_node("Sword")
    @onready var gun = get_node("Gun")


.. note::

    GDScript វាយតម្លៃអថេរ ``@onready`` ភ្លាមៗមុន callback ``_ready``។
    អ្នកអាចប្រើវាដើម្បី cache ភាពអាស្រ័យណូដ ពោលគឺដើម្បីទទួលបាន
    child nodes នៅក្នុងឈុតដែលថ្នាក់របស់អ្នកពឹងផ្អែកលើ។ នេះជាអ្វីដែលឧទាហរណ៍ខាងលើបង្ហាញ។

អថេរសមាជិក
~~~~~~~~~~~

កុំប្រកាសអថេរសមាជិក ប្រសិនបើពួកវាត្រូវបានប្រើតែក្នុងមូលដ្ឋាននៅក្នុងវិធីសាស្ត្រមួយ ព្រោះវា
ធ្វើឱ្យកូដកាន់តែពិបាកតាមដាន។ ផ្ទុយទៅវិញ សូមប្រកាសពួកវាជាអថេរក្នុងស្រុក (local variables)
នៅក្នុងតួរបស់វិធីសាស្ត្រ។

អថេរក្នុងស្រុក
~~~~~~~~~~~~~~

ប្រកាសអថេរក្នុងស្រុកឱ្យជិតបំផុតតាមដែលអាចធ្វើទៅបានទៅនឹងការប្រើប្រាស់ដំបូងរបស់ពួកវា។ នេះធ្វើឱ្យវា
កាន់តែងាយស្រួលតាមដានកូដ ដោយមិនចាំបាច់រំកិលច្រើនពេកដើម្បីរកកន្លែងដែល
អថេរត្រូវបានប្រកាស។

វិធីសាស្ត្រ និងអនុគមន៍ថេរ (Static functions)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បន្ទាប់ពីលក្ខណៈសម្បត្តិរបស់ថ្នាក់មកដល់វិធីសាស្ត្រ។

ចាប់ផ្តើមជាមួយវិធីសាស្ត្រ callback ``_init()`` ដែលម៉ាស៊ីននឹងហៅនៅពេល
បង្កើតវត្ថុនៅក្នុងអង្គចងចាំ។ តាមពីក្រោយដោយ callback ``_ready()`` ដែល Godot
ហៅនៅពេលវាបន្ថែមណូដទៅក្នុង scene tree។

អនុគមន៍ទាំងនេះគួរតែមកមុន ព្រោះវាបង្ហាញពីរបៀបដែលវត្ថុត្រូវបាន
ចាប់ផ្តើម។

Built-in virtual callbacks ផ្សេងទៀត ដូចជា ``_unhandled_input()`` និង
``_physics_process`` គួរតែមកបន្ទាប់។ ទាំងនេះគ្រប់គ្រងរង្វិលជុំមេរបស់វត្ថុ និង
អន្តរកម្មជាមួយម៉ាស៊ីនហ្គេម។

ចំណុចប្រទាក់ដែលនៅសល់របស់ថ្នាក់ វិធីសាស្ត្រ public និង private មកបន្ទាប់ពីនោះ
តាមលំដាប់នោះ។

::

    func _init():
        add_to_group("state_machine")


    func _ready():
        state_changed.connect(_on_state_changed)
        _state.enter()


    func _unhandled_input(event):
        _state.unhandled_input(event)


    func transition_to(target_state_path, msg={}):
        if not has_node(target_state_path):
            return

        var target_state = get_node(target_state_path)
        assert(target_state.is_composite == false)

        _state.exit()
        self._state = target_state
        _state.enter(msg)
        Events.player_state_changed.emit(_state.name)


    func _on_state_changed(previous, new):
        print("state changed")
        state_changed.emit()


ការកំណត់ប្រភេទថេរ (Static typing)
----------------------------------

GDScript គាំទ្រ :ref:`ការកំណត់ប្រភេទថេរជាជម្រើស <doc_gdscript_static_typing>`។

ប្រភេទដែលបានប្រកាស (Declared types)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីប្រកាសប្រភេទនៃអថេរ សូមប្រើ ``<variable>: <type>``៖

::

    var health: int = 0

ដើម្បីប្រកាសប្រភេទត្រឡប់នៃអនុគមន៍ សូមប្រើ ``-> <type>``៖

::

    func heal(amount: int) -> void:

ប្រភេទដែលបានសន្និដ្ឋាន (Inferred types)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ក្នុងករណីភាគច្រើន អ្នកអាចឱ្យកម្មវិធីចងក្រងសន្និដ្ឋានប្រភេទដោយប្រើ ``:=``។
ចូលចិត្ត ``:=`` នៅពេលដែលប្រភេទត្រូវបានសរសេរនៅលើបន្ទាត់ដូចគ្នានឹងការផ្តល់តម្លៃ
បើមិនដូច្នោះទេ ចូលចិត្តសរសេរប្រភេទឱ្យច្បាស់លាស់។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    # The type can be int or float, and thus should be stated explicitly.
    var health: int = 0

    # The type is clearly inferred as Vector3.
    var direction := Vector3(1, 2, 3)

បញ្ចូល type hint នៅពេលដែលប្រភេទមិនច្បាស់លាស់ ហើយ
លុបចោល type hint នៅពេលដែលវាលើសតម្រូវការ (redundant)។

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    # Typed as int, but it could be that float was intended.
    var health := 0

    # The type hint has redundant information.
    var direction: Vector3 = Vector3(1, 2, 3)

    # What type is this? It's not immediately clear to the reader, so it's bad.
    var value := complex_function()

ក្នុងករណីខ្លះ ប្រភេទត្រូវតែបញ្ជាក់ឱ្យច្បាស់លាស់ បើមិនដូច្នោះទេ ឥរិយាបថ
នឹងមិនដូចការរំពឹងទុកឡើយ ព្រោះកម្មវិធីចងក្រងនឹងអាចប្រើបានតែ
ប្រភេទត្រឡប់របស់អនុគមន៍ប៉ុណ្ណោះ។ ឧទាហរណ៍ ``get_node()`` មិនអាចសន្និដ្ឋានប្រភេទបានទេ
លុះត្រាតែឈុត ឬឯកសារនៃណូដត្រូវបានផ្ទុកនៅក្នុងអង្គចងចាំ។ ក្នុងករណីនេះ អ្នក
គួរតែកំណត់ប្រភេទឱ្យច្បាស់លាស់។

**ល្អ (Good)**៖

.. rst-class:: code-example-good

::

    @onready var health_bar: ProgressBar = get_node("UI/LifeBar")

**មិនល្អ (Bad)**៖

.. rst-class:: code-example-bad

::

    # The compiler can't infer the exact type and will use Node
    # instead of ProgressBar.
    @onready var health_bar := get_node("UI/LifeBar")

ម្យ៉ាងទៀត អ្នកអាចប្រើពាក្យគន្លឹះ ``as`` ដើម្បីបំប្លែងប្រភេទត្រឡប់ ហើយ
ប្រភេទនោះនឹងត្រូវបានប្រើដើម្បីសន្និដ្ឋានប្រភេទនៃអថេរ។

.. rst-class:: code-example-good

::

    @onready var health_bar := get_node("UI/LifeBar") as ProgressBar
    # health_bar will be typed as ProgressBar


.. note::

    ជម្រើសនេះត្រូវបានចាត់ទុកថាមាន :ref:`សុវត្ថិភាពប្រភេទ <doc_gdscript_static_typing_safe_lines>` ច្រើនជាង type hints
    ប៉ុន្តែក៏មានសុវត្ថិភាព null តិចជាងដែរ ព្រោះវាបំប្លែងអថេរទៅជា ``null`` ដោយស្ងៀមស្ងាត់ក្នុងករណីមិនត្រូវគ្នានៃប្រភេទនៅពេលដំណើរការ
    ដោយគ្មានកំហុស/ការព្រមាន។
