.. _doc_random_number_generation:

ការបង្កើតលេខចៃដន្យ (Random number generation)
==============================================

ហ្គេមជាច្រើនពឹងផ្អែកលើភាពចៃដន្យដើម្បីអនុវត្តយន្តការហ្គេមស្នូល។ ទំព័រនេះណែនាំអ្នកអំពីប្រភេទទូទៅនៃភាពចៃដន្យ និងរបៀបអនុវត្តពួកវានៅក្នុង Godot។

បន្ទាប់ពីផ្តល់ឱ្យអ្នកនូវទិដ្ឋភាពទូទៅសង្ខេបនៃអនុគមន៍មានប្រយោជន៍ដែលបង្កើតលេខចៃដន្យ អ្នកនឹងរៀនពីរបៀបទទួលបានធាតុចៃដន្យពី arrays, dictionaries និងរបៀបប្រើ noise generator នៅក្នុង GDScript។ ជាចុងក្រោយ យើងនឹងពិនិត្យមើលការបង្កើតលេខចៃដន្យដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី និងរបៀបដែលវាខុសពីការបង្កើតលេខចៃដន្យធម្មតា។

.. note::

    កុំព្យូទ័រមិនអាចបង្កើតលេខចៃដន្យ "ពិតប្រាកដ" បានទេ។ ផ្ទុយទៅវិញ ពួកវាពឹងផ្អែកលើ `pseudorandom number generators <https://en.wikipedia.org/wiki/Pseudorandom_number_generator>`__ (PRNGs)។

    Godot ប្រើប្រាស់ `PCG Family <https://www.pcg-random.org/>`__ នៃ pseudorandom number generators នៅខាងក្នុង។

វិសាលភាពសកល (Global scope) ធៀបនឹងថ្នាក់ RandomNumberGenerator
-----------------------------------------------------------------

Godot បង្ហាញវិធីពីរយ៉ាងដើម្បីបង្កើតលេខចៃដន្យ៖ តាមរយៈវិធីសាស្ត្រ *global scope* ឬដោយប្រើថ្នាក់ :ref:`class_RandomNumberGenerator`។

វិធីសាស្ត្រ global scope ងាយស្រួលរៀបចំជាង ប៉ុន្តែវាមិនផ្តល់ការគ្រប់គ្រងច្រើនទេ។

RandomNumberGenerator ត្រូវការកូដច្រើនជាងដើម្បីប្រើ ប៉ុន្តែអនុញ្ញាតឱ្យបង្កើត instance ច្រើន ដែលនីមួយៗមាន seed និង state ផ្ទាល់ខ្លួន។ នេះមានប្រយោជន៍ក្នុងសេណារីយ៉ូមួយចំនួនដូចជា ហ្គេមច្រើននាក់តាមបណ្តាញ (networked multiplayer), ប្រព័ន្ធចាក់ឡើងវិញ (replay systems), ហ្គេមដែលមានយន្តការត្រឡប់ក្រោយ (rewind mechanics) និងច្រើនទៀត។

មេរៀននេះប្រើវិធីសាស្ត្រ global scope លើកលែងតែនៅពេលដែលវិធីសាស្ត្រនោះមានតែនៅក្នុងថ្នាក់ RandomNumberGenerator ប៉ុណ្ណោះ។

Random seed និងស្ថានភាពខាងក្នុង (internal state)
--------------------------------------------------

តាមលំនាំដើម Godot ប្រើ random seed ដែលកំណត់ដោយផ្អែកលើម៉ោងក្នុងឧបករណ៍។ នេះមានន័យថាលទ្ធផលនឹងខុសគ្នារៀងរាល់ពេលដំណើរការ។ ដើម្បីទទួលបានលទ្ធផលដែលអាចកំណត់ទុកជាមុនបាន (deterministic) អ្នកអាចកំណត់ seed ថេរដោយប្រើវិធីសាស្ត្រ :ref:`seed() <class_@GlobalScope_method_seed>`។ *seed* គឺជាចំនួនគត់ដែលចាប់ផ្តើមស្ថានភាពរបស់ random number generator។ ប្រសិនបើអ្នកប្រើ seed ដូចគ្នា អ្នកនឹងទទួលបានលំដាប់លេខចៃដន្យដូចគ្នារៀងរាល់ពេលដំណើរការ។

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        seed(12345)
        # To use a string as a seed, you can hash it to a number.
        seed("Hello world".hash())

 .. code-tab:: csharp

    public override void _Ready()
    {
        GD.Seed(12345);
        // To use a string as a seed, you can hash it to a number.
        GD.Seed("Hello world".Hash());
    }

នៅពេលប្រើថ្នាក់ RandomNumberGenerator អ្នកអាចកំណត់លក្ខណៈសម្បត្តិ
:ref:`RandomNumberGenerator.seed <class_RandomNumberGenerator_property_seed>`
លើ instance នីមួយៗ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var random = RandomNumberGenerator.new()
    random.seed = 12345

 .. code-tab:: csharp

    var random = new RandomNumberGenerator();
    random.Seed = 12345;

អ្នកអាចកំណត់ seed ត្រឡប់ទៅតម្លៃដែលបានបង្កើតដោយចៃដន្យវិញដោយប្រើវិធីសាស្ត្រ global scope
:ref:`randomize() <class_@GlobalScope_method_randomize>`។
វាក៏មានជាវិធីសាស្ត្រ
:ref:`RandomNumberGenerator.randomize() <class_RandomNumberGenerator_method_randomize>`
លើ instance របស់ RandomNumberGenerator ផងដែរ។

Random number generators ក៏មាន *state* ខាងក្នុងដែលផ្លាស់ប្តូររៀងរាល់ពេលដែលលេខចៃដន្យមួយត្រូវបានបង្កើត។ state នេះត្រូវបានប្រើដើម្បីបង្កើតលេខចៃដន្យបន្ទាប់នៅក្នុងលំដាប់។

មិនដូចការបង្កើតលេខចៃដន្យរបស់ global scope ទេ RandomNumberGenerator មានលក្ខណៈសម្បត្តិ :ref:`state <class_RandomNumberGenerator_property_state>`។ នេះមានប្រយោជន៍ប្រសិនបើអ្នកកំពុងធ្វើប្រតិបត្តិការលេខចៃដន្យច្រើន ហើយអ្នកចង់ត្រឡប់ទៅស្ថានភាពមុនរបស់ random number generator ដោយមិនផ្លាស់ប្តូរ seed។ ដើម្បីធ្វើដូចនេះ សូមរក្សាទុក state បច្ចុប្បន្នក្នុងអថេរមួយ ហើយបន្ទាប់មកកំណត់លក្ខណៈសម្បត្តិ state ត្រឡប់ទៅអថេរនោះវិញនៅពេលចាំបាច់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var random = RandomNumberGenerator.new()
    # Changing the seed will reset the state, so make sure to set the seed first.
    random.seed = 12345
    var previous_random_state = random.state
    # Each call to a random function on this instance alters its state.
    print(random.randi())

    random.state = previous_random_state
    # This will return the same value as the previous call,
    # even though we didn't change the seed.
    print(random.randi())

 .. code-tab:: csharp

    var random = new RandomNumberGenerator();
    // Changing the seed will reset the state, so make sure to set the seed first.
    random.Seed = 12345;
    int previousRandomState = random.State;
    // Each call to a random function on this instance alters its state.
    GD.Print(random.Randi());

    random.State = previousRandomState;
    // This will return the same value as the previous call,
    // even though we didn't change the seed.
    GD.Print(random.Randi());

ការទទួលបានលេខចៃដន្យ
---------------------

ចូរយើងមើលអនុគមន៍ និងវិធីសាស្ត្រមួយចំនួនដែលប្រើញឹកញាប់បំផុតដើម្បីបង្កើតលេខចៃដន្យនៅក្នុង Godot។

អនុគមន៍ :ref:`randi() <class_@GlobalScope_method_randi>` ត្រឡប់លេខចៃដន្យរវាង ``0`` និង ``2^32 - 1``។ ដោយសារតែតម្លៃអតិបរមាមានទំហំធំណាស់ អ្នកទំនងជាចង់ប្រើសញ្ញា modulo (``%``) ដើម្បីកំណត់ព្រំដែនលទ្ធផលរវាង 0 និងភាគបែង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prints a random integer between 0 and 49.
    print(randi() % 50)

    # Prints a random integer between 10 and 60.
    print(randi() % 51 + 10)

 .. code-tab:: csharp

    // Prints a random integer between 0 and 49.
    GD.Print(GD.Randi() % 50);

    // Prints a random integer between 10 and 60.
    GD.Print(GD.Randi() % 51 + 10);

:ref:`randf() <class_@GlobalScope_method_randf>` ត្រឡប់លេខទសភាគចៃដន្យរវាង 0 និង 1។ នេះមានប្រយោជន៍ដើម្បីអនុវត្តប្រព័ន្ធ
:ref:`doc_random_number_generation_weighted_random_probability` ក្នុងចំណោមរឿងផ្សេងៗទៀត។

:ref:`randfn() <class_@GlobalScope_method_randfn>` ត្រឡប់លេខទសភាគចៃដន្យដែលធ្វើតាម `normal distribution <https://en.wikipedia.org/wiki/Normal_distribution>`__។ នេះមានន័យថាតម្លៃដែលត្រឡប់មកវិញទំនងជាស្ថិតនៅជុំវិញតម្លៃមធ្យម (0.0 តាមលំនាំដើម) ដោយប្រែប្រួលតាមគម្លាត (1.0 តាមលំនាំដើម)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prints a random floating-point number from a normal distribution with a mean 0.0 and deviation 1.0.
    print(randfn(0.0, 1.0))

 .. code-tab:: csharp

    // Prints a random floating-point number from a normal distribution with a mean 0.0 and deviation 1.0.
    GD.Print(GD.Randfn(0.0, 1.0));

:ref:`randf_range() <class_@GlobalScope_method_randf_range>` ទទួលយកអាគុយម៉ង់ពីរ ``from`` និង ``to`` ហើយត្រឡប់លេខទសភាគចៃដន្យរវាង ``from`` និង ``to``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prints a random floating-point number between -4 and 6.5.
    print(randf_range(-4, 6.5))

 .. code-tab:: csharp

    // Prints a random floating-point number between -4 and 6.5.
    GD.Print(GD.RandRange(-4.0, 6.5));

:ref:`randi_range() <class_@GlobalScope_method_randi_range>` ទទួលយកអាគុយម៉ង់ពីរ ``from`` និង ``to`` ហើយត្រឡប់ចំនួនគត់ចៃដន្យរវាង ``from`` និង ``to``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prints a random integer between -10 and 10.
    print(randi_range(-10, 10))

 .. code-tab:: csharp

    // Prints a random integer number between -10 and 10.
    GD.Print(GD.RandRange(-10, 10));

ការទទួលបានធាតុចៃដន្យពី Array
----------------------------

យើងអាចប្រើការបង្កើតចំនួនគត់ចៃដន្យដើម្បីទទួលបានធាតុចៃដន្យពី array មួយ ឬប្រើវិធីសាស្ត្រ :ref:`Array.pick_random<class_Array_method_pick_random>` ដើម្បីធ្វើវាឱ្យយើង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _fruits = ["apple", "orange", "pear", "banana"]

    func _ready():
        for i in range(100):
            # Pick 100 fruits randomly.
            print(get_fruit())

        for i in range(100):
            # Pick 100 fruits randomly, this time using the `Array.pick_random()`
            # helper method. This has the same behavior as `get_fruit()`.
            print(_fruits.pick_random())

    func get_fruit():
        var random_fruit = _fruits[randi() % _fruits.size()]
        # Returns "apple", "orange", "pear", or "banana" every time the code runs.
        # We may get the same fruit multiple times in a row.
        return random_fruit

 .. code-tab:: csharp

    // Use Godot's Array type instead of a BCL type so we can use `PickRandom()` on it.
    private Godot.Collections.Array<string> _fruits = ["apple", "orange", "pear", "banana"];

    public override void _Ready()
    {
        for (int i = 0; i < 100; i++)
        {
            // Pick 100 fruits randomly.
            GD.Print(GetFruit());
        }

        for (int i = 0; i < 100; i++)
        {
            // Pick 100 fruits randomly, this time using the `Array.PickRandom()`
            // helper method. This has the same behavior as `GetFruit()`.
            GD.Print(_fruits.PickRandom());
        }
    }

    public string GetFruit()
    {
        string randomFruit = _fruits[GD.Randi() % _fruits.Size()];
        // Returns "apple", "orange", "pear", or "banana" every time the code runs.
        // We may get the same fruit multiple times in a row.
        return randomFruit;
    }

ដើម្បីការពារកុំឱ្យផ្លែឈើដូចគ្នាត្រូវបានជ្រើសរើសច្រើនដងជាប់ៗគ្នា យើងអាចបន្ថែមតក្កវិទ្យាបន្ថែមទៀតទៅក្នុងវិធីសាស្ត្រខាងលើ។ ក្នុងករណីនេះ យើងមិនអាចប្រើ :ref:`Array.pick_random<class_Array_method_pick_random>` បានទេ ព្រោះវាខ្វះវិធីដើម្បីការពារការច្រំដែល៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _fruits = ["apple", "orange", "pear", "banana"]
    var _last_fruit = ""


    func _ready():
        # Pick 100 fruits randomly.
        for i in range(100):
            print(get_fruit())


    func get_fruit():
        var random_fruit = _fruits[randi() % _fruits.size()]
        while random_fruit == _last_fruit:
            # The last fruit was picked. Try again until we get a different fruit.
            random_fruit = _fruits[randi() % _fruits.size()]

        # Note: if the random element to pick is passed by reference,
        # such as an array or dictionary,
        # use `_last_fruit = random_fruit.duplicate()` instead.
        _last_fruit = random_fruit

        # Returns "apple", "orange", "pear", or "banana" every time the code runs.
        # The function will never return the same fruit more than once in a row.
        return random_fruit

 .. code-tab:: csharp

    private string[] _fruits = ["apple", "orange", "pear", "banana"];
    private string _lastFruit = "";

    public override void _Ready()
    {
        for (int i = 0; i < 100; i++)
        {
            // Pick 100 fruits randomly.
            GD.Print(GetFruit());
        }
    }

    public string GetFruit()
    {
        string randomFruit = _fruits[GD.Randi() % _fruits.Length];
        while (randomFruit == _lastFruit)
        {
            // The last fruit was picked. Try again until we get a different fruit.
            randomFruit = _fruits[GD.Randi() % _fruits.Length];
        }

        _lastFruit = randomFruit;

        // Returns "apple", "orange", "pear", or "banana" every time the code runs.
        // The function will never return the same fruit more than once in a row.
        return randomFruit;
    }

វិធីសាស្ត្រនេះអាចមានប្រយោជន៍ដើម្បីធ្វើឱ្យការបង្កើតលេខចៃដន្យមានអារម្មណ៍ថាមិនសូវច្រំដែល។ ប៉ុន្តែវាមិនការពារលទ្ធផលពីការផ្លាស់ប្តូរឆ្លាស់គ្នាទៅវិញទៅមក ("ping-ponging") រវាងសំណុំតម្លៃមានកំណត់នោះទេ។ ដើម្បីការពារបញ្ហានេះ សូមប្រើលំនាំ :ref:`shuffle bag <doc_random_number_generation_shuffle_bags>` ជំនួសវិញ។

ការទទួលបានតម្លៃចៃដន្យពី Dictionary
-----------------------------------

យើងអាចអនុវត្តតក្កវិទ្យាស្រដៀងគ្នាពី arrays ទៅកាន់ dictionaries ផងដែរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _metals = {
        "copper": {"quantity": 50, "price": 50},
        "silver": {"quantity": 20, "price": 150},
        "gold": {"quantity": 3, "price": 500},
    }


    func _ready():
        for i in range(20):
            print(get_metal())


    func get_metal():
        var random_metal = _metals.values()[randi() % metals.size()]
        # Returns a random metal value dictionary every time the code runs.
        # The same metal may be selected multiple times in succession.
        return random_metal

 .. code-tab:: csharp

    private Godot.Collections.Dictionary<string, Godot.Collections.Dictionary<string, int>> _metals = new()
    {
        {"copper", new Godot.Collections.Dictionary<string, int>{{"quantity", 50}, {"price", 50}}},
        {"silver", new Godot.Collections.Dictionary<string, int>{{"quantity", 20}, {"price", 150}}},
        {"gold", new Godot.Collections.Dictionary<string, int>{{"quantity", 3}, {"price", 500}}},
    };

    public override void _Ready()
    {
        for (int i = 0; i < 20; i++)
        {
            GD.Print(GetMetal());
        }
    }

    public Godot.Collections.Dictionary<string, int> GetMetal()
    {
        var (_, randomMetal) = _metals.ElementAt((int)(GD.Randi() % _metals.Count));
        // Returns a random metal value dictionary every time the code runs.
        // The same metal may be selected multiple times in succession.
        return randomMetal;
    }

.. _doc_random_number_generation_weighted_random_probability:

ប្រូបាប៊ីលីតេចៃដន្យមានទម្ងន់ (Weighted random probability)
------------------------------------------------------------

វិធីសាស្ត្រ :ref:`randf() <class_@GlobalScope_method_randf>` ត្រឡប់លេខទសភាគរវាង 0.0 និង 1.0។ យើងអាចប្រើវាដើម្បីបង្កើតប្រូបាប៊ីលីតេ "មានទម្ងន់" (weighted) ដែលលទ្ធផលផ្សេងៗគ្នាមានឱកាសកើតឡើងខុសៗគ្នា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        for i in range(100):
            print(get_item_rarity())


    func get_item_rarity():
        var random_float = randf()

        if random_float < 0.8:
            # 80% chance of being returned.
            return "Common"
        elif random_float < 0.95:
            # 15% chance of being returned.
            return "Uncommon"
        else:
            # 5% chance of being returned.
            return "Rare"

 .. code-tab:: csharp

    public override void _Ready()
    {
        for (int i = 0; i < 100; i++)
        {
            GD.Print(GetItemRarity());
        }
    }

    public string GetItemRarity()
    {
        float randomFloat = GD.Randf();

        if (randomFloat < 0.8f)
        {
            // 80% chance of being returned.
            return "Common";
        }
        else if (randomFloat < 0.95f)
        {
            // 15% chance of being returned.
            return "Uncommon";
        }
        else
        {
            // 5% chance of being returned.
            return "Rare";
        }
    }

អ្នកក៏អាចទទួលបាន *សន្ទស្សន៍ (index)* ចៃដន្យមានទម្ងន់ដោយប្រើវិធីសាស្ត្រ
:ref:`RandomNumberGenerator.rand_weighted() <class_RandomNumberGenerator_method_rand_weighted>`
លើ instance របស់ RandomNumberGenerator ផងដែរ។ វាត្រឡប់ចំនួនគត់ចៃដន្យរវាង 0 និងទំហំនៃ array ដែលត្រូវបានបញ្ជូនជាប៉ារ៉ាម៉ែត្រ។ តម្លៃនីមួយៗនៅក្នុង array គឺជាលេខទសភាគដែលតំណាងឱ្យឱកាស *ធៀប* ដែលវានឹងត្រូវបានត្រឡប់មកវិញជា index។ តម្លៃខ្ពស់ជាងមានន័យថាតម្លៃនោះទំនងជាត្រូវបានត្រឡប់មកវិញជា index ច្រើនជាង ខណៈពេលដែលតម្លៃ ``0`` មានន័យថាវានឹងមិនត្រូវបានត្រឡប់មកវិញជា index ឡើយ។

ឧទាហរណ៍ ប្រសិនបើ ``[0.5, 1, 1, 2]`` ត្រូវបានបញ្ជូនជាប៉ារ៉ាម៉ែត្រ នោះវិធីសាស្ត្រនេះមានឱកាសត្រឡប់ ``3`` (index នៃតម្លៃ ``2``) ច្រើនជាងពីរដង និងមានឱកាសត្រឡប់ ``0`` (index នៃតម្លៃ ``0.5``) តិចជាងពីរដង បើប្រៀបធៀបទៅនឹង index ``1`` និង ``2``។

ដោយសារតម្លៃដែលត្រឡប់មកវិញត្រូវគ្នានឹងទំហំរបស់ array វាអាចត្រូវបានប្រើជា index ដើម្បីទទួលបានតម្លៃពី array ផ្សេងទៀតដូចខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prints a random element using the weighted index that is returned by `rand_weighted()`.
    # Here, "apple" will be returned twice as rarely as "orange" and "pear".
    # "banana" is twice as common as "orange" and "pear", and four times as common as "apple".
    var fruits = ["apple", "orange", "pear", "banana"]
    var probabilities = [0.5, 1, 1, 2];

    var random = RandomNumberGenerator.new()
    print(fruits[random.rand_weighted(probabilities)])

 .. code-tab:: csharp

    // Prints a random element using the weighted index that is returned by `RandWeighted()`.
    // Here, "apple" will be returned twice as rarely as "orange" and "pear".
    // "banana" is twice as common as "orange" and "pear", and four times as common as "apple".
    string[] fruits = ["apple", "orange", "pear", "banana"];
    float[] probabilities = [0.5f, 1, 1, 2];

    var random = new RandomNumberGenerator();
    GD.Print(fruits[random.RandWeighted(probabilities)]);

.. _doc_random_number_generation_shuffle_bags:

ភាពចៃដន្យ "ប្រសើរជាង" ដោយប្រើ shuffle bags
------------------------------------------

ដោយយកឧទាហរណ៍ដូចខាងលើ យើងចង់ជ្រើសរើសផ្លែឈើដោយចៃដន្យ។
ទោះជាយ៉ាងណាក៏ដោយ ការពឹងផ្អែកលើការបង្កើតលេខចៃដន្យរៀងរាល់ពេលដែលផ្លែឈើមួយត្រូវបានជ្រើសរើស អាចនាំឱ្យមានការបែងចែកដែលមិនសូវ *ស្មើគ្នា (uniform)*។ ប្រសិនបើអ្នកលេងមានសំណាង (ឬសំណាងអាក្រក់) ពួកគេអាចទទួលបានផ្លែឈើដូចគ្នាបីដង ឬច្រើនដងជាប់ៗគ្នា។

អ្នកអាចសម្រេចបាននូវលទ្ធផលប្រសើរជាងមុនដោយប្រើលំនាំ *shuffle bag*។ វាដំណើរការដោយលុបធាតុមួយចេញពី array បន្ទាប់ពីជ្រើសរើសវា។ បន្ទាប់ពីការជ្រើសរើសច្រើនដង array នឹងអស់ទទេ។ នៅពេលរឿងនោះកើតឡើង អ្នកកំណត់វាឡើងវិញទៅតម្លៃលំនាំដើមរបស់វា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _fruits = ["apple", "orange", "pear", "banana"]
    # A copy of the fruits array so we can restore the original value into `fruits`.
    var _fruits_full = []


    func _ready():
        _fruits_full = _fruits.duplicate()
        _fruits.shuffle()

        for i in 100:
            print(get_fruit())


    func get_fruit():
        if _fruits.is_empty():
            # Fill the fruits array again and shuffle it.
            _fruits = _fruits_full.duplicate()
            _fruits.shuffle()

        # Get a random fruit, since we shuffled the array,
        # and remove it from the `_fruits` array.
        var random_fruit = _fruits.pop_front()
        # Returns "apple", "orange", "pear", or "banana" every time the code runs, removing it from the array.
        # When all fruit are removed, it refills the array.
        return random_fruit

 .. code-tab:: csharp

    private Godot.Collections.Array<string> _fruits = ["apple", "orange", "pear", "banana"];
    // A copy of the fruits array so we can restore the original value into `fruits`.
    private Godot.Collections.Array<string> _fruitsFull;

    public override void _Ready()
    {
        _fruitsFull = _fruits.Duplicate();
        _fruits.Shuffle();

        for (int i = 0; i < 100; i++)
        {
            GD.Print(GetFruit());
        }
    }

    public string GetFruit()
    {
        if(_fruits.Count == 0)
        {
            // Fill the fruits array again and shuffle it.
            _fruits = _fruitsFull.Duplicate();
            _fruits.Shuffle();
        }

        // Get a random fruit, since we shuffled the array,
        string randomFruit = _fruits[0];
        // and remove it from the `_fruits` array.
        _fruits.RemoveAt(0);
        // Returns "apple", "orange", "pear", or "banana" every time the code runs, removing it from the array.
        // When all fruit are removed, it refills the array.
        return randomFruit;
    }

នៅពេលដំណើរការកូដខាងលើ មានឱកាសទទួលបានផ្លែឈើដូចគ្នាពីរដងជាប់ៗគ្នា។ នៅពេលដែលយើងបានជ្រើសរើសផ្លែឈើមួយហើយ វានឹងលែងជាតម្លៃដែលអាចត្រឡប់មកវិញបានទៀតហើយ លុះត្រាតែ array ឥឡូវនេះទទេ។ នៅពេល array ទទេ យើងកំណត់វាត្រឡប់ទៅតម្លៃលំនាំដើមវិញ ដែលធ្វើឱ្យវាអាចទទួលបានផ្លែឈើដូចគ្នាម្តងទៀត ប៉ុន្តែបានតែម្តងគត់។

Random noise
------------

ការបង្កើតលេខចៃដន្យដែលបង្ហាញខាងលើអាចបង្ហាញពីដែនកំណត់របស់វា នៅពេលអ្នកត្រូវការតម្លៃដែលផ្លាស់ប្តូរ *យឺតៗ* អាស្រ័យលើទិន្នន័យបញ្ចូល។ ទិន្នន័យបញ្ចូលអាចជាទីតាំង ពេលវេលា ឬអ្វីផ្សេងទៀត។

ដើម្បីសម្រេចបាននូវចំណុចនេះ អ្នកអាចប្រើអនុគមន៍ random *noise*។ អនុគមន៍ noise មានប្រជាប្រិយភាពជាពិសេសនៅក្នុង procedural generation ដើម្បីបង្កើតដីដែលមើលទៅដូចធម្មជាតិ។ Godot ផ្តល់ :ref:`class_fastnoiselite` សម្រាប់ការងារនេះ ដែលគាំទ្រ 1D, 2D និង 3D noise។ ខាងក្រោមនេះជាឧទាហរណ៍ជាមួយ 1D noise៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var _noise = FastNoiseLite.new()

    func _ready():
        # Configure the FastNoiseLite instance.
        _noise.noise_type = FastNoiseLite.NoiseType.TYPE_SIMPLEX_SMOOTH
        _noise.seed = randi()
        _noise.fractal_octaves = 4
        _noise.frequency = 1.0 / 20.0

        for i in 100:
            # Prints a slowly-changing series of floating-point numbers
            # between -1.0 and 1.0.
            print(_noise.get_noise_1d(i))

 .. code-tab:: csharp

    private FastNoiseLite _noise = new FastNoiseLite();

    public override void _Ready()
    {
        // Configure the FastNoiseLite instance.
        _noise.NoiseType = FastNoiseLite.NoiseTypeEnum.SimplexSmooth;
        _noise.Seed = (int)GD.Randi();
        _noise.FractalOctaves = 4;
        _noise.Frequency = 1.0f / 20.0f;

        for (int i = 0; i < 100; i++)
        {
            GD.Print(_noise.GetNoise1D(i));
        }
    }

ការបង្កើតលេខចៃដន្យក្លែងក្លាយដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី
-----------------------------------------------------------------

រហូតមកដល់ពេលនេះ វិធីសាស្ត្រដែលបានរៀបរាប់ខាងលើគឺ **មិន** ស័ក្តិសមសម្រាប់ការបង្កើតលេខចៃដន្យក្លែងក្លាយ *ដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី* (CSPRNG) ទេ។ វាល្អសម្រាប់ហ្គេម ប៉ុន្តែវាមិនគ្រប់គ្រាន់សម្រាប់សេណារីយ៉ូដែលពាក់ព័ន្ធនឹងការអ៊ិនគ្រីប ការផ្ទៀងផ្ទាត់ភាពត្រឹមត្រូវ ឬការចុះហត្ថលេខាឌីជីថលនោះទេ។

Godot ផ្តល់ជូនថ្នាក់ :ref:`class_Crypto` សម្រាប់កិច្ចការនេះ។ ថ្នាក់នេះអាចធ្វើការអ៊ិនគ្រីប/ឌីគ្រីបសោមិនស៊ីមេទ្រី ការចុះហត្ថលេខា/ការផ្ទៀងផ្ទាត់ ខណៈពេលដែលក៏បង្កើតបៃចៃដន្យដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី សោ RSA, HMAC digests និង :ref:`class_X509Certificate`\ s ដែលចុះហត្ថលេខាដោយខ្លួនឯងផងដែរ។

គុណវិបត្តិនៃ :abbr:`CSPRNG (ការបង្កើតលេខចៃដន្យក្លែងក្លាយដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី)` គឺថាវាយឺតជាងការបង្កើតលេខចៃដន្យក្លែងក្លាយស្តង់ដារឆ្ងាយណាស់។ API របស់វាក៏មិនសូវងាយស្រួលប្រើដែរ។ ជាលទ្ធផល
:abbr:`CSPRNG (ការបង្កើតលេខចៃដន្យក្លែងក្លាយដែលមានសុវត្ថិភាពគ្រីបតូក្រាហ្វី)`
គួរតែត្រូវបានជៀសវាងសម្រាប់ធាតុផ្សំនៃការលេងហ្គេម (gameplay elements)។

ឧទាហរណ៍នៃការប្រើប្រាស់ថ្នាក់ Crypto ដើម្បីបង្កើតចំនួនគត់ចៃដន្យ 2 រវាង ``0`` និង ``2^32 - 1`` (រួមបញ្ចូលទាំងសងខាង)៖

::

    var crypto := Crypto.new()
    # Request as many bytes as you need, but try to minimize the amount
    # of separate requests to improve performance.
    # Each 32-bit integer requires 4 bytes, so we request 8 bytes.
    var byte_array := crypto.generate_random_bytes(8)

    # Use the ``decode_u32()`` method from PackedByteArray to decode a 32-bit unsigned integer
    # from the beginning of `byte_array`. This method doesn't modify `byte_array`.
    var random_int_1 := byte_array.decode_u32(0)
    # Do the same as above, but with an offset of 4 bytes since we've already decoded
    # the first 4 bytes previously.
    var random_int_2 := byte_array.decode_u32(4)

    prints("Random integers:", random_int_1, random_int_2)

.. seealso::

    សូមមើលឯកសាររបស់ :ref:`class_PackedByteArray` សម្រាប់វិធីសាស្ត្រផ្សេងទៀតដែលអ្នកអាចប្រើដើម្បីឌីកូដបៃដែលបានបង្កើតទៅជាប្រភេទទិន្នន័យផ្សេងៗ ដូចជាចំនួនគត់ ឬលេខទសភាគ។
