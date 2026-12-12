.. _doc_overridable_functions:

អនុគមន៍ដែលអាចបំពានបាន (Overridable functions)
==================================================

ថ្នាក់ Node របស់ Godot ផ្តល់នូវអនុគមន៍និម្មិត (virtual functions) ដែលអ្នកអាចបំពាន (override) ដើម្បីធ្វើបច្ចុប្បន្នភាព node រៀងរាល់ហ្វ្រេម ឬនៅពេលមានព្រឹត្តិការណ៍ជាក់លាក់ ដូចជានៅពេលពួកវាចូលទៅក្នុង scene tree។

ឯកសារនេះបង្ហាញពីអនុគមន៍ដែលអ្នកនឹងប្រើញឹកញាប់បំផុត។

.. seealso:: នៅពីក្រោយឆាក អនុគមន៍ទាំងនេះពឹងផ្អែកលើប្រព័ន្ធជូនដំណឹងកម្រិតទាប (low-level notifications system) របស់ Godot។
             ដើម្បីស្វែងយល់បន្ថែមអំពីវា សូមមើល :ref:`doc_godot_notifications`។

មានអនុគមន៍ពីរដែលអនុញ្ញាតឱ្យអ្នកចាប់ផ្តើម (initialize) និងទាញយក node ក្រៅពី constructor របស់ថ្នាក់៖ ``_enter_tree()`` និង ``_ready()``។

នៅពេលដែល node ចូលទៅក្នុង Scene Tree វានឹងក្លាយជាសកម្ម ហើយម៉ាស៊ីនហ្គេមហៅវិធីសាស្ត្រ ``_enter_tree()`` របស់វា។ កូនរបស់ node នោះប្រហែលជាមិនទាន់ជាផ្នែកនៃ scene សកម្មនៅឡើយទេ។ ដោយសារអ្នកអាចដក និងបន្ថែម node ទៅក្នុង scene tree ឡើងវិញបាន អនុគមន៍នេះអាចត្រូវបានហៅច្រើនដងពេញមួយអាយុកាលរបស់ node។

ភាគច្រើន អ្នកនឹងប្រើ ``_ready()`` ជំនួសវិញ។ អនុគមន៍នេះត្រូវបានហៅតែម្តងគត់នៅក្នុងអាយុកាលរបស់ node បន្ទាប់ពី ``_enter_tree()``។ ``_ready()`` ធានាថាកូនទាំងអស់បានចូលទៅក្នុង scene tree រួចរាល់ជាមុនសិន ដូច្នេះអ្នកអាចហៅ ``get_node()`` លើពួកវាដោយសុវត្ថិភាព។

.. seealso:: ដើម្បីស្វែងយល់បន្ថែមអំពីការទទួលបានសេចក្តីយោង node សូមអាន
             :ref:`doc_nodes_and_scene_instances`។

callback មួយទៀតដែលពាក់ព័ន្ធគឺ ``_exit_tree()`` ដែលម៉ាស៊ីនហ្គេមហៅរាល់ពេលដែល node ជិតចាកចេញពី scene tree។ វាអាចកើតឡើងនៅពេលអ្នកហៅ :ref:`Node.remove_child() <class_Node_method_remove_child>` ឬនៅពេលអ្នករំដោះ (free) node មួយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called every time the node enters the scene tree.
    func _enter_tree():
        pass

    # Called when both the node and its children have entered the scene tree.
    func _ready():
        pass

    # Called when the node is about to leave the scene tree, after all its
    # children received the _exit_tree() callback.
    func _exit_tree():
        pass

 .. code-tab:: csharp

    // Called every time the node enters the scene tree.
    public override void _EnterTree()
    {
        base._EnterTree();
    }

    // Called when both the node and its children have entered the scene tree.
    public override void _Ready()
    {
        base._Ready();
    }

    // Called when the node is about to leave the scene tree, after all its
    // children.
    public override void _ExitTree()
    {
        base._ExitTree();
    }

វិធីសាស្ត្រនិម្មិតពីរគឺ ``_process()`` និង ``_physics_process()`` អនុញ្ញាតឱ្យអ្នកធ្វើបច្ចុប្បន្នភាព node រៀងរាល់ហ្វ្រេម និងរៀងរាល់ហ្វ្រេមរូបវិទ្យា (physics frame) រៀងៗខ្លួន។ សម្រាប់ព័ត៌មានបន្ថែម សូមអានឯកសារជាក់លាក់៖ :ref:`doc_idle_and_physics_processing`។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called every frame.
    func _process(delta):
        pass

    # Called every physics frame.
    func _physics_process(delta):
        pass

 .. code-tab:: csharp

    public override void _Process(double delta)
    {
        // Called every frame.
        base._Process(delta);
    }

    public override void _PhysicsProcess(double delta)
    {
        // Called every physics frame.
        base._PhysicsProcess(delta);
    }

អនុគមន៍ callback ភ្ជាប់មកជាមួយដ៏សំខាន់ពីរទៀតគឺ :ref:`Node._unhandled_input() <class_Node_private_method__unhandled_input>` និង :ref:`Node._input() <class_Node_private_method__input>` ដែលអ្នកប្រើសម្រាប់ទាំងការទទួល និងដំណើរការព្រឹត្តិការណ៍បញ្ចូល (input events) នីមួយៗ។ វិធីសាស្ត្រ ``_unhandled_input()`` ទទួលរាល់ការចុចគ្រាប់ចុច ការចុចកណ្តុរ ជាដើម ដែលមិនទាន់ត្រូវបានគ្រប់គ្រងរួចនៅក្នុង callback ``_input()`` ឬនៅក្នុងសមាសភាគ UI។ អ្នកគួរប្រើវាសម្រាប់ការបញ្ចូលក្នុងការលេងហ្គេម (gameplay input) ជាទូទៅ។ callback ``_input()`` អនុញ្ញាតឱ្យអ្នកស្ទាក់ចាប់ និងដំណើរការព្រឹត្តិការណ៍បញ្ចូលមុនពេល ``_unhandled_input()`` ទទួលបានពួកវា។

ដើម្បីស្វែងយល់បន្ថែមអំពីការបញ្ចូលនៅក្នុង Godot សូមមើល :ref:`ផ្នែក Input <toc-learn-features-inputs>`។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called once for every event.
    func _unhandled_input(event):
        pass

    # Called once for every event before _unhandled_input(), allowing you to
    # consume some events.
    func _input(event):
        pass

 .. code-tab:: csharp

    // Called once for every event.
    public override void _UnhandledInput(InputEvent @event)
    {
        base._UnhandledInput(@event);
    }

    // Called once for every event before _UnhandledInput(), allowing you to
    // consume some events.
    public override void _Input(InputEvent @event)
    {
        base._Input(@event);
    }

មានអនុគមន៍ដែលអាចបំពានបានជាច្រើនទៀត ដូចជា :ref:`Node._get_configuration_warnings() <class_Node_private_method__get_configuration_warnings>`។ ប្រភេទ node ឯកទេសផ្តល់នូវ callback បន្ថែមទៀត ដូចជា :ref:`CanvasItem._draw() <class_CanvasItem_private_method__draw>` ដើម្បីគូរតាមកម្មវិធី ឬ :ref:`Control._gui_input() <class_Control_private_method__gui_input>` ដើម្បីគ្រប់គ្រងការចុច និងការបញ្ចូលលើធាតុ UI។
