:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeVectorFunc.xml ។

.. _class_VisualShaderNodeVectorFunc:

VisualShaderNodeVectorFunc
==========================

**បន្តមរតកពី៖** :ref:`VisualShaderNodeVectorBase<class_VisualShaderNodeVectorBase>` **<** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

អនុគមន៍វ៉ិចទ័រសម្រាប់ប្រើនៅក្នុងក្រាហ្វ visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ថ្នាំង visual shader ដែលអាចអនុវត្តអនុគមន៍ផ្សេងៗដោយប្រើវ៉ិចទ័រ។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +-----------------------------------------------------------+---------------------------------------------------------------------+-------+
   | :ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` | :ref:`function<class_VisualShaderNodeVectorFunc_property_function>` | ``0`` |
   +-----------------------------------------------------------+---------------------------------------------------------------------+-------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_VisualShaderNodeVectorFunc_Function:

.. rst-class:: classref-enumeration

enum **Function**: :ref:`🔗<enum_VisualShaderNodeVectorFunc_Function>`

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_NORMALIZE:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_NORMALIZE** = ``0``

ធ្វើឱ្យវ៉ិចទ័រមានលក្ខណៈស្តង់ដារ (normalize) ដើម្បីឱ្យវាមានប្រវែង ``1`` ប៉ុន្តែចង្អុលទៅទិសដៅដដែល។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_SATURATE:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_SATURATE** = ``1``

កម្រិតតម្លៃ (clamp) រវាង ``0.0`` និង ``1.0``។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_NEGATE:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_NEGATE** = ``2``

ត្រឡប់តម្លៃផ្ទុយនៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_RECIPROCAL:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_RECIPROCAL** = ``3``

ត្រឡប់ ``1/vector``។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ABS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ABS** = ``4``

ត្រឡប់តម្លៃដាច់ខាតនៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ACOS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ACOS** = ``5``

ត្រឡប់ arc-cosine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ACOSH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ACOSH** = ``6``

ត្រឡប់ inverse hyperbolic cosine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ASIN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ASIN** = ``7``

ត្រឡប់ arc-sine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ASINH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ASINH** = ``8``

ត្រឡប់ inverse hyperbolic sine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ATAN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ATAN** = ``9``

ត្រឡប់ arc-tangent នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ATANH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ATANH** = ``10``

ត្រឡប់ inverse hyperbolic tangent នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_CEIL:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_CEIL** = ``11``

រកចំនួនគត់ដែលជិតបំផុត ដែលធំជាង ឬស្មើប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_COS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_COS** = ``12``

ត្រឡប់ cosine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_COSH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_COSH** = ``13``

ត្រឡប់ hyperbolic cosine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_DEGREES:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_DEGREES** = ``14``

បំប្លែងបរិមាណពីរ៉ាដ្យង់ (radians) ទៅជាដឺក្រេ (degrees)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_EXP:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_EXP** = ``15``

អិចស្ប៉ូណង់ស្យែលគោល e (Base-e Exponential)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_EXP2:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_EXP2** = ``16``

អិចស្ប៉ូណង់ស្យែលគោល 2 (Base-2 Exponential)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_FLOOR:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_FLOOR** = ``17``

រកចំនួនគត់ដែលជិតបំផុត ដែលតូចជាង ឬស្មើប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_FRACT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_FRACT** = ``18``

គណនាផ្នែកទសភាគនៃអាគុយម៉ង់។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_INVERSE_SQRT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_INVERSE_SQRT** = ``19``

ត្រឡប់ចម្រាសនៃឫសការេនៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_LOG:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_LOG** = ``20``

លោការីតធម្មជាតិ (Natural logarithm)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_LOG2:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_LOG2** = ``21``

លោការីតគោល 2 (Base-2 logarithm)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_RADIANS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_RADIANS** = ``22``

បំប្លែងបរិមាណពីដឺក្រេ (degrees) ទៅជារ៉ាដ្យង់ (radians)។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ROUND:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ROUND** = ``23``

រកចំនួនគត់ដែលជិតបំផុតទៅនឹងប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ROUNDEVEN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ROUNDEVEN** = ``24``

រកចំនួនគត់គូដែលជិតបំផុតទៅនឹងប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_SIGN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_SIGN** = ``25``

ទាញយកសញ្ញានៃប៉ារ៉ាម៉ែត្រ ពោលគឺត្រឡប់ ``-1`` ប្រសិនបើប៉ារ៉ាម៉ែត្រអវិជ្ជមាន ``1`` ប្រសិនបើវាវិជ្ជមាន និង ``0`` បើមិនដូច្នោះទេ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_SIN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_SIN** = ``26``

ត្រឡប់ sine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_SINH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_SINH** = ``27``

ត្រឡប់ hyperbolic sine នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_SQRT:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_SQRT** = ``28``

ត្រឡប់ឫសការេនៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_TAN:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_TAN** = ``29``

ត្រឡប់ tangent នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_TANH:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_TANH** = ``30``

ត្រឡប់ hyperbolic tangent នៃប៉ារ៉ាម៉ែត្រ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_TRUNC:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_TRUNC** = ``31``

ត្រឡប់តម្លៃស្មើនឹងចំនួនគត់ដែលជិតបំផុតទៅនឹងប៉ារ៉ាម៉ែត្រ ដែលតម្លៃដាច់ខាតរបស់វាមិនធំជាងតម្លៃដាច់ខាតនៃប៉ារ៉ាម៉ែត្រឡើយ។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_ONEMINUS:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_ONEMINUS** = ``32``

ត្រឡប់ ``1.0 - vector``។

.. _class_VisualShaderNodeVectorFunc_constant_FUNC_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **FUNC_MAX** = ``33``

តំណាងឱ្យទំហំនៃ enum :ref:`Function<enum_VisualShaderNodeVectorFunc_Function>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisualShaderNodeVectorFunc_property_function:

.. rst-class:: classref-property

:ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **function** = ``0`` :ref:`🔗<class_VisualShaderNodeVectorFunc_property_function>`

.. rst-class:: classref-property-setget

- |void| **set_function**\ (\ value\: :ref:`Function<enum_VisualShaderNodeVectorFunc_Function>`\ )
- :ref:`Function<enum_VisualShaderNodeVectorFunc_Function>` **get_function**\ (\ )

អនុគមន៍ដែលត្រូវអនុវត្ត។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
