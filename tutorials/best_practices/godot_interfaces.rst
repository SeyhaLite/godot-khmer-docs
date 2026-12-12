.. _doc_godot_interfaces:

ចំណុចប្រទាក់ Godot (Godot interfaces)
=====================================

ជារឿយៗ អ្នកត្រូវការ scripts ដែលពឹងផ្អែកលើ objects ផ្សេងទៀតសម្រាប់មុខងារនានា។ ដំណើរការនេះមាន 2 ផ្នែក៖

1. ការទទួលបាន reference ទៅកាន់ object ដែលសន្មត់ថាមានមុខងារទាំងនោះ។

2. ការចូលប្រើទិន្នន័យ ឬ logic ពី object នោះ។

ផ្នែកដែលនៅសល់នៃមេរៀននេះរៀបរាប់អំពីវិធីផ្សេងៗក្នុងការធ្វើរឿងទាំងអស់នេះ។

ការទទួលបាន Object References
-----------------------------

សម្រាប់ :ref:`Objects <class_Object>` ទាំងអស់ វិធីមូលដ្ឋានបំផុតក្នុងការ reference ពួកវាគឺការទទួលបាន reference ទៅកាន់ object ដែលមានស្រាប់ពី instance មួយទៀតដែលទទួលបាន។

.. tabs::
  .. code-tab:: gdscript GDScript

    var obj = node.object # Property access.
    var obj = node.get_object() # Method access.

  .. code-tab:: csharp

    GodotObject obj = node.Object; // Property access.
    GodotObject obj = node.GetObject(); // Method access.

គោលការណ៍ដូចគ្នានេះអនុវត្តចំពោះ :ref:`RefCounted <class_RefCounted>` objects។ ខណៈពេលដែលអ្នកប្រើប្រាស់ជារឿយៗចូលប្រើ :ref:`Node <class_Node>` និង :ref:`Resource <class_Resource>` តាមវិធីនេះ វិធានការជំនួសផ្សេងទៀតក៏មានផងដែរ។

ជំនួសឱ្យការចូលប្រើ property ឬ method អ្នកអាចទទួលបាន Resources ដោយការចូលប្រើតាមរយៈ load។

.. tabs::
  .. code-tab:: gdscript GDScript

    # If you need an "export const var" (which doesn't exist), use a conditional
    # setter for a tool script that checks if it's executing in the editor.
    # The `@tool` annotation must be placed at the top of the script.
    @tool

    # Load resource during scene load.
    var preres = preload(path)
    # Load resource when program reaches statement.
    var res = load(path)

    # Note that users load scenes and scripts, by convention, with PascalCase
    # names (like typenames), often into constants.
    const MyScene = preload("my_scene.tscn") # Static load
    const MyScript = preload("my_script.gd")

    # This type's value varies, i.e. it is a variable, so it uses snake_case.
    @export var script_type: Script

    # Must configure from the editor, defaults to null.
    @export var const_script: Script:
        set(value):
            if Engine.is_editor_hint():
                const_script = value

    # Warn users if the value hasn't been set.
    func _get_configuration_warnings():
        if not const_script:
            return ["Must initialize property 'const_script'."]

        return []

  .. code-tab:: csharp

    // Tool script added for the sake of the "const [Export]" example.
    [Tool]
    public MyType
    {
        // Property initializations load during Script instantiation, i.e. .new().
        // No "preload" loads during scene load exists in C#.

        // Initialize with a value. Editable at runtime.
        public Script MyScript = GD.Load<Script>("res://Path/To/MyScript.cs");

        // Initialize with same value. Value cannot be changed.
        public readonly Script MyConstScript = GD.Load<Script>("res://Path/To/MyScript.cs");

        // Like 'readonly' due to inaccessible setter.
        // But, value can be set during constructor, i.e. MyType().
        public Script MyNoSetScript { get; } = GD.Load<Script>("res://Path/To/MyScript.cs");

        // If need a "const [Export]" (which doesn't exist), use a
        // conditional setter for a tool script that checks if it's executing
        // in the editor.
        private PackedScene _enemyScn;

        [Export]
        public PackedScene EnemyScn
        {
            get { return _enemyScn; }
            set
            {
                if (Engine.IsEditorHint())
                {
                    _enemyScn = value;
                }
            }
        };

        // Warn users if the value hasn't been set.
        public string[] _GetConfigurationWarnings()
        {
            if (EnemyScn == null)
            {
                return ["Must initialize property 'EnemyScn'."];
            }
            return [];
        }
    }

សូមចំណាំចំណុចខាងក្រោម៖

1. មានវិធីជាច្រើនដែលភាសាមួយអាចផ្ទុក resources បែបនេះ។

2. នៅពេលរចនារបៀបដែល objects នឹងចូលប្រើទិន្នន័យ កុំភ្លេចថាអ្នកក៏អាចបញ្ជូន resources ជុំវិញជា references បានផងដែរ។

3. សូមចងចាំថាការផ្ទុក resource ទាញយក cached resource instance ដែលរក្សាទុកដោយ engine។ ដើម្បីទទួលបាន object ថ្មី អ្នកត្រូវតែ :ref:`duplicate <class_Resource_method_duplicate>` reference ដែលមានស្រាប់ ឬ instantiate មួយពីដំបូងដោយប្រើ ``new()``។

Nodes ក៏មានចំណុចចូលប្រើជំនួសផងដែរ៖ SceneTree។

.. tabs::
  .. code-tab:: gdscript GDScript

    extends Node

    # Slow.
    func dynamic_lookup_with_dynamic_nodepath():
        print(get_node("Child"))

    # Faster. GDScript only.
    func dynamic_lookup_with_cached_nodepath():
        print($Child)

    # Fastest. Doesn't break if node moves later.
    # Note that `@onready` annotation is GDScript-only.
    # Other languages must do...
    #     var child
    #     func _ready():
    #         child = get_node("Child")
    @onready var child = $Child
    func lookup_and_cache_for_future_access():
        print(child)

    # Fastest. Doesn't break if node is moved in the Scene tree dock.
    # Node must be selected in the inspector as it's an exported property.
    @export var child: Node
    func lookup_and_cache_for_future_access():
        print(child)

    # Delegate reference assignment to an external source.
    # Con: need to perform a validation check.
    # Pro: node makes no requirements of its external structure.
    #      'prop' can come from anywhere.
    var prop
    func call_me_after_prop_is_initialized_by_parent():
        # Validate prop in one of three ways.

        # Fail with no notification.
        if not prop:
            return

        # Fail with an error message.
        if not prop:
            printerr("'prop' wasn't initialized")
            return

        # Fail and terminate.
        # NOTE: Scripts run from a release export template don't run `assert`s.
        assert(prop, "'prop' wasn't initialized")

    # Use an autoload.
    # Dangerous for typical nodes, but useful for true singleton nodes
    # that manage their own data and don't interfere with other objects.
    func reference_a_global_autoloaded_variable():
        print(globals)
        print(globals.prop)
        print(globals.my_getter())

  .. code-tab:: csharp

    using Godot;
    using System;
    using System.Diagnostics;

    public class MyNode : Node
    {
        // Slow
        public void DynamicLookupWithDynamicNodePath()
        {
            GD.Print(GetNode("Child"));
        }

        // Fastest. Lookup node and cache for future access.
        // Doesn't break if node moves later.
        private Node _child;
        public void _Ready()
        {
            _child = GetNode("Child");
        }
        public void LookupAndCacheForFutureAccess()
        {
            GD.Print(_child);
        }

        // Delegate reference assignment to an external source.
        // Con: need to perform a validation check.
        // Pro: node makes no requirements of its external structure.
        //      'prop' can come from anywhere.
        public object Prop { get; set; }
        public void CallMeAfterPropIsInitializedByParent()
        {
            // Validate prop in one of three ways.

            // Fail with no notification.
            if (prop == null)
            {
                return;
            }

            // Fail with an error message.
            if (prop == null)
            {
                GD.PrintErr("'Prop' wasn't initialized");
                return;
            }

            // Fail with an exception.
            if (prop == null)
            {
                throw new InvalidOperationException("'Prop' wasn't initialized.");
            }

            // Fail and terminate.
            // Note: Scripts run from a release export template don't run `Debug.Assert`s.
            Debug.Assert(Prop, "'Prop' wasn't initialized");
        }

        // Use an autoload.
        // Dangerous for typical nodes, but useful for true singleton nodes
        // that manage their own data and don't interfere with other objects.
        public void ReferenceAGlobalAutoloadedVariable()
        {
            MyNode globals = GetNode<MyNode>("/root/Globals");
            GD.Print(globals);
            GD.Print(globals.Prop);
            GD.Print(globals.MyGetter());
        }
    };

.. _doc_accessing_data_or_logic_from_object:

ការចូលប្រើទិន្នន័យ ឬ Logic ពី Object មួយ
----------------------------------------

Scripting API របស់ Godot គឺជា duck-typed។ នេះមានន័យថា ប្រសិនបើ script មួយអនុវត្តប្រតិបត្តិការមួយ Godot មិនផ្ទៀងផ្ទាត់ថាវាគាំទ្រប្រតិបត្តិការនោះតាម **type** ទេ។ ផ្ទុយទៅវិញ វាពិនិត្យមើលថា object នោះ **អនុវត្ត (implements)** method នីមួយៗឬអត់។

ឧទាហរណ៍ class :ref:`CanvasItem <class_CanvasItem>` មាន property ``visible``។ Properties ទាំងអស់ដែលត្រូវបានបង្ហាញទៅកាន់ scripting API តាមពិតគឺជាគូ setter និង getter ដែលភ្ជាប់ទៅនឹងឈ្មោះមួយ។ ប្រសិនបើអ្នកព្យាយាមចូលប្រើ :ref:`CanvasItem.visible <class_CanvasItem_property_visible>` នោះ Godot នឹងធ្វើការត្រួតពិនិត្យដូចខាងក្រោមតាមលំដាប់លំដោយ៖

- ប្រសិនបើ object មាន script ភ្ជាប់មកជាមួយ វានឹងព្យាយាមកំណត់ property តាមរយៈ script។ នេះបើកឱកាសឱ្យ scripts អាច override property ដែលបានកំណត់នៅលើ base object ដោយ override setter method សម្រាប់ property នោះ។

- ប្រសិនបើ script មិនមាន property នោះទេ វានឹងធ្វើការរកមើល HashMap នៅក្នុង ClassDB សម្រាប់ property "visible" ធៀបនឹង CanvasItem class និងប្រភេទ inherited ទាំងអស់របស់វា។ ប្រសិនបើរកឃើញ វានឹងហៅ bound setter ឬ getter។ សម្រាប់ព័ត៌មានបន្ថែមអំពី HashMaps សូមមើលឯកសារ :ref:`ចំណូលចិត្តផ្នែកទិន្នន័យ <doc_data_preferences>`។

- ប្រសិនបើរកមិនឃើញ វានឹងធ្វើការត្រួតពិនិត្យជាក់លាក់ដើម្បីមើលថាតើអ្នកប្រើប្រាស់ចង់ចូលប្រើ properties "script" ឬ "meta" ឬអត់។

- ប្រសិនបើមិនមែនទេ វានឹងពិនិត្យរកការអនុវត្ត ``_set``/``_get`` (អាស្រ័យលើប្រភេទនៃការចូលប្រើ) នៅក្នុង CanvasItem និងប្រភេទ inherited របស់វា។ Methods ទាំងនេះអាចអនុវត្ត logic ដែលផ្តល់ចំណាប់អារម្មណ៍ថា Object មាន property មួយ។ នេះក៏ជាករណីដូចគ្នាជាមួយ method ``_get_property_list`` ផងដែរ។

  - ចំណាំថារឿងនេះកើតឡើងសូម្បីតែសម្រាប់ឈ្មោះ symbol ដែលមិនស្របច្បាប់ ដូចជាឈ្មោះដែលផ្តើមដោយលេខ ឬមានសញ្ញា slash (/) ក៏ដោយ។

ជាលទ្ធផល ប្រព័ន្ធ duck-typed នេះអាចកំណត់ទីតាំង property នៅក្នុង script, class របស់ object, ឬ class ណាមួយដែល object នោះ inherit ប៉ុន្តែសម្រាប់តែអ្វីៗដែល extend ពី Object ប៉ុណ្ណោះ។

Godot ផ្តល់ជម្រើសជាច្រើនសម្រាប់ការអនុវត្ត runtime checks លើការចូលប្រើទាំងនេះ៖

- ការចូលប្រើ property បែប duck-typed។ ទាំងនេះនឹងជាការត្រួតពិនិត្យ property (ដូចបានរៀបរាប់ខាងលើ)។ ប្រសិនបើប្រតិបត្តិការមិនត្រូវបានគាំទ្រដោយ object ទេ ការប្រតិបត្តិនឹងបញ្ឈប់។

  .. tabs::
    .. code-tab:: gdscript GDScript

      # All Objects have duck-typed get, set, and call wrapper methods.
      get_parent().set("visible", false)

      # Using a symbol accessor, rather than a string in the method call,
      # will implicitly call the `set` method which, in turn, calls the
      # setter method bound to the property through the property lookup
      # sequence.
      get_parent().visible = false

      # Note that if one defines a _set and _get that describe a property's
      # existence, but the property isn't recognized in any _get_property_list
      # method, then the set() and get() methods will work, but the symbol
      # access will claim it can't find the property.

    .. code-tab:: csharp

      // All Objects have duck-typed Get, Set, and Call wrapper methods.
      GetParent().Set("visible", false);

      // C# is a static language, so it has no dynamic symbol access, e.g.
      // `GetParent().Visible = false` won't work.

- ការត្រួតពិនិត្យ method។ ក្នុងករណី :ref:`CanvasItem.visible <class_CanvasItem_property_visible>` អ្នកអាចចូលប្រើ methods, ``set_visible`` និង ``is_visible`` ដូច method ផ្សេងទៀតដែរ។

  .. tabs::
    .. code-tab:: gdscript GDScript

      var child = get_child(0)

      # Dynamic lookup.
      child.call("set_visible", false)

      # Symbol-based dynamic lookup.
      # GDScript aliases this into a 'call' method behind the scenes.
      child.set_visible(false)

      # Dynamic lookup, checks for method existence first.
      if child.has_method("set_visible"):
          child.set_visible(false)

      # Cast check, followed by dynamic lookup.
      # Useful when you make multiple "safe" calls knowing that the class
      # implements them all. No need for repeated checks.
      # Tricky if one executes a cast check for a user-defined type as it
      # forces more dependencies.
      if child is CanvasItem:
          child.set_visible(false)
          child.show_on_top = true

      # If one does not wish to fail these checks without notifying users,
      # one can use an assert instead. These will trigger runtime errors
      # immediately if not true.
      assert(child.has_method("set_visible"))
      assert(child.is_in_group("offer"))
      assert(child is CanvasItem)

      # Can also use object labels to imply an interface, i.e. assume it
      # implements certain methods.
      # There are two types, both of which only exist for Nodes: Names and
      # Groups.

      # Assuming...
      # A "Quest" object exists and 1) that it can "complete" or "fail" and
      # that it will have text available before and after each state...

      # 1. Use a name.
      var quest = $Quest
      print(quest.text)
      quest.complete() # or quest.fail()
      print(quest.text) # implied new text content

      # 2. Use a group.
      for a_child in get_children():
          if a_child.is_in_group("quest"):
              print(quest.text)
              quest.complete() # or quest.fail()
              print(quest.text) # implied new text content

      # Note that these interfaces are project-specific conventions the team
      # defines (which means documentation! But maybe worth it?).
      # Any script that conforms to the documented "interface" of the name or
      # group can fill in for it.

    .. code-tab:: csharp

      Node child = GetChild(0);

      // Dynamic lookup.
      child.Call("SetVisible", false);

      // Dynamic lookup, checks for method existence first.
      if (child.HasMethod("SetVisible"))
      {
          child.Call("SetVisible", false);
      }

      // Use a group as if it were an "interface", i.e. assume it implements
      // certain methods.
      // Requires good documentation for the project to keep it reliable
      // (unless you make editor tools to enforce it at editor time).
      // Note, this is generally not as good as using an actual interface in
      // C#, but you can't set C# interfaces from the editor since they are
      // language-level features.
      if (child.IsInGroup("Offer"))
      {
          child.Call("Accept");
          child.Call("Reject");
      }

      // Cast check, followed by static lookup.
      CanvasItem ci = GetParent() as CanvasItem;
      if (ci != null)
      {
          ci.SetVisible(false);

          // useful when you need to make multiple safe calls to the class
          ci.ShowOnTop = true;
      }

      // If one does not wish to fail these checks without notifying users,
      // one can use an assert instead. These will trigger runtime errors
      // immediately if not true.
      Debug.Assert(child.HasMethod("set_visible"));
      Debug.Assert(child.IsInGroup("offer"));
      Debug.Assert(CanvasItem.InstanceHas(child));

      // Can also use object labels to imply an interface, i.e. assume it
      // implements certain methods.
      // There are two types, both of which only exist for Nodes: Names and
      // Groups.

      // Assuming...
      // A "Quest" object exists and 1) that it can "Complete" or "Fail" and
      // that it will have Text available before and after each state...

      // 1. Use a name.
      Node quest = GetNode("Quest");
      GD.Print(quest.Get("Text"));
      quest.Call("Complete"); // or "Fail".
      GD.Print(quest.Get("Text")); // Implied new text content.

      // 2. Use a group.
      foreach (Node AChild in GetChildren())
      {
          if (AChild.IsInGroup("quest"))
          {
            GD.Print(quest.Get("Text"));
            quest.Call("Complete"); // or "Fail".
            GD.Print(quest.Get("Text")); // Implied new text content.
          }
      }

      // Note that these interfaces are project-specific conventions the team
      // defines (which means documentation! But maybe worth it?).
      // Any script that conforms to the documented "interface" of the
      // name or group can fill in for it. Also note that in C#, these methods
      // will be slower than static accesses with traditional interfaces.

- ប្រគល់ការចូលប្រើទៅឱ្យ :ref:`Callable <class_Callable>`។ វិធីនេះអាចមានប្រយោជន៍ក្នុងករណីដែលអ្នកត្រូវការកម្រិតសេរីភាពអតិបរមាពី dependencies។ ក្នុងករណីនេះ អ្នកពឹងផ្អែកលើបរិបទខាងក្រៅដើម្បីរៀបចំ method។

.. tabs::
  .. code-tab:: gdscript GDScript

    # child.gd
    extends Node
    var fn = null

    func my_method():
        if fn:
            fn.call()

    # parent.gd
    extends Node

    @onready var child = $Child

    func _ready():
        child.fn = print_me
        child.my_method()

    func print_me():
        print(name)

  .. code-tab:: csharp

    // Child.cs
    using Godot;

    public partial class Child : Node
    {
        public Callable? Callable { get; set; }

        public void MyMethod()
        {
            Callable?.Call();
        }
    }

    // Parent.cs
    using Godot;

    public partial class Parent : Node
    {
        private Child _child;

        public void _Ready()
        {
            _child = GetNode<Child>("Child");
            _child.Callable = Callable.From(PrintMe);
            _child.MyMethod();
        }

        public void PrintMe()
        {
            GD.Print(Name);
        }
    }

យុទ្ធសាស្ត្រទាំងនេះរួមចំណែកដល់ការរចនាដែលអាចបត់បែនបានរបស់ Godot។ ក្នុងចំណោមពួកវា អ្នកប្រើប្រាស់មានឧបករណ៍ជាច្រើនដើម្បីបំពេញតម្រូវការជាក់លាក់របស់ពួកគេ។
