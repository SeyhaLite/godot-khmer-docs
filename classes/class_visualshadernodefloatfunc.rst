:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeFloatFunc.xml ។

.. _class_VisualShaderNodeFloatFunc:

VisualShaderNodeFloatFunc
=========================

**បន្តមរតកពី៖** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

អនុគមន៍ចំនួនទសភាគស្កាលែរសម្រាប់ប្រើនៅក្នុងក្រាហ្វ visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ទទួលយកចំនួនទសភាគស្កាលែរ (\ ``x``) ទៅកាន់ច្រកបញ្ចូល ហើយបំប្លែងវាទៅតាម :ref:`function<class_VisualShaderNodeFloatFunc_property_function>`។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +----------------------------------------------------------+--------------------------------------------------------------------+--------+
   | :ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` | :ref:`function<class_VisualShaderNodeFloatFunc_property_function>` | ``13`` |
   +----------------------------------------------------------+--------------------------------------------------------------------+--------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_VisualShaderNodeFloatFunc_Function:

.. rst-class:: classref-enumeration

enum **Function**: :ref:`🔗<enum_VisualShaderNodeFloatFunc_Function>`

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_SIN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_SIN** = ``0``

ត្រឡប់ sine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``sin(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_COS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_COS** = ``1``

ត្រឡប់ cosine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``cos(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_TAN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_TAN** = ``2``

ត្រឡប់ tangent នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``tan(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ASIN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ASIN** = ``3``

ត្រឡប់ arc-sine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``asin(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ACOS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ACOS** = ``4``

ត្រឡប់ arc-cosine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``acos(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ATAN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ATAN** = ``5``

ត្រឡប់ arc-tangent នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``atan(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_SINH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_SINH** = ``6``

ត្រឡប់ hyperbolic sine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``sinh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_COSH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_COSH** = ``7``

ត្រឡប់ hyperbolic cosine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``cosh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_TANH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_TANH** = ``8``

ត្រឡប់ hyperbolic tangent នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``tanh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_LOG:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_LOG** = ``9``

ត្រឡប់លោការីតធម្មជាតិនៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``log(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_EXP:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_EXP** = ``10``

ត្រឡប់អិចស្ប៉ូណង់ស្យែលធម្មជាតិនៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``exp(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_SQRT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_SQRT** = ``11``

ត្រឡប់ឫសការេនៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``sqrt(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ABS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ABS** = ``12``

ត្រឡប់តម្លៃដាច់ខាតនៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``abs(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_SIGN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_SIGN** = ``13``

ទាញយកសញ្ញានៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``sign(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_FLOOR:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_FLOOR** = ``14``

រកចំនួនគត់ដែលជិតបំផុត ដែលតូចជាង ឬស្មើប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``floor(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ROUND:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ROUND** = ``15``

រកចំនួនគត់ដែលជិតបំផុតទៅនឹងប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``round(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_CEIL:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_CEIL** = ``16``

រកចំនួនគត់ដែលជិតបំផុត ដែលធំជាង ឬស្មើប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``ceil(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_FRACT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_FRACT** = ``17``

គណនាផ្នែកទសភាគនៃអាគុយម៉ង់។ ត្រូវបានបកប្រែទៅជា ``fract(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_SATURATE:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_SATURATE** = ``18``

កម្រិតតម្លៃ (clamp) រវាង ``0.0`` និង ``1.0`` ដោយប្រើ ``min(max(x, 0.0), 1.0)``។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_NEGATE:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_NEGATE** = ``19``

ដាក់សញ្ញាដកឱ្យ ``x`` ដោយប្រើ ``-(x)``។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ACOSH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ACOSH** = ``20``

ត្រឡប់ arc-hyperbolic-cosine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``acosh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ASINH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ASINH** = ``21``

ត្រឡប់ arc-hyperbolic-sine នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``asinh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ATANH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ATANH** = ``22``

ត្រឡប់ arc-hyperbolic-tangent នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``atanh(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_DEGREES:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_DEGREES** = ``23``

បំប្លែងបរិមាណពីរ៉ាដ្យង់ (radians) ទៅជាដឺក្រេ (degrees)។ ត្រូវបានបកប្រែទៅជា ``degrees(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_EXP2:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_EXP2** = ``24``

ត្រឡប់ 2 ស្វ័យគុណប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``exp2(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_INVERSE_SQRT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_INVERSE_SQRT** = ``25``

ត្រឡប់ចម្រាសនៃឫសការេនៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``inversesqrt(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_LOG2:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_LOG2** = ``26``

ត្រឡប់លោការីតគោល 2 នៃប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``log2(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_RADIANS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_RADIANS** = ``27``

បំប្លែងបរិមាណពីដឺក្រេ (degrees) ទៅជារ៉ាដ្យង់ (radians)។ ត្រូវបានបកប្រែទៅជា ``radians(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_RECIPROCAL:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_RECIPROCAL** = ``28``

រកតម្លៃចម្រាសនៃការចែក 1 នឹង ``x`` (ពោលគឺ ``1 / x``)។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ROUNDEVEN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ROUNDEVEN** = ``29``

រកចំនួនគត់គូដែលជិតបំផុតទៅនឹងប៉ារ៉ាម៉ែត្រ។ ត្រូវបានបកប្រែទៅជា ``roundEven(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_TRUNC:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_TRUNC** = ``30``

ត្រឡប់តម្លៃស្មើនឹងចំនួនគត់ដែលជិតបំផុតទៅនឹង ``x`` ដែលតម្លៃដាច់ខាតរបស់វាមិនធំជាងតម្លៃដាច់ខាតនៃ ``x`` ឡើយ។ ត្រូវបានបកប្រែទៅជា ``trunc(x)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_ONEMINUS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_ONEMINUS** = ``31``

ដកចំនួនស្កាលែរ ``x`` ចេញពី 1 (ពោលគឺ ``1 - x``)។

.. _class_VisualShaderNodeFloatFunc_constant_FUNC_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **FUNC_MAX** = ``32``

តំណាងឱ្យទំហំនៃ enum :ref:`Function<enum_VisualShaderNodeFloatFunc_Function>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisualShaderNodeFloatFunc_property_function:

.. rst-class:: classref-property

:ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **function** = ``13`` :ref:`🔗<class_VisualShaderNodeFloatFunc_property_function>`

.. rst-class:: classref-property-setget

- |void| **set_function**\ (\ value\: :ref:`Function<enum_VisualShaderNodeFloatFunc_Function>`\ )
- :ref:`Function<enum_VisualShaderNodeFloatFunc_Function>` **get_function**\ (\ )

អនុគមន៍ដែលត្រូវអនុវត្តទៅលើចំនួនស្កាលែរ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
