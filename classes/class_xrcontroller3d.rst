:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/doc/classes/XRController3D.xml.

.. _class_XRController3D:

XRController3D
==============

**ទទួលមរតកពី៖** :ref:`XRNode3D<class_XRNode3D>` **<** :ref:`Node3D<class_Node3D>` **<** :ref:`Node<class_Node>` **<** :ref:`Object<class_Object>`

ណូត 3D ដែលតំណាងឱ្យឧបករណ៍បញ្ជាដែលតាមដានទីតាំងក្នុងលំហ (spatially-tracked controller)។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

នេះគឺជាណូតជំនួយ 3D ដែលត្រូវបានភ្ជាប់ទៅនឹងការតាមដានឧបករណ៍បញ្ជា (controllers)។ វាក៏ផ្តល់នូវការបញ្ជូនបន្តងាយស្រួលជាច្រើនទៅកាន់ស្ថានភាពនៃប៊ូតុង និងអ្វីៗផ្សេងទៀតនៅលើឧបករណ៍បញ្ជាផងដែរ។

ឧបករណ៍បញ្ជាត្រូវបានភ្ជាប់ដោយ ID របស់ពួកវា។ អ្នកអាចបង្កើតណូតឧបករណ៍បញ្ជាមុនពេលឧបករណ៍បញ្ជាអាចប្រើបាន។ ប្រសិនបើហ្គេមរបស់អ្នកតែងតែប្រើឧបករណ៍បញ្ជាពីរ (មួយសម្រាប់ដៃនីមួយៗ) អ្នកអាចកំណត់ទុកជាមុននូវឧបករណ៍បញ្ជាដែលមាន ID 1 និង 2; ពួកវានឹងក្លាយជាសកម្មភ្លាមៗនៅពេលឧបករណ៍បញ្ជាត្រូវបានកំណត់អត្តសញ្ញាណ។ ប្រសិនបើអ្នករំពឹងថានឹងមានឧបករណ៍បញ្ជាបន្ថែមទៀតត្រូវបានប្រើ អ្នកគួរតែឆ្លើយតបទៅនឹងសញ្ញា និងបន្ថែមណូត XRController3D ទៅក្នុង scene របស់អ្នក។

ទីតាំងរបស់ណូតឧបករណ៍បញ្ជាត្រូវបានធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិដោយ :ref:`XRServer<class_XRServer>`។ នេះធ្វើឱ្យណូតនេះល្អឥតខ្ចោះសម្រាប់បន្ថែមណូតកូន (child nodes) ដើម្បីបង្ហាញរូបភាពឧបករណ៍បញ្ជា។

:ref:`XRInterface<class_XRInterface>` បច្ចុប្បន្នកំណត់ឈ្មោះនៃធាតុបញ្ចូល (inputs)។ ក្នុងករណី OpenXR ទាំងនេះគឺជាឈ្មោះនៃសកម្មភាព (actions) នៅក្នុង action set បច្ចុប្បន្នពី OpenXR action map។

.. rst-class:: classref-introduction-group

មេរៀនណែនាំ
-----------

- :doc:`លិបិក្រមឯកសារ XR <../tutorials/xr/index>`

.. rst-class:: classref-reftable-group

វិធីសាស្ត្រ
-----------

.. table::
   :widths: auto

   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`float<class_float>`                                | :ref:`get_float<class_XRController3D_method_get_float>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                 |
   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Variant<class_Variant>`                            | :ref:`get_input<class_XRController3D_method_get_input>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                 |
   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`TrackerHand<enum_XRPositionalTracker_TrackerHand>` | :ref:`get_tracker_hand<class_XRController3D_method_get_tracker_hand>`\ (\ ) |const|                                               |
   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`Vector2<class_Vector2>`                            | :ref:`get_vector2<class_XRController3D_method_get_vector2>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|             |
   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+
   | :ref:`bool<class_bool>`                                  | :ref:`is_button_pressed<class_XRController3D_method_is_button_pressed>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| |
   +----------------------------------------------------------+-----------------------------------------------------------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

សញ្ញា
-----

.. _class_XRController3D_signal_button_pressed:

.. rst-class:: classref-signal

**button_pressed**\ (\ action_name\: :ref:`String<class_String>`\ ) :ref:`🔗<class_XRController3D_signal_button_pressed>`

បញ្ចេញនៅពេលប៊ូតុងមួយនៅលើឧបករណ៍បញ្ជានេះត្រូវបានចុច។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_signal_button_released:

.. rst-class:: classref-signal

**button_released**\ (\ action_name\: :ref:`String<class_String>`\ ) :ref:`🔗<class_XRController3D_signal_button_released>`

បញ្ចេញនៅពេលប៊ូតុងមួយនៅលើឧបករណ៍បញ្ជានេះត្រូវបានលែង។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_signal_input_float_changed:

.. rst-class:: classref-signal

**input_float_changed**\ (\ action_name\: :ref:`String<class_String>`, value\: :ref:`float<class_float>`\ ) :ref:`🔗<class_XRController3D_signal_input_float_changed>`

បញ្ចេញនៅពេល trigger ឬធាតុបញ្ចូលស្រដៀងគ្នានៅលើឧបករណ៍បញ្ជានេះផ្លាស់ប្តូរតម្លៃ។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_signal_input_vector2_changed:

.. rst-class:: classref-signal

**input_vector2_changed**\ (\ action_name\: :ref:`String<class_String>`, value\: :ref:`Vector2<class_Vector2>`\ ) :ref:`🔗<class_XRController3D_signal_input_vector2_changed>`

បញ្ចេញនៅពេល thumbstick ឬ thumbpad នៅលើឧបករណ៍បញ្ជានេះត្រូវបានរំកិល។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_signal_profile_changed:

.. rst-class:: classref-signal

**profile_changed**\ (\ role\: :ref:`String<class_String>`\ ) :ref:`🔗<class_XRController3D_signal_profile_changed>`

បញ្ចេញនៅពេលទម្រង់អន្តរកម្ម (interaction profile) នៅលើឧបករណ៍បញ្ជានេះត្រូវបានផ្លាស់ប្តូរ។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាវិធីសាស្ត្រ
---------------------

.. _class_XRController3D_method_get_float:

.. rst-class:: classref-method

:ref:`float<class_float>` **get_float**\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| :ref:`🔗<class_XRController3D_method_get_float>`

ត្រឡប់តម្លៃជាលេខសម្រាប់ធាតុបញ្ចូលដែលមានឈ្មោះ ``name`` ដែលបានផ្តល់ឱ្យ។ នេះត្រូវបានប្រើសម្រាប់ trigger និងឧបករណ៍ចាប់សញ្ញាការក្តាប់ (grip sensors)។

\ **ចំណាំ៖** :ref:`XRInterface<class_XRInterface>` បច្ចុប្បន្នកំណត់ ``name`` សម្រាប់ធាតុបញ្ចូលនីមួយៗ។ ក្នុងករណី OpenXR ទាំងនេះគឺជាឈ្មោះនៃសកម្មភាពនៅក្នុង action set បច្ចុប្បន្ន។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_method_get_input:

.. rst-class:: classref-method

:ref:`Variant<class_Variant>` **get_input**\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| :ref:`🔗<class_XRController3D_method_get_input>`

ត្រឡប់ :ref:`Variant<class_Variant>` សម្រាប់ធាតុបញ្ចូលដែលមានឈ្មោះ ``name`` ដែលបានផ្តល់ឱ្យ។ វាដំណើរការសម្រាប់ប្រភេទធាតុបញ្ចូលណាមួយ ហើយ variant នឹងត្រូវបានកំណត់ប្រភេទយោងតាមការកំណត់រចនាសម្ព័ន្ធសកម្មភាព។

\ **ចំណាំ៖** :ref:`XRInterface<class_XRInterface>` បច្ចុប្បន្នកំណត់ ``name`` សម្រាប់ធាតុបញ្ចូលនីមួយៗ។ ក្នុងករណី OpenXR ទាំងនេះគឺជាឈ្មោះនៃសកម្មភាពនៅក្នុង action set បច្ចុប្បន្ន។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_method_get_tracker_hand:

.. rst-class:: classref-method

:ref:`TrackerHand<enum_XRPositionalTracker_TrackerHand>` **get_tracker_hand**\ (\ ) |const| :ref:`🔗<class_XRController3D_method_get_tracker_hand>`

ត្រឡប់ដៃដែលកំពុងកាន់ឧបករណ៍បញ្ជានេះ ប្រសិនបើដឹង។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_method_get_vector2:

.. rst-class:: classref-method

:ref:`Vector2<class_Vector2>` **get_vector2**\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| :ref:`🔗<class_XRController3D_method_get_vector2>`

ត្រឡប់ :ref:`Vector2<class_Vector2>` សម្រាប់ធាតុបញ្ចូលដែលមានឈ្មោះ ``name`` ដែលបានផ្តល់ឱ្យ។ នេះត្រូវបានប្រើសម្រាប់ thumbstick និង thumbpad ដែលមាននៅលើឧបករណ៍បញ្ជាជាច្រើន។

\ **ចំណាំ៖** :ref:`XRInterface<class_XRInterface>` បច្ចុប្បន្នកំណត់ ``name`` សម្រាប់ធាតុបញ្ចូលនីមួយៗ។ ក្នុងករណី OpenXR ទាំងនេះគឺជាឈ្មោះនៃសកម្មភាពនៅក្នុង action set បច្ចុប្បន្ន។

.. rst-class:: classref-item-separator

----

.. _class_XRController3D_method_is_button_pressed:

.. rst-class:: classref-method

:ref:`bool<class_bool>` **is_button_pressed**\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const| :ref:`🔗<class_XRController3D_method_is_button_pressed>`

ត្រឡប់ ``true`` ប្រសិនបើប៊ូតុងដែលមានឈ្មោះ ``name`` ដែលបានផ្តល់ឱ្យត្រូវបានចុច។

\ **ចំណាំ៖** :ref:`XRInterface<class_XRInterface>` បច្ចុប្បន្នកំណត់ ``name`` សម្រាប់ធាតុបញ្ចូលនីមួយៗ។ ក្នុងករណី OpenXR ទាំងនេះគឺជាឈ្មោះនៃសកម្មភាពនៅក្នុង action set បច្ចុប្បន្ន។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
