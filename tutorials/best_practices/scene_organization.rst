.. _doc_scene_organization:

ការរៀបចំ Scene
===============

អត្ថបទនេះគ្របដណ្តប់លើប្រធានបទដែលទាក់ទងនឹងការរៀបចំមាតិកា scene ឱ្យមានប្រសិទ្ធភាព។ តើអ្នកគួរប្រើ node មួយណា? តើអ្នកគួរដាក់ពួកវានៅទីណា? តើពួកវាគួរធ្វើអន្តរកម្មគ្នាដោយរបៀបណា?

របៀបបង្កើតទំនាក់ទំនងឱ្យមានប្រសិទ្ធភាព
--------------------------------------

នៅពេលអ្នកប្រើប្រាស់ Godot ចាប់ផ្តើមបង្កើត scene ផ្ទាល់ខ្លួន ពួកគេតែងតែជួបប្រទះបញ្ហាដូចខាងក្រោម៖

ពួកគេបង្កើត scene ដំបូងរបស់ពួកគេ ហើយបំពេញវាដោយមាតិកា រហូតដល់ទីបំផុតត្រូវរក្សាទុកផ្នែក (branches) នៃ scene របស់ពួកគេទៅជា scene ដាច់ដោយឡែកពីគ្នា នៅពេលដែលអារម្មណ៍ថាគួរតែបំបែកអ្វីៗចេញពីគ្នាចាប់ផ្តើមកើនឡើង។ ទោះជាយ៉ាងណាក៏ដោយ បន្ទាប់មកពួកគេកត់សម្គាល់ឃើញថា hard references ដែលពួកគេអាចពឹងផ្អែកពីមុន លែងអាចប្រើបានទៀតហើយ។ ការប្រើប្រាស់ scene ឡើងវិញនៅកន្លែងជាច្រើនបង្កើតឱ្យមានបញ្ហា ពីព្រោះ node paths រកមិនឃើញគោលដៅរបស់វា ហើយការតភ្ជាប់ signal ដែលបានបង្កើតនៅក្នុង editor ក៏ដាច់។

ដើម្បីដោះស្រាយបញ្ហាទាំងនេះ អ្នកត្រូវតែ instantiate sub-scenes ដោយមិនចាំបាច់ឱ្យពួកវាទាមទារព័ត៌មានលម្អិតអំពីបរិយាកាសរបស់វាឡើយ។ អ្នកត្រូវតែអាចទុកចិត្តបានថា sub-scene នឹងបង្កើតខ្លួនវាដោយមិនរើសអើងអំពីរបៀបដែលវាត្រូវបានប្រើប្រាស់នោះទេ។

រឿងដ៏ធំបំផុតមួយដែលត្រូវពិចារណានៅក្នុង `Object-Oriented Programming (OOP) <https://en.wikipedia.org/wiki/Object-oriented_programming>`_ គឺការរក្សា classes ដែលមានគោលបំណងតែមួយ និងផ្តោតអារម្មណ៍ច្បាស់លាស់ ជាមួយនឹង `loose coupling <https://en.wikipedia.org/wiki/Loose_coupling>`_ ទៅនឹងផ្នែកផ្សេងទៀតនៃ codebase។ វិធីនេះរក្សាទំហំរបស់ objects ឱ្យតូច (ដើម្បីងាយស្រួលថែទាំ) និងបង្កើនលទ្ធភាពប្រើប្រាស់ឡើងវិញរបស់ពួកវា។

ការអនុវត្តល្អបំផុតរបស់ OOP ទាំងនេះមានផលប៉ះពាល់ *ជាច្រើន* ចំពោះការអនុវត្តល្អបំផុតក្នុងរចនាសម្ព័ន្ធ scene និងការប្រើប្រាស់ script។

**ប្រសិនបើអាចធ្វើទៅបាន អ្នកគួរតែរចនា scenes កុំឱ្យមាន dependencies។** នោះគឺ អ្នកគួរតែបង្កើត scenes ដែលរក្សាទុកអ្វីៗគ្រប់យ៉ាងដែលពួកវាត្រូវការនៅខាងក្នុងខ្លួនឯង។

ប្រសិនបើ scene មួយត្រូវតែធ្វើអន្តរកម្មជាមួយបរិបទខាងក្រៅ អ្នកអភិវឌ្ឍន៍ដែលមានបទពិសោធន៍ណែនាំឱ្យប្រើ `Dependency Injection <https://en.wikipedia.org/wiki/Dependency_injection>`_។ បច្ចេកទេសនេះពាក់ព័ន្ធនឹងការឱ្យ high-level API ផ្តល់នូវ dependencies របស់ low-level API។ ហេតុអ្វីត្រូវធ្វើបែបនេះ? ពីព្រោះ classes ដែលពឹងផ្អែកលើបរិយាកាសខាងក្រៅរបស់ពួកវា អាចបង្កឱ្យមាន bugs និងឥរិយាបថដែលមិនរំពឹងទុកដោយអចេតនា។

ដើម្បីធ្វើបែបនេះ អ្នកត្រូវតែបង្ហាញទិន្នន័យ (expose data) ហើយបន្ទាប់មកពឹងផ្អែកលើ parent context ដើម្បីចាប់ផ្តើមវា៖

1. ភ្ជាប់ទៅនឹង signal មួយ។ មានសុវត្ថិភាពបំផុត ប៉ុន្តែគួរប្រើសម្រាប់តែ "ឆ្លើយតប" ទៅនឹងឥរិយាបថប៉ុណ្ណោះ មិនមែនចាប់ផ្តើមវាទេ។ តាមទម្លាប់ ឈ្មោះ signal ជាធម្មតាជាកិរិយាសព្ទអតីតកាលដូចជា "entered", "skill_activated" ឬ "item_collected"។

   .. tabs::
     .. code-tab:: gdscript GDScript

       # Parent
       $Child.signal_name.connect(method_on_the_object)

       # Child
       signal_name.emit() # Triggers parent-specified behavior.

     .. code-tab:: csharp

       // Parent
       GetNode("Child").Connect("SignalName", Callable.From(ObjectWithMethod.MethodOnTheObject));

       // Child
       EmitSignal("SignalName"); // Triggers parent-specified behavior.

     .. code-tab:: cpp C++

       // Parent
       Node *node = get_node<Node>("Child");
       if (node != nullptr) {
           // Note that get_node may return a nullptr, which would make calling the connect method crash the engine if "Child" does not exist!
           // So unless you are 1000% sure get_node will never return a nullptr, it's a good idea to always do a nullptr check.
           node->connect("signal_name", callable_mp(this, &ObjectWithMethod::method_on_the_object));
       }

       // Child
       emit_signal("signal_name"); // Triggers parent-specified behavior.

2. ហៅ method មួយ។ ប្រើដើម្បីចាប់ផ្តើមឥរិយាបថ។

   .. tabs::
     .. code-tab:: gdscript GDScript

       # Parent
       $Child.method_name = "do"

       # Child, assuming it has String property 'method_name' and method 'do'.
       call(method_name) # Call parent-specified method (which child must own).

     .. code-tab:: csharp

       // Parent
       GetNode("Child").Set("MethodName", "Do");

       // Child
       Call(MethodName); // Call parent-specified method (which child must own).

     .. code-tab:: cpp C++

       // Parent
       Node *node = get_node<Node>("Child");
       if (node != nullptr) {
           node->set("method_name", "do");
       }

       // Child
       call(method_name); // Call parent-specified method (which child must own).

3. ចាប់ផ្តើម :ref:`Callable <class_Callable>` property មួយ។ មានសុវត្ថិភាពជាង method ព្រោះកម្មសិទ្ធិលើ method មិនចាំបាច់ទេ។ ប្រើដើម្បីចាប់ផ្តើមឥរិយាបថ។

   .. tabs::
     .. code-tab:: gdscript GDScript

       # Parent
       $Child.func_property = object_with_method.method_on_the_object

       # Child
       func_property.call() # Call parent-specified method (can come from anywhere).

     .. code-tab:: csharp

       // Parent
       GetNode("Child").Set("FuncProperty", Callable.From(ObjectWithMethod.MethodOnTheObject));

       // Child
       FuncProperty.Call(); // Call parent-specified method (can come from anywhere).

     .. code-tab:: cpp C++

       // Parent
       Node *node = get_node<Node>("Child");
       if (node != nullptr) {
           node->set("func_property", Callable(&ObjectWithMethod::method_on_the_object));
       }

       // Child
       func_property.call(); // Call parent-specified method (can come from anywhere).

4. ចាប់ផ្តើម Node ឬ Object reference ផ្សេងទៀត។

   .. tabs::
     .. code-tab:: gdscript GDScript

       # Parent
       $Child.target = self

       # Child
       print(target) # Use parent-specified node.

     .. code-tab:: csharp

       // Parent
       GetNode("Child").Set("Target", this);

       // Child
       GD.Print(Target); // Use parent-specified node.

     .. code-tab:: cpp C++

       // Parent
       Node *node = get_node<Node>("Child");
       if (node != nullptr) {
           node->set("target", this);
       }

       // Child
       UtilityFunctions::print(target);

5. ចាប់ផ្តើម NodePath មួយ។

   .. tabs::
     .. code-tab:: gdscript GDScript

       # Parent
       $Child.target_path = ".."

       # Child
       get_node(target_path) # Use parent-specified NodePath.

     .. code-tab:: csharp

       // Parent
       GetNode("Child").Set("TargetPath", NodePath(".."));

       // Child
       GetNode(TargetPath); // Use parent-specified NodePath.

     .. code-tab:: cpp C++

       // Parent
       Node *node = get_node<Node>("Child");
       if (node != nullptr) {
           node->set("target_path", NodePath(".."));
       }

       // Child
       get_node<Node>(target_path); // Use parent-specified NodePath.

ជម្រើសទាំងនេះលាក់ចំណុចចូលប្រើពី child node។ ជាលទ្ធផល វារក្សា child ឱ្យ **loosely coupled** ទៅនឹងបរិយាកាសរបស់វា។ អ្នកអាចប្រើវាឡើងវិញនៅក្នុងបរិបទផ្សេងទៀតដោយមិនចាំបាច់មានការផ្លាស់ប្តូរបន្ថែមចំពោះ API របស់វាឡើយ។

.. note::

  ទោះបីជាឧទាហរណ៍ខាងលើបង្ហាញពីទំនាក់ទំនង parent-child ក៏ដោយ គោលការណ៍ដូចគ្នានេះអនុវត្តចំពោះទំនាក់ទំនង object ទាំងអស់។ Nodes ដែលជាបងប្អូន (siblings) គួរតែដឹងតែអំពីឋានានុក្រមផ្ទាល់ខ្លួនរបស់ពួកវាប៉ុណ្ណោះ ខណៈដែល ancestor ជាអ្នកសម្របសម្រួលការទំនាក់ទំនង និង references របស់ពួកវា។

  .. tabs::
    .. code-tab:: gdscript GDScript

      # Parent
      $Left.target = $Right.get_node("Receiver")

      # Left
      var target: Node
      func execute():
          # Do something with 'target'.

      # Right
      func _init():
          var receiver = Receiver.new()
          add_child(receiver)

    .. code-tab:: csharp

      // Parent
      GetNode<Left>("Left").Target = GetNode("Right/Receiver");

      public partial class Left : Node
      {
          public Node Target = null;

          public void Execute()
          {
              // Do something with 'Target'.
          }
      }

      public partial class Right : Node
      {
          public Node Receiver = null;

          public Right()
          {
              Receiver = ResourceLoader.Load<Script>("Receiver.cs").New();
              AddChild(Receiver);
          }
      }

    .. code-tab:: cpp C++

      // Parent
      get_node<Left>("Left")->target = get_node<Node>("Right/Receiver");

      class Left : public Node {
          GDCLASS(Left, Node)

          protected:
              static void _bind_methods() {}

          public:
              Node *target = nullptr;

              Left() {}

              void execute() {
                  // Do something with 'target'.
              }
      };

      class Right : public Node {
          GDCLASS(Right, Node)

          protected:
              static void _bind_methods() {}

          public:
              Node *receiver = nullptr;

              Right() {
                  receiver = memnew(Node);
                  add_child(receiver);
              }
      };

  គោលការណ៍ដូចគ្នានេះក៏អនុវត្តចំពោះ non-Node objects ដែលរក្សា dependencies លើ objects ផ្សេងទៀតផងដែរ។ Object ណាដែលជាម្ចាស់នៃ objects ផ្សេងទៀត គួរតែគ្រប់គ្រងទំនាក់ទំនងរវាងពួកវា។

.. warning::

  ទោះជាយ៉ាងណាក៏ដោយ អ្នកគួរតែផ្តល់អាទិភាពដល់ការរក្សាទុកទិន្នន័យនៅខាងក្នុង (នៅក្នុង scene) ព្រោះការដាក់ dependency លើបរិបទខាងក្រៅ ទោះបីជា loosely coupled ក៏ដោយ នៅតែមានន័យថា node នឹងរំពឹងថាមានអ្វីមួយនៅក្នុងបរិយាកាសរបស់វាជាការពិត។ ទស្សនវិជ្ជារចនារបស់គម្រោងគួរតែការពារកុំឱ្យរឿងនេះកើតឡើង។ ប្រសិនបើមិនដូច្នោះទេ ចំណុចខ្សោយដែលមាននៅក្នុងកូដនឹងបង្ខំឱ្យអ្នកអភិវឌ្ឍន៍ប្រើប្រាស់ឯកសារដើម្បីតាមដានទំនាក់ទំនង object ក្នុងកម្រិតលម្អិតតូចតាច ដែលត្រូវបានគេស្គាល់ថាជា development hell។ ការសរសេរកូដដែលពឹងផ្អែកលើឯកសារខាងក្រៅដើម្បីប្រើប្រាស់វាដោយសុវត្ថិភាព គឺងាយនឹងមានកំហុសតាមលំនាំដើម។

  ដើម្បីជៀសវាងការបង្កើត និងថែទាំឯកសារបែបនេះ អ្នកបំប្លែង dependent node ("child" ខាងលើ) ទៅជា tool script ដែលអនុវត្ត ``_get_configuration_warnings()``។ ការបញ្ជូនត្រឡប់ PackedStringArray ដែលមិនទទេពីវា នឹងធ្វើឱ្យ Scene dock បង្កើតរូបតំណាងព្រមានជាមួយនឹងខ្សែអក្សរជា tooltip នៅក្បែរ node។ នេះគឺជារូបតំណាងដូចគ្នាដែលបង្ហាញសម្រាប់ nodes ដូចជា :ref:`Area2D <class_Area2D>` node នៅពេលដែលវាមិនមាន child :ref:`CollisionShape2D <class_CollisionShape2D>` nodes ត្រូវបានកំណត់។ បន្ទាប់មក Editor នឹងចងក្រងឯកសារ scene ដោយខ្លួនឯងតាមរយៈកូដ script។ មិនចាំបាច់មានការចម្លងមាតិកាតាមរយៈឯកសារឡើយ។

  `Graphical User Interface (GUI) <https://en.wikipedia.org/wiki/Graphical_user_interface>`_ បែបនេះអាចជូនដំណឹងដល់អ្នកប្រើប្រាស់គម្រោងកាន់តែប្រសើរអំពីព័ត៌មានសំខាន់ៗអំពី Node មួយ។ តើវាមាន external dependencies ទេ? តើ dependencies ទាំងនោះត្រូវបានបំពេញហើយឬនៅ? អ្នកសរសេរកម្មវិធីផ្សេងទៀត និងជាពិសេសអ្នករចនា និងអ្នកនិពន្ធ នឹងត្រូវការការណែនាំច្បាស់លាស់នៅក្នុងសារដែលប្រាប់ពួកគេពីអ្វីដែលត្រូវធ្វើដើម្បីកំណត់រចនាសម្ព័ន្ធវា។

ដូច្នេះ ហេតុអ្វីបានជាការផ្លាស់ប្តូរដ៏ស្មុគស្មាញទាំងអស់នេះដំណើរការ? ពីព្រោះ scenes ដំណើរការល្អបំផុតនៅពេលពួកវាដំណើរការតែម្នាក់ឯង។ ប្រសិនបើមិនអាចដំណើរការតែម្នាក់ឯងបានទេ នោះការធ្វើការជាមួយអ្នកដទៃដោយអនាមិក (ជាមួយនឹង hard dependencies តិចតួចបំផុត ពោលគឺ loose coupling) គឺជារឿងល្អបំផុតបន្ទាប់។ ជៀសមិនរួចទេ ការផ្លាស់ប្តូរអាចនឹងត្រូវធ្វើឡើងចំពោះ class មួយ ហើយប្រសិនបើការផ្លាស់ប្តូរទាំងនេះធ្វើឱ្យវាធ្វើអន្តរកម្មជាមួយ scenes ផ្សេងទៀតតាមរបៀបដែលមិនបានរំពឹងទុក នោះអ្វីៗនឹងចាប់ផ្តើមខូច។ គោលបំណងទាំងមូលនៃ indirection ទាំងអស់នេះគឺដើម្បីជៀសវាងការធ្លាក់ចូលទៅក្នុងស្ថានភាពដែលការផ្លាស់ប្តូរ class មួយបណ្តាលឱ្យប៉ះពាល់អវិជ្ជមានដល់ classes ផ្សេងទៀតដែលពឹងផ្អែកលើវា។

Scripts និង scenes ក្នុងនាមជាផ្នែកបន្ថែមនៃ engine classes គួរតែគោរពតាមគោលការណ៍ OOP *ទាំងអស់*។ ឧទាហរណ៍រួមមាន...

- `SOLID: <https://en.wikipedia.org/wiki/SOLID>`_

  - `Single responsibility <https://en.wikipedia.org/wiki/Single-responsibility_principle>`_
  - `Open for extension, closed for modification <https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle>`_
  - `Liskov substitution <https://en.wikipedia.org/wiki/Liskov_substitution_principle>`_
  - `Interface segregation <https://en.wikipedia.org/wiki/Interface_segregation_principle>`_
  - `Dependency inversion <https://en.wikipedia.org/wiki/Dependency_inversion_principle>`_

- `DRY: Don't Repeat Yourself <https://en.wikipedia.org/wiki/Don%27t_repeat_yourself>`_
- `KISS: Keep It Simple Stupid <https://en.wikipedia.org/wiki/KISS_principle>`_
- `YAGNI: You Aren't Gonna Need It <https://en.wikipedia.org/wiki/You_aren%27t_gonna_need_it>`_

ការជ្រើសរើសរចនាសម្ព័ន្ធ Node Tree
----------------------------------

អ្នកអាចចាប់ផ្តើមធ្វើការលើហ្គេមមួយ ប៉ុន្តែមានអារម្មណ៍វិលវល់ដោយសារលទ្ធភាពដ៏ធំធេងនៅចំពោះមុខអ្នក។ អ្នកអាចដឹងពីអ្វីដែលអ្នកចង់ធ្វើ ប្រព័ន្ធអ្វីដែលអ្នកចង់មាន ប៉ុន្តែតើអ្នកដាក់ពួកវាទាំងអស់នៅ *ទីណា*? របៀបដែលអ្នកបង្កើតហ្គេមរបស់អ្នកគឺអាស្រ័យលើអ្នកជានិច្ច។ អ្នកអាចបង្កើត node trees តាមវិធីរាប់មិនអស់។ ប្រសិនបើអ្នកមិនប្រាកដទេ មគ្គុទ្ទេសក៍នេះអាចផ្តល់ឱ្យអ្នកនូវគំរូនៃរចនាសម្ព័ន្ធដ៏សមរម្យមួយដើម្បីចាប់ផ្តើម។

ហ្គេមមួយគួរតែមាន "entry point" (ចំណុចចាប់ផ្តើម) ជានិច្ច ជាកន្លែងដែលអ្នកអាចតាមដានយ៉ាងច្បាស់ថាអ្វីៗចាប់ផ្តើមពីណា ដើម្បីឱ្យអ្នកអាចតាមដាន logic នៅពេលវាបន្តទៅកន្លែងផ្សេងទៀត។ វាក៏បម្រើជាទិដ្ឋភាពទូទៅ (bird's eye view) នៃទិន្នន័យ និង logic ផ្សេងទៀតទាំងអស់នៅក្នុងកម្មវិធីផងដែរ។ សម្រាប់កម្មវិធីប្រពៃណី ជាធម្មតានេះគឺជាអនុគមន៍ "main"។ នៅក្នុង Godot វាគឺជា Main node។

- Node "Main" (main.gd)

Script ``main.gd`` នឹងបម្រើជាឧបករណ៍បញ្ជាចម្បង (primary controller) នៃហ្គេមរបស់អ្នក។

បន្ទាប់មកអ្នកមាន "World" នៅក្នុងហ្គេម (2D ឬ 3D)។ នេះអាចជា child នៃ Main។ បន្ថែមពីលើនេះ អ្នកនឹងត្រូវការ GUI ចម្បងសម្រាប់ហ្គេមរបស់អ្នកដែលគ្រប់គ្រងម៉ឺនុយ និង widgets ផ្សេងៗដែលគម្រោងត្រូវការ។

- Node "Main" (main.gd)

  - Node2D/Node3D "World" (game_world.gd)
  - Control "GUI" (gui.gd)

នៅពេលផ្លាស់ប្តូរ levels អ្នកអាចផ្លាស់ប្តូរ children នៃ "World" node។ :ref:`ការផ្លាស់ប្តូរ scenes ដោយដៃ <doc_change_scenes_manually>` ផ្តល់ឱ្យអ្នកនូវការគ្រប់គ្រងពេញលេញលើរបៀបដែលពិភពហ្គេមរបស់អ្នកផ្លាស់ប្តូរ។

ជំហានបន្ទាប់គឺត្រូវពិចារណាថាតើប្រព័ន្ធ gameplay អ្វីខ្លះដែលគម្រោងរបស់អ្នកត្រូវការ។ ប្រសិនបើអ្នកមានប្រព័ន្ធមួយដែល...

1. តាមដានទិន្នន័យទាំងអស់របស់វានៅខាងក្នុង
2. គួរតែអាចចូលប្រើបានជាសកល (globally accessible)
3. គួរតែមាននៅដាច់ដោយឡែក

... នោះអ្នកគួរតែបង្កើត :ref:`autoload 'singleton' node <doc_singletons_autoload>` មួយ។

.. note::

  សម្រាប់ហ្គេមតូចៗ ជម្រើសសាមញ្ញជាងនេះដែលមានការគ្រប់គ្រងតិចជាង គឺការមាន "Game" singleton ដែលគ្រាន់តែហៅ method :ref:`SceneTree.change_scene_to_file() <class_SceneTree_method_change_scene_to_file>` ដើម្បីផ្លាស់ប្តូរមាតិការបស់ main scene។ រចនាសម្ព័ន្ធនេះរក្សា "World" ជា main game node។

  GUI ណាមួយក៏នឹងត្រូវធ្វើជា singleton, ជាផ្នែកបណ្តោះអាសន្ននៃ "World" ឬត្រូវបានបន្ថែមដោយដៃជា direct child នៃ root ផងដែរ។ បើមិនដូច្នោះទេ GUI nodes ក៏នឹងលុបខ្លួនឯងអំឡុងពេលផ្លាស់ប្តូរ scene ដែរ។

ប្រសិនបើអ្នកមានប្រព័ន្ធដែលកែប្រែទិន្នន័យរបស់ប្រព័ន្ធផ្សេងទៀត អ្នកគួរតែកំណត់ប្រព័ន្ធទាំងនោះជា scripts ឬ scenes ផ្ទាល់ខ្លួនរបស់វា ជំនួសឱ្យ autoloads។ សម្រាប់ព័ត៌មានបន្ថែម សូមមើល :ref:`Autoload ធៀបនឹង Node ធម្មតា <doc_autoloads_versus_regular_nodes>`។

ប្រព័ន្ធរង (subsystem) នីមួយៗនៅក្នុងហ្គេមរបស់អ្នកគួរតែមានផ្នែកផ្ទាល់ខ្លួននៅក្នុង SceneTree។ អ្នកគួរតែប្រើទំនាក់ទំនង parent-child តែក្នុងករណីដែល nodes គឺជាធាតុផ្សំរបស់ parents របស់វាប៉ុណ្ណោះ។ តើការដក parent ចេញមានន័យសមហេតុផលថា children ក៏គួរតែត្រូវបានដកចេញដែរឬទេ? ប្រសិនបើទេ នោះវាគួរតែមានកន្លែងផ្ទាល់ខ្លួននៅក្នុងឋានានុក្រមជា sibling ឬទំនាក់ទំនងផ្សេងទៀត។

.. note::

  ក្នុងករណីខ្លះ អ្នកត្រូវការឱ្យ nodes ដែលបំបែកគ្នាទាំងនេះ *ក៏* កំណត់ទីតាំងខ្លួនឯងធៀបនឹងគ្នាទៅវិញទៅមកផងដែរ។ អ្នកអាចប្រើ :ref:`RemoteTransform2D <class_RemoteTransform2D>` / :ref:`RemoteTransform3D <class_RemoteTransform3D>` nodes សម្រាប់គោលបំណងនេះ។ ពួកវានឹងអនុញ្ញាតឱ្យ target node ទទួលមរតកធាតុ transform ដែលបានជ្រើសរើសតាមលក្ខខណ្ឌពី Remote\* node។ ដើម្បីផ្តល់ ``target`` :ref:`NodePath <class_NodePath>` សូមប្រើវិធីមួយក្នុងចំណោមវិធីខាងក្រោម៖

  1. ភាគីទីបីដែលអាចទុកចិត្តបាន ទំនងជា parent node ដើម្បីសម្របសម្រួលការផ្តល់តម្លៃ។
  2. Group មួយ ដើម្បីទាញយក reference ទៅកាន់ node ដែលចង់បាន (ដោយសន្មត់ថានឹងមាន target តែមួយគត់ជានិច្ច)។

  ពេលណាដែលអ្នកគួរធ្វើបែបនេះគឺអាស្រ័យលើការវិនិច្ឆ័យ។ បញ្ហាកើតឡើងនៅពេលដែលអ្នកត្រូវគ្រប់គ្រងលម្អិត (micro-manage) នៅពេលដែល node ត្រូវផ្លាស់ទីជុំវិញ SceneTree ដើម្បីរក្សាខ្លួនវា។ ឧទាហរណ៍...

  - បន្ថែម "player" node ទៅកាន់ "room"។
  - ត្រូវការផ្លាស់ប្តូរ rooms ដូច្នេះអ្នកត្រូវតែលុប room បច្ចុប្បន្ន។
  - មុនពេល room អាចត្រូវបានលុប អ្នកត្រូវតែរក្សា និង/ឬផ្លាស់ទី player។

    ប្រសិនបើអង្គចងចាំមិនមែនជាកង្វល់ទេ អ្នកអាច...

    - បង្កើត room ថ្មី។
    - ផ្លាស់ទី player ទៅកាន់ room ថ្មី។
    - លុប room ចាស់។

    ប្រសិនបើអង្គចងចាំជាកង្វល់ ផ្ទុយទៅវិញអ្នកនឹងត្រូវ...

    - ផ្លាស់ទី player ទៅកន្លែងផ្សេងទៀតនៅក្នុង tree។
    - លុប room។
    - Instantiate និងបន្ថែម room ថ្មី។
    - បន្ថែម player ទៅកាន់ room ថ្មីវិញ។

  បញ្ហាគឺថា player នៅទីនេះគឺជា "ករណីពិសេស" ដែលអ្នកអភិវឌ្ឍន៍ត្រូវតែ *ដឹង* ថាពួកគេត្រូវដោះស្រាយ player តាមវិធីនេះសម្រាប់គម្រោង។ វិធីតែមួយគត់ដើម្បីចែករំលែកព័ត៌មាននេះដោយទុកចិត្តបានក្នុងនាមជាក្រុមគឺត្រូវ *ចងក្រងឯកសារ* វា។ ការរក្សាព័ត៌មានលម្អិតនៃការអនុវត្តនៅក្នុងឯកសារគឺមានគ្រោះថ្នាក់។ វាជាបន្ទុកថែទាំ ធ្វើឱ្យកូដពិបាកអាន និងបង្កើនមាតិកាស្មុគស្មាញនៃគម្រោងដោយមិនចាំបាច់។

  នៅក្នុងហ្គេមដែលស្មុគស្មាញជាងនេះជាមួយនឹង assets ធំជាង វាអាចជាគំនិតល្អជាងក្នុងការរក្សា player នៅកន្លែងផ្សេងទៀតនៅក្នុង SceneTree ទាំងស្រុង។ នេះផ្តល់លទ្ធផល៖

  1. ភាពស៊ីសង្វាក់គ្នាកាន់តែច្រើន។
  2. គ្មាន "ករណីពិសេស" ដែលត្រូវតែចងក្រងឯកសារ និងថែទាំនៅកន្លែងណាមួយឡើយ។
  3. គ្មានឱកាសឱ្យ error កើតឡើងដោយសារព័ត៌មានលម្អិតទាំងនេះមិនត្រូវបានគិតគូរនោះទេ។

  ផ្ទុយទៅវិញ ប្រសិនបើអ្នកត្រូវការ child node ដែល *មិន* ទទួលមរតក transform នៃ parent របស់វា អ្នកមានជម្រើសដូចខាងក្រោម៖

  1. ដំណោះស្រាយ **declarative**៖ ដាក់ :ref:`Node <class_Node>` មួយនៅចន្លោះពួកវា។ ដោយសារវាមិនមាន transform ពួកវានឹងមិនបញ្ជូនព័ត៌មាននេះទៅកាន់ children របស់វាទេ។
  2. ដំណោះស្រាយ **imperative**៖ ប្រើ property ``top_level`` សម្រាប់ :ref:`CanvasItem <class_CanvasItem_property_top_level>` ឬ :ref:`Node3D <class_Node3D_property_top_level>` node។ នេះនឹងធ្វើឱ្យ node មិនអើពើនឹង inherited transform របស់វា។

.. note::

  ប្រសិនបើកំពុងបង្កើតហ្គេមបណ្តាញ (networked game) សូមចងចាំថា nodes និងប្រព័ន្ធ gameplay ណាខ្លះដែលពាក់ព័ន្ធនឹងអ្នកលេងទាំងអស់ ធៀបនឹងប្រព័ន្ធដែលពាក់ព័ន្ធតែជាមួយ authoritative server ប៉ុណ្ណោះ។ ឧទាហរណ៍ អ្នកប្រើប្រាស់មិនចាំបាច់មានច្បាប់ចម្លងនៃ logic "PlayerController" របស់អ្នកលេងគ្រប់រូបនោះទេ - ពួកគេត្រូវការតែរបស់ពួកគេផ្ទាល់ប៉ុណ្ណោះ។ ការរក្សាពួកវានៅក្នុង branch ដាច់ដោយឡែកពី "world" អាចជួយសម្រួលដល់ការគ្រប់គ្រងការតភ្ជាប់ហ្គេម និងអ្វីៗផ្សេងទៀត។

គន្លឹះនៃការរៀបចំ scene គឺត្រូវពិចារណា SceneTree តាមន័យទំនាក់ទំនង (relational terms) ជាជាងន័យទីតាំង (spatial terms)។ តើ nodes ពឹងផ្អែកលើអត្ថិភាពនៃ parent របស់ពួកវាឬទេ? ប្រសិនបើទេ នោះពួកវាអាចដំណើរការដោយខ្លួនឯងនៅកន្លែងផ្សេងទៀតបានយ៉ាងល្អ។ ប្រសិនបើពួកវាពឹងផ្អែក នោះវាសមហេតុផលថាពួកវាគួរតែជា children នៃ parent នោះ (ហើយទំនងជាផ្នែកមួយនៃ scene របស់ parent នោះ ប្រសិនបើពួកវាមិនទាន់ជាផ្នែកមួយនៅឡើយទេ)។

តើនេះមានន័យថា nodes ខ្លួនឯងគឺជា components មែនទេ? មិនមែនទាល់តែសោះ។ Node trees របស់ Godot បង្កើតជាទំនាក់ទំនង aggregation មិនមែន composition ទេ។ ប៉ុន្តែខណៈពេលដែលអ្នកនៅតែមានភាពបត់បែនក្នុងការផ្លាស់ទី nodes ជុំវិញ វានៅតែល្អបំផុតនៅពេលដែលការផ្លាស់ទីបែបនេះមិនចាំបាច់តាមលំនាំដើម។
