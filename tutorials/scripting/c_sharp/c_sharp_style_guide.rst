.. _doc_c_sharp_styleguide:

មគ្គុទ្ទេសក៍រចនាប័ទ្ម C# (C# style guide)
==========================================

ការមានទម្លាប់សរសេរកូដដែលកំណត់ច្បាស់លាស់ និងស៊ីសង្វាក់គ្នាគឺជារឿងសំខាន់សម្រាប់គ្រប់គម្រោង ហើយ Godot
ក៏មិនមែនជាករណីលើកលែងចំពោះច្បាប់នេះដែរ។

ទំព័រនេះមានមគ្គុទ្ទេសក៍រចនាប័ទ្មសរសេរកូដ ដែលត្រូវបានអនុវត្តតាមដោយអ្នកអភិវឌ្ឍន៍ និងអ្នករួមចំណែកដល់ Godot
ផ្ទាល់។ ដូច្នេះ វាត្រូវបានបម្រុងទុកជាចម្បងសម្រាប់អ្នកដែលចង់រួមចំណែកដល់គម្រោង ប៉ុន្តែដោយសារ
ទម្លាប់ និងគោលការណ៍ណែនាំដែលបានរៀបរាប់ក្នុងអត្ថបទនេះគឺជាអ្វីដែលត្រូវបានអនុម័តយ៉ាងទូលំទូលាយបំផុតដោយអ្នកប្រើប្រាស់
ភាសានេះ យើងលើកទឹកចិត្តឱ្យអ្នកធ្វើដូចគ្នាដែរ ជាពិសេសប្រសិនបើអ្នកមិនទាន់មានមគ្គុទ្ទេសក៍បែបនេះនៅឡើយ។

.. note:: អត្ថបទនេះមិនមែនជាមគ្គុទ្ទេសក៍ពេញលេញអំពីរបៀបអនុវត្តតាមទម្លាប់សរសេរកូដស្តង់ដារ
        ឬការអនុវត្តល្អបំផុតនោះទេ។ ប្រសិនបើអ្នកមិនប្រាកដអំពីចំណុចណាមួយដែលមិនបានគ្របដណ្តប់នៅទីនេះ
        សូមយោងទៅលើឯកសារដែលគ្រប់ជ្រុងជ្រោយជាងនេះ ដូចជា
        `C# Coding Conventions <https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/inside-a-program/coding-conventions>`_ ឬ
        `Framework Design Guidelines <https://docs.microsoft.com/en-us/dotnet/standard/design-guidelines/naming-guidelines>`_។

លក្ខណៈបច្ចេកទេសនៃភាសា (Language specification)
-------------------------------------------------

បច្ចុប្បន្ន Godot ប្រើប្រាស់ **C# កំណែ 14.0** នៅក្នុងម៉ាស៊ីនហ្គេម និងកូដប្រភពឧទាហរណ៍របស់ខ្លួន
ព្រោះនេះជាកំណែដែលគាំទ្រដោយ .NET 10.0 (តម្រូវការមូលដ្ឋានបច្ចុប្បន្ន)។
ដូច្នេះ មុនពេលយើងផ្លាស់ប្តូរទៅកំណែថ្មីជាងនេះ ត្រូវប្រុងប្រយ័ត្នដើម្បីជៀសវាងការលាយឡំ
មុខងារភាសាដែលមានតែនៅក្នុង C# 15.0 ឬថ្មីជាងនេះ។

សម្រាប់ព័ត៌មានលម្អិតអំពីមុខងារ C# នៅក្នុងកំណែផ្សេងៗ សូមមើល
`What's New in C# <https://docs.microsoft.com/en-us/dotnet/csharp/whats-new/>`_។

ការធ្វើទ្រង់ទ្រាយ (Formatting)
------------------------------

គោលការណ៍ណែនាំទូទៅ
~~~~~~~~~~~~~~~~~~~~

* ប្រើតួអក្សរ line feed (**LF**) ដើម្បីផ្តាច់បន្ទាត់ កុំប្រើ CRLF ឬ CR។
* ប្រើតួអក្សរ line feed មួយនៅចុងបញ្ចប់នៃឯកសារនីមួយៗ លើកលែងតែឯកសារ ``.csproj``។
* ប្រើការអ៊ិនកូដ **UTF-8** ដោយគ្មាន `byte order mark <https://en.wikipedia.org/wiki/Byte_order_mark>`_។
* ប្រើ **4 spaces** ជំនួសឱ្យ tabs សម្រាប់ការចូលបន្ទាត់ (indentation ដែលហៅថា "soft tabs")។
* ពិចារណាបំបែកបន្ទាត់ទៅជាច្រើនបន្ទាត់ ប្រសិនបើវាវែងជាង 100 តួអក្សរ។


ការផ្តាច់បន្ទាត់ និងបន្ទាត់ទទេ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សម្រាប់ច្បាប់ចូលបន្ទាត់ទូទៅ សូមអនុវត្តតាម `"Allman Style" <https://en.wikipedia.org/wiki/Indentation_style#Allman_style>`_
ដែលណែនាំឱ្យដាក់សញ្ញាដង្កៀបរមូលធំ (brace) ដែលភ្ជាប់ជាមួយឃ្លាបញ្ជា (control statement) នៅលើបន្ទាត់បន្ទាប់ ដោយចូលបន្ទាត់ទៅ
កម្រិតដូចគ្នា៖

.. code-block:: csharp

    // Use this style:
    if (x > 0)
    {
        DoSomething();
    }

    // NOT this:
    if (x > 0) {
        DoSomething();
    }

ទោះជាយ៉ាងណាក៏ដោយ អ្នកអាចជ្រើសរើសមិនផ្តាច់បន្ទាត់នៅខាងក្នុងដង្កៀប៖

* សម្រាប់ property accessors សាមញ្ញ។
* សម្រាប់ object, array, ឬ collection initializers សាមញ្ញ។
* សម្រាប់ការប្រកាស abstract auto property, indexer, ឬ event។

.. code-block:: csharp

    // You may put the brackets in a single line in following cases:
    public interface MyInterface
    {
        int MyProperty { get; set; }
    }

    public class MyClass : ParentClass
    {
        public int Value
        {
            get { return 0; }
            set
            {
                ArrayValue = new [] {value};
            }
        }
    }

បញ្ចូលបន្ទាត់ទទេមួយ៖

* បន្ទាប់ពីបញ្ជីនៃឃ្លា ``using``។
* រវាងការប្រកាស method, properties, និង inner type។
* នៅចុងបញ្ចប់នៃឯកសារនីមួយៗ។

ការប្រកាស Field និង constant អាចត្រូវបានដាក់ជាក្រុមជាមួយគ្នាតាមភាពពាក់ព័ន្ធ។ ក្នុងករណីនោះ សូមពិចារណា
បញ្ចូលបន្ទាត់ទទេមួយរវាងក្រុមនីមួយៗ ដើម្បីងាយស្រួលអាន។

ជៀសវាងការបញ្ចូលបន្ទាត់ទទេ៖

* បន្ទាប់ពី ``{`` ដែលជាដង្កៀបបើក។
* មុន ``}`` ដែលជាដង្កៀបបិទ។
* បន្ទាប់ពីប្លុកមតិយោបល់ (comment block) ឬមតិយោបល់មួយបន្ទាត់។
* ជាប់នឹងបន្ទាត់ទទេមួយទៀត។

.. code-block:: csharp

    using System;
    using Godot;
                                              // Blank line after `using` list.
    public class MyClass
    {                                         // No blank line after `{`.
        public enum MyEnum
        {
            Value,
            AnotherValue                      // No blank line before `}`.
        }
                                              // Blank line around inner types.
        public const int SomeConstant = 1;
        public const int AnotherConstant = 2;

        private Vector3 _x;                  // Related constants or fields can be
        private Vector3 _y;                  // grouped together.

        private float _width;
        private float _height;

        public int MyProperty { get; set; }
                                              // Blank line around properties.
        public void MyMethod()
        {
            // Some comment.
            AnotherMethod();                  // No blank line after a comment.
        }
                                              // Blank line around methods.
        public void AnotherMethod()
        {
        }
    }


ការប្រើប្រាស់ដកឃ្លា (Using spaces)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បញ្ចូលដកឃ្លាមួយ៖

* ជុំវិញប្រមាណវិធី binary និង ternary។
* រវាងដង្កៀបបើក និងពាក្យគន្លឹះ ``if``, ``for``, ``foreach``, ``catch``, ``while``, ``lock`` ឬ ``using``។
* មុន និងនៅខាងក្នុងប្លុក accessor មួយបន្ទាត់។
* រវាង accessors នៅក្នុងប្លុក accessor មួយបន្ទាត់។
* បន្ទាប់ពីសញ្ញាក្បៀស (comma) ដែលមិននៅចុងបន្ទាត់។
* បន្ទាប់ពីសញ្ញាចុចក្បៀស (semicolon) នៅក្នុងឃ្លា ``for``។
* បន្ទាប់ពីសញ្ញាចុចពីរ (colon) នៅក្នុងឃ្លា ``case`` មួយបន្ទាត់។
* ជុំវិញសញ្ញាចុចពីរនៅក្នុងការប្រកាសប្រភេទ (type declaration)។
* ជុំវិញព្រួញ lambda (lambda arrow)។
* បន្ទាប់ពីនិមិត្តសញ្ញាមតិយោបល់មួយបន្ទាត់ (``//``) និងមុនវា ប្រសិនបើប្រើនៅចុងបន្ទាត់។
* បន្ទាប់ពីដង្កៀបបើក និងមុនដង្កៀបបិទនៅក្នុង initializer មួយបន្ទាត់។

កុំប្រើដកឃ្លា៖

* បន្ទាប់ពីដង្កៀប type cast។

ឧទាហរណ៍ខាងក្រោមបង្ហាញពីការប្រើប្រាស់ដកឃ្លាត្រឹមត្រូវ ដោយយោងតាមទម្លាប់មួយចំនួនដែលបានរៀបរាប់ខាងលើ៖

.. code-block:: csharp

    public class MyClass<A, B> : Parent<A, B>
    {
        public float MyProperty { get; set; }

        public float AnotherProperty
        {
            get { return MyProperty; }
        }

        public void MyMethod()
        {
            int[] values = { 1, 2, 3, 4 };
            int sum = 0;

            // Single line comment.
            for (int i = 0; i < values.Length; i++)
            {
                switch (i)
                {
                    case 3: return;
                    default:
                        sum += i > 2 ? 0 : 1;
                        break;
                }
            }

            i += (int)MyProperty; // No space after a type cast.
        }
    }

ទម្លាប់ដាក់ឈ្មោះ (Naming conventions)
-------------------------------------

ប្រើ **PascalCase** សម្រាប់ namespaces, ឈ្មោះប្រភេទ និង member level identifiers ទាំងអស់ (ឧ. methods, properties,
constants, events) លើកលែងតែ private fields៖

.. code-block:: csharp

    namespace ExampleProject
    {
        public class PlayerCharacter
        {
            public const float DefaultSpeed = 10f;

            public float CurrentSpeed { get; set; }

            protected int HitPoints;

            private void CalculateWeaponDamage()
            {
            }
        }
    }

ប្រើ **camelCase** សម្រាប់ identifiers ផ្សេងទៀតទាំងអស់ (ឧ. អថេរមូលដ្ឋាន អាគុយម៉ង់វិធីសាស្ត្រ) ហើយប្រើ
សញ្ញាគូសបន្ទាត់ក្រោម (``_``) ជាបុព្វបទសម្រាប់ private fields (ប៉ុន្តែមិនមែនសម្រាប់ methods ឬ properties ដូចបានពន្យល់ខាងលើទេ)៖

.. code-block:: csharp

    private Vector3 _aimingAt; // Use an `_` prefix for private fields.

    private void Attack(float attackStrength)
    {
        Enemy targetFound = FindTarget(_aimingAt);

        targetFound?.Hit(attackStrength);
    }

មានករណីលើកលែងមួយចំពោះពាក្យកាត់ (acronyms) ដែលមានអក្សរពីរតួ ដូចជា ``UI`` ដែលគួរតែត្រូវបានសរសេរជា
អក្សរធំនៅកន្លែងដែលរំពឹងទុក PascalCase និងជាអក្សរតូចនៅកន្លែងផ្សេងទៀត។

ចំណាំថា ``id`` **មិនមែន** ជាពាក្យកាត់ទេ ដូច្នេះវាគួរត្រូវបានចាត់ទុកជា identifier ធម្មតា៖

.. code-block:: csharp

    public string Id { get; }

    public UIManager UI
    {
        get { return uiManager; }
    }

ជាទូទៅ វាមិនត្រូវបានលើកទឹកចិត្តឱ្យប្រើឈ្មោះប្រភេទជាបុព្វបទនៃ identifier ដូចជា ``string strText``
ឬ ``float fPower`` ជាដើមនោះទេ។ ទោះជាយ៉ាងណាក៏ដោយ មានករណីលើកលែងសម្រាប់ interfaces ដែល
**គួរតែ** មានអក្សរធំ ``I`` នៅពីមុខឈ្មោះរបស់ពួកវា ដូចជា ``IInventoryHolder`` ឬ ``IDamageable``។

ជាចុងក្រោយ សូមពិចារណាជ្រើសរើសឈ្មោះដែលពិពណ៌នាច្បាស់លាស់ និងកុំព្យាយាមបង្រួមវាខ្លីពេក ប្រសិនបើវាប៉ះពាល់ដល់
ភាពងាយស្រួលអាន។

ឧទាហរណ៍ ប្រសិនបើអ្នកចង់សរសេរកូដដើម្បីស្វែងរកសត្រូវដែលនៅជិត និងវាយប្រហារវាដោយអាវុធ សូមជ្រើសរើស៖

.. code-block:: csharp

    FindNearbyEnemy()?.Damage(weaponDamage);

ជាជាង៖

.. code-block:: csharp

    FindNode()?.Change(wpnDmg);

អថេរសមាជិក (Member variables)
-------------------------------

កុំប្រកាសអថេរសមាជិក ប្រសិនបើពួកវាត្រូវបានប្រើតែនៅក្នុងវិធីសាស្ត្រមួយប៉ុណ្ណោះ ព្រោះវា
ធ្វើឱ្យកូដពិបាកតាមដាន។ ផ្ទុយទៅវិញ សូមប្រកាសពួកវាជាអថេរមូលដ្ឋាន (local variables)
នៅក្នុងតួនៃវិធីសាស្ត្រ។

អថេរមូលដ្ឋាន (Local variables)
-------------------------------

ប្រកាសអថេរមូលដ្ឋានឱ្យជិតបំផុតតាមដែលអាចធ្វើបានទៅនឹងការប្រើប្រាស់ដំបូងរបស់ពួកវា។ នេះធ្វើឱ្យវា
ងាយស្រួលតាមដានកូដ ដោយមិនចាំបាច់រំកិលចុះឡើងច្រើនដើម្បីរកកន្លែងដែល
អថេរត្រូវបានប្រកាស។

អថេរមូលដ្ឋានដែលកំណត់ប្រភេទដោយប្រយោល (Implicitly typed local variables)
---------------------------------------------------------------------------

ពិចារណាប្រើការកំណត់ប្រភេទដោយប្រយោល (``var``) សម្រាប់ការប្រកាសអថេរមូលដ្ឋាន ប៉ុន្តែធ្វើដូច្នេះ
**លុះត្រាតែប្រភេទនោះច្បាស់លាស់** ពីផ្នែកខាងស្តាំនៃការកំណត់តម្លៃ (assignment)៖

.. code-block:: csharp

    // You can use `var` for these cases:

    var direction = new Vector2(1, 0);

    var value = (int)speed;

    var text = "Some value";

    for (var i = 0; i < 10; i++)
    {
    }

    // But not for these:

    var value = GetValue();

    var velocity = direction * 1.5;

    // It's generally a better idea to use explicit typing for numeric values, especially with
    // the existence of the `real_t` alias in Godot, which can either be double or float
    // depending on the build configuration.

    var value = 1.5;

ការពិចារណាផ្សេងទៀត (Other considerations)
-----------------------------------------

 * ប្រើ access modifiers ដោយផ្ទាល់។
 * ប្រើ properties ជំនួសឱ្យ non-private fields។
 * ប្រើ modifiers តាមលំដាប់នេះ៖
   ``public``/``protected``/``private``/``internal``/``virtual``/``override``/``abstract``/``new``/``static``/``readonly``។
 * ជៀសវាងការប្រើឈ្មោះពេញលេញ (fully-qualified names) ឬបុព្វបទ ``this.`` សម្រាប់ members នៅពេលមិនចាំបាច់។
 * លុបឃ្លា ``using`` ដែលមិនប្រើ និងដង្កៀបដែលមិនចាំបាច់។
 * ពិចារណាមិនដាក់តម្លៃដំបូងលំនាំដើមសម្រាប់ប្រភេទមួយ។
 * ពិចារណាប្រើ null-conditional operators ឬ type initializers ដើម្បីធ្វើឱ្យកូដកាន់តែខ្លី។
 * ប្រើ safe cast នៅពេលមានលទ្ធភាពដែលតម្លៃអាចជាប្រភេទផ្សេង និងប្រើ direct cast ក្នុងករណីផ្សេងទៀត។
