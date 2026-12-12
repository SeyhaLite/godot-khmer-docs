.. _doc_c_sharp_global_classes:

ថ្នាក់សកលក្នុង C# (C# global classes)
=====================================

ថ្នាក់សកល (Global classes ឬត្រូវបានគេស្គាល់ផងដែរថាជា named scripts) គឺជាប្រភេទដែលបានចុះឈ្មោះនៅក្នុងកម្មវិធីកែសម្រួលរបស់ Godot
ដើម្បីឱ្យពួកវាអាចប្រើប្រាស់បានកាន់តែងាយស្រួល។
:ref:`នៅក្នុង GDScript <doc_gdscript_basics_class_name>` វាត្រូវបានសម្រេច
ដោយប្រើពាក្យគន្លឹះ ``class_name`` នៅផ្នែកខាងលើនៃស្គ្រីប។ ទំព័រនេះពណ៌នាអំពីរបៀប
ដើម្បីសម្រេចបានលទ្ធផលដូចគ្នានៅក្នុង C#។

- ថ្នាក់សកលបង្ហាញឡើងនៅក្នុងប្រអប់សន្ទនា *Add Node* និង *Create Resource*។
- ប្រសិនបើ :ref:`លក្ខណៈសម្បត្តិដែលបាននាំចេញ (exported property) <doc_c_sharp_exports>` គឺជាថ្នាក់សកល នោះ
  inspector នឹងដាក់កម្រិតលើការកំណត់តម្លៃ ដោយអនុញ្ញាតឱ្យប្រើតែ instance នៃថ្នាក់សកលនោះ
  ឬថ្នាក់ដែលកើតចេញពីវា (derived classes) ប៉ុណ្ណោះ។

ថ្នាក់សកលត្រូវបានចុះឈ្មោះជាមួយ attribute ``[GlobalClass]``។

.. code-block:: csharp

    using Godot;

    [GlobalClass]
    public partial class MyNode : Node
    {
    }

.. warning::

    ឈ្មោះឯកសារត្រូវតែត្រូវគ្នានឹងឈ្មោះថ្នាក់ដោយ **ប្រកាន់អក្សរធំ-តូច (case-sensitive)**។
    ឧទាហរណ៍ ថ្នាក់សកលដែលមានឈ្មោះថា "MyNode" ត្រូវតែមានឈ្មោះឯកសារជា
    ``MyNode.cs`` មិនមែន ``myNode.cs`` នោះទេ។

ប្រភេទ ``MyNode`` នឹងត្រូវបានចុះឈ្មោះជាថ្នាក់សកលដែលមានឈ្មោះដូចគ្នានឹងឈ្មោះប្រភេទនោះ។

.. image:: img/globalclasses_addnode.webp

បង្អួច *Select a Node* សម្រាប់លក្ខណៈសម្បត្តិដែលបាននាំចេញ ``MyNode`` នឹងត្រងបញ្ជី
នៃ node នៅក្នុង scene ឱ្យត្រូវគ្នានឹងការកំណត់តម្លៃនោះ។

.. code-block:: csharp

    public partial class Main : Node
    {
        [Export]
        public MyNode MyNode { get; set; }
    }

.. image:: img/globalclasses_exportednode.webp

ប្រសិនបើប្រភេទផ្ទាល់ខ្លួន (custom type) មិនត្រូវបានចុះឈ្មោះជាថ្នាក់សកលទេ ការកំណត់តម្លៃត្រូវបាន
ដាក់កម្រិតទៅលើប្រភេទ Godot ដែលប្រភេទផ្ទាល់ខ្លួននោះពឹងផ្អែកលើ។ ឧទាហរណ៍ ការកំណត់តម្លៃនៅក្នុង inspector
ទៅឱ្យ export នៃប្រភេទ ``MySimpleSprite2D`` ត្រូវបានដាក់កម្រិតចំពោះ
``Sprite2D`` និងប្រភេទដែលកើតចេញពីវា។

.. code-block:: csharp

    public partial class MySimpleSprite2D : Sprite2D
    {
    }

នៅពេលប្រើរួមគ្នាជាមួយ attribute ``[GlobalClass]`` នោះ attribute ``[Icon]``
អនុញ្ញាតឱ្យផ្តល់ផ្លូវ (path) ទៅកាន់រូបតំណាង (icon) ដើម្បីបង្ហាញនៅពេលថ្នាក់ត្រូវបានបង្ហាញនៅក្នុង
កម្មវិធីកែសម្រួល។

.. code-block:: csharp

    using Godot;

    [GlobalClass, Icon("res://Stats/StatsIcon.svg")]
    public partial class Stats : Resource
    {
        [Export]
        public int Strength { get; set; }

        [Export]
        public int Defense { get; set; }

        [Export]
        public int Speed { get; set; }
    }

.. image:: img/globalclasses_createresource.webp

ថ្នាក់ ``Stats`` គឺជា resource ផ្ទាល់ខ្លួនដែលបានចុះឈ្មោះជាថ្នាក់សកល។ :ref:`ការនាំចេញលក្ខណៈសម្បត្តិ <doc_c_sharp_exports>` នៃ
ប្រភេទ ``Stats`` នឹងអនុញ្ញាតឱ្យកំណត់តែ instance នៃប្រភេទ resource នេះប៉ុណ្ណោះ ហើយ inspector
នឹងអនុញ្ញាតឱ្យអ្នកបង្កើត និងផ្ទុក instance នៃប្រភេទនេះបានយ៉ាងងាយស្រួល។

.. image:: img/globalclasses_exportedproperty1.webp

.. image:: img/globalclasses_exportedproperty2.webp

.. warning::

    កម្មវិធីកែសម្រួល Godot នឹងលាក់ថ្នាក់ផ្ទាល់ខ្លួនទាំងនេះដែលមានឈ្មោះចាប់ផ្តើមដោយបុព្វបទ
    "Editor" នៅក្នុងបង្អួចប្រអប់សន្ទនា "Create New Node" ឬ "Create New Scene"។ ថ្នាក់ទាំងនោះ
    អាចប្រើប្រាស់បានសម្រាប់ការបង្កើត instance នៅពេលដំណើរការ (runtime) តាមរយៈឈ្មោះថ្នាក់របស់ពួកវា ប៉ុន្តែត្រូវបាន
    លាក់ដោយស្វ័យប្រវត្តិដោយបង្អួចកម្មវិធីកែសម្រួល រួមជាមួយនឹង node កម្មវិធីកែសម្រួលដែលភ្ជាប់មកជាមួយដែលប្រើ
    ដោយកម្មវិធីកែសម្រួល Godot។
