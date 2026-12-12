.. _doc_gdscript_more_efficiently:

GDScript៖ សេចក្តីផ្តើមអំពីភាសាថាមវន្ត (Dynamic languages)
===========================================================

អំពីមេរៀននេះ
------------

មេរៀនបង្រៀននេះមានគោលបំណងជាឯកសារយោងរហ័សសម្រាប់របៀបប្រើប្រាស់ GDScript ឱ្យកាន់តែ
មានប្រសិទ្ធភាព។ វាផ្តោតលើករណីទូទៅជាក់លាក់ចំពោះភាសានេះ ប៉ុន្តែ
ក៏គ្របដណ្តប់ព័ត៌មានជាច្រើនអំពីភាសាដែលកំណត់ប្រភេទដោយថាមវន្ត (dynamically typed languages) ផងដែរ។

វាត្រូវបានបង្កើតឡើងដើម្បីមានប្រយោជន៍ជាពិសេសសម្រាប់អ្នកសរសេរកម្មវិធីដែលមានបទពិសោធន៍តិចតួច ឬគ្មានទាល់តែសោះ
ជាមួយភាសាដែលកំណត់ប្រភេទដោយថាមវន្ត។

លក្ខណៈថាមវន្ត
-------------

គុណសម្បត្តិ និងគុណវិបត្តិនៃការកំណត់ប្រភេទដោយថាមវន្ត
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

GDScript គឺជាភាសា Dynamically Typed។ ដូច្នេះ គុណសម្បត្តិចម្បងរបស់វាគឺ៖

-  ភាសានេះងាយស្រួលក្នុងការចាប់ផ្តើម។
-  កូដភាគច្រើនអាចត្រូវបានសរសេរ និងផ្លាស់ប្តូរយ៉ាងឆាប់រហ័ស និងគ្មានការរំខាន។
-  កូដងាយស្រួលអាន (មានភាពរញ៉េរញ៉ៃតិច)។
-  មិនចាំបាច់ចងក្រង (compile) ដើម្បីសាកល្បងឡើយ។
-  Runtime មានទំហំតូច។
-  វាមាន duck-typing និង polymorphism ដោយធម្មជាតិ។

ខណៈពេលដែលគុណវិបត្តិចម្បងគឺ៖

-  ដំណើរការយឺតជាងភាសាដែលកំណត់ប្រភេទថេរ (statically typed languages)។
-  ពិបាកក្នុងការកែសម្រួលរចនាសម្ព័ន្ធ (refactor) (និមិត្តសញ្ញាមិនអាចតាមដានបាន)។
-  កំហុសមួយចំនួនដែលជាធម្មតាត្រូវបានរកឃើញនៅពេលចងក្រងនៅក្នុងភាសាកំណត់ប្រភេទថេរ
   នឹងលេចឡើងតែនៅពេលដំណើរការកូដប៉ុណ្ណោះ (ដោយសារការញែកកន្សោមមានភាពតឹងរ៉ឹងជាង)។
-  ភាពបត់បែនតិចជាងសម្រាប់ការបំពេញកូដស្វ័យប្រវត្តិ (ប្រភេទអថេរខ្លះត្រូវបានដឹងតែនៅពេលដំណើរការប៉ុណ្ណោះ)។

តាមការពិត នេះមានន័យថា Godot ដែលប្រើជាមួយ GDScript គឺជាការរួមបញ្ចូលគ្នា
ដែលត្រូវបានរចនាឡើងដើម្បីបង្កើតហ្គេមយ៉ាងឆាប់រហ័ស និងមានប្រសិទ្ធភាព។ សម្រាប់ហ្គេមដែល
ត្រូវការការគណនាខ្លាំង ហើយមិនអាចទទួលបានអត្ថប្រយោជន៍ពីឧបករណ៍ភ្ជាប់មកជាមួយរបស់ម៉ាស៊ីន
(ដូចជាប្រភេទ Vector, Physics Engine, បណ្ណាល័យគណិតវិទ្យា ។ល។) លទ្ធភាពនៃការប្រើប្រាស់ C++
ក៏មានផងដែរ។ នេះអនុញ្ញាតឱ្យអ្នកនៅតែបង្កើតផ្នែកភាគច្រើននៃហ្គេមជា GDScript
ហើយបន្ថែម C++ បន្តិចបន្តួចនៅក្នុងផ្នែកដែលត្រូវការបង្កើនល្បឿនដំណើរការ។

អថេរ និងការផ្តល់តម្លៃ
~~~~~~~~~~~~~~~~~~~~~

អថេរទាំងអស់នៅក្នុងភាសាកំណត់ប្រភេទដោយថាមវន្តគឺស្រដៀងនឹង "variant"។ នេះមានន័យថា
ប្រភេទរបស់ពួកវាមិនថេរទេ ហើយត្រូវបានកែប្រែតាមរយៈការផ្តល់តម្លៃ (assignment) ប៉ុណ្ណោះ។ ឧទាហរណ៍៖

ថេរ (Static)៖

.. code-block:: cpp

    int a; // Value uninitialized.
    a = 5; // This is valid.
    a = "Hi!"; // This is invalid.

ថាមវន្ត (Dynamic)៖

::

    var a # 'null' by default.
    a = 5 # Valid, 'a' becomes an integer.
    a = "Hi!" # Valid, 'a' changed to a string.

ជាអាគុយម៉ង់របស់អនុគមន៍៖
~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍ក៏មានលក្ខណៈថាមវន្តផងដែរ ដែលមានន័យថាពួកវាអាចត្រូវបានហៅជាមួយ
អាគុយម៉ង់ផ្សេងៗគ្នា ឧទាហរណ៍៖

ថេរ (Static)៖

.. code-block:: cpp

    void print_value(int value) {

        printf("value is %i\n", value);
    }

    [..]

    print_value(55); // Valid.
    print_value("Hello"); // Invalid.

ថាមវន្ត (Dynamic)៖

::

    func print_value(value):
        print(value)

    [..]

    print_value(55) # Valid.
    print_value("Hello") # Valid.

ទ្រនិច (Pointers) និងការយោង (Referencing)៖
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅក្នុងភាសាថេរ ដូចជា C ឬ C++ (និងកម្រិតខ្លះក្នុង Java និង C#)
មានភាពខុសគ្នារវាងអថេរ និងទ្រនិច/សេចក្តីយោងទៅកាន់អថេរ។
សេចក្តីយោងអនុញ្ញាតឱ្យវត្ថុត្រូវបានកែប្រែដោយអនុគមន៍ផ្សេងទៀត
ដោយបញ្ជូនសេចក្តីយោងទៅកាន់វត្ថុដើម។

នៅក្នុង C# ឬ Java អ្វីៗគ្រប់យ៉ាងដែលមិនមែនជាប្រភេទភ្ជាប់មកជាមួយ (int, float, ពេលខ្លះ String)
គឺតែងតែជាទ្រនិច ឬសេចក្តីយោង។ សេចក្តីយោងក៏ត្រូវបានប្រមូលសំរាម (garbage-collected) ដោយស្វ័យប្រវត្តិផងដែរ
ដែលមានន័យថាពួកវាត្រូវបានលុបចោលនៅពេលលែងប្រើប្រាស់។ ភាសាកំណត់ប្រភេទដោយថាមវន្ត
ក៏មានទំនោរប្រើប្រាស់គំរូអង្គចងចាំនេះផងដែរ។ ឧទាហរណ៍មួយចំនួន៖

-  C++៖

.. code-block:: cpp

    void use_class(SomeClass *instance) {

        instance->use();
    }

    void do_something() {

        SomeClass *instance = new SomeClass; // Created as pointer.
        use_class(instance); // Passed as pointer.
        delete instance; // Otherwise it will leak memory.
    }

-  Java៖

.. code-block:: java

    @Override
    public final void use_class(SomeClass instance) {

        instance.use();
    }

    public final void do_something() {

        SomeClass instance = new SomeClass(); // Created as reference.
        use_class(instance); // Passed as reference.
        // Garbage collector will get rid of it when not in
        // use and freeze your game randomly for a second.
    }

-  GDScript៖

::

    func use_class(instance): # Does not care about class type
        instance.use() # Will work with any class that has a ".use()" method.

    func do_something():
        var instance = SomeClass.new() # Created as reference.
        use_class(instance) # Passed as reference.
        # Will be unreferenced and deleted.

នៅក្នុង GDScript មានតែប្រភេទមូលដ្ឋាន (int, float, string និងប្រភេទ vector) ប៉ុណ្ណោះ
ដែលត្រូវបានបញ្ជូនតាមតម្លៃ (passed by value) ទៅកាន់អនុគមន៍ (តម្លៃត្រូវបានចម្លង)។ អ្វីៗផ្សេងទៀតទាំងអស់
(instances, arrays, dictionaries ។ល។) ត្រូវបានបញ្ជូនជាសេចក្តីយោង (reference)។ ថ្នាក់ដែលទទួលមរតកពី
:ref:`class_RefCounted` (លំនាំដើមប្រសិនបើគ្មានអ្វីត្រូវបានបញ្ជាក់)
នឹងត្រូវបានដោះលែងនៅពេលមិនប្រើប្រាស់ ប៉ុន្តែការគ្រប់គ្រងអង្គចងចាំដោយដៃក៏ត្រូវបានអនុញ្ញាតផងដែរ
ប្រសិនបើទទួលមរតកដោយផ្ទាល់ពី :ref:`class_Object`។

អារេ (Arrays)
-------------

អារេនៅក្នុងភាសាកំណត់ប្រភេទដោយថាមវន្តអាចផ្ទុកប្រភេទទិន្នន័យចម្រុះជាច្រើន
នៅខាងក្នុង ហើយតែងតែមានលក្ខណៈថាមវន្ត (អាចផ្លាស់ប្តូរទំហំបានគ្រប់ពេល)។
ប្រៀបធៀបឧទាហរណ៍អារេនៅក្នុងភាសាកំណត់ប្រភេទថេរ៖

.. code-block:: cpp

    int *array = new int[4]; // Create array.
    array[0] = 10; // Initialize manually.
    array[1] = 20; // Can't mix types.
    array[2] = 40;
    array[3] = 60;
    // Can't resize.
    use_array(array); // Passed as pointer.
    delete[] array; // Must be freed.

    // or

    std::vector<int> array;
    array.resize(4);
    array[0] = 10; // Initialize manually.
    array[1] = 20; // Can't mix types.
    array[2] = 40;
    array[3] = 60;
    array.resize(3); // Can be resized.
    use_array(array); // Passed reference or value.
    // Freed when stack ends.

និងនៅក្នុង GDScript៖

::

    var array = [10, "hello", 40, 60] # You can mix types.
    array.resize(3) # Can be resized.
    use_array(array) # Passed as reference.
    # Freed when no longer in use.

នៅក្នុងភាសាកំណត់ប្រភេទដោយថាមវន្ត អារេក៏អាចដើរតួជាប្រភេទទិន្នន័យផ្សេងទៀតផងដែរ
ដូចជាបញ្ជី (lists)៖

::

    var array = []
    array.append(4)
    array.append(5)
    array.pop_front()

ឬសំណុំគ្មានលំដាប់ (unordered sets)៖

::

    var a = 20
    if a in [10, 20, 30]:
        print("We have a winner!")

វចនានុក្រម (Dictionaries)
-------------------------

វចនានុក្រមគឺជាឧបករណ៍ដ៏មានអានុភាពនៅក្នុងភាសាកំណត់ប្រភេទដោយថាមវន្ត។ នៅក្នុង
GDScript វចនានុក្រមដែលមិនបានកំណត់ប្រភេទ (untyped dictionaries) អាចត្រូវបានប្រើសម្រាប់ករណីជាច្រើន
ដែលភាសាកំណត់ប្រភេទថេរមានទំនោរប្រើរចនាសម្ព័ន្ធទិន្នន័យផ្សេងទៀត។

វចនានុក្រមអាចផ្គូផ្គងតម្លៃណាមួយទៅតម្លៃផ្សេងទៀតដោយមិនគិតពី
ប្រភេទទិន្នន័យដែលប្រើជាសោ (key) ឬតម្លៃ (value) ឡើយ។ ផ្ទុយពីជំនឿទូទៅ
ពួកវាមានប្រសិទ្ធភាពខ្ពស់ព្រោះពួកវាអាចត្រូវបានអនុវត្តដោយប្រើតារាងហាស (hash tables)។
តាមពិត ពួកវាមានប្រសិទ្ធភាពខ្លាំងណាស់ដែលភាសាមួយចំនួនឈានដល់ការអនុវត្តអារេជាវចនានុក្រម។

ឧទាហរណ៍នៃវចនានុក្រម៖

::

    var d = {"name": "John", "age": 22}
    print("Name: ", d["name"], " Age: ", d["age"])

វចនានុក្រមក៏មានលក្ខណៈថាមវន្តផងដែរ សោអាចត្រូវបានបន្ថែម ឬលុបចោលនៅពេលណាក៏បាន
ដោយចំណាយតិចតួច៖

::

    d["mother"] = "Rebecca" # Addition.
    d["age"] = 11 # Modification.
    d.erase("name") # Removal.

ក្នុងករណីភាគច្រើន អារេពីរវិមាត្រ (two-dimensional arrays) ច្រើនតែអាចអនុវត្តបានកាន់តែ
ងាយស្រួលជាមួយវចនានុក្រម។ ខាងក្រោមនេះជាឧទាហរណ៍ហ្គេមនាវាចម្បាំង (battleship game)៖

::

    # Battleship Game

    const SHIP = 0
    const SHIP_HIT = 1
    const WATER_HIT = 2

    var board = {}

    func initialize():
        board[Vector2(1, 1)] = SHIP
        board[Vector2(1, 2)] = SHIP
        board[Vector2(1, 3)] = SHIP

    func missile(pos):
        if pos in board: # Something at that position.
            if board[pos] == SHIP: # There was a ship! hit it.
                board[pos] = SHIP_HIT
            else:
                print("Already hit here!") # Hey dude you already hit here.
        else: # Nothing, mark as water.
            board[pos] = WATER_HIT

    func game():
        initialize()
        missile(Vector2(1, 1))
        missile(Vector2(5, 8))
        missile(Vector2(2, 3))

វចនានុក្រមក៏អាចត្រូវបានប្រើជាទិន្នន័យសម្គាល់ (data markup) ឬរចនាសម្ព័ន្ធរហ័សផងដែរ។ ខណៈពេលដែល
វចនានុក្រមរបស់ GDScript ស្រដៀងនឹងវចនានុក្រម Python វាក៏គាំទ្រវាក្យសម្ព័ន្ធ និងការចូលប្រើតាមលិបិក្រមបែប Lua
ផងដែរ ដែលធ្វើឱ្យវាមានប្រយោជន៍សម្រាប់ការសរសេរស្ថានភាពដំបូង និងរចនាសម្ព័ន្ធរហ័ស៖

::

    # Same example, lua-style support.
    # This syntax is a lot more readable and usable.
    # Like any GDScript identifier, keys written in this form cannot start
    # with a digit.

    var d = {
        name = "John",
        age = 22
    }

    print("Name: ", d.name, " Age: ", d.age) # Used "." based indexing.

    # Indexing

    d["mother"] = "Rebecca"
    d.mother = "Caroline" # This would work too to create a new key.

រង្វិលជុំ For និង while
-----------------------

ការធ្វើរង្វិលជុំដោយប្រើរង្វិលជុំ for បែប C នៅក្នុងភាសាដែលកើតចេញពី C អាចមានភាពស្មុគស្មាញ៖

.. code-block:: cpp

    const char** strings = new const char*[50];

    [..]

    for (int i = 0; i < 50; i++) {
        printf("Value: %c Index: %d\n", strings[i], i);
    }

    // Even in STL:
    std::list<std::string> strings;

    [..]

    for (std::string::const_iterator it = strings.begin(); it != strings.end(); it++) {
        std::cout << *it << std::endl;
    }

ដោយសារតែហេតុនេះ GDScript បានសម្រេចចិត្តមានរង្វិលជុំ for-in លើវត្ថុដែលអាចរំលងបាន (iterables) ជំនួសវិញ៖

::

    for s in strings:
        print(s)

ប្រភេទទិន្នន័យផ្ទុក (arrays និង dictionaries) អាចរំលងបាន (iterable)។ វចនានុក្រម
អនុញ្ញាតឱ្យរំលងតាមសោ (keys)៖

::

    for key in dict:
        print(key, " -> ", dict[key])

ការធ្វើរង្វិលជុំជាមួយលិបិក្រមក៏អាចធ្វើទៅបានដែរ៖

::

    for i in range(strings.size()):
        print(strings[i])

អនុគមន៍ ``range()`` អាចទទួលយកអាគុយម៉ង់ ៣៖

::

    range(n) # Will count from 0 to n in steps of 1. The parameter n is exclusive.
    range(b, n) # Will count from b to n in steps of 1. The parameter b is inclusive. The parameter n is exclusive.
    range(b, n, s) # Will count from b to n, in steps of s. The parameter b is inclusive. The parameter n is exclusive.

ឧទាហរណ៍មួយចំនួនដែលពាក់ព័ន្ធនឹងរង្វិលជុំ for បែប C៖

.. code-block:: cpp

    for (int i = 0; i < 10; i++) {}

    for (int i = 5; i < 10; i++) {}

    for (int i = 5; i < 10; i += 2) {}

បកប្រែទៅជា៖

::

    for i in range(10):
        pass

    for i in range(5, 10):
        pass

    for i in range(5, 10, 2):
        pass

ហើយការធ្វើរង្វិលជុំថយក្រោយត្រូវបានធ្វើតាមរយៈតួរាប់អវិជ្ជមាន៖

::

    for (int i = 10; i > 0; i--) {}

ក្លាយទៅជា៖

::

    for i in range(10, 0, -1):
        pass

While
-----

រង្វិលជុំ while() គឺដូចគ្នានៅគ្រប់ទីកន្លែង៖

::

    var i = 0

    while i < strings.size():
        print(strings[i])
        i += 1

កម្មវិធីរំលងផ្ទាល់ខ្លួន (Custom iterators)
------------------------------------------
អ្នកអាចបង្កើតកម្មវិធីរំលងផ្ទាល់ខ្លួនក្នុងករណីដែលកម្មវិធីលំនាំដើមមិនឆ្លើយតបនឹង
តម្រូវការរបស់អ្នក ដោយសរសេរជាន់លើអនុគមន៍ ``_iter_init()``, ``_iter_next()`` និង ``_iter_get()``
នៅក្នុងស្គ្រីបរបស់អ្នក។ ឧទាហរណ៍នៃការអនុវត្តកម្មវិធីរំលងទៅមុខ (forward iterator) មានដូចខាងក្រោម៖

::

    class ForwardIterator:
        var _start
        var _end
        var _increment

        func _init(start, end, increment):
            _start = start
            _end = end
            _increment = increment

        func _should_continue(current):
            return current < _end

        func _iter_init(iter):
            # Initialize the state to store the current value.
            iter[0] = _start
            return _should_continue(iter[0])

        func _iter_next(iter):
            iter[0] += _increment
            return _should_continue(iter[0])

        func _iter_get(iter):
            # The state is not wrapped in an array for `_iter_get()`.
            # The iteration value is the same as the state.
            return iter

ហើយវាអាចត្រូវបានប្រើដូចកម្មវិធីរំលងផ្សេងទៀតដែរ៖

::

    var itr = ForwardIterator.new(0, 6, 2)
    for i in itr:
        print(i) # Will print 0, 2, and 4.

វាអាចធ្វើទៅបាន ប៉ុន្តែមិនត្រូវបានណែនាំឱ្យរក្សាទុកស្ថានភាពនៅក្នុងអថេរសមាជិកឡើយ។
ស្ថានភាពច្រើនគឺចាំបាច់នៅក្នុងករណីដូចជារង្វិលជុំត្រួតគ្នា (nested loops) ដែលអាំងស្តង់កម្មវិធីរំលងដូចគ្នា
ត្រូវបានប្រើក្នុងពេលដំណាលគ្នា។ ប៉ារ៉ាម៉ែត្រ ``iter`` នៅក្នុង
``_iter_init()`` និង ``_iter_next()`` គឺជាអារេមានធាតុតែមួយ ដើម្បីឱ្យការធ្វើបច្ចុប្បន្នភាព
អាចរក្សាទុកបាន។ ចំណែកនៅក្នុង ``_iter_get()`` ស្ថានភាពមិនត្រូវបានរុំក្នុងអារេទេ ព្រោះវា
ត្រូវបានសន្មត់ថាសម្រាប់តែអានប៉ុណ្ណោះ (read-only)។

ការត្រឡប់ ``true`` ពី ``_iter_init()`` និង ``_iter_next()`` បង្ហាញថា
កម្មវិធីរំលងមានសុពលភាព។ ការត្រឡប់ ``false`` នឹងបញ្ចប់រង្វិលជុំ។

សម្រាប់ព័ត៌មានលម្អិតបន្ថែម សូមមើល :ref:`_iter_init() <class_Object_private_method__iter_init>`,
:ref:`_iter_next() <class_Object_private_method__iter_next>` និង
:ref:`_iter_get() <class_Object_private_method__iter_get>`។

Duck typing
-----------

គោលគំនិតមួយដែលពិបាកយល់បំផុតនៅពេលផ្លាស់ប្តូរពី
ភាសាកំណត់ប្រភេទថេរទៅជាភាសាថាមវន្តគឺ duck typing។ Duck typing
ធ្វើឱ្យការរចនាកូដជារួមកាន់តែសាមញ្ញ និងត្រង់ទៅត្រង់មកក្នុងការសរសេរ ប៉ុន្តែ
វាមិនច្បាស់លាស់ភ្លាមៗទេពីរបៀបដែលវាដំណើរការ។

ជាឧទាហរណ៍ សូមស្រមៃស្ថានភាពមួយដែលថ្មធំមួយកំពុងធ្លាក់ចុះតាម
ផ្លូវរូងក្រោមដី ដោយកម្ទេចអ្វីៗគ្រប់យ៉ាងនៅលើផ្លូវរបស់វា។ កូដសម្រាប់ថ្មនោះ នៅក្នុង
ភាសាកំណត់ប្រភេទថេរនឹងមានលក្ខណៈដូចនេះ៖

.. code-block:: cpp

    void BigRollingRock::on_object_hit(Smashable *entity) {

        entity->smash();
    }

តាមវិធីនេះ អ្វីៗគ្រប់យ៉ាងដែលអាចត្រូវបានកម្ទេចដោយថ្មនឹងត្រូវតែ
ទទួលមរតកពី Smashable។ ប្រសិនបើតួអង្គ សត្រូវ គ្រឿងសង្ហារិម ថ្មតូច
សុទ្ធតែអាចកម្ទេចបាន ពួកវានឹងត្រូវទទួលមរតកពីថ្នាក់ Smashable
ដែលអាចតម្រូវឱ្យមានការទទួលមរតកច្រើន (multiple inheritance)។ ប្រសិនបើការទទួលមរតកច្រើន
មិនត្រូវបានចង់បាន នោះពួកវានឹងត្រូវទទួលមរតកពីថ្នាក់រួមដូចជា Entity។
ទោះជាយ៉ាងណាក៏ដោយ វានឹងមិនសូវល្អទេក្នុងការបន្ថែមវិធីសាស្ត្រនិម្មិត ``smash()`` ទៅឱ្យ
Entity ប្រសិនបើមានតែពួកវាបន្តិចបន្តួចប៉ុណ្ណោះដែលអាចកម្ទេចបាន។

ជាមួយភាសាកំណត់ប្រភេទដោយថាមវន្ត នេះមិនមែនជាបញ្ហាឡើយ។ Duck typing
ធានាថាអ្នកគ្រាន់តែកំណត់អនុគមន៍ ``smash()`` នៅកន្លែងដែលត្រូវការ
ហើយជាការស្រេច។ មិនចាំបាច់គិតអំពីការទទួលមរតក ថ្នាក់មូលដ្ឋាន ។ល។ ឡើយ។

::

    func _on_object_hit(object):
        object.smash()

ហើយប៉ុណ្ណឹងឯង។ ប្រសិនបើវត្ថុដែលប៉ះថ្មធំនោះមានវិធីសាស្ត្រ smash()
វានឹងត្រូវបានហៅ។ មិនចាំបាច់មានការទទួលមរតក ឬ polymorphism ឡើយ។ ភាសាកំណត់ប្រភេទដោយថាមវន្ត
ខ្វល់តែអំពីអាំងស្តង់ដែលមានវិធីសាស្ត្រ ឬសមាជិកដែលចង់បានប៉ុណ្ណោះ
មិនមែនអ្វីដែលវាទទួលមរតក ឬប្រភេទថ្នាក់នោះទេ។ និយមន័យនៃ
Duck Typing គួរតែធ្វើឱ្យរឿងនេះកាន់តែច្បាស់៖

*"នៅពេលខ្ញុំឃើញបក្សីមួយដែលដើរដូចទា ហែលទឹកដូចទា និង
ស្រែកក្វាកៗដូចទា ខ្ញុំហៅបក្សីនោះថាជាទា"*

ក្នុងករណីនេះ វាបកប្រែថា៖

*"ប្រសិនបើវត្ថុនោះអាចកម្ទេចបាន កុំខ្វល់ថាវាជាអ្វី គ្រាន់តែកម្ទេចវាទៅ។"*

បាទ យើងគួរតែហៅវាថា Hulk typing វិញ។

វាអាចទៅរួចដែលវត្ថុដែលត្រូវបានប៉ះមិនមានអនុគមន៍ smash() ទេ។
ភាសាកំណត់ប្រភេទដោយថាមវន្តមួយចំនួនគ្រាន់តែមិនអើពើនឹងការហៅវិធីសាស្ត្រនៅពេលវា
មិនមាន ប៉ុន្តែ GDScript មានភាពតឹងរ៉ឹងជាង ដូច្នេះការពិនិត្យមើលថាតើអនុគមន៍
មានឬអត់គឺជារឿងដែលគួរធ្វើ៖

::

    func _on_object_hit(object):
        if object.has_method("smash"):
            object.smash()

បន្ទាប់មក កំណត់វិធីសាស្ត្រនោះ ហើយអ្វីៗគ្រប់យ៉ាងដែលថ្មប៉ះអាចត្រូវបានកម្ទេច។
