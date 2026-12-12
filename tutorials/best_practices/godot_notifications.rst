.. _doc_godot_notifications:

ការជូនដំណឹងរបស់ Godot (Godot notifications)
=============================================

គ្រប់ Object នៅក្នុង Godot អនុវត្ត method :ref:`_notification <class_Object_private_method__notification>`។ គោលបំណងរបស់វាគឺដើម្បីអនុញ្ញាតឱ្យ Object ឆ្លើយតបទៅនឹង engine-level callbacks ជាច្រើនដែលអាចទាក់ទងនឹងវា។ ឧទាហរណ៍ ប្រសិនបើ engine ប្រាប់ :ref:`CanvasItem <class_CanvasItem>` ឱ្យ "draw" វានឹងហៅ ``_notification(NOTIFICATION_DRAW)``។

ការជូនដំណឹងមួយចំនួនដូចជា draw មានប្រយោជន៍ក្នុងការ override នៅក្នុង scripts។ ដូច្នេះហើយ Godot បង្ហាញការជូនដំណឹងជាច្រើនទាំងនោះជាមួយនឹងអនុគមន៍ពិសេស៖

- ``_ready()``: ``NOTIFICATION_READY``

- ``_enter_tree()``: ``NOTIFICATION_ENTER_TREE``

- ``_exit_tree()``: ``NOTIFICATION_EXIT_TREE``

- ``_process(delta)``: ``NOTIFICATION_PROCESS``

- ``_physics_process(delta)``: ``NOTIFICATION_PHYSICS_PROCESS``

- ``_draw()``: ``NOTIFICATION_DRAW``

អ្វីដែលអ្នកប្រើប្រាស់ *មិន* ទាន់ដឹងនោះគឺថា notifications មានសម្រាប់ប្រភេទផ្សេងទៀតក្រៅពី Node តែមួយមុខ ឧទាហរណ៍៖

- :ref:`Object::NOTIFICATION_POSTINITIALIZE <class_Object_constant_NOTIFICATION_POSTINITIALIZE>`: callback ដែលដំណើរការអំឡុងពេលចាប់ផ្តើម object (object initialization)។ មិនអាចចូលប្រើបានសម្រាប់ scripts ទេ។

- :ref:`Object::NOTIFICATION_PREDELETE <class_Object_constant_NOTIFICATION_PREDELETE>`: callback ដែលដំណើរការមុនពេល engine លុប Object ពោលគឺ "destructor"។

ហើយ callbacks ជាច្រើនដែល *មាន* នៅក្នុង Nodes មិនមាន dedicated methods ទេ ប៉ុន្តែនៅតែមានប្រយោជន៍ខ្លាំងណាស់។

- :ref:`Node::NOTIFICATION_PARENTED <class_Node_constant_NOTIFICATION_PARENTED>`: callback ដែលដំណើរការរាល់ពេលអ្នកបន្ថែម child node ទៅកាន់ node មួយទៀត។

- :ref:`Node::NOTIFICATION_UNPARENTED <class_Node_constant_NOTIFICATION_UNPARENTED>`: callback ដែលដំណើរការរាល់ពេលអ្នកដក child node ចេញពី node មួយទៀត។

Method ``_notification()`` សកលផ្តល់នូវការចូលប្រើចំពោះ custom notifications ទាំងអស់នេះ។

.. note::
  Methods នៅក្នុងឯកសារដែលមានស្លាកថា "virtual" ក៏មានបំណងឱ្យ override ដោយ scripts ផងដែរ។

  ឧទាហរណ៍បុរាណមួយគឺ method :ref:`_init <class_Object_private_method__init>` នៅក្នុង Object។ ខណៈពេលដែលវាមិនមាន ``NOTIFICATION_*`` សមមូល engine នៅតែហៅ method នេះ។ ភាសាភាគច្រើន (លើកលែងតែ C#) ពឹងផ្អែកលើវាជា constructor។

ដូច្នេះ តើអ្នកគួរប្រើ notifications ឬ virtual functions នីមួយៗទាំងនេះនៅពេលណា?

_process ធៀបនឹង _physics_process ធៀបនឹង \*_input
------------------------------------------------

ប្រើ ``_process()`` នៅពេលអ្នកត្រូវការ delta time រវាង frames ដែលអាស្រ័យលើ framerate។ ប្រសិនបើកូដដែលធ្វើបច្ចុប្បន្នភាពទិន្នន័យ object ត្រូវការធ្វើបច្ចុប្បន្នភាពឱ្យបានញឹកញាប់តាមដែលអាចធ្វើទៅបាន នេះគឺជាកន្លែងដែលត្រឹមត្រូវ។ ការត្រួតពិនិត្យ logic ដែលកើតឡើងដដែលៗ និងការ cache ទិន្នន័យជារឿយៗដំណើរការនៅទីនេះ ប៉ុន្តែវាអាស្រ័យលើថាតើការវាយតម្លៃត្រូវធ្វើបច្ចុប្បន្នភាពញឹកញាប់ប៉ុណ្ណា។ ប្រសិនបើពួកវាមិនចាំបាច់ដំណើរការរាល់ frame ទេ នោះការអនុវត្ត Timer-timeout loop គឺជាជម្រើសមួយទៀត។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Allows for recurring operations that don't trigger script logic
    # every frame (or even every fixed frame).
    func _ready():
        var timer = Timer.new()
        timer.autostart = true
        timer.wait_time = 0.5
        add_child(timer)
        timer.timeout.connect(func():
            print("This block runs every 0.5 seconds")
        )

 .. code-tab:: csharp

    using Godot;

    public partial class MyNode : Node
    {
        // Allows for recurring operations that don't trigger script logic
        // every frame (or even every fixed frame).
        public override void _Ready()
        {
            var timer = new Timer();
            timer.Autostart = true;
            timer.WaitTime = 0.5;
            AddChild(timer);
            timer.Timeout += () => GD.Print("This block runs every 0.5 seconds");
        }
    }

 .. code-tab:: cpp C++

    using namespace godot;

    class MyNode : public Node {
        GDCLASS(MyNode, Node)

    public:
        // Allows for recurring operations that don't trigger script logic
        // every frame (or even every fixed frame).
        virtual void _ready() override {
            Timer *timer = memnew(Timer);
            timer->set_autostart(true);
            timer->set_wait_time(0.5);
            add_child(timer);
            timer->connect("timeout", callable_mp(this, &MyNode::run));
        }

        void run() {
            UtilityFunctions::print("This block runs every 0.5 seconds.");
        }
    };

ប្រើ ``_physics_process()`` នៅពេលអ្នកត្រូវការ delta time រវាង frames ដែលមិនអាស្រ័យលើ framerate។ ប្រសិនបើកូដត្រូវការការធ្វើបច្ចុប្បន្នភាពជាប់លាប់តាមពេលវេលា ដោយមិនគិតពីថាតើពេលវេលាដើរលឿន ឬយឺតប៉ុណ្ណានោះទេ នេះគឺជាកន្លែងដែលត្រឹមត្រូវ។ ប្រតិបត្តិការ kinematic និង object transform ដែលកើតឡើងដដែលៗគួរតែដំណើរការនៅទីនេះ។

ខណៈពេលដែលវាអាចធ្វើទៅបាន ដើម្បីទទួលបានដំណើរការល្អបំផុត អ្នកគួរតែជៀសវាងការត្រួតពិនិត្យ input អំឡុងពេល callbacks ទាំងនេះ។ ``_process()`` និង ``_physics_process()`` នឹងដំណើរការគ្រប់ឱកាស (ពួកវាមិន "សម្រាក" តាមលំនាំដើមទេ)។ ផ្ទុយទៅវិញ ``*_input()`` callbacks នឹងដំណើរការតែលើ frames ដែល engine បានរកឃើញ input ពិតប្រាកដប៉ុណ្ណោះ។

អ្នកអាចពិនិត្យមើល input actions នៅក្នុង input callbacks បានដូចគ្នា។ ប្រសិនបើអ្នកចង់ប្រើ delta time អ្នកអាចទាញយកវាពី delta time methods ដែលពាក់ព័ន្ធតាមតម្រូវការ។

.. tabs::
  .. code-tab:: gdscript GDScript

    # Called every frame, even when the engine detects no input.
    func _process(delta):
        if Input.is_action_just_pressed("ui_select"):
            print(delta)

    # Called during every input event.
    func _unhandled_input(event):
        match event.get_class():
            "InputEventKey":
                if Input.is_action_just_pressed("ui_accept"):
                    print(get_process_delta_time())

  .. code-tab:: csharp

    using Godot;

    public partial class MyNode : Node
    {

        // Called every frame, even when the engine detects no input.
        public void _Process(double delta)
        {
            if (Input.IsActionJustPressed("ui_select"))
            {
                GD.Print(delta);
            }
        }

        // Called during every input event. Equally true for _input().
        public void _UnhandledInput(InputEvent @event)
        {
            switch (@event)
            {
                case InputEventKey:
                    if (Input.IsActionJustPressed("ui_accept"))
                    {
                        GD.Print(GetProcessDeltaTime());
                    }
                    break;
            }
        }

    }

  .. code-tab:: cpp C++

    using namespace godot;

    class MyNode : public Node {
        GDCLASS(MyNode, Node)

    public:
        // Called every frame, even when the engine detects no input.
        virtual void _process(double p_delta) override {
            if (Input::get_singleton->is_action_just_pressed("ui_select")) {
                UtilityFunctions::print(p_delta);
            }
        }

        // Called during every input event. Equally true for _input().
        virtual void _unhandled_input(const Ref<InputEvent> &p_event) override {
            Ref<InputEventKey> key_event = event;
            if (key_event.is_valid() && Input::get_singleton->is_action_just_pressed("ui_accept")) {
                UtilityFunctions::print(get_process_delta_time());
            }
        }
    };

_init ធៀបនឹងការចាប់ផ្តើម (initialization) ធៀបនឹង export
----------------------------------------------------------

ប្រសិនបើ script ចាប់ផ្តើម node subtree ផ្ទាល់ខ្លួនរបស់វាដោយគ្មាន scene កូដនោះគួរតែដំណើរការនៅក្នុង ``_init()``។ ការចាប់ផ្តើម property ផ្សេងទៀត ឬការចាប់ផ្តើមដែលមិនអាស្រ័យលើ SceneTree ក៏គួរតែដំណើរការនៅទីនេះដែរ។

.. note::
  សមមូល C# ទៅនឹង method ``_init()`` របស់ GDScript គឺជា constructor។

``_init()`` ដំណើរការមុន ``_enter_tree()`` ឬ ``_ready()`` ប៉ុន្តែបន្ទាប់ពី script បង្កើត និងចាប់ផ្តើម properties របស់វា។ នៅពេល instantiate scene តម្លៃ property នឹងត្រូវបានកំណត់តាមលំដាប់ដូចខាងក្រោម៖

1. **ការផ្តល់តម្លៃដំបូង (Initial value assignment)៖** property ត្រូវបានផ្តល់តម្លៃចាប់ផ្តើមរបស់វា ឬតម្លៃលំនាំដើមរបស់វាប្រសិនបើមិនបានបញ្ជាក់។ ប្រសិនបើមាន setter វាមិនត្រូវបានប្រើទេ។

2. **ការផ្តល់តម្លៃ** ``_init()`` **៖** តម្លៃរបស់ property ត្រូវបានជំនួសដោយការផ្តល់តម្លៃណាមួយដែលធ្វើឡើងនៅក្នុង ``_init()`` ដែលបង្កឱ្យ setter ដំណើរការ។

3. **ការផ្តល់តម្លៃ Exported (Exported value assignment)៖** តម្លៃរបស់ exported property ត្រូវបានជំនួសម្តងទៀតដោយតម្លៃណាមួយដែលបានកំណត់នៅក្នុង Inspector ដែលបង្កឱ្យ setter ដំណើរការ។

.. tabs::
  .. code-tab:: gdscript GDScript

    # test is initialized to "one", without triggering the setter.
    @export var test: String = "one":
        set(value):
            test = value + "!"

    func _init():
        # Triggers the setter, changing test's value from "one" to "two!".
        test = "two"

    # If you set test to "three" from the Inspector, it would trigger
    # the setter, changing test's value from "two!" to "three!".

  .. code-tab:: csharp

    using Godot;

    public partial class MyNode : Node
    {
        private string _test = "one";

        [Export]
        public string Test
        {
            get { return _test; }
            set { _test = $"{value}!"; }
        }

        public MyNode()
        {
            // Triggers the setter, changing _test's value from "one" to "two!".
            Test = "two";
        }

        // If you set Test to "three" in the Inspector, it would trigger
        // the setter, changing test's value from "two!" to "three!".
    }

  .. code-tab:: cpp C++

    using namespace godot;

    class MyNode : public Node {
        GDCLASS(MyNode, Node)

        String test = "one";

    protected:
        static void _bind_methods() {
            ClassDB::bind_method(D_METHOD("get_test"), &MyNode::get_test);
            ClassDB::bind_method(D_METHOD("set_test", "test"), &MyNode::set_test);
            ADD_PROPERTY(PropertyInfo(Variant::STRING, "test"), "set_test", "get_test");
        }

    public:
        String get_test() { return test; }
        void set_test(String p_test) { test = p_test + "!"; }

        MyNode() {
            // Triggers the setter, changing _test's value from "one" to "two!".
            set_test("two");
        }

        // If you set test to "three" in the Inspector, it would trigger
        // the setter, changing test's value from "two!" to "three!".
    };

ជាលទ្ធផល ការ instantiate script ធៀបនឹង scene អាចប៉ះពាល់ដល់ទាំងការចាប់ផ្តើម *និង* ចំនួនដងដែល engine ហៅ setter។

_ready ធៀបនឹង _enter_tree ធៀបនឹង NOTIFICATION_PARENTED
------------------------------------------------------

នៅពេល instantiate scene ដែលភ្ជាប់ទៅនឹង scene ដែលបានដំណើរការដំបូង Godot នឹង instantiate nodes ចុះតាម tree (ធ្វើការហៅ ``_init()``) ហើយបង្កើត tree ចុះក្រោមពី root។ នេះបណ្តាលឱ្យការហៅ ``_enter_tree()`` ធ្លាក់ចុះតាម tree។ នៅពេល tree ពេញលេញហើយ leaf nodes ហៅ ``_ready``។ Node មួយនឹងហៅ method នេះនៅពេលដែល child nodes ទាំងអស់បានបញ្ចប់ការហៅរបស់ពួកវា។ បន្ទាប់មកនេះបណ្តាលឱ្យមានលំដាប់បញ្ច្រាសត្រឡប់ឡើងទៅកាន់ root របស់ tree វិញ។

នៅពេល instantiate script ឬ standalone scene មួយ nodes មិនត្រូវបានបន្ថែមទៅក្នុង SceneTree ភ្លាមៗនៅពេលបង្កើតទេ ដូច្នេះគ្មាន ``_enter_tree()`` callbacks ដំណើរការឡើយ។ ផ្ទុយទៅវិញ មានតែការហៅ ``_init()`` ប៉ុណ្ណោះដែលកើតឡើង។ នៅពេល scene ត្រូវបានបន្ថែមទៅក្នុង SceneTree ការហៅ ``_enter_tree()`` និង ``_ready()`` នឹងកើតឡើង។

ប្រសិនបើអ្នកត្រូវការបង្កឱ្យមានឥរិយាបថដែលកើតឡើងនៅពេល nodes ភ្ជាប់ជា child ទៅនឹង node មួយទៀត ដោយមិនគិតថាតើវាកើតឡើងជាផ្នែកនៃ main/active scene ឬអត់ អ្នកអាចប្រើ :ref:`PARENTED <class_Node_constant_NOTIFICATION_PARENTED>` notification។ ឧទាហរណ៍ ខាងក្រោមនេះគឺជាកូដខ្លីដែលភ្ជាប់ method របស់ node ទៅនឹង custom signal នៅលើ parent node ដោយមិនបរាជ័យ។ មានប្រយោជន៍លើ data-centric nodes ដែលអាចត្រូវបានបង្កើតនៅពេល runtime។

.. tabs::
  .. code-tab:: gdscript GDScript

    extends Node

    var parent_cache

    func connection_check():
        return parent_cache.has_user_signal("interacted_with")

    func _notification(what):
        match what:
            NOTIFICATION_PARENTED:
                parent_cache = get_parent()
                if connection_check():
                    parent_cache.interacted_with.connect(_on_parent_interacted_with)
            NOTIFICATION_UNPARENTED:
                if connection_check():
                    parent_cache.interacted_with.disconnect(_on_parent_interacted_with)

    func _on_parent_interacted_with():
        print("I'm reacting to my parent's interaction!")

  .. code-tab:: csharp

    using Godot;

    public partial class MyNode : Node
    {
        private Node _parentCache;

        public bool ConnectionCheck()
        {
            return _parentCache.HasUserSignal("InteractedWith");
        }

        public override void _Notification(int what)
        {
            switch ((long)what)
            {
                case NotificationParented:
                    _parentCache = GetParent();
                    if (ConnectionCheck())
                    {
                        _parentCache.Connect("InteractedWith", Callable.From(OnParentInteractedWith));
                    }
                    break;
                case NotificationUnparented:
                    if (ConnectionCheck())
                    {
                        _parentCache.Disconnect("InteractedWith", Callable.From(OnParentInteractedWith));
                    }
                    break;
            }
        }

        private void OnParentInteractedWith()
        {
            GD.Print("I'm reacting to my parent's interaction!");
        }
    }

  .. code-tab:: cpp C++

    using namespace godot;

    class MyNode : public Node {
        GDCLASS(MyNode, Node)

        Node *parent_cache = nullptr;

        void on_parent_interacted_with() {
            UtilityFunctions::print("I'm reacting to my parent's interaction!");
        }

    public:
        void connection_check() {
            return parent_cache->has_user_signal("interacted_with");
        }

        void _notification(int p_what) {
            switch (p_what) {
                case NOTIFICATION_PARENTED:
                    parent_cache = get_parent();
                    if (connection_check()) {
                        parent_cache->connect("interacted_with", callable_mp(this, &MyNode::on_parent_interacted_with));
                    }
                    break;
                case NOTIFICATION_UNPARENTED:
                    if (connection_check()) {
                        parent_cache->disconnect("interacted_with", callable_mp(this, &MyNode::on_parent_interacted_with));
                    }
                    break;
            }
        }
    };
