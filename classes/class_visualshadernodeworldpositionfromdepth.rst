:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeWorldPositionFromDepth.xml.

.. _class_VisualShaderNodeWorldPositionFromDepth:

VisualShaderNodeWorldPositionFromDepth
======================================

**ទទួលមរតកពី៖** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ណូត visual shader ដែលគណនាទីតាំងរបស់ភីកសែលនៅក្នុង world space ដោយប្រើ depth texture។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ណូត WorldPositionFromDepth បង្កើតទីតាំងជម្រៅ (depth position) របស់ភីកសែលឡើងវិញនៅក្នុង world space។ វាអាចត្រូវបានប្រើដើម្បីទទួលបាន world space UV សម្រាប់ការគូសប្លង់បញ្ចាំង (projection mapping) ដូចជា Caustics ជាដើម។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
