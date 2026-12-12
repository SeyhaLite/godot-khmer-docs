.. _doc_c_sharp_variant:

C# Variant
==========

សម្រាប់ការពន្យល់លម្អិតអំពី Variant ជាទូទៅ សូមមើលទំព័រឯកសារ :ref:`Variant <class_Variant>`។

``Godot.Variant`` ត្រូវបានប្រើដើម្បីតំណាងឱ្យប្រភេទ :ref:`Variant <class_Variant>` ដើមរបស់ Godot។ ប្រភេទ
:ref:`Variant-compatible <c_sharp_variant_compatible_types>` ណាមួយអាចត្រូវបានបម្លែងពី/ទៅវាបាន។
យើងសូមណែនាំឱ្យជៀសវាងការប្រើ ``Godot.Variant`` លុះត្រាតែវាចាំបាច់ដើម្បីធ្វើអន្តរកម្មជាមួយ API របស់ម៉ាស៊ីនហ្គេមដែលគ្មានប្រភេទកំណត់ (untyped)។
ទាញយកអត្ថប្រយោជន៍ពីសុវត្ថិភាពប្រភេទទិន្នន័យ (type safety) របស់ C# នៅពេលដែលអាចធ្វើទៅបាន។

ការបម្លែងពីប្រភេទ C# ដែលឆបគ្នាជាមួយ Variant ទៅជា ``Godot.Variant`` អាចធ្វើបានដោយប្រើការបម្លែងដោយប្រយោល (implicit conversions)។
ក៏មានវិធីសាស្ត្រ overload ``CreateFrom`` និងវិធីសាស្ត្រ generic ``Variant.From<T>`` ផងដែរ។
មានតែវាក្យសម្ព័ន្ធប៉ុណ្ណោះដែលខុសគ្នា៖ ឥរិយាបថគឺដូចគ្នា។

.. code-block:: csharp

    int x = 42;
    Variant numberVariant = x;
    Variant helloVariant = "Hello, World!";

    Variant numberVariant2 = Variant.CreateFrom(x);
    Variant numberVariant3 = Variant.From(x);

ការបម្លែងដោយប្រយោលទៅជា ``Godot.Variant`` ធ្វើឱ្យការបញ្ជូន variant ជាអាគុយម៉ង់នៃវិធីសាស្ត្រមានភាពងាយស្រួលបំផុត។
ឧទាហរណ៍ អាគុយម៉ង់ទីបីនៃ :ref:`tween_property<class_Tween_method_tween_property>`
ដែលបញ្ជាក់ពណ៌ចុងក្រោយនៃ tween គឺជា ``Godot.Variant``។

.. code-block:: csharp

    Tween tween = CreateTween();
    tween.TweenProperty(GetNode("Sprite"), "modulate", Colors.Red, 1.0f);

ការបម្លែងពី ``Godot.Variant`` ទៅជាប្រភេទ C# អាចធ្វើបានដោយប្រើការបម្លែងដោយផ្ទាល់ (explicit conversions)។ ក៏មាន
វិធីសាស្ត្រ ``Variant.As{TYPE}`` និងវិធីសាស្ត្រ generic ``Variant.As<T>`` ផងដែរ។ វិធីទាំងអស់នេះមានឥរិយាបថ
ដូចគ្នា។

.. code-block:: csharp

    int number = (int)numberVariant;
    string hello = (string)helloVariant;

    int number2 = numberVariant.As<int>();
    int number3 = numberVariant.AsInt32();

.. note::

    វិធីសាស្ត្រ ``Variant.As{TYPE}`` ជាធម្មតាត្រូវបានដាក់ឈ្មោះតាមប្រភេទ C# (``Int32``) មិនមែនពាក្យគន្លឹះ C#
    (``int``) នោះទេ។

ប្រសិនបើប្រភេទ Variant មិនត្រូវគ្នានឹងប្រភេទគោលដៅដែលត្រូវបម្លែងទេ ផលវិបាកអាចប្រែប្រួលអាស្រ័យលើ
តម្លៃប្រភព និងតម្លៃគោលដៅ។

- ការបម្លែងអាចពិនិត្យមើលតម្លៃ ហើយត្រឡប់មកវិញនូវតម្លៃស្រដៀងគ្នា ប៉ុន្តែអាចមិនរំពឹងទុកនៃ
  ប្រភេទគោលដៅ។ ឧទាហរណ៍ ខ្សែអក្សរ ``"42a"`` អាចត្រូវបានបម្លែងទៅជាចំនួនគត់ ``42``។
- តម្លៃលំនាំដើម (default value) នៃប្រភេទគោលដៅអាចត្រូវបានត្រឡប់មកវិញ។
- array ទទេមួយអាចត្រូវបានត្រឡប់មកវិញ។
- exception មួយអាចត្រូវបានបោះចេញ។

ការបម្លែងទៅជាប្រភេទដែលត្រឹមត្រូវជួយជៀសវាងឥរិយាបថស្មុគស្មាញ និងគួរតែត្រូវបានផ្តល់អាទិភាព។

លក្ខណៈសម្បត្តិ ``Variant.Obj`` ត្រឡប់មកវិញនូវ ``object`` របស់ C# ដែលមានតម្លៃត្រឹមត្រូវសម្រាប់ variant ណាមួយ។ នេះ
អាចមានប្រយោជន៍នៅពេលដែលប្រភេទនៃ Variant មិនត្រូវបានស្គាល់ទាល់តែសោះ។ ទោះជាយ៉ាងណាក៏ដោយ នៅពេលដែលអាចធ្វើទៅបាន សូមជ្រើសរើស
ការបម្លែងដែលជាក់លាក់ជាងនេះ។ ``Variant.Obj`` វាយតម្លៃ ``switch`` នៅលើ ``Variant.VariantType`` ហើយវាអាច
មិនចាំបាច់នោះទេ។ ម្យ៉ាងទៀត ប្រសិនបើលទ្ធផលជា value type វានឹងត្រូវបាន boxed។

ឧទាហរណ៍ ប្រសិនបើលទ្ធភាពដែល ``Variant.As<MyNode>()`` បោះ invalid cast exception មិនអាច
ទទួលយកបានទេ សូមពិចារណាប្រើ type pattern ``Variant.As<GodotObject>() is MyNode n`` ជំនួសវិញ។

.. note::

    ដោយសារប្រភេទ Variant នៅក្នុង C# គឺជា struct វាមិនអាចជា null បានទេ។ ដើម្បីបង្កើត Variant ដែល "null"
    សូមប្រើពាក្យគន្លឹះ ``default`` ឬ constructor គ្មានប៉ារ៉ាម៉ែត្រ ``Godot.Variant``។

.. _c_sharp_variant_compatible_types:

ប្រភេទដែលឆបគ្នាជាមួយ Variant (Variant-compatible types)
--------------------------------------------------------

ប្រភេទដែលឆបគ្នាជាមួយ Variant អាចត្រូវបានបម្លែងទៅ និងមកពី ``Godot.Variant``។
ប្រភេទ C# ទាំងនេះឆបគ្នាជាមួយ Variant៖

* គ្រប់ `ប្រភេទតម្លៃដែលភ្ជាប់មកជាមួយ (built-in value types) <https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/built-in-types-table>`_
  លើកលែងតែ ``decimal``, ``nint`` និង ``nuint``។
* ``string``។
* ថ្នាក់ដែលកើតចេញពី :ref:`GodotObject <class_Object>`។
* ប្រភេទ Collections ដែលបានកំណត់នៅក្នុង namespace ``Godot.Collections``។

បញ្ជីពេញលេញនៃប្រភេទ Variant និងប្រភេទ C# សមមូលរបស់ពួកវា៖

=======================  ======================================================================
Variant.Type             ប្រភេទ C#
=======================  ======================================================================
``Nil``                  ``null`` (មិនមែនជាប្រភេទទេ)
``Bool``                 ``bool``
``Int``                  ``long`` (Godot រក្សាទុកចំនួនគត់ 64-bit នៅក្នុង Variant)
``Float``                ``double`` (Godot រក្សាទុកទសភាគ 64-bit នៅក្នុង Variant)
``String``               ``string``
``Vector2``              ``Godot.Vector2``
``Vector2I``             ``Godot.Vector2I``
``Rect2``                ``Godot.Rect2``
``Rect2I``               ``Godot.Rect2I``
``Vector3``              ``Godot.Vector3``
``Vector3I``             ``Godot.Vector3I``
``Transform2D``          ``Godot.Transform2D``
``Vector4``              ``Godot.Vector4``
``Vector4I``             ``Godot.Vector4I``
``Plane``                ``Godot.Plane``
``Quaternion``           ``Godot.Quaternion``
``Aabb``                 ``Godot.Aabb``
``Basis``                ``Godot.Basis``
``Transform3D``          ``Godot.Transform3D``
``Projection``           ``Godot.Projection``
``Color``                ``Godot.Color``
``StringName``           ``Godot.StringName``
``NodePath``             ``Godot.NodePath``
``Rid``                  ``Godot.Rid``
``Object``               ``Godot.GodotObject`` ឬប្រភេទណាមួយដែលកើតចេញពីវា។
``Callable``             ``Godot.Callable``
``Signal``               ``Godot.Signal``
``Dictionary``           ``Godot.Collections.Dictionary``
``Array``                ``Godot.Collections.Array``
``PackedByteArray``      ``byte[]``
``PackedInt32Array``     ``int[]``
``PackedInt64Array``     ``long[]``
``PackedFloat32Array``   ``float[]``
``PackedFloat64Array``   ``double[]``
``PackedStringArray``    ``string[]``
``PackedVector2Array``   ``Godot.Vector2[]``
``PackedVector3Array``   ``Godot.Vector3[]``
``PackedVector4Array``   ``Godot.Vector4[]``
``PackedColorArray``     ``Godot.Color[]``
=======================  ======================================================================

.. warning::

    Godot ប្រើចំនួនគត់ និងទសភាគ 64-bit នៅក្នុង Variant។ ប្រភេទចំនួនគត់ និងទសភាគដែលតូចជាងនេះ
    ដូចជា ``int``, ``short`` និង ``float`` ត្រូវបានគាំទ្រដោយសារពួកវាអាចដាក់ចូលទៅក្នុង
    ប្រភេទធំជាងបាន។ សូមប្រុងប្រយ័ត្នថា នៅពេលការបម្លែងត្រូវបានអនុវត្ត ការប្រើប្រាស់ប្រភេទ
    ខុសនឹងបណ្តាលឱ្យបាត់បង់ភាពជាក់លាក់ (precision loss)។

.. warning::

    Enums ត្រូវបានគាំទ្រដោយ ``Godot.Variant`` ដោយសារប្រភេទមូលដ្ឋានរបស់ពួកវាគឺជាប្រភេទចំនួនគត់
    ដែលឆបគ្នាទាំងអស់។ ទោះជាយ៉ាងណាក៏ដោយ ការបម្លែងដោយប្រយោលមិនមានទេ enums ត្រូវតែ
    បម្លែងដោយដៃទៅជាប្រភេទចំនួនគត់មូលដ្ឋានរបស់ពួកវាមុនពេលពួកវាអាចបម្លែងទៅ/មកពី
    ``Godot.Variant`` ឬប្រើវិធីសាស្ត្រ generic ``Variant.As<T>`` និង ``Variant.From<T>``
    ដើម្បីបម្លែងពួកវា។

    .. code-block:: csharp

        enum MyEnum { A, B, C }

        Variant variant1 = (int)MyEnum.A;
        MyEnum enum1 = (MyEnum)(int)variant1;

        Variant variant2 = Variant.From(MyEnum.A);
        MyEnum enum2 = variant2.As<MyEnum>();

ការប្រើប្រាស់ Variant នៅក្នុងបរិបទ generic
------------------------------------------

នៅពេលប្រើ generics អ្នកប្រហែលជាចាប់អារម្មណ៍ក្នុងការដាក់កម្រិតប្រភេទ generic ``T`` ឱ្យទៅជា
ប្រភេទមួយក្នុងចំណោមប្រភេទដែលឆបគ្នាជាមួយ Variant ប៉ុណ្ណោះ។ នេះអាចសម្រេចបានដោយប្រើ attribute
``[MustBeVariant]``។

.. code-block:: csharp

    public void MethodThatOnlySupportsVariants<[MustBeVariant] T>(T onlyVariant)
    {
        // Do something with the Variant-compatible value.
    }

រួមបញ្ចូលគ្នាជាមួយ ``Variant.From<T>`` generic អនុញ្ញាតឱ្យអ្នកទទួលបាន instance នៃ ``Godot.Variant``
ពី instance នៃប្រភេទ ``T`` generic។ បន្ទាប់មកវាអាចត្រូវបានប្រើនៅក្នុង API ណាមួយដែលគាំទ្រតែ
struct ``Godot.Variant`` ប៉ុណ្ណោះ។

.. code-block:: csharp

    public void Method1<[MustBeVariant] T>(T variantCompatible)
    {
        Variant variant = Variant.From(variantCompatible);
        Method2(variant);
    }

    public void Method2(Variant variant)
    {
        // Do something with variant.
    }

ដើម្បីហៅវិធីសាស្ត្រដែលមានប៉ារ៉ាម៉ែត្រ generic ដែលបានកំណត់ជាមួយ attribute ``[MustBeVariant]``
តម្លៃត្រូវតែជាប្រភេទដែលឆបគ្នាជាមួយ Variant ឬជាប្រភេទ ``T`` generic ដែលបានកំណត់
ជាមួយ attribute ``[MustBeVariant]`` ផងដែរ។

.. code-block:: csharp

    public class ObjectDerivedClass : GodotObject { }

    public class NonObjectDerivedClass { }

    public void Main<[MustBeVariant] T1, T2>(T1 someGeneric1, T2 someGeneric2)
    {
        MyMethod(42); // Works because `int` is a Variant-compatible type.
        MyMethod(new ObjectDerivedClass()); // Works because any type that derives from `GodotObject` is a Variant-compatible type.
        MyMethod(new NonObjectDerivedClass()); // Does NOT work because the type is not Variant-compatible.
        MyMethod(someGeneric1); // Works because `T1` is annotated with the `[MustBeVariant]` attribute.
        MyMethod(someGeneric2); // Does NOT work because `T2` is NOT annotated with the `[MustBeVariant]` attribute.
    }

    public void MyMethod<[MustBeVariant] T>(T variant)
    {
        // Do something with variant.
    }
