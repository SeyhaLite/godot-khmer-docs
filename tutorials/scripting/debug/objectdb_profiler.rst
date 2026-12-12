.. _doc_objectdb_profiler:

ការប្រើប្រាស់ ObjectDB profiler
===============================

ចាប់តាំងពី Godot 4.6 មក មានផ្ទាំង **ObjectDB Profiler** ថ្មីមួយនៅក្នុងផ្ទាំង Debugger ខាងក្រោម។
Profiler នេះអនុញ្ញាតឱ្យអ្នកថតទុក (snapshots) នូវស្ថានភាពបច្ចុប្បន្ននៃ ObjectDB
ដែលជាមូលដ្ឋានទិន្នន័យដែលមានផ្ទុករាល់ថ្នាក់ដែលក្លាយពី :ref:`class_object`
ដែលត្រូវបានបែងចែកអង្គចងចាំនាពេលបច្ចុប្បន្ន។ នេះមានប្រយោជន៍សម្រាប់ការកំណត់អត្តសញ្ញាណ memory leaks
និងការយល់ដឹងអំពីការប្រើប្រាស់អង្គចងចាំនៃគម្រោងរបស់អ្នក។

លើសពីនេះ ឧបករណ៍នេះអាចមើលឃើញភាពខុសគ្នារវាង snapshots ពីរ។
នេះអាចត្រូវបានប្រើដើម្បីកំណត់អត្តសញ្ញាណភាពប្រសើរឡើង ឬការថយចុះនៃការប្រើប្រាស់អង្គចងចាំបន្ទាប់ពី
ធ្វើការផ្លាស់ប្តូរចំពោះគម្រោងរបស់អ្នក។ ការកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំអាចនាំឱ្យដំណើរការកាន់តែប្រសើរឡើង
សូម្បីតែក្នុងករណីដែលអង្គចងចាំមិនមែនជាភាពរាំងស្ទះ (bottleneck) ក៏ដោយ។ ដោយការកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ
អ្នកអាចធ្វើការបែងចែកអង្គចងចាំ (allocations) តិចជាងមុន ដែលអាចជាប្រតិបត្តិការដែលចំណាយធនធានច្រើន
ជាពិសេសប្រសិនបើត្រូវបានអនុវត្តក្នុងបរិមាណច្រើនអំឡុងពេលលេងហ្គេម។

.. seealso::

   សូមមើល :ref:`doc_node_alternatives` សម្រាប់ព័ត៌មានស្តីពីការប្រើប្រាស់ជម្រើសដែលស្រាលជាង
   ជំនួសឱ្យ nodes ដែលអាចជួយកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំនៅក្នុងគម្រោងរបស់អ្នក។

.. warning::

    ObjectDB profiler **មិន** តាមដានគ្រប់ផ្នែកនៃអង្គចងចាំដែលប្រើដោយ engine ឬ
    ដោយបណ្ណាល័យខាងក្រៅនោះទេ។ ថ្នាក់ engine ដើម (native) ដែលមិនត្រូវបានបង្ហាញទៅកាន់ scripting
    API នឹងមិនលេចឡើងនៅក្នុង snapshots ឡើយ។

    សូមពិចារណាប្រើឧបករណ៍ memory profiling ខាងក្រៅ ប្រសិនបើអ្នកត្រូវការចូលប្រើព័ត៌មាននេះ។

ការប្រើប្រាស់
-------------

បើកផ្ទាំង ObjectDB Profiler នៅក្នុងផ្ទាំងខាងក្រោម :menu:`Debugger`។
អ្នកនឹងមកដល់ទំព័រសង្ខេប (summary page) ដែលមិនទាន់មាន snapshots ត្រូវបានថតទុកនៅឡើយទេ។

.. figure:: img/objectdb_profiler_summary_no_snapshots.webp
   :align: center
   :alt: សេចក្តីសង្ខេប ObjectDB profiler ដែលមិនទាន់មាន snapshots ត្រូវបានថតទុក

   សេចក្តីសង្ខេប ObjectDB profiler ដែលមិនទាន់មាន snapshots ត្រូវបានថតទុក

ដំណើរការគម្រោង បន្ទាប់មកទៅដល់ចំណុចដែលអ្នកចង់ថត snapshot
(ឧទាហរណ៍ បន្ទាប់ពីផ្ទុក level មួយ)។ ចុច :button:`Take ObjectDB Snapshot`
ដើម្បីថត snapshot នៅចំណុចពេលវេលាបច្ចុប្បន្ន។ ប្រសិនបើប៊ូតុងលេចឡើងជាពណ៌ប្រផេះ
សូមប្រាកដថាគម្រោងកំពុងដំណើរការជាមុនសិន។

.. figure:: img/objectdb_profiler_summary_snapshot.webp
   :align: center
   :alt: សេចក្តីសង្ខេប ObjectDB profiler ដែលមាន snapshot មួយត្រូវបានថតទុក

   សេចក្តីសង្ខេប ObjectDB profiler ដែលមាន snapshot មួយត្រូវបានថតទុក

អ្នកអាចថត snapshots ច្រើនដងក្នុងអំឡុងពេលដំណើរការគម្រោងតែមួយ។
លើសពីនេះ អ្នកអាចចុចកណ្តុរស្តាំលើ snapshot នៅក្នុងបញ្ជី snapshot ដើម្បីប្តូរឈ្មោះវា
បង្ហាញវានៅក្នុង file manager ឬលុបវាចោល។

.. tip::

    វាជាគំនិតល្អក្នុងការប្តូរឈ្មោះ snapshots
    បន្ទាប់ពីថតពួកវារួច ដើម្បីផ្តល់ឈ្មោះដែលពិពណ៌នាច្បាស់លាស់ (ឧ. ``before_optimization``,
    ``after_optimization``)។ ដោយមិនគិតពីឈ្មោះ កាលបរិច្ឆេទដែល snapshot
    ត្រូវបានថតនៅតែត្រូវបានរក្សាទុកនៅក្នុងឯកសារ snapshot ខ្លួនឯង។

    ឯកសារ Snapshot មានផ្នែកបន្ថែម ``.odb_snapshot`` ហើយមានទីតាំងនៅក្នុង
    ``user://objectdb_snapshots/`` (សូមមើលព័ត៌មានលម្អិត :ref:`Data paths <doc_data_paths_accessing_persistent_user_data>`)។
    ឯកសារទាំងនេះអាចចម្លងឆ្លងឧបករណ៍ដោយសុវត្ថិភាព ព្រោះវាឯករាជ្យពីវេទិកា (platform-independent)។

ការមើលភាពខុសគ្នារវាង snapshots
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

បន្ទាប់ពីថតយ៉ាងហោចណាស់ពីរ snapshots ម៉ឺនុយទម្លាក់ចុះ :menu:`Diff Against` នឹងអាច
ប្រើប្រាស់បាន។ នៅទីនេះ អ្នកអាចជ្រើសរើស snapshot ផ្សេងទៀតដើម្បីប្រៀបធៀបជាមួយ snapshot
ដែលបានជ្រើសរើសបច្ចុប្បន្ន។

.. figure:: img/objectdb_profiler_summary_diff_against.webp
   :align: center
   :alt: ម៉ឺនុយទម្លាក់ចុះ Diff Against នៅជ្រុងខាងក្រោមផ្នែកខាងឆ្វេងនៃ ObjectDB profiler

   ម៉ឺនុយទម្លាក់ចុះ Diff Against នៅជ្រុងខាងក្រោមផ្នែកខាងឆ្វេងនៃ ObjectDB profiler

បន្ទាប់មក ទំព័រសង្ខេបនឹងបង្ហាញពីភាពខុសគ្នារវាង snapshots ទាំងពីរ៖

.. figure:: img/objectdb_profiler_summary_snapshot_diff.webp
   :align: center
   :alt: Snapshots ពីរកំពុងត្រូវបានប្រៀបធៀបនៅក្នុងផ្ទាំង Summary

   Snapshots ពីរកំពុងត្រូវបានប្រៀបធៀបនៅក្នុងផ្ទាំង Summary

ចំណុចនេះក៏អនុវត្តចំពោះគ្រប់ផ្ទាំងផ្សេងទៀតនៅក្នុង ObjectDB profiler ផងដែរ ដែលនឹងបង្ហាញ
ភាពខុសគ្នារវាង snapshots ទាំងពីរនៅក្នុងជួរឈរបន្ថែម។

Classes
^^^^^^^

នៅក្នុងផ្ទាំង Classes អ្នកអាចមើលថាតើមាន instances ប៉ុន្មាននៃថ្នាក់នីមួយៗត្រូវបាន
បង្កើតនៅពេលដែល snapshot ត្រូវបានថត៖

.. figure:: img/objectdb_profiler_classes.webp
   :align: center
   :alt: Snapshot មួយកំពុងត្រូវបានមើលនៅក្នុងផ្ទាំង Classes

   Snapshot មួយកំពុងត្រូវបានមើលនៅក្នុងផ្ទាំង Classes

នៅពេលស្ថិតក្នុង diff mode វានឹងបង្ហាញចំនួន class instance សម្រាប់ snapshot ដែលបានជ្រើសរើស
បច្ចុប្បន្ន (ជួរឈរ A) និង snapshot ដែលកំពុងត្រូវបានប្រៀបធៀបជាមួយ (ជួរឈរ B)។
វាក៏នឹងបង្ហាញភាពខុសគ្នានៃចំនួន instance នៅក្នុងជួរឈរ Delta ផងដែរ។

.. figure:: img/objectdb_profiler_classes_diff.webp
   :align: center
   :alt: Snapshots ពីរកំពុងត្រូវបានប្រៀបធៀបនៅក្នុងផ្ទាំង Classes។ នៅទីនេះ ជួរឈរ A គឺ ``second_session`` ជួរឈរ B គឺ ``first_session``

   Snapshots ពីរកំពុងត្រូវបានប្រៀបធៀបនៅក្នុងផ្ទាំង Classes។ នៅទីនេះ ជួរឈរ A គឺ ``second_session`` ជួរឈរ B គឺ ``first_session``

អ្នកអាចចុចលើថ្នាក់មួយនៅក្នុងបញ្ជីនៅខាងស្តាំដើម្បីមើលវានៅក្នុង inspector។

.. figure:: img/objectdb_profiler_classes_inspector.webp
   :align: center
   :alt: Class instance ដែលបានជ្រើសរើសកំពុងត្រូវបានមើលនៅក្នុង inspector

   Class instance ដែលបានជ្រើសរើសកំពុងត្រូវបានមើលនៅក្នុង inspector

.. tip::

   ការមើល instances ជាមុននៅក្នុង inspector ក៏មាននៅក្នុងផ្ទាំងផ្សេងទៀតផងដែរ
   (Nodes, Objects, និង RefCounted)។

Objects
^^^^^^^

ផ្ទាំង Objects គឺស្រដៀងគ្នា ប៉ុន្តែខុសគ្នាត្រង់វិធីដែលវាបង្ហាញទិន្នន័យ។ នៅទីនេះ
រាល់ instance ត្រូវបានរាយតាមលំដាប់លំដោយ ជំនួសឱ្យការដាក់ជាក្រុមតាមថ្នាក់។
នៅពេលជ្រើសរើស object មួយ អ្នកនឹងឃើញបញ្ជីនៃ objects ផ្សេងទៀតដែលវាយោងទៅកាន់
នៅខាងស្តាំ (:menu:`Outbound References`) ក៏ដូចជាបញ្ជីនៃ objects
ដែលកំពុងយោងមកកាន់វា (:menu:`Inbound References`)។

នេះអនុញ្ញាតឱ្យអ្នកមើល objects តាមរបៀប "top-down" (មើលថាតើ objects អ្វីខ្លះ
ដែល object មួយយោងទៅកាន់) ឬតាមរបៀប "bottom-up" (មើលថាតើ objects អ្វីខ្លះ
ដែលយោងមកកាន់ object មួយ)។

.. figure:: img/objectdb_profiler_objects_top_down.webp
   :align: center
   :alt: ផ្ទាំង Objects កំពុងត្រូវបានប្រើដើម្បីមើល objects តាមរបៀប "top-down"

   ផ្ទាំង Objects កំពុងត្រូវបានប្រើដើម្បីមើល objects តាមរបៀប "top-down"

នៅក្នុងរូបភាពខាងលើ ការចុចលើ object ``default_font`` នៅក្នុងបញ្ជីនឹង
ប្តូរទិដ្ឋភាពទៅកាន់ទស្សនៈនៃ object នោះ។ Object នេះកំពុងត្រូវបាន
យោងដោយ objects ផ្សេងទៀតជាច្រើនផងដែរ ដែលប្តូរទៅជាទស្សនៈ "bottom-up" យ៉ាងមានប្រសិទ្ធភាព។

.. figure:: img/objectdb_profiler_objects_bottom_up.webp
   :align: center
   :alt: ផ្ទាំង Objects កំពុងត្រូវបានប្រើដើម្បីមើល objects តាមរបៀប "bottom-up"

   ផ្ទាំង Objects កំពុងត្រូវបានប្រើដើម្បីមើល objects តាមរបៀប "bottom-up"

Nodes
^^^^^

បន្ទាប់មក ផ្ទាំង Nodes បង្ហាញ scene tree នៅពេលដែល snapshot ត្រូវបានថត។

.. figure:: img/objectdb_profiler_nodes.webp
   :align: center
   :alt: ផ្ទាំង Nodes កំពុងត្រូវបានប្រើដើម្បីមើល scene tree

   ផ្ទាំង Nodes កំពុងត្រូវបានប្រើដើម្បីមើល scene tree

ផ្ទាំងនេះគួរឱ្យចាប់អារម្មណ៍ជាពិសេសនៅក្នុង diff view ព្រោះវាគាំទ្រការបង្ហាញ
ភាពខុសគ្នារវាង snapshots ទាំងពីរតាមរបៀបដែលមើលឃើញកាន់តែច្បាស់។
នៅពេល :button:`Combined Diff` មិនត្រូវបានធីក អ្នកអាចមើលឃើញភាពខុសគ្នាទន្ទឹមគ្នា។

.. figure:: img/objectdb_profiler_nodes_diff_separate.webp
   :align: center
   :alt: ទិដ្ឋភាព diff ដាច់ដោយឡែកនៅក្នុងផ្ទាំង Nodes

   ទិដ្ឋភាព diff ដាច់ដោយឡែកនៅក្នុងផ្ទាំង Nodes

នៅពេល :button:`Combined Diff` ត្រូវបានធីក អ្នកអាចមើលឃើញភាពខុសគ្នាត្រូវបានបញ្ចូលគ្នា
ទៅក្នុងដើមឈើតែមួយ ដោយ nodes ដែលបានបន្ថែមត្រូវបានបន្លិចជាពណ៌បៃតង និង nodes ដែលបានដកចេញ
ត្រូវបានបន្លិចជាពណ៌ក្រហម។

.. figure:: img/objectdb_profiler_nodes_diff_combined.webp
   :align: center
   :alt: ទិដ្ឋភាព diff រួមបញ្ចូលគ្នានៅក្នុងផ្ទាំង Nodes

   ទិដ្ឋភាព diff រួមបញ្ចូលគ្នានៅក្នុងផ្ទាំង Nodes

លើសពីនេះ អ្នកអាចមើលបញ្ជីនៃ orphan nodes (nodes ដែលមិនត្រូវបានភ្ជាប់ទៅ
scene tree root) នៅចុងបញ្ចប់នៃទិដ្ឋភាព tree។ អ្នកអាចមើលវា
កាន់តែងាយស្រួលដោយបង្រួម root node ព្រោះទាំងនេះត្រូវបានរាយនៅខាងក្រៅ
scene tree ចម្បង។

.. figure:: img/objectdb_profiler_nodes_orphan.webp
   :align: center
   :alt: Orphan nodes នៅចុងបញ្ចប់នៃ nodes tree នៅក្នុង ObjectDB profiler

   Orphan nodes នៅចុងបញ្ចប់នៃ nodes tree នៅក្នុង ObjectDB profiler

RefCounted
^^^^^^^^^^

ផ្ទាំងចុងក្រោយគឺផ្ទាំង RefCounted។ ផ្ទាំងនេះគឺស្រដៀងទៅនឹងផ្ទាំង Objects
ដែរ ប៉ុន្តែវាបង្ហាញចំនួន reference នៃថ្នាក់ដែលក្លាយពី :ref:`class_refcounted`
ដោយផ្ទាល់នៅក្នុងតារាង។ តារាងមានជួរឈរបួន៖

- **Native Refs:** ចំនួន native engine references ទៅកាន់ object។
- **ObjectDB Refs:** ចំនួន ObjectDB references ទៅកាន់ object។
- **Total Refs:** ផលបូកនៃ native references និង ObjectDB references។
- **ObjectDB Cycles:** ចំនួន circular references ដែលបានរកឃើញ។

នៅពេលស្ថិតក្នុង diff view snapshot B តែងតែត្រូវបានរាយ *នៅខាងលើ* snapshot A
ប្រសិនបើ RefCounted instance មាននៅក្នុង snapshots ទាំងពីរ។

បញ្ជីនៅខាងស្តាំបង្ហាញព័ត៌មានលម្អិតអំពី instance ដែលបានជ្រើសរើស
រួមទាំងបញ្ជីនៃ references និងថាតើទាំងនេះជាស្ទួន (duplicates) ឬអត់។

.. figure:: img/objectdb_profiler_refcounted.webp
   :align: center
   :alt: ផ្ទាំង RefCounted កំពុងត្រូវបានប្រើដើម្បីមើល RefCounted instances

   ផ្ទាំង RefCounted កំពុងត្រូវបានប្រើដើម្បីមើល RefCounted instances

.. note::

   ផ្ទាំង RefCounted **មិន** រាយ objects ដែលក្លាយដោយផ្ទាល់ពី
   :ref:`class_object` នោះទេ ព្រោះទាំងនេះមិនប្រើ reference counting ឡើយ។
