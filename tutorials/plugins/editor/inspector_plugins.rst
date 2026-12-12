.. _doc_inspector_plugins:

កម្មវិធីបន្ថែម Inspector (Inspector plugins)
============================================

ផ្ទាំង Inspector អនុញ្ញាតឱ្យអ្នកបង្កើត widget ផ្ទាល់ខ្លួនដើម្បីកែសម្រួលលក្ខណៈសម្បត្តិ (properties)
តាមរយៈកម្មវិធីបន្ថែម។ នេះអាចមានប្រយោជន៍នៅពេលធ្វើការជាមួយប្រភេទទិន្នន័យ (datatypes) និងធនធាន (resources) ផ្ទាល់ខ្លួន
ទោះបីជាអ្នកអាចប្រើមុខងារនេះដើម្បីផ្លាស់ប្តូរ widget របស់ inspector សម្រាប់ប្រភេទដែលមានស្រាប់ក៏ដោយ។
អ្នកអាចរចនា control ផ្ទាល់ខ្លួនសម្រាប់លក្ខណៈសម្បត្តិជាក់លាក់ វត្ថុទាំងមូល
និងសូម្បីតែ control ដាច់ដោយឡែកដែលភ្ជាប់ជាមួយប្រភេទទិន្នន័យជាក់លាក់។

មគ្គុទ្ទេសក៍នេះពន្យល់ពីរបៀបប្រើប្រាស់ class :ref:`class_EditorInspectorPlugin` និង
:ref:`class_EditorProperty` ដើម្បីបង្កើតចំណុចប្រទាក់ផ្ទាល់ខ្លួនសម្រាប់ចំនួនគត់ (integers)
ដោយជំនួសឥរិយាបថលំនាំដើមជាមួយនឹងប៊ូតុងដែលបង្កើតតម្លៃចៃដន្យ
ចន្លោះពី 0 ដល់ 99។

.. figure:: img/inspector_plugin_example.png
   :align: center

   ឥរិយាបថលំនាំដើមនៅខាងឆ្វេង និងលទ្ធផលចុងក្រោយនៅខាងស្តាំ។


ការរៀបចំកម្មវិធីបន្ថែមរបស់អ្នក
------------------------------

បង្កើតកម្មវិធីបន្ថែមទទេថ្មីមួយដើម្បីចាប់ផ្តើម។

.. seealso:: សូមមើលមគ្គុទ្ទេសក៍ :ref:`doc_making_plugins` ដើម្បីរៀបចំកម្មវិធីបន្ថែមថ្មីរបស់អ្នក។

ឧបមាថាអ្នកបានដាក់ឈ្មោះថតកម្មវិធីបន្ថែមរបស់អ្នកថា ``my_inspector_plugin``។ ប្រសិនបើដូច្នោះ
អ្នកគួរតែទទួលបានថតថ្មី ``addons/my_inspector_plugin`` ដែលមាន
ឯកសារពីរ៖ ``plugin.cfg`` និង ``plugin.gd``។

ដូចមុនដែរ ``plugin.gd`` គឺជាស្គ្រីបដែលទទួលមរតកពី :ref:`class_EditorPlugin` ហើយអ្នក
ត្រូវបញ្ចូលកូដថ្មីសម្រាប់វិធីសាស្រ្ត ``_enter_tree`` និង ``_exit_tree`` របស់វា។
ដើម្បីរៀបចំកម្មវិធីបន្ថែម inspector របស់អ្នក អ្នកត្រូវផ្ទុកស្គ្រីបរបស់វា បន្ទាប់មកបង្កើត និងបន្ថែម
instance ដោយហៅ ``add_inspector_plugin()``។ ប្រសិនបើកម្មវិធីបន្ថែមត្រូវបានបិទ
អ្នកគួរតែលុប instance ដែលអ្នកបានបន្ថែមចេញដោយហៅ
``remove_inspector_plugin()``។

.. note:: នៅទីនេះ អ្នកកំពុងផ្ទុកស្គ្រីប មិនមែន packed scene ទេ។ ដូច្នេះអ្នក
          គួរតែប្រើ ``new()`` ជំនួសឱ្យ ``instantiate()``។

.. tabs::
  .. code-tab:: gdscript GDScript

    # plugin.gd
    @tool
    extends EditorPlugin

    var plugin


    func _enter_tree():
        plugin = preload("res://addons/my_inspector_plugin/my_inspector_plugin.gd").new()
        add_inspector_plugin(plugin)


    func _exit_tree():
        remove_inspector_plugin(plugin)

  .. code-tab:: csharp

    // Plugin.cs
    #if TOOLS
    using Godot;

    [Tool]
    public partial class Plugin : EditorPlugin
    {
        private MyInspectorPlugin _plugin;

        public override void _EnterTree()
        {
            _plugin = new MyInspectorPlugin();
            AddInspectorPlugin(_plugin);
        }

        public override void _ExitTree()
        {
            RemoveInspectorPlugin(_plugin);
        }
    }
    #endif


ការធ្វើអន្តរកម្មជាមួយ Inspector
-------------------------------

ដើម្បីធ្វើអន្តរកម្មជាមួយផ្ទាំង inspector ស្គ្រីប ``my_inspector_plugin.gd`` របស់អ្នកត្រូវតែ
ទទួលមរតកពី class :ref:`class_EditorInspectorPlugin`។ class នេះផ្តល់នូវ
វិធីសាស្រ្តនិម្មិត (virtual methods) ជាច្រើនដែលប៉ះពាល់ដល់របៀបដែល inspector គ្រប់គ្រងលក្ខណៈសម្បត្តិ។

ដើម្បីឱ្យមានប្រសិទ្ធភាពទាល់តែសោះ ស្គ្រីបត្រូវតែអនុវត្តវិធីសាស្រ្ត ``_can_handle()``។
អនុគមន៍នេះត្រូវបានហៅសម្រាប់ :ref:`class_Object` នីមួយៗដែលត្រូវបានកែសម្រួល ហើយត្រូវតែ
ត្រឡប់ ``true`` ប្រសិនបើកម្មវិធីបន្ថែមនេះគួរតែគ្រប់គ្រងវត្ថុ ឬលក្ខណៈសម្បត្តិរបស់វា។

.. note:: នេះរួមបញ្ចូលទាំង :ref:`class_Resource` ណាមួយដែលភ្ជាប់ទៅនឹងវត្ថុផងដែរ។

អ្នកអាចអនុវត្តវិធីសាស្រ្តបួនផ្សេងទៀតដើម្បីបន្ថែម control ទៅក្នុង inspector នៅ
ទីតាំងជាក់លាក់។ វិធីសាស្រ្ត ``_parse_begin()`` និង ``_parse_end()`` ត្រូវបានហៅ
តែម្តងគត់នៅដើម និងចុងបញ្ចប់នៃការវិភាគ (parsing) សម្រាប់វត្ថុនីមួយៗរៀងគ្នា។
ពួកវាអាចបន្ថែម control នៅផ្នែកខាងលើ ឬខាងក្រោមនៃប្លង់ inspector ដោយហៅ
``add_custom_control()``។

នៅពេលកម្មវិធីកែសម្រួលវិភាគវត្ថុ វានឹងហៅវិធីសាស្រ្ត ``_parse_category()`` និង
``_parse_property()``។ នៅទីនោះ បន្ថែមពីលើ ``add_custom_control()``
អ្នកអាចហៅទាំង ``add_property_editor()`` និង
``add_property_editor_for_multiple_properties()``។ ប្រើវិធីសាស្រ្តពីរចុងក្រោយនេះដើម្បី
បន្ថែម control ដែលផ្អែកលើ :ref:`class_EditorProperty` ជាពិសេស។

.. tabs::
 .. code-tab:: gdscript GDScript

    # my_inspector_plugin.gd
    @tool
    extends EditorInspectorPlugin

    var RandomIntEditor = preload("res://addons/my_inspector_plugin/random_int_editor.gd")


    func _can_handle(object):
        # We support all objects in this example.
        return true


    func _parse_property(object, type, name, hint_type, hint_string, usage_flags, wide):
        # We handle properties of type integer.
        if type == TYPE_INT:
            # Create an instance of the custom property editor and register
            # it to a specific property path.
            add_property_editor(name, RandomIntEditor.new())
            # Inform the editor to remove the default property editor for
            # this property type.
            return true
        else:
            return false

 .. code-tab:: csharp

    // MyInspectorPlugin.cs
    #if TOOLS
    using Godot;

    [Tool]
    public partial class MyInspectorPlugin : EditorInspectorPlugin
    {
        public override bool _CanHandle(GodotObject @object)
        {
            // We support all objects in this example.
            return true;
        }

        public override bool _ParseProperty(GodotObject @object, Variant.Type type,
            string name, PropertyHint hintType, string hintString,
            PropertyUsageFlags usageFlags, bool wide)
        {
            // We handle properties of type integer.
            if (type == Variant.Type.Int)
            {
                // Create an instance of the custom property editor and register
                // it to a specific property path.
                AddPropertyEditor(name, new RandomIntEditor());
                // Inform the editor to remove the default property editor for
                // this property type.
                return true;
            }

            return false;
        }
    }
    #endif

ការបន្ថែមចំណុចប្រទាក់ដើម្បីកែសម្រួលលក្ខណៈសម្បត្តិ
--------------------------------------------------

class :ref:`class_EditorProperty` គឺជាប្រភេទពិសេសនៃ :ref:`class_Control`
ដែលអាចធ្វើអន្តរកម្មជាមួយវត្ថុដែលបានកែសម្រួលរបស់ផ្ទាំង inspector។ វាមិនបង្ហាញ
អ្វីទាំងអស់ ប៉ុន្តែអាចផ្ទុក node control ផ្សេងទៀតណាមួយ រួមទាំង scene ស្មុគស្មាញផងដែរ។

មានផ្នែកសំខាន់ចំនួនបីនៅក្នុងស្គ្រីបដែលទទួលមរតកពី
:ref:`class_EditorProperty`៖

1. អ្នកត្រូវតែកំណត់វិធីសាស្រ្ត ``_init()`` ដើម្បីរៀបចំរចនាសម្ព័ន្ធរបស់ node control។

2. អ្នកគួរតែអនុវត្ត ``_update_property()`` ដើម្បីគ្រប់គ្រងការផ្លាស់ប្តូរទិន្នន័យ
   ពីខាងក្រៅ។

3. Signal ត្រូវតែត្រូវបានបញ្ចេញ (emit) នៅចំណុចណាមួយ ដើម្បីជូនដំណឹងដល់ inspector ថា
   control បានផ្លាស់ប្តូរលក្ខណៈសម្បត្តិដោយប្រើ ``emit_changed``។

អ្នកអាចបង្ហាញ widget ផ្ទាល់ខ្លួនរបស់អ្នកតាមពីរវិធី។ ប្រើវិធីសាស្រ្ត ``add_child()`` លំនាំដើម
ដើម្បីបង្ហាញវានៅខាងស្តាំឈ្មោះលក្ខណៈសម្បត្តិ និងប្រើ ``add_child()``
តាមពីក្រោយដោយ ``set_bottom_editor()`` ដើម្បីដាក់ទីតាំងវានៅខាងក្រោមឈ្មោះ។

.. FIXME: The second tab has the C# lexer for highlighting disabled for now, as the provided code causes errors.

.. tabs::
 .. code-tab:: gdscript GDScript

    # random_int_editor.gd
    @tool
    extends EditorProperty


    # The main control for editing the property.
    var property_control = Button.new()
    # An internal value of the property.
    var current_value = 0
    # A guard against internal changes when the property is updated.
    var updating = false


    func _init():
        # Add the control as a direct child of EditorProperty node.
        add_child(property_control)
        # Make sure the control is able to retain the focus.
        add_focusable(property_control)
        # Setup the initial state and connect to the signal to track changes.
        refresh_control_text()
        property_control.pressed.connect(_on_button_pressed)


    func _on_button_pressed():
        # Ignore the signal if the property is currently being updated.
        if (updating):
            return

        # Generate a new random integer between 0 and 99.
        current_value = randi() % 100
        refresh_control_text()
        emit_changed(get_edited_property(), current_value)


    func _update_property():
        # Read the current value from the property.
        var new_value = get_edited_object()[get_edited_property()]
        if (new_value == current_value):
            return

        # Update the control with the new value.
        updating = true
        current_value = new_value
        refresh_control_text()
        updating = false

    func refresh_control_text():
        property_control.text = "Value: " + str(current_value)

 .. code-tab:: csharp

    // RandomIntEditor.cs
    #if TOOLS
    using Godot;

    [Tool]
    public partial class RandomIntEditor : EditorProperty
    {
        // The main control for editing the property.
        private Button _propertyControl = new Button();
        // An internal value of the property.
        private int _currentValue = 0;
        // A guard against internal changes when the property is updated.
        private bool _updating = false;

        public RandomIntEditor()
        {
            // Add the control as a direct child of EditorProperty node.
            AddChild(_propertyControl);
            // Make sure the control is able to retain the focus.
            AddFocusable(_propertyControl);
            // Setup the initial state and connect to the signal to track changes.
            RefreshControlText();
            _propertyControl.Pressed += OnButtonPressed;
        }

        private void OnButtonPressed()
        {
            // Ignore the signal if the property is currently being updated.
            if (_updating)
            {
                return;
            }

            // Generate a new random integer between 0 and 99.
            _currentValue = (int)GD.Randi() % 100;
            RefreshControlText();
            EmitChanged(GetEditedProperty(), _currentValue);
        }

        public override void _UpdateProperty()
        {
            // Read the current value from the property.
            var newValue = (int)GetEditedObject().Get(GetEditedProperty());
            if (newValue == _currentValue)
            {
                return;
            }

            // Update the control with the new value.
            _updating = true;
            _currentValue = newValue;
            RefreshControlText();
            _updating = false;
        }

        private void RefreshControlText()
        {
            _propertyControl.Text = $"Value: {_currentValue}";
        }
    }
    #endif

ដោយប្រើកូដឧទាហរណ៍ខាងលើ អ្នកគួរតែអាចបង្កើត widget ផ្ទាល់ខ្លួនដែល
ជំនួស control :ref:`class_SpinBox` លំនាំដើមសម្រាប់ចំនួនគត់ជាមួយនឹង
:ref:`class_Button` ដែលបង្កើតតម្លៃចៃដន្យ។
