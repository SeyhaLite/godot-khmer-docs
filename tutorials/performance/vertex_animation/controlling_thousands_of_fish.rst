:article_outdated: True

.. _doc_controlling_thousands_of_fish:

ការគ្រប់គ្រងត្រីរាប់ពាន់ក្បាលដោយប្រើ Particles
===============================================

បញ្ហាជាមួយ :ref:`MeshInstance3D <class_MeshInstance3D>` គឺថាការធ្វើបច្ចុប្បន្នភាព transform array របស់ពួកវាមានការចំណាយខ្ពស់។
វាល្អសម្រាប់ដាក់វត្ថុនៅនឹងថ្កល់ជាច្រើនជុំវិញឈុតឆាក។ ប៉ុន្តែវានៅតែពិបាកក្នុងការផ្លាស់ទីវត្ថុទាំងនោះជុំវិញឈុតឆាក។

ដើម្បីធ្វើឱ្យ instance នីមួយៗផ្លាស់ទីតាមរបៀបដ៏គួរឱ្យចាប់អារម្មណ៍ យើងនឹងប្រើប្រាស់
node :ref:`GPUParticles3D <class_GPUParticles3D>`។ Particles ទាញយកអត្ថប្រយោជន៍ពីការបង្កើនល្បឿន GPU
ដោយគណនា និងកំណត់ព័ត៌មានសម្រាប់ instance នីមួយៗនៅក្នុង :ref:`Shader <class_Shader>`។

ជាដំបូង សូមបង្កើត Particles node មួយ។ បន្ទាប់មក នៅក្រោម "Draw Passes" កំណត់ "Draw Pass 1" របស់ Particle ទៅជា
:ref:`Mesh <class_Mesh>` របស់អ្នក។ បន្ទាប់មក នៅក្រោម "Process Material" បង្កើត
:ref:`ShaderMaterial <class_ShaderMaterial>` ថ្មីមួយ។

កំណត់ ``shader_type`` ទៅជា ``particles``។

.. code-block:: glsl

  shader_type particles

បន្ទាប់មក បន្ថែមអនុគមន៍ទាំងពីរខាងក្រោម៖

.. code-block:: glsl

  float rand_from_seed(in uint seed) {
    int k;
    int s = int(seed);
    if (s == 0)
      s = 305420679;
    k = s / 127773;
    s = 16807 * (s - k * 127773) - 2836 * k;
    if (s < 0)
      s += 2147483647;
    seed = uint(s);
    return float(seed % uint(65536)) / 65535.0;
  }

  uint hash(uint x) {
    x = ((x >> uint(16)) ^ x) * uint(73244475);
    x = ((x >> uint(16)) ^ x) * uint(73244475);
    x = (x >> uint(16)) ^ x;
    return x;
  }

អនុគមន៍ទាំងនេះមកពី :ref:`ParticleProcessMaterial <class_ParticleProcessMaterial>` លំនាំដើម។
ពួកវាត្រូវបានប្រើដើម្បីបង្កើតលេខចៃដន្យពី ``RANDOM_SEED`` របស់ particle នីមួយៗ។

លក្ខណៈពិសេសមួយអំពី particle shaders គឺថាអថេរដែលមានស្រាប់មួយចំនួនត្រូវបានរក្សាទុកឆ្លងកាត់ frame។
``TRANSFORM``, ``COLOR``, និង ``CUSTOM`` សុទ្ធតែអាចចូលប្រើប្រាស់បាននៅក្នុង shader របស់ mesh ហើយ
ក៏អាចចូលប្រើប្រាស់បាននៅក្នុង particle shader នៅពេលវាដំណើរការលើកក្រោយផងដែរ។

បន្ទាប់មក រៀបចំអនុគមន៍ ``start()`` របស់អ្នក។ Particles shaders មានអនុគមន៍ ``start()`` និង
អនុគមន៍ ``process()``។

កូដនៅក្នុងអនុគមន៍ ``start()`` ដំណើរការតែនៅពេលប្រព័ន្ធ particle ចាប់ផ្តើមប៉ុណ្ណោះ។
កូដនៅក្នុងអនុគមន៍ ``process()`` នឹងដំណើរការជានិច្ច។

យើងត្រូវបង្កើតលេខចៃដន្យចំនួន 4៖ 3 សម្រាប់បង្កើតទីតាំងចៃដន្យ និង 1 សម្រាប់គម្លាតចៃដន្យ
នៃវដ្តហែលទឹក។

ជាដំបូង បង្កើត seed ចំនួន 4 នៅខាងក្នុងអនុគមន៍ ``start()`` ដោយប្រើអនុគមន៍ ``hash()`` ដែលបានផ្តល់ខាងលើ៖

.. code-block:: glsl

  uint alt_seed1 = hash(NUMBER + uint(1) + RANDOM_SEED);
  uint alt_seed2 = hash(NUMBER + uint(27) + RANDOM_SEED);
  uint alt_seed3 = hash(NUMBER + uint(43) + RANDOM_SEED);
  uint alt_seed4 = hash(NUMBER + uint(111) + RANDOM_SEED);

បន្ទាប់មក ប្រើ seed ទាំងនោះដើម្បីបង្កើតលេខចៃដន្យដោយប្រើ ``rand_from_seed``៖

.. code-block:: glsl

  CUSTOM.x = rand_from_seed(alt_seed1);
  vec3 position = vec3(rand_from_seed(alt_seed2) * 2.0 - 1.0,
                       rand_from_seed(alt_seed3) * 2.0 - 1.0,
                       rand_from_seed(alt_seed4) * 2.0 - 1.0);

ជាចុងក្រោយ កំណត់ ``position`` ទៅឱ្យ ``TRANSFORM[3].xyz`` ដែលជាផ្នែកនៃ transform ដែលផ្ទុក
ព័ត៌មានទីតាំង។

.. code-block:: glsl

  TRANSFORM[3].xyz = position * 20.0;

សូមចងចាំថា កូដទាំងអស់នេះរហូតមកដល់ពេលនេះត្រូវដាក់នៅខាងក្នុងអនុគមន៍ ``start()``។

vertex shader សម្រាប់ mesh របស់អ្នកអាចនៅដដែលដូចក្នុងមេរៀនមុនដែរ។

ឥឡូវនេះអ្នកអាចផ្លាស់ទីត្រីនីមួយៗដោយឡែកពីគ្នានៅរាល់ frame ដោយបន្ថែមទៅលើ ``TRANSFORM`` ដោយផ្ទាល់
ឬដោយសរសេរទៅកាន់ ``VELOCITY``។

សូមបម្លែងទីតាំងត្រីដោយកំណត់ ``VELOCITY`` របស់ពួកវានៅក្នុងអនុគមន៍ ``start()``។

.. code-block:: glsl

  VELOCITY.z = 10.0;

នេះគឺជាវិធីមូលដ្ឋានបំផុតដើម្បីកំណត់ ``VELOCITY`` ដែល particle (ឬត្រី) នីមួយៗនឹងមានល្បឿនដូចគ្នា។

គ្រាន់តែកំណត់ ``VELOCITY`` អ្នកអាចធ្វើឱ្យត្រីហែលតាមអ្វីដែលអ្នកចង់បាន។ ឧទាហរណ៍ សូមសាកល្បងកូដ
ខាងក្រោម។

.. code-block:: glsl

  VELOCITY.z = cos(TIME + CUSTOM.x * 6.28) * 4.0 + 6.0;

នេះនឹងផ្តល់ឱ្យត្រីនីមួយៗនូវល្បឿនពិសេសរៀងៗខ្លួនចន្លោះពី ``2`` និង ``10``។

អ្នកក៏អាចឱ្យត្រីនីមួយៗផ្លាស់ប្តូរល្បឿនរបស់វាតាមពេលវេលា ប្រសិនបើអ្នកកំណត់ល្បឿននៅក្នុងអនុគមន៍ ``process()``។

ប្រសិនបើអ្នកបានប្រើ ``CUSTOM.y`` នៅក្នុងមេរៀនមុន អ្នកក៏អាចកំណត់ល្បឿននៃចលនាហែលទឹកដោយផ្អែក
លើ ``VELOCITY`` បានផងដែរ។ គ្រាន់តែប្រើ ``CUSTOM.y``។

.. code-block:: glsl

  CUSTOM.y = VELOCITY.z * 0.1;

កូដនេះផ្តល់ឱ្យអ្នកនូវឥរិយាបថដូចខាងក្រោម៖

.. image:: img/scene.gif

ដោយប្រើ ParticleProcessMaterial អ្នកអាចធ្វើឱ្យឥរិយាបថត្រីសាមញ្ញ ឬស្មុគស្មាញតាមដែលអ្នកចូលចិត្ត។ នៅក្នុង
មេរៀននេះ យើងបានកំណត់តែ Velocity ប៉ុណ្ណោះ ប៉ុន្តែនៅក្នុង Shaders ផ្ទាល់ខ្លួនរបស់អ្នក អ្នកក៏អាចកំណត់ ``COLOR``, ការបង្វិល, មាត្រដ្ឋាន
(តាមរយៈ ``TRANSFORM``) បានផងដែរ។ សូមយោងទៅ :ref:`Particles Shader Reference <doc_particle_shader>`
សម្រាប់ព័ត៌មានបន្ថែមអំពី particle shaders។
