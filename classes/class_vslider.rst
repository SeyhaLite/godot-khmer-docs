:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិពីប្រភពកូដរបស់ Godot engine ។
.. កម្មវិធីបង្កើត៖ https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py ។
.. ប្រភព XML៖ https://github.com/godotengine/godot/tree/master/doc/classes/VSlider.xml ។

.. _class_VSlider:

VSlider
=======

**បន្តមរតកពី៖** :ref:`Slider<class_Slider>` **<** :ref:`Range<class_Range>` **<** :ref:`Control<class_Control>` **<** :ref:`CanvasItem<class_CanvasItem>` **<** :ref:`Node<class_Node>` **<** :ref:`Object<class_Object>`

របាររំកិលបញ្ឈរដែលរំកិលពីបាត (អប្បបរមា) ទៅកំពូល (អតិបរមា)។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

របាររំកិលបញ្ឈរ ដែលប្រើសម្រាប់កែតម្រូវតម្លៃដោយរំកិលដងចាប់ (grabber) តាមអ័ក្សបញ្ឈរ។ វាជាវត្ថុបញ្ជាផ្អែកលើ :ref:`Range<class_Range>` ហើយរំកិលពីបាត (អប្បបរមា) ទៅកំពូល (អតិបរមា)។ សូមចំណាំថាទិសដៅនេះគឺផ្ទុយពី :ref:`VScrollBar<class_VScrollBar>`។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
--------------

.. table::
   :widths: auto

   +--------------------------------------------------------+-----------------------+---------------------------------------------------------------------------------+
   | |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\] | size_flags_horizontal | ``0`` (បដិសេធលើ :ref:`Control<class_Control_property_size_flags_horizontal>`)   |
   +--------------------------------------------------------+-----------------------+---------------------------------------------------------------------------------+
   | |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\] | size_flags_vertical   | ``1`` (បដិសេធលើ :ref:`Control<class_Control_property_size_flags_vertical>`)     |
   +--------------------------------------------------------+-----------------------+---------------------------------------------------------------------------------+

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរត្រូវបានបដិសេធ (override) ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះត្រូវបានទាមទារឱ្យបដិសេធ (override) នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់ក្រៅទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួនអាគុយម៉ង់បន្ថែមណាមួយបន្ទាប់ពីអាគុយម៉ង់ដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យមួយ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីប្រមាណវិធីត្រឹមត្រូវសម្រាប់ប្រើជាមួយប្រភេទទិន្នន័យនេះជាអង្គប្រមាណវិធីខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ជាតិ (flags) ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
