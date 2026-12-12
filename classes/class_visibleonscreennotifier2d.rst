:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/doc/classes/VisibleOnScreenNotifier2D.xml.

.. _class_VisibleOnScreenNotifier2D:

VisibleOnScreenNotifier2D
=========================

**ទទួលមរតកពី៖** :ref:`Node2D<class_Node2D>` **<** :ref:`CanvasItem<class_CanvasItem>` **<** :ref:`Node<class_Node>` **<** :ref:`Object<class_Object>`

**ត្រូវបានទទួលមរតកដោយ៖** :ref:`VisibleOnScreenEnabler2D<class_VisibleOnScreenEnabler2D>`

តំបន់ចតុកោណកែងនៃលំហ 2D ដែលរកឃើញថាតើវាអាចមើលឃើញនៅលើអេក្រង់ឬអត់។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

**VisibleOnScreenNotifier2D** តំណាងឱ្យតំបន់ចតុកោណកែងនៃលំហ 2D។ នៅពេលផ្នែកណាមួយនៃតំបន់នេះអាចមើលឃើញនៅលើអេក្រង់ ឬនៅក្នុង viewport វានឹងបញ្ចេញសញ្ញា :ref:`screen_entered<class_VisibleOnScreenNotifier2D_signal_screen_entered>` ហើយដូចគ្នាដែរ វានឹងបញ្ចេញសញ្ញា :ref:`screen_exited<class_VisibleOnScreenNotifier2D_signal_screen_exited>` នៅពេលគ្មានផ្នែកណាមួយនៃវាអាចមើលឃើញទៀតទេ។

ប្រសិនបើអ្នកចង់ឱ្យណូតមួយត្រូវបានបើកដំណើរការដោយស្វ័យប្រវត្តិ នៅពេលតំបន់នេះអាចមើលឃើញនៅលើអេក្រង់ សូមប្រើ :ref:`VisibleOnScreenEnabler2D<class_VisibleOnScreenEnabler2D>`។

\ **ចំណាំ៖** **VisibleOnScreenNotifier2D** ប្រើកូដ render culling ដើម្បីកំណត់ថាតើវាអាចមើលឃើញនៅលើអេក្រង់ឬអត់ ដូច្នេះវានឹងមិនដំណើរការទេ លុះត្រាតែ :ref:`CanvasItem.visible<class_CanvasItem_property_visible>` ត្រូវបានកំណត់ទៅ ``true``។

.. rst-class:: classref-introduction-group

មេរៀនណែនាំ
-----------

- `2D Dodge The Creeps Demo <https://store.godotengine.org/asset/godot-foundation/dodge-the-creeps-demo/>`__

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
-------------

.. table::
   :widths: auto

   +---------------------------+----------------------------------------------------------------------+-----------------------------+
   | :ref:`Rect2<class_Rect2>` | :ref:`rect<class_VisibleOnScreenNotifier2D_property_rect>`           | ``Rect2(-10, -10, 20, 20)`` |
   +---------------------------+----------------------------------------------------------------------+-----------------------------+
   | :ref:`bool<class_bool>`   | :ref:`show_rect<class_VisibleOnScreenNotifier2D_property_show_rect>` | ``true``                    |
   +---------------------------+----------------------------------------------------------------------+-----------------------------+

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +-------------------------+----------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>` | :ref:`is_on_screen<class_VisibleOnScreenNotifier2D_method_is_on_screen>`\ (\ ) |const| |
   +-------------------------+----------------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

សញ្ញា
-----

.. _class_VisibleOnScreenNotifier2D_signal_screen_entered:

.. rst-class:: classref-signal

**screen_entered**\ (\ ) :ref:`🔗<class_VisibleOnScreenNotifier2D_signal_screen_entered>`

បញ្ចេញនៅពេល VisibleOnScreenNotifier2D ចូលមកក្នុងអេក្រង់។

.. rst-class:: classref-item-separator

----

.. _class_VisibleOnScreenNotifier2D_signal_screen_exited:

.. rst-class:: classref-signal

**screen_exited**\ (\ ) :ref:`🔗<class_VisibleOnScreenNotifier2D_signal_screen_exited>`

បញ្ចេញនៅពេល VisibleOnScreenNotifier2D ចាកចេញពីអេក្រង់។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisibleOnScreenNotifier2D_property_rect:

.. rst-class:: classref-property

:ref:`Rect2<class_Rect2>` **rect** = ``Rect2(-10, -10, 20, 20)`` :ref:`🔗<class_VisibleOnScreenNotifier2D_property_rect>`

.. rst-class:: classref-property-setget

- |void| **set_rect**\ (\ value\: :ref:`Rect2<class_Rect2>`\ )
- :ref:`Rect2<class_Rect2>` **get_rect**\ (\ )

ចតុកោណកែងកំណត់ព្រំដែន (bounding rectangle) របស់ VisibleOnScreenNotifier2D។

.. rst-class:: classref-item-separator

----

.. _class_VisibleOnScreenNotifier2D_property_show_rect:

.. rst-class:: classref-property

:ref:`bool<class_bool>` **show_rect** = ``true`` :ref:`🔗<class_VisibleOnScreenNotifier2D_property_show_rect>`

.. rst-class:: classref-property-setget

- |void| **set_show_rect**\ (\ value\: :ref:`bool<class_bool>`\ )
- :ref:`bool<class_bool>` **is_showing_rect**\ (\ )

ប្រសិនបើ ``true`` បង្ហាញតំបន់ចតុកោណកែងនៃ :ref:`rect<class_VisibleOnScreenNotifier2D_property_rect>` នៅក្នុងកម្មវិធីកែសម្រួលជាមួយនឹងពណ៌ស្វាយភ្លឺថ្លា (translucent magenta)។ មិនដូចការផ្លាស់ប្តូរភាពមើលឃើញរបស់ VisibleOnScreenNotifier2D ទេ វាមិនប៉ះពាល់ដល់ការរកឃើញ screen culling ឡើយ។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_VisibleOnScreenNotifier2D_method_is_on_screen:

.. rst-class:: classref-method

:ref:`bool<class_bool>` **is_on_screen**\ (\ ) |const| :ref:`🔗<class_VisibleOnScreenNotifier2D_method_is_on_screen>`

ប្រសិនបើ ``true`` ចតុកោណកែងកំណត់ព្រំដែនគឺស្ថិតនៅលើអេក្រង់។

\ **ចំណាំ៖** វាត្រូវការពេលមួយ frame ដើម្បីកំណត់ភាពមើលឃើញរបស់ **VisibleOnScreenNotifier2D** នៅពេលបន្ថែមទៅក្នុង scene tree ដូច្នេះវិធីសាស្ត្រនេះនឹងត្រឡប់ ``false`` ជានិច្ចភ្លាមៗបន្ទាប់ពីវាត្រូវបានបង្កើត (instantiated) មុនពេល draw pass។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
