.. _doc_c_sharp_exports:

លក្ខណៈសម្បត្តិដែលបាននាំចេញក្នុង C# (C# exported properties)
===========================================================

នៅក្នុង Godot សមាជិកនៃថ្នាក់ (class members) អាចត្រូវបាននាំចេញ (exported)។ នេះមានន័យថាតម្លៃរបស់ពួកវាត្រូវបានរក្សាទុករួមជាមួយនឹង
resource (ដូចជា :ref:`scene <class_PackedScene>`) ដែលពួកវាត្រូវបានភ្ជាប់។
ពួកវាក៏នឹងអាចកែសម្រួលបាននៅក្នុង property editor ផងដែរ។
ការនាំចេញត្រូវបានធ្វើឡើងដោយប្រើ attribute ``[Export]``។

.. code-block:: csharp

    using Godot;

    public partial class ExportExample : Node3D
    {
        [Export]
        public int Number { get; set; } = 5;
    }

នៅក្នុងឧទាហរណ៍នោះ តម្លៃ ``5`` នឹងត្រូវបានរក្សាទុក ហើយបន្ទាប់ពី build គម្រោងបច្ចុប្បន្ន
វានឹងបង្ហាញឡើងនៅក្នុង property editor។

អត្ថប្រយោជន៍ជាមូលដ្ឋានមួយនៃការនាំចេញអថេរសមាជិក គឺដើម្បីឱ្យពួកវា
មើលឃើញ និងអាចកែសម្រួលបាននៅក្នុងកម្មវិធីកែសម្រួល (editor)។ តាមវិធីនេះ វិចិត្រករ និងអ្នករចនាហ្គេម
អាចកែប្រែតម្លៃដែលជះឥទ្ធិពលដល់របៀបដែលកម្មវិធីដំណើរការនៅពេលក្រោយ។ សម្រាប់កិច្ចការនេះ
វាក្យសម្ព័ន្ធនាំចេញពិសេសមួយត្រូវបានផ្តល់ជូន។

ការនាំចេញអាចធ្វើបានតែជាមួយ :ref:`c_sharp_variant_compatible_types` ប៉ុណ្ណោះ។

.. note::

    ការនាំចេញលក្ខណៈសម្បត្តិក៏អាចធ្វើបាននៅក្នុង GDScript ផងដែរ សម្រាប់ព័ត៌មានអំពីរឿងនោះ
    សូមមើល :ref:`doc_gdscript_exports`។

ការប្រើប្រាស់មូលដ្ឋាន (Basic use)
---------------------------------

ការនាំចេញដំណើរការជាមួយទាំង fields និង properties។ ពួកវាអាចមាន access modifier ណាមួយក៏បាន។

.. code-block:: csharp

    [Export]
    private int _number;

    [Export]
    public int Number { get; set; }

សមាជិកដែលបាននាំចេញអាចបញ្ជាក់តម្លៃលំនាំដើម (default value); បើមិនដូច្នោះទេ `តម្លៃលំនាំដើមនៃប្រភេទ <https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/default-values>`_ ត្រូវបានប្រើជំនួសវិញ។

``int`` ដូចជា ``Number`` មានតម្លៃលំនាំដើមជា ``0``។ ``Text`` មានតម្លៃលំនាំដើមជា null ដោយសារ
``string`` គឺជា reference type។

.. code-block:: csharp

    [Export]
    public int Number { get; set; }

    [Export]
    public string Text { get; set; }

តម្លៃលំនាំដើមអាចត្រូវបានបញ្ជាក់សម្រាប់ fields និង properties។

.. code-block:: csharp

    [Export]
    private string _greeting = "Hello World";

    [Export]
    public string Greeting { get; set; } = "Hello World";

Properties ដែលមាន backing field ប្រើតម្លៃលំនាំដើមនៃ backing field នោះ។

.. code-block:: csharp

    private int _number = 2;

    [Export]
    public int NumberWithBackingField
    {
        get => _number;
        set => _number = value;
    }

.. note::

    ``get`` របស់ property មិនត្រូវបានប្រតិបត្តិពិតប្រាកដដើម្បីកំណត់តម្លៃលំនាំដើមនោះទេ។
    ផ្ទុយទៅវិញ Godot វិភាគកូដប្រភព C#។ នេះដំណើរការល្អសម្រាប់ករណីភាគច្រើន
    ដូចជាឧទាហរណ៍នៅលើទំព័រនេះ។ ទោះជាយ៉ាងណាក៏ដោយ properties មួយចំនួនមានភាពស្មុគស្មាញពេក
    សម្រាប់ analyzer យល់បាន។

    ឧទាហរណ៍ property ខាងក្រោមព្យាយាមប្រើគណិតវិទ្យាដើម្បីបង្ហាញ
    តម្លៃលំនាំដើមជា ``5`` នៅក្នុង property editor ប៉ុន្តែវាមិនដំណើរការទេ៖

    .. code-block:: csharp

        [Export]
        public int NumberWithBackingField
        {
            get => _number + 3;
            set => _number = value - 3;
        }

        private int _number = 2;

    Analyzer មិនយល់កូដនេះទេ ហើយត្រឡប់ទៅប្រើតម្លៃលំនាំដើម
    សម្រាប់ ``int`` គឺ ``0``។ ទោះជាយ៉ាងណាក៏ដោយ នៅពេលដំណើរការ scene ឬពិនិត្យមើល
    node ដែលមាន tool script ភ្ជាប់មកជាមួយ ``_number`` នឹងមានតម្លៃ ``2`` ហើយ
    ``NumberWithBackingField`` នឹងត្រឡប់មកវិញនូវ ``5``។ ភាពខុសគ្នានេះអាចបង្កឱ្យមាន
    ឥរិយាបថដែលគួរឱ្យភាន់ច្រឡំ។ ដើម្បីជៀសវាងបញ្ហានេះ កុំប្រើ properties ដែលស្មុគស្មាញ។ ម៉្យាងទៀត
    ប្រសិនបើតម្លៃលំនាំដើមអាចត្រូវបានបញ្ជាក់ដោយផ្ទាល់ វាអាចត្រូវបានបដិសេធ (overridden) ជាមួយនឹងវិធីសាស្ត្រ
    :ref:`_PropertyCanRevert() <class_Object_private_method__property_can_revert>` និង
    :ref:`_PropertyGetRevert() <class_Object_private_method__property_get_revert>`។

ប្រភេទ ``Resource`` ឬ ``Node`` ណាមួយអាចត្រូវបាននាំចេញ។ property editor បង្ហាញ
ប្រអប់សន្ទនាកំណត់តម្លៃដែលងាយស្រួលប្រើសម្រាប់ប្រភេទទាំងនេះ។ នេះអាចត្រូវបានប្រើជំនួសឱ្យ
``GD.Load`` និង ``GetNode``។ សូមមើល :ref:`Nodes និង Resources <doc_c_sharp_exports_nodes>`។

.. code-block:: csharp

    [Export]
    public PackedScene PackedScene { get; set; }

    [Export]
    public RigidBody2D RigidBody2D { get; set; }

ការដាក់ជាក្រុមនូវ exports (Grouping exports)
--------------------------------------------

អ្នកអាចដាក់ជាក្រុមនូវលក្ខណៈសម្បត្តិដែលបាននាំចេញរបស់អ្នកនៅខាងក្នុង Inspector ជាមួយ attribute ``[ExportGroup]``។
រាល់លក្ខណៈសម្បត្តិដែលបាននាំចេញបន្ទាប់ពី attribute នេះនឹងត្រូវបានបន្ថែមទៅក្នុងក្រុម។ ចាប់ផ្តើមក្រុមថ្មី
ឬប្រើ ``[ExportGroup("")]`` ដើម្បីចាកចេញពីក្រុម។

.. code-block:: csharp

    [ExportGroup("My Properties")]
    [Export]
    public int Number { get; set; } = 3;

អាគុយម៉ង់ទីពីរនៃ attribute អាចត្រូវបានប្រើដើម្បីដាក់ជាក្រុមតែលក្ខណៈសម្បត្តិដែលមានបុព្វបទដែលបានបញ្ជាក់ប៉ុណ្ណោះ។

ក្រុមមិនអាចដាក់ជាន់គ្នា (nested) បានទេ សូមប្រើ ``[ExportSubgroup]`` ដើម្បីបង្កើតក្រុមរងនៅក្នុងក្រុមមួយ។

.. code-block:: csharp

    [ExportSubgroup("Extra Properties")]
    [Export]
    public string Text { get; set; } = "";
    [Export]
    public bool Flag { get; set; } = false;

អ្នកក៏អាចផ្លាស់ប្តូរឈ្មោះនៃប្រភេទមេ (main category) របស់អ្នក ឬបង្កើតប្រភេទបន្ថែមនៅក្នុងបញ្ជីលក្ខណៈសម្បត្តិ
ជាមួយ attribute ``[ExportCategory]`` ផងដែរ។

.. code-block:: csharp

    [ExportCategory("Main Category")]
    [Export]
    public int Number { get; set; } = 3;
    [Export]
    public string Text { get; set; } = "";

    [ExportCategory("Extra Category")]
    [Export]
    public bool Flag { get; set; } = false;

.. note::

    បញ្ជីនៃលក្ខណៈសម្បត្តិត្រូវបានរៀបចំដោយផ្អែកលើការស្នងថ្នាក់ (class inheritance) ហើយប្រភេទថ្មីៗបំបែក
    ការរំពឹងទុកនោះ។ សូមប្រើប្រាស់ពួកវាដោយប្រុងប្រយ័ត្ន ជាពិសេសនៅពេលបង្កើតគម្រោងសម្រាប់ការប្រើប្រាស់ជាសាធារណៈ។

ខ្សែអក្សរជាផ្លូវ (Strings as paths)
------------------------------------

Property hints អាចត្រូវបានប្រើដើម្បីនាំចេញខ្សែអក្សរជាផ្លូវ (paths)

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារមួយ។

.. code-block:: csharp

    [Export(PropertyHint.File)]
    public string GameFile { get; set; }

ខ្សែអក្សរជាផ្លូវទៅកាន់ថតមួយ។

.. code-block:: csharp

    [Export(PropertyHint.Dir)]
    public string GameDirectory { get; set; }

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារ ដោយមានតម្រងផ្ទាល់ខ្លួនត្រូវបានផ្តល់ជា hint។

.. code-block:: csharp

    [Export(PropertyHint.File, "*.txt,")]
    public string GameFile { get; set; }

ការប្រើប្រាស់ផ្លូវនៅក្នុងប្រព័ន្ធឯកសារសកល (global filesystem) ក៏អាចធ្វើទៅបានដែរ
ប៉ុន្តែមានតែនៅក្នុងស្គ្រីបក្នុងទម្រង់ tool mode ប៉ុណ្ណោះ។

ខ្សែអក្សរជាផ្លូវទៅកាន់ឯកសារ PNG នៅក្នុងប្រព័ន្ធឯកសារសកល។

.. code-block:: csharp

    [Export(PropertyHint.GlobalFile, "*.png")]
    public string ToolImage { get; set; }

ខ្សែអក្សរជាផ្លូវទៅកាន់ថតមួយនៅក្នុងប្រព័ន្ធឯកសារសកល។

.. code-block:: csharp

    [Export(PropertyHint.GlobalDir)]
    public string ToolDir { get; set; }

ចំណាំពហុបន្ទាត់ (multiline annotation) ប្រាប់កម្មវិធីកែសម្រួលឱ្យបង្ហាញប្រអប់បញ្ចូលធំមួយ
សម្រាប់ការកែសម្រួលលើច្រើនបន្ទាត់។

.. code-block:: csharp

    [Export(PropertyHint.MultilineText)]
    public string Text { get; set; }

ការដាក់កម្រិតជួរបញ្ចូលក្នុងកម្មវិធីកែសម្រួល (Limiting editor input ranges)
---------------------------------------------------------------------------

ការប្រើប្រាស់ range property hint អនុញ្ញាតឱ្យអ្នកដាក់កម្រិតនូវអ្វីដែលអាច
បញ្ចូលជាតម្លៃដោយប្រើកម្មវិធីកែសម្រួល។

អនុញ្ញាតតម្លៃចំនួនគត់ពី 0 ដល់ 20។

.. code-block:: csharp

    [Export(PropertyHint.Range, "0,20,")]
    public int Number { get; set; }

អនុញ្ញាតតម្លៃចំនួនគត់ពី -10 ដល់ 20។

.. code-block:: csharp

    [Export(PropertyHint.Range, "-10,20,")]
    public int Number { get; set; }

អនុញ្ញាតទសភាគពី -10 ដល់ 20 ហើយបង្គត់តម្លៃទៅជាពហុគុណនៃ 0.2។

.. code-block:: csharp

    [Export(PropertyHint.Range, "-10,20,0.2")]
    public float Number { get; set; }

ប្រសិនបើអ្នកបន្ថែម hints "or_greater" និង/ឬ "or_less" អ្នកអាចបញ្ចូលលើស
ឬក្រោមកម្រិតកំណត់ នៅពេលកែតម្រូវតម្លៃដោយការវាយបញ្ចូល ជំនួសឱ្យការប្រើ
slider។

.. code-block:: csharp

    [Export(PropertyHint.Range, "0,100,1,or_greater,or_less")]
    public int Number { get; set; }

ទសភាគជាមួយ easing hint (Floats with easing hint)
-------------------------------------------------

បង្ហាញតំណាងរូបភាពនៃអនុគមន៍ :ref:`ease<class_@GlobalScope_method_ease>`
នៅពេលកែសម្រួល។

.. code-block:: csharp

    [Export(PropertyHint.ExpEasing)]
    public float TransitionSpeed { get; set; }

ការនាំចេញជាមួយ suffix hint (Export with suffix hint)
------------------------------------------------------

បង្ហាញពាក្យបន្ថែមខាងចុង (suffix) នៃខ្នាតសម្រាប់អថេរដែលបាននាំចេញ។ ដំណើរការជាមួយប្រភេទលេខ
ដូចជា floats ឬ vectors៖

.. code-block:: csharp

    [Export(PropertyHint.None, "suffix:m/s\u00b2")]
    public float Gravity { get; set; } = 9.8f;
    [Export(PropertyHint.None, "suffix:m/s")]
    public Vector3 Velocity { get; set; }

នៅក្នុងឧទាហរណ៍ខាងលើ ``\u00b2`` ត្រូវបានប្រើដើម្បីសរសេរតួអក្សរ "ការ៉េ"
(``²``)។

ពណ៌ (Colors)
------------

ពណ៌ធម្មតាដែលផ្តល់ជាតម្លៃ red-green-blue-alpha។

.. code-block:: csharp

    [Export]
    public Color Color { get; set; }

ពណ៌ដែលផ្តល់ជាតម្លៃ red-green-blue (alpha នឹងតែងតែជា 1)។

.. code-block:: csharp

    [Export(PropertyHint.ColorNoAlpha)]
    public Color Color { get; set; }

.. _doc_c_sharp_exports_nodes:

Nodes
-----

Nodes ក៏អាចត្រូវបាននាំចេញដោយផ្ទាល់ដោយមិនចាំបាច់ប្រើ NodePaths ផងដែរ។

.. code-block:: csharp

    [Export]
    public Node Node { get; set; }

ប្រភេទជាក់លាក់នៃ node ក៏អាចត្រូវបាននាំចេញដោយផ្ទាល់ផងដែរ។ បញ្ជីនៃ nodes ដែលបង្ហាញ
បន្ទាប់ពីចុច "Assign" នៅក្នុង inspector ត្រូវបានត្រងទៅតាមប្រភេទដែលបានបញ្ជាក់ ហើយ
មានតែ node ដែលត្រឹមត្រូវប៉ុណ្ណោះដែលអាចត្រូវបានកំណត់។

.. code-block:: csharp

    [Export]
    public Sprite2D Sprite2D { get; set; }

ថ្នាក់ node ផ្ទាល់ខ្លួនក៏អាចត្រូវបាននាំចេញដោយផ្ទាល់ផងដែរ។ ឥរិយាបថនៃការត្រង
អាស្រ័យលើថាតើថ្នាក់ផ្ទាល់ខ្លួននោះគឺជា
:ref:`ថ្នាក់សកល <doc_c_sharp_global_classes>` ដែរឬទេ។

ការនាំចេញ NodePaths ដូចនៅក្នុង Godot 3.x នៅតែអាចធ្វើទៅបាន ក្នុងករណីដែលអ្នកត្រូវការវា៖

.. code-block:: csharp

    [Export]
    public NodePath NodePath { get; set; }

    public override void _Ready()
    {
        var node = GetNode(NodePath);
    }

Resources
---------

.. code-block:: csharp

    [Export]
    public Resource Resource { get; set; }

នៅក្នុង Inspector បន្ទាប់មកអ្នកអាចអូស និងទម្លាក់ឯកសារ resource
ពី FileSystem dock ចូលទៅក្នុងប្រអប់អថេរ។

ទោះជាយ៉ាងណាក៏ដោយ ការបើក inspector dropdown អាចបង្ហាញ
បញ្ជីដ៏វែងបំផុតនៃថ្នាក់ដែលអាចបង្កើតបាន។
ដូច្នេះ ប្រសិនបើអ្នកបញ្ជាក់ប្រភេទដែលកើតចេញពី Resource ដូចជា៖

.. code-block:: csharp

    [Export]
    public AnimationNode AnimationNode { get; set; }

ម៉ឺនុយទម្លាក់ចុះ (drop-down menu) នឹងត្រូវបានកំណត់ត្រឹម AnimationNode និង
ថ្នាក់ដែលកើតចេញពីវាទាំងអស់។ ថ្នាក់ resource ផ្ទាល់ខ្លួនក៏អាចត្រូវបានប្រើផងដែរ
សូមមើល :ref:`doc_c_sharp_global_classes`។

ត្រូវកត់សម្គាល់ថា ទោះបីជាស្គ្រីបមិនត្រូវបានដំណើរការខណៈពេលនៅក្នុង
កម្មវិធីកែសម្រួលក៏ដោយ លក្ខណៈសម្បត្តិដែលបាននាំចេញនៅតែអាចកែសម្រួលបាន។ នេះអាចត្រូវបានប្រើ
រួមជាមួយនឹង :ref:`ស្គ្រីបក្នុងទម្រង់ "tool" <doc_gdscript_tool_mode>`។

ការនាំចេញ bit flags (Exporting bit flags)
-----------------------------------------

សមាជិកដែលប្រភេទរបស់វាជា enum ជាមួយ attribute ``[Flags]`` អាចត្រូវបាននាំចេញ ហើយ
តម្លៃរបស់ពួកវាត្រូវបានកំណត់ត្រឹមសមាជិកនៃប្រភេទ enum នោះ។
កម្មវិធីកែសម្រួលនឹងបង្កើត widget មួយនៅក្នុង Inspector ដែលអនុញ្ញាតឱ្យជ្រើសរើសគ្មាន មួយ
ឬច្រើននៃសមាជិក enum។ តម្លៃនឹងត្រូវបានរក្សាទុកជាចំនួនគត់ (integer)។

flags enum ប្រើស្វ័យគុណនៃ 2 សម្រាប់តម្លៃនៃសមាជិក enum។ សមាជិកដែល
រួមបញ្ចូលគ្នានូវ flags ច្រើនដោយប្រើ logical OR (``|``) ក៏អាចធ្វើទៅបានដែរ។

.. code-block:: csharp

    [Flags]
    public enum SpellElements
    {
        Fire = 1 << 1,
        Water = 1 << 2,
        Earth = 1 << 3,
        Wind = 1 << 4,

        FireAndWater = Fire | Water,
    }

    [Export]
    public SpellElements MySpellElements { get; set; }

ចំនួនគត់ដែលប្រើជា bit flags អាចរក្សាទុកតម្លៃ ``true``/``false`` (boolean) ច្រើន
នៅក្នុងលក្ខណៈសម្បត្តិតែមួយ។ ដោយប្រើ ``Flags`` property hint ណាមួយនៃ flags ដែលបានផ្តល់ឱ្យ
អាចត្រូវបានកំណត់ពីកម្មវិធីកែសម្រួល។

.. code-block:: csharp

    [Export(PropertyHint.Flags, "Fire,Water,Earth,Wind")]
    public int SpellElements { get; set; } = 0;

អ្នកត្រូវតែផ្តល់ការពិពណ៌នាជាខ្សែអក្សរសម្រាប់ flag នីមួយៗ។ ក្នុងឧទាហរណ៍នេះ ``Fire``
មានតម្លៃ 1, ``Water`` មានតម្លៃ 2, ``Earth`` មានតម្លៃ 4 និង ``Wind``
ត្រូវនឹងតម្លៃ 8។ ជាធម្មតា constants គួរតែត្រូវបានកំណត់តាមនោះដែរ (ឧទាហរណ៍
``private const int ElementWind = 8`` ជាដើម)។

អ្នកអាចបន្ថែមតម្លៃជាក់លាក់ដោយប្រើសញ្ញាចុចពីរ (colon)៖

.. code-block:: csharp

    [Export(PropertyHint.Flags, "Self:4,Allies:8,Foes:16")]
    public int SpellTargets { get; set; } = 0;

មានតែតម្លៃស្វ័យគុណនៃ 2 ប៉ុណ្ណោះដែលមានសុពលភាពជាជម្រើស bit flags។ តម្លៃទាបបំផុតដែលអនុញ្ញាត
គឺ 1 ព្រោះ 0 មានន័យថាគ្មានអ្វីត្រូវបានជ្រើសរើសទេ។ អ្នកក៏អាចបន្ថែមជម្រើសដែលជា
ការរួមបញ្ចូលគ្នានៃ flags ផ្សេងទៀត៖

.. code-block:: csharp

    [Export(PropertyHint.Flags, "Self:4,Allies:8,Self and Allies:12,Foes:16")]
    public int SpellTargets { get; set; } = 0;

Export annotations ក៏ត្រូវបានផ្តល់ជូនផងដែរសម្រាប់ physics និង render layers ដែលបានកំណត់នៅក្នុងការកំណត់គម្រោង។

.. code-block:: csharp

    [Export(PropertyHint.Layers2DPhysics)]
    public uint Layers2DPhysics { get; set; }
    [Export(PropertyHint.Layers2DRender)]
    public uint Layers2DRender { get; set; }
    [Export(PropertyHint.Layers3DPhysics)]
    public uint Layers3DPhysics { get; set; }
    [Export(PropertyHint.Layers3DRender)]
    public uint Layers3DRender { get; set; }

ការប្រើប្រាស់ bit flags តម្រូវឱ្យមានការយល់ដឹងខ្លះអំពី bitwise operations។
ប្រសិនបើមានចម្ងល់ សូមប្រើអថេរ boolean ជំនួសវិញ។

ការនាំចេញ enums (Exporting enums)
---------------------------------

សមាជិកដែលប្រភេទរបស់វាជា enum អាចត្រូវបាននាំចេញ ហើយតម្លៃរបស់ពួកវាត្រូវបានកំណត់ត្រឹមសមាជិក
នៃប្រភេទ enum នោះ។ កម្មវិធីកែសម្រួលនឹងបង្កើត widget មួយនៅក្នុង Inspector ដោយរាយបញ្ជីដូចខាងក្រោម
ជា "Thing 1", "Thing 2", "Another Thing"។ តម្លៃនឹងត្រូវបានរក្សាទុកជាចំនួនគត់។

.. code-block:: csharp

    public enum MyEnum
    {
        Thing1,
        Thing2,
        AnotherThing = -1,
    }

    [Export]
    public MyEnum MyEnumCurrent { get; set; }

សមាជិកចំនួនគត់ និងខ្សែអក្សរក៏អាចត្រូវបានកំណត់ត្រឹមបញ្ជីតម្លៃជាក់លាក់មួយដោយប្រើ
ចំណាំ ``[Export]`` ជាមួយ hint ``PropertyHint.Enum``។
កម្មវិធីកែសម្រួលនឹងបង្កើត widget មួយនៅក្នុង Inspector ដោយរាយបញ្ជីដូចខាងក្រោមជា Warrior,
Magician, Thief។ តម្លៃនឹងត្រូវបានរក្សាទុកជាចំនួនគត់ ដែលត្រូវគ្នានឹងលិបិក្រម (index)
នៃជម្រើសដែលបានជ្រើសរើស (ឧ. ``0``, ``1``, ឬ ``2``)។

.. code-block:: csharp

    [Export(PropertyHint.Enum, "Warrior,Magician,Thief")]
    public int CharacterClass { get; set; }

អ្នកអាចបន្ថែមតម្លៃជាក់លាក់ដោយប្រើសញ្ញាចុចពីរ៖

.. code-block:: csharp

    [Export(PropertyHint.Enum, "Slow:30,Average:60,Very Fast:200")]
    public int CharacterSpeed { get; set; }

ប្រសិនបើប្រភេទគឺជា ``string`` តម្លៃនឹងត្រូវបានរក្សាទុកជាខ្សែអក្សរ។

.. code-block:: csharp

    [Export(PropertyHint.Enum, "Rebecca,Mary,Leah")]
    public string CharacterName { get; set; }

ប្រសិនបើអ្នកចង់កំណត់តម្លៃដំបូង អ្នកត្រូវតែបញ្ជាក់វាដោយផ្ទាល់៖

.. code-block:: csharp

    [Export(PropertyHint.Enum, "Rebecca,Mary,Leah")]
    public string CharacterName { get; set; } = "Rebecca";


ការនាំចេញប៊ូតុង inspector ជាមួយ ``[ExportToolButton]``
--------------------------------------------------------

ប្រសិនបើអ្នកចង់បង្កើតប៊ូតុងដែលអាចចុចបាននៅក្នុង inspector អ្នកអាចប្រើ
attribute ``[ExportToolButton]``។ នេះនាំចេញ property ឬ field នៃ Callable ជា
ប៊ូតុងដែលអាចចុចបាន។ ដោយសារវាដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល ការប្រើប្រាស់ attribute :ref:`[Tool]
<doc_running_code_in_the_editor>` គឺចាំបាច់។ នៅពេលប៊ូតុងត្រូវបាន
ចុច callable នឹងត្រូវបានហៅ៖

.. code-block:: csharp

    [Tool]
    public partial class MyNode : Node
    {
        [ExportToolButton("Click me!")]
        public Callable ClickMeButton => Callable.From(ClickMe);

        public void ClickMe()
        {
            GD.Print("Hello world!");
        }
    }

អ្នកក៏អាចកំណត់រូបតំណាង (icon) សម្រាប់ប៊ូតុងជាមួយអាគុយម៉ង់ទីពីរផងដែរ។ ប្រសិនបើបានបញ្ជាក់ រូបតំណាង
នឹងត្រូវបានទាញយកតាមរយៈ :ref:`GetThemeIcon() <class_Control_method_get_theme_icon>`,
ពីប្រភេទរចនាប័ទ្ម ``"EditorIcons"``។

.. code-block:: csharp

    [ExportToolButton("Click me!", Icon = "CharacterBody2D")]
    public Callable ClickMeButton => Callable.From(ClickMe);

ការនាំចេញ collections (Exporting collections)
---------------------------------------------

ដូចបានពន្យល់នៅក្នុងឯកសារ :ref:`C# Variant <doc_c_sharp_variant>` មានតែ
C# arrays មួយចំនួន និងប្រភេទ collection ដែលបានកំណត់នៅក្នុង namespace ``Godot.Collections``
ប៉ុណ្ណោះដែលឆបគ្នាជាមួយ Variant ដូច្នេះ មានតែប្រភេទទាំងនោះទេដែលអាចនាំចេញបាន។

ការនាំចេញ Godot arrays
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: csharp

    [Export]
    public Godot.Collections.Array Array { get; set; }

ការប្រើប្រាស់ ``Godot.Collections.Array<T>`` generic អនុញ្ញាតឱ្យបញ្ជាក់ប្រភេទនៃ
ធាតុ array ដែលនឹងត្រូវបានប្រើជា hint សម្រាប់កម្មវិធីកែសម្រួល។ Inspector នឹង
ដាក់កម្រិតធាតុទៅតាមប្រភេទដែលបានបញ្ជាក់។

.. code-block:: csharp

    [Export]
    public Godot.Collections.Array<string> Array { get; set; }

តម្លៃលំនាំដើមនៃ Godot arrays គឺ null។ តម្លៃលំនាំដើមផ្សេងទៀតអាចត្រូវបានបញ្ជាក់៖

.. code-block:: csharp

    [Export]
    public Godot.Collections.Array<string> CharacterNames { get; set; } =
    [
        "Rebecca",
        "Mary",
        "Leah",
    ];

Arrays ដែលមានប្រភេទជាក់លាក់ដែលស្នងពី resource អាចត្រូវបានកំណត់ដោយ
ការអូស និងទម្លាក់ឯកសារច្រើនពី FileSystem dock។

.. code-block:: csharp

    [Export]
    public Godot.Collections.Array<Texture> Textures { get; set; }

    [Export]
    public Godot.Collections.Array<PackedScene> Scenes { get; set; }

ការនាំចេញ Godot dictionaries
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: csharp

    [Export]
    public Godot.Collections.Dictionary Dictionary { get; set; }

ការប្រើប្រាស់ ``Godot.Collections.Dictionary<TKey, TValue>`` generic អនុញ្ញាតឱ្យបញ្ជាក់
ប្រភេទនៃធាតុ key និង value របស់ dictionary។

.. code-block:: csharp

    [Export]
    public Godot.Collections.Dictionary<string, int> Dictionary { get; set; }

តម្លៃលំនាំដើមនៃ Godot dictionaries គឺ null។ តម្លៃលំនាំដើមផ្សេងទៀតអាចត្រូវបានបញ្ជាក់៖

.. code-block:: csharp

    [Export]
    public Godot.Collections.Dictionary<string, int> CharacterLives { get; set; } = new Godot.Collections.Dictionary<string, int>
    {
        ["Rebecca"] = 10,
        ["Mary"] = 42,
        ["Leah"] = 0,
    };

ការនាំចេញ C# arrays
~~~~~~~~~~~~~~~~~~~

C# arrays អាចត្រូវបាននាំចេញដរាបណាប្រភេទធាតុគឺជា :ref:`ប្រភេទដែលឆបគ្នាជាមួយ Variant <c_sharp_variant_compatible_types>`។

.. code-block:: csharp

    [Export]
    public Vector3[] Vectors { get; set; }

    [Export]
    public NodePath[] NodePaths { get; set; }

តម្លៃលំនាំដើមនៃ C# arrays គឺ null។ តម្លៃលំនាំដើមផ្សេងទៀតអាចត្រូវបានបញ្ជាក់៖

.. code-block:: csharp

    [Export]
    public Vector3[] Vectors { get; set; } =
    [
        new Vector3(1, 2, 3),
        new Vector3(3, 2, 1),
    ];

ការកំណត់អថេរដែលបាននាំចេញពីស្គ្រីប tool
---------------------------------------

នៅពេលផ្លាស់ប្តូរតម្លៃនៃអថេរដែលបាននាំចេញពីស្គ្រីបនៅក្នុង
:ref:`doc_gdscript_tool_mode` តម្លៃនៅក្នុង inspector នឹងមិនត្រូវបានធ្វើបច្ចុប្បន្នភាព
ដោយស្វ័យប្រវត្តិទេ។ ដើម្បីធ្វើបច្ចុប្បន្នភាពវា សូមហៅ
:ref:`NotifyPropertyListChanged() <class_Object_method_notify_property_list_changed>`
បន្ទាប់ពីកំណត់តម្លៃនៃអថេរដែលបាននាំចេញ។

ការនាំចេញកម្រិតខ្ពស់ (Advanced exports)
---------------------------------------

មិនមែនគ្រប់ប្រភេទនៃការនាំចេញអាចត្រូវបានផ្តល់ជូននៅកម្រិតភាសាខ្លួនឯងនោះទេ ដើម្បី
ជៀសវាងភាពស្មុគស្មាញនៃការរចនាដែលមិនចាំបាច់។ ខាងក្រោមនេះពណ៌នាអំពី
មុខងារនាំចេញទូទៅមួយចំនួនដែលអាចត្រូវបានអនុវត្តជាមួយ API កម្រិតទាប។

មុនពេលអានបន្ត អ្នកគួរតែស្វែងយល់ឱ្យច្បាស់អំពីរបៀបដែលលក្ខណៈសម្បត្តិត្រូវបាន
ដោះស្រាយ និងរបៀបដែលពួកវាអាចត្រូវបានកែសម្រួលតាមបំណងជាមួយនឹងវិធីសាស្ត្រ
:ref:`_Set() <class_Object_private_method__set>`,
:ref:`_Get() <class_Object_private_method__get>`, និង
:ref:`_GetPropertyList() <class_Object_private_method__get_property_list>` ដូចបាន
ពិពណ៌នានៅក្នុង :ref:`doc_accessing_data_or_logic_from_object`។

.. seealso:: សម្រាប់ការភ្ជាប់លក្ខណៈសម្បត្តិដោយប្រើវិធីសាស្ត្រខាងលើនៅក្នុង C++ សូមមើល
             :ref:`doc_binding_properties_using_set_get_property_list`។

.. warning:: ស្គ្រីបត្រូវតែដំណើរការនៅក្នុងទម្រង់ ``tool`` ដើម្បីឱ្យវិធីសាស្ត្រខាងលើ
             អាចដំណើរការពីខាងក្នុងកម្មវិធីកែសម្រួលបាន។
