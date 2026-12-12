.. _doc_gdscript_static_typing:

ការកំណត់ប្រភេទថេរ (Static typing) នៅក្នុង GDScript
===================================================

នៅក្នុងមគ្គុទ្ទេសក៍នេះ អ្នកនឹងរៀន៖

- របៀបប្រើប្រាស់ការកំណត់ប្រភេទថេរនៅក្នុង GDScript;
- ថាប្រភេទថេរអាចជួយអ្នកជៀសវាងកំហុស (bugs);
- ថាការកំណត់ប្រភេទថេរធ្វើឱ្យបទពិសោធន៍របស់អ្នកជាមួយកម្មវិធីកែសម្រួលកាន់តែប្រសើរឡើង។

ទីកន្លែង និងរបៀបដែលអ្នកប្រើប្រាស់មុខងារភាសានេះគឺអាស្រ័យលើអ្នកទាំងស្រុង៖ អ្នកអាចប្រើវា
តែនៅក្នុងឯកសារ GDScript សំខាន់ៗមួយចំនួន ប្រើវានៅគ្រប់ទីកន្លែង ឬមិនប្រើវាសោះ។

ប្រភេទថេរអាចត្រូវបានប្រើលើអថេរ ចំនួនថេរ អនុគមន៍ ប៉ារ៉ាម៉ែត្រ
និងប្រភេទត្រឡប់ (return types)។

ទិដ្ឋភាពសង្ខេបអំពីការកំណត់ប្រភេទថេរ
------------------------------------

ជាមួយនឹងការកំណត់ប្រភេទថេរ GDScript អាចរកឃើញកំហុសបានច្រើនជាងមុនដោយមិនចាំបាច់ដំណើរការកូដឡើយ។
ម្យ៉ាងទៀត type hints ផ្តល់ឱ្យអ្នក និងមិត្តរួមក្រុមរបស់អ្នកនូវព័ត៌មានបន្ថែមនៅពេលអ្នកកំពុងធ្វើការ
ព្រោះប្រភេទនៃអាគុយម៉ង់នឹងបង្ហាញឡើងនៅពេលអ្នកហៅវិធីសាស្ត្រ។ ការកំណត់ប្រភេទថេរធ្វើឱ្យ
ការបំពេញកូដស្វ័យប្រវត្តិរបស់កម្មវិធីកែសម្រួល និង :ref:`ឯកសារ <doc_gdscript_documentation_comments>`
នៃស្គ្រីបរបស់អ្នកកាន់តែប្រសើរឡើង។

ស្រមៃថាអ្នកកំពុងសរសេរកម្មវិធីប្រព័ន្ធសារពើភ័ណ្ឌ (inventory system)។ អ្នកសរសេរកូដថ្នាក់ ``Item``
បន្ទាប់មក ``Inventory``។ ដើម្បីបន្ថែមធាតុទៅក្នុងសារពើភ័ណ្ឌ អ្នកដែលធ្វើការជាមួយ
កូដរបស់អ្នកគួរតែបញ្ជូន ``Item`` ទៅកាន់វិធីសាស្ត្រ ``Inventory.add()`` ជានិច្ច។
ជាមួយប្រភេទ អ្នកអាចបង្ខំឱ្យធ្វើបែបនេះបាន៖

::

    class_name Inventory


    func add(reference: Item, amount: int = 1):
        var item := find_item(reference)
        if not item:
            item = _instance_item_from_db(reference)
        item.amount += amount

ប្រភេទថេរក៏ផ្តល់ឱ្យអ្នកនូវជម្រើសបំពេញកូដកាន់តែប្រសើរផងដែរ។ ខាងក្រោមនេះ អ្នកអាចឃើញ
ភាពខុសគ្នារវាងជម្រើសបំពេញកូដបែបថាមវន្ត និងបែបកំណត់ប្រភេទថេរ។

អ្នកប្រហែលជាធ្លាប់ជួបប្រទះការខ្វះខាតការណែនាំបំពេញស្វ័យប្រវត្តិបន្ទាប់ពីសញ្ញាចុច៖

.. figure:: img/typed_gdscript_code_completion_dynamic.webp
    :alt: ជម្រើសបំពេញកូដសម្រាប់កូដកំណត់ប្រភេទថាមវន្ត។

នេះគឺដោយសារកូដថាមវន្ត។ Godot មិនអាចដឹងថាប្រភេទតម្លៃអ្វីដែលអ្នកកំពុងបញ្ជូន
ទៅឱ្យអនុគមន៍នោះទេ។ ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកសរសេរប្រភេទឱ្យច្បាស់លាស់ អ្នកនឹងទទួលបាន
វិធីសាស្ត្រ លក្ខណៈសម្បត្តិ ចំនួនថេរ ។ល។ ទាំងអស់ពីតម្លៃនោះ៖

.. figure:: img/typed_gdscript_code_completion_typed.webp
    :alt: ជម្រើសបំពេញកូដសម្រាប់កូដកំណត់ប្រភេទថេរ។

.. tip::

    ប្រសិនបើអ្នកចូលចិត្តការកំណត់ប្រភេទថេរ យើងសូមណែនាំឱ្យបើកការកំណត់កម្មវិធីកែសម្រួល
    **Text Editor > Completion > Add Type Hints**។ សូមពិចារណាផងដែរក្នុងការបើក
    `ការព្រមានមួយចំនួន <ប្រព័ន្ធព្រមាន_>`_ ដែលត្រូវបានបិទតាមលំនាំដើម។

.. UPDATE: Planned feature. If JIT/AOT are implemented, update this paragraph.

ម្យ៉ាងទៀត GDScript ដែលបានកំណត់ប្រភេទធ្វើឱ្យដំណើរការកាន់តែប្រសើរឡើងដោយប្រើ opcodes ដែលបានបង្កើនប្រសិទ្ធភាពនៅពេលដែលប្រភេទ operand/argument
ត្រូវបានដឹងនៅពេលចងក្រង។ ការបង្កើនប្រសិទ្ធភាព GDScript បន្ថែមទៀតត្រូវបានគ្រោងទុកនាពេលអនាគត
ដូចជាការចងក្រង JIT/AOT ជាដើម។

ជារួម ការសរសេរកម្មវិធីដែលកំណត់ប្រភេទផ្តល់ឱ្យអ្នកនូវបទពិសោធន៍ដែលមានរចនាសម្ព័ន្ធកាន់តែច្បាស់។ វា
ជួយការពារកំហុស និងធ្វើឱ្យទិដ្ឋភាពនៃការសរសេរឯកសារដោយខ្លួនឯងនៃស្គ្រីបរបស់អ្នកកាន់តែប្រសើរឡើង។
នេះមានប្រយោជន៍ជាពិសេសនៅពេលអ្នកកំពុងធ្វើការជាក្រុម ឬលើគម្រោងរយៈពេលវែង៖ ការសិក្សាបានបង្ហាញថា
អ្នកអភិវឌ្ឍន៍ចំណាយពេលភាគច្រើនរបស់ពួកគេដើម្បីអានកូដរបស់អ្នកដទៃ ឬស្គ្រីបដែលពួកគេបានសរសេរកាលពីអតីតកាល
ហើយភ្លេចបាត់ទៅហើយ។ កូដកាន់តែច្បាស់ និងមានរចនាសម្ព័ន្ធកាន់តែល្អ វាកាន់តែងាយយល់លឿន
ហើយអ្នកអាចឆ្ពោះទៅមុខបានកាន់តែលឿន។

របៀបប្រើប្រាស់ការកំណត់ប្រភេទថេរ
--------------------------------

ដើម្បីកំណត់ប្រភេទនៃអថេរ ប៉ារ៉ាម៉ែត្រ ឬចំនួនថេរ សូមសរសេរសញ្ញាចុចពីរ (colon) បន្ទាប់ពីឈ្មោះ
តាមពីក្រោយដោយប្រភេទរបស់វា។ ឧ. ``var health: int``។ នេះបង្ខំឱ្យប្រភេទនៃអថេរ
នៅដដែលជានិច្ច៖

::

    var damage: float = 10.5
    const MOVE_SPEED: float = 50.0
    func sum(a: float = 0.0, b: float = 0.0) -> float:
        return a + b

Godot នឹងព្យាយាមសន្និដ្ឋានប្រភេទនៅពេលអ្នកសរសេរសញ្ញាចុចពីរ ប៉ុន្តែលុបចោលប្រភេទ៖

::

    var damage := 10.5
    const MOVE_SPEED := 50.0
    func sum(a := 0.0, b := 0.0) -> float:
        return a + b

.. note::

    1. គ្មានភាពខុសគ្នារវាង ``=`` និង ``:=`` សម្រាប់ចំនួនថេរទេ។
    2. អ្នកមិនចាំបាច់សរសេរ type hints សម្រាប់ចំនួនថេរទេ ព្រោះ Godot កំណត់វាដោយស្វ័យប្រវត្តិ
       ពីតម្លៃដែលបានផ្តល់ឱ្យ។ ប៉ុន្តែអ្នកនៅតែអាចធ្វើដូច្នេះបានដើម្បីធ្វើឱ្យគោលបំណងនៃកូដរបស់អ្នកកាន់តែច្បាស់។
       ម្យ៉ាងទៀត នេះមានប្រយោជន៍សម្រាប់អារេដែលកំណត់ប្រភេទ (ដូចជា ``const A: Array[int] = [1, 2, 3]``)
       ដោយសារអារេដែលមិនកំណត់ប្រភេទត្រូវបានប្រើតាមលំនាំដើម។

អ្វីដែលអាចជា type hint
~~~~~~~~~~~~~~~~~~~~~~~

ខាងក្រោមនេះគឺជាបញ្ជីពេញលេញនៃអ្វីដែលអាចប្រើជា type hint៖

1. ``Variant``។ ប្រភេទណាមួយ។ ក្នុងករណីភាគច្រើន នេះមិនខុសគ្នាច្រើនពីការប្រកាសដែលមិនកំណត់ប្រភេទទេ
   ប៉ុន្តែបង្កើនភាពងាយស្រួលអាន។ ជាប្រភេទត្រឡប់ វាបង្ខំឱ្យអនុគមន៍ត្រឡប់តម្លៃណាមួយឱ្យច្បាស់លាស់។
2. *(សម្រាប់តែប្រភេទត្រឡប់)* ``void``។ បង្ហាញថាអនុគមន៍មិនត្រឡប់តម្លៃណាមួយឡើយ។
3. :ref:`ប្រភេទភ្ជាប់មកជាមួយ <doc_gdscript_builtin_types>`។
4. ថ្នាក់ដើម (``Object``, ``Node``, ``Area2D``, ``Camera2D`` ។ល។)។
5. :ref:`ថ្នាក់សកល (Global classes) <doc_gdscript_basics_class_name>`។
6. :ref:`ថ្នាក់ខាងក្នុង (Inner classes) <doc_gdscript_basics_inner_classes>`។
7. enum សកល ដើម និងផ្ទាល់ខ្លួនដែលមានឈ្មោះ។ សូមចំណាំថាប្រភេទ enum គឺគ្រាន់តែជា ``int`` ប៉ុណ្ណោះ
   មិនមានការធានាថាតម្លៃនោះជាកម្មសិទ្ធិរបស់សំណុំតម្លៃ enum ឡើយ។
8. ចំនួនថេរ (រួមទាំងចំនួនថេរក្នុងស្រុក) ប្រសិនបើពួកវាផ្ទុកថ្នាក់ ឬ enum ដែលបាន preload។

អ្នកអាចប្រើថ្នាក់ណាមួយ រួមទាំងថ្នាក់ផ្ទាល់ខ្លួនរបស់អ្នកជាប្រភេទ។ មានវិធីពីរយ៉ាង
ដើម្បីប្រើពួកវានៅក្នុងស្គ្រីប។ វិធីទីមួយគឺត្រូវ preload ស្គ្រីបដែលអ្នកចង់ប្រើ
ជាប្រភេទនៅក្នុងចំនួនថេរមួយ៖

::

    const Rifle = preload("res://player/weapons/rifle.gd")
    var my_rifle: Rifle

វិធីទីពីរគឺត្រូវប្រើពាក្យគន្លឹះ ``class_name`` នៅពេលអ្នកបង្កើតស្គ្រីប។
សម្រាប់ឧទាហរណ៍ខាងលើ ``rifle.gd`` របស់អ្នកនឹងមានរូបរាងដូចនេះ៖

::

    class_name Rifle
    extends Node2D

ប្រសិនបើអ្នកប្រើ ``class_name`` Godot ចុះឈ្មោះប្រភេទ ``Rifle`` ជាសកលនៅក្នុងកម្មវិធីកែសម្រួល
ហើយអ្នកអាចប្រើវានៅគ្រប់ទីកន្លែង ដោយមិនចាំបាច់ preload វាទៅក្នុងចំនួនថេរឡើយ៖

::

    var my_rifle: Rifle

បញ្ជាក់ប្រភេទត្រឡប់នៃអនុគមន៍ដោយសញ្ញាព្រួញ ``->``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីកំណត់ប្រភេទត្រឡប់នៃអនុគមន៍ សូមសរសេរសញ្ញាដក និងសញ្ញាធំជាង ``->``
បន្ទាប់ពីការប្រកាសរបស់វា តាមពីក្រោយដោយប្រភេទត្រឡប់៖

::

    func _process(delta: float) -> void:
        pass

ប្រភេទ ``void`` មានន័យថាអនុគមន៍មិនត្រឡប់អ្វីទាំងអស់។ អ្នកអាចប្រើប្រភេទណាមួយក៏បាន
ដូចជាមួយអថេរដែរ៖

::

    func hit(damage: float) -> bool:
        health_points -= damage
        return health_points <= 0

អ្នកក៏អាចប្រើថ្នាក់ផ្ទាល់ខ្លួនរបស់អ្នកជាប្រភេទត្រឡប់ផងដែរ៖

::

    # Adds an item to the inventory and returns it.
    func add(reference: Item, amount: int) -> Item:
        var item: Item = find_item(reference)
        if not item:
            item = ItemDatabase.get_instance(reference)

        item.amount += amount
        return item

Covariance និង contravariance
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលទទួលមរតកវិធីសាស្ត្រថ្នាក់មូលដ្ឋាន អ្នកគួរតែអនុវត្តតាម `គោលការណ៍ជំនួស Liskov
<https://en.wikipedia.org/wiki/Liskov_substitution_principle>`__។

**Covariance៖** នៅពេលអ្នកទទួលមរតកវិធីសាស្ត្រមួយ អ្នកអាចបញ្ជាក់ប្រភេទត្រឡប់ដែល
ជាក់លាក់ជាង (**subtype**) វិធីសាស្ត្រមេ។

**Contravariance៖** នៅពេលអ្នកទទួលមរតកវិធីសាស្ត្រមួយ អ្នកអាចបញ្ជាក់ប្រភេទប៉ារ៉ាម៉ែត្រ
ដែលមិនសូវជាក់លាក់ (**supertype**) ជាងវិធីសាស្ត្រមេ។

ឧទាហរណ៍៖

::

    class_name Parent


    func get_property(param: Label) -> Node:
        # ...

::

    class_name Child extends Parent


    # `Control` is a supertype of `Label`.
    # `Node2D` is a subtype of `Node`.
    func get_property(param: Control) -> Node2D:
        # ...

បញ្ជាក់ប្រភេទធាតុនៃ ``Array``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីកំណត់ប្រភេទនៃ ``Array`` សូមព័ទ្ធជុំវិញឈ្មោះប្រភេទនៅក្នុង ``[]``។

ប្រភេទរបស់អារេអនុវត្តចំពោះអថេររង្វិលជុំ ``for`` ក៏ដូចជាសញ្ញាប្រមាណវិធីមួយចំនួនដូចជា
``[]``, ``[...] =`` (ការផ្តល់តម្លៃ) និង ``+``។ វិធីសាស្ត្រអារេ
(ដូចជា ``push_back``) និងសញ្ញាប្រមាណវិធីផ្សេងទៀត (ដូចជា ``==``)
នៅតែមិនកំណត់ប្រភេទ។ ប្រភេទភ្ជាប់មកជាមួយ ថ្នាក់ដើម និងផ្ទាល់ខ្លួន
និង enums អាចត្រូវបានប្រើជាប្រភេទធាតុ។ ប្រភេទអារេត្រួតគ្នា (ដូចជា ``Array[Array[int]]``)
មិនត្រូវបានគាំទ្រទេ។


::

    var scores: Array[int] = [10, 20, 30]
    var vehicles: Array[Node] = [$Car, $Plane]
    var items: Array[Item] = [Item.new()]
    var array_of_arrays: Array[Array] = [[], []]
    # var arrays: Array[Array[int]] -- disallowed

    for score in scores:
        # score has type `int`

    # The following would be errors:
    scores += vehicles
    var s: String = scores[0]
    scores[0] = "lots"

ចាប់ពី Godot 4.2 អ្នកក៏អាចបញ្ជាក់ប្រភេទសម្រាប់អថេររង្វិលជុំនៅក្នុងរង្វិលជុំ ``for`` ផងដែរ។
ឧទាហរណ៍ អ្នកអាចសរសេរ៖

::

    var names = ["John", "Marta", "Samantha", "Jimmy"]
    for name: String in names:
        pass

អារេនឹងនៅតែមិនកំណត់ប្រភេទ ប៉ុន្តែអថេរ ``name`` នៅក្នុងរង្វិលជុំ ``for``
នឹងតែងតែមានប្រភេទ ``String`` ជានិច្ច។

បញ្ជាក់ប្រភេទធាតុនៃ ``Dictionary``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីកំណត់ប្រភេទនៃសោ និងតម្លៃរបស់ ``Dictionary`` សូមព័ទ្ធជុំវិញឈ្មោះប្រភេទនៅក្នុង ``[]``
ហើយបំបែកប្រភេទសោ និងតម្លៃដោយសញ្ញាក្បៀស។

ប្រភេទតម្លៃរបស់វចនានុក្រមអនុវត្តចំពោះអថេររង្វិលជុំ ``for`` ក៏ដូចជាសញ្ញាប្រមាណវិធីមួយចំនួនដូចជា
``[]`` និង ``[...] =`` (ការផ្តល់តម្លៃ)។ វិធីសាស្ត្រវចនានុក្រមដែលត្រឡប់តម្លៃ
និងសញ្ញាប្រមាណវិធីផ្សេងទៀត (ដូចជា ``==``) នៅតែមិនកំណត់ប្រភេទ។ ប្រភេទភ្ជាប់មកជាមួយ ថ្នាក់ដើម
និងផ្ទាល់ខ្លួន និង enums អាចត្រូវបានប្រើជាប្រភេទធាតុ។ បណ្តុំកំណត់ប្រភេទត្រួតគ្នា
(ដូចជា ``Dictionary[String, Dictionary[String, int]]``) មិនត្រូវបានគាំទ្រទេ។


::

    var fruit_costs: Dictionary[String, int] = { "apple": 5, "orange": 10 }
    var vehicles: Dictionary[String, Node] = { "car": $Car, "plane": $Plane }
    var item_tiles: Dictionary[Vector2i, Item] = { Vector2i(0, 0): Item.new(), Vector2i(0, 1): Item.new() }
    var dictionary_of_dictionaries: Dictionary[String, Dictionary] = { { } }
    # var dicts: Dictionary[String, Dictionary[String, int]] -- disallowed

    for fruit in fruit_costs:
        # `fruit` has type `String`

    # The following would be errors:
    fruit_costs["pear"] += vehicles
    var s: String = fruit_costs["apple"]
    fruit_costs["orange"] = "lots"

ការបំប្លែងប្រភេទ (Type casting)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការបំប្លែងប្រភេទគឺជាគោលគំនិតសំខាន់មួយនៅក្នុងភាសាកំណត់ប្រភេទ។
Casting គឺជាការបំប្លែងតម្លៃពីប្រភេទមួយទៅប្រភេទមួយទៀត។

ស្រមៃថាមាន ``Enemy`` នៅក្នុងហ្គេមរបស់អ្នក ដែល ``extends Area2D``។ អ្នកចង់ឱ្យវាប៉ះទង្គិច
ជាមួយ ``Player`` ដែលជា ``CharacterBody2D`` មានស្គ្រីបឈ្មោះ ``PlayerController``
ភ្ជាប់ជាមួយវា។ អ្នកប្រើសញ្ញា ``body_entered`` ដើម្បីរកមើលការប៉ះទង្គិច។
ជាមួយកូដកំណត់ប្រភេទ body ដែលអ្នករកឃើញនឹងក្លាយជា ``PhysicsBody2D`` ទូទៅ
ហើយមិនមែន ``PlayerController`` របស់អ្នកនៅលើ callback ``_on_body_entered`` នោះទេ។

អ្នកអាចពិនិត្យមើលថាតើ ``PhysicsBody2D`` នេះជា ``Player`` របស់អ្នកឬអត់ជាមួយពាក្យគន្លឹះ ``as``
ហើយប្រើសញ្ញាចុចពីរ ``:`` ម្តងទៀតដើម្បីបង្ខំឱ្យអថេរប្រើប្រភេទនេះ។
នេះបង្ខំឱ្យអថេរជាប់ជាមួយប្រភេទ ``PlayerController``៖

::

    func _on_body_entered(body: PhysicsBody2D) -> void:
        var player := body as PlayerController
        if not player:
            return

        player.damage()

ដោយសារយើងកំពុងដោះស្រាយជាមួយប្រភេទផ្ទាល់ខ្លួន ប្រសិនបើ ``body`` មិន extend
``PlayerController`` ទេ អថេរ ``player`` នឹងត្រូវបានកំណត់ទៅ ``null``។
យើងអាចប្រើវាដើម្បីពិនិត្យមើលថាតើ body គឺជា player ឬអត់។ យើងក៏នឹងទទួលបាន
ការបំពេញស្វ័យប្រវត្តិពេញលេញលើអថេរ player ដោយសារការបំប្លែងប្រភេទនោះផងដែរ។

.. note::

    ពាក្យគន្លឹះ ``as`` បំប្លែងអថេរទៅជា ``null`` ដោយស្ងៀមស្ងាត់ក្នុងករណីមិនត្រូវគ្នានៃប្រភេទ
    នៅពេលដំណើរការ ដោយគ្មានកំហុស/ការព្រមាន។ ខណៈពេលដែលនេះអាចងាយស្រួល
    ក្នុងករណីខ្លះ វាក៏អាចនាំឱ្យមានកំហុសផងដែរ។ ប្រើពាក្យគន្លឹះ ``as`` លុះត្រាតែ
    ឥរិយាបថនេះត្រូវបានបម្រុងទុក។ ជម្រើសដែលមានសុវត្ថិភាពជាងគឺប្រើពាក្យគន្លឹះ ``is``៖

    ::

        if not (body is PlayerController):
            push_error("Bug: body is not PlayerController.")

        var player: PlayerController = body
        if not player:
            return

        player.damage()

    អ្នកក៏អាចសម្រួលកូដដោយប្រើសញ្ញាប្រមាណវិធី ``is not`` ផងដែរ៖

    ::

        if body is not PlayerController:
            push_error("Bug: body is not PlayerController")

    ម្យ៉ាងទៀត អ្នកអាចប្រើសេចក្តីថ្លែងការណ៍ ``assert()``៖

    ::

        assert(body is PlayerController, "Bug: body is not PlayerController.")

        var player: PlayerController = body
        if not player:
            return

        player.damage()


.. note::

    ប្រសិនបើអ្នកព្យាយាមបំប្លែងជាមួយប្រភេទភ្ជាប់មកជាមួយ ហើយវាបរាជ័យ Godot នឹងបោះកំហុស (throw an error)។

.. _doc_gdscript_static_typing_safe_lines:

បន្ទាត់សុវត្ថិភាព (Safe lines)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

អ្នកក៏អាចប្រើការបំប្លែងប្រភេទដើម្បីធានាបន្ទាត់សុវត្ថិភាពផងដែរ។ បន្ទាត់សុវត្ថិភាពគឺជាឧបករណ៍សម្រាប់ប្រាប់អ្នក
នៅពេលដែលបន្ទាត់កូដមិនច្បាស់លាស់មានសុវត្ថិភាពប្រភេទ (type-safe)។ ដោយសារអ្នកអាចលាយបញ្ចូលគ្នារវាងកូដកំណត់ប្រភេទ
និងកូដថាមវន្ត ពេលខ្លះ Godot មិនមានព័ត៌មានគ្រប់គ្រាន់ដើម្បីដឹងថាតើ
សេចក្តីណែនាំមួយនឹងបង្កកំហុសឬអត់នៅពេលដំណើរការ។

រឿងនេះកើតឡើងនៅពេលអ្នកទទួលបាន child node។ សូមយក timer ជាឧទាហរណ៍៖
ជាមួយកូដថាមវន្ត អ្នកអាចទទួលបានណូដដោយ ``$Timer``។ GDScript គាំទ្រ
`duck-typing <https://stackoverflow.com/a/4205163/8125343>`__
ដូច្នេះទោះបីជា timer របស់អ្នកជាប្រភេទ ``Timer`` ក៏ដោយ វាក៏ជា ``Node`` និង
``Object`` ផងដែរ ដែលជាថ្នាក់ពីរដែលវា extend។ ជាមួយ GDScript ថាមវន្ត អ្នកក៏មិន
ខ្វល់ពីប្រភេទរបស់ណូដដែរ ដរាបណាវាមានវិធីសាស្ត្រដែលអ្នកត្រូវហៅ។

អ្នកអាចប្រើការបំប្លែងប្រភេទដើម្បីប្រាប់ Godot ពីប្រភេទដែលអ្នករំពឹងទុកនៅពេលអ្នកទទួលបានណូដ៖
``($Timer as Timer)``, ``($Player as CharacterBody2D)`` ។ល។
Godot នឹងធានាថាប្រភេទនោះដំណើរការ ហើយប្រសិនបើដូច្នោះ លេខបន្ទាត់នឹងប្រែទៅជា
ពណ៌បៃតងនៅខាងឆ្វេងនៃកម្មវិធីកែសម្រួលស្គ្រីប។

.. figure:: img/typed_gdscript_safe_unsafe_line.webp
   :alt: បន្ទាត់មិនសុវត្ថិភាព ធៀបនឹង បន្ទាត់សុវត្ថិភាព

   បន្ទាត់មិនសុវត្ថិភាព (បន្ទាត់ទី ៧) ធៀបនឹង បន្ទាត់សុវត្ថិភាព (បន្ទាត់ទី ៦ និងទី ៨)

.. note::

    បន្ទាត់សុវត្ថិភាពមិនតែងតែមានន័យថាកូដល្អជាង ឬអាចទុកចិត្តបានជាងនោះទេ។ សូមមើលកំណត់សម្គាល់ខាងលើ
    អំពីពាក្យគន្លឹះ ``as``។ ឧទាហរណ៍៖

    ::

        @onready var node_1 := $Node1 as Type1 # Safe line.
        @onready var node_2: Type2 = $Node2 # Unsafe line.

    ទោះបីជាការប្រកាស ``node_2`` ត្រូវបានសម្គាល់ថាជាបន្ទាត់មិនសុវត្ថិភាពក៏ដោយ វាមានភាព
    អាចទុកចិត្តបានជាងការប្រកាស ``node_1``។ ព្រោះប្រសិនបើអ្នកផ្លាស់ប្តូរប្រភេទណូដ
    នៅក្នុងឈុត ហើយភ្លេចផ្លាស់ប្តូរវានៅក្នុងស្គ្រីបដោយអចេតនា កំហុស
    នឹងត្រូវបានរកឃើញភ្លាមៗនៅពេលឈុតត្រូវបានផ្ទុក។ មិនដូច ``node_1``
    ដែលនឹងត្រូវបានបំប្លែងទៅជា ``null`` ដោយស្ងៀមស្ងាត់ ហើយកំហុសនឹងត្រូវបានរកឃើញនៅពេលក្រោយ។

.. note::

    អ្នកអាចបិទបន្ទាត់សុវត្ថិភាព ឬផ្លាស់ប្តូរពណ៌របស់វានៅក្នុងការកំណត់កម្មវិធីកែសម្រួល។

កំណត់ប្រភេទ ឬថាមវន្ត៖ ប្រកាន់ខ្ជាប់រចនាប័ទ្មតែមួយ
----------------------------------------------------

GDScript កំណត់ប្រភេទ និង GDScript ថាមវន្តអាចរស់នៅជាមួយគ្នានៅក្នុងគម្រោងតែមួយ។ ប៉ុន្តែ
វាត្រូវបានណែនាំឱ្យប្រកាន់ខ្ជាប់រចនាប័ទ្មណាមួយដើម្បីភាពស៊ីសង្វាក់គ្នានៅក្នុងមូលដ្ឋានកូដរបស់អ្នក
និងសម្រាប់មិត្តរួមការងាររបស់អ្នក។ វាកាន់តែងាយស្រួលសម្រាប់អ្នករាល់គ្នាក្នុងការធ្វើការជាមួយគ្នា ប្រសិនបើអ្នកអនុវត្តតាម
គោលការណ៍ណែនាំដូចគ្នា ហើយលឿនជាងមុនក្នុងការអាន និងយល់កូដរបស់អ្នកដទៃ។

កូដកំណត់ប្រភេទត្រូវការការសរសេរច្រើនជាងបន្តិច ប៉ុន្តែអ្នកទទួលបានអត្ថប្រយោជន៍ដែលយើងបានពិភាក្សា
ខាងលើ។ ខាងក្រោមនេះជាឧទាហរណ៍នៃស្គ្រីបទទេដូចគ្នា នៅក្នុងរចនាប័ទ្មថាមវន្ត៖

::

    extends Node


    func _ready():
        pass


    func _process(delta):
        pass

និងជាមួយការកំណត់ប្រភេទថេរ៖

::

    extends Node


    func _ready() -> void:
        pass


    func _process(delta: float) -> void:
        pass

ដូចដែលអ្នកអាចឃើញ អ្នកក៏អាចប្រើប្រភេទជាមួយវិធីសាស្ត្រនិម្មិតរបស់ម៉ាស៊ីនផងដែរ។
Signal callbacks ដូចវិធីសាស្ត្រណាមួយដែរ ក៏អាចប្រើប្រភេទបានផងដែរ។ ខាងក្រោមនេះជាសញ្ញា ``body_entered``
នៅក្នុងរចនាប័ទ្មថាមវន្ត៖

::

    func _on_area_2d_body_entered(body):
        pass

និង callback ដូចគ្នា ជាមួយ type hints៖

::

    func _on_area_2d_body_entered(body: PhysicsBody2D) -> void:
        pass

ប្រព័ន្ធព្រមាន
--------------

.. note::

    ឯកសារលម្អិតអំពីប្រព័ន្ធព្រមាន GDScript ត្រូវបានផ្លាស់ទីទៅ
    :ref:`doc_gdscript_warning_system`។

Godot ផ្តល់ឱ្យអ្នកនូវការព្រមានអំពីកូដរបស់អ្នកនៅពេលអ្នកសរសេរវា។ ម៉ាស៊ីនកំណត់អត្តសញ្ញាណ
ផ្នែកនៃកូដរបស់អ្នកដែលអាចនាំឱ្យមានបញ្ហានៅពេលដំណើរការ ប៉ុន្តែអនុញ្ញាតឱ្យអ្នកសម្រេចចិត្ត
ថាតើអ្នកចង់ទុកកូដដដែលឬអត់។

យើងមានការព្រមានមួយចំនួនដែលផ្តោតជាពិសេសទៅលើអ្នកប្រើប្រាស់ GDScript កំណត់ប្រភេទ។
តាមលំនាំដើម ការព្រមានទាំងនេះត្រូវបានបិទ អ្នកអាចបើកពួកវានៅក្នុង ការកំណត់គម្រោង
(**Debug > GDScript** ត្រូវប្រាកដថា **Advanced Settings** ត្រូវបានបើក)។

អ្នកអាចបើកការព្រមាន ``UNTYPED_DECLARATION`` ប្រសិនបើអ្នកចង់ប្រើ
ប្រភេទថេរជានិច្ច។ លើសពីនេះ អ្នកអាចបើកការព្រមាន ``INFERRED_DECLARATION``
ប្រសិនបើអ្នកចូលចិត្តវាក្យសម្ព័ន្ធដែលងាយស្រួលអាន និងអាចទុកចិត្តបានជាង ប៉ុន្តែវែងជាងបន្តិច។

ការព្រមាន ``UNSAFE_*`` ធ្វើឱ្យប្រតិបត្តិការមិនសុវត្ថិភាពកាន់តែគួរឱ្យកត់សម្គាល់ជាងបន្ទាត់មិនសុវត្ថិភាព។
បច្ចុប្បន្ន ការព្រមាន ``UNSAFE_*`` មិនគ្របដណ្តប់គ្រប់ករណីទាំងអស់ដែលបន្ទាត់មិនសុវត្ថិភាពគ្របដណ្តប់នោះទេ។

ប្រតិបត្តិការមិនសុវត្ថិភាពទូទៅ និងវិធីសុវត្ថិភាពដែលត្រូវគ្នារបស់ពួកវា
---------------------------------------------------------------------

វិធីសាស្ត្រវិសាលភាពសកល (Global scope methods)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

វិធីសាស្ត្រវិសាលភាពសកលខាងក្រោមមិនត្រូវបានកំណត់ប្រភេទថេរទេ ប៉ុន្តែពួកវាមាន
វិធីសាស្ត្រសមមូលដែលបានកំណត់ប្រភេទ។ វិធីសាស្ត្រទាំងនេះត្រឡប់តម្លៃដែលបានកំណត់ប្រភេទថេរ៖

+------------------------------------------------------+-------------------------------------------------------------------------------------+
| វិធីសាស្ត្រ                                          | សមមូលដែលបានកំណត់ប្រភេទថេរ                                                           |
+======================================================+=====================================================================================+
| :ref:`abs()<class_@GlobalScope_method_abs>`          | | :ref:`absf() <class_@GlobalScope_method_absf>`,                                   |
|                                                      |   :ref:`absi() <class_@GlobalScope_method_absi>`                                    |
|                                                      | | :ref:`Vector2.abs() <class_Vector2_method_abs>`,                                  |
|                                                      |   :ref:`Vector2i.abs() <class_Vector2i_method_abs>`                                 |
|                                                      | | :ref:`Vector3.abs() <class_Vector3_method_abs>`,                                  |
|                                                      |   :ref:`Vector3i.abs() <class_Vector3i_method_abs>`                                 |
|                                                      | | :ref:`Vector4.abs() <class_Vector4_method_abs>`,                                  |
|                                                      |   :ref:`Vector4i.abs() <class_Vector4i_method_abs>`                                 |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`ceil() <class_@GlobalScope_method_ceil>`       | | :ref:`ceilf() <class_@GlobalScope_method_ceilf>`,                                 |
|                                                      |   :ref:`ceili() <class_@GlobalScope_method_ceili>`                                  |
|                                                      | | :ref:`Vector2.ceil() <class_Vector2_method_ceil>`                                 |
|                                                      | | :ref:`Vector3.ceil() <class_Vector3_method_ceil>`                                 |
|                                                      | | :ref:`Vector4.ceil() <class_Vector4_method_ceil>`                                 |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`clamp() <class_@GlobalScope_method_clamp>`     | | :ref:`clampf() <class_@GlobalScope_method_clampf>`,                               |
|                                                      |   :ref:`clampi() <class_@GlobalScope_method_clampi>`                                |
|                                                      | | :ref:`Vector2.clamp() <class_Vector2_method_clamp>`,                              |
|                                                      |   :ref:`Vector2i.clamp() <class_Vector2i_method_clamp>`                             |
|                                                      | | :ref:`Vector3.clamp() <class_Vector3_method_clamp>`,                              |
|                                                      |   :ref:`Vector3i.clamp() <class_Vector3i_method_clamp>`                             |
|                                                      | | :ref:`Vector4.clamp() <class_Vector4_method_clamp>`,                              |
|                                                      |   :ref:`Vector4i.clamp() <class_Vector4i_method_clamp>`                             |
|                                                      | | :ref:`Color.clamp() <class_Color_method_clamp>`                                   |
|                                                      | | (``clamp()`` គ្មានប្រភេទមិនដំណើរការលើ Color ទេ)                                   |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`floor() <class_@GlobalScope_method_floor>`     | | :ref:`floorf() <class_@GlobalScope_method_floorf>`,                               |
|                                                      |   :ref:`floori() <class_@GlobalScope_method_floori>`                                |
|                                                      | | :ref:`Vector2.floor() <class_Vector2_method_floor>`                               |
|                                                      | | :ref:`Vector3.floor() <class_Vector3_method_floor>`                               |
|                                                      | | :ref:`Vector4.floor() <class_Vector4_method_floor>`                               |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`lerp() <class_@GlobalScope_method_lerp>`       | | :ref:`lerpf() <class_@GlobalScope_method_lerpf>`                                  |
|                                                      | | :ref:`Vector2.lerp() <class_Vector2_method_lerp>`                                 |
|                                                      | | :ref:`Vector3.lerp() <class_Vector3_method_lerp>`                                 |
|                                                      | | :ref:`Vector4.lerp() <class_Vector4_method_lerp>`                                 |
|                                                      | | :ref:`Color.lerp() <class_Color_method_lerp>`                                     |
|                                                      | | :ref:`Quaternion.slerp() <class_Quaternion_method_slerp>`                         |
|                                                      | | :ref:`Basis.slerp() <class_Basis_method_slerp>`                                   |
|                                                      | | :ref:`Transform2D.interpolate_with() <class_Transform2D_method_interpolate_with>` |
|                                                      | | :ref:`Transform3D.interpolate_with() <class_Transform3D_method_interpolate_with>` |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`round() <class_@GlobalScope_method_round>`     | | :ref:`roundf() <class_@GlobalScope_method_roundf>`,                               |
|                                                      |   :ref:`roundi() <class_@GlobalScope_method_roundi>`                                |
|                                                      | | :ref:`Vector2.round() <class_Vector2_method_round>`                               |
|                                                      | | :ref:`Vector3.round() <class_Vector3_method_round>`                               |
|                                                      | | :ref:`Vector4.round() <class_Vector4_method_round>`                               |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`sign() <class_@GlobalScope_method_sign>`       | | :ref:`signf() <class_@GlobalScope_method_signf>`                                  |
|                                                      | | :ref:`signi() <class_@GlobalScope_method_signi>`                                  |
|                                                      | | :ref:`Vector2.sign() <class_Vector2_method_sign>`,                                |
|                                                      |   :ref:`Vector2i.sign() <class_Vector2i_method_sign>`                               |
|                                                      | | :ref:`Vector3.sign() <class_Vector3_method_sign>`,                                |
|                                                      |   :ref:`Vector3i.sign() <class_Vector3i_method_sign>`                               |
|                                                      | | :ref:`Vector4.sign() <class_Vector4_method_sign>`,                                |
|                                                      |   :ref:`Vector4i.sign() <class_Vector4i_method_sign>`                               |
+------------------------------------------------------+-------------------------------------------------------------------------------------+
| :ref:`snapped() <class_@GlobalScope_method_snapped>` | | :ref:`snappedf() <class_@GlobalScope_method_snappedf>`                            |
|                                                      | | :ref:`snappedi() <class_@GlobalScope_method_snappedi>`                            |
|                                                      | | :ref:`Vector2.snapped() <class_Vector2_method_snapped>`,                          |
|                                                      |   :ref:`Vector2i.snapped() <class_Vector2i_method_snapped>`                         |
|                                                      | | :ref:`Vector3.snapped() <class_Vector3_method_snapped>`,                          |
|                                                      |   :ref:`Vector3i.snapped() <class_Vector3i_method_snapped>`                         |
|                                                      | | :ref:`Vector4.snapped() <class_Vector4_method_snapped>`,                          |
|                                                      |   :ref:`Vector4i.snapped() <class_Vector4i_method_snapped>`                         |
+------------------------------------------------------+-------------------------------------------------------------------------------------+

នៅពេលប្រើការកំណត់ប្រភេទថេរ សូមប្រើវិធីសាស្ត្រវិសាលភាពសកលដែលបានកំណត់ប្រភេទនៅពេលណាដែលអាចធ្វើទៅបាន។
នេះធានាថាអ្នកមានបន្ទាត់សុវត្ថិភាព និងទទួលបានអត្ថប្រយោជន៍ពីសេចក្តីណែនាំដែលបានកំណត់ប្រភេទសម្រាប់
ដំណើរការកាន់តែប្រសើរ។

ការព្រមាន ``UNSAFE_PROPERTY_ACCESS`` និង ``UNSAFE_METHOD_ACCESS``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ក្នុងឧទាហរណ៍នេះ យើងមានបំណងកំណត់លក្ខណៈសម្បត្តិ និងហៅវិធីសាស្ត្រនៅលើវត្ថុមួយ
ដែលមានស្គ្រីបភ្ជាប់ជាមួយ ``class_name MyScript`` ហើយដែល ``extends
Node2D``។ ប្រសិនបើយើងមានសេចក្តីយោងទៅកាន់វត្ថុជា ``Node2D`` (ឧទាហរណ៍
ដូចដែលវាត្រូវបានបញ្ជូនមកយើងដោយប្រព័ន្ធរូបវិទ្យា) យើងអាចពិនិត្យមើលជាមុនថាតើ
លក្ខណៈសម្បត្តិ និងវិធីសាស្ត្រមានឬអត់ ហើយបន្ទាប់មកកំណត់ និងហៅពួកវាប្រសិនបើមាន៖

::

    if "some_property" in node_2d:
        node_2d.some_property = 20  # Produces UNSAFE_PROPERTY_ACCESS warning.

    if node_2d.has_method("some_function"):
        node_2d.some_function()  # Produces UNSAFE_METHOD_ACCESS warning.

ទោះជាយ៉ាងណាក៏ដោយ កូដនេះនឹងបង្កើតការព្រមាន ``UNSAFE_PROPERTY_ACCESS`` និង
``UNSAFE_METHOD_ACCESS`` ដោយសារលក្ខណៈសម្បត្តិ និងវិធីសាស្ត្រមិនមានវត្តមាន
នៅក្នុងប្រភេទដែលបានយោង - ក្នុងករណីនេះគឺ ``Node2D``។ ដើម្បីធ្វើឱ្យប្រតិបត្តិការទាំងនេះ
មានសុវត្ថិភាព អ្នកអាចពិនិត្យមើលជាមុនថាតើវត្ថុជាប្រភេទ ``MyScript`` ឬអត់ដោយប្រើ
ពាក្យគន្លឹះ ``is`` ហើយបន្ទាប់មកប្រកាសអថេរដែលមានប្រភេទ ``MyScript``
ដែលអ្នកអាចកំណត់លក្ខណៈសម្បត្តិ និងហៅវិធីសាស្ត្ររបស់វាបាន៖

::

    if node_2d is MyScript:
        var my_script: MyScript = node_2d
        my_script.some_property = 20
        my_script.some_function()

ម្យ៉ាងទៀត អ្នកអាចប្រកាសអថេរ ហើយប្រើសញ្ញាប្រមាណវិធី ``as`` ដើម្បីព្យាយាម
បំប្លែងវត្ថុ។ បន្ទាប់មក អ្នកនឹងចង់ពិនិត្យមើលថាតើការបំប្លែងប្រភេទបានជោគជ័យឬអត់
ដោយបញ្ជាក់ថាអថេរត្រូវបានផ្តល់តម្លៃ៖

::

    var my_script := node_2d as MyScript
    if my_script != null:
        my_script.some_property = 20
        my_script.some_function()

ការព្រមាន ``UNSAFE_CAST``
~~~~~~~~~~~~~~~~~~~~~~~~~

ក្នុងឧទាហរណ៍នេះ យើងចង់ឱ្យ label ដែលភ្ជាប់ទៅនឹងវត្ថុដែលចូលក្នុងតំបន់ប៉ះទង្គិចរបស់យើង
បង្ហាញឈ្មោះតំបន់។ នៅពេលវត្ថុចូលក្នុងតំបន់ប៉ះទង្គិច ប្រព័ន្ធរូបវិទ្យាបញ្ជូនសញ្ញាជាមួយវត្ថុ ``Node2D``
ហើយដំណោះស្រាយត្រង់ទៅត្រង់មកបំផុត (ប៉ុន្តែមិនបានកំណត់ប្រភេទថេរ) ដើម្បីធ្វើអ្វីដែលយើងចង់បាន
អាចសម្រេចបានដូចនេះ៖

::

    func _on_body_entered(body: Node2D) -> void:
        body.label.text = name  # Produces UNSAFE_PROPERTY_ACCESS warning.

បំណែកកូដនេះបង្កើតការព្រមាន ``UNSAFE_PROPERTY_ACCESS`` ដោយសារ
``label`` មិនត្រូវបានកំណត់នៅក្នុង ``Node2D``។ ដើម្បីដោះស្រាយបញ្ហានេះ យើងអាចពិនិត្យមើលជាមុនថាតើ
លក្ខណៈសម្បត្តិ ``label`` មានឬអត់ ហើយបំប្លែងវាទៅជាប្រភេទ ``Label`` មុននឹងកំណត់លក្ខណៈសម្បត្តិ text របស់វា
ដូចខាងក្រោម៖

::

    func _on_body_entered(body: Node2D) -> void:
        if "label" in body:
            (body.label as Label).text = name  # Produces UNSAFE_CAST warning.

ទោះជាយ៉ាងណាក៏ដោយ នេះបង្កើតការព្រមាន ``UNSAFE_CAST`` ដោយសារ ``body.label`` គឺជា
ប្រភេទ ``Variant``។ ដើម្បីទទួលបានលក្ខណៈសម្បត្តិក្នុងប្រភេទដែលអ្នកចង់បានដោយសុវត្ថិភាព អ្នកអាចប្រើ
វិធីសាស្ត្រ ``Object.get()`` ដែលត្រឡប់វត្ថុជាតម្លៃ ``Variant`` ឬត្រឡប់ ``null``
ប្រសិនបើលក្ខណៈសម្បត្តិមិនមាន។ បន្ទាប់មក អ្នកអាចកំណត់ថាតើលក្ខណៈសម្បត្តិផ្ទុកវត្ថុនៃប្រភេទត្រឹមត្រូវឬអត់
ដោយប្រើពាក្យគន្លឹះ ``is`` ហើយចុងក្រោយប្រកាសអថេរដែលកំណត់ប្រភេទថេរជាមួយវត្ថុនោះ៖

::

    func _on_body_entered(body: Node2D) -> void:
        var label_variant: Variant = body.get("label")
        if label_variant is Label:
            var label: Label = label_variant
            label.text = name

ករណីដែលអ្នកមិនអាចបញ្ជាក់ប្រភេទបាន
-----------------------------------

.. UPDATE: Not supported. If nested types are supported, update this section.

ដើម្បីបញ្ចប់សេចក្តីផ្តើមនេះ សូមលើកឡើងពីករណីដែលអ្នកមិនអាចប្រើ type hints បាន។
នេះនឹងបង្កឱ្យមាន **កំហុសវាក្យសម្ព័ន្ធ (syntax error)**។

1. អ្នកមិនអាចបញ្ជាក់ប្រភេទនៃធាតុនីមួយៗនៅក្នុងអារេ ឬវចនានុក្រមបានទេ៖

::

        var enemies: Array = [$Goblin: Enemy, $Zombie: Enemy]
        var character: Dictionary = {
            name: String = "Richard",
            money: int = 1000,
            inventory: Inventory = $Inventory,
        }

2. ប្រភេទត្រួតគ្នា (Nested types) មិនត្រូវបានគាំទ្រនាពេលបច្ចុប្បន្នទេ៖

::

        var teams: Array[Array[Character]] = []

សង្ខេប
------

.. UPDATE: Planned feature. If more optimizations (possibly JIT/AOT?) are
.. implemented, update this paragraph.

GDScript ដែលកំណត់ប្រភេទគឺជាឧបករណ៍ដ៏មានអានុភាព។ វាជួយអ្នកសរសេរកូដដែលមានរចនាសម្ព័ន្ធកាន់តែច្បាស់
ជៀសវាងកំហុសទូទៅ និងបង្កើតប្រព័ន្ធដែលអាចពង្រីកបាន និងអាចទុកចិត្តបាន។ ប្រភេទថេរ
ធ្វើឱ្យដំណើរការ GDScript កាន់តែប្រសើរឡើង ហើយការបង្កើនប្រសិទ្ធភាពបន្ថែមទៀតត្រូវបានគ្រោងទុកសម្រាប់ពេលអនាគត។
