:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeIntOp.xml ។

.. _class_VisualShaderNodeIntOp:

VisualShaderNodeIntOp
=====================

**បន្តមរតកពី៖** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ប្រមាណវិធីចំនួនគត់ស្កាលែរសម្រាប់ប្រើនៅក្នុងក្រាហ្វ visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

អនុវត្ត :ref:`operator<class_VisualShaderNodeIntOp_property_operator>` ទៅលើធាតុបញ្ចូលចំនួនគត់ពីរគឺ ``a`` និង ``b``។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +------------------------------------------------------+----------------------------------------------------------------+-------+
   | :ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` | :ref:`operator<class_VisualShaderNodeIntOp_property_operator>` | ``0`` |
   +------------------------------------------------------+----------------------------------------------------------------+-------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_VisualShaderNodeIntOp_Operator:

.. rst-class:: classref-enumeration

enum **Operator**: :ref:`🔗<enum_VisualShaderNodeIntOp_Operator>`

.. _class_VisualShaderNodeIntOp_constant_OP_ADD:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_ADD** = ``0``

បូកចំនួនពីរដោយប្រើ ``a + b``។

.. _class_VisualShaderNodeIntOp_constant_OP_SUB:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_SUB** = ``1``

ដកចំនួនពីរដោយប្រើ ``a - b``។

.. _class_VisualShaderNodeIntOp_constant_OP_MUL:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_MUL** = ``2``

គុណចំនួនពីរដោយប្រើ ``a * b``។

.. _class_VisualShaderNodeIntOp_constant_OP_DIV:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_DIV** = ``3``

ចែកចំនួនពីរដោយប្រើ ``a / b``។

.. _class_VisualShaderNodeIntOp_constant_OP_MOD:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_MOD** = ``4``

គណនាសំណល់នៃចំនួនពីរដោយប្រើ ``a % b``។

.. _class_VisualShaderNodeIntOp_constant_OP_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_MAX** = ``5``

ត្រឡប់ចំនួនដែលធំជាងក្នុងចំណោមចំនួនពីរ។ ត្រូវបានបកប្រែទៅជា ``max(a, b)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_MIN:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_MIN** = ``6``

ត្រឡប់ចំនួនដែលតូចជាងក្នុងចំណោមចំនួនពីរ។ ត្រូវបានបកប្រែទៅជា ``max(a, b)`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_BITWISE_AND:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_BITWISE_AND** = ``7``

ត្រឡប់លទ្ធផលនៃប្រមាណវិធី bitwise ``AND`` លើចំនួនគត់។ ត្រូវបានបកប្រែទៅជា ``a & b`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_BITWISE_OR:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_BITWISE_OR** = ``8``

ត្រឡប់លទ្ធផលនៃប្រមាណវិធី bitwise ``OR`` សម្រាប់ចំនួនគត់ពីរ។ ត្រូវបានបកប្រែទៅជា ``a | b`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_BITWISE_XOR:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_BITWISE_XOR** = ``9``

ត្រឡប់លទ្ធផលនៃប្រមាណវិធី bitwise ``XOR`` សម្រាប់ចំនួនគត់ពីរ។ ត្រូវបានបកប្រែទៅជា ``a ^ b`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_BITWISE_LEFT_SHIFT:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_BITWISE_LEFT_SHIFT** = ``10``

ត្រឡប់លទ្ធផលនៃប្រមាណវិធីរំកិលប៊ីតទៅឆ្វេង (bitwise left shift) លើចំនួនគត់។ ត្រូវបានបកប្រែទៅជា ``a << b`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_BITWISE_RIGHT_SHIFT:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_BITWISE_RIGHT_SHIFT** = ``11``

ត្រឡប់លទ្ធផលនៃប្រមាណវិធីរំកិលប៊ីតទៅស្តាំ (bitwise right shift) លើចំនួនគត់។ ត្រូវបានបកប្រែទៅជា ``a >> b`` នៅក្នុង Godot Shader Language។

.. _class_VisualShaderNodeIntOp_constant_OP_ENUM_SIZE:

.. rst-class:: classref-enumeration-constant

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **OP_ENUM_SIZE** = ``12``

តំណាងឱ្យទំហំនៃ enum :ref:`Operator<enum_VisualShaderNodeIntOp_Operator>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisualShaderNodeIntOp_property_operator:

.. rst-class:: classref-property

:ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **operator** = ``0`` :ref:`🔗<class_VisualShaderNodeIntOp_property_operator>`

.. rst-class:: classref-property-setget

- |void| **set_operator**\ (\ value\: :ref:`Operator<enum_VisualShaderNodeIntOp_Operator>`\ )
- :ref:`Operator<enum_VisualShaderNodeIntOp_Operator>` **get_operator**\ (\ )

ប្រមាណវិធីដែលត្រូវអនុវត្តទៅលើធាតុបញ្ចូល។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
