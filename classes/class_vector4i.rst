:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/doc/classes/Vector4i.xml ។

.. _class_Vector4i:

Vector4i
========

វ៉ិចទ័រ 4D ដែលប្រើកូអរដោនេចំនួនគត់។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

រចនាសម្ព័ន្ធ 4 ធាតុ ដែលអាចប្រើដើម្បីតំណាងឱ្យកូអរដោនេក្រឡាចត្រង្គ 4D ឬចំនួនគត់បួនតម្លៃផ្សេងទៀត។

វាប្រើកូអរដោនេចំនួនគត់ ដូច្នេះវាត្រូវបានពេញចិត្តជាង :ref:`Vector4<class_Vector4>` នៅពេលដែលត្រូវការភាពជាក់លាក់ពិតប្រាកដ។ សូមចំណាំថាតម្លៃត្រូវបានកំណត់ត្រឹម 32 ប៊ីត ហើយមិនដូច :ref:`Vector4<class_Vector4>` ទេ វាមិនអាចកំណត់រចនាសម្ព័ន្ធជាមួយជម្រើសបង្កើត engine (build option) បានឡើយ។ សូមប្រើ :ref:`int<class_int>` ឬ :ref:`PackedInt64Array<class_PackedInt64Array>` ប្រសិនបើត្រូវការតម្លៃ 64 ប៊ីត។

\ **ចំណាំ៖** នៅក្នុងបរិបទ boolean តម្លៃ Vector4i នឹងវាយតម្លៃទៅជា ``false`` ប្រសិនបើវាស្មើនឹង ``Vector4i(0, 0, 0, 0)``។ បើមិនដូច្នោះទេ Vector4i នឹងវាយតម្លៃទៅជា ``true`` ជានិច្ច។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +-----------------------+-------------------------------------+-------+
   | :ref:`int<class_int>` | :ref:`w<class_Vector4i_property_w>` | ``0`` |
   +-----------------------+-------------------------------------+-------+
   | :ref:`int<class_int>` | :ref:`x<class_Vector4i_property_x>` | ``0`` |
   +-----------------------+-------------------------------------+-------+
   | :ref:`int<class_int>` | :ref:`y<class_Vector4i_property_y>` | ``0`` |
   +-----------------------+-------------------------------------+-------+
   | :ref:`int<class_int>` | :ref:`z<class_Vector4i_property_z>` | ``0`` |
   +-----------------------+-------------------------------------+-------+

.. rst-class:: classref-reftable-group

ឧបករណ៍បង្កើត (Constructors)
----------------------------

.. table::
   :widths: auto

   +---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`Vector4i<class_Vector4i_constructor_Vector4i>`\ (\ )                                                                                                             |
   +---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`Vector4i<class_Vector4i_constructor_Vector4i>`\ (\ from\: :ref:`Vector4i<class_Vector4i>`\ )                                                                     |
   +---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`Vector4i<class_Vector4i_constructor_Vector4i>`\ (\ from\: :ref:`Vector4<class_Vector4>`\ )                                                                       |
   +---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`Vector4i<class_Vector4i_constructor_Vector4i>`\ (\ x\: :ref:`int<class_int>`, y\: :ref:`int<class_int>`, z\: :ref:`int<class_int>`, w\: :ref:`int<class_int>`\ ) |
   +---------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------+

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`abs<class_Vector4i_method_abs>`\ (\ ) |const|                                                                                   |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`clamp<class_Vector4i_method_clamp>`\ (\ min\: :ref:`Vector4i<class_Vector4i>`, max\: :ref:`Vector4i<class_Vector4i>`\ ) |const| |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`clampi<class_Vector4i_method_clampi>`\ (\ min\: :ref:`int<class_int>`, max\: :ref:`int<class_int>`\ ) |const|                   |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`           | :ref:`distance_squared_to<class_Vector4i_method_distance_squared_to>`\ (\ to\: :ref:`Vector4i<class_Vector4i>`\ ) |const|             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`float<class_float>`       | :ref:`distance_to<class_Vector4i_method_distance_to>`\ (\ to\: :ref:`Vector4i<class_Vector4i>`\ ) |const|                             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`float<class_float>`       | :ref:`length<class_Vector4i_method_length>`\ (\ ) |const|                                                                             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`           | :ref:`length_squared<class_Vector4i_method_length_squared>`\ (\ ) |const|                                                             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`max<class_Vector4i_method_max>`\ (\ with\: :ref:`Vector4i<class_Vector4i>`\ ) |const|                                           |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`           | :ref:`max_axis_index<class_Vector4i_method_max_axis_index>`\ (\ ) |const|                                                             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`maxi<class_Vector4i_method_maxi>`\ (\ with\: :ref:`int<class_int>`\ ) |const|                                                   |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`min<class_Vector4i_method_min>`\ (\ with\: :ref:`Vector4i<class_Vector4i>`\ ) |const|                                           |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`           | :ref:`min_axis_index<class_Vector4i_method_min_axis_index>`\ (\ ) |const|                                                             |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`mini<class_Vector4i_method_mini>`\ (\ with\: :ref:`int<class_int>`\ ) |const|                                                   |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`sign<class_Vector4i_method_sign>`\ (\ ) |const|                                                                                 |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`snapped<class_Vector4i_method_snapped>`\ (\ step\: :ref:`Vector4i<class_Vector4i>`\ ) |const|                                   |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`snappedi<class_Vector4i_method_snappedi>`\ (\ step\: :ref:`int<class_int>`\ ) |const|                                           |
   +---------------------------------+---------------------------------------------------------------------------------------------------------------------------------------+

.. rst-class:: classref-reftable-group

ប្រមាណវិធី
----------

.. table::
   :widths: auto

   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator !=<class_Vector4i_operator_neq_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )  |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator %<class_Vector4i_operator_mod_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator %<class_Vector4i_operator_mod_int>`\ (\ right\: :ref:`int<class_int>`\ )                  |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator *<class_Vector4i_operator_mul_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4<class_Vector4>`   | :ref:`operator *<class_Vector4i_operator_mul_float>`\ (\ right\: :ref:`float<class_float>`\ )            |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator *<class_Vector4i_operator_mul_int>`\ (\ right\: :ref:`int<class_int>`\ )                  |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator +<class_Vector4i_operator_sum_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator -<class_Vector4i_operator_dif_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator /<class_Vector4i_operator_div_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4<class_Vector4>`   | :ref:`operator /<class_Vector4i_operator_div_float>`\ (\ right\: :ref:`float<class_float>`\ )            |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator /<class_Vector4i_operator_div_int>`\ (\ right\: :ref:`int<class_int>`\ )                  |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator \<<class_Vector4i_operator_lt_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator \<=<class_Vector4i_operator_lte_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator ==<class_Vector4i_operator_eq_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )   |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator ><class_Vector4i_operator_gt_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )    |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`         | :ref:`operator >=<class_Vector4i_operator_gte_Vector4i>`\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ )  |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`int<class_int>`           | :ref:`operator []<class_Vector4i_operator_idx_int>`\ (\ index\: :ref:`int<class_int>`\ )                 |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator unary+<class_Vector4i_operator_unplus>`\ (\ )                                             |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+
   | :ref:`Vector4i<class_Vector4i>` | :ref:`operator unary-<class_Vector4i_operator_unminus>`\ (\ )                                            |
   +---------------------------------+----------------------------------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_Vector4i_Axis:

.. rst-class:: classref-enumeration

enum **Axis**: :ref:`🔗<enum_Vector4i_Axis>`

.. _class_Vector4i_constant_AXIS_X:

.. rst-class:: classref-enumeration-constant

:ref:`Axis<enum_Vector4i_Axis>` **AXIS_X** = ``0``

តម្លៃរាប់សម្រាប់អ័ក្ស X។ ត្រូវបានត្រឡប់ដោយ :ref:`max_axis_index()<class_Vector4i_method_max_axis_index>` និង :ref:`min_axis_index()<class_Vector4i_method_min_axis_index>`។

.. _class_Vector4i_constant_AXIS_Y:

.. rst-class:: classref-enumeration-constant

:ref:`Axis<enum_Vector4i_Axis>` **AXIS_Y** = ``1``

តម្លៃរាប់សម្រាប់អ័ក្ស Y។ ត្រូវបានត្រឡប់ដោយ :ref:`max_axis_index()<class_Vector4i_method_max_axis_index>` និង :ref:`min_axis_index()<class_Vector4i_method_min_axis_index>`។

.. _class_Vector4i_constant_AXIS_Z:

.. rst-class:: classref-enumeration-constant

:ref:`Axis<enum_Vector4i_Axis>` **AXIS_Z** = ``2``

តម្លៃរាប់សម្រាប់អ័ក្ស Z។ ត្រូវបានត្រឡប់ដោយ :ref:`max_axis_index()<class_Vector4i_method_max_axis_index>` និង :ref:`min_axis_index()<class_Vector4i_method_min_axis_index>`។

.. _class_Vector4i_constant_AXIS_W:

.. rst-class:: classref-enumeration-constant

:ref:`Axis<enum_Vector4i_Axis>` **AXIS_W** = ``3``

តម្លៃរាប់សម្រាប់អ័ក្ស W។ ត្រូវបានត្រឡប់ដោយ :ref:`max_axis_index()<class_Vector4i_method_max_axis_index>` និង :ref:`min_axis_index()<class_Vector4i_method_min_axis_index>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ថេរ
---

.. _class_Vector4i_constant_ZERO:

.. rst-class:: classref-constant

**ZERO** = ``Vector4i(0, 0, 0, 0)`` :ref:`🔗<class_Vector4i_constant_ZERO>`

វ៉ិចទ័រសូន្យ ជាវ៉ិចទ័រដែលមានសមាសធាតុទាំងអស់កំណត់ទៅជា ``0``។

.. _class_Vector4i_constant_ONE:

.. rst-class:: classref-constant

**ONE** = ``Vector4i(1, 1, 1, 1)`` :ref:`🔗<class_Vector4i_constant_ONE>`

វ៉ិចទ័រមួយ ជាវ៉ិចទ័រដែលមានសមាសធាតុទាំងអស់កំណត់ទៅជា ``1``។

.. _class_Vector4i_constant_MIN:

.. rst-class:: classref-constant

**MIN** = ``Vector4i(-2147483648, -2147483648, -2147483648, -2147483648)`` :ref:`🔗<class_Vector4i_constant_MIN>`

វ៉ិចទ័រអប្បបរមា ជាវ៉ិចទ័រដែលមានសមាសធាតុទាំងអស់ស្មើនឹង ``INT32_MIN``។ អាចប្រើជាតម្លៃសមមូលចំនួនគត់អវិជ្ជមាននៃ :ref:`Vector4.INF<class_Vector4_constant_INF>`។

.. _class_Vector4i_constant_MAX:

.. rst-class:: classref-constant

**MAX** = ``Vector4i(2147483647, 2147483647, 2147483647, 2147483647)`` :ref:`🔗<class_Vector4i_constant_MAX>`

វ៉ិចទ័រអតិបរមា ជាវ៉ិចទ័រដែលមានសមាសធាតុទាំងអស់ស្មើនឹង ``INT32_MAX``។ អាចប្រើជាតម្លៃសមមូលចំនួនគត់នៃ :ref:`Vector4.INF<class_Vector4_constant_INF>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_Vector4i_property_w:

.. rst-class:: classref-property

:ref:`int<class_int>` **w** = ``0`` :ref:`🔗<class_Vector4i_property_w>`

សមាសធាតុ W របស់វ៉ិចទ័រ។ ក៏អាចចូលប្រើបានដោយប្រើទីតាំងសន្ទស្សន៍ ``[3]`` ផងដែរ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_property_x:

.. rst-class:: classref-property

:ref:`int<class_int>` **x** = ``0`` :ref:`🔗<class_Vector4i_property_x>`

សមាសធាតុ X របស់វ៉ិចទ័រ។ ក៏អាចចូលប្រើបានដោយប្រើទីតាំងសន្ទស្សន៍ ``[0]`` ផងដែរ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_property_y:

.. rst-class:: classref-property

:ref:`int<class_int>` **y** = ``0`` :ref:`🔗<class_Vector4i_property_y>`

សមាសធាតុ Y របស់វ៉ិចទ័រ។ ក៏អាចចូលប្រើបានដោយប្រើទីតាំងសន្ទស្សន៍ ``[1]`` ផងដែរ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_property_z:

.. rst-class:: classref-property

:ref:`int<class_int>` **z** = ``0`` :ref:`🔗<class_Vector4i_property_z>`

សមាសធាតុ Z របស់វ៉ិចទ័រ។ ក៏អាចចូលប្រើបានដោយប្រើទីតាំងសន្ទស្សន៍ ``[2]`` ផងដែរ។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាឧបករណ៍បង្កើត
-------------------------

.. _class_Vector4i_constructor_Vector4i:

.. rst-class:: classref-constructor

:ref:`Vector4i<class_Vector4i>` **Vector4i**\ (\ ) :ref:`🔗<class_Vector4i_constructor_Vector4i>`

បង្កើត **Vector4i** ដែលបានចាប់ផ្តើមតាមលំនាំដើម ដោយសមាសធាតុទាំងអស់កំណត់ទៅជា ``0``។

.. rst-class:: classref-item-separator

----

.. rst-class:: classref-constructor

:ref:`Vector4i<class_Vector4i>` **Vector4i**\ (\ from\: :ref:`Vector4i<class_Vector4i>`\ )

បង្កើត **Vector4i** ជាច្បាប់ចម្លងនៃ **Vector4i** ដែលបានផ្តល់។

.. rst-class:: classref-item-separator

----

.. rst-class:: classref-constructor

:ref:`Vector4i<class_Vector4i>` **Vector4i**\ (\ from\: :ref:`Vector4<class_Vector4>`\ )

បង្កើត **Vector4i** ថ្មីពី :ref:`Vector4<class_Vector4>` ដែលបានផ្តល់ ដោយកាត់ផ្តាច់ផ្នែកទសភាគនៃសមាសធាតុ (បង្គត់ទៅរកសូន្យ)។ សម្រាប់ឥរិយាបថផ្សេង សូមពិចារណាបញ្ជូនលទ្ធផលនៃ :ref:`Vector4.ceil()<class_Vector4_method_ceil>`, :ref:`Vector4.floor()<class_Vector4_method_floor>` ឬ :ref:`Vector4.round()<class_Vector4_method_round>` ទៅកាន់ឧបករណ៍បង្កើតនេះជំនួសវិញ។

.. rst-class:: classref-item-separator

----

.. rst-class:: classref-constructor

:ref:`Vector4i<class_Vector4i>` **Vector4i**\ (\ x\: :ref:`int<class_int>`, y\: :ref:`int<class_int>`, z\: :ref:`int<class_int>`, w\: :ref:`int<class_int>`\ )

ត្រឡប់ **Vector4i** ដែលមានសមាសធាតុដែលបានផ្តល់។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_Vector4i_method_abs:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **abs**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_abs>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលមានសមាសធាតុទាំងអស់ជាតម្លៃដាច់ខាត (ពោលគឺវិជ្ជមាន)។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_clamp:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **clamp**\ (\ min\: :ref:`Vector4i<class_Vector4i>`, max\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_clamp>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលមានសមាសធាតុទាំងអស់ត្រូវបានកម្រិត (clamp) រវាងសមាសធាតុនៃ ``min`` និង ``max`` ដោយដំណើរការ :ref:`@GlobalScope.clamp()<class_@GlobalScope_method_clamp>` លើសមាសធាតុនីមួយៗ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_clampi:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **clampi**\ (\ min\: :ref:`int<class_int>`, max\: :ref:`int<class_int>`\ ) |const| :ref:`🔗<class_Vector4i_method_clampi>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលមានសមាសធាតុទាំងអស់ត្រូវបានកម្រិត (clamp) រវាង ``min`` និង ``max`` ដោយដំណើរការ :ref:`@GlobalScope.clamp()<class_@GlobalScope_method_clamp>` លើសមាសធាតុនីមួយៗ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_distance_squared_to:

.. rst-class:: classref-method

:ref:`int<class_int>` **distance_squared_to**\ (\ to\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_distance_squared_to>`

ត្រឡប់ការេនៃ `ចម្ងាយ Euclidean <https://en.wikipedia.org/wiki/Euclidean_distance>`__ រវាងវ៉ិចទ័រនេះ និង ``to``។

វិធីសាស្ត្រនេះដំណើរការលឿនជាង :ref:`distance_to()<class_Vector4i_method_distance_to>` ដូច្នេះគួរប្រើវាប្រសិនបើអ្នកត្រូវការប្រៀបធៀបវ៉ិចទ័រ ឬត្រូវការចម្ងាយលើកជាការេសម្រាប់រូបមន្តណាមួយ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_distance_to:

.. rst-class:: classref-method

:ref:`float<class_float>` **distance_to**\ (\ to\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_distance_to>`

ត្រឡប់ `ចម្ងាយ Euclidean <https://en.wikipedia.org/wiki/Euclidean_distance>`__ រវាងវ៉ិចទ័រនេះ និង ``to``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_length:

.. rst-class:: classref-method

:ref:`float<class_float>` **length**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_length>`

ត្រឡប់ប្រវែង (ទំហំ) នៃវ៉ិចទ័រនេះ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_length_squared:

.. rst-class:: classref-method

:ref:`int<class_int>` **length_squared**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_length_squared>`

ត្រឡប់ប្រវែងលើកជាការេ (ទំហំលើកជាការេ) នៃវ៉ិចទ័រនេះ។

វិធីសាស្ត្រនេះដំណើរការលឿនជាង :ref:`length()<class_Vector4i_method_length>` ដូច្នេះគួរប្រើវាប្រសិនបើអ្នកត្រូវការប្រៀបធៀបវ៉ិចទ័រ ឬត្រូវការចម្ងាយលើកជាការេសម្រាប់រូបមន្តណាមួយ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_max:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **max**\ (\ with\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_max>`

ត្រឡប់តម្លៃអតិបរមាតាមសមាសធាតុនៃវ៉ិចទ័រនេះ និង ``with`` ដែលសមមូលនឹង ``Vector4i(maxi(x, with.x), maxi(y, with.y), maxi(z, with.z), maxi(w, with.w))``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_max_axis_index:

.. rst-class:: classref-method

:ref:`int<class_int>` **max_axis_index**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_max_axis_index>`

ត្រឡប់អ័ក្សនៃតម្លៃខ្ពស់បំផុតរបស់វ៉ិចទ័រ។ សូមមើលថេរ ``AXIS_*``។ ប្រសិនបើសមាសធាតុទាំងអស់ស្មើគ្នា វិធីសាស្ត្រនេះត្រឡប់ :ref:`AXIS_X<class_Vector4i_constant_AXIS_X>`។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_maxi:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **maxi**\ (\ with\: :ref:`int<class_int>`\ ) |const| :ref:`🔗<class_Vector4i_method_maxi>`

ត្រឡប់តម្លៃអតិបរមាតាមសមាសធាតុនៃវ៉ិចទ័រនេះ និង ``with`` ដែលសមមូលនឹង ``Vector4i(maxi(x, with), maxi(y, with), maxi(z, with), maxi(w, with))``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_min:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **min**\ (\ with\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_min>`

ត្រឡប់តម្លៃអប្បបរមាតាមសមាសធាតុនៃវ៉ិចទ័រនេះ និង ``with`` ដែលសមមូលនឹង ``Vector4i(mini(x, with.x), mini(y, with.y), mini(z, with.z), mini(w, with.w))``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_min_axis_index:

.. rst-class:: classref-method

:ref:`int<class_int>` **min_axis_index**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_min_axis_index>`

ត្រឡប់អ័ក្សនៃតម្លៃទាបបំផុតរបស់វ៉ិចទ័រ។ សូមមើលថេរ ``AXIS_*``។ ប្រសិនបើសមាសធាតុទាំងអស់ស្មើគ្នា វិធីសាស្ត្រនេះត្រឡប់ :ref:`AXIS_W<class_Vector4i_constant_AXIS_W>`។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_mini:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **mini**\ (\ with\: :ref:`int<class_int>`\ ) |const| :ref:`🔗<class_Vector4i_method_mini>`

ត្រឡប់តម្លៃអប្បបរមាតាមសមាសធាតុនៃវ៉ិចទ័រនេះ និង ``with`` ដែលសមមូលនឹង ``Vector4i(mini(x, with), mini(y, with), mini(z, with), mini(w, with))``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_sign:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **sign**\ (\ ) |const| :ref:`🔗<class_Vector4i_method_sign>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលសមាសធាតុនីមួយៗកំណត់ទៅជា ``1`` ប្រសិនបើវាវិជ្ជមាន ``-1`` ប្រសិនបើវាអវិជ្ជមាន និង ``0`` ប្រសិនបើវាសូន្យ។ លទ្ធផលគឺដូចគ្នាបេះបិទនឹងការហៅ :ref:`@GlobalScope.sign()<class_@GlobalScope_method_sign>` លើសមាសធាតុនីមួយៗ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_snapped:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **snapped**\ (\ step\: :ref:`Vector4i<class_Vector4i>`\ ) |const| :ref:`🔗<class_Vector4i_method_snapped>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលសមាសធាតុនីមួយៗត្រូវបានតម្រឹម (snapped) ទៅនឹងពហុគុណជិតបំផុតនៃសមាសធាតុដែលត្រូវគ្នានៅក្នុង ``step``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_method_snappedi:

.. rst-class:: classref-method

:ref:`Vector4i<class_Vector4i>` **snappedi**\ (\ step\: :ref:`int<class_int>`\ ) |const| :ref:`🔗<class_Vector4i_method_snappedi>`

ត្រឡប់វ៉ិចទ័រថ្មីដែលសមាសធាតុនីមួយៗត្រូវបានតម្រឹម (snapped) ទៅនឹងពហុគុណជិតបំផុតនៃ ``step``។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាប្រមាណវិធី
---------------------

.. _class_Vector4i_operator_neq_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator !=**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_neq_Vector4i>`

ត្រឡប់ ``true`` ប្រសិនបើវ៉ិចទ័រមិនស្មើគ្នា។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_mod_Vector4i:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator %**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_mod_Vector4i>`

ទទួលបានសំណល់នៃសមាសធាតុនីមួយៗរបស់ **Vector4i** ជាមួយនឹងសមាសធាតុនៃ **Vector4i** ដែលបានផ្តល់។ ប្រមាណវិធីនេះប្រើការចែកកាត់ផ្តាច់ (truncated division) ដែលជារឿយៗមិនត្រូវបានចង់បានទេ ព្រោះវាមិនដំណើរការល្អជាមួយចំនួនអវិជ្ជមានឡើយ។ សូមពិចារណាប្រើ :ref:`@GlobalScope.posmod()<class_@GlobalScope_method_posmod>` ជំនួសវិញ ប្រសិនបើអ្នកចង់ដោះស្រាយចំនួនអវិជ្ជមាន។

::

    print(Vector4i(10, -20, 30, -40) % Vector4i(7, 8, 9, 10)) # បោះពុម្ព (3, -4, 3, 0)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_mod_int:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator %**\ (\ right\: :ref:`int<class_int>`\ ) :ref:`🔗<class_Vector4i_operator_mod_int>`

ទទួលបានសំណល់នៃសមាសធាតុនីមួយៗរបស់ **Vector4i** ជាមួយនឹង :ref:`int<class_int>` ដែលបានផ្តល់។ ប្រមាណវិធីនេះប្រើការចែកកាត់ផ្តាច់ (truncated division) ដែលជារឿយៗមិនត្រូវបានចង់បានទេ ព្រោះវាមិនដំណើរការល្អជាមួយចំនួនអវិជ្ជមានឡើយ។ សូមពិចារណាប្រើ :ref:`@GlobalScope.posmod()<class_@GlobalScope_method_posmod>` ជំនួសវិញ ប្រសិនបើអ្នកចង់ដោះស្រាយចំនួនអវិជ្ជមាន។

::

    print(Vector4i(10, -20, 30, -40) % 7) # បោះពុម្ព (3, -6, 2, -5)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_mul_Vector4i:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator ***\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_mul_Vector4i>`

គុណសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយសមាសធាតុនៃ **Vector4i** ដែលបានផ្តល់។

::

    print(Vector4i(10, 20, 30, 40) * Vector4i(3, 4, 5, 6)) # បោះពុម្ព (30, 80, 150, 240)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_mul_float:

.. rst-class:: classref-operator

:ref:`Vector4<class_Vector4>` **operator ***\ (\ right\: :ref:`float<class_float>`\ ) :ref:`🔗<class_Vector4i_operator_mul_float>`

គុណសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយ :ref:`float<class_float>` ដែលបានផ្តល់។

ត្រឡប់តម្លៃ Vector4 ដោយសារប្រមាណវិធីចំនួនទសភាគ។

::

    print(Vector4i(10, 20, 30, 40) * 2) # បោះពុម្ព (20.0, 40.0, 60.0, 80.0)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_mul_int:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator ***\ (\ right\: :ref:`int<class_int>`\ ) :ref:`🔗<class_Vector4i_operator_mul_int>`

គុណសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយ :ref:`int<class_int>` ដែលបានផ្តល់។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_sum_Vector4i:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator +**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_sum_Vector4i>`

បូកសមាសធាតុនីមួយៗរបស់ **Vector4i** ជាមួយសមាសធាតុនៃ **Vector4i** ដែលបានផ្តល់។

::

    print(Vector4i(10, 20, 30, 40) + Vector4i(3, 4, 5, 6)) # បោះពុម្ព (13, 24, 35, 46)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_dif_Vector4i:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator -**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_dif_Vector4i>`

ដកសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយសមាសធាតុនៃ **Vector4i** ដែលបានផ្តល់។

::

    print(Vector4i(10, 20, 30, 40) - Vector4i(3, 4, 5, 6)) # បោះពុម្ព (7, 16, 25, 34)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_div_Vector4i:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator /**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_div_Vector4i>`

ចែកសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយសមាសធាតុនៃ **Vector4i** ដែលបានផ្តល់។

::

    print(Vector4i(10, 20, 30, 40) / Vector4i(2, 5, 3, 4)) # បោះពុម្ព (5, 4, 10, 10)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_div_float:

.. rst-class:: classref-operator

:ref:`Vector4<class_Vector4>` **operator /**\ (\ right\: :ref:`float<class_float>`\ ) :ref:`🔗<class_Vector4i_operator_div_float>`

ចែកសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយ :ref:`float<class_float>` ដែលបានផ្តល់។

ត្រឡប់តម្លៃ Vector4 ដោយសារប្រមាណវិធីចំនួនទសភាគ។

::

    print(Vector4i(1, 2, 3, 4) / 2.5) # បោះពុម្ព (0.4, 0.8, 1.2, 1.6)

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_div_int:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator /**\ (\ right\: :ref:`int<class_int>`\ ) :ref:`🔗<class_Vector4i_operator_div_int>`

ចែកសមាសធាតុនីមួយៗរបស់ **Vector4i** ដោយ :ref:`int<class_int>` ដែលបានផ្តល់។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_lt_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator <**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_lt_Vector4i>`

ប្រៀបធៀបវ៉ិចទ័រ **Vector4i** ពីរ ដោយពិនិត្យមើលជាមុនថាតើតម្លៃ X នៃវ៉ិចទ័រខាងឆ្វេងតូចជាងតម្លៃ X នៃវ៉ិចទ័រ ``right`` ឬអត់។ ប្រសិនបើតម្លៃ X ស្មើគ្នាបេះបិទ នោះវានឹងធ្វើការពិនិត្យម្តងទៀតជាមួយតម្លៃ Y នៃវ៉ិចទ័រទាំងពីរ តម្លៃ Z នៃវ៉ិចទ័រទាំងពីរ និងបន្ទាប់មកជាមួយតម្លៃ W។ ប្រមាណវិធីនេះមានប្រយោជន៍សម្រាប់ការតម្រៀបវ៉ិចទ័រ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_lte_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator <=**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_lte_Vector4i>`

ប្រៀបធៀបវ៉ិចទ័រ **Vector4i** ពីរ ដោយពិនិត្យមើលជាមុនថាតើតម្លៃ X នៃវ៉ិចទ័រខាងឆ្វេងតូចជាង ឬស្មើតម្លៃ X នៃវ៉ិចទ័រ ``right`` ឬអត់។ ប្រសិនបើតម្លៃ X ស្មើគ្នាបេះបិទ នោះវានឹងធ្វើការពិនិត្យម្តងទៀតជាមួយតម្លៃ Y នៃវ៉ិចទ័រទាំងពីរ តម្លៃ Z នៃវ៉ិចទ័រទាំងពីរ និងបន្ទាប់មកជាមួយតម្លៃ W។ ប្រមាណវិធីនេះមានប្រយោជន៍សម្រាប់ការតម្រៀបវ៉ិចទ័រ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_eq_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator ==**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_eq_Vector4i>`

ត្រឡប់ ``true`` ប្រសិនបើវ៉ិចទ័រទាំងពីរស្មើគ្នាបេះបិទ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_gt_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator >**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_gt_Vector4i>`

ប្រៀបធៀបវ៉ិចទ័រ **Vector4i** ពីរ ដោយពិនិត្យមើលជាមុនថាតើតម្លៃ X នៃវ៉ិចទ័រខាងឆ្វេងធំជាងតម្លៃ X នៃវ៉ិចទ័រ ``right`` ឬអត់។ ប្រសិនបើតម្លៃ X ស្មើគ្នាបេះបិទ នោះវានឹងធ្វើការពិនិត្យម្តងទៀតជាមួយតម្លៃ Y នៃវ៉ិចទ័រទាំងពីរ តម្លៃ Z នៃវ៉ិចទ័រទាំងពីរ និងបន្ទាប់មកជាមួយតម្លៃ W។ ប្រមាណវិធីនេះមានប្រយោជន៍សម្រាប់ការតម្រៀបវ៉ិចទ័រ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_gte_Vector4i:

.. rst-class:: classref-operator

:ref:`bool<class_bool>` **operator >=**\ (\ right\: :ref:`Vector4i<class_Vector4i>`\ ) :ref:`🔗<class_Vector4i_operator_gte_Vector4i>`

ប្រៀបធៀបវ៉ិចទ័រ **Vector4i** ពីរ ដោយពិនិត្យមើលជាមុនថាតើតម្លៃ X នៃវ៉ិចទ័រខាងឆ្វេងធំជាង ឬស្មើតម្លៃ X នៃវ៉ិចទ័រ ``right`` ឬអត់។ ប្រសិនបើតម្លៃ X ស្មើគ្នាបេះបិទ នោះវានឹងធ្វើការពិនិត្យម្តងទៀតជាមួយតម្លៃ Y នៃវ៉ិចទ័រទាំងពីរ តម្លៃ Z នៃវ៉ិចទ័រទាំងពីរ និងបន្ទាប់មកជាមួយតម្លៃ W។ ប្រមាណវិធីនេះមានប្រយោជន៍សម្រាប់ការតម្រៀបវ៉ិចទ័រ។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_idx_int:

.. rst-class:: classref-operator

:ref:`int<class_int>` **operator []**\ (\ index\: :ref:`int<class_int>`\ ) :ref:`🔗<class_Vector4i_operator_idx_int>`

ចូលប្រើសមាសធាតុវ៉ិចទ័រដោយប្រើ ``index`` របស់ពួកវា។ ``v[0]`` សមមូលនឹង ``v.x``, ``v[1]`` សមមូលនឹង ``v.y``, ``v[2]`` សមមូលនឹង ``v.z`` និង ``v[3]`` សមមូលនឹង ``v.w``។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_unplus:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator unary+**\ (\ ) :ref:`🔗<class_Vector4i_operator_unplus>`

ត្រឡប់តម្លៃដូចគ្នានឹងពេលដែលគ្មានសញ្ញា ``+``។ Unary ``+`` មិនធ្វើអ្វីទេ ប៉ុន្តែពេលខ្លះវាអាចធ្វើឱ្យកូដរបស់អ្នកកាន់តែងាយស្រួលអាន។

.. rst-class:: classref-item-separator

----

.. _class_Vector4i_operator_unminus:

.. rst-class:: classref-operator

:ref:`Vector4i<class_Vector4i>` **operator unary-**\ (\ ) :ref:`🔗<class_Vector4i_operator_unminus>`

ត្រឡប់តម្លៃអវិជ្ជមាននៃ **Vector4i**។ នេះគឺដូចគ្នានឹងការសរសេរ ``Vector4i(-v.x, -v.y, -v.z, -v.w)``។ ប្រមាណវិធីនេះត្រឡប់ទិសដៅនៃវ៉ិចទ័រ ខណៈពេលដែលរក្សាទំហំដដែល។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
