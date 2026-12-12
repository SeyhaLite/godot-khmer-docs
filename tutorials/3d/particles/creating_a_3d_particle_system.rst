.. _doc_creating_3d_particle_system:

ការបង្កើតប្រព័ន្ធភាគល្អិត 3D
----------------------------

.. figure:: img/particle_node_new.webp
   :align: right

   លក្ខណសម្បត្តិ particle node ដែលចាំបាច់

ដើម្បីចាប់ផ្តើមជាមួយភាគល្អិត រឿងដំបូងដែលយើងត្រូវធ្វើគឺបន្ថែម node ``GPUParticles3D`` ទៅក្នុង scene។ មុនពេលយើងអាចមើលឃើញភាគល្អិតណាមួយជាក់ស្តែង យើងត្រូវដំឡើងប៉ារ៉ាម៉ែត្រពីរនៅលើ node៖ ``Process Material`` និងយ៉ាងហោចណាស់ ``Draw Pass`` មួយ។

Process material
~~~~~~~~~~~~~~~~

ដើម្បីបន្ថែម process material ទៅក្នុង particles node របស់អ្នក សូមចូលទៅកាន់ ``Process Material`` នៅក្នុងបន្ទះ inspector។ ចុចលើប្រអប់នៅជាប់ ``Process Material`` ហើយពីម៉ឺនុយទម្លាក់ចុះ សូមជ្រើសរើស ``New ParticleProcessMaterial``។

.. figure:: img/particle_new_process_material.webp
   :align: right

   ការបង្កើត process material

:ref:`class_ParticleProcessMaterial` គឺជាប្រភេទ material ពិសេសមួយ។ យើងមិនប្រើវាដើម្បីគូរវត្ថុណាមួយឡើយ។ យើងប្រើវាដើម្បីធ្វើបច្ចុប្បន្នភាពទិន្នន័យ និងឥរិយាបថរបស់ភាគល្អិតនៅលើ GPU ជំនួសឱ្យ CPU ដែលផ្តល់នូវការបង្កើនប្រសិទ្ធភាពដំណើរការយ៉ាងខ្លាំង។ ការចុចលើ material ដែលទើបបន្ថែមថ្មីនឹងបង្ហាញបញ្ជីលក្ខណសម្បត្តិដ៏វែងមួយដែលអ្នកអាចកំណត់ដើម្បីគ្រប់គ្រងឥរិយាបថរបស់ភាគល្អិតនីមួយៗ។

Draw passes
~~~~~~~~~~~

.. figure:: img/particle_first_draw_pass.webp
   :align: right

   ត្រូវការ draw pass យ៉ាងហោចណាស់មួយ

ដើម្បីបង្ហាញ (render) ភាគល្អិតណាមួយ ចាំបាច់ត្រូវកំណត់ draw pass យ៉ាងហោចណាស់មួយ។ ដើម្បីធ្វើដូច្នេះ សូមចូលទៅកាន់ ``Draw Passes`` នៅក្នុងបន្ទះ inspector។ ចុចលើប្រអប់នៅជាប់ ``Pass 1`` ហើយជ្រើសរើស ``New QuadMesh`` ពីម៉ឺនុយទម្លាក់ចុះ។ បន្ទាប់មក ចុចលើ mesh នោះ ហើយកំណត់ ``Size`` របស់វាទៅ 0.1 សម្រាប់ទាំង ``x`` និង ``y``។ ការបន្ថយទំហំរបស់ mesh ធ្វើឱ្យវាកាន់តែងាយស្រួលបន្តិចក្នុងការបែងចែក meshes ភាគល្អិតនីមួយៗនៅដំណាក់កាលនេះ។

អ្នកអាចប្រើ draw passes រហូតដល់ 4 ក្នុងមួយប្រព័ន្ធភាគល្អិត។ Pass នីមួយៗអាចបង្ហាញ mesh ផ្សេងគ្នាជាមួយនឹង material ពិសេសផ្ទាល់ខ្លួនរបស់វា។ Draw passes ទាំងអស់ប្រើប្រាស់ទិន្នន័យដែលត្រូវបានគណនាដោយ process material ដែលជាវិធីសាស្ត្រដ៏មានប្រសិទ្ធភាពសម្រាប់បង្កើតបែបផែនស្មុគស្មាញ៖ គណនាឥរិយាបថភាគល្អិតតែម្តង ហើយបញ្ជូនវាទៅ render passes ច្រើន។

.. figure:: img/particle_two_draw_passes.webp

   ការប្រើប្រាស់ draw passes ច្រើន៖ ចតុកោណកែងពណ៌លឿង (pass1) និងស្វ៊ែរពណ៌ខៀវ (pass 2)

ប្រសិនបើអ្នកបានអនុវត្តតាមជំហានខាងលើ ប្រព័ន្ធភាគល្អិតរបស់អ្នកឥឡូវនេះគួរតែបញ្ចេញភាគល្អិតក្នុងលក្ខណៈដូចទឹកធ្លាក់ ដោយធ្វើឱ្យពួកវាផ្លាស់ទីចុះក្រោម និងបាត់ទៅវិញបន្ទាប់ពីប៉ុន្មានវិនាទី។ នេះគឺជាមូលដ្ឋានគ្រឹះសម្រាប់បែបផែនភាគល្អិតទាំងអស់។ សូមមើលឯកសារសម្រាប់លក្ខណសម្បត្តិ :ref:`particle <doc_3d_particles_properties>` និង :ref:`particle material <doc_process_material_properties>` ដើម្បីស្វែងយល់ពីរបៀបធ្វើឱ្យបែបផែនភាគល្អិតកាន់តែគួរឱ្យចាប់អារម្មណ៍។

.. figure:: img/particle_basic_system.webp

ការបំប្លែងភាគល្អិត
~~~~~~~~~~~~~~~~~~~

.. figure:: img/particle_convert_cpu.webp
   :align: right

   ការបំប្លែង GPU ទៅជា CPU particles

អ្នកអាចបំប្លែង GPU particles ទៅជា CPU particles នៅពេលណាក៏បានដោយប្រើធាតុនៅក្នុងម៉ឺនុយ viewport។ នៅពេលអ្នកធ្វើដូច្នេះ សូមចងចាំថាមិនមែនគ្រប់មុខងារទាំងអស់របស់ GPU particles សុទ្ធតែមានសម្រាប់ CPU particles នោះទេ ដូច្នេះប្រព័ន្ធភាគល្អិតដែលទទួលបាននឹងមើលទៅ និងមានឥរិយាបថខុសពីប្រព័ន្ធដើម។

អ្នកក៏អាចបំប្លែង CPU particles ទៅជា GPU particles វិញបានដែរ ប្រសិនបើអ្នកលែងត្រូវការប្រើ CPU particles ទៀតហើយ។ នេះក៏ត្រូវបានធ្វើពីម៉ឺនុយ viewport ផងដែរ។

មុខងារសំខាន់ៗមួយចំនួនដែលត្រូវបាត់បង់អំឡុងពេលបំប្លែងរួមមាន៖

- multiple draw passes
- turbulence
- sub-emitters
- trails
- attractors
- collision

អ្នកក៏បាត់បង់លក្ខណសម្បត្តិដូចខាងក្រោមផងដែរ៖

- ``Amount Ratio``
- ``Interp to End``
- ``Damping as Friction``
- ``Emission Shape Offset``
- ``Emission Shape Scale``
- ``Inherit Velocity Ratio``
- ``Velocity Pivot``
- ``Directional Velocity``
- ``Radial Velocity``
- ``Velocity Limit``
- ``Scale Over Velocity``

ការបំប្លែង GPU particles ទៅជា CPU particles អាចក្លាយជាការចាំបាច់នៅពេលអ្នកចង់ចេញផ្សាយហ្គេមនៅលើឧបករណ៍ចាស់ៗដែលមិនគាំទ្រ graphics APIs ទំនើបៗ។
