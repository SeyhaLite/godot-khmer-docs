:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/doc/classes/UDSServer.xml.

.. _class_UDSServer:

UDSServer
=========

**ទទួលមរតកពី៖** :ref:`SocketServer<class_SocketServer>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ម៉ាស៊ីនមេ Unix Domain Socket (UDS)។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

ម៉ាស៊ីនមេ Unix Domain Socket (UDS)។ វាស្តាប់ការតភ្ជាប់នៅលើផ្លូវ socket (socket path) ហើយត្រឡប់ :ref:`StreamPeerUDS<class_StreamPeerUDS>` នៅពេលវាទទួលបានការតភ្ជាប់ចូល។ Unix Domain Sockets ផ្តល់នូវការទំនាក់ទំនងរវាងដំណើរការ (inter-process communication) នៅលើម៉ាស៊ីនតែមួយ ដោយប្រើ filesystem namespace។

\ **ចំណាំ៖** Unix Domain Sockets មានតែនៅលើប្រព័ន្ធស្រដៀង Unix (Linux, macOS ។ល។) ប៉ុណ្ណោះ ហើយមិនត្រូវបានគាំទ្រនៅលើ Windows ទេ។

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +-------------------------------------------+----------------------------------------------------------------------------------------+
   | :ref:`Error<enum_@GlobalScope_Error>`     | :ref:`listen<class_UDSServer_method_listen>`\ (\ path\: :ref:`String<class_String>`\ ) |
   +-------------------------------------------+----------------------------------------------------------------------------------------+
   | :ref:`StreamPeerUDS<class_StreamPeerUDS>` | :ref:`take_connection<class_UDSServer_method_take_connection>`\ (\ )                   |
   +-------------------------------------------+----------------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_UDSServer_method_listen:

.. rst-class:: classref-method

:ref:`Error<enum_@GlobalScope_Error>` **listen**\ (\ path\: :ref:`String<class_String>`\ ) :ref:`🔗<class_UDSServer_method_listen>`

ស្តាប់នៅលើ socket ត្រង់ ``path``។ ឯកសារ socket នឹងត្រូវបានបង្កើតនៅផ្លូវដែលបានបញ្ជាក់។

\ **ចំណាំ៖** ឯកសារ socket មិនត្រូវមានស្រាប់នៅផ្លូវដែលបានបញ្ជាក់នោះទេ។ អ្នកប្រហែលជាត្រូវលុបឯកសារ socket ដែលមានស្រាប់ណាមួយ មុនពេលហៅវិធីសាស្ត្រនេះ។

.. rst-class:: classref-item-separator

----

.. _class_UDSServer_method_take_connection:

.. rst-class:: classref-method

:ref:`StreamPeerUDS<class_StreamPeerUDS>` **take_connection**\ (\ ) :ref:`🔗<class_UDSServer_method_take_connection>`

ប្រសិនបើមានការតភ្ជាប់ ត្រឡប់ StreamPeerUDS ជាមួយការតភ្ជាប់នោះ។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
