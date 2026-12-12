.. _doc_c_sharp_signals:

C# signals
==========

សម្រាប់ការពន្យល់លម្អិតអំពី signals ជាទូទៅ សូមមើលផ្នែក :ref:`doc_signals` នៅក្នុងមេរៀន
ជាជំហានៗ។

Signals ត្រូវបានអនុវត្តដោយប្រើ C# events ដែលជាវិធីស្តង់ដារក្នុង C# ដើម្បីតំណាងឱ្យ
:ref:`observer pattern<doc_key_concepts_signals>`។ នេះគឺជា
វិធីដែលត្រូវបានណែនាំដើម្បីប្រើ signals នៅក្នុង C# និងជាចំណុចផ្តោតនៃទំព័រនេះ។

ក្នុងករណីខ្លះ វាចាំបាច់ត្រូវប្រើ API ចាស់ៗគឺ
:ref:`Connect()<class_object_method_connect>` និង
:ref:`Disconnect()<class_object_method_disconnect>`។
សូមមើល :ref:`using_connect_and_disconnect` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

ប្រសិនបើអ្នកជួបប្រទះ ``System.ObjectDisposedException`` ខណៈពេលកំពុងដោះស្រាយ signal
អ្នកប្រហែលជាភ្លេចផ្តាច់ signal (signal disconnection)។ សូមមើល
:ref:`disconnecting_automatically_when_the_receiver_is_freed` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

Signals ជា C# events
--------------------

ដើម្បីផ្តល់នូវសុវត្ថិភាពប្រភេទទិន្នន័យ (type-safety) កាន់តែច្រើន Godot signals ក៏មានផ្តល់ជូនទាំងអស់តាមរយៈ `events <https://learn.microsoft.com/en-us/dotnet/csharp/events-overview>`_។
អ្នកអាចដោះស្រាយ events ទាំងនេះ ដូចទៅនឹង event ផ្សេងទៀតដែរ ដោយប្រើប្រមាណវិធី ``+=`` និង ``-=``។

.. code-block:: csharp

    Timer myTimer = GetNode<Timer>("Timer");
    myTimer.Timeout += () => GD.Print("Timeout!");

លើសពីនេះ អ្នកតែងតែអាចចូលប្រើឈ្មោះ signal ដែលភ្ជាប់ជាមួយប្រភេទ node តាមរយៈថ្នាក់
``SignalName`` ដែលនៅខាងក្នុងវា។ វាមានប្រយោជន៍នៅពេលដែល ឧទាហរណ៍ អ្នកចង់ await នៅលើ signal (សូមមើល :ref:`doc_c_sharp_differences_await`)។

.. code-block:: csharp

    await ToSignal(GetTree(), SceneTree.SignalName.ProcessFrame);

Custom signals ជា C# events
---------------------------

ដើម្បីប្រកាស custom event នៅក្នុងស្គ្រីប C# របស់អ្នក សូមប្រើ attribute ``[Signal]`` នៅលើប្រភេទ public delegate។
ចំណាំថាឈ្មោះនៃ delegate នេះត្រូវតែបញ្ចប់ដោយ ``EventHandler``។

.. code-block:: csharp

    [Signal]
    public delegate void MySignalEventHandler();

    [Signal]
    public delegate void MySignalWithArgumentEventHandler(string myString);

នៅពេលធ្វើរួច Godot នឹងបង្កើត events ដែលសមស្របដោយស្វ័យប្រវត្តិនៅពីក្រោយខ្នង។ បន្ទាប់មកអ្នក
អាចប្រើ events ទាំងនោះដូចដែលអ្នកធ្វើសម្រាប់ Godot signal ផ្សេងទៀត។ ចំណាំថា events ត្រូវបានដាក់ឈ្មោះដោយប្រើ
ឈ្មោះ delegate របស់អ្នក ដកផ្នែក ``EventHandler`` ខាងចុងចេញ។

.. code-block:: csharp

    public override void _Ready()
    {
        MySignal += () => GD.Print("Hello!");
        MySignalWithArgument += SayHelloTo;
    }

    private void SayHelloTo(string name)
    {
        GD.Print($"Hello {name}!");
    }

.. warning::

    ប្រសិនបើអ្នកចង់ភ្ជាប់ទៅ signals ទាំងនេះនៅក្នុងកម្មវិធីកែសម្រួល (editor) អ្នកនឹងត្រូវ (re)build គម្រោង
    ដើម្បីឱ្យពួកវាបង្ហាញឡើង។

    អ្នកអាចចុចប៊ូតុង **Build** នៅជ្រុងខាងស្តាំផ្នែកខាងលើនៃកម្មវិធីកែសម្រួលដើម្បីធ្វើដូច្នេះ។

ការបញ្ចេញ Signal (Signal emission)
----------------------------------

ដើម្បីបញ្ចេញ signals សូមប្រើវិធីសាស្ត្រ ``EmitSignal``។ ចំណាំថា ដូចទៅនឹង signals ដែលកំណត់ដោយម៉ាស៊ីនហ្គេមដែរ
ឈ្មោះ custom signal របស់អ្នកត្រូវបានរាយបញ្ជីនៅក្រោមថ្នាក់ ``SignalName`` ដែលនៅខាងក្នុង។

.. code-block:: csharp

    public void MyMethodEmittingSignals()
    {
        EmitSignal(SignalName.MySignal);
        EmitSignal(SignalName.MySignalWithArgument, "World");
    }

ផ្ទុយពី C# events ផ្សេងទៀត អ្នកមិនអាចប្រើ ``Invoke`` ដើម្បីហៅ events ដែលភ្ជាប់ជាមួយ Godot signals បានទេ។

Signals គាំទ្រអាគុយម៉ង់នៃ :ref:`ប្រភេទដែលឆបគ្នាជាមួយ Variant <c_sharp_variant_compatible_types>` ណាមួយ។

ជាលទ្ធផល ``Node`` ឬ ``RefCounted`` ណាមួយនឹងឆបគ្នាដោយស្វ័យប្រវត្តិ ប៉ុន្តែ custom data objects នឹងត្រូវ
ស្នងពី ``GodotObject`` ឬថ្នាក់រង (subclasses) ណាមួយរបស់វា។

.. code-block:: csharp

    using Godot;

    public partial class DataObject : GodotObject
    {
        public string MyFirstString { get; set; }
        public string MySecondString { get; set; }
    }

តម្លៃដែលបានភ្ជាប់ (Bound values)
--------------------------------

ពេលខ្លះអ្នកនឹងចង់ភ្ជាប់តម្លៃទៅនឹង signal នៅពេលការតភ្ជាប់ត្រូវបានបង្កើត ជាជាង
(ឬបន្ថែមពីលើ) នៅពេលដែល signal ត្រូវបានបញ្ចេញ។ ដើម្បីធ្វើដូច្នេះ អ្នកអាចប្រើ anonymous function ដូចនៅក្នុង
ឧទាហរណ៍ខាងក្រោម។

នៅទីនេះ signal :ref:`Button.Pressed <class_BaseButton_signal_pressed>` មិនទទួលយកអាគុយម៉ង់ណាមួយទេ។ ប៉ុន្តែយើង
ចង់ប្រើ ``ModifyValue`` ដូចគ្នាសម្រាប់ទាំងប៊ូតុង "plus" និង "minus"។ ដូច្នេះយើងភ្ជាប់
តម្លៃ modifier នៅពេលដែលយើងកំពុងភ្ជាប់ signals។

.. code-block:: csharp

    public int Value { get; private set; } = 1;

    public override void _Ready()
    {
        Button plusButton = GetNode<Button>("PlusButton");
        plusButton.Pressed += () => ModifyValue(1);

        Button minusButton = GetNode<Button>("MinusButton");
        minusButton.Pressed += () => ModifyValue(-1);
    }

    private void ModifyValue(int modifier)
    {
        Value += modifier;
    }

ការបង្កើត Signal នៅពេលដំណើរការ (Signal creation at runtime)
--------------------------------------------------------------

ជាចុងក្រោយ អ្នកអាចបង្កើត custom signals ដោយផ្ទាល់ខណៈពេលហ្គេមរបស់អ្នកកំពុងដំណើរការ។ ប្រើវិធីសាស្ត្រ ``AddUserSignal``
សម្រាប់កិច្ចការនោះ។ សូមប្រុងប្រយ័ត្នថាវាគួរតែត្រូវបានប្រតិបត្តិមុនពេលប្រើប្រាស់ signals ទាំងនោះ (ទាំង
ការភ្ជាប់ទៅពួកវា ឬការបញ្ចេញពួកវា)។ ម្យ៉ាងទៀត សូមចំណាំថា signals ដែលបង្កើតតាមវិធីនេះនឹងមិនបង្ហាញតាមរយៈ
ថ្នាក់ ``SignalName`` ទេ។

.. code-block:: csharp

    public override void _Ready()
    {
        AddUserSignal("MyCustomSignal");
        EmitSignal("MyCustomSignal");
    }

.. _using_connect_and_disconnect:

ការប្រើប្រាស់ Connect និង Disconnect
------------------------------------

ជាទូទៅ វាមិនត្រូវបានណែនាំឱ្យប្រើ
:ref:`Connect()<class_object_method_connect>` និង
:ref:`Disconnect()<class_object_method_disconnect>` នោះទេ។ API ទាំងនេះមិនផ្តល់នូវ
សុវត្ថិភាពប្រភេទទិន្នន័យច្រើនដូច events ឡើយ។ ទោះជាយ៉ាងណាក៏ដោយ ពួកវាចាំបាច់សម្រាប់
:ref:`ការភ្ជាប់ទៅ signals ដែលកំណត់ដោយ GDScript <connecting_to_signals_cross_language>`
និងការបញ្ជូន :ref:`ConnectFlags<enum_Object_ConnectFlags>`។

នៅក្នុងឧទាហរណ៍ខាងក្រោម ការចុចប៊ូតុងជាលើកដំបូងនឹងបង្ហាញ
``Greetings!``។ ``OneShot`` ផ្តាច់ signal ដូច្នេះការចុចប៊ូតុងម្តងទៀត
មិនធ្វើអ្វីឡើយ។

.. code-block:: csharp

    public override void _Ready()
    {
        Button button = GetNode<Button>("GreetButton");
        button.Connect(Button.SignalName.Pressed, Callable.From(OnButtonPressed), (uint)GodotObject.ConnectFlags.OneShot);
    }

    public void OnButtonPressed()
    {
        GD.Print("Greetings!");
    }

.. _disconnecting_automatically_when_the_receiver_is_freed:

ការផ្តាច់ដោយស្វ័យប្រវត្តិនៅពេលអ្នកទទួលត្រូវបានរំដោះ (freed)
-----------------------------------------------------------

ជាធម្មតា នៅពេល ``GodotObject`` ណាមួយត្រូវបានរំដោះ (ដូចជា ``Node`` ណាមួយ) Godot
នឹងផ្តាច់ការតភ្ជាប់ទាំងអស់ដែលភ្ជាប់ជាមួយ object នោះដោយស្វ័យប្រវត្តិ។ នេះ
កើតឡើងសម្រាប់ទាំងអ្នកបញ្ចេញ signal (signal emitters) និងអ្នកទទួល signal (signal receivers)។

ឧទាហរណ៍ node ដែលមានកូដនេះនឹងបង្ហាញ "Hello!" នៅពេលប៊ូតុងត្រូវបាន
ចុច បន្ទាប់មករំដោះខ្លួនវាផ្ទាល់។ ការរំដោះ node នឹងផ្តាច់ signal ដូច្នេះការចុច
ប៊ូតុងម្តងទៀតមិនធ្វើអ្វីឡើយ៖

.. code-block:: csharp

    public override void _Ready()
    {
        Button myButton = GetNode<Button>("../MyButton");
        myButton.Pressed += SayHello;
    }

    private void SayHello()
    {
        GD.Print("Hello!");
        Free();
    }

នៅពេលអ្នកទទួល signal ត្រូវបានរំដោះ ខណៈពេលអ្នកបញ្ចេញ signal នៅមានជីវិតនៅឡើយ ក្នុងករណីខ្លះ
ការផ្តាច់ដោយស្វ័យប្រវត្តិនឹងមិនកើតឡើងទេ៖

- Signal ត្រូវបានភ្ជាប់ទៅនឹង lambda expression ដែលចាប់យកអថេរ (captures a variable)។
- Signal គឺជា custom signal។

ផ្នែកខាងក្រោមពន្យល់ពីករណីទាំងនេះឱ្យកាន់តែលម្អិត និងរួមបញ្ចូល
ការណែនាំសម្រាប់របៀបផ្តាច់ដោយដៃ។

.. note::

    ការផ្តាច់ដោយស្វ័យប្រវត្តិអាចទុកចិត្តបានទាំងស្រុង ប្រសិនបើអ្នកបញ្ចេញ signal ត្រូវបានរំដោះ
    មុនពេលអ្នកទទួលណាមួយរបស់វាត្រូវបានរំដោះ។ ជាមួយនឹងរចនាប័ទ្មគម្រោងដែលចូលចិត្ត
    លំនាំនេះ ដែនកំណត់ខាងលើអាចមិនមែនជាកង្វល់ទេ។

គ្មានការផ្តាច់ដោយស្វ័យប្រវត្តិ៖ lambda expression ដែលចាប់យកអថេរ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកភ្ជាប់ទៅនឹង lambda expression ដែលចាប់យកអថេរ Godot មិនអាចដឹងបានទេ
ថា lambda នោះត្រូវបានភ្ជាប់ជាមួយ instance ដែលបានបង្កើតវា។ នេះបណ្តាលឱ្យ
ឧទាហរណ៍នេះមានឥរិយាបថដែលអាចមិនរំពឹងទុក៖

.. code-block:: csharp

    Timer myTimer = GetNode<Timer>("../Timer");
    int x = 0;
    myTimer.Timeout += () =>
    {
        x++; // This lambda expression captures x.
        GD.Print($"Tick {x} my name is {Name}");
        if (x == 3)
        {
            GD.Print("Time's up!");
            Free();
        }
    };

.. code-block:: text

    Tick 1, my name is ExampleNode
    Tick 2, my name is ExampleNode
    Tick 3, my name is ExampleNode
    Time's up!
    [...] System.ObjectDisposedException: Cannot access a disposed object.

នៅលើ tick ទី 4 lambda expression ព្យាយាមចូលប្រើលក្ខណៈសម្បត្តិ ``Name`` របស់
node ប៉ុន្តែ node ត្រូវបានរំដោះរួចទៅហើយ។ នេះបណ្តាលឱ្យមាន exception។

ដើម្បីផ្តាច់ សូមរក្សាទុក reference ទៅកាន់ delegate ដែលបង្កើតដោយ lambda expression
ហើយបញ្ជូនវាទៅ ``-=``។ ឧទាហរណ៍ node នេះភ្ជាប់ និងផ្តាច់ដោយប្រើ
វិធីសាស្ត្រ lifecycle ``_EnterTree`` និង ``_ExitTree``៖

.. code-block:: csharp

    [Export]
    public Timer MyTimer { get; set; }

    private Action _tick;

    public override void _EnterTree()
    {
        int x = 0;
        _tick = () =>
        {
            x++;
            GD.Print($"Tick {x} my name is {Name}");
            if (x == 3)
            {
                GD.Print("Time's up!");
                Free();
            }
        };
        MyTimer.Timeout += _tick;
    }

    public override void _ExitTree()
    {
        MyTimer.Timeout -= _tick;
    }

នៅក្នុងឧទាហរណ៍នេះ ``Free`` ធ្វើឱ្យ node ចាកចេញពី tree ដែលហៅ
``_ExitTree``។ ``_ExitTree`` ផ្តាច់ signal ដូច្នេះ ``_tick`` មិនត្រូវបាន
ហៅម្តងទៀតទេ។

វិធីសាស្ត្រ lifecycle ដែលត្រូវប្រើអាស្រ័យលើអ្វីដែល node ធ្វើ។ ជម្រើសមួយទៀតគឺត្រូវ
ភ្ជាប់ទៅ signals នៅក្នុង ``_Ready`` និងផ្តាច់នៅក្នុង ``Dispose``។

.. note::

    Godot ប្រើ `Delegate.Target <https://learn.microsoft.com/en-us/dotnet/api/system.delegate.target>`_
    ដើម្បីកំណត់ថាតើ instance ណាមួយដែល delegate ត្រូវបានភ្ជាប់ជាមួយ។ នៅពេល lambda
    expression មិនចាប់យកអថេរទេ ``Target`` របស់ delegate ដែលបានបង្កើត
    គឺជា instance ដែលបានបង្កើត delegate នោះ។ នៅពេលអថេរត្រូវបានចាប់យក
    ``Target`` ផ្ទុយទៅវិញចង្អុលទៅប្រភេទដែលបានបង្កើតដែលរក្សាទុកអថេរដែលបានចាប់យក។
    នេះគឺជាអ្វីដែលបំបែកការផ្សារភ្ជាប់។ ប្រសិនបើអ្នកចង់ដឹងថាតើ
    delegate នឹងត្រូវបានសម្អាតដោយស្វ័យប្រវត្តិឬអត់ សូមសាកល្បងពិនិត្យមើល ``Target`` របស់វា។

    ``Callable.From`` មិនប៉ះពាល់ដល់ ``Delegate.Target`` ទេ ដូច្នេះការភ្ជាប់
    lambda ដែលចាប់យកអថេរដោយប្រើ ``Connect`` មិនដំណើរការល្អជាង
    ``+=`` ឡើយ។

គ្មានការផ្តាច់ដោយស្វ័យប្រវត្តិ៖ custom signal
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការភ្ជាប់ទៅ custom signal ដោយប្រើ ``+=`` មិនផ្តាច់ដោយស្វ័យប្រវត្តិទេ នៅពេល
node ដែលទទួលត្រូវបានរំដោះ។

ដើម្បីផ្តាច់ សូមប្រើ ``-=`` នៅពេលសមស្រប។ ឧទាហរណ៍៖

.. code-block:: csharp

    [Export]
    public MyClass Target { get; set; }

    public override void _EnterTree()
    {
        Target.MySignal += OnMySignal;
    }

    public override void _ExitTree()
    {
        Target.MySignal -= OnMySignal;
    }

ដំណោះស្រាយមួយទៀតគឺប្រើ ``Connect`` ដែលផ្តាច់ដោយស្វ័យប្រវត្តិជាមួយ
custom signals៖

.. code-block:: csharp

    [Export]
    public MyClass Target { get; set; }

    public override void _EnterTree()
    {
        Target.Connect(MyClass.SignalName.MySignal, Callable.From(OnMySignal));
    }
