.. _doc_introduction_to_shaders:

សេចក្តីផ្តើមអំពី Shaders
========================

ទំព័រនេះពន្យល់អំពីអ្វីទៅជា shaders និងផ្តល់ឱ្យអ្នកនូវទិដ្ឋភាពទូទៅអំពីរបៀបដែលពួកវាដំណើរការនៅក្នុង Godot។ សម្រាប់ឯកសារយោងលម្អិតនៃភាសា shading របស់ម៉ាស៊ីនហ្គេមនេះ សូមមើល :ref:`doc_shading_language`។

Shaders គឺជាកម្មវិធីពិសេសមួយប្រភេទដែលដំណើរការនៅលើ Graphics Processing Units (GPUs)។ ដំបូងឡើយពួកវាត្រូវបានប្រើដើម្បីធ្វើ shading លើឈុតឆាក 3D ប៉ុន្តែសព្វថ្ងៃនេះអាចធ្វើអ្វីៗបានច្រើនជាងនេះទៀត។ អ្នកអាចប្រើពួកវាដើម្បីគ្រប់គ្រងរបៀបដែលម៉ាស៊ីនហ្គេមគូរ geometry និង pixels នៅលើអេក្រង់ ដែលអនុញ្ញាតឱ្យអ្នកបង្កើតបែបផែនគ្រប់ប្រភេទ។

ម៉ាស៊ីន render ទំនើបដូចជា Godot គូរអ្វីៗគ្រប់យ៉ាងដោយប្រើ shaders៖ កាតក្រាហ្វិកអាចដំណើរការពាក្យបញ្ជារាប់ពាន់ក្នុងពេលដំណាលគ្នា ដែលនាំឱ្យមានល្បឿន render ដ៏លឿនអស្ចារ្យ។

ទោះជាយ៉ាងណាក៏ដោយ ដោយសារតែលក្ខណៈដំណើរការស្របគ្នា (parallel) របស់វា shaders មិនដំណើរការព័ត៌មានដូចកម្មវិធីធម្មតាទេ។ កូដ shader ដំណើរការលើ vertex ឬ pixel នីមួយៗដាច់ដោយឡែកពីគ្នា។ អ្នកក៏មិនអាចរក្សាទុកទិន្នន័យរវាង frames បានដែរ។ ជាលទ្ធផល នៅពេលធ្វើការជាមួយ shaders អ្នកត្រូវសរសេរកូដ និងគិតខុសពីភាសាសរសេរកម្មវិធីផ្សេងទៀត។

ឧបមាថាអ្នកចង់ធ្វើបច្ចុប្បន្នភាព pixels ទាំងអស់នៅក្នុង texture ទៅជាពណ៌ដែលបានផ្តល់ឱ្យ។ នៅក្នុង GDScript កូដរបស់អ្នកនឹងប្រើរង្វិលជុំ ``for``៖

::

    for x in range(width):
        for y in range(height):
            set_color(x, y, some_color)

កូដរបស់អ្នកគឺជាផ្នែកមួយនៃរង្វិលជុំរួចទៅហើយនៅក្នុង shader ដូច្នេះកូដដែលត្រូវគ្នានឹងមើលទៅដូចនេះ។

.. code-block:: glsl

    shader_type canvas_item;

    void fragment() {
        COLOR = some_color;
    }

.. note::

   កាតក្រាហ្វិកហៅអនុគមន៍ ``fragment()`` មួយដង ឬច្រើនដងសម្រាប់ pixel នីមួយៗដែលវាត្រូវគូរ។ ព័ត៌មានបន្ថែមអំពីរឿងនេះនៅខាងក្រោម។

Shaders នៅក្នុង Godot
---------------------

Godot ផ្តល់នូវភាសា shading ដែលផ្អែកលើ OpenGL Shading Language (GLSL) ដ៏ពេញនិយម ប៉ុន្តែត្រូវបានសម្រួលឱ្យសាមញ្ញជាង។ ម៉ាស៊ីនហ្គេមដោះស្រាយការងារចាប់ផ្តើមកម្រិតទាបមួយចំនួនសម្រាប់អ្នក ដែលធ្វើឱ្យវាកាន់តែងាយស្រួលក្នុងការសរសេរ shaders ស្មុគស្មាញ។

នៅក្នុង Godot, shaders ត្រូវបានបង្កើតឡើងពីអនុគមន៍សំខាន់ៗដែលហៅថា "processor functions"។ Processor functions គឺជាចំណុចចូលសម្រាប់ shader របស់អ្នកទៅក្នុងកម្មវិធី។ មាន processor functions ចំនួនប្រាំពីរផ្សេងគ្នា។

1. អនុគមន៍ ``vertex()`` ដំណើរការលើ vertices ទាំងអស់នៅក្នុង mesh ហើយកំណត់ទីតាំងរបស់ពួកវា និងអថេរ per-vertex មួយចំនួនទៀត។ ត្រូវបានប្រើនៅក្នុង :ref:`canvas_item shaders <doc_canvas_item_shader>` និង :ref:`spatial shaders <doc_spatial_shader>`។

2. អនុគមន៍ ``fragment()`` ដំណើរការសម្រាប់រាល់ pixel ដែលគ្របដណ្តប់ដោយ mesh។ វាប្រើតម្លៃដែលបញ្ចេញដោយអនុគមន៍ ``vertex()`` ដែលត្រូវបាន interpolate រវាង vertices។ ត្រូវបានប្រើនៅក្នុង :ref:`canvas_item shaders <doc_canvas_item_shader>` និង :ref:`spatial shaders <doc_spatial_shader>`។

3. អនុគមន៍ ``light()`` ដំណើរការសម្រាប់រាល់ pixel និងសម្រាប់រាល់ពន្លឺ។ វាយកអថេរពីអនុគមន៍ ``fragment()`` និងពីការដំណើរការមុនៗរបស់វា។ ត្រូវបានប្រើនៅក្នុង :ref:`canvas_item shaders <doc_canvas_item_shader>` និង :ref:`spatial shaders <doc_spatial_shader>`។

4. អនុគមន៍ ``start()`` ដំណើរការសម្រាប់រាល់ particle នៅក្នុងប្រព័ន្ធ particle ម្តងនៅពេល particle ត្រូវបានបង្កើតឡើងដំបូង។ ត្រូវបានប្រើនៅក្នុង :ref:`particles shaders <doc_particle_shader>`។

5. អនុគមន៍ ``process()`` ដំណើរការសម្រាប់រាល់ particle នៅក្នុងប្រព័ន្ធ particle សម្រាប់ frame នីមួយៗ។ ត្រូវបានប្រើនៅក្នុង :ref:`particles shaders <doc_particle_shader>`។

6. អនុគមន៍ ``sky()`` ដំណើរការសម្រាប់រាល់ pixel នៅក្នុង radiance cubemap នៅពេល radiance cubemap ត្រូវធ្វើបច្ចុប្បន្នភាព និងសម្រាប់រាល់ pixel នៅលើអេក្រង់បច្ចុប្បន្ន។ ត្រូវបានប្រើនៅក្នុង :ref:`sky shaders <doc_sky_shader>`។

7. អនុគមន៍ ``fog()`` ដំណើរការសម្រាប់រាល់ froxel នៅក្នុង volumetric fog froxel buffer ដែលកាត់គ្នាជាមួយ :ref:`FogVolume <class_FogVolume>`។ ត្រូវបានប្រើដោយ :ref:`fog shaders <doc_fog_shader>`។

.. warning::

    អនុគមន៍ ``light()`` នឹងមិនដំណើរការទេ ប្រសិនបើ render mode ``vertex_lighting`` ត្រូវបានបើក ឬប្រសិនបើ **Rendering > Quality > Shading > Force Vertex Shading** ត្រូវបានបើកនៅក្នុង Project Settings។ វាត្រូវបានបើកតាមលំនាំដើមនៅលើឧបករណ៍ចល័ត។

.. note::

   Godot ក៏បង្ហាញ API សម្រាប់អ្នកប្រើប្រាស់ដើម្បីសរសេរ GLSL shaders ផ្ទាល់ខ្លួនទាំងស្រុងផងដែរ។ សម្រាប់ព័ត៌មានបន្ថែម សូមមើល :ref:`doc_compute_shaders`។

ប្រភេទ Shader (Shader types)
----------------------------

ជំនួសឱ្យការផ្តល់ការកំណត់ទូទៅសម្រាប់ការប្រើប្រាស់ទាំងអស់ (2D, 3D, particles, sky, fog) អ្នកត្រូវតែបញ្ជាក់ប្រភេទនៃ shader ដែលអ្នកកំពុងសរសេរ។ ប្រភេទផ្សេងៗគ្នាគាំទ្រ render modes អថេរភ្ជាប់មកជាមួយ និងអនុគមន៍ដំណើរការផ្សេងៗគ្នា។

នៅក្នុង Godot, shaders ទាំងអស់ត្រូវបញ្ជាក់ប្រភេទរបស់វានៅក្នុងបន្ទាត់ដំបូង ដូចនេះ៖

.. code-block:: glsl

    shader_type spatial;

នេះគឺជាប្រភេទដែលមាន៖

* :ref:`spatial <doc_spatial_shader>` សម្រាប់ការ render 3D។
* :ref:`canvas_item <doc_canvas_item_shader>` សម្រាប់ការ render 2D។
* :ref:`particles <doc_particle_shader>` សម្រាប់ប្រព័ន្ធ particle។
* :ref:`sky <doc_sky_shader>` ដើម្បី render :ref:`Skies <class_Sky>`។
* :ref:`fog <doc_fog_shader>` ដើម្បី render :ref:`FogVolumes <class_FogVolume>`។
* :ref:`texture_blit <doc_texture_blit_shader>` ដើម្បី render :ref:`DrawableTexture2Ds <class_DrawableTexture2D>`។

Render modes
------------

Shaders មាន render modes ជាជម្រើសដែលអ្នកអាចបញ្ជាក់នៅលើបន្ទាត់ទីពីរ បន្ទាប់ពីប្រភេទ shader ដូចនេះ៖

.. code-block:: glsl

    shader_type spatial;
    render_mode unshaded, cull_disabled;

Render modes ផ្លាស់ប្តូររបៀបដែល Godot អនុវត្ត shader។ ឧទាហរណ៍ mode ``unshaded`` ធ្វើឱ្យម៉ាស៊ីនហ្គេមរំលងអនុគមន៍ light processor ដែលភ្ជាប់មកជាមួយ។

ប្រភេទ shader នីមួយៗមាន render modes ផ្សេងៗគ្នា។ សូមមើលឯកសារយោងសម្រាប់ប្រភេទ shader នីមួយៗសម្រាប់បញ្ជីពេញលេញនៃ render modes។

Vertex processor
~~~~~~~~~~~~~~~~

អនុគមន៍ដំណើរការ ``vertex()`` ត្រូវបានហៅម្តងសម្រាប់រាល់ vertex នៅក្នុង ``spatial`` និង ``canvas_item`` shaders។

vertex នីមួយៗនៅក្នុង geometry នៃពិភពរបស់អ្នកមានលក្ខណៈសម្បត្តិដូចជាទីតាំង និងពណ៌។ អនុគមន៍នេះកែប្រែតម្លៃទាំងនោះ ហើយបញ្ជូនពួកវាទៅអនុគមន៍ fragment។ អ្នកក៏អាចប្រើវាដើម្បីបញ្ជូនទិន្នន័យបន្ថែមទៅអនុគមន៍ fragment ដោយប្រើ varyings ផងដែរ។

តាមលំនាំដើម Godot បំប្លែងព័ត៌មាន vertex របស់អ្នកសម្រាប់អ្នក ដែលចាំបាច់ដើម្បីបញ្ចាំង geometry ទៅលើអេក្រង់។ អ្នកអាចប្រើ render modes ដើម្បីបំប្លែងទិន្នន័យដោយខ្លួនឯង; សូមមើល :ref:`ឯកសារ Spatial shader <doc_spatial_shader>` សម្រាប់ឧទាហរណ៍។

Fragment processor
~~~~~~~~~~~~~~~~~~

អនុគមន៍ដំណើរការ ``fragment()`` ត្រូវបានប្រើដើម្បីរៀបចំប៉ារ៉ាម៉ែត្រ material របស់ Godot សម្រាប់ pixel នីមួយៗ។ កូដនេះដំណើរការលើរាល់ pixel ដែលមើលឃើញដែលវត្ថុ ឬ primitive គូរ។ វាមានតែនៅក្នុង ``spatial`` និង ``canvas_item`` shaders ប៉ុណ្ណោះ។

ការប្រើប្រាស់ស្តង់ដារនៃអនុគមន៍ fragment គឺដើម្បីកំណត់លក្ខណៈសម្បត្តិ material ដែលប្រើសម្រាប់គណនាពន្លឺ។ ឧទាហរណ៍ អ្នកនឹងកំណត់តម្លៃសម្រាប់ ``ROUGHNESS``, ``RIM``, ឬ ``TRANSMISSION`` ដែលនឹងប្រាប់អនុគមន៍ light ពីរបៀបដែលពន្លឺឆ្លើយតបទៅនឹង fragment នោះ។ នេះធ្វើឱ្យវាអាចគ្រប់គ្រង shading pipeline ដ៏ស្មុគស្មាញដោយមិនចាំបាច់ឱ្យអ្នកប្រើប្រាស់សរសេរកូដច្រើនទេ។ ប្រសិនបើអ្នកមិនត្រូវការមុខងារភ្ជាប់មកជាមួយនេះទេ អ្នកអាចមិនអើពើវា ហើយសរសេរអនុគមន៍ដំណើរការពន្លឺផ្ទាល់ខ្លួនរបស់អ្នក ហើយ Godot នឹងធ្វើឱ្យវាប្រសើរឡើង (optimize) ដោយដកផ្នែកដែលមិនប្រើចេញ។ ឧទាហរណ៍ ប្រសិនបើអ្នកមិនសរសេរតម្លៃទៅ ``RIM`` ទេ Godot នឹងមិនគណនា rim lighting ឡើយ។ ក្នុងអំឡុងពេល compile, Godot ពិនិត្យមើលថាតើ ``RIM`` ត្រូវបានប្រើឬអត់; ប្រសិនបើមិនប្រើទេ វានឹងកាត់កូដដែលត្រូវគ្នាទាំងអស់ចេញ។ ដូច្នេះ អ្នកនឹងមិនខ្ជះខ្ជាយការគណនាលើបែបផែនដែលអ្នកមិនប្រើនោះទេ។

Light processor
~~~~~~~~~~~~~~~

``light()`` processor ក៏ដំណើរការសម្រាប់ pixel នីមួយៗដែរ ហើយវាដំណើរការម្តងសម្រាប់រាល់ពន្លឺដែលប៉ះពាល់ដល់វត្ថុ។ វាមិនដំណើរការទេ ប្រសិនបើគ្មានពន្លឺណាមួយប៉ះពាល់ដល់វត្ថុ។ វាមានជាអនុគមន៍ដែលត្រូវបានហៅនៅក្នុង ``fragment()`` processor ហើយជាធម្មតាដំណើរការលើលក្ខណៈសម្បត្តិ material ដែលបានរៀបចំនៅក្នុងអនុគមន៍ ``fragment()``។

``light()`` processor ដំណើរការខុសគ្នានៅក្នុង 2D បើធៀបនឹងនៅក្នុង 3D; សម្រាប់ការពិពណ៌នាអំពីរបៀបដែលវាដំណើរការនៅក្នុងប្រភេទនីមួយៗ សូមមើលឯកសាររបស់ពួកវាគឺ :ref:`CanvasItem shaders <doc_canvas_item_shader>` និង :ref:`Spatial shaders <doc_spatial_shader>` រៀងគ្នា។
