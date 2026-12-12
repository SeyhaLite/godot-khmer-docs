.. _doc_cross_language_scripting:

ការសរសេរស្គ្រីបឆ្លងភាសា (Cross-language scripting)
====================================================

Godot អនុញ្ញាតឱ្យអ្នកលាយ និងផ្គូផ្គងភាសាសរសេរស្គ្រីបទៅតាមតម្រូវការរបស់អ្នក។ នេះមានន័យថាគម្រោងតែមួយអាចកំណត់ node ជាទាំង C# និង GDScript។ ទំព័រនេះនឹងបង្ហាញពីអន្តរកម្មដែលអាចកើតមានរវាង node ពីរដែលសរសេរជាភាសាផ្សេងគ្នា។

ស្គ្រីបទាំងពីរខាងក្រោមនឹងត្រូវបានប្រើជាឯកសារយោងនៅទូទាំងទំព័រនេះ។

.. tabs::

 .. code-tab:: gdscript GDScript

    extends Node

    var my_property: String = "my gdscript value":
        get:
            return my_property
        set(value):
            my_property = value

    signal my_signal
    signal my_signal_with_params(msg: String, n: int)

    func print_node_name(node: Node) -> void:
        print(node.get_name())

    func print_array(arr: Array) -> void:
        for element in arr:
            print(element)

    func print_n_times(msg: String, n: int) -> void:
        for i in range(n):
            print(msg)

    func my_signal_handler():
        print("The signal handler was called!")

    func my_signal_with_params_handler(msg: String, n: int):
        print_n_times(msg, n)

 .. code-tab:: csharp

    using Godot;

    public partial class MyCSharpNode : Node
    {
        public string MyProperty { get; set; } = "my c# value";

        [Signal] public delegate void MySignalEventHandler();
        [Signal] public delegate void MySignalWithParamsEventHandler(string msg, int n);

        public void PrintNodeName(Node node)
        {
            GD.Print(node.Name);
        }

        public void PrintArray(string[] arr)
        {
            foreach (string element in arr)
            {
                GD.Print(element);
            }
        }

        public void PrintNTimes(string msg, int n)
        {
            for (int i = 0; i < n; ++i)
            {
                GD.Print(msg);
            }
        }

        public void MySignalHandler()
        {
            GD.Print("The signal handler was called!");
        }

        public void MySignalWithParamsHandler(string msg, int n)
        {
            PrintNTimes(msg, n);
        }
    }

ការបង្កើត Instance នៃ Node
--------------------------

ប្រសិនបើអ្នកមិនប្រើ node ពី scene tree ទេ អ្នកប្រហែលជាចង់បង្កើត instance នៃ node ដោយផ្ទាល់ពីក្នុងកូដ។

ការបង្កើត Instance នៃ C# node ពី GDScript
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការប្រើ C# ពី GDScript មិនត្រូវការការងារច្រើនទេ។ នៅពេលផ្ទុករួច (សូមមើល :ref:`doc_gdscript_classes_as_resources`) ស្គ្រីបអាចត្រូវបានបង្កើត instance ជាមួយ :ref:`new() <class_CSharpScript_method_new>`។

.. code-block:: gdscript

    var MyCSharpScript = load("res://Path/To/MyCSharpNode.cs")
    var my_csharp_node = MyCSharpScript.new()

.. warning::

    នៅពេលបង្កើតស្គ្រីប ``.cs`` អ្នកគួរចងចាំជានិច្ចថា ថ្នាក់ដែល Godot នឹងប្រើគឺជាថ្នាក់ដែលមានឈ្មោះដូចឯកសារ ``.cs`` ផ្ទាល់។ ប្រសិនបើថ្នាក់នោះមិនមាននៅក្នុងឯកសារទេ អ្នកនឹងឃើញកំហុសដូចខាងក្រោម៖ ``Invalid call. Nonexistent function `new` in base``។

    ឧទាហរណ៍ MyCoolNode.cs គួរតែមានថ្នាក់មួយឈ្មោះ MyCoolNode។

    ថ្នាក់ C# ចាំបាច់ត្រូវទាញចេញពី (derive) ថ្នាក់ Godot ឧទាហរណ៍ ``GodotObject``។ បើមិនដូច្នេះទេ កំហុសដូចគ្នានឹងកើតឡើង។

    អ្នកក៏ត្រូវពិនិត្យមើលថាឯកសារ ``.cs`` របស់អ្នកត្រូវបានយោងនៅក្នុងឯកសារ ``.csproj`` របស់គម្រោងផងដែរ។ បើមិនដូច្នេះទេ កំហុសដូចគ្នានឹងកើតឡើង។

ការបង្កើត Instance នៃ GDScript node ពី C#
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ពីខាង C# អ្វីៗគ្រប់យ៉ាងដំណើរការតាមវិធីដូចគ្នា។ នៅពេលផ្ទុករួច GDScript អាចត្រូវបានបង្កើត instance ជាមួយ :ref:`GDScript.New() <class_GDScript_method_new>`។

.. code-block:: csharp

    var myGDScript = GD.Load<GDScript>("res://path/to/my_gd_script.gd");
    var myGDScriptNode = (GodotObject)myGDScript.New(); // This is a GodotObject.

នៅទីនេះ យើងកំពុងប្រើ :ref:`class_Object` ប៉ុន្តែអ្នកអាចប្រើការបម្លែងប្រភេទ (type conversion) ដូចដែលបានពន្យល់នៅក្នុង :ref:`doc_c_sharp_features_type_conversion_and_casting`។

ការចូលប្រើ Fields
-----------------

ការចូលប្រើ C# fields ពី GDScript
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការចូលប្រើ C# fields ពី GDScript គឺត្រង់ៗ អ្នកមិនគួរមានអ្វីត្រូវបារម្ភទេ។

.. code-block:: gdscript

    # Output: "my c# value".
    print(my_csharp_node.MyProperty)
    my_csharp_node.MyProperty = "MY C# VALUE"
    # Output: "MY C# VALUE".
    print(my_csharp_node.MyProperty)

ការចូលប្រើ GDScript fields ពី C#
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដោយសារ C# ជាភាសា statically typed ការចូលប្រើ GDScript ពី C# មានភាពស្មុគស្មាញបន្តិច។ អ្នកនឹងត្រូវប្រើ :ref:`GodotObject.Get() <class_Object_method_get>` និង :ref:`GodotObject.Set() <class_Object_method_set>`។ អាគុយម៉ង់ទីមួយគឺជាឈ្មោះនៃ field ដែលអ្នកចង់ចូលប្រើ។

.. code-block:: csharp

    // Output: "my gdscript value".
    GD.Print(myGDScriptNode.Get("my_property"));
    myGDScriptNode.Set("my_property", "MY GDSCRIPT VALUE");
    // Output: "MY GDSCRIPT VALUE".
    GD.Print(myGDScriptNode.Get("my_property"));

សូមចងចាំថា នៅពេលកំណត់តម្លៃ field អ្នកគួរប្រើតែប្រភេទដែលខាង GDScript ស្គាល់ប៉ុណ្ណោះ។ ជាសំខាន់ អ្នកគួរធ្វើការជាមួយប្រភេទភ្ជាប់មកជាមួយ (built-in types) ដូចដែលបានរៀបរាប់នៅក្នុង :ref:`doc_gdscript_builtin_types` ឬថ្នាក់ដែលពង្រីកពី :ref:`class_Object`។

ការហៅវិធីសាស្ត្រ (Calling methods)
----------------------------------

ការហៅវិធីសាស្ត្រ C# ពី GDScript
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ជាថ្មីម្តងទៀត ការហៅវិធីសាស្ត្រ C# ពី GDScript គួរតែត្រង់ៗ។ ដំណើរការ marshalling នឹងខិតខំអស់ពីសមត្ថភាពដើម្បីបម្លែងអាគុយម៉ង់ឱ្យត្រូវនឹងហត្ថលេខាអនុគមន៍ (function signatures)។
ប្រសិនបើមិនអាចធ្វើទៅបាន អ្នកនឹងឃើញកំហុសដូចខាងក្រោម៖ ``Invalid call. Nonexistent function `FunctionName```។

.. code-block:: gdscript

    # Output: "my_gd_script_node" (or name of node where this code is placed).
    my_csharp_node.PrintNodeName(self)
    # This line will fail.
    # my_csharp_node.PrintNodeName()

    # Outputs "Hello there!" twice, once per line.
    my_csharp_node.PrintNTimes("Hello there!", 2)

    # Output: "a", "b", "c" (one per line).
    my_csharp_node.PrintArray(["a", "b", "c"])
    # Output: "1", "2", "3"  (one per line).
    my_csharp_node.PrintArray([1, 2, 3])

ការហៅវិធីសាស្ត្រ GDScript ពី C#
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីហៅវិធីសាស្ត្រ GDScript ពី C# អ្នកនឹងត្រូវប្រើ :ref:`GodotObject.Call() <class_Object_method_call>`។ អាគុយម៉ង់ទីមួយគឺជាឈ្មោះនៃវិធីសាស្ត្រដែលអ្នកចង់ហៅ។ អាគុយម៉ង់បន្ទាប់នឹងត្រូវបានបញ្ជូនទៅវិធីសាស្ត្រនោះ។

.. code-block:: csharp

    // Output: "MyCSharpNode" (or name of node where this code is placed).
    myGDScriptNode.Call("print_node_name", this);
    // This line will fail silently and won't error out.
    // myGDScriptNode.Call("print_node_name");

    // Outputs "Hello there!" twice, once per line.
    myGDScriptNode.Call("print_n_times", "Hello there!", 2);

    string[] arr = ["a", "b", "c"];
    // Output: "a", "b", "c" (one per line).
    myGDScriptNode.Call("print_array", arr);
    // Output: "1", "2", "3"  (one per line).
    myGDScriptNode.Call("print_array", new int[] { 1, 2, 3 });
    // Note how the type of each array entry does not matter
    // as long as it can be handled by the marshaller.

.. _connecting_to_signals_cross_language:

ការភ្ជាប់ទៅ Signal
------------------

ការភ្ជាប់ទៅ C# signals ពី GDScript
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការភ្ជាប់ទៅ C# signal ពី GDScript គឺដូចគ្នានឹងការភ្ជាប់ទៅ signal ដែលបានកំណត់នៅក្នុង GDScript ដែរ៖

.. code-block:: gdscript

    my_csharp_node.MySignal.connect(my_signal_handler)

    my_csharp_node.MySignalWithParams.connect(my_signal_with_params_handler)

ការភ្ជាប់ទៅ GDScript signals ពី C#
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការភ្ជាប់ទៅ GDScript signal ពី C# ដំណើរការតែជាមួយវិធីសាស្ត្រ ``Connect`` ប៉ុណ្ណោះ ព្រោះគ្មានប្រភេទ C# static types សម្រាប់ signal ដែលកំណត់ដោយ GDScript ឡើយ៖

.. code-block:: csharp

    myGDScriptNode.Connect("my_signal", Callable.From(MySignalHandler));

    myGDScriptNode.Connect("my_signal_with_params", Callable.From<string, int>(MySignalWithParamsHandler));

តំណពូជ (Inheritance)
---------------------

ឯកសារ GDScript មិនអាចទទួលមរតកពីស្គ្រីប C# បានទេ។ ដូចគ្នាដែរ ស្គ្រីប C# មិនអាចទទួលមរតកពីឯកសារ GDScript បានទេ។ ដោយសារភាពស្មុគស្មាញក្នុងការអនុវត្តមុខងារនេះ ដែនកំណត់នេះទំនងជាមិនត្រូវបានដកចេញនាពេលអនាគតទេ។ សូមមើល `បញ្ហា GitHub នេះ <https://github.com/godotengine/godot/issues/38352>`__ សម្រាប់ព័ត៌មានបន្ថែម។
