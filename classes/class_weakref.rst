:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/doc/classes/WeakRef.xml.

.. _class_WeakRef:

WeakRef
=======

**ទទួលមរតកពី៖** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ផ្ទុក :ref:`Object<class_Object>` មួយ។ ប្រសិនបើ object នោះជា :ref:`RefCounted<class_RefCounted>` វាមិនធ្វើបច្ចុប្បន្នភាពចំនួនយោង (reference count) ឡើយ។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

weakref អាចផ្ទុក :ref:`RefCounted<class_RefCounted>` ដោយមិនរាប់បញ្ចូលទៅក្នុងកម្មវិធីរាប់ចំនួនយោង (reference counter) ទេ។ weakref អាចត្រូវបានបង្កើតចេញពី :ref:`Object<class_Object>` ដោយប្រើ :ref:`@GlobalScope.weakref()<class_@GlobalScope_method_weakref>`។ ប្រសិនបើ object នេះមិនមែនជា reference ទេ weakref នៅតែដំណើរការដដែល ប៉ុន្តែវាមិនមានឥទ្ធិពលលើ object នោះឡើយ។ weakref មានប្រយោជន៍ក្នុងករណីដែលថ្នាក់ច្រើនមានអថេរដែលយោងទៅវិញទៅមក។ ដោយគ្មាន weakref ការប្រើប្រាស់ថ្នាក់ទាំងនេះអាចនាំឱ្យមានការលេចធ្លាយអង្គចងចាំ (memory leak) ដោយសារតែយោងទាំងពីររារាំងគ្នាទៅវិញទៅមកមិនឱ្យត្រូវបានដោះលែង។ ការធ្វើឱ្យផ្នែកខ្លះនៃអថេរក្លាយជា weakref អាចការពារភាពអាស្រ័យរង្វង់ (cyclic dependency) នេះ និងអនុញ្ញាតឱ្យយោងទាំងនោះត្រូវបានដោះលែង។

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +-------------------------------+------------------------------------------------------------+
   | :ref:`Variant<class_Variant>` | :ref:`get_ref<class_WeakRef_method_get_ref>`\ (\ ) |const| |
   +-------------------------------+------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_WeakRef_method_get_ref:

.. rst-class:: classref-method

:ref:`Variant<class_Variant>` **get_ref**\ (\ ) |const| :ref:`🔗<class_WeakRef_method_get_ref>`

ត្រឡប់ :ref:`Object<class_Object>` ដែល weakref នេះកំពុងយោងទៅ។ ត្រឡប់ ``null`` ប្រសិនបើ object នោះលែងមានទៀតហើយ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
