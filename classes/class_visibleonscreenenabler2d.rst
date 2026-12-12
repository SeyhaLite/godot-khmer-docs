:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/doc/classes/VisibleOnScreenEnabler2D.xml ។

.. _class_VisibleOnScreenEnabler2D:

VisibleOnScreenEnabler2D
========================

**បន្តមរតកពី៖** :ref:`VisibleOnScreenNotifier2D<class_VisibleOnScreenNotifier2D>` **<** :ref:`Node2D<class_Node2D>` **<** :ref:`CanvasItem<class_CanvasItem>` **<** :ref:`Node<class_Node>` **<** :ref:`Object<class_Object>`

តំបន់ចតុកោណកែងនៃលំហ 2D ដែលនៅពេលមើលឃើញនៅលើអេក្រង់ វានឹងបើកដំណើរការថ្នាំងគោលដៅមួយ។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

**VisibleOnScreenEnabler2D** ផ្ទុកតំបន់ចតុកោណកែងនៃលំហ 2D និងថ្នាំងគោលដៅមួយ។ ថ្នាំងគោលដៅនឹងត្រូវបានបើកដំណើរការដោយស្វ័យប្រវត្តិ (តាមរយៈលក្ខណសម្បត្តិ :ref:`Node.process_mode<class_Node_property_process_mode>` របស់វា) នៅពេលផ្នែកណាមួយនៃតំបន់នេះបង្ហាញខ្លួននៅលើអេក្រង់ ហើយបិទដំណើរការដោយស្វ័យប្រវត្តិនៅពេលផ្ទុយពីនេះ។ ឧទាហរណ៍ វាអាចត្រូវបានប្រើដើម្បីដំណើរការសត្រូវ លុះត្រាតែអ្នកលេងចូលទៅជិតពួកគេ។

សូមមើល :ref:`VisibleOnScreenNotifier2D<class_VisibleOnScreenNotifier2D>` ប្រសិនបើអ្នកគ្រាន់តែចង់ទទួលបានការជូនដំណឹងនៅពេលតំបន់នោះមើលឃើញនៅលើអេក្រង់។

\ **ចំណាំ៖** **VisibleOnScreenEnabler2D** ប្រើកូដ render culling ដើម្បីកំណត់ថាតើវាមើលឃើញនៅលើអេក្រង់ឬអត់ ដូច្នេះវានឹងមិនដំណើរការទេ លុះត្រាតែ :ref:`CanvasItem.visible<class_CanvasItem_property_visible>` ត្រូវបានកំណត់ទៅជា ``true``។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+
   | :ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` | :ref:`enable_mode<class_VisibleOnScreenEnabler2D_property_enable_mode>`           | ``0``              |
   +-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+
   | :ref:`NodePath<class_NodePath>`                             | :ref:`enable_node_path<class_VisibleOnScreenEnabler2D_property_enable_node_path>` | ``NodePath("..")`` |
   +-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ប្រភេទរាប់
----------

.. _enum_VisibleOnScreenEnabler2D_EnableMode:

.. rst-class:: classref-enumeration

enum **EnableMode**: :ref:`🔗<enum_VisibleOnScreenEnabler2D_EnableMode>`

.. _class_VisibleOnScreenEnabler2D_constant_ENABLE_MODE_INHERIT:

.. rst-class:: classref-enumeration-constant

:ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` **ENABLE_MODE_INHERIT** = ``0``

ត្រូវគ្នានឹង :ref:`Node.PROCESS_MODE_INHERIT<class_Node_constant_PROCESS_MODE_INHERIT>`។

.. _class_VisibleOnScreenEnabler2D_constant_ENABLE_MODE_ALWAYS:

.. rst-class:: classref-enumeration-constant

:ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` **ENABLE_MODE_ALWAYS** = ``1``

ត្រូវគ្នានឹង :ref:`Node.PROCESS_MODE_ALWAYS<class_Node_constant_PROCESS_MODE_ALWAYS>`។

.. _class_VisibleOnScreenEnabler2D_constant_ENABLE_MODE_WHEN_PAUSED:

.. rst-class:: classref-enumeration-constant

:ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` **ENABLE_MODE_WHEN_PAUSED** = ``2``

ត្រូវគ្នានឹង :ref:`Node.PROCESS_MODE_WHEN_PAUSED<class_Node_constant_PROCESS_MODE_WHEN_PAUSED>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisibleOnScreenEnabler2D_property_enable_mode:

.. rst-class:: classref-property

:ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` **enable_mode** = ``0`` :ref:`🔗<class_VisibleOnScreenEnabler2D_property_enable_mode>`

.. rst-class:: classref-property-setget

- |void| **set_enable_mode**\ (\ value\: :ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>`\ )
- :ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` **get_enable_mode**\ (\ )

កំណត់របៀបដែលថ្នាំងគោលដៅត្រូវបានបើកដំណើរការ។ ត្រូវគ្នានឹង :ref:`ProcessMode<enum_Node_ProcessMode>`។ នៅពេលថ្នាំងត្រូវបានបិទដំណើរការ វាតែងតែប្រើ :ref:`Node.PROCESS_MODE_DISABLED<class_Node_constant_PROCESS_MODE_DISABLED>`។

.. rst-class:: classref-item-separator

----

.. _class_VisibleOnScreenEnabler2D_property_enable_node_path:

.. rst-class:: classref-property

:ref:`NodePath<class_NodePath>` **enable_node_path** = ``NodePath("..")`` :ref:`🔗<class_VisibleOnScreenEnabler2D_property_enable_node_path>`

.. rst-class:: classref-property-setget

- |void| **set_enable_node_path**\ (\ value\: :ref:`NodePath<class_NodePath>`\ )
- :ref:`NodePath<class_NodePath>` **get_enable_node_path**\ (\ )

ផ្លូវទៅកាន់ថ្នាំងគោលដៅ ធៀបនឹង **VisibleOnScreenEnabler2D**។ ថ្នាំងគោលដៅត្រូវបានរក្សាទុកក្នុង cache; វាត្រូវបានកំណត់តែនៅពេលកំណត់លក្ខណសម្បត្តិនេះ (ប្រសិនបើ **VisibleOnScreenEnabler2D** ស្ថិតនៅក្នុង scene tree) និងរាល់ពេលដែល **VisibleOnScreenEnabler2D** ចូលទៅក្នុង scene tree។ ប្រសិនបើផ្លូវទទេ គ្មានថ្នាំងណាមួយនឹងរងផលប៉ះពាល់ឡើយ។ ប្រសិនបើផ្លូវមិនត្រឹមត្រូវ កំហុសមួយក៏នឹងត្រូវបានបង្កើតផងដែរ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
