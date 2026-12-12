:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeFaceForward.xml.

.. _class_VisualShaderNodeFaceForward:

VisualShaderNodeFaceForward
===========================

**ទទួលមរតកពី៖** :ref:`VisualShaderNodeVectorBase<class_VisualShaderNodeVectorBase>` **<** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ត្រឡប់វ៉ិចទ័រដែលចង្អុលទៅទិសដៅដូចគ្នានឹងវ៉ិចទ័រយោងនៅក្នុងក្រាហ្វិក visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

បម្លែងទៅជា ``faceforward(N, I, Nref)`` នៅក្នុងភាសា shader។ អនុគមន៍នេះមានប៉ារ៉ាម៉ែត្រវ៉ិចទ័រចំនួនបី៖ ``N`` ជាវ៉ិចទ័រដែលត្រូវតម្រង់ទិស, ``I`` ជាវ៉ិចទ័រចូល (incident vector) និង ``Nref`` ជាវ៉ិចទ័រយោង។ ប្រសិនបើ dot product នៃ ``I`` និង ``Nref`` តូចជាងសូន្យ តម្លៃត្រឡប់មកវិញគឺ ``N``។ បើមិនដូច្នោះទេ ``-N`` ត្រូវបានត្រឡប់មកវិញ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
