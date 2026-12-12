:article_outdated: True

.. _doc_particle_systems_2d:

ប្រព័ន្ធ Particle 2D (2D particle systems)
==========================================

សេចក្តីផ្តើម
------------

ប្រព័ន្ធ Particle ត្រូវបានប្រើដើម្បីធ្វើត្រាប់តាមបែបផែនរូបវន្តស្មុគស្មាញ
ដូចជាផ្កាភ្លើង ភ្លើង particles វេទមន្ត ផ្សែង អ័ព្ទ ជាដើម។

គំនិតគឺថា "particle" មួយត្រូវបានបញ្ចេញនៅចន្លោះពេលថេរ និងមានអាយុកាលថេរ។ ក្នុងអំឡុងពេលអាយុកាលរបស់វា particle នីមួយៗនឹងមានឥរិយាបថមូលដ្ឋានដូចគ្នា។ អ្វីដែលធ្វើឱ្យ particle នីមួយៗខុសពី particle ផ្សេងទៀត និងផ្តល់នូវរូបរាងធម្មជាតិជាងមុន គឺ "ភាពចៃដន្យ (randomness)" ដែលភ្ជាប់ជាមួយប៉ារ៉ាម៉ែត្រនីមួយៗ។ និយាយឱ្យខ្លី ការបង្កើតប្រព័ន្ធ particle មានន័យថាការកំណត់ប៉ារ៉ាម៉ែត្ររូបវិទ្យាមូលដ្ឋាន ហើយបន្ទាប់មកបន្ថែមភាពចៃដន្យទៅលើពួកវា។

ណូត Particle (Particle nodes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Godot ផ្តល់ណូតពីរផ្សេងគ្នាសម្រាប់ particles 2D គឺ :ref:`class_GPUParticles2D`
និង :ref:`class_CPUParticles2D`។ GPUParticles2D មានភាពទំនើបជាង និងប្រើ GPU ដើម្បីដំណើរការបែបផែន particle។ CPUParticles2D គឺជាជម្រើសដែលដំណើរការដោយ CPU ដែលមានមុខងារស្ទើរតែដូចគ្នានឹង GPUParticles2D ប៉ុន្តែមានដំណើរការទាបជាងនៅពេលប្រើ particles ចំនួនច្រើន។ ម៉្យាងវិញទៀត CPUParticles2D អាចដំណើរការបានល្អជាងនៅលើប្រព័ន្ធដែលមានសមត្ថភាពទាប ឬក្នុងស្ថានភាពដែល GPU កកស្ទះ។

ខណៈពេលដែល GPUParticles2D ត្រូវបានកំណត់រចនាសម្ព័ន្ធតាមរយៈ :ref:`class_ParticleProcessMaterial`
(និងជាជម្រើសជាមួយ shader ផ្ទាល់ខ្លួន) ជម្រើសដែលត្រូវគ្នាត្រូវបានផ្តល់ជូនតាមរយៈលក្ខណៈសម្បត្តិណូតនៅក្នុង CPUParticles2D (លើកលែងតែការកំណត់ trail)។

ឆ្ពោះទៅមុខ មិនមានផែនការបន្ថែមមុខងារថ្មីទៅ CPUParticles2D ទេ ទោះបីជា pull requests ដើម្បីបន្ថែមមុខងារដែលមានរួចហើយនៅក្នុង GPUParticles2D នឹងត្រូវបានទទួលយកក៏ដោយ។ សម្រាប់ហេតុផលនោះ យើងសូមណែនាំឱ្យប្រើ GPUParticles2D លុះត្រាតែអ្នកមានហេតុផលច្បាស់លាស់មិនប្រើវា។

អ្នកអាចបំប្លែងណូត CPUParticles2D ទៅជាណូត GPUParticles2D ដោយចុចលើណូតនៅក្នុងមែកធាងឈុត ជ្រើសរើសកន្លែងធ្វើការ 2D ហើយជ្រើសរើស
:menu:`CPUParticles2D > Convert to GPUParticles2D` នៅក្នុងរបារឧបករណ៍។

.. image:: img/particles_convert.webp

វាក៏អាចបំប្លែងណូត GPUParticles2D ទៅជាណូត CPUParticles2D ផងដែរ
ទោះជាយ៉ាងណាក៏ដោយ អាចមានបញ្ហាប្រសិនបើអ្នកប្រើមុខងារសម្រាប់តែ GPU ប៉ុណ្ណោះ។

ផ្នែកដែលនៅសល់នៃមេរៀននេះនឹងប្រើណូត GPUParticles2D។ ដំបូង បន្ថែមណូត GPUParticles2D ទៅក្នុងឈុតរបស់អ្នក។ បន្ទាប់ពីបង្កើតណូតនោះ អ្នកនឹងសម្គាល់ឃើញថាវាកំពុងបញ្ចេញចំណុចពណ៌សចុះក្រោម។

.. image:: img/particles1.png

Texture
~~~~~~~

ប្រព័ន្ធ particle អាចប្រើ texture តែមួយ ឬ *flipbook* ចលនា។ Flipbook គឺជា texture ដែលមានស៊ុមចលនាជាច្រើនដែលអាចចាក់ឡើងវិញ ឬជ្រើសរើសដោយចៃដន្យក្នុងអំឡុងពេលបញ្ចេញ។ នេះស្មើនឹង spritesheet សម្រាប់ particles។

Texture ត្រូវបានកំណត់តាមរយៈលក្ខណៈសម្បត្តិ :inspector:`Texture`៖

.. image:: img/particles2.webp

.. _doc_particle_systems_2d_using_flipbook:

ការប្រើប្រាស់ flipbook ចលនា
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Particle flipbooks ស័ក្តិសមសម្រាប់បង្កើតឡើងវិញនូវបែបផែនស្មុគស្មាញដូចជាផ្សែង ភ្លើង ការផ្ទុះ។ ពួកវាក៏អាចត្រូវបានប្រើដើម្បីបង្ហាញភាពខុសគ្នានៃ texture ដោយចៃដន្យ ដោយធ្វើឱ្យ particle នីមួយៗប្រើ texture ផ្សេងគ្នា។ អ្នកអាចស្វែងរករូបភាព particle flipbook ដែលមានស្រាប់តាមអ៊ីនធឺណិត ឬបង្ហាញពួកវាជាមុនដោយប្រើឧបករណ៍ខាងក្រៅដូចជា `Blender <https://www.blender.org/>`__ ឬ `EmberGen <https://jangafx.com/software/embergen/>`__។

.. figure:: img/particles_flipbook_result.webp
   :align: center
   :alt: ឧទាហរណ៍នៃប្រព័ន្ធ particle ដែលប្រើ flipbook texture

   ឧទាហរណ៍នៃប្រព័ន្ធ particle ដែលប្រើ flipbook texture

ការប្រើប្រាស់ flipbook ចលនាតម្រូវឱ្យមានការកំណត់រចនាសម្ព័ន្ធបន្ថែមបើប្រៀបធៀបទៅនឹង texture តែមួយ។ សម្រាប់គោលបំណងបង្ហាញ យើងនឹងប្រើ texture នេះដែលមាន 5 ជួរឈរ និង 7 ជួរដេក (ចុចកណ្តុរស្តាំហើយជ្រើសរើស :button:`Save as…`)៖

.. figure:: img/particles_flipbook_example.webp
   :align: center
   :width: 240
   :alt: ឧទាហរណ៍ particle flipbook texture

   ឥណទាន៖ `JoesAlotofthings <https://opengameart.org/content/alot-of-particles-indispersal-special-effect-alotofparticles30>`__
   (CC BY 4.0)

ដើម្បីប្រើ flipbook ចលនា អ្នកត្រូវតែបង្កើត CanvasItemMaterial ថ្មីមួយនៅក្នុងផ្នែក Material នៃណូត GPUParticles2D (ឬ CPUParticles2D)៖

.. figure:: img/particles_flipbook_create_canvasitemmaterial.webp
   :align: center
   :alt: ការបង្កើត CanvasItemMaterial នៅផ្នែកខាងក្រោមនៃ particles node inspector

   ការបង្កើត CanvasItemMaterial នៅផ្នែកខាងក្រោមនៃ particles node inspector

នៅក្នុង CanvasItemMaterial នេះ សូមបើក :inspector:`Particle Animation` ហើយកំណត់
:inspector:`H Frames` និង :inspector:`V Frames` ទៅតាមចំនួនជួរឈរ និងជួរដេកដែលមាននៅក្នុង flipbook texture របស់អ្នក៖

.. figure:: img/particles_flipbook_configure_canvasitemmaterial.webp
   :align: center
   :alt: ការកំណត់រចនាសម្ព័ន្ធ CanvasItemMaterial សម្រាប់ flipbook texture គំរូ

   ការកំណត់រចនាសម្ព័ន្ធ CanvasItemMaterial សម្រាប់ flipbook texture គំរូ

នៅពេលធ្វើរួចរាល់ ផ្នែក :ref:`Animation <doc_particle_systems_2d_animation>`
នៅក្នុង ParticleProcessMaterial (សម្រាប់ GPUParticles2D) ឬនៅក្នុង CPUParticles2D inspector
នឹងមានប្រសិទ្ធភាព។

.. tip::

    ប្រសិនបើ flipbook texture របស់អ្នកមានផ្ទៃខាងក្រោយពណ៌ខ្មៅជំនួសឱ្យផ្ទៃខាងក្រោយថ្លា អ្នកក៏នឹងត្រូវកំណត់ blend mode ទៅ **Add** ជំនួសឱ្យ **Mix** សម្រាប់ការបង្ហាញត្រឹមត្រូវ។ ម៉្យាងទៀត អ្នកអាចកែប្រែ texture ឱ្យមានផ្ទៃខាងក្រោយថ្លានៅក្នុងកម្មវិធីកែសម្រួលរូបភាព។ នៅក្នុង `GIMP <https://gimp.org>`__ នេះអាចត្រូវបានធ្វើដោយប្រើម៉ឺនុយ :menu:`Color > Color to Alpha`។

ប៉ារ៉ាម៉ែត្រពេលវេលា (Time parameters)
-------------------------------------

Lifetime
~~~~~~~~

រយៈពេលគិតជាវិនាទីដែល particle នីមួយៗនឹងរស់នៅ។ នៅពេលអាយុកាលបញ្ចប់ particle ថ្មីមួយត្រូវបានបង្កើតឡើងដើម្បីជំនួសវា។

Lifetime: 0.5

.. image:: img/paranim14.gif

Lifetime: 4.0

.. image:: img/paranim15.gif

One Shot
~~~~~~~~

នៅពេលបើក ណូត GPUParticles2D នឹងបញ្ចេញ particles ទាំងអស់របស់វាតែម្តងគត់ ហើយបន្ទាប់មកមិនបញ្ចេញម្តងទៀតទេ។

Preprocess
~~~~~~~~~~

ប្រព័ន្ធ Particle ចាប់ផ្តើមដោយគ្មាន particles ត្រូវបានបញ្ចេញទាល់តែសោះ ហើយបន្ទាប់មកចាប់ផ្តើមបញ្ចេញ។
នេះអាចជាភាពរអាក់រអួលនៅពេលផ្ទុកឈុតមួយ ហើយប្រព័ន្ធដូចជាភ្លើងគប់ អ័ព្ទ ជាដើម ចាប់ផ្តើមបញ្ចេញនៅពេលអ្នកចូល។ Preprocess ត្រូវបានប្រើដើម្បីអនុញ្ញាតឱ្យប្រព័ន្ធដំណើរការចំនួនវិនាទីដែលបានកំណត់ មុនពេលវាត្រូវបានគូរជាលើកដំបូង។

Speed Scale
~~~~~~~~~~~

Speed scale មានតម្លៃលំនាំដើម ``1`` ហើយត្រូវបានប្រើដើម្បីកែតម្រូវល្បឿននៃប្រព័ន្ធ particle។ ការបន្ថយតម្លៃនឹងធ្វើឱ្យ particles យឺតជាងមុន ខណៈពេលដែលការបង្កើនតម្លៃនឹងធ្វើឱ្យ particles លឿនជាងមុន។

Explosiveness
~~~~~~~~~~~~~

ប្រសិនបើអាយុកាលគឺ ``1`` ហើយមាន particles ចំនួន 10 វាមានន័យថា particle មួយនឹងត្រូវបានបញ្ចេញរៀងរាល់ 0.1 វិនាទី។ ប៉ារ៉ាម៉ែត្រ explosiveness ផ្លាស់ប្តូររឿងនេះ ហើយបង្ខំឱ្យ particles ត្រូវបានបញ្ចេញទាំងអស់គ្នា។ ចន្លោះតម្លៃគឺ៖

-  0៖ បញ្ចេញ particles នៅចន្លោះពេលទៀងទាត់ (តម្លៃលំនាំដើម)។
-  1៖ បញ្ចេញ particles ទាំងអស់ក្នុងពេលដំណាលគ្នា។

តម្លៃនៅចន្លោះកណ្តាលក៏ត្រូវបានអនុញ្ញាតផងដែរ។ មុខងារនេះមានប្រយោជន៍សម្រាប់ការបង្កើតការផ្ទុះ ឬការបាញ់ចេញនៃ particles ភ្លាមៗ៖

.. image:: img/paranim18.gif

Randomness
~~~~~~~~~~

ប៉ារ៉ាម៉ែត្ររូបវិទ្យាទាំងអស់អាចត្រូវបានធ្វើឱ្យចៃដន្យ។ តម្លៃចៃដន្យមានចាប់ពី ``0`` ដល់ ``1``។ រូបមន្តដើម្បីធ្វើឱ្យប៉ារ៉ាម៉ែត្រចៃដន្យគឺ៖

::

    initial_value = param_value + param_value * randomness

Fixed FPS
~~~~~~~~~

ការកំណត់នេះអាចត្រូវបានប្រើដើម្បីកំណត់ប្រព័ន្ធ particle ឱ្យបង្ហាញនៅកម្រិត FPS ថេរ។ ឧទាហរណ៍ ការផ្លាស់ប្តូរតម្លៃទៅ ``2`` នឹងធ្វើឱ្យ particles បង្ហាញនៅ 2 ស៊ុមក្នុងមួយវិនាទី។ សូមចំណាំថានេះមិនធ្វើឱ្យប្រព័ន្ធ particle ខ្លួនឯងយឺតនោះទេ។

កំណត់តម្លៃនេះទៅ ``0`` ដើម្បីធ្វើឱ្យ particles ធ្វើត្រាប់តាមរៀងរាល់ស៊ុមដែលបានបង្ហាញ។ នេះអាចបង្កើនតម្រូវការ GPU សម្រាប់ការរៀបចំ particle ស្មុគស្មាញ ប៉ុន្តែធានាថាការធ្វើត្រាប់តាម particle គឺរលូនតាមដែលអាចធ្វើទៅបាន។ សម្រាប់ particles ដែលបើកការប៉ះទង្គិច (collision) នេះក៏អាចធ្វើឱ្យប្រសើរឡើងនូវភាពជឿជាក់នៃការប៉ះទង្គិចផងដែរ។

Interpolate
~~~~~~~~~~~

នៅពេលបើក ប្រព័ន្ធ particle នឹង interpolate ទីតាំងនៃ particles រវាង fixed FPS tick នីមួយៗ (សូមមើលខាងលើ)។ នេះនាំឱ្យមានរូបភាពកាន់តែរលូន។ មានតែចលនា particle ប៉ុណ្ណោះដែលត្រូវបាន interpolated; ខ្សែកោងមាត្រដ្ឋាន និងពណ៌បច្ចុប្បន្នមិនត្រូវបាន interpolated ទេ។

លក្ខណៈសម្បត្តិនេះមិនមានប្រសិទ្ធភាពទេ ប្រសិនបើ :inspector:`Fixed FPS` គឺ ``0`` ព្រោះ particles នឹងត្រូវបានធ្វើត្រាប់តាមរៀងរាល់ស៊ុមដែលបានបង្ហាញ។

.. note::

    បច្ចុប្បន្ន Godot មិនគាំទ្រ
    :ref:`physics interpolation <doc_physics_interpolation_introduction>`
    សម្រាប់ GPUParticles2D ទេ។ សូមចំណាំថា physics interpolation មិនគួរត្រូវបានច្រឡំជាមួយនឹងលក្ខណៈសម្បត្តិ :inspector:`Interpolate` នៅលើ GPUParticles2D ឡើយ។

    ជាដំណោះស្រាយបណ្តោះអាសន្ន សូមបិទ physics interpolation សម្រាប់ណូត particles ដោយកំណត់ :menu:`Node > Physics Interpolation > Mode` នៅផ្នែកខាងក្រោមនៃ inspector ឬបំប្លែងណូតទៅជា CPUParticles2D ដែលគាំទ្រ physics interpolation។

Fract Delta
~~~~~~~~~~~

ការកំណត់ Fract Delta ទៅ :inspector:`true` ផ្តល់លទ្ធផលក្នុងការគណនា fractional delta ដែលមានបែបផែនបង្ហាញ particle កាន់តែរលូន។
ភាពរលូនកើនឡើងនេះកើតចេញពីភាពត្រឹមត្រូវខ្ពស់ជាងមុន។
ភាពខុសគ្នាអាចមើលឃើញច្បាស់ជាងនៅក្នុងប្រព័ន្ធដែលមានភាពចៃដន្យខ្ពស់ ឬ particles ដែលផ្លាស់ទីលឿន។
វាជួយរក្សាភាពស៊ីសង្វាក់គ្នានៃរូបភាពនៃប្រព័ន្ធ particle ដោយធានាថាចលនារបស់ particle នីមួយៗស្របនឹងអាយុកាលពិតប្រាកដរបស់វា។
បើគ្មានវាទេ particles អាចនឹងលោត ឬផ្លាស់ទីច្រើនជាងអ្វីដែលវាគួរធ្វើក្នុងស៊ុមតែមួយ ប្រសិនបើពួកវាត្រូវបានបញ្ចេញនៅចំណុចមួយនៅក្នុងស៊ុម។
ភាពត្រឹមត្រូវកាន់តែខ្លាំងមានការដោះដូរជាមួយដំណើរការ (performance tradeoff) ជាពិសេសនៅក្នុងប្រព័ន្ធដែលមានចំនួន particles ច្រើន។

ប៉ារ៉ាម៉ែត្រគូរ (Drawing parameters)
------------------------------------

Visibility Rect
~~~~~~~~~~~~~~~


ចតុកោណកែងភាពមើលឃើញ (visibility rectangle) គ្រប់គ្រងភាពមើលឃើញនៃ particles នៅលើអេក្រង់។ ប្រសិនបើចតុកោណកែងនេះនៅក្រៅ viewport ម៉ាស៊ីននឹងមិនបង្ហាញ particles នៅលើអេក្រង់ទេ។

លក្ខណៈសម្បត្តិ :Inspector:`X` និង :inspector:`Y` របស់ចតុកោណកែងគ្រប់គ្រងទីតាំងនៃជ្រុងខាងលើឆ្វេងរបស់ចតុកោណកែង ធៀបនឹងឧបករណ៍បញ្ចេញ particle។ លក្ខណៈសម្បត្តិ :inspector:`W` និង :inspector:`H` គ្រប់គ្រងទទឹង (Width) និងកម្ពស់ (Height) របស់វារៀងៗខ្លួន។

អ្នកអាចឱ្យ Godot បង្កើត Visibility Rect ដោយស្វ័យប្រវត្តិដោយប្រើរបារឧបករណ៍នៅពីលើទិដ្ឋភាព 2D។ ដើម្បីធ្វើដូច្នេះ ជ្រើសរើសណូត GPUParticles2D ហើយចុច
:menu:`Particles > Generate Visibility Rect`។ Godot នឹងធ្វើត្រាប់តាមណូត Particles2D ដែលបញ្ចេញ particles រយៈពេលពីរបីវិនាទី ហើយកំណត់ចតុកោណកែងឱ្យសមនឹងផ្ទៃដែល particles គ្របដណ្តប់។

Local Coords
~~~~~~~~~~~~

តាមលំនាំដើម ជម្រើសនេះត្រូវបានបិទ។ វាមានន័យថាលំហដែល particles ត្រូវបានបញ្ចេញទៅគឺជាលំហសកល (global) ហើយ **មិន** ទាក់ទងនឹងណូតទេ។ ប្រសិនបើណូតត្រូវបានផ្លាស់ទី particles ដែលមានស្រាប់មិនត្រូវបានផ្លាស់ទីជាមួយវាទេ៖

.. image:: img/paranim21.gif

ប្រសិនបើបើក particles នឹងបញ្ចេញទៅលំហមូលដ្ឋាន (local space) ដែលមានន័យថាប្រសិនបើណូតត្រូវបានផ្លាស់ទី particles ដែលបានបញ្ចេញរួចហើយក៏ត្រូវបានប៉ះពាល់ផងដែរ៖

.. image:: img/paranim20.gif

Draw Order
~~~~~~~~~~

នេះគ្រប់គ្រងលំដាប់ដែល particles នីមួយៗត្រូវបានគូរ៖

- :inspector:`Index`៖ particles ត្រូវបានគូរតាមលំដាប់នៃការបញ្ចេញរបស់វា (លំនាំដើម)។
- :inspector:`Lifetime`៖ particles ត្រូវបានគូរតាមលំដាប់នៃអាយុកាលដែលនៅសល់។ និយាយម្យ៉ាងទៀត particle ដែលមានអាយុកាលខ្ពស់បំផុតត្រូវបានគូរនៅខាងមុខ។
- :inspector:`Reverse Lifetime`៖ particles ត្រូវបានគូរតាមលំដាប់បញ្ច្រាសនៃអាយុកាលដែលនៅសល់។ និយាយម្យ៉ាងទៀត particle ដែលមានអាយុកាលទាបបំផុតត្រូវបានគូរនៅខាងមុខ។

ការកំណត់ Particle Process Material
------------------------------------

សម្រាប់ព័ត៌មានអំពីការកំណត់នៅក្នុង ParticleProcessMaterial សូមមើល :ref:`ទំព័រនេះ<doc_particle_process_material_2d>`។
