:article_outdated: True

.. _doc_csg_tools:

ការបង្កើតគំរូកម្រិត (Prototyping levels) ជាមួយ CSG
==================================================

CSG មកពីពាក្យថា **Constructive Solid Geometry** ហើយជាឧបករណ៍សម្រាប់ផ្សំរាងមូលដ្ឋាន ឬ mesh ផ្ទាល់ខ្លួនដើម្បីបង្កើតរាងដែលស្មុគស្មាញជាងមុន។ នៅក្នុងកម្មវិធីគូរ 3D CSG ត្រូវបានគេស្គាល់ភាគច្រើនថាជា "Boolean Operators"។

ការបង្កើតគំរូកម្រិត (Level prototyping) គឺជាការប្រើប្រាស់ចម្បងមួយរបស់ CSG នៅក្នុង Godot។ បច្ចេកទេសនេះអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់បង្កើតរាងទូទៅបំផុតដោយផ្សំ primitives។ បរិស្ថានខាងក្នុង (interior environments) អាចត្រូវបានបង្កើតដោយប្រើ primitives ដែលត្រឡប់ផ្ទៃ (inverted primitives)។

.. note:: CSG nodes នៅក្នុង Godot ត្រូវបានបម្រុងទុកជាចម្បងសម្រាប់ការបង្កើតគំរូ។ មិនមានការគាំទ្រភ្ជាប់មកជាមួយស្រាប់សម្រាប់ UV mapping ឬការកែសម្រួលពហុកោណ 3D ទេ (ទោះបីជាពហុកោណ 2D ដែលពន្លូតអាចប្រើបានជាមួយ CSGPolygon3D node ក៏ដោយ)។

          ប្រសិនបើអ្នកកំពុងស្វែងរកឧបករណ៍រចនាកម្រិតដែលងាយស្រួលប្រើសម្រាប់គម្រោង អ្នកអាចប្រើ `FuncGodot <https://github.com/func-godot/func_godot_plugin>`__
          ឬ `Cyclops Level Builder <https://github.com/blackears/cyclopsLevelBuilder>`__
          ជំនួសវិញ។

.. video:: video/csg_tools.webm
   :alt: CSG កំពុងត្រូវបានប្រើដើម្បីដករាង torus ចេញពីប្រអប់
   :autoplay:
   :loop:
   :muted:
   :align: default

.. seealso::

    អ្នកអាចពិនិត្យមើលរបៀបប្រើ CSG nodes ដើម្បីសាងសង់រាងផ្សេងៗ (ដូចជាជណ្តើរ ឬផ្លូវ) ដោយប្រើ
    `គម្រោងសាកល្បង Constructive Solid Geometry <https://github.com/godotengine/godot-demo-projects/tree/master/3d/csg>`__។

សេចក្តីផ្តើមអំពី CSG nodes
--------------------------

ដូចគ្នានឹងមុខងារផ្សេងទៀតរបស់ Godot ដែរ CSG ត្រូវបានគាំទ្រក្នុងទម្រង់ជា nodes។ ទាំងនេះគឺជា CSG nodes៖

- :ref:`CSGBox3D <class_CSGBox3D>`
- :ref:`CSGCylinder3D <class_CSGCylinder3D>` (ក៏គាំទ្ររាងកោណផងដែរ)
- :ref:`CSGSphere3D <class_CSGSphere3D>`
- :ref:`CSGTorus3D <class_CSGTorus3D>`
- :ref:`CSGPolygon3D <class_CSGPolygon3D>`
- :ref:`CSGMesh3D <class_CSGMesh3D>`
- :ref:`CSGCombiner3D <class_CSGCombiner3D>`

.. image:: img/csg_nodes.png

.. image:: img/csg_mesh.png

មុខងាររបស់ឧបករណ៍ CSG
~~~~~~~~~~~~~~~~~~~~~

គ្រប់ CSG node ទាំងអស់គាំទ្រប្រតិបត្តិការ boolean ចំនួន 3 ប្រភេទ៖

- **Union (បញ្ចូលគ្នា)៖** ធរណីមាត្រនៃ primitives ទាំងពីរត្រូវបានបញ្ចូលគ្នា ធរណីមាត្រដែលប្រសព្វគ្នាខាងក្នុងត្រូវបានដកចេញ។
- **Intersection (ប្រសព្វ)៖** មានតែធរណីមាត្រដែលប្រសព្វគ្នាប៉ុណ្ណោះដែលនៅសល់ ផ្នែកដែលនៅសល់ត្រូវបានដកចេញ។
- **Subtraction (ដកចេញ)៖** រាងទីពីរត្រូវបានដកចេញពីរាងទីមួយ ដែលបន្សល់ទុកនូវស្នាមប្រហោងតាមរាងរបស់វា។

.. image:: img/csg_operation_menu.png

.. image:: img/csg_operation.png

CSGPolygon
~~~~~~~~~~

:ref:`CSGPolygon3D <class_CSGPolygon3D>` node ពន្លូតតាមបណ្តោយ Polygon ដែលបានគូរជា 2D (ក្នុងកូអរដោណេ X, Y) តាមវិធីដូចខាងក្រោម៖

- **Depth:** ពន្លូតទៅក្រោយតាមចំនួនកំណត់មួយ។
- **Spin:** ពន្លូតខណៈពេលបង្វិលជុំវិញចំណុចដើម (origin) របស់វា។
- **Path:** ពន្លូតតាមបណ្តោយ Path node។ ប្រតិបត្តិការនេះត្រូវបានគេហៅជាទូទៅថា lofting។

.. image:: img/csg_poly_mode.png

.. image:: img/csg_poly.png

.. note:: របៀប **Path** ត្រូវតែផ្តល់ :ref:`Path3D <class_Path3D>` node ឱ្យវាដើម្បីដំណើរការ។ នៅក្នុង Path node សូមគូរផ្លូវ ហើយ polygon នៅក្នុង CSGPolygon3D នឹងពន្លូតតាមផ្លូវដែលបានផ្តល់ឱ្យ។


Mesh ផ្ទាល់ខ្លួន (Custom meshes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Mesh ផ្ទាល់ខ្លួនអាចត្រូវបានប្រើសម្រាប់ :ref:`CSGMesh3D <class_CSGMesh3D>` ដរាបណា mesh នោះជា *manifold*។ Mesh អាចត្រូវបានគូរនៅក្នុងកម្មវិធីផ្សេងទៀត ហើយនាំចូលទៅក្នុង Godot។ Material ច្រើនត្រូវបានគាំទ្រ។

ដើម្បីឱ្យ mesh អាចប្រើជា CSG mesh បាន វាត្រូវបានទាមទារឱ្យ៖

- បិទជិត (be closed)
- មានគែមនីមួយៗភ្ជាប់ទៅផ្ទៃតែពីរប៉ុណ្ណោះ
- មានមាឌ (have volume)

ហើយវាត្រូវបានណែនាំឱ្យជៀសវាង៖

- មាឌអវិជ្ជមាន (negative volume)
- ការប្រសព្វខ្លួនឯង (self-intersection)
- ផ្ទៃខាងក្នុង (interior faces)

Godot ប្រើបណ្ណាល័យ `manifold <https://github.com/elalish/manifold>`__ ដើម្បីអនុវត្ត CSG meshes។ និយមន័យបច្ចេកទេសនៃ "manifold" ដែលប្រើដោយ Godot គឺដូចខាងក្រោម ដែលត្រូវបានសម្រួលពី `និយមន័យនៃ "manifold"
<https://github.com/elalish/manifold/wiki/Manifold-Library#manifoldness-definition>`__ របស់បណ្ណាល័យនោះ៖

  គ្រប់គែមនៃគ្រប់ត្រីកោណត្រូវតែមាន vertices ពីរដូចគ្នា (តាម index) ទៅនឹងគែមត្រីកោណផ្សេងទៀតយ៉ាងជាក់លាក់មួយ ហើយ vertices ចាប់ផ្តើម និងបញ្ចប់ត្រូវតែប្តូរទីតាំងគ្នារវាងគែមទាំងពីរនេះ។ Vertices នៃត្រីកោណត្រូវតែបង្ហាញតាមលំដាប់ទ្រនិចនាឡិកា (clockwise) នៅពេលមើលពីខាងក្រៅនៃ manifold mesh របស់ Godot Engine។

.. image:: img/csg_custom_mesh.png

ការធ្វើឱ្យ mesh ដែលមានស្រាប់ក្លាយជា manifold ជាមួយ Blender
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. UPDATE: This relies on a specific Blender addon. If it becomes unsupported,
.. we can remove this section.

ប្រសិនបើអ្នកមាន mesh ដែលមានស្រាប់ដែលមិនទាន់ជា manifold អ្នកអាចធ្វើឱ្យវាក្លាយជា manifold ដោយប្រើ Blender។

នៅក្នុង Blender សូមដំឡើង និងបើក addon
`3D Print Toolbox <https://extensions.blender.org/add-ons/print3d-toolbox/>`_។

ជ្រើសរើស mesh ដែលអ្នកចង់ធ្វើឱ្យក្លាយជា manifold។ បើករបារចំហៀងដោយចុចលើព្រួញ៖

.. image:: img/csg_manifold_step_1.webp

នៅក្នុងផ្ទាំង **3D Print** ក្រោម **Clean Up** ចុចប៊ូតុង **Make Manifold**៖

.. image:: img/csg_manifold_step_2.webp

ឥឡូវនេះ mesh គួរតែជា manifold ហើយអាចប្រើជា mesh ផ្ទាល់ខ្លួនបាន។

CSGCombiner3D
~~~~~~~~~~~~~

:ref:`CSGCombiner3D <class_CSGCombiner3D>` node គឺជារាងទទេមួយដែលប្រើសម្រាប់ការរៀបចំ។ វានឹងផ្សំតែ nodes កូនរបស់វាប៉ុណ្ណោះ។

លំដាប់នៃការដំណើរការ
~~~~~~~~~~~~~~~~~~~~

គ្រប់ CSG node ទាំងអស់នឹងដំណើរការ nodes កូនរបស់វា និងប្រតិបត្តិការរបស់ពួកវាជាមុនសិន៖
union, intersection ឬ subtraction តាមលំដាប់ដើមឈើ (tree order) ហើយអនុវត្តពួកវាទៅលើខ្លួនវាមួយបន្ទាប់ពីមួយទៀត។

.. note:: ដើម្បីផលប្រយោជន៍នៃដំណើរការ សូមប្រាកដថាធរណីមាត្រ CSG នៅតែសាមញ្ញជាប្រក្រតី ព្រោះ mesh ស្មុគស្មាញអាចចំណាយពេលយូរដើម្បីដំណើរការ។
          ប្រសិនបើបន្ថែមវត្ថុចូលគ្នា (ដូចជាវត្ថុតុ និងបន្ទប់) សូមបង្កើតពួកវាជាដើមឈើ CSG ដាច់ដោយឡែកពីគ្នា។ ការបង្ខំដាក់វត្ថុច្រើនពេកនៅក្នុងដើមឈើតែមួយនឹងចាប់ផ្តើមប៉ះពាល់ដល់ដំណើរការនៅទីបំផុត។
          ប្រើប្រតិបត្តិការ binary តែនៅពេលអ្នកពិតជាត្រូវការវាប៉ុណ្ណោះ។

ការបង្កើតគំរូកម្រិតមួយ
-----------------------

យើងនឹងបង្កើតគំរូបន្ទប់មួយដើម្បីអនុវត្តការប្រើប្រាស់ឧបករណ៍ CSG។

.. tip:: ការធ្វើការនៅក្នុងទិដ្ឋភាព **Orthogonal** ផ្តល់នូវទិដ្ឋភាពកាន់តែប្រសើរនៅពេលផ្សំរាង CSG។

កម្រិតរបស់យើងនឹងមានវត្ថុទាំងនេះ៖

- បន្ទប់មួយ,
- គ្រែមួយ,
- ចង្កៀងមួយ,
- តុធ្វើការមួយ,
- ធ្នើរសៀវភៅមួយ។

បង្កើតឈុតឆាកមួយដែលមាន Node3D node ជា root node។

.. tip:: ពន្លឺលំនាំដើមនៃបរិស្ថានមិនផ្តល់ស្រមោលច្បាស់លាស់នៅមុំខ្លះទេ។ ផ្លាស់ប្តូររបៀបបង្ហាញដោយប្រើ **Display Overdraw** នៅក្នុងម៉ឺនុយ 3D viewport ឬបន្ថែម DirectionalLight node ដើម្បីជួយឱ្យអ្នកមើលឃើញច្បាស់។

.. image:: img/csg_overdraw.png

បង្កើត CSGBox3D ហើយដាក់ឈ្មោះវាថា ``room`` បើក **Invert Faces** ហើយផ្លាស់ប្តូរវិមាត្រនៃបន្ទប់របស់អ្នក។

.. image:: img/csg_room.png

.. image:: img/csg_room_invert.png

បន្ទាប់មក បង្កើត CSGCombiner3D ហើយដាក់ឈ្មោះវាថា ``desk``។

តុមួយមានផ្ទៃខាងលើ 1 និងជើង 4៖

- បង្កើត CSGBox3D កូនចំនួន 1 ក្នុងរបៀប **Union** សម្រាប់ផ្ទៃខាងលើ ហើយកែសម្រួលវិមាត្រ។
- បង្កើត CSGBox3D កូនចំនួន 4 ក្នុងរបៀប **Union** សម្រាប់ជើង ហើយកែសម្រួលវិមាត្រ។

កែសម្រួលទីតាំងរបស់ពួកវាឱ្យមើលទៅដូចជាតុ។

.. image:: img/csg_desk.png

.. note:: CSG nodes នៅខាងក្នុង CSGCombiner3D នឹងដំណើរការប្រតិបត្តិការរបស់ពួកវាតែនៅក្នុង combiner ប៉ុណ្ណោះ។ ដូច្នេះ CSGCombiner3D ត្រូវបានប្រើដើម្បីរៀបចំ CSG nodes។

បង្កើត CSGCombiner3D ហើយដាក់ឈ្មោះវាថា ``bed``។

គ្រែរបស់យើងមាន 3 ផ្នែក៖ គ្រែ ពូក និងខ្នើយ។ បង្កើត CSGBox3D ហើយកែសម្រួលវិមាត្ររបស់វាសម្រាប់គ្រែ។ បង្កើត CSGBox3D មួយទៀត ហើយកែសម្រួលវិមាត្ររបស់វាសម្រាប់ពូក។

.. image:: img/csg_bed_mat.png

យើងនឹងបង្កើត CSGCombiner3D មួយទៀតឈ្មោះថា ``pillow`` ជាកូនរបស់ ``bed``។
Scene tree គួរតែមើលទៅដូចនេះ៖

.. image:: img/csg_bed_tree.png

យើងនឹងផ្សំ CSGSphere3D nodes ចំនួន 3 ក្នុងរបៀប **Union** ដើម្បីបង្កើតជាខ្នើយ។ ពង្រីកបង្រួមអ័ក្ស Y នៃស្វ៊ែរ ហើយបើក **Smooth Faces**។

.. image:: img/csg_pillow_smooth.png

ជ្រើសរើស node ``pillow`` ហើយប្តូររបៀបទៅជា **Subtraction**; ស្វ៊ែរដែលបានផ្សំគ្នានឹងកាត់រន្ធចូលទៅក្នុងពូក។

.. image:: img/csg_pillow_hole.png

សាកល្បងប្តូរទីតាំងមេ (re-parent) របស់ node ``pillow`` ទៅកាន់ root ``Node3D`` node; រន្ធនោះនឹងបាត់ទៅវិញ។

.. note:: នេះគឺដើម្បីបង្ហាញពីឥទ្ធិពលនៃលំដាប់ដំណើរការ CSG។
          ដោយសារ root node មិនមែនជា CSG node នោះ CSGCombiner3D nodes គឺជាទីបញ្ចប់នៃប្រតិបត្តិការ; នេះបង្ហាញពីការប្រើប្រាស់ CSGCombiner3D ដើម្បីរៀបចំឈុតឆាក CSG។

Undo ការប្តូរទីតាំងមេបន្ទាប់ពីសង្កេតឃើញឥទ្ធិពល។ គ្រែដែលអ្នកបានសាងសង់គួរតែមើលទៅដូចនេះ៖

.. image:: img/csg_bed.png

បង្កើត CSGCombiner3D ហើយដាក់ឈ្មោះវាថា ``lamp``។

ចង្កៀងមួយមាន 3 ផ្នែក៖ ជើងទម្រ ដង និងគម្របចង្កៀង។
បង្កើត CSGCylinder3D បើកជម្រើស **Cone** ហើយធ្វើវាជាជើងទម្រ។ បង្កើត CSGCylinder3D មួយទៀត ហើយកែសម្រួលវិមាត្រដើម្បីប្រើវាជាដង។

.. image:: img/csg_lamp_pole_stand.png

យើងនឹងប្រើ CSGPolygon3D សម្រាប់គម្របចង្កៀង។ ប្រើរបៀប **Spin** សម្រាប់ CSGPolygon3D ហើយគូរ `ចតុកោណព្នាយ (trapezoid) <https://en.wikipedia.org/wiki/Trapezoid>`_
ខណៈពេលនៅក្នុង **Front View** (គ្រាប់ចុចលេខ 1); រាងនេះនឹងពន្លូតជុំវិញចំណុចដើម ហើយបង្កើតជាគម្របចង្កៀង។

.. image:: img/csg_lamp_spin.png

.. image:: img/csg_lamp_polygon.png

.. image:: img/csg_lamp_extrude.png

កែសម្រួលទីតាំងនៃផ្នែកទាំង 3 ដើម្បីធ្វើឱ្យវាមើលទៅដូចជាចង្កៀង។

.. image:: img/csg_lamp.png

បង្កើត CSGCombiner3D ហើយដាក់ឈ្មោះវាថា ``bookshelf``។

យើងនឹងប្រើ CSGBox3D nodes ចំនួន 3 សម្រាប់ធ្នើរសៀវភៅ។ បង្កើត CSGBox3D ហើយកែសម្រួលវិមាត្ររបស់វា; នេះនឹងជាទំហំនៃធ្នើរសៀវភៅ។

.. image:: img/csg_shelf_big.png

ចម្លង (Duplicate) CSGBox3D ហើយបង្រួមវិមាត្រនៃអ័ក្សនីមួយៗ រួចប្តូររបៀបទៅជា **Subtraction**។

.. image:: img/csg_shelf_subtract.png

.. image:: img/csg_shelf_subtract_menu.png

អ្នកជិតសាងសង់ធ្នើររួចរាល់ហើយ។ បង្កើត CSGBox3D មួយទៀតសម្រាប់បែងចែកធ្នើរជាពីរជាន់។

.. image:: img/csg_shelf.png

ដាក់ទីតាំងគ្រឿងសង្ហារិមរបស់អ្នកនៅក្នុងបន្ទប់តាមចិត្ត ហើយឈុតឆាករបស់អ្នកគួរតែមើលទៅដូចនេះ៖

.. image:: img/csg_room_result.png

អ្នកបានបង្កើតគំរូកម្រិតបន្ទប់ដោយជោគជ័យជាមួយឧបករណ៍ CSG នៅក្នុង Godot។
ឧបករណ៍ CSG អាចត្រូវបានប្រើសម្រាប់រចនាកម្រិតគ្រប់ប្រភេទ ដូចជាផ្លូវវង្វេង (maze) ឬទីក្រុង; ស្វែងយល់ពីដែនកំណត់របស់វានៅពេលរចនាហ្គេមរបស់អ្នក។

ការប្រើប្រាស់ prototype textures
--------------------------------

:ref:`doc_standard_material_3d` របស់ Godot គាំទ្រ *triplanar mapping* ដែលអាចប្រើដើម្បីអនុវត្ត texture ដោយស្វ័យប្រវត្តិទៅលើវត្ថុណាមួយដោយមិនខូចទ្រង់ទ្រាយ។ នេះមានភាពងាយស្រួលនៅពេលប្រើ CSG ព្រោះ Godot មិនទាន់គាំទ្រការកែសម្រួល UV maps នៅលើ CSG nodes នៅឡើយទេ។ Triplanar mapping មានល្បឿនយឺតគួរសម ដែលជាធម្មតាកំណត់ការប្រើប្រាស់របស់វាចំពោះផ្ទៃធម្មជាតិដូចជាដី (terrain)។ ទោះជាយ៉ាងណា នៅពេលបង្កើតគំរូ វាអាចត្រូវបានប្រើដើម្បីអនុវត្ត texture យ៉ាងរហ័សទៅលើកម្រិតដែលផ្អែកលើ CSG។

.. note:: ប្រសិនបើអ្នកត្រូវការ texture ខ្លះសម្រាប់ការបង្កើតគំរូ Kenney បានបង្កើត
          `សំណុំ prototype textures ដែលមានអាជ្ញាប័ណ្ណ CC0 <https://kenney.nl/assets/prototype-textures>`__។

មានវិធីពីរយ៉ាងដើម្បីអនុវត្ត material ទៅលើ CSG node៖

- អនុវត្តវាទៅលើ CSGCombiner3D node ជា material override
  (**Geometry > Material Override** នៅក្នុង Inspector)។ នេះនឹងប៉ះពាល់ដល់កូនរបស់វាដោយស្វ័យប្រវត្តិ ប៉ុន្តែនឹងធ្វើឱ្យមិនអាចផ្លាស់ប្តូរ material នៅក្នុងកូននីមួយៗបានទេ។
- អនុវត្ត material ទៅលើ nodes នីមួយៗ (**Material** នៅក្នុង Inspector)។ តាមវិធីនេះ CSG node នីមួយៗអាចមានរូបរាងផ្ទាល់ខ្លួនរបស់វា។ CSG nodes ដែលដកចេញ (Subtractive) នឹងអនុវត្ត material របស់ពួកវាទៅលើ nodes ដែលពួកវាកំពុង "កាត់ចូល"។

ដើម្បីអនុវត្ត triplanar mapping ទៅលើ CSG node សូមជ្រើសរើសវា ចូលទៅកាន់ Inspector ចុចអក្សរ **[empty]** នៅជាប់ **Material Override** (ឬ **Material** សម្រាប់ CSG nodes នីមួយៗ)។ ជ្រើសរើស **New StandardMaterial3D**។ ចុចលើរូបតំណាង material ដែលទើបបង្កើតដើម្បីកែសម្រួលវា។ បើកផ្នែក **Albedo** ហើយផ្ទុក texture ចូលទៅក្នុងលក្ខណៈសម្បត្តិ **Texture**។ ឥឡូវនេះ បើកផ្នែក **Uv1** ហើយធីក **Triplanar**។ អ្នកអាចផ្លាស់ប្តូរ texture offset និង scale នៅលើអ័ក្សនីមួយៗដោយកែសម្រួលលក្ខណៈសម្បត្តិ **Scale** និង **Offset** នៅខាងលើនោះ។ តម្លៃខ្ពស់ជាងនៅក្នុងលក្ខណៈសម្បត្តិ **Scale** នឹងធ្វើឱ្យ texture ធ្វើម្តងទៀតញឹកញាប់ជាងមុន។

.. tip:: អ្នកអាចចម្លង StandardMaterial3D ដើម្បីប្រើវាឡើងវិញនៅទូទាំង CSG nodes។ ដើម្បីធ្វើដូច្នេះ សូមចុចព្រួញទម្លាក់ចុះនៅជាប់លក្ខណៈសម្បត្តិ material នៅក្នុង Inspector ហើយជ្រើសរើស **Copy**។ ដើម្បីបិទភ្ជាប់វា សូមជ្រើសរើស node ដែលអ្នកចង់អនុវត្ត material ទៅលើ ចុចព្រួញទម្លាក់ចុះនៅជាប់លក្ខណៈសម្បត្តិ material របស់វា រួចជ្រើសរើស **Paste**។

.. _doc_csg_tools_converting_to_mesh_instance_3d:

ការបម្លែងទៅជា MeshInstance3D
-----------------------------

ចាប់តាំងពី Godot 4.4 មក អ្នកអាចបម្លែង CSG node និងកូនរបស់វាទៅជា :ref:`class_MeshInstance3D` node។

នេះមានអត្ថប្រយោជន៍ជាច្រើន៖

- Bake lightmaps ព្រោះ UV2 អាចត្រូវបានបង្កើតនៅលើ MeshInstance3D។
- Bake occlusion culling ព្រោះដំណើរការ occlusion culling bake គិតគូរតែ MeshInstance3D ប៉ុណ្ណោះ។
- ពេលវេលាផ្ទុកលឿនជាងមុន ព្រោះ CSG mesh លែងត្រូវការសាងសង់ឡើងវិញនៅពេលឈុតឆាកផ្ទុកទៀតហើយ។
- ដំណើរការកាន់តែប្រសើរនៅពេលធ្វើបច្ចុប្បន្នភាព transform របស់ node ប្រសិនបើប្រើ mesh នៅក្នុង CSG node ផ្សេងទៀត។

ដើម្បីបម្លែង CSG node ទៅជា MeshInstance3D node សូមជ្រើសរើសវា រួចជ្រើសរើស
**CSG > Bake Mesh Instance** នៅក្នុងរបារឧបករណ៍។ MeshInstance3D node នឹងត្រូវបានបង្កើតជា sibling (កម្រិតស្មើគ្នា)។ ចំណាំថា CSG node ដែលត្រូវបានប្រើសម្រាប់ baking **មិន** ត្រូវបានលាក់ដោយស្វ័យប្រវត្តិទេ ដូច្នេះកុំភ្លេចលាក់វាដើម្បីការពារធរណីមាត្ររបស់វាកុំឱ្យត្រួតលើ MeshInstance3D ដែលទើបបង្កើតថ្មី។

អ្នកក៏អាចបង្កើត trimesh collision shape ដោយប្រើ **CSG > Bake Collision Shape** ផងដែរ។
:ref:`class_CollisionShape3D` node ដែលបានបង្កើតត្រូវតែជាកូនរបស់ :ref:`class_StaticBody3D`
ឬ :ref:`class_AnimatableBody3D` node ដើម្បីឱ្យមានប្រសិទ្ធភាព។

.. tip::

    កុំភ្លេចរក្សាទុក CSG node ដើមនៅក្នុង scene tree ដើម្បីឱ្យអ្នកអាចធ្វើការផ្លាស់ប្តូរធរណីមាត្រនៅពេលក្រោយប្រសិនបើចាំបាច់។ ដើម្បីធ្វើការផ្លាស់ប្តូរធរណីមាត្រ សូមលុប MeshInstance3D node ហើយធ្វើឱ្យ root CSG node មើលឃើញម្តងទៀត។

ការនាំចេញជា glTF
-----------------

វាអាចមានប្រយោជន៍ក្នុងការរៀបចំប្លង់កម្រិតដោយប្រើ CSG រួចនាំចេញវាជាម៉ូដែល 3D ដើម្បីនាំចូលទៅក្នុងកម្មវិធីគូរ 3D។ អ្នកអាចធ្វើដូចនេះបានដោយជ្រើសរើស **Scene > Export As... > glTF 2.0 Scene**។

.. image:: img/export_as_gltf.webp
