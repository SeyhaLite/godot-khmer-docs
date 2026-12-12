.. _doc_c_sharp_collections:

C# collections
==============

បណ្ណាល័យថ្នាក់មូលដ្ឋាន .NET (base class library) មានប្រភេទ collection ជាច្រើនដែលអាច
ប្រើដើម្បីរក្សាទុក និងគ្រប់គ្រងទិន្នន័យ។ Godot ក៏ផ្តល់នូវប្រភេទ collection មួយចំនួនផងដែរ
ដែលត្រូវបានរួមបញ្ចូលយ៉ាងជិតស្និទ្ធជាមួយផ្នែកផ្សេងទៀតនៃម៉ាស៊ីនហ្គេម។

ជ្រើសរើស collection
-------------------

ភាពខុសគ្នាចម្បងរវាង `.NET collections <https://learn.microsoft.com/en-us/dotnet/standard/collections/>`_
និង Godot collections គឺថា .NET collections ត្រូវបានអនុវត្តនៅក្នុង C# ចំណែកឯ
Godot collections ត្រូវបានអនុវត្តនៅក្នុង C++ ហើយ Godot C# API គឺជា wrapper នៅលើវា
នេះគឺជាភាពខុសគ្នាដ៏សំខាន់ ព្រោះវាមានន័យថារាល់ប្រតិបត្តិការនៅលើ Godot collection
តម្រូវឱ្យមានការ marshal ដែលអាចចំណាយធនធានច្រើន ជាពិសេសនៅក្នុងរង្វិលជុំ (loop)។

ដោយសារផលប៉ះពាល់លើដំណើរការ ការប្រើប្រាស់ Godot collections ត្រូវបានណែនាំតែ
នៅពេលចាំបាច់បំផុតប៉ុណ្ណោះ (ដូចជាការធ្វើអន្តរកម្មជាមួយ Godot API)។ Godot យល់តែ
ប្រភេទ collection ផ្ទាល់ខ្លួនរបស់វាប៉ុណ្ណោះ ដូច្នេះវាចាំបាច់ត្រូវប្រើពួកវានៅពេលទាក់ទង
ជាមួយម៉ាស៊ីនហ្គេម។

ប្រសិនបើអ្នកមាន collection នៃធាតុដែលមិនចាំបាច់បញ្ជូនទៅ Godot API ទេ
ការប្រើ .NET collection នឹងមានដំណើរការល្អជាង។

.. tip::

    អ្នកក៏អាចបម្លែងរវាង .NET collections និង Godot collections ផងដែរ។
    Godot collections មាន constructors ពី generic .NET collection interfaces
    ដែលចម្លងធាតុរបស់ពួកវា ហើយ Godot collections អាចត្រូវបានប្រើជាមួយ
    វិធីសាស្ត្រ `LINQ <https://learn.microsoft.com/en-us/dotnet/standard/linq>`_
    ``ToList``, ``ToArray`` និង ``ToDictionary``។ ប៉ុន្តែត្រូវចងចាំថា ការបម្លែងនេះ
    តម្រូវឱ្យមានការ marshal ធាតុនីមួយៗនៅក្នុង collection ហើយចម្លងវាទៅ collection ថ្មី
    ដូច្នេះវាអាចចំណាយធនធានច្រើន។

ទោះជាយ៉ាងណាក៏ដោយ Godot collections ត្រូវបានធ្វើឱ្យប្រសើរដើម្បីព្យាយាមជៀសវាងការ
marshal ដែលមិនចាំបាច់ ដូច្នេះវិធីសាស្ត្រដូចជា ``Sort`` ឬ ``Reverse`` ត្រូវបានអនុវត្តជាមួយការហៅ
interop តែម្តង ហើយមិនចាំបាច់ marshal ធាតុនីមួយៗនោះទេ។ សូមប្រុងប្រយ័ត្នចំពោះ generic APIs
ដែលទទួលយក collection interfaces ដូចជា `LINQ <https://learn.microsoft.com/en-us/dotnet/standard/linq>`_
ព្រោះរាល់វិធីសាស្ត្រតម្រូវឱ្យរត់កាត់ collection ហើយដូច្នេះវានឹង marshal
ធាតុនីមួយៗ។ គួរប្រើវិធីសាស្ត្រ instance របស់ Godot collections នៅពេលដែលអាចធ្វើទៅបាន។

ដើម្បីជ្រើសរើសប្រភេទ collection ណាមួយដែលត្រូវប្រើសម្រាប់ស្ថានភាពនីមួយៗ សូមពិចារណាសំណួរខាងក្រោម៖

* តើ collection របស់អ្នកត្រូវធ្វើអន្តរកម្មជាមួយម៉ាស៊ីនហ្គេម Godot ដែរឬទេ?
  (ឧទាហរណ៍៖ ប្រភេទនៃលក្ខណៈសម្បត្តិដែលបាននាំចេញ ការហៅវិធីសាស្ត្រ Godot)។

   * ប្រសិនបើបាទ/ចាស ដោយសារ Godot គាំទ្រតែ :ref:`c_sharp_variant_compatible_types` ប៉ុណ្ណោះ
     សូមប្រើ Godot collection។
   * ប្រសិនបើទេ សូមពិចារណា `ការជ្រើសរើស .NET collection ដែលសមស្រប <https://learn.microsoft.com/en-us/dotnet/standard/collections/selecting-a-collection-class>`_។

* តើអ្នកត្រូវការ Godot collection ដែលតំណាងឱ្យបញ្ជី ឬសំណុំទិន្នន័យតាមលំដាប់ដែរឬទេ?

   * Godot :ref:`arrays <doc_c_sharp_collections_array>` គឺស្រដៀងនឹង C# collection ``List<T>``។
   * Godot :ref:`packed arrays <doc_c_sharp_collections_packedarray>` គឺជា arrays ដែលសន្សំសំចៃអង្គចងចាំជាង
     នៅក្នុង C# សូមប្រើប្រភេទមួយក្នុងចំណោមប្រភេទ ``System.Array`` ដែលគាំទ្រ។

* តើអ្នកត្រូវការ Godot collection ដែលផ្គូផ្គងសំណុំនៃ keys ទៅនឹងសំណុំនៃ values ដែរឬទេ?

   * Godot :ref:`dictionaries <doc_c_sharp_collections_dictionary>` រក្សាទុកគូនៃ keys និង values
     ហើយអនុញ្ញាតឱ្យចូលប្រើតម្លៃបានយ៉ាងងាយស្រួលតាមរយៈ key ដែលពាក់ព័ន្ធរបស់វា។

Godot collections
-----------------

.. _doc_c_sharp_collections_packedarray:

PackedArray
~~~~~~~~~~~

Godot packed arrays ត្រូវបានអនុវត្តជា array នៃប្រភេទជាក់លាក់មួយ ដែលអនុញ្ញាតឱ្យវា
រៀបចំបានណែនជាងមុន ព្រោះធាតុនីមួយៗមានទំហំនៃប្រភេទជាក់លាក់នោះ មិនមែន ``Variant`` ទេ។

នៅក្នុង C#, packed arrays ត្រូវបានជំនួសដោយ ``System.Array``៖

======================  ==============================================================
GDScript                C#
======================  ==============================================================
``PackedByteArray``     ``byte[]``
``PackedInt32Array``    ``int[]``
``PackedInt64Array``    ``long[]``
``PackedFloat32Array``  ``float[]``
``PackedFloat64Array``  ``double[]``
``PackedStringArray``   ``string[]``
``PackedVector2Array``  ``Vector2[]``
``PackedVector3Array``  ``Vector3[]``
``PackedVector4Array``  ``Vector4[]``
``PackedColorArray``    ``Color[]``
======================  ==============================================================

C# arrays ផ្សេងទៀតមិនត្រូវបានគាំទ្រដោយ Godot C# API ទេ ដោយសារសមមូលនៃ packed array
មិនមាន។ សូមមើលបញ្ជីនៃ :ref:`c_sharp_variant_compatible_types`។

.. _doc_c_sharp_collections_array:

Array
~~~~~

Godot arrays ត្រូវបានអនុវត្តជា array នៃ ``Variant`` ហើយអាចផ្ទុកធាតុជាច្រើន
នៃប្រភេទណាមួយ។ នៅក្នុង C#, ប្រភេទសមមូលគឺ ``Godot.Collections.Array``។

ប្រភេទ generic ``Godot.Collections.Array<T>`` អនុញ្ញាតឱ្យដាក់កម្រិតប្រភេទធាតុទៅជា
:ref:`ប្រភេទដែលឆបគ្នាជាមួយ Variant <c_sharp_variant_compatible_types>`។

``Godot.Collections.Array`` ដែលគ្មានប្រភេទកំណត់ អាចត្រូវបានបម្លែងទៅជា typed array ដោយប្រើ
constructor ``Godot.Collections.Array<T>(Godot.Collections.Array)``។

.. note::

    ទោះបីជាមានឈ្មោះបែបនេះក៏ដោយ Godot arrays គឺស្រដៀងនឹង C# collection
    ``List<T>`` ជាង ``System.Array``។ ទំហំរបស់ពួកវាមិនថេរទេ ហើយអាចពង្រីក
    ឬបង្រួមនៅពេលធាតុត្រូវបានបន្ថែម/ដកចេញពី collection។

បញ្ជីនៃវិធីសាស្ត្រ Array របស់ Godot និងសមមូលរបស់ពួកវានៅក្នុង C#៖

=======================  ==============================================================
GDScript                 C#
=======================  ==============================================================
all                      `System.Linq.Enumerable.All`_
any                      `System.Linq.Enumerable.Any`_
append                   Add
append_array             AddRange
assign                   Clear និង AddRange
back                     ``Array[^1]`` ឬ `System.Linq.Enumerable.Last`_ ឬ `System.Linq.Enumerable.LastOrDefault`_
bsearch                  BinarySearch
bsearch_custom           N/A
clear                    Clear
count                    `System.Linq.Enumerable.Count`_
duplicate                Duplicate
erase                    Remove
fill                     Fill
filter                   ប្រើ `System.Linq.Enumerable.Where`_
find                     IndexOf
front                    ``Array[0]`` ឬ `System.Linq.Enumerable.First`_ ឬ `System.Linq.Enumerable.FirstOrDefault`_
get_typed_builtin        N/A
get_typed_class_name     N/A
get_typed_script         N/A
has                      Contains
hash                     GD.Hash
insert                   Insert
is_empty                 ប្រើ ``Count == 0``
is_read_only             IsReadOnly
is_same_typed            N/A
is_typed                 N/A
make_read_only           MakeReadOnly
map                      `System.Linq.Enumerable.Select`_
max                      Max
min                      Min
pick_random              PickRandom (ពិចារណាប្រើ `System.Random`_)
pop_at                   ``Array[i]`` ជាមួយ ``RemoveAt(i)``
pop_back                 ``Array[^1]`` ជាមួយ ``RemoveAt(Count - 1)``
pop_front                ``Array[0]`` ជាមួយ ``RemoveAt(0)``
push_back                ``Insert(Count, item)``
push_front               ``Insert(0, item)``
reduce                   `System.Linq.Enumerable.Aggregate`_
remove_at                RemoveAt
resize                   Resize
reverse                  Reverse
rfind                    LastIndexOf
shuffle                  Shuffle
size                     Count
slice                    Slice
sort                     Sort
sort_custom              `System.Linq.Enumerable.OrderBy`_
operator !=              !RecursiveEqual
operator +               operator +
operator <               N/A
operator <=              N/A
operator ==              RecursiveEqual
operator >               N/A
operator >=              N/A
operator []              Array[int] indexer
=======================  ==============================================================

.. _System.Random: https://learn.microsoft.com/en-us/dotnet/api/system.random
.. _System.Linq.Enumerable.Aggregate: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.aggregate
.. _System.Linq.Enumerable.All: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.all
.. _System.Linq.Enumerable.Any: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.any
.. _System.Linq.Enumerable.Count: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.count
.. _System.Linq.Enumerable.First: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.first
.. _System.Linq.Enumerable.FirstOrDefault: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.firstordefault
.. _System.Linq.Enumerable.Last: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.last
.. _System.Linq.Enumerable.LastOrDefault: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.lastordefault
.. _System.Linq.Enumerable.OrderBy: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.orderby
.. _System.Linq.Enumerable.Select: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.select
.. _System.Linq.Enumerable.Where: https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.where

.. _doc_c_sharp_collections_dictionary:

Dictionary
~~~~~~~~~~

Godot dictionaries ត្រូវបានអនុវត្តជា dictionary ដែលមាន keys និង values ជា ``Variant``។
នៅក្នុង C#, ប្រភេទសមមូលគឺ ``Godot.Collections.Dictionary``។

ប្រភេទ generic ``Godot.Collections.Dictionary<TKey, TValue>`` អនុញ្ញាតឱ្យដាក់កម្រិតប្រភេទ key
និង value ទៅជា :ref:`ប្រភេទដែលឆបគ្នាជាមួយ Variant <c_sharp_variant_compatible_types>`។

``Godot.Collections.Dictionary`` ដែលគ្មានប្រភេទកំណត់ អាចត្រូវបានបម្លែងទៅជា typed dictionary ដោយប្រើ
constructor ``Godot.Collections.Dictionary<TKey, TValue>(Godot.Collections.Dictionary)``។

.. tip::

    ប្រសិនបើអ្នកត្រូវការ dictionary ដែល key មានប្រភេទកំណត់ ប៉ុន្តែ value មិនមានទេ សូមប្រើ
    ``Variant`` ជាប៉ារ៉ាម៉ែត្រ generic ``TValue`` នៃ typed dictionary។

    .. code-block:: csharp

        // The keys must be string, but the values can be any Variant-compatible type.
        var dictionary = new Godot.Collections.Dictionary<string, Variant>();

បញ្ជីនៃវិធីសាស្ត្រ Dictionary របស់ Godot និងសមមូលរបស់ពួកវានៅក្នុង C#៖

=======================  ==============================================================
GDScript                 C#
=======================  ==============================================================
clear                    Clear
duplicate                Duplicate
erase                    Remove
find_key                 N/A
get                      Dictionary[Variant] indexer ឬ TryGetValue
has                      ContainsKey
has_all                  N/A
hash                     GD.Hash
is_empty                 ប្រើ ``Count == 0``
is_read_only             IsReadOnly
keys                     Keys
make_read_only           MakeReadOnly
merge                    Merge
size                     Count
values                   Values
operator !=              !RecursiveEqual
operator ==              RecursiveEqual
operator []              Dictionary[Variant] indexer, Add ឬ TryGetValue
=======================  ==============================================================
