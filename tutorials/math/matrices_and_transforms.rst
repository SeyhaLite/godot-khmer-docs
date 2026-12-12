.. _doc_matrices_and_transforms:

ម៉ាទ្រីស និង Transform (Matrices and transforms)
================================================

សេចក្តីផ្តើម
------------

មុននឹងអានមេរៀននេះ យើងសូមណែនាំឱ្យអ្នកអាន និងស្វែងយល់ឱ្យបានច្បាស់លាស់នូវមេរៀន :ref:`doc_vector_math` ជាមុនសិន ព្រោះមេរៀននេះតម្រូវឱ្យមានចំណេះដឹងអំពីវ៉ិចទ័រ។

មេរៀននេះនិយាយអំពី *ការបម្លែង (transformations)* និងរបៀបដែលយើងតំណាងឱ្យពួកវានៅក្នុង Godot ដោយប្រើម៉ាទ្រីស។ វាមិនមែនជាមគ្គុទ្ទេសក៍ស៊ីជម្រៅពេញលេញអំពីម៉ាទ្រីសទេ។ ភាគច្រើនការបម្លែងត្រូវបានអនុវត្តជាការរំកិលទីតាំង (translation), ការបង្វិល (rotation) និងការពង្រីកឬបង្រួម (scale) ដូច្នេះយើងនឹងផ្តោតលើរបៀបតំណាងឱ្យប្រតិបត្តិការទាំងនោះជាមួយម៉ាទ្រីស។

ភាគច្រើននៃមគ្គុទ្ទេសក៍នេះផ្តោតលើ 2D ដោយប្រើ :ref:`class_Transform2D` និង :ref:`class_Vector2` ប៉ុន្តែរបៀបដែលវាដំណើរការក្នុង 3D គឺស្រដៀងគ្នាខ្លាំងណាស់។

.. note:: ដូចដែលបានលើកឡើងក្នុងមេរៀនមុន វាជារឿងសំខាន់ដែលត្រូវចងចាំថានៅក្នុង Godot អ័ក្ស Y ចង្អុល *ចុះក្រោម* នៅក្នុង 2D។
          នេះគឺផ្ទុយពីរបៀបដែលសាលារៀនភាគច្រើនបង្រៀនពិជគណិតលីនេអ៊ែរ ដែលអ័ក្ស Y ចង្អុលឡើងលើ។

.. note:: ជាទូទៅ អ័ក្ស X មានពណ៌ក្រហម អ័ក្ស Y មានពណ៌បៃតង និងអ័ក្ស Z មានពណ៌ខៀវ។ មេរៀននេះត្រូវបានដាក់ពណ៌ដើម្បីផ្គូផ្គងនឹងទម្លាប់ទាំងនេះ ប៉ុន្តែយើងក៏នឹងតំណាងឱ្យវ៉ិចទ័រ origin ដោយពណ៌ខៀវផងដែរ។

សមាសធាតុម៉ាទ្រីស និង Identity matrix
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Identity matrix តំណាងឱ្យ transform ដែលគ្មានការរំកិលទីតាំង គ្មានការបង្វិល និងគ្មានការផ្លាស់ប្តូរមាត្រដ្ឋាន។ ចូរយើងចាប់ផ្តើមដោយពិនិត្យមើល identity matrix និងរបៀបដែលសមាសធាតុរបស់វាទាក់ទងនឹងរូបរាងដែលបង្ហាញជាក់ស្តែង។

.. image:: img/matrices_and_transforms/identity.png

ម៉ាទ្រីសមានជួរដេក (rows) និងជួរឈរ (columns) ហើយម៉ាទ្រីសបម្លែងមានទម្លាប់ជាក់លាក់អំពីអ្វីដែលផ្នែកនីមួយៗធ្វើ។

នៅក្នុងរូបភាពខាងលើ យើងអាចឃើញថាវ៉ិចទ័រ X ពណ៌ក្រហមត្រូវបានតំណាងដោយជួរឈរទីមួយនៃម៉ាទ្រីស ហើយវ៉ិចទ័រ Y ពណ៌បៃតងត្រូវបានតំណាងដោយជួរឈរទីពីរដូចគ្នា។ ការផ្លាស់ប្តូរជួរឈរនឹងផ្លាស់ប្តូរវ៉ិចទ័រទាំងនេះ។ យើងនឹងឃើញពីរបៀបដែលពួកវាអាចត្រូវបានកែប្រែក្នុងឧទាហរណ៍ពីរបីបន្ទាប់។

អ្នកមិនគួរព្រួយបារម្ភអំពីការកែប្រែជួរដេកដោយផ្ទាល់ទេ ព្រោះជាធម្មតាយើងធ្វើការជាមួយជួរឈរ។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកអាចគិតអំពីជួរដេកនៃម៉ាទ្រីសថាជាការបង្ហាញថាតើវ៉ិចទ័រណាខ្លះដែលរួមចំណែកដល់ការផ្លាស់ទីក្នុងទិសដៅជាក់លាក់មួយ។

នៅពេលយើងសំដៅទៅលើតម្លៃមួយដូចជា ``t.x.y`` នោះគឺជាសមាសធាតុ Y នៃវ៉ិចទ័រជួរឈរ X។ ម្យ៉ាងវិញទៀត គឺផ្នែកខាងក្រោមខាងឆ្វេងនៃម៉ាទ្រីស។ ស្រដៀងគ្នានេះដែរ ``t.x.x`` គឺខាងលើខាងឆ្វេង ``t.y.x`` គឺខាងលើខាងស្តាំ និង ``t.y.y`` គឺខាងក្រោមខាងស្តាំ ដែល ``t`` គឺជា Transform2D។

ការពង្រីកឬបង្រួមម៉ាទ្រីសបម្លែង (Scaling)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការអនុវត្តមាត្រដ្ឋាន (scale) គឺជាប្រតិបត្តិការមួយដែលងាយស្រួលយល់បំផុត។ ចូរយើងចាប់ផ្តើមដោយដាក់រូបសញ្ញា Godot នៅពីក្រោមវ៉ិចទ័ររបស់យើង ដើម្បីឱ្យយើងអាចមើលឃើញផលប៉ះពាល់លើវត្ថុមួយដោយផ្ទាល់ភ្នែក៖

.. image:: img/matrices_and_transforms/identity-godot.png

ឥឡូវនេះ ដើម្បីពង្រីកម៉ាទ្រីស អ្វីដែលយើងត្រូវធ្វើគឺគុណសមាសធាតុនីមួយៗនឹងមាត្រដ្ឋានដែលយើងចង់បាន។ ចូរយើងពង្រីកវាឡើង 2 ដង។ 1 គុណ 2 ក្លាយជា 2 ហើយ 0 គុណ 2 ក្លាយជា 0 ដូច្នេះយើងទទួលបានលទ្ធផលនេះ៖

.. image:: img/matrices_and_transforms/scale.png

ដើម្បីធ្វើការនេះនៅក្នុងកូដ យើងគុណវ៉ិចទ័រនីមួយៗ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = Transform2D()
    # Scale
    t.x *= 2
    t.y *= 2
    transform = t # Change the node's transform to what we calculated.

 .. code-tab:: csharp

    Transform2D t = Transform2D.Identity;
    // Scale
    t.X *= 2;
    t.Y *= 2;
    Transform = t; // Change the node's transform to what we calculated.

ប្រសិនបើយើងចង់ត្រឡប់វាទៅមាត្រដ្ឋានដើមវិញ យើងអាចគុណសមាសធាតុនីមួយៗនឹង 0.5។ នោះគឺស្ទើរតែទាំងអស់អំពីការពង្រីកឬបង្រួមម៉ាទ្រីសបម្លែង។

ដើម្បីគណនាមាត្រដ្ឋានរបស់វត្ថុពីម៉ាទ្រីសបម្លែងដែលមានស្រាប់ អ្នកអាចប្រើ ``length()`` លើវ៉ិចទ័រជួរឈរនីមួយៗ។

.. note:: នៅក្នុងគម្រោងជាក់ស្តែង អ្នកអាចប្រើវិធីសាស្ត្រ ``scaled()`` ដើម្បីធ្វើការពង្រីកឬបង្រួម។

ការបង្វិលម៉ាទ្រីសបម្លែង (Rotating)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

យើងនឹងចាប់ផ្តើមតាមរបៀបដូចមុន ដោយដាក់រូបសញ្ញា Godot នៅពីក្រោម identity matrix៖

.. image:: img/matrices_and_transforms/identity-godot.png

ជាឧទាហរណ៍ ចូរសន្មតថាយើងចង់បង្វិលរូបសញ្ញា Godot របស់យើងតាមទ្រនិចនាឡិកា 90 ដឺក្រេ។ ឥឡូវនេះ អ័ក្ស X ចង្អុលទៅស្តាំ ហើយអ័ក្ស Y ចង្អុលចុះក្រោម។ ប្រសិនបើយើងបង្វិលវានៅក្នុងគំនិតរបស់យើង យើងនឹងឃើញដោយតក្កវិជ្ជាថា អ័ក្ស X ថ្មីគួរតែចង្អុលចុះក្រោម ហើយអ័ក្ស Y ថ្មីគួរតែចង្អុលទៅឆ្វេង។

អ្នកអាចស្រមៃថាអ្នកចាប់ទាំងរូបសញ្ញា Godot និងវ៉ិចទ័ររបស់វា រួចបង្វិលវាជុំវិញចំណុចកណ្តាល។ នៅកន្លែងណាដែលអ្នកបញ្ចប់ការបង្វិល ទិសដៅនៃវ៉ិចទ័រកំណត់ថាតើម៉ាទ្រីសនោះជាអ្វី។

យើងត្រូវតំណាងឱ្យ "ចុះក្រោម" និង "ឆ្វេង" ក្នុងកូអរដោនេធម្មតា ដូច្នេះមានន័យថាយើងនឹងកំណត់ X ទៅ (0, 1) និង Y ទៅ (-1, 0)។ តម្លៃទាំងនេះក៏ជាតម្លៃនៃ ``Vector2.DOWN`` និង ``Vector2.LEFT`` ផងដែរ។ នៅពេលយើងធ្វើដូចនេះ យើងទទួលបានលទ្ធផលដែលចង់បាននៃការបង្វិលវត្ថុ៖

.. image:: img/matrices_and_transforms/rotate1.png

ប្រសិនបើអ្នកពិបាកយល់ចំណុចខាងលើ សូមសាកល្បងលំហាត់នេះ៖ កាត់ក្រដាសរាងការ៉េមួយ គូរវ៉ិចទ័រ X និង Y ពីលើវា ដាក់វានៅលើក្រដាសក្រាហ្វ រួចបង្វិលវា ហើយកត់សម្គាល់ចំណុចចុង។

ដើម្បីអនុវត្តការបង្វិលក្នុងកូដ យើងត្រូវចេះគណនាតម្លៃតាមកម្មវិធី។ រូបភាពនេះបង្ហាញពីរូបមន្តដែលត្រូវការដើម្បីគណនាម៉ាទ្រីសបម្លែងពីមុំបង្វិល។ កុំបារម្ភប្រសិនបើផ្នែកនេះហាក់ដូចជាស្មុគស្មាញ ខ្ញុំសន្យាថាវាជាផ្នែកពិបាកបំផុតដែលអ្នកត្រូវដឹង។

.. image:: img/matrices_and_transforms/rotate2.png

.. note::

   Godot តំណាងឱ្យការបង្វិលទាំងអស់ជាមួយរ៉ាដ្យង់ (radians) មិនមែនដឺក្រេទេ។
   ការបង្វិលពេញមួយជុំគឺ ``TAU`` ឬ ``PI*2`` រ៉ាដ្យង់ ហើយមួយភាគបួននៃការបង្វិល 90 ដឺក្រេគឺ ``TAU/4`` ឬ ``PI/2`` រ៉ាដ្យង់។ ការធ្វើការជាមួយ ``TAU`` ជាធម្មតាផ្តល់នូវកូដដែលងាយស្រួលអានជាង។

.. note:: ចំណុចគួរឱ្យចាប់អារម្មណ៍៖ បន្ថែមពីលើការដែល Y ចង្អុល *ចុះក្រោម* នៅក្នុង Godot ការបង្វិលត្រូវបានតំណាងតាមទ្រនិចនាឡិកា។ នេះមានន័យថាគណិតវិទ្យា និងអនុគមន៍ត្រីកោណមាត្រទាំងអស់ដំណើរការដូចគ្នានឹងប្រព័ន្ធ Y-ចង្អុលឡើងលើ បង្វិលបញ្ច្រាសទ្រនិចនាឡិកា (CCW) ដែរ ព្រោះភាពខុសគ្នាទាំងនេះ "ទូទាត់គ្នា"។ អ្នកអាចគិតថាការបង្វិលក្នុងប្រព័ន្ធទាំងពីរគឺជាការបង្វិល "ពី X ទៅ Y"។

ដើម្បីធ្វើការបង្វិល 0.5 រ៉ាដ្យង់ (ប្រហែល 28.65 ដឺក្រេ) យើងជំនួសតម្លៃ 0.5 ចូលទៅក្នុងរូបមន្តខាងលើ ហើយគណនាដើម្បីរកថាតើតម្លៃពិតប្រាកដគួរតែជាអ្វី៖

.. image:: img/matrices_and_transforms/rotate3.png

ខាងក្រោមនេះជារបៀបដែលវាត្រូវបានធ្វើនៅក្នុងកូដ (ភ្ជាប់ស្គ្រីបទៅ Node2D)៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var rot = 0.5 # The rotation to apply.
    var t = Transform2D()
    t.x.x = cos(rot)
    t.y.y = cos(rot)
    t.x.y = sin(rot)
    t.y.x = -sin(rot)
    transform = t # Change the node's transform to what we calculated.

 .. code-tab:: csharp

    float rot = 0.5f; // The rotation to apply.
    Transform2D t = Transform2D.Identity;
    t.X.X = t.Y.Y = Mathf.Cos(rot);
    t.X.Y = t.Y.X = Mathf.Sin(rot);
    t.Y.X *= -1;
    Transform = t; // Change the node's transform to what we calculated.

ដើម្បីគណនាការបង្វិលរបស់វត្ថុពីម៉ាទ្រីសបម្លែងដែលមានស្រាប់ អ្នកអាចប្រើ ``atan2(t.x.y, t.x.x)`` ដែល t គឺជា Transform2D។

.. note:: នៅក្នុងគម្រោងជាក់ស្តែង អ្នកអាចប្រើវិធីសាស្ត្រ ``rotated()`` ដើម្បីធ្វើការបង្វិល។

Basis នៃម៉ាទ្រីសបម្លែង
~~~~~~~~~~~~~~~~~~~~~~

រហូតមកដល់ពេលនេះ យើងបានធ្វើការតែជាមួយវ៉ិចទ័រ ``x`` និង ``y`` ប៉ុណ្ណោះ ដែលទទួលបន្ទុកតំណាងឱ្យការបង្វិល មាត្រដ្ឋាន និង/ឬ shearing (កម្រិតខ្ពស់ ដែលនឹងបង្ហាញនៅចុងបញ្ចប់)។ វ៉ិចទ័រ X និង Y រួមគ្នាត្រូវបានគេហៅថា *basis* នៃម៉ាទ្រីសបម្លែង។ ពាក្យថា "basis" និង "basis vectors" គឺសំខាន់ណាស់ដែលត្រូវដឹង។

អ្នកប្រហែលជាបានកត់សម្គាល់ឃើញថា :ref:`class_Transform2D` ពិតជាមានតម្លៃ :ref:`class_Vector2` ចំនួនបីគឺ៖ ``x``, ``y`` និង ``origin``។ តម្លៃ ``origin`` មិនមែនជាផ្នែកនៃ basis ទេ ប៉ុន្តែវាជាផ្នែកនៃ transform ហើយយើងត្រូវការវាដើម្បីតំណាងឱ្យទីតាំង។ ចាប់ពីពេលនេះតទៅ យើងនឹងតាមដានវ៉ិចទ័រ origin នៅក្នុងឧទាហរណ៍ទាំងអស់។ អ្នកអាចគិតអំពី ``origin`` ថាជាជួរឈរមួយទៀត ប៉ុន្តែជារឿយៗវាល្អជាងក្នុងការគិតថាវាដាច់ដោយឡែកទាំងស្រុង។

សូមចំណាំថានៅក្នុង 3D Godot មានរចនាសម្ព័ន្ធ :ref:`class_Basis` ដាច់ដោយឡែកសម្រាប់ផ្ទុកតម្លៃ :ref:`class_Vector3` ទាំងបីនៃ basis ព្រោះកូដអាចស្មុគស្មាញ ហើយវាសមហេតុផលក្នុងការបំបែកវាចេញពី :ref:`class_Transform3D` (ដែលផ្សំឡើងដោយ :ref:`class_Basis` មួយ និង :ref:`class_Vector3` បន្ថែមមួយសម្រាប់ origin)។

ការរំកិលទីតាំងម៉ាទ្រីសបម្លែង (Translating)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការផ្លាស់ប្តូរវ៉ិចទ័រ origin ត្រូវបានគេហៅថា *translating* ម៉ាទ្រីសបម្លែង។ Translating គឺជាពាក្យបច្ចេកទេសសម្រាប់ "ការផ្លាស់ទី" វត្ថុ ប៉ុន្តែវាមិនពាក់ព័ន្ធនឹងការបង្វិលណាមួយឡើយ។

ចូរយើងធ្វើការតាមរយៈឧទាហរណ៍មួយដើម្បីជួយយល់អំពីចំណុចនេះ។ យើងនឹងចាប់ផ្តើមជាមួយ identity transform ដូចលើកមុន លើកលែងតែលើកនេះយើងនឹងតាមដានវ៉ិចទ័រ origin ផងដែរ។

.. image:: img/matrices_and_transforms/identity-origin.png

ប្រសិនបើយើងចង់ផ្លាស់ទីវត្ថុទៅទីតាំង (1, 2) យើងត្រូវកំណត់វ៉ិចទ័រ origin របស់វាទៅ (1, 2)៖

.. image:: img/matrices_and_transforms/translate.png

ក៏មានវិធីសាស្ត្រ ``translated_local()`` ផងដែរ ដែលអនុវត្តប្រតិបត្តិការខុសពីការបូក ឬផ្លាស់ប្តូរ ``origin`` ដោយផ្ទាល់។ វិធីសាស្ត្រ ``translated_local()`` នឹងរំកិលវត្ថុ *ធៀបនឹងការបង្វិលផ្ទាល់ខ្លួនរបស់វា*។ ឧទាហរណ៍ វត្ថុដែលបង្វិល 90 ដឺក្រេតាមទ្រនិចនាឡិកា នឹងផ្លាស់ទីទៅខាងស្តាំនៅពេល ``translated_local()`` ត្រូវបានហៅជាមួយ ``Vector2.UP``។ ដើម្បីរំកិល *ធៀបនឹងស៊ុមសកល/មេ (global/parent frame)* សូមប្រើ ``translated()`` ជំនួសវិញ។

.. note:: 2D របស់ Godot ប្រើកូអរដោនេដែលផ្អែកលើភីកសែល ដូច្នេះនៅក្នុងគម្រោងជាក់ស្តែង អ្នកនឹងចង់រំកិលទីតាំងរាប់រយឯកតា។

ការដាក់បញ្ចូលគ្នាទាំងអស់
~~~~~~~~~~~~~~~~~~~~~~~~

យើងនឹងអនុវត្តអ្វីៗគ្រប់យ៉ាងដែលយើងបានលើកឡើងរហូតមកដល់ពេលនេះទៅលើ transform តែមួយ។ ដើម្បីអនុវត្តតាម សូមបង្កើតគម្រោងមួយដែលមាន Sprite2D node ហើយប្រើរូបសញ្ញា Godot សម្រាប់ធនធាន texture។

ចូរយើងកំណត់ translation ទៅ (350, 150), បង្វិល -0.5 rad និងពង្រីក scale ដោយ 3។ ខ្ញុំបានបង្ហោះរូបភាពអេក្រង់ និងកូដដើម្បីបង្កើតវាឡើងវិញ ប៉ុន្តែខ្ញុំលើកទឹកចិត្តឱ្យអ្នកព្យាយាមបង្កើតរូបភាពអេក្រង់ឡើងវិញដោយមិនមើលកូដ!

.. image:: img/matrices_and_transforms/putting-all-together.png

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = Transform2D()
    # Translation
    t.origin = Vector2(350, 150)
    # Rotation
    var rot = -0.5 # The rotation to apply.
    t.x.x = cos(rot)
    t.y.y = cos(rot)
    t.x.y = sin(rot)
    t.y.x = -sin(rot)
    # Scale
    t.x *= 3
    t.y *= 3
    transform = t # Change the node's transform to what we calculated.

 .. code-tab:: csharp

    Transform2D t = Transform2D.Identity;
    // Translation
    t.Origin = new Vector2(350, 150);
    // Rotation
    float rot = -0.5f; // The rotation to apply.
    t.X.X = t.Y.Y = Mathf.Cos(rot);
    t.X.Y = t.Y.X = Mathf.Sin(rot);
    t.Y.X *= -1;
    // Scale
    t.X *= 3;
    t.Y *= 3;
    Transform = t; // Change the node's transform to what we calculated.

ការកាត់បញ្ឆិតម៉ាទ្រីសបម្លែង (Shearing - កម្រិតខ្ពស់)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. note:: ប្រសិនបើអ្នកគ្រាន់តែស្វែងរករបៀប *ប្រើ* ម៉ាទ្រីសបម្លែងប៉ុណ្ណោះ សូមរំលងផ្នែកនេះនៃមេរៀនបាន។ ផ្នែកនេះស្វែងយល់អំពីទិដ្ឋភាពដែលមិនសូវប្រើញឹកញាប់នៃម៉ាទ្រីសបម្លែង ក្នុងគោលបំណងបង្កើតការយល់ដឹងអំពីពួកវា។

          Node2D ផ្តល់នូវលក្ខណៈសម្បត្តិ shearing ស្រាប់ហើយ។

អ្នកប្រហែលជាបានកត់សម្គាល់ឃើញថា transform មានកម្រិតសេរីភាព (degrees of freedom) ច្រើនជាងការរួមបញ្ចូលគ្នានៃសកម្មភាពខាងលើ។ Basis នៃម៉ាទ្រីសបម្លែង 2D មានលេខសរុបចំនួនបួនក្នុងតម្លៃ :ref:`class_Vector2` ពីរ ខណៈពេលដែលតម្លៃបង្វិល និង Vector2 សម្រាប់ scale មានតែ 3 លេខប៉ុណ្ណោះ។ គោលគំនិតកម្រិតខ្ពស់សម្រាប់កម្រិតសេរីភាពដែលបាត់នោះត្រូវបានគេហៅថា *shearing* (ការទាញបញ្ឆិត)។

ជាធម្មតា អ្នកនឹងមានវ៉ិចទ័រ basis កែងគ្នាជានិច្ច។ ទោះជាយ៉ាងណាក៏ដោយ shearing អាចមានប្រយោជន៍ក្នុងស្ថានភាពខ្លះ ហើយការយល់ដឹងអំពី shearing ជួយអ្នកឱ្យយល់ពីរបៀបដែល transforms ដំណើរការ។

ដើម្បីបង្ហាញអ្នកដោយភ្នែកថាតើវានឹងមើលទៅដូចម្តេច ចូរយើងដាក់ក្រឡាចត្រង្គ (grid) ពីលើរូបសញ្ញា Godot៖

.. image:: img/matrices_and_transforms/identity-grid.png

ចំណុចនីមួយៗនៅលើក្រឡាចត្រង្គនេះត្រូវបានទទួលដោយការបូកវ៉ិចទ័រ basis បញ្ចូលគ្នា។ ជ្រុងខាងក្រោមខាងស្តាំគឺ X + Y ខណៈពេលដែលជ្រុងខាងលើខាងស្តាំគឺ X - Y។ ប្រសិនបើយើងផ្លាស់ប្តូរវ៉ិចទ័រ basis ក្រឡាចត្រង្គទាំងមូលនឹងផ្លាស់ទីតាមវា ព្រោះក្រឡាចត្រង្គត្រូវបានផ្សំឡើងពីវ៉ិចទ័រ basis។ បន្ទាត់ទាំងអស់នៅលើក្រឡាចត្រង្គដែលស្របគ្នានាពេលបច្ចុប្បន្ន នឹងនៅតែស្របគ្នាទោះបីជាយើងធ្វើការផ្លាស់ប្តូរអ្វីក៏ដោយចំពោះវ៉ិចទ័រ basis។

ជាឧទាហរណ៍ ចូរយើងកំណត់ Y ទៅ (1, 1)៖

.. image:: img/matrices_and_transforms/shear.png

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = Transform2D()
    # Shear by setting Y to (1, 1)
    t.y = Vector2.ONE
    transform = t # Change the node's transform to what we calculated.

 .. code-tab:: csharp

    Transform2D t = Transform2D.Identity;
    // Shear by setting Y to (1, 1)
    t.Y = Vector2.One;
    Transform = t; // Change the node's transform to what we calculated.

.. note:: អ្នកមិនអាចកំណត់តម្លៃដើមនៃ Transform2D នៅក្នុង editor បានទេ ដូច្នេះអ្នក *ត្រូវតែ* ប្រើកូដប្រសិនបើអ្នកចង់ shear វត្ថុ។

ដោយសារវ៉ិចទ័រលែងកែងគ្នា វត្ថុត្រូវបានទាញបញ្ឆិត (sheared)។ ផ្នែកខាងក្រោមកណ្តាលនៃក្រឡាចត្រង្គ ដែលជា (0, 1) ធៀបនឹងខ្លួនវា ឥឡូវនេះស្ថិតនៅទីតាំងពិភពលោក (world position) នៃ (1, 1)។

កូអរដោនេខាងក្នុងវត្ថុត្រូវបានគេហៅថា កូអរដោនេ UV នៅក្នុង textures ដូច្នេះចូរយើងខ្ចីពាក្យនោះមកប្រើនៅទីនេះ។ ដើម្បីរកទីតាំងពិភពលោកពីទីតាំងធៀប រូបមន្តគឺ U * X + V * Y ដែល U និង V គឺជាលេខ ហើយ X និង Y គឺជាវ៉ិចទ័រ basis។

ជ្រុងខាងក្រោមខាងស្តាំនៃក្រឡាចត្រង្គ ដែលតែងតែស្ថិតនៅទីតាំង UV នៃ (1, 1) ស្ថិតនៅទីតាំងពិភពលោកនៃ (2, 1) ដែលត្រូវបានគណនាពី X*1 + Y*1 គឺ (1, 0) + (1, 1) ឬ (1 + 1, 0 + 1) ឬ (2, 1)។ នេះត្រូវគ្នានឹងការសង្កេតរបស់យើងអំពីកន្លែងដែលជ្រុងខាងក្រោមខាងស្តាំនៃរូបភាពស្ថិតនៅ។

ស្រដៀងគ្នានេះដែរ ជ្រុងខាងលើខាងស្តាំនៃក្រឡាចត្រង្គ ដែលតែងតែស្ថិតនៅទីតាំង UV នៃ (1, -1) ស្ថិតនៅទីតាំងពិភពលោកនៃ (0, -1) ដែលត្រូវបានគណនាពី X*1 + Y*-1 គឺ (1, 0) - (1, 1) ឬ (1 - 1, 0 - 1) ឬ (0, -1)។ នេះត្រូវគ្នានឹងការសង្កេតរបស់យើងអំពីកន្លែងដែលជ្រុងខាងលើខាងស្តាំនៃរូបភាពស្ថិតនៅ។

សង្ឃឹមថាឥឡូវនេះអ្នកយល់ច្បាស់អំពីរបៀបដែលម៉ាទ្រីសបម្លែងប៉ះពាល់ដល់វត្ថុ និងទំនាក់ទំនងរវាងវ៉ិចទ័រ basis និងរបៀបដែល "UV" ឬ "កូអរដោនេខាងក្នុង" របស់វត្ថុផ្លាស់ប្តូរទីតាំងពិភពលោករបស់វា។

.. note:: នៅក្នុង Godot គណិតវិទ្យា transform ទាំងអស់ត្រូវបានធ្វើធៀបនឹង parent node។ នៅពេលយើងសំដៅទៅលើ "world position" នោះវានឹងធៀបនឹង parent របស់ node ជំនួសវិញ ប្រសិនបើ node នោះមាន parent។

ប្រសិនបើអ្នកចង់បានការពន្យល់បន្ថែម អ្នកគួរតែទស្សនាវីដេអូដ៏ល្អរបស់ 3Blue1Brown អំពី linear transformations៖
https://www.youtube.com/watch?v=kYB8IZa5AuE

ការអនុវត្តជាក់ស្តែងនៃ transforms
--------------------------------

នៅក្នុងគម្រោងជាក់ស្តែង ជាធម្មតាអ្នកនឹងធ្វើការជាមួយ transforms នៅខាងក្នុង transforms ដោយមាន :ref:`class_Node2D` ឬ :ref:`class_Node3D` nodes ជាច្រើនដែលភ្ជាប់ជា parent និង child នឹងគ្នា។

ទោះជាយ៉ាងណាក៏ដោយ វាមានប្រយោជន៍ក្នុងការយល់ដឹងពីរបៀបគណនាតម្លៃដែលយើងត្រូវការដោយដៃ។ យើងនឹងពិនិត្យមើលពីរបៀបដែលអ្នកអាចប្រើ :ref:`class_Transform2D` ឬ :ref:`class_Transform3D` ដើម្បីគណនា transforms នៃ nodes ដោយដៃ។

ការបម្លែងទីតាំងរវាង transforms
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មានករណីជាច្រើនដែលអ្នកចង់បម្លែងទីតាំងចូល និងចេញពី transform មួយ។ ឧទាហរណ៍ ប្រសិនបើអ្នកមានទីតាំងធៀបនឹងអ្នកលេង ហើយចង់រកទីតាំងពិភពលោក (ធៀបនឹង parent) ឬប្រសិនបើអ្នកមានទីតាំងពិភពលោក ហើយចង់ដឹងថាតើវាស្ថិតនៅឯណាធៀបនឹងអ្នកលេង។

យើងអាចរកឃើញថាវ៉ិចទ័រដែលធៀបនឹងអ្នកលេងនឹងត្រូវបានកំណត់ក្នុងលំហពិភពលោក (world space) យ៉ាងដូចម្តេចដោយប្រើសញ្ញា ``*``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # World space vector 100 units below the player.
    print(transform * Vector2(0, 100))

 .. code-tab:: csharp

    // World space vector 100 units below the player.
    GD.Print(Transform * new Vector2(0, 100));

ហើយយើងអាចប្រើសញ្ញា ``*`` ក្នុងលំដាប់បញ្ច្រាសវិញដើម្បីរកថាតើទីតាំងក្នុងលំហពិភពលោកនឹងទៅជាយ៉ាងណា ប្រសិនបើវាត្រូវបានកំណត់ធៀបនឹងអ្នកលេង៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Where is (0, 100) relative to the player?
    print(Vector2(0, 100) * transform)

 .. code-tab:: csharp

    // Where is (0, 100) relative to the player?
    GD.Print(new Vector2(0, 100) * Transform);

.. note:: ប្រសិនបើអ្នកដឹងជាមុនថា transform ស្ថិតនៅទីតាំង (0, 0) អ្នកអាចប្រើវិធីសាស្ត្រ "basis_xform" ឬ "basis_xform_inv" ជំនួសវិញ ដែលរំលងការដោះស្រាយជាមួយ translation។

ការផ្លាស់ទីវត្ថុធៀបនឹងខ្លួនវា
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រតិបត្តិការទូទៅមួយ ជាពិសេសនៅក្នុងហ្គេម 3D គឺការផ្លាស់ទីវត្ថុធៀបនឹងខ្លួនវា។ ឧទាហរណ៍ នៅក្នុងហ្គេមបាញ់ប្រហារមនុស្សទីមួយ (first-person shooter) អ្នកចង់ឱ្យតួអង្គផ្លាស់ទីទៅមុខ (អ័ក្ស -Z) នៅពេលអ្នកចុច :kbd:`W`។

ដោយសារវ៉ិចទ័រ basis គឺជាទិសដៅធៀបនឹង parent ហើយវ៉ិចទ័រ origin គឺជាទីតាំងធៀបនឹង parent យើងអាចបូកពហុគុណនៃវ៉ិចទ័រ basis ដើម្បីផ្លាស់ទីវត្ថុធៀបនឹងខ្លួនវា។

កូដនេះផ្លាស់ទីវត្ថុ 100 ឯកតាទៅខាងស្តាំរបស់វាផ្ទាល់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    transform.origin += transform.x * 100

 .. code-tab:: csharp

    Transform2D t = Transform;
    t.Origin += t.X * 100;
    Transform = t;

សម្រាប់ការផ្លាស់ទីក្នុង 3D អ្នកត្រូវជំនួស "x" ដោយ "basis.x"។

.. note:: នៅក្នុងគម្រោងជាក់ស្តែង អ្នកអាចប្រើ ``translate_object_local`` ក្នុង 3D ឬ ``move_local_x`` និង ``move_local_y`` ក្នុង 2D ដើម្បីធ្វើការងារនេះ។

ការអនុវត្ត transforms លើ transforms
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

រឿងសំខាន់បំផុតមួយដែលត្រូវដឹងអំពី transforms គឺរបៀបដែលអ្នកអាចប្រើពួកវាច្រើនបញ្ចូលគ្នា។ Transform របស់ parent node ប៉ះពាល់ដល់ children ទាំងអស់របស់វា។ ចូរយើងវិភាគឧទាហរណ៍មួយ។

នៅក្នុងរូបភាពនេះ child node មានលេខ "2" នៅពីក្រោយឈ្មោះសមាសធាតុ ដើម្បីបែងចែកពួកវាពី parent node។ វាអាចមើលទៅរាងច្របូកច្របល់បន្តិចជាមួយនឹងលេខជាច្រើន ប៉ុន្តែសូមចងចាំថាលេខនីមួយៗត្រូវបានបង្ហាញពីរដង (នៅជាប់ព្រួញ និងនៅក្នុងម៉ាទ្រីស) ហើយស្ទើរតែពាក់កណ្តាលនៃលេខទាំងនោះគឺសូន្យ។

.. image:: img/matrices_and_transforms/apply.png

ការបម្លែងតែមួយគត់ដែលកើតឡើងនៅទីនេះគឺថា parent node ត្រូវបានផ្តល់មាត្រដ្ឋាន (2, 1) child ត្រូវបានផ្តល់មាត្រដ្ឋាន (0.5, 0.5) ហើយ nodes ទាំងពីរត្រូវបានផ្តល់ទីតាំង។

ការបម្លែងទាំងអស់របស់ child ត្រូវបានរងផលប៉ះពាល់ដោយការបម្លែងរបស់ parent។ Child មានមាត្រដ្ឋាន (0.5, 0.5) ដូច្នេះអ្នករំពឹងថាវានឹងក្លាយជាការ៉េសមាមាត្រ 1:1 ហើយវាពិតជាអ៊ីចឹងមែន ប៉ុន្តែធៀបនឹង parent ប៉ុណ្ណោះ។ វ៉ិចទ័រ X របស់ child ក្លាយជា (1, 0) នៅក្នុងលំហពិភពលោក ព្រោះវាត្រូវបានពង្រីកដោយវ៉ិចទ័រ basis របស់ parent។ ស្រដៀងគ្នានេះដែរ វ៉ិចទ័រ ``origin`` របស់ child node ត្រូវបានកំណត់ទៅ (1, 1) ប៉ុន្តែតាមពិតវាផ្លាស់ទីវា (2, 1) នៅក្នុងលំហពិភពលោក ដោយសារតែវ៉ិចទ័រ basis របស់ parent node។

ដើម្បីគណនា world space transform របស់ child ដោយដៃ នេះគឺជាកូដដែលយើងនឹងប្រើ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Set up transforms like in the image, except make positions be 100 times bigger.
    var parent = Transform2D(Vector2(2, 0), Vector2(0, 1), Vector2(100, 200))
    var child = Transform2D(Vector2(0.5, 0), Vector2(0, 0.5), Vector2(100, 100))

    # Calculate the child's world space transform
    # origin = (2, 0) * 100 + (0, 1) * 100 + (100, 200)
    var origin = parent.x * child.origin.x + parent.y * child.origin.y + parent.origin
    # basis_x = (2, 0) * 0.5 + (0, 1) * 0
    var basis_x = parent.x * child.x.x + parent.y * child.x.y
    # basis_y = (2, 0) * 0 + (0, 1) * 0.5
    var basis_y = parent.x * child.y.x + parent.y * child.y.y

    # Change the node's transform to what we calculated.
    transform = Transform2D(basis_x, basis_y, origin)

 .. code-tab:: csharp

    // Set up transforms like in the image, except make positions be 100 times bigger.
    Transform2D parent = new Transform2D(2, 0, 0, 1, 100, 200);
    Transform2D child = new Transform2D(0.5f, 0, 0, 0.5f, 100, 100);

    // Calculate the child's world space transform
    // origin = (2, 0) * 100 + (0, 1) * 100 + (100, 200)
    Vector2 origin = parent.X * child.Origin.X + parent.Y * child.Origin.Y + parent.Origin;
    // basisX = (2, 0) * 0.5 + (0, 1) * 0 = (0.5, 0)
    Vector2 basisX = parent.X * child.X.X + parent.Y * child.X.Y;
    // basisY = (2, 0) * 0 + (0, 1) * 0.5 = (0.5, 0)
    Vector2 basisY = parent.X * child.Y.X + parent.Y * child.Y.Y;

    // Change the node's transform to what we calculated.
    Transform = new Transform2D(basisX, basisY, origin);

នៅក្នុងគម្រោងជាក់ស្តែង យើងអាចរក world transform របស់ child ដោយអនុវត្ត transform មួយលើ transform មួយទៀតដោយប្រើសញ្ញា ``*``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Set up transforms like in the image, except make positions be 100 times bigger.
    var parent = Transform2D(Vector2(2, 0), Vector2(0, 1), Vector2(100, 200))
    var child = Transform2D(Vector2(0.5, 0), Vector2(0, 0.5), Vector2(100, 100))

    # Change the node's transform to what would be the child's world transform.
    transform = parent * child

 .. code-tab:: csharp

    // Set up transforms like in the image, except make positions be 100 times bigger.
    Transform2D parent = new Transform2D(2, 0, 0, 1, 100, 200);
    Transform2D child = new Transform2D(0.5f, 0, 0, 0.5f, 100, 100);

    // Change the node's transform to what would be the child's world transform.
    Transform = parent * child;

.. note:: នៅពេលគុណម៉ាទ្រីស លំដាប់គឺសំខាន់! កុំច្រឡំវាឱ្យសោះ។

ជាចុងក្រោយ ការអនុវត្ត identity transform នឹងមិនធ្វើអ្វីទាំងអស់ជានិច្ច។

ប្រសិនបើអ្នកចង់បានការពន្យល់បន្ថែម អ្នកគួរតែទស្សនាវីដេអូដ៏ល្អរបស់ 3Blue1Brown អំពី matrix composition៖
https://www.youtube.com/watch?v=XkY2DOUCWMU

ការបញ្ច្រាសម៉ាទ្រីសបម្លែង (Inverting)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អនុគមន៍ ``affine_inverse`` ត្រឡប់ transform ដែល "លុបចោល" (undoes) transform មុន។ នេះអាចមានប្រយោជន៍ក្នុងស្ថានភាពខ្លះ។ ចូរយើងមើលឧទាហរណ៍មួយចំនួន។

ការគុណ inverse transform នឹង transform ធម្មតា លុបចោលការបម្លែងទាំងអស់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var ti = transform.affine_inverse()
    var t = ti * transform
    # The transform is the identity transform.

 .. code-tab:: csharp

    Transform2D ti = Transform.AffineInverse();
    Transform2D t = ti * Transform;
    // The transform is the identity transform.

ការបម្លែងទីតាំងមួយដោយ transform និង inverse របស់វា ផ្តល់លទ្ធផលជាទីតាំងដដែល៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var ti = transform.affine_inverse()
    position = transform * position
    position = ti * position
    # The position is the same as before.

 .. code-tab:: csharp

    Transform2D ti = Transform.AffineInverse();
    Position = Transform * Position;
    Position = ti * Position;
    // The position is the same as before.

តើវាដំណើរការយ៉ាងដូចម្តេចក្នុង 3D?
---------------------------------

រឿងដ៏អស្ចារ្យមួយអំពីម៉ាទ្រីសបម្លែងគឺថាពួកវាដំណើរការស្រដៀងគ្នាខ្លាំងណាស់រវាងការបម្លែង 2D និង 3D។
កូដ និងរូបមន្តទាំងអស់ដែលបានប្រើខាងលើសម្រាប់ 2D ដំណើរការដូចគ្នាក្នុង 3D ដោយមានករណីលើកលែងចំនួន 3 គឺ៖ ការបន្ថែមអ័ក្សទីបី អ័ក្សនីមួយៗមានប្រភេទ :ref:`class_Vector3` និង Godot រក្សាទុក :ref:`class_Basis` ដាច់ដោយឡែកពី :ref:`class_Transform3D` ព្រោះគណិតវិទ្យាអាចស្មុគស្មាញ ហើយវាសមហេតុផលក្នុងការបំបែកវា។

គោលគំនិតទាំងអស់សម្រាប់របៀបដែល translation, rotation, scale និង shearing ដំណើរការក្នុង 3D គឺដូចគ្នាទាំងអស់បើធៀបនឹង 2D។ ដើម្បី scale យើងយកសមាសធាតុនីមួយៗមកគុណ; ដើម្បី rotate យើងផ្លាស់ប្តូរកន្លែងដែលវ៉ិចទ័រ basis នីមួយៗចង្អុលទៅ; ដើម្បី translate យើងកែប្រែ origin; ហើយដើម្បី shear យើងផ្លាស់ប្តូរវ៉ិចទ័រ basis ឱ្យលែងកែងគ្នា។

.. image:: img/matrices_and_transforms/3d-identity.png

ប្រសិនបើអ្នកចង់ វាជាគំនិតល្អក្នុងការសាកល្បងលេងជាមួយ transforms ដើម្បីយល់ពីរបៀបដែលពួកវាដំណើរការ។ Godot អនុញ្ញាតឱ្យអ្នកកែសម្រួលម៉ាទ្រីសបម្លែង 3D ដោយផ្ទាល់ពី inspector។ អ្នកអាចទាញយកគម្រោងនេះដែលមានបន្ទាត់ និងគូបពណ៌ ដើម្បីជួយមើលឃើញវ៉ិចទ័រ :ref:`class_Basis` និង origin ទាំងក្នុង 2D និង 3D៖
https://github.com/godotengine/godot-demo-projects/tree/master/misc/matrix_transform

.. UPDATE: May change in future. When you can edit a Node2D's transform matrix
.. directly, remove or update this note.

.. note:: អ្នកមិនអាចកែសម្រួលម៉ាទ្រីសបម្លែងរបស់ Node2D ដោយផ្ទាល់នៅក្នុង inspector របស់ Godot 4.0 បានទេ។ នេះអាចនឹងត្រូវបានផ្លាស់ប្តូរនៅក្នុងកំណែអនាគតនៃ Godot។

ប្រសិនបើអ្នកចង់បានការពន្យល់បន្ថែម អ្នកគួរតែទស្សនាវីដេអូដ៏ល្អរបស់ 3Blue1Brown អំពី 3D linear transformations៖
https://www.youtube.com/watch?v=rHLEWRxRGiM

ការតំណាងឱ្យការបង្វិលក្នុង 3D (កម្រិតខ្ពស់)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ភាពខុសគ្នាធំបំផុតរវាងម៉ាទ្រីសបម្លែង 2D និង 3D គឺរបៀបដែលអ្នកតំណាងឱ្យការបង្វិលដោយខ្លួនឯងដោយគ្មានវ៉ិចទ័រ basis។

ជាមួយ 2D យើងមានវិធីងាយស្រួល (atan2) ដើម្បីប្តូររវាងម៉ាទ្រីសបម្លែង និងមុំមួយ។ នៅក្នុង 3D ការបង្វិលស្មុគស្មាញពេកមិនអាចតំណាងជាលេខតែមួយបានទេ។ មានអ្វីមួយហៅថា Euler angles ដែលអាចតំណាងឱ្យការបង្វិលជាសំណុំនៃលេខ 3 ទោះជាយ៉ាងណាក៏ដោយ ពួកវាមានដែនកំណត់ និងមិនសូវមានប្រយោជន៍ទេ លើកលែងតែករណីសាមញ្ញបំផុត។

នៅក្នុង 3D ជាធម្មតាយើងមិនប្រើមុំទេ យើងប្រើ transformation basis (ដែលប្រើស្ទើរតែគ្រប់ទីកន្លែងក្នុង Godot) ឬយើងប្រើ quaternions។ Godot អាចតំណាងឱ្យ quaternions ដោយប្រើ struct :ref:`class_Quaternion`។ ការណែនាំរបស់ខ្ញុំចំពោះអ្នកគឺត្រូវមិនអើពើទាំងស្រុងនូវរបៀបដែលពួកវាដំណើរការនៅខាងក្នុង ព្រោះពួកវាស្មុគស្មាញខ្លាំង និងពិបាកយល់ដោយវិចារណញាណ។

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកពិតជាត្រូវការដឹងពីរបៀបដែលវាដំណើរការ ខាងក្រោមនេះគឺជាធនធានដ៏អស្ចារ្យមួយចំនួន ដែលអ្នកអាចតាមដានតាមលំដាប់៖

https://www.youtube.com/watch?v=mvmuCPvRoWQ

https://www.youtube.com/watch?v=d4EgbgTm0Bg

https://eater.net/quaternions
