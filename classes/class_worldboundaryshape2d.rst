:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/doc/classes/WorldBoundaryShape2D.xml.

.. _class_WorldBoundaryShape2D:

WorldBoundaryShape2D
====================

**ទទួលមរតកពី៖** :ref:`Shape2D<class_Shape2D>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

រាងព្រំដែនពិភព 2D (half-plane) ដែលប្រើសម្រាប់ការប៉ះទង្គិចរូបវិទ្យា (physics collision)។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

រាងព្រំដែនពិភព 2D ដែលត្រូវបានបង្កើតឡើងសម្រាប់ប្រើក្នុងរូបវិទ្យា។ **WorldBoundaryShape2D** ដំណើរការដូចជាបន្ទាត់ត្រង់គ្មានទីបញ្ចប់ ដែលបង្ខំឱ្យតួរូបវិទ្យា (physics bodies) ទាំងអស់ស្ថិតនៅខាងលើវា។ វ៉ិចទ័រណ័រម៉ាល់ (normal) របស់បន្ទាត់កំណត់ថាតើទិសដៅណាមួយត្រូវបានចាត់ទុកថាជា "ខាងលើ" ហើយនៅក្នុងកម្មវិធីកែសម្រួល បន្ទាត់តូចនៅពីលើវាបង្ហាញពីទិសដៅនេះ។ ឧទាហរណ៍ វាអាចត្រូវបានប្រើសម្រាប់កម្រាលឥដ្ឋរាបស្មើគ្មានទីបញ្ចប់។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
-------------

.. table::
   :widths: auto

   +-------------------------------+---------------------------------------------------------------+--------------------+
   | :ref:`float<class_float>`     | :ref:`distance<class_WorldBoundaryShape2D_property_distance>` | ``0.0``            |
   +-------------------------------+---------------------------------------------------------------+--------------------+
   | :ref:`Vector2<class_Vector2>` | :ref:`normal<class_WorldBoundaryShape2D_property_normal>`     | ``Vector2(0, -1)`` |
   +-------------------------------+---------------------------------------------------------------+--------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_WorldBoundaryShape2D_property_distance:

.. rst-class:: classref-property

:ref:`float<class_float>` **distance** = ``0.0`` :ref:`🔗<class_WorldBoundaryShape2D_property_distance>`

.. rst-class:: classref-property-setget

- |void| **set_distance**\ (\ value\: :ref:`float<class_float>`\ )
- :ref:`float<class_float>` **get_distance**\ (\ )

ចម្ងាយពីចំណុចដើមទៅបន្ទាត់ ដែលបង្ហាញជាឯកតានៃ :ref:`normal<class_WorldBoundaryShape2D_property_normal>` (យោងតាមទិសដៅ និងទំហំរបស់វា)។ ចម្ងាយដាច់ខាតពិតប្រាកដពីចំណុចដើមទៅបន្ទាត់អាចត្រូវបានគណនាជា ``abs(distance) / normal.length()``។

នៅក្នុងសមីការ scalar នៃបន្ទាត់ ``ax + by = d`` នេះគឺជា ``d`` ចំណែកឯកូអរដោនេ ``(a, b)`` ត្រូវបានតំណាងដោយលក្ខណសម្បត្តិ :ref:`normal<class_WorldBoundaryShape2D_property_normal>`។

.. rst-class:: classref-item-separator

----

.. _class_WorldBoundaryShape2D_property_normal:

.. rst-class:: classref-property

:ref:`Vector2<class_Vector2>` **normal** = ``Vector2(0, -1)`` :ref:`🔗<class_WorldBoundaryShape2D_property_normal>`

.. rst-class:: classref-property-setget

- |void| **set_normal**\ (\ value\: :ref:`Vector2<class_Vector2>`\ )
- :ref:`Vector2<class_Vector2>` **get_normal**\ (\ )

វ៉ិចទ័រណ័រម៉ាល់ (normal) របស់បន្ទាត់ ជាធម្មតាគឺជា unit vector។ ទិសដៅរបស់វាបង្ហាញពីពាក់កណ្តាលប្លង់ដែលមិនប៉ះទង្គិច (non-colliding half-plane)។ អាចមានប្រវែងណាមួយលើកលែងតែសូន្យ។ លំនាំដើមគឺ :ref:`Vector2.UP<class_Vector2_constant_UP>`។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
