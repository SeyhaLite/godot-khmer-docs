.. _doc_running_code_in_the_editor:

ការដំណើរការកូដនៅក្នុងកម្មវិធីកែសម្រួល (Running code in the editor)
====================================================================

តើ ``@tool`` គឺជាអ្វី?
-----------------------

``@tool`` គឺជាបន្ទាត់កូដដ៏មានអានុភាពមួយ ដែលនៅពេលបន្ថែមនៅផ្នែកខាងលើនៃស្គ្រីបរបស់អ្នក
ធ្វើឱ្យវាដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល។ អ្នកក៏អាចសម្រេចចិត្តថាផ្នែកណានៃស្គ្រីប
ដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល ផ្នែកណានៅក្នុងហ្គេម និងផ្នែកណានៅក្នុងទាំងពីរ។

អ្នកអាចប្រើវាដើម្បីធ្វើរឿងជាច្រើន ប៉ុន្តែវាមានប្រយោជន៍បំផុតក្នុងការរចនាកម្រិត (level design)
សម្រាប់ការបង្ហាញដោយមើលឃើញនូវអ្វីដែលពិបាកនឹងទស្សន៍ទាយដោយខ្លួនឯង។ នេះគឺជា
ករណីប្រើប្រាស់មួយចំនួន៖

- ប្រសិនបើអ្នកមានកាំភ្លើងធំដែលបាញ់គ្រាប់កាំភ្លើងធំដែលរងផលប៉ះពាល់ដោយរូបវិទ្យា (ទំនាញផែនដី)
  អ្នកអាចគូរគន្លងនៃគ្រាប់កាំភ្លើងធំនៅក្នុងកម្មវិធីកែសម្រួល ដែលធ្វើឱ្យការរចនាកម្រិត
  កាន់តែងាយស្រួល។
- ប្រសិនបើអ្នកមានបន្ទះលោត (jumppads) ដែលមានកម្ពស់លោតខុសៗគ្នា អ្នកអាចគូរកម្ពស់លោតអតិបរមា
  ដែលអ្នកលេងនឹងទៅដល់ប្រសិនបើគេលោតលើវា ដែលធ្វើឱ្យការរចនាកម្រិត
  កាន់តែងាយស្រួលផងដែរ។
- ប្រសិនបើអ្នកលេងរបស់អ្នកមិនប្រើ sprite ទេ ប៉ុន្តែគូរខ្លួនឯងដោយប្រើកូដ អ្នកអាចធ្វើឱ្យ
  កូដគូរនោះដំណើរការនៅក្នុងកម្មវិធីកែសម្រួលដើម្បីមើលឃើញអ្នកលេងរបស់អ្នក។

.. danger::

    ស្គ្រីប ``@tool`` ដំណើរការនៅខាងក្នុងកម្មវិធីកែសម្រួល ហើយអនុញ្ញាតឱ្យអ្នកចូលប្រើ scene tree
    នៃ scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្ន។ នេះគឺជាមុខងារដ៏មានអានុភាពមួយដែលភ្ជាប់មកជាមួយ
    ការព្រមានផងដែរ ព្រោះកម្មវិធីកែសម្រួលមិនរួមបញ្ចូលការការពារសម្រាប់ការប្រើប្រាស់ខុសដែលអាចកើតមាននៃ
    ស្គ្រីប ``@tool`` នោះទេ។
    ត្រូវប្រុងប្រយ័ត្ន **បំផុត** នៅពេលគ្រប់គ្រង scene tree ជាពិសេសតាមរយៈ
    :ref:`Node.queue_free<class_Node_method_queue_free>` ព្រោះវាអាចបណ្តាលឱ្យ
    គាំង (crashes) ប្រសិនបើអ្នករំដោះ node ខណៈពេលកម្មវិធីកែសម្រួលដំណើរការតក្កវិជ្ជាដែលពាក់ព័ន្ធនឹងវា។

របៀបប្រើ ``@tool``
------------------

ដើម្បីបង្វែរស្គ្រីបទៅជា tool សូមបន្ថែមការចំណាំ (annotation) ``@tool`` នៅផ្នែកខាងលើនៃកូដរបស់អ្នក។

ដើម្បីពិនិត្យមើលថាតើអ្នកកំពុងស្ថិតនៅក្នុងកម្មវិធីកែសម្រួលបច្ចុប្បន្នឬអត់ សូមប្រើ៖ ``Engine.is_editor_hint()``។

ឧទាហរណ៍ ប្រសិនបើអ្នកចង់ដំណើរការកូដខ្លះតែនៅក្នុងកម្មវិធីកែសម្រួលប៉ុណ្ណោះ សូមប្រើ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    if Engine.is_editor_hint():
        # Code to execute when in editor.

 .. code-tab:: csharp

    if (Engine.IsEditorHint())
    {
        // Code to execute when in editor.
    }

ម្យ៉ាងវិញទៀត ប្រសិនបើអ្នកចង់ដំណើរការកូដតែនៅក្នុងហ្គេមប៉ុណ្ណោះ គ្រាន់តែបដិសេធ
ឃ្លាដដែលនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    if not Engine.is_editor_hint():
        # Code to execute when in game.

 .. code-tab:: csharp

    if (!Engine.IsEditorHint())
    {
        // Code to execute when in game.
    }

ផ្នែកនៃកូដដែលមិនមានលក្ខខណ្ឌទាំង 2 ខាងលើណាមួយទេ នឹងដំណើរការទាំង
នៅក្នុងកម្មវិធីកែសម្រួល និងនៅក្នុងហ្គេម។

នេះគឺជារបៀបដែលអនុគមន៍ ``_process()`` អាចមើលទៅសម្រាប់អ្នក៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _process(delta):
        if Engine.is_editor_hint():
            # Code to execute in editor.

        if not Engine.is_editor_hint():
            # Code to execute in game.

        # Code to execute both in editor and in game.

 .. code-tab:: csharp

    public override void _Process(double delta)
    {
        if (Engine.IsEditorHint())
        {
            // Code to execute in editor.
        }

        if (!Engine.IsEditorHint())
        {
            // Code to execute in game.
        }

        // Code to execute both in editor and in game.
    }

.. _doc_running_code_in_the_editor_important_information:

ព័ត៌មានសំខាន់
-------------

វិធានទូទៅគឺថា **ស្គ្រីប GDScript ផ្សេងទៀតណាមួយដែល tool script របស់អ្នកប្រើក៏ត្រូវតែ
*ជា* tool ផងដែរ**។ កម្មវិធីកែសម្រួលមិនអាចបង្កើត instance ពីឯកសារ GDScript
ដោយគ្មាន ``@tool`` បានទេ ដែលមានន័យថាអ្នកមិនអាចហៅវិធីសាស្រ្ត ឬយោងអថេរសមាជិក
ពីពួកវាបានទេ។ ទោះជាយ៉ាងណាក៏ដោយ ដោយសារវិធីសាស្រ្ត static ថេរ (constants) និង
enum អាចត្រូវបានប្រើដោយមិនចាំបាច់បង្កើត instance វាអាចទៅរួចក្នុងការហៅពួកវា ឬ
យោងពួកវាពីស្គ្រីប ``@tool`` ទៅលើស្គ្រីបផ្សេងទៀតដែលមិនមែនជា tool។ ករណីលើកលែងមួយចំពោះ
បញ្ហានេះគឺ :ref:`អថេរ static <doc_gdscript_basics_static_variables>`។
ប្រសិនបើអ្នកព្យាយាមអានតម្លៃរបស់អថេរ static នៅក្នុងស្គ្រីបដែលមិនមាន
``@tool`` វានឹងត្រឡប់ ``null`` ជានិច្ច ប៉ុន្តែនឹងមិនបោះពុម្ពការព្រមាន ឬកំហុស
នៅពេលធ្វើដូច្នេះទេ។ ការរឹតត្បិតនេះមិនអនុវត្តចំពោះវិធីសាស្រ្ត static ទេ ដែលអាចត្រូវបាន
ហៅដោយមិនគិតថាតើស្គ្រីបគោលដៅស្ថិតនៅក្នុង tool mode ឬអត់។

ការទទួលមរតកពីស្គ្រីប ``@tool`` មិនធ្វើឱ្យស្គ្រីបដែលទទួលមរតកក្លាយជា ``@tool`` ដោយស្វ័យប្រវត្តិទេ។
ការលុបចោល ``@tool`` ពីស្គ្រីបដែលទទួលមរតកនឹងបិទដំណើរការឥរិយាបថ tool
ពី super class។ ដូច្នេះ ស្គ្រីបដែលទទួលមរតកក៏គួរតែ
បញ្ជាក់ការចំណាំ ``@tool`` ផងដែរ។

ការកែប្រែនៅក្នុងកម្មវិធីកែសម្រួលគឺជាអចិន្ត្រៃយ៍ ដោយមិនអាច undo/redo បានទេ។ ឧទាហរណ៍
នៅក្នុងផ្នែកបន្ទាប់ នៅពេលយើងលុបស្គ្រីប node នឹងរក្សាការបង្វិលរបស់វា។
ត្រូវប្រុងប្រយ័ត្នដើម្បីជៀសវាងការកែប្រែដែលមិនចង់បាន។ ពិចារណារៀបចំ
:ref:`ការគ្រប់គ្រងកំណែ <doc_version_control_systems>` ដើម្បីជៀសវាងការបាត់បង់ការងារក្នុង
ករណីអ្នកមានកំហុស។

ការបំបាត់កំហុស (Debugging)
--------------------------

ខណៈពេលដែល debugger និង breakpoints មិនអាចប្រើដោយផ្ទាល់ជាមួយ tool scripts បានទេ វាអាចទៅរួច
ក្នុងការបើកដំណើរការ instance ថ្មីនៃកម្មវិធីកែសម្រួល ហើយបំបាត់កំហុសពីទីនោះ។ ដើម្បីធ្វើដូច្នេះ សូមចូលទៅកាន់
:menu:`Debug > Customize Run Instances...` ហើយបញ្ជាក់ ``--editor`` នៅក្នុង :ui:`Main Run Args`។

សូមមើល :ref:`doc_overview_of_debugging_tools` សម្រាប់ព័ត៌មានបន្ថែម។

លើសពីនេះ អ្នកអាចប្រើឃ្លា print ដើម្បីបង្ហាញមាតិកានៃអថេរជំនួសវិញ។


សាកល្បងប្រើ ``@tool``
---------------------

បន្ថែម node ``Sprite2D`` ទៅក្នុង scene របស់អ្នក ហើយកំណត់ texture ទៅជារូបតំណាង Godot។ ភ្ជាប់
និងបើកស្គ្រីបមួយ ហើយផ្លាស់ប្តូរវាទៅជា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends Sprite2D

    func _process(delta):
        rotation += PI * delta

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MySprite : Sprite2D
    {
        public override void _Process(double delta)
        {
            Rotation += Mathf.Pi * (float)delta;
        }
    }

រក្សាទុកស្គ្រីប ហើយត្រឡប់ទៅកម្មវិធីកែសម្រួលវិញ។ ឥឡូវនេះអ្នកគួរតែឃើញវត្ថុរបស់អ្នកបង្វិល។
ប្រសិនបើអ្នកដំណើរការហ្គេម វាក៏នឹងបង្វិលផងដែរ។

.. image:: img/rotating_in_editor.gif

.. note::

    ប្រសិនបើអ្នកមិនឃើញការផ្លាស់ប្តូរទេ សូមផ្ទុក scene ឡើងវិញ (បិទវា ហើយបើកវាម្តងទៀត)។

ឥឡូវនេះសូមជ្រើសរើសកូដណាដែលដំណើរការនៅពេលណា។ កែប្រែអនុគមន៍ ``_process()`` របស់អ្នកឱ្យ
មើលទៅដូចនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _process(delta):
        if Engine.is_editor_hint():
            rotation += PI * delta
        else:
            rotation -= PI * delta

 .. code-tab:: csharp

    public override void _Process(double delta)
    {
        if (Engine.IsEditorHint())
        {
            Rotation += Mathf.Pi * (float)delta;
        }
        else
        {
            Rotation -= Mathf.Pi * (float)delta;
        }
    }

រក្សាទុកស្គ្រីប។ ឥឡូវនេះវត្ថុនឹងវិលតាមទ្រនិចនាឡិកានៅក្នុងកម្មវិធីកែសម្រួល ប៉ុន្តែប្រសិនបើអ្នក
ដំណើរការហ្គេម វានឹងវិលច្រាសទ្រនិចនាឡិកា។

ការកែសម្រួលអថេរ
----------------

បន្ថែម និង export អថេរ speed ទៅក្នុងស្គ្រីប។ ដើម្បីធ្វើបច្ចុប្បន្នភាពល្បឿន និងកំណត់មុំបង្វិលឡើងវិញផងដែរ
សូមបន្ថែម setter ``set(new_speed)`` ដែលត្រូវបានប្រតិបត្តិជាមួយការបញ្ចូលពី inspector។ កែប្រែ
``_process()`` ដើម្បីរួមបញ្ចូលល្បឿនបង្វិល។

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends Sprite2D


    @export var speed = 1:
        # Update speed and reset the rotation.
        set(new_speed):
            speed = new_speed
            rotation = 0


    func _process(delta):
        rotation += PI * delta * speed

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MySprite : Sprite2D
    {
        private float _speed = 1;

        [Export]
        public float Speed
        {
            get => _speed;
            set
            {
                // Update speed and reset the rotation.
                _speed = value;
                Rotation = 0;
            }
        }

        public override void _Process(double delta)
        {
            Rotation += Mathf.Pi * (float)delta * _speed;
        }
    }

.. note::

    កូដពី nodes ផ្សេងទៀតមិនដំណើរការនៅក្នុងកម្មវិធីកែសម្រួលទេ។ ការចូលប្រើ nodes ផ្សេងទៀតរបស់អ្នក
    ត្រូវបានកំណត់។ អ្នកអាចចូលប្រើ tree និង nodes និងលក្ខណៈសម្បត្តិលំនាំដើមរបស់ពួកវា
    ប៉ុន្តែអ្នកមិនអាចចូលប្រើអថេរអ្នកប្រើប្រាស់បានទេ។ ប្រសិនបើអ្នកចង់ធ្វើដូច្នេះ nodes ផ្សេងទៀត
    ត្រូវដំណើរការនៅក្នុងកម្មវិធីកែសម្រួលផងដែរ។

ការទទួលបានការជូនដំណឹងនៅពេល arrays ឬ dictionaries ផ្លាស់ប្តូរ
----------------------------------------------------------------

អ្នកអាចប្រើ Array ឬ Dictionary ជាអថេរ ``@export``។ នៅក្នុងស្គ្រីប ``@tool``
អ្នកអាចឆ្លើយតបទៅនឹងការផ្លាស់ប្តូរណាមួយចំពោះបណ្តុំនោះដោយប្រើ setter។
ជាធម្មតា នៅពេល runtime setter បែបនេះត្រូវបានហៅតែនៅពេលអ្នកផ្តល់តម្លៃទៅឱ្យ
អថេរប៉ុណ្ណោះ ប៉ុន្តែនៅពេលអ្នកកែប្រែ Array ឬ Dictionary នៅក្នុង inspector នោះ
setter ក៏នឹងត្រូវបានហៅផងដែរ។

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    class_name MyTool
    extends Node

    @export var my_array = []:
        set(new_array):
            my_array = new_array
            print("My array just changed!")

    @export var my_dictionary = {}:
        set(new_dictionary):
            my_dictionary = new_dictionary
            print("My dictionary just changed!")

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MyTool : Node
    {
        private Array _myArray = new();
        private Dictionary _myDictionary = new();

        [Export]
        public Array MyArray
        {
            get => _myArray;
            set
            {
                _myArray = value;
                GD.Print("My array just changed!");
            }
        }

        [Export]
        public Dictionary MyDictionary
        {
            get => _myDictionary;
            set
            {
                _myDictionary = value;
                GD.Print("My dictionary just changed!");
            }
        }
    }


ការទទួលបានការជូនដំណឹងនៅពេលធនធាន (resources) ផ្លាស់ប្តូរ
---------------------------------------------------------

ពេលខ្លះអ្នកចង់ឱ្យ tool របស់អ្នកប្រើធនធាន (resource)។ ទោះជាយ៉ាងណាក៏ដោយ នៅពេលអ្នកផ្លាស់ប្តូរ
លក្ខណៈសម្បត្តិនៃធនធាននោះនៅក្នុងកម្មវិធីកែសម្រួល វិធីសាស្រ្ត ``set()`` នៃ tool របស់អ្នកនឹង
មិនត្រូវបានហៅទេ។

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    class_name MyTool
    extends Node

    @export var resource: MyResource:
        set(new_resource):
            resource = new_resource
            _on_resource_set()

    # This will only be called when you create, delete, or paste a resource.
    # You will not get an update when tweaking properties of it.
    func _on_resource_set():
        print("My resource was set!")

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MyTool : Node
    {
        private MyResource _resource;

        [Export]
        public MyResource Resource
        {
            get => _resource;
            set
            {
                _resource = value;
                OnResourceSet();
            }
        }

        // This will only be called when you create, delete, or paste a resource.
        // You will not get an update when tweaking properties of it.
        private void OnResourceSet()
        {
            GD.Print("My resource was set!");
        }
    }

ដើម្បីដោះស្រាយបញ្ហានេះ ដំបូងអ្នកត្រូវធ្វើឱ្យធនធានរបស់អ្នកក្លាយជា tool និងធ្វើឱ្យវា
បញ្ចេញ signal ``changed`` រាល់ពេលដែលលក្ខណៈសម្បត្តិមួយត្រូវបានកំណត់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Make Your Resource a tool.
    @tool
    class_name MyResource
    extends Resource

    @export var property = 1:
        set(new_setting):
            property = new_setting
            # Emit a signal when the property is changed.
            changed.emit()

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MyResource : Resource
    {
        private float _property = 1;

        [Export]
        public float Property
        {
            get => _property;
            set
            {
                _property = value;
                // Emit a signal when the property is changed.
                EmitChanged();
            }
        }
    }

បន្ទាប់មកអ្នកត្រូវភ្ជាប់ signal នៅពេលដែលធនធានថ្មីត្រូវបានកំណត់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    class_name MyTool
    extends Node

    @export var resource: MyResource:
        set(new_resource):
            resource = new_resource
            # Connect the changed signal as soon as a new resource is being added.
            if resource != null:
                resource.changed.connect(_on_resource_changed)

    func _on_resource_changed():
        print("My resource just changed!")

 .. code-tab:: csharp

    using Godot;

    [Tool]
    public partial class MyTool : Node
    {
        private MyResource _resource;

        [Export]
        public MyResource Resource
        {
            get => _resource;
            set
            {
                _resource = value;
                // Connect the changed signal as soon as a new resource is being added.
                if (_resource != null)
                {
                    _resource.Changed += OnResourceChanged;
                }
            }
        }

        private void OnResourceChanged()
        {
            GD.Print("My resource just changed!");
        }
    }

ជាចុងក្រោយ ចូរចងចាំថាត្រូវផ្តាច់ signal ព្រោះធនធានចាស់ដែលកំពុងត្រូវបានប្រើប្រាស់ និងផ្លាស់ប្តូរនៅកន្លែងផ្សេងទៀត
នឹងបណ្តាលឱ្យមានការធ្វើបច្ចុប្បន្នភាពដែលមិនចាំបាច់។

.. tabs::
 .. code-tab:: gdscript GDScript

    @export var resource: MyResource:
        set(new_resource):
            # Disconnect the signal if the previous resource was not null.
            if resource != null:
                resource.changed.disconnect(_on_resource_changed)
            resource = new_resource
            if resource != null:
                resource.changed.connect(_on_resource_changed)

 .. code-tab:: csharp

    [Export]
    public MyResource Resource
    {
        get => _resource;
        set
        {
            // Disconnect the signal if the previous resource was not null.
            if (_resource != null)
            {
                _resource.Changed -= OnResourceChanged;
            }
            _resource = value;
            if (_resource != null)
            {
                _resource.Changed += OnResourceChanged;
            }
        }
    }

ការរាយការណ៍ការព្រមានអំពីការកំណត់រចនាសម្ព័ន្ធ node
--------------------------------------------------

Godot ប្រើប្រព័ន្ធ *ការព្រមានអំពីការកំណត់រចនាសម្ព័ន្ធ node* (node configuration warning) ដើម្បីព្រមានអ្នកប្រើប្រាស់អំពី node ដែលមិនបាន
កំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវ។ នៅពេល node មិនត្រូវបានកំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវ សញ្ញាព្រមានពណ៌លឿង
នឹងបង្ហាញនៅជាប់ឈ្មោះ node នៅក្នុងផ្ទាំង Scene។ នៅពេលអ្នកដាក់ទស្សន៍ទ្រនិចលើ ឬចុចលើ
រូបតំណាងនោះ សារព្រមាននឹងលេចឡើង។ អ្នកអាចប្រើមុខងារនេះនៅក្នុងស្គ្រីបរបស់អ្នកដើម្បី
ជួយអ្នក និងក្រុមរបស់អ្នកជៀសវាងកំហុសនៅពេលរៀបចំ scenes។

នៅពេលប្រើការព្រមានអំពីការកំណត់រចនាសម្ព័ន្ធ node នៅពេលតម្លៃណាមួយដែលគួរប៉ះពាល់ ឬ
លុបការព្រមានផ្លាស់ប្តូរ អ្នកត្រូវហៅ
:ref:`update_configuration_warnings<class_Node_method_update_configuration_warnings>`។
តាមលំនាំដើម ការព្រមានធ្វើបច្ចុប្បន្នភាពតែនៅពេលបិទ និងបើក scene ឡើងវិញប៉ុណ្ណោះ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Use setters to update the configuration warning automatically.
    @export var title = "":
        set(p_title):
            if p_title != title:
                title = p_title
                update_configuration_warnings()

    @export var description = "":
        set(p_description):
            if p_description != description:
                description = p_description
                update_configuration_warnings()


    func _get_configuration_warnings():
        var warnings = []

        if title == "":
            warnings.append("Please set `title` to a non-empty value.")

        if description.length() >= 100:
            warnings.append("`description` should be less than 100 characters long.")

        # Returning an empty array means "no warning".
        return warnings

.. _doc_running_code_in_the_editor_editorscript:

ការដំណើរការស្គ្រីបម្តងដោយប្រើ EditorScript
-------------------------------------------

ពេលខ្លះ អ្នកត្រូវដំណើរការកូដតែម្តងគត់ដើម្បីធ្វើស្វ័យប្រវត្តិកម្មកិច្ចការជាក់លាក់មួយដែល
មិនមាននៅក្នុងកម្មវិធីកែសម្រួលស្រាប់។ ឧទាហរណ៍ខ្លះអាចជា៖

- ប្រើជាកន្លែងសាកល្បងសម្រាប់ការសរសេរស្គ្រីប GDScript ឬ C# ដោយមិនចាំបាច់ដំណើរការគម្រោង។
  លទ្ធផល ``print()`` ត្រូវបានបង្ហាញនៅក្នុងផ្ទាំង Output នៃកម្មវិធីកែសម្រួល។
- ធ្វើមាត្រដ្ឋាន light nodes ទាំងអស់នៅក្នុង scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្ន ព្រោះអ្នកសម្គាល់ឃើញថាកម្រិតរបស់អ្នក
  មើលទៅងងឹតពេក ឬភ្លឺពេកបន្ទាប់ពីដាក់ភ្លើងនៅកន្លែងដែលចង់បាន។
- ជំនួស nodes ដែលត្រូវបាន copy-paste ជាមួយ scene instances ដើម្បីធ្វើឱ្យពួកវាកាន់តែងាយស្រួល
  ក្នុងការកែប្រែនៅពេលក្រោយ។

នេះមាននៅក្នុង Godot ដោយការទទួលមរតកពី :ref:`class_EditorScript` នៅក្នុងស្គ្រីប។
វាផ្តល់វិធីដើម្បីដំណើរការស្គ្រីបនីមួយៗនៅក្នុងកម្មវិធីកែសម្រួលដោយមិនចាំបាច់
បង្កើតកម្មវិធីបន្ថែមសម្រាប់កម្មវិធីកែសម្រួលនោះទេ។

ដើម្បីបង្កើត EditorScript សូមចុចកណ្ដុរស្ដាំលើថត ឬកន្លែងទំនេរនៅក្នុងផ្ទាំង FileSystem
បន្ទាប់មកជ្រើសរើស **New > Script...**។ នៅក្នុងប្រអប់សន្ទនាបង្កើតស្គ្រីប សូមចុចលើ
រូបតំណាងដើមឈើដើម្បីជ្រើសរើសវត្ថុដែលត្រូវទទួលមរតក (ឬបញ្ចូល ``EditorScript`` ដោយផ្ទាល់
នៅក្នុងប្រអប់ខាងឆ្វេង ទោះបីជាត្រូវចំណាំថាវាប្រកាន់អក្សរតូចធំក៏ដោយ)៖

.. figure:: img/running_code_in_the_editor_creating_editor_script.webp
   :align: center
   :alt: ការបង្កើត editor script នៅក្នុងប្រអប់សន្ទនាបង្កើតស្គ្រីបរបស់កម្មវិធីកែសម្រួល

   ការបង្កើត editor script នៅក្នុងប្រអប់សន្ទនាបង្កើតស្គ្រីបរបស់កម្មវិធីកែសម្រួល

វានឹងជ្រើសរើសគំរូស្គ្រីបដោយស្វ័យប្រវត្តិដែលសមស្របសម្រាប់
EditorScripts ដោយមានវិធីសាស្រ្ត ``_run()`` បញ្ចូលរួចជាស្រេច៖

.. tabs::
    .. code-tab:: gdscript GDScript

        @tool
        extends EditorScript

        # Called when the script is executed (using File -> Run in Script Editor).
        func _run():
            pass

    .. code-tab:: csharp

        using Godot;

        [Tool]
        public partial class MyEditorScript : EditorScript
        {
            // Called when the script is executed (right-click on Script -> Run in FileSystem dock).
            public override void _Run()
            {
                // ...
            }
        }

វិធីសាស្រ្ត ``_run()`` នេះត្រូវបានប្រតិបត្តិនៅពេលអ្នកប្រើវិធីសាស្រ្តណាមួយក្នុងចំណោម 4 វិធីសាស្រ្តដែលអាច
ប្រើដើម្បីដំណើរការ EditorScript៖

- ប្រើ :menu:`File > Run` នៅផ្នែកខាងលើនៃ script editor ដោយ EditorScript
  ជាផ្ទាំងបច្ចុប្បន្ន។
- ចុចផ្លូវកាត់ក្តារចុច :kbd:`Ctrl + Shift + X` ខណៈពេល EditorScript គឺជា
  ផ្ទាំងបច្ចុប្បន្ន។ ផ្លូវកាត់ក្តារចុចនេះមានប្រសិទ្ធភាពតែនៅពេលផ្តោតលើ
  script editor ប៉ុណ្ណោះ។
- ចុចកណ្ដុរស្ដាំលើស្គ្រីបនៅក្នុងផ្ទាំង FileSystem ហើយជ្រើសរើស :menu:`Run`។
- បន្ថែម ``class_name <name>`` នៅផ្នែកខាងលើនៃស្គ្រីប បើក command
  palette ដោយចុច :kbd:`Ctrl + Shift + P` ហើយបញ្ចូលឈ្មោះ class ដើម្បីដំណើរការ
  វា។ ធាតុនឹងត្រូវបានដាក់ឈ្មោះតាមឈ្មោះ class ដោយមានការសរសេរអក្សរធំដោយស្វ័យប្រវត្តិ។

ស្គ្រីបដែលទទួលមរតកពី EditorScript **ត្រូវតែ** ជាស្គ្រីប ``@tool`` ដើម្បីដំណើរការ។

.. note::

    EditorScripts អាចដំណើរការបានតែពី Godot script editor ប៉ុណ្ណោះ។ ប្រសិនបើអ្នកកំពុងប្រើ
    កម្មវិធីកែសម្រួលខាងក្រៅ សូមប្រើវិធីសាស្រ្តពីរចុងក្រោយដើម្បីដំណើរការស្គ្រីប។

.. note::

    C# EditorScripts មិនអាចដំណើរការពី script editor បានទេ ព្រោះវាគាំទ្រតែ
    GDScript ប៉ុណ្ណោះ។ សូមយោងទៅវិធីសាស្រ្តជំនួសខាងលើដើម្បីដំណើរការ C#
    EditorScripts ផ្ទាល់ខ្លួន។

    សូមចងចាំថា C# tool scripts នឹងបង្ហាញនៅក្នុង command palette លុះត្រាតែ
    សម្គាល់ដោយ attribute :ref:`GlobalClass <doc_c_sharp_global_classes>`។

.. danger::

    EditorScripts មិនមានមុខងារ undo/redo ទេ ដូច្នេះ **ត្រូវប្រាកដថារក្សាទុក
    scene របស់អ្នកមុនពេលដំណើរការវា** ប្រសិនបើស្គ្រីបត្រូវបានរចនាឡើងដើម្បីកែប្រែទិន្នន័យណាមួយ។

ដើម្បីចូលប្រើ nodes នៅក្នុង scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្ន សូមប្រើវិធីសាស្រ្ត
:ref:`EditorInterface.get_edited_scene_root() <class_EditorInterface_method_get_edited_scene_root>`
ដែលត្រឡប់ root Node នៃ scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្ន។ នេះគឺជា
ឧទាហរណ៍ដែលទទួលបាន nodes ទាំងអស់នៅក្នុង scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្នដោយ recursive ហើយ
បង្កើនជួរនៃ OmniLight3D nodes ទាំងអស់ទ្វេដង៖

.. tabs::
    .. code-tab:: gdscript GDScript

        @tool
        # Thanks to the class name, we can run this script by bringing up
        # the command palette and searching "Scale Omni Lights".
        class_name ScaleOmniLights
        extends EditorScript

        func _run():
            for node in EditorInterface.get_edited_scene_root().find_children("", "OmniLight3D"):
                # Don't operate on instantiated subscene children, as changes are lost
                # when reloading the scene.
                # See the "Instantiating scenes" section below for a description of `owner`.
                var is_instantiated_subscene_child = node != get_scene() and node.owner != get_scene()
                if not is_instantiated_subscene_child:
                    node.omni_range *= 2.0
                    EditorInterface.mark_scene_as_unsaved()

    .. code-tab:: csharp

        using Godot;

        [GlobalClass, Tool]
        // Thanks to the GlobalClass attribute, we can run this script by bringing up
        // the command palette and searching "Scale Omni Lights".
        public partial class ScaleOmniLights : EditorScript
        {
            public override void _Run()
            {
                var sceneNode = EditorInterface.Singleton.GetEditedSceneRoot();

                foreach (OmniLight3D node in sceneNode.FindChildren("", "OmniLight3D"))
                {
                    // Don't operate on instantiated subscene children, as changes are lost
                    // when reloading the scene.
                    // See the "Instantiating scenes" section below for a description of `owner`.
                    var isInstantiatedSubsceneChild = node != sceneNode && node.Owner != sceneNode;
                    if (!isInstantiatedSubsceneChild)
                    {
                        node.OmniRange *= 2.0f;
                        EditorInterface.Singleton.MarkSceneAsUnsaved();
                    }
                }
            }
        }

នៅក្នុងឧទាហរណ៍ខាងលើ យើងក៏ហៅ
:ref:`EditorInterface.mark_scene_as_unsaved() <class_EditorInterface_method_mark_scene_as_unsaved>`
បន្ទាប់ពីការកែប្រែណាមួយដែលប៉ះពាល់ដល់ស្ថានភាពរបស់ scene។ នេះអនុញ្ញាតឱ្យកម្មវិធីកែសម្រួល
បង្ហាញ scene ជា "មិនទាន់រក្សាទុក (unsaved)" (ឧ. មានសញ្ញាផ្កាយនៅជាប់ឈ្មោះ)។ តាមវិធីនេះ
អ្នកក៏ទទួលបានការបញ្ជាក់នៅពេលព្យាយាមបិទ scene ដែលមានការផ្លាស់ប្តូរមិនទាន់រក្សាទុកផងដែរ។

.. tip::

    អ្នកអាចផ្លាស់ប្តូរ scene ដែលកំពុងកែសម្រួលបច្ចុប្បន្ននៅផ្នែកខាងលើនៃកម្មវិធីកែសម្រួល សូម្បីតែ
    ខណៈពេលដែលទិដ្ឋភាព Script កំពុងបើកក៏ដោយ។ វានឹងប៉ះពាល់ដល់តម្លៃត្រឡប់នៃ
    :ref:`EditorInterface.get_edited_scene_root <class_EditorInterface_method_get_edited_scene_root>`
    ដូច្នេះត្រូវប្រាកដថាអ្នកបានជ្រើសរើស scene ដែលអ្នកមានបំណងធ្វើការលើមុនពេល
    ដំណើរការស្គ្រីប។

ការបង្កើត instance នៃ scenes
----------------------------

អ្នកអាចបង្កើត instance នៃ packed scenes ជាធម្មតា ហើយបន្ថែមពួកវាទៅក្នុង scene ដែលកំពុង
បើកនៅក្នុងកម្មវិធីកែសម្រួល។ តាមលំនាំដើម nodes ឬ scenes ដែលបានបន្ថែមជាមួយ
:ref:`Node.add_child(node) <class_Node_method_add_child>` គឺ **មិន** អាចមើលឃើញ
នៅក្នុងផ្ទាំង Scene tree ទេ ហើយ **មិន** ត្រូវបានរក្សាទុកទៅក្នុងថាសឡើយ។ ប្រសិនបើអ្នកចង់ឱ្យ node
ឬ scene អាចមើលឃើញនៅក្នុងផ្ទាំង scene tree និងត្រូវបានរក្សាទុកទៅក្នុងថាសនៅពេលរក្សាទុក
scene អ្នកត្រូវកំណត់លក្ខណៈសម្បត្តិ :ref:`owner <class_Node_property_owner>` របស់ child node
ទៅជា scene root ដែលកំពុងកែសម្រួលបច្ចុប្បន្ន។

ប្រសិនបើអ្នកកំពុងប្រើ ``@tool``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _ready():
        var node = Node3D.new()
        add_child(node) # Parent could be any node in the scene

        # The line below is required to make the node visible in the Scene tree dock
        # and persist changes made by the tool script to the saved scene file.
        node.owner = get_tree().edited_scene_root

 .. code-tab:: csharp

    public override void _Ready()
    {
        var node = new Node3D();
        AddChild(node); // Parent could be any node in the scene

        // The line below is required to make the node visible in the Scene tree dock
        // and persist changes made by the tool script to the saved scene file.
        node.Owner = GetTree().EditedSceneRoot;
    }

ប្រសិនបើអ្នកកំពុងប្រើ :ref:`EditorScript <class_EditorScript>`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    func _run():
        # `parent` could be any node in the scene.
        var parent = get_scene().get_node("Parent")
        var node = Node3D.new()
        parent.add_child(node)

        # The line below is required to make the node visible in the Scene tree dock
        # and persist changes made by the tool script to the saved scene file.
        node.owner = get_scene()

 .. code-tab:: csharp

    public override void _Run()
    {
        // `parent` could be any node in the scene.
        var parent = GetScene().GetNode("Parent");
        var node = new Node3D();
        parent.AddChild(node);

        // The line below is required to make the node visible in the Scene tree dock
        // and persist changes made by the tool script to the saved scene file.
        node.Owner = GetScene();
    }

.. note::

    ការផ្លាស់ប្តូរដែលធ្វើឡើងដោយ tool scripts និង EditorScript (ដូចជាការបន្ថែម nodes ឬការកែប្រែលក្ខណៈសម្បត្តិ)
    **មិន** សម្គាល់ scene ថាជាមិនទាន់រក្សាទុកដោយស្វ័យប្រវត្តិទេ។ ដើម្បីបង្ហាញសញ្ញាផ្កាយ ``(*)``
    និងការពារការបាត់បង់ទិន្នន័យដោយអចេតនា សូមហៅ
    :ref:`EditorInterface.mark_scene_as_unsaved() <class_EditorInterface_method_mark_scene_as_unsaved>`
    បន្ទាប់ពីការកែប្រែ ឬប្រើ :ref:`EditorUndoRedoManager <class_EditorUndoRedoManager>` សម្រាប់ការគាំទ្រ undo។

.. warning::

    ការប្រើប្រាស់ ``@tool`` មិនត្រឹមត្រូវអាចបង្កឱ្យមានកំហុសជាច្រើន។ វាត្រូវបានណែនាំឱ្យ
    សរសេរកូដតាមរបៀបដែលអ្នកចង់បានជាមុនសិន ហើយបន្ទាប់មកទើបបន្ថែមការចំណាំ ``@tool`` ទៅ
    ផ្នែកខាងលើ។ ម្យ៉ាងទៀត ត្រូវប្រាកដថាបំបែកកូដដែលដំណើរការនៅក្នុងកម្មវិធីកែសម្រួលចេញពីកូដដែល
    ដំណើរការនៅក្នុងហ្គេម។ តាមវិធីនេះ អ្នកអាចរកឃើញកំហុសបានកាន់តែងាយស្រួល។
