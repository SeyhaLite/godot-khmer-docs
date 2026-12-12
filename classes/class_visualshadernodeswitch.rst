:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeSwitch.xml ។

.. _class_VisualShaderNodeSwitch:

VisualShaderNodeSwitch
======================

**បន្តមរតកពី៖** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

អនុគមន៍ជ្រើសរើសសម្រាប់ប្រើនៅក្នុងក្រាហ្វ visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ត្រឡប់តម្លៃដែលពាក់ព័ន្ធនៃប្រភេទ :ref:`op_type<class_VisualShaderNodeSwitch_property_op_type>` ប្រសិនបើតម្លៃ boolean ដែលបានផ្តល់គឺ ``true`` ឬ ``false``។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +---------------------------------------------------+---------------------------------------------------------------+-------+
   | :ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` | :ref:`op_type<class_VisualShaderNodeSwitch_property_op_type>` | ``0`` |
   +---------------------------------------------------+---------------------------------------------------------------+-------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_VisualShaderNodeSwitch_OpType:

.. rst-class:: classref-enumeration

enum **OpType**: :ref:`🔗<enum_VisualShaderNodeSwitch_OpType>`

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_FLOAT:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_FLOAT** = ``0``

ចំនួនទសភាគស្កាលែរ (floating-point scalar)។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_INT:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_INT** = ``1``

ចំនួនគត់ស្កាលែរ (integer scalar)។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_UINT:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_UINT** = ``2``

ចំនួនគត់គ្មានសញ្ញាស្កាលែរ (unsigned integer scalar)។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_VECTOR_2D:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_VECTOR_2D** = ``3``

ប្រភេទវ៉ិចទ័រ 2D។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_VECTOR_3D:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_VECTOR_3D** = ``4``

ប្រភេទវ៉ិចទ័រ 3D។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_VECTOR_4D:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_VECTOR_4D** = ``5``

ប្រភេទវ៉ិចទ័រ 4D។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_BOOLEAN:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_BOOLEAN** = ``6``

ប្រភេទ boolean។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_TRANSFORM:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_TRANSFORM** = ``7``

ប្រភេទ transform។

.. _class_VisualShaderNodeSwitch_constant_OP_TYPE_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **OP_TYPE_MAX** = ``8``

តំណាងឱ្យទំហំនៃ enum :ref:`OpType<enum_VisualShaderNodeSwitch_OpType>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisualShaderNodeSwitch_property_op_type:

.. rst-class:: classref-property

:ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **op_type** = ``0`` :ref:`🔗<class_VisualShaderNodeSwitch_property_op_type>`

.. rst-class:: classref-property-setget

- |void| **set_op_type**\ (\ value\: :ref:`OpType<enum_VisualShaderNodeSwitch_OpType>`\ )
- :ref:`OpType<enum_VisualShaderNodeSwitch_OpType>` **get_op_type**\ (\ )

ប្រភេទនៃអង្គប្រមាណវិធី និងតម្លៃដែលត្រឡប់មកវិញ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
