.. _doc_c_sharp_features:

មុខងារភាសា C# (C# language features)
=====================================

ទំព័រនេះផ្តល់នូវទិដ្ឋភាពទូទៅនៃមុខងារដែលប្រើញឹកញាប់ទាំងនៅក្នុង C# និង Godot
ព្រមទាំងរបៀបដែលពួកវាត្រូវបានប្រើប្រាស់រួមគ្នា។

.. _doc_c_sharp_features_type_conversion_and_casting:

ការបម្លែងប្រភេទ និងការ Cast (Type conversion and casting)
----------------------------------------------------------

C# គឺជាភាសាដែលមានប្រភេទទិន្នន័យថេរ (statically typed)។ ដូច្នេះ អ្នកមិនអាចធ្វើដូចខាងក្រោមបានទេ៖

.. code-block:: csharp

    var mySprite = GetNode("MySprite");
    mySprite.SetFrame(0);

វិធីសាស្ត្រ ``GetNode()`` ត្រឡប់មកវិញនូវ instance របស់ ``Node``។
អ្នកត្រូវតែបម្លែងវាដោយផ្ទាល់ទៅជាប្រភេទដែលចង់បាន គឺ ``Sprite2D`` ក្នុងករណីនេះ។

សម្រាប់កិច្ចការនេះ អ្នកមានជម្រើសផ្សេងៗគ្នានៅក្នុង C#។

**ការ Cast និងការពិនិត្យប្រភេទ (Casting and Type Checking)**

បោះ ``InvalidCastException`` ប្រសិនបើ node ដែលបានត្រឡប់មកវិញមិនអាច cast ទៅជា Sprite2D បានទេ។
អ្នកគួរប្រើវាជំនួសឱ្យប្រមាណវិធី ``as`` ប្រសិនបើអ្នកប្រាកដថាវានឹងមិនបរាជ័យ។

.. code-block:: csharp

    Sprite2D mySprite = (Sprite2D)GetNode("MySprite");
    mySprite.SetFrame(0);

**ការប្រើប្រាស់ប្រមាណវិធី AS (Using the AS operator)**

ប្រមាណវិធី ``as`` ត្រឡប់មកវិញនូវ ``null`` ប្រសិនបើ node មិនអាច cast ទៅជា Sprite2D បានទេ
ហើយដោយសារហេតុផលនោះ វាមិនអាចប្រើជាមួយប្រភេទតម្លៃ (value types) បានទេ។

.. code-block:: csharp

    Sprite2D mySprite = GetNode("MySprite") as Sprite2D;
    // Only call SetFrame() if mySprite is not null
    mySprite?.SetFrame(0);

**ការប្រើប្រាស់វិធីសាស្ត្រ Generic (Using the generic methods)**

វិធីសាស្ត្រ Generic ក៏ត្រូវបានផ្តល់ជូនផងដែរ ដើម្បីធ្វើឱ្យការបម្លែងប្រភេទនេះមានភាពងាយស្រួល។

``GetNode<T>()`` ធ្វើការ cast node មុនពេលត្រឡប់វាមកវិញ។ វានឹងបោះ ``InvalidCastException`` ប្រសិនបើ node មិនអាច cast ទៅជាប្រភេទដែលចង់បាន។

.. code-block:: csharp

    Sprite2D mySprite = GetNode<Sprite2D>("MySprite");
    mySprite.SetFrame(0);

``GetNodeOrNull<T>()`` ប្រើប្រមាណវិធី ``as`` ហើយនឹងត្រឡប់មកវិញនូវ ``null`` ប្រសិនបើ node មិនអាច cast ទៅជាប្រភេទដែលចង់បាន។

.. code-block:: csharp

    Sprite2D mySprite = GetNodeOrNull<Sprite2D>("MySprite");
    // Only call SetFrame() if mySprite is not null
    mySprite?.SetFrame(0);

**ការពិនិត្យប្រភេទដោយប្រើប្រមាណវិធី IS (Type checking using the IS operator)**

ដើម្បីពិនិត្យមើលថាតើ node អាច cast ទៅជា Sprite2D បានដែរឬទេ អ្នកអាចប្រើប្រមាណវិធី ``is``។
ប្រមាណវិធី ``is`` ត្រឡប់មកវិញនូវ ``false`` ប្រសិនបើ node មិនអាច cast ទៅជា Sprite2D បានទេ
បើមិនដូច្នោះទេ វានឹងត្រឡប់មកវិញនូវ ``true``។ សូមចំណាំថា នៅពេលប្រមាណវិធី ``is`` ត្រូវបានប្រើជាមួយ ``null``
លទ្ធផលនឹងតែងតែជា ``false`` ជានិច្ច។

.. code-block:: csharp

    if (GetNode("MySprite") is Sprite2D)
    {
        // Yup, it's a Sprite2D!
    }

    if (null is Sprite2D)
    {
        // This block can never happen.
    }

អ្នកក៏អាចប្រកាសអថេរថ្មីមួយ ដើម្បីរក្សាទុកលទ្ធផលនៃការ cast តាមលក្ខខណ្ឌ
ប្រសិនបើប្រមាណវិធី ``is`` ត្រឡប់មកវិញនូវ ``true``។

.. code-block:: csharp

    if (GetNode("MySprite") is Sprite2D mySprite)
    {
        // The mySprite variable only exists inside this block, and it's never null.
        mySprite.SetFrame(0);
    }

សម្រាប់ការពិនិត្យប្រភេទកម្រិតខ្ពស់បន្ថែមទៀត អ្នកអាចស្វែងយល់អំពី `Pattern Matching <https://docs.microsoft.com/en-us/dotnet/csharp/pattern-matching>`_។


Preprocessor defines
--------------------

Godot មានសំណុំនៃ defines ដែលអនុញ្ញាតឱ្យអ្នកផ្លាស់ប្តូរកូដ C# របស់អ្នក
អាស្រ័យលើបរិស្ថានដែលអ្នកកំពុង compile ទៅ។

ឧទាហរណ៍
~~~~~~~~

ឧទាហរណ៍ អ្នកអាចផ្លាស់ប្តូរកូដដោយផ្អែកលើវេទិកា (platform)៖

.. code-block:: csharp

        public override void _Ready()
        {
    #if (GODOT_MOBILE || GODOT_WEB)
            // Use simple objects when running on less powerful systems.
            SpawnSimpleObjects();
    #else
            SpawnComplexObjects();
    #endif
        }

ឬអ្នកអាចរកឃើញថាតើកូដរបស់អ្នកកំពុងស្ថិតនៅក្នុងម៉ាស៊ីនហ្គេមណាមួយ ដែលមានប្រយោជន៍សម្រាប់ការបង្កើត library ដែលប្រើបានច្រើនម៉ាស៊ីនហ្គេម៖

.. code-block:: csharp

        public void MyPlatformPrinter()
        {
    #if GODOT
            GD.Print("This is Godot.");
    #elif UNITY_5_3_OR_NEWER
            print("This is Unity.");
    #else
            throw new NotSupportedException("Only Godot and Unity are supported.");
    #endif
        }

ឬអ្នកអាចសរសេរស្គ្រីបដែលផ្តោតលើកំណែ Godot ច្រើន និងទាញយក
អត្ថប្រយោជន៍ពីមុខងារដែលមានតែនៅលើកំណែមួយចំនួននៃកំណែទាំងនោះ៖

.. code-block:: csharp

        public void UseCoolFeature()
        {
    #if GODOT4_3_OR_GREATER || GODOT4_2_2_OR_GREATER
            // Use CoolFeature, that was added to Godot in 4.3 and cherry-picked into 4.2.2, here.
    #else
            // Use a workaround for the absence of CoolFeature here.
    #endif
        }

បញ្ជីពេញលេញនៃ defines
~~~~~~~~~~~~~~~~~~~~~

* ``GODOT`` ត្រូវបានកំណត់ជានិច្ចសម្រាប់គម្រោង Godot។

* ``TOOLS`` ត្រូវបានកំណត់នៅពេល build ជាមួយនឹងការកំណត់ Debug (editor និង editor player)។

* ``GODOT_REAL_T_IS_DOUBLE`` ត្រូវបានកំណត់នៅពេលលក្ខណៈសម្បត្តិ ``GodotFloat64`` ត្រូវបានកំណត់ទៅជា ``true``។

* មួយក្នុងចំណោម ``GODOT_LINUXBSD``, ``GODOT_WINDOWS``, ``GODOT_OSX``,
  ``GODOT_ANDROID``, ``GODOT_IOS``, ``GODOT_WEB``
  អាស្រ័យលើប្រព័ន្ធប្រតិបត្តិការ (OS)។ ឈ្មោះទាំងនេះអាចផ្លាស់ប្តូរនៅពេលអនាគត។
  ទាំងនេះត្រូវបានបង្កើតចេញពីវិធីសាស្ត្រ ``get_name()`` នៃ
  singleton :ref:`OS <class_OS>` ប៉ុន្តែមិនមែនគ្រប់ OS ដែលអាចទៅរួច
  ដែលវិធីសាស្ត្រនោះត្រឡប់មកវិញ គឺជា OS ដែល Godot ជាមួយ .NET អាចដំណើរការលើនោះទេ។

* ``GODOTX``, ``GODOTX_Y``, ``GODOTX_Y_Z``, ``GODOTx_OR_GREATER``,
  ``GODOTX_y_OR_GREATER``, និង ``GODOTX_Y_z_OR_GREATER`` ដែល ``X``, ``Y``,
  និង ``Z`` ត្រូវបានជំនួសដោយលេខកំណែ major, minor និង patch បច្ចុប្បន្នរបស់ Godot។
  ``x``, ``y``, និង ``z`` ត្រូវបានជំនួសដោយតម្លៃទាំងអស់ចាប់ពី 0 ដល់លេខកំណែបច្ចុប្បន្នសម្រាប់
  ផ្នែកនោះ។

  .. note::

    defines ទាំងនេះត្រូវបានបន្ថែមដំបូងនៅក្នុង Godot 4.0.4 និង 4.1។ defines កំណែសម្រាប់
    កំណែមុនៗមិនមានទេ ដោយមិនគិតពីកំណែ Godot បច្ចុប្បន្នឡើយ។

  ឧទាហរណ៍៖ Godot 4.0.5 កំណត់ ``GODOT4``, ``GODOT4_OR_GREATER``,
  ``GODOT4_0``, ``GODOT4_0_OR_GREATER``, ``GODOT4_0_5``,
  ``GODOT4_0_4_OR_GREATER``, និង ``GODOT4_0_5_OR_GREATER``។ Godot 4.3.2 កំណត់
  ``GODOT4``, ``GODOT4_OR_GREATER``, ``GODOT4_3``, ``GODOT4_0_OR_GREATER``,
  ``GODOT4_1_OR_GREATER``, ``GODOT4_2_OR_GREATER``, ``GODOT4_3_OR_GREATER``,
  ``GODOT4_3_2``, ``GODOT4_3_0_OR_GREATER``, ``GODOT4_3_1_OR_GREATER``, និង
  ``GODOT4_3_2_OR_GREATER``។

នៅពេល **នាំចេញ (exporting)** កូដខាងក្រោមក៏អាចត្រូវបានកំណត់ផងដែរ អាស្រ័យលើមុខងារនាំចេញ៖

* មួយក្នុងចំណោម ``GODOT_PC``, ``GODOT_MOBILE``, ឬ ``GODOT_WEB`` អាស្រ័យលើប្រភេទវេទិកា។

* មួយក្នុងចំណោម ``GODOT_WINDOWS``, ``GODOT_LINUXBSD``, ``GODOT_MACOS``, ``GODOT_ANDROID``, ``GODOT_IOS``, ឬ ``GODOT_WEB`` អាស្រ័យលើវេទិកា។

ដើម្បីមើលគម្រោងឧទាហរណ៍ សូមមើល OS testing demo៖
https://github.com/godotengine/godot-demo-projects/tree/master/misc/os_test
