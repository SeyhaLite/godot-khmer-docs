.. _doc_godot_architecture_diagram:

ទិដ្ឋភាពទូទៅនៃស្ថាបត្យកម្ម Godot
================================

ដ្យាក្រាមខាងក្រោមពិពណ៌នាអំពីទិដ្ឋភាពសំខាន់ៗបំផុតនៃស្ថាបត្យកម្មរបស់ Godot។
វាមិនត្រូវបានរចនាឡើងដើម្បីឱ្យគ្របដណ្តប់ទាំងស្រុងនោះទេ ដោយមានគោលបំណងគ្រាន់តែផ្តល់ទិដ្ឋភាពទូទៅកម្រិតខ្ពស់អំពី
សមាសធាតុសំខាន់ៗ និងទំនាក់ទំនងរវាងពួកវាប៉ុណ្ណោះ។

.. figure:: img/godot-architecture-diagram.webp
   :alt: ដ្យាក្រាមនៃស្ថាបត្យកម្ម Godot; បែងចែកជាបីស្រទាប់ (ពីលើចុះក្រោម៖ ស្រទាប់ Scene, ស្រទាប់ Server, និងស្រទាប់ Drivers & Platform interface) ដោយមាន Core និង Main បំបែកនៅផ្នែកខាងស្តាំ ព្រោះពួកវាធ្វើអន្តរកម្មជាមួយគ្រប់ស្រទាប់ទាំងអស់។

   រូបភាពដោយ៖ `Hendrik Brucker <https://github.com/Geometror/godot-architecture-diagram>`__

ស្រទាប់ Scene (Scene Layer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

ស្រទាប់ Scene គឺជាកម្រិតខ្ពស់បំផុតនៃស្ថាបត្យកម្មរបស់ Godot ដែលផ្តល់នូវប្រព័ន្ធ scene ដែលជាវិធីចម្បងក្នុងការបង្កើត និងរៀបចំរចនាសម្ព័ន្ធកម្មវិធី ឬហ្គេមរបស់អ្នក។
សូមមើល :ref:`class_SceneTree` / :ref:`doc_scene_tree` និង :ref:`class_Node` សម្រាប់ព័ត៌មានបន្ថែម។

កូដប្រភពដែលត្រូវគ្នា៖ `/scene/* <https://github.com/godotengine/godot/tree/master/scene>`__

ស្រទាប់ Server (Server Layer)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សមាសធាតុ Server អនុវត្តប្រព័ន្ធរងភាគច្រើនរបស់ Godot (rendering, សំឡេង, រូបវិទ្យា ។ល។)។ ពួកវាគឺជា singleton objects ដែលត្រូវបានចាប់ផ្តើមនៅពេលម៉ាស៊ីនហ្គេមដំណើរការ។

`ហេតុអ្វីបានជា Godot ប្រើ servers និង RIDs? <https://godotengine.org/article/why-does-godot-use-servers-and-rids>`__

កូដប្រភពដែលត្រូវគ្នា៖ `/servers/* <https://github.com/godotengine/godot/tree/master/servers>`__

Drivers / ចំណុចប្រទាក់វេទិកា (Platform Interface)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ស្រទាប់នេះបំប្លែងព័ត៌មានលម្អិតកម្រិតទាបដែលជាក់លាក់ចំពោះវេទិកា ដោយមាន drivers សម្រាប់ graphics APIs, audio backends និងចំណុចប្រទាក់ប្រព័ន្ធប្រតិបត្តិការ
(ការអនុវត្ត :ref:`class_OS` និង :ref:`class_DisplayServer` ទាំងអស់ដែលជាក់លាក់ចំពោះវេទិកា)។

កូដប្រភពដែលត្រូវគ្នា៖ `/drivers/* <https://github.com/godotengine/godot/tree/master/drivers>`__ និង `/platform/* <https://github.com/godotengine/godot/tree/master/platform>`__

Core
~~~~

Core របស់ម៉ាស៊ីនហ្គេមមានមុខងារសំខាន់ៗ និងរចនាសម្ព័ន្ធទិន្នន័យដែលប្រើប្រាស់ទូទាំងម៉ាស៊ីនហ្គេម
ដូចជា :ref:`class_Object` និង :ref:`class_ClassDB`, :ref:`ការគ្រប់គ្រងអង្គចងចាំ <doc_core_types>`, :ref:`containers <doc_core_types>`, file I/O, :ref:`Variant <doc_variant_class>` និង :ref:`ឧបករណ៍ប្រើប្រាស់ផ្សេងទៀត <doc_common_engine_methods_and_macros>`។

កូដប្រភពដែលត្រូវគ្នា៖ `/core/* <https://github.com/godotengine/godot/tree/master/core>`__

Main
~~~~

សមាសធាតុ Main ទទួលខុសត្រូវក្នុងការចាប់ផ្តើម និងគ្រប់គ្រងវដ្តជីវិតរបស់ម៉ាស៊ីនហ្គេម រួមទាំងការចាប់ផ្តើម ការបិទ និង main loop។ សូមមើល :ref:`class_MainLoop` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

កូដប្រភពដែលត្រូវគ្នា៖ `/main/* <https://github.com/godotengine/godot/tree/master/main>`__
