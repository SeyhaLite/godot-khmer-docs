.. _doc_core_types:

ប្រភេទទិន្នន័យស្នូល (Core types)
=================================

Godot មានសំណុំដ៏សម្បូរបែបនៃថ្នាក់ និង templates ដែលបង្កើតជាស្នូល (core) របស់វា
ហើយអ្វីៗគ្រប់យ៉ាងត្រូវបានបង្កើតឡើងនៅលើពួកវា។

ឯកសារយោងនេះនឹងព្យាយាមរាយបញ្ជីពួកវាតាមលំដាប់លំដោយ ដើម្បីឱ្យងាយស្រួលយល់
ជាងមុន។

ការបែងចែកអង្គចងចាំ (Allocating memory)
--------------------------------------

Godot មានវិធីសាស្ត្រជាច្រើនសម្រាប់ធានាសុវត្ថិភាពអង្គចងចាំ និងតាមដានការប្រើប្រាស់អង្គចងចាំ។
ដោយសារហេតុផលនេះ ការហៅបណ្ណាល័យ C និង C++ ធម្មតា
មិនគួរត្រូវបានប្រើប្រាស់ឡើយ។ ផ្ទុយទៅវិញ ការជំនួសមួយចំនួនត្រូវបានផ្តល់ជូន។

សម្រាប់ការបែងចែកអង្គចងចាំបែប C, Godot ផ្តល់ម៉ាក្រូមួយចំនួន៖

.. code-block:: cpp

    memalloc(size)
    memrealloc(pointer)
    memfree(pointer)

ទាំងនេះគឺសមមូលទៅនឹង ``malloc()``, ``realloc()`` និង ``free()`` ធម្មតា
នៃបណ្ណាល័យស្តង់ដារ C។

សម្រាប់ការបែងចែកអង្គចងចាំបែប C++ ម៉ាក្រូពិសេសត្រូវបានផ្តល់ជូន៖

.. code-block:: cpp

    memnew(Class)
    memnew(Class(args))
    memdelete(instance)

    memnew_arr(Class, amount)
    memdelete_arr(pointer_to_array)

ទាំងនេះគឺសមមូលទៅនឹង ``new``, ``delete``, ``new[]`` និង ``delete[]``
រៀងគ្នា។

``memnew``/``memdelete`` ក៏ប្រើបច្ចេកទេស C++ តិចតួចដើម្បីហៅអនុគមន៍ post-init
និង pre-release ដោយស្វ័យប្រវត្តិផងដែរ។ ឧទាហរណ៍ វិធីនេះត្រូវបានប្រើដើម្បីជូនដំណឹងដល់ Objects ភ្លាមៗបន្ទាប់ពី
ពួកវាត្រូវបានបង្កើត និងភ្លាមៗមុនពេលពួកវាត្រូវបានលុប។

-  `core/os/memory.h <https://github.com/godotengine/godot/blob/master/core/os/memory.h>`__

Containers
----------

Godot ផ្តល់នូវសំណុំ containers ផ្ទាល់ខ្លួន ដែលមានន័យថា STL containers ដូចជា ``std::string``
និង ``std::vector`` ជាទូទៅមិនត្រូវបានប្រើនៅក្នុងកូដប្រភពទេ។ សូមមើល :ref:`doc_faq_why_not_stl` សម្រាប់ព័ត៌មានបន្ថែម។

រូបតំណាង 📜 បង្ហាញថាប្រភេទទិន្នន័យនោះគឺជាផ្នែកមួយនៃ :ref:`Variant <doc_variant_class>`។ នេះ
មានន័យថាវាអាចត្រូវបានប្រើជាប៉ារ៉ាម៉ែត្រ ឬតម្លៃត្រឡប់នៃវិធីសាស្ត្រដែលបានបង្ហាញទៅ scripting API។

+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| ប្រភេទទិន្នន័យ Godot  | ប្រភេទ C++ STL ដែលជិតបំផុត | កំណត់ចំណាំ                                                                                       |
+=======================+============================+==================================================================================================+
| |string| 📜            | ``std::string``            | **ប្រើប្រភេទនេះជាប្រភេទខ្សែអក្សរ "លំនាំដើម"។** ``String`` ប្រើការអ៊ិនកូដ UTF-32                  |
|                       |                            | ដើម្បីសម្រួលការដំណើរការ ដោយសារទំហំតួអក្សរថេររបស់វា។                                              |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |vector|              | ``std::vector``            | **ប្រើប្រភេទនេះជាប្រភេទ vector "លំនាំដើម"។** ប្រើ copy-on-write (COW) semantics។                 |
|                       |                            | នេះមានន័យថាជាទូទៅវាយឺតជាង ប៉ុន្តែអាចត្រូវបានចម្លងស្ទើរតែមិនអស់ធនធាន។                             |
|                       |                            | ប្រើ ``LocalVector`` ជំនួសវិញ នៅពេលមិនត្រូវការ COW និងពេលល្បឿនសំខាន់។                            |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |hash_set|            | ``std::unordered_set``     | **ប្រើប្រភេទនេះជាប្រភេទ set "លំនាំដើម"។**                                                        |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |a_hash_map|          | ``std::unordered_map``     | **ប្រើប្រភេទនេះជាប្រភេទ map "លំនាំដើម"។** មិនរក្សាលំដាប់នៃការបញ្ចូលទេ។                           |
|                       |                            | ចំណាំថា pointers ចូលទៅក្នុង map ក៏ដូចជា iterators មិនមានស្ថិរភាពក្រោមការកែប្រែទេ។                |
|                       |                            | ប្រសិនបើត្រូវការលក្ខណៈទាំងនេះ សូមប្រើ ``HashMap`` ជំនួសវិញ។                                      |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |string_name| 📜       | ``std::string``            | ប្រើ string interning សម្រាប់ការប្រៀបធៀបរហ័ស។ ប្រើសម្រាប់ខ្សែអក្សរ static                        |
|                       |                            | ដែលត្រូវបានយោងញឹកញាប់ និងប្រើនៅកន្លែងជាច្រើននៅក្នុងម៉ាស៊ីនហ្គេម។                                 |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |char_string|,        | ``std::u8string``          | ស្រដៀងនឹង ``String`` ដែលប្រើ ``char`` និង ``char16_t`` រៀងគ្នា។                                  |
| |char16_string|       | ``std::u16string``         | ទាំងនេះគឺជា aliases នៃ ``CharStringT<T>``; ``wchar_t`` និងប្រភេទផ្សេងទៀតក៏ត្រូវបានគាំទ្រដែរ។     |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |local_vector|        | ``std::vector``            | ជិតស្និទ្ធនឹង ``std::vector`` ក្នុង semantics មិនប្រើ copy-on-write (COW) ដូច្នេះវា              |
|                       |                            | លឿនជាង ``Vector``។ គួរប្រើវាជំនួស ``Vector`` នៅពេលមិនចាំបាច់ចម្លងវាដោយចំណាយតិច។                  |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |array| 📜             | ``std::vector``            | តម្លៃអាចជាប្រភេទ Variant ណាមួយ។ មិនមាន static typing ត្រូវបានកំណត់ទេ។                            |
|                       |                            | ប្រើ shared reference counting ស្រដៀងនឹង ``std::shared_ptr``។                                    |
|                       |                            | ប្រើ Vector<Variant> នៅខាងក្នុង។                                                                 |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |typed_array| 📜       | ``std::vector``            | ថ្នាក់រងរបស់ ``Array`` ប៉ុន្តែមាន static typing សម្រាប់ធាតុរបស់វា។                               |
|                       |                            | កុំច្រឡំជាមួយ ``Packed*Array`` ដែលនៅខាងក្នុងជា ``Vector``។                                       |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |packed_array| 📜      | ``std::vector``            | Alias នៃ ``Vector`` ឧ. ``PackedColorArray = Vector<Color>``។                                     |
|                       |                            | មានតែបញ្ជីកំណត់នៃប្រភេទ packed array ប៉ុណ្ណោះដែលមាន                                              |
|                       |                            | (ប្រើ ``TypedArray`` បើមិនដូច្នោះទេ)។                                                            |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |list|                | ``std::list``              | ប្រភេទ Linked list។ ជាទូទៅយឺតជាងប្រភេទ array/vector ផ្សេងទៀត។ គួរប្រើ                            |
|                       |                            | ប្រភេទផ្សេងទៀតនៅក្នុងកូដថ្មី លើកលែងតែការប្រើ ``List`` ជៀសវាងការបម្លែងប្រភេទ។                     |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |fixed_vector|        | ``std::array``             | Vector ដែលមានសមត្ថភាពថេរ (ស្រដៀងនឹង ``boost::container::static_vector``)។                        |
|                       |                            | ប្រភេទ container នេះមានប្រសិទ្ធភាពជាងប្រភេទ vector ផ្សេងទៀត ព្រោះវា                              |
|                       |                            | មិនធ្វើការបែងចែកអង្គចងចាំ heap allocations ទេ។                                                   |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |span|                | ``std::span``              | តំណាងឱ្យការចូលប្រើបានតែអានទៅកាន់ contiguous array ដោយមិនចាំបាច់ចម្លងទិន្នន័យណាមួយឡើយ។            |
|                       |                            | ចំណាំថា ``Span`` ត្រូវបានរចនាឡើងជា API ដែលមានដំណើរការខ្ពស់៖ វាមិនធ្វើការ                         |
|                       |                            | ពិនិត្យភាពត្រឹមត្រូវនៃប៉ារ៉ាម៉ែត្រដូចដែលអ្នកធ្លាប់ប្រើជាមួយ Godot containers ផ្សេងទៀតទេ។         |
|                       |                            | ប្រើដោយប្រុងប្រយ័ត្ន។ ``Span`` អាចបង្កើតពី containers ដូច array ភាគច្រើន (ឧ. ``vector.span()``)។ |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |rb_set|              | ``std::set``               | ប្រើ `red-black tree <https://en.wikipedia.org/wiki/Red-black_tree>`__                           |
|                       |                            | សម្រាប់ការចូលប្រើលឿនជាងមុន។                                                                      |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |v_set|               | ``std::flat_set``          | ប្រើ copy-on-write (COW) semantics។                                                              |
|                       |                            | នេះមានន័យថាជាទូទៅវាយឺតជាង ប៉ុន្តែអាចត្រូវបានចម្លងស្ទើរតែមិនអស់ធនធាន។                             |
|                       |                            | អត្ថប្រយោជន៍នៃដំណើរការរបស់ ``VSet`` មិនទាន់ត្រូវបានបញ្ជាក់ច្បាស់ទេ ដូច្នេះគួរប្រើប្រភេទផ្សេង។    |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |hash_map|            | ``std::unordered_map``     | ប្រភេទ map ដែលរឹងមាំប៉ុន្តែយឺត។ រក្សាលំដាប់នៃការបញ្ចូល។                                          |
|                       |                            | Pointers ទៅកាន់ keys និង values ក៏ដូចជា iterators មានស្ថិរភាពក្រោមការកែប្រែ។                     |
|                       |                            | ប្រើប្រភេទ map នេះនៅពេលត្រូវការលក្ខណៈណាមួយក្នុងចំណោមទាំងនេះ។ ប្រើ ``AHashMap``                   |
|                       |                            | បើមិនដូច្នោះទេ។                                                                                  |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |rb_map|              | ``std::map``               | ប្រភេទ Map ដែលប្រើ                                                                               |
|                       |                            | `red-black tree <https://en.wikipedia.org/wiki/Red-black_tree>`__ ដើម្បីស្វែងរក keys។            |
|                       |                            | អត្ថប្រយោជន៍នៃដំណើរការរបស់ ``RBMap`` មិនទាន់ត្រូវបានបញ្ជាក់ច្បាស់ទេ ដូច្នេះគួរប្រើប្រភេទផ្សេង។   |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |dictionary| 📜        | ``std::unordered_map``     | Keys និង values អាចជាប្រភេទ Variant ណាមួយ។ មិនមាន static typing ត្រូវបានកំណត់ទេ។                 |
|                       |                            | ប្រើ shared reference counting ស្រដៀងនឹង ``std::shared_ptr``។                                    |
|                       |                            | រក្សាលំដាប់នៃការបញ្ចូល។ ប្រើ ``HashMap<Variant>`` នៅខាងក្នុង។                                    |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |typed_dictionary| 📜  | ``std::unordered_map``     | ថ្នាក់រងរបស់ ``Dictionary`` ប៉ុន្តែមាន static typing សម្រាប់ keys និង values របស់វា។             |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+
| |pair|                | ``std::pair``              | រក្សាទុកគូតែមួយ។ សូមមើល ``KeyValue`` នៅក្នុងឯកសារដូចគ្នា ដែលប្រើ keys បានតែអាន។                  |
+-----------------------+----------------------------+--------------------------------------------------------------------------------------------------+

.. |string| replace:: `String <https://github.com/godotengine/godot/blob/master/core/string/ustring.h>`__
.. |vector| replace:: `Vector <https://github.com/godotengine/godot/blob/master/core/templates/vector.h>`__
.. |hash_set| replace:: `HashSet <https://github.com/godotengine/godot/blob/master/core/templates/hash_set.h>`__
.. |hash_map| replace:: `HashMap <https://github.com/godotengine/godot/blob/master/core/templates/hash_map.h>`__
.. |string_name| replace:: `StringName <https://github.com/godotengine/godot/blob/master/core/string/string_name.h>`__
.. |char_string| replace:: `CharString <https://github.com/godotengine/godot/blob/master/core/string/ustring.h>`__
.. |char16_string| replace:: `Char16String <https://github.com/godotengine/godot/blob/master/core/string/ustring.h>`__
.. |local_vector| replace:: `LocalVector <https://github.com/godotengine/godot/blob/master/core/templates/local_vector.h>`__
.. |array| replace:: `Array <https://github.com/godotengine/godot/blob/master/core/variant/array.h>`__
.. |typed_array| replace:: `TypedArray <https://github.com/godotengine/godot/blob/master/core/variant/typed_array.h>`__
.. |packed_array| replace:: `Packed*Array <https://github.com/godotengine/godot/blob/master/core/variant/variant.h>`__
.. |list| replace:: `List <https://github.com/godotengine/godot/blob/master/core/templates/list.h>`__
.. |fixed_vector| replace:: `FixedVector <https://github.com/godotengine/godot/blob/master/core/templates/fixed_vector.h>`__
.. |span| replace:: `Span <https://github.com/godotengine/godot/blob/master/core/templates/span.h>`__
.. |rb_set| replace:: `RBSet <https://github.com/godotengine/godot/blob/master/core/templates/rb_set.h>`__
.. |v_set| replace:: `VSet <https://github.com/godotengine/godot/blob/master/core/templates/vset.h>`__
.. |a_hash_map| replace:: `AHashMap <https://github.com/godotengine/godot/blob/master/core/templates/a_hash_map.h>`__
.. |rb_map| replace:: `RBMap <https://github.com/godotengine/godot/blob/master/core/templates/rb_map.h>`__
.. |dictionary| replace:: `Dictionary <https://github.com/godotengine/godot/blob/master/core/variant/dictionary.h>`__
.. |typed_dictionary| replace:: `TypedDictionary <https://github.com/godotengine/godot/blob/master/core/variant/typed_dictionary.h>`__
.. |pair| replace:: `Pair <https://github.com/godotengine/godot/blob/master/core/templates/pair.h>`__

សុវត្ថិភាពនៃការផ្លាស់ទីទីតាំង (Relocation safety)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Containers របស់ Godot សន្មតថាធាតុរបស់ពួកវាគឺ `trivially relocatable <https://open-std.org/JTC1/SC22/WG21/docs/papers/2020/p1144r5.html>`__។

នេះមានន័យថា ប្រសិនបើអ្នករក្សាទុកប្រភេទទិន្នន័យនៅក្នុងវាដែលមាន pointers ទៅកាន់ខ្លួនឯង ឬបើមិនដូច្នោះទេ
`not trivially relocatable <https://open-std.org/JTC1/SC22/WG21/docs/papers/2020/p1144r5.html#non-trivial-samples>`__,
Godot អាចនឹងគាំង (crash)។ ចំណាំថាការរក្សាទុក **pointers ទៅកាន់** objects ដែលមិនមែនជា trivially relocatable ដូចជាថ្នាក់រង Object មួយចំនួន
គឺគ្មានបញ្ហា និងត្រូវបានគាំទ្រ។

មូលហេតុដែលសន្មត trivial relocatability គឺថាវាអនុញ្ញាតឱ្យយើងប្រើប្រាស់បច្ចេកទេសបង្កើនប្រសិទ្ធភាពសំខាន់ៗ ដូចជា
ការផ្លាស់ទីទីតាំងដោយ ``memcpy`` ឬ ``realloc``។

`GH-100509 <https://github.com/godotengine/godot/issues/100509>`__ តាមដានការសម្រេចចិត្តនេះ។

.. _doc_core_concurrency_types:

Multithreading / Concurrency
----------------------------

.. seealso::

    អ្នកអាចស្វែងរកព័ត៌មានបន្ថែមអំពីយុទ្ធសាស្ត្រ multithreading នៅ :ref:`doc_using_multiple_threads`។

គ្មាន container ណាមួយរបស់ Godot មានសុវត្ថិភាពសម្រាប់ thread (thread-safe) នោះទេ។ នៅពេលអ្នករំពឹងថា threads ច្រើននឹងចូលប្រើពួកវា
អ្នកត្រូវតែប្រើការការពារ multithread។

ចំណាំថាប្រភេទមួយចំនួនដែលបានរាយនៅទីនេះក៏មានតាមរយៈ bindings ផងដែរ ប៉ុន្តែប្រភេទ binding ត្រូវបានរុំដោយ
:ref:`class_RefCounted` (រកឃើញនៅក្នុង namespace ``CoreBind::``)។ គួរប្រើ primitives ដែលបានរាយនៅទីនេះនៅពេលអាចធ្វើទៅបាន
សម្រាប់ហេតុផលប្រសិទ្ធភាព។

+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| ប្រភេទទិន្នន័យ Godot  | ប្រភេទ C++ STL ដែលជិតបំផុត   | កំណត់ចំណាំ                                                                            |
+=======================+==============================+=======================================================================================+
| |mutex|               | ``std::recursive_mutex``     | ប្រភេទ Recursive mutex។ ប្រើ ``MutexLock lock(mutex)`` ដើម្បីចាក់សោវា។                |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |binary_mutex|        | ``std::mutex``               | ប្រភេទ Non-recursive mutex។ ប្រើ ``MutexLock lock(mutex)`` ដើម្បីចាក់សោវា។            |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |rw_lock|             | ``std::shared_mutex``        | ប្រភេទ Read-write aware mutex។ ប្រើ ``RWLockRead lock(mutex)`` ឬ                      |
|                       |                              | ``RWLockWrite lock(mutex)`` ដើម្បីចាក់សោវា។                                           |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |safe_binary_mutex|   | ``std::mutex``               | ប្រភេទ Recursive mutex ដែលអាចប្រើជាមួយ ``ConditionVariable``។                         |
|                       |                              | ប្រើ ``MutexLock lock(mutex)`` ដើម្បីចាក់សោវា។                                        |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |condition_variable|  | ``std::condition_variable``  | ប្រភេទ Condition variable ប្រើជាមួយ ``SafeBinaryMutex``។                              |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |semaphore|           | ``std::counting_semaphore``  | ប្រភេទ Counting semaphore។                                                            |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |safe_numeric|        | ``std::atomic``              | ប្រភេទ Templated atomic រចនាឡើងសម្រាប់លេខ។                                            |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |safe_flag|           | ``std::atomic_bool``         | ប្រភេទ Bool atomic។                                                                   |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+
| |safe_ref_count|      | ``std::atomic``              | ប្រភេទ Atomic រចនាឡើងសម្រាប់ការរាប់ reference។ នឹងបដិសេធមិនបង្កើន                     |
|                       |                              | ចំនួន reference ទេ ប្រសិនបើវាជា 0។                                                    |
+-----------------------+------------------------------+---------------------------------------------------------------------------------------+

.. |mutex| replace:: `Mutex <https://github.com/godotengine/godot/blob/master/core/os/mutex.h>`__
.. |binary_mutex| replace:: `BinaryMutex <https://github.com/godotengine/godot/blob/master/core/os/mutex.h>`__
.. |rw_lock| replace:: `RWLock <https://github.com/godotengine/godot/blob/master/core/os/rw_lock.h>`__
.. |safe_binary_mutex| replace:: `SafeBinaryMutex <https://github.com/godotengine/godot/blob/master/core/os/safe_binary_mutex.h>`__
.. |condition_variable| replace:: `ConditionVariable <https://github.com/godotengine/godot/blob/master/core/os/condition_variable.h>`__
.. |semaphore| replace:: `Semaphore <https://github.com/godotengine/godot/blob/master/core/os/semaphore.h>`__
.. |safe_numeric| replace:: `SafeNumeric <https://github.com/godotengine/godot/blob/master/core/templates/safe_refcount.h>`__
.. |safe_flag| replace:: `SafeFlag <https://github.com/godotengine/godot/blob/master/core/templates/safe_refcount.h>`__
.. |safe_ref_count| replace:: `SafeRefCount <https://github.com/godotengine/godot/blob/master/core/templates/safe_refcount.h>`__

ប្រភេទគណិតវិទ្យា (Math types)
-----------------------------

មានប្រភេទគណិតវិទ្យាលីនេអ៊ែរ (linear math types) ជាច្រើននៅក្នុងថត ``core/math``៖

-  `core/math <https://github.com/godotengine/godot/tree/master/core/math>`__

NodePath
--------

នេះគឺជាប្រភេទទិន្នន័យពិសេសដែលប្រើសម្រាប់រក្សាទុកផ្លូវ (paths) នៅក្នុង scene tree និង
យោងទៅពួកវាតាមរបៀបដែលបានបង្កើនប្រសិទ្ធភាព៖

-  `core/string/node_path.h <https://github.com/godotengine/godot/blob/master/core/string/node_path.h>`__

RID
---

RIDs គឺជា *Resource IDs*។ Servers ប្រើប្រាស់ទាំងនេះដើម្បីយោងទិន្នន័យដែលរក្សាទុកនៅក្នុង
ពួកវា។ RIDs គឺ opaque ដែលមានន័យថាទិន្នន័យដែលពួកវាយោងមិនអាច
ចូលប្រើដោយផ្ទាល់បានទេ។ RIDs គឺមានតែមួយគត់ សូម្បីតែសម្រាប់ប្រភេទផ្សេងគ្នានៃ
ទិន្នន័យដែលបានយោងក៏ដោយ៖

-  `core/templates/rid.h <https://github.com/godotengine/godot/blob/master/core/templates/rid.h>`__
