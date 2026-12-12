.. _doc_making_trees:

ការបង្កើតដើមឈើ
==============

នេះគឺជាមេរៀនខ្លីមួយអំពីរបៀបបង្កើតដើមឈើ និងរុក្ខជាតិប្រភេទផ្សេងៗទៀតពីដំបូង។

គោលបំណងគឺមិនផ្តោតលើបច្ចេកទេសបង្កើតម៉ូដែល (modeling) នោះទេ (មានមេរៀនជាច្រើនរួចហើយអំពីរឿងនោះ) ប៉ុន្តែផ្តោតលើរបៀបធ្វើឱ្យពួកវាមើលទៅស្អាតនៅក្នុង Godot។

.. image:: img/tree_sway.gif

ចាប់ផ្តើមជាមួយដើមឈើមួយ
-----------------------

ខ្ញុំបានយកដើមឈើនេះពី SketchFab៖

.. image:: img/tree_base.png

https://sketchfab.com/models/ea5e6ed7f9d6445ba69589d503e8cebf

ហើយបានបើកវានៅក្នុង Blender។

លាបពណ៌ដោយប្រើ vertex colors
----------------------------

រឿងដំបូងដែលអ្នកប្រហែលជាចង់ធ្វើគឺប្រើ vertex colors ដើម្បីលាបពណ៌បង្ហាញពីកម្រិតដែលដើមឈើនឹងយោលនៅពេលមានខ្យល់។ គ្រាន់តែប្រើឧបករណ៍លាប vertex color នៃកម្មវិធីបង្កើតម៉ូដែល 3D ដែលអ្នកចូលចិត្ត ហើយលាបពណ៌ដូចនេះ៖

.. image:: img/tree_vertex_paint.png

រូបភាពនេះរាងលើសបន្តិច ប៉ុន្តែគំនិតគឺថាពណ៌បង្ហាញពីកម្រិតនៃការយោលដែលប៉ះពាល់ដល់ផ្នែកនីមួយៗនៃដើមឈើ។ មាត្រដ្ឋាននៅទីនេះបង្ហាញពីវាបានល្អជាង៖

.. image:: img/tree_gradient.png

សរសេរ shader ផ្ទាល់ខ្លួនសម្រាប់ស្លឹកឈើ
----------------------------------------

នេះគឺជាឧទាហរណ៍នៃ shader សម្រាប់ស្លឹកឈើ៖

.. code-block:: glsl

    shader_type spatial;
    render_mode depth_prepass_alpha, cull_disabled, world_vertex_coords;

នេះគឺជា spatial shader។ មិនមានការកាត់ផ្នែកខាងមុខ/ខាងក្រោយ (front/back culling) ទេ (ដូច្នេះស្លឹកឈើអាចមើលឃើញពីទាំងសងខាង) ហើយ alpha prepass ត្រូវបានប្រើ ដូច្នេះមានបញ្ហា depth artifacts តិចជាងមុនដែលបណ្តាលមកពីការប្រើប្រាស់ភាពថ្លា (transparency) (ហើយស្លឹកឈើក៏បញ្ចេញស្រមោលផងដែរ)។ ជាចុងក្រោយ សម្រាប់បែបផែនយោល (sway effect) ការប្រើ world coordinates ត្រូវបានណែនាំ ដូច្នេះដើមឈើអាចត្រូវបានចម្លង ផ្លាស់ទី ។ល។ ហើយវានឹងនៅតែដំណើរការជាមួយដើមឈើផ្សេងទៀតបានល្អ។

.. code-block:: glsl

    uniform sampler2D texture_albedo : source_color;
    uniform vec4 transmission : source_color;

នៅទីនេះ texture ត្រូវបានអាន ក៏ដូចជាពណ៌ transmission ដែលត្រូវបានប្រើដើម្បីបន្ថែមពន្លឺចាំងពីខាងក្រោយទៅលើស្លឹកឈើ ដើម្បីត្រាប់តាម subsurface scattering។


.. code-block:: glsl

    uniform float sway_speed = 1.0;
    uniform float sway_strength = 0.05;
    uniform float sway_phase_len = 8.0;

    void vertex() {
        float strength = COLOR.r * sway_strength;
        VERTEX.x += sin(VERTEX.x * sway_phase_len * 1.123 + TIME * sway_speed) * strength;
        VERTEX.y += sin(VERTEX.y * sway_phase_len + TIME * sway_speed * 1.12412) * strength;
        VERTEX.z += sin(VERTEX.z * sway_phase_len * 0.9123 + TIME * sway_speed * 1.3123) * strength;
    }

នេះគឺជាកូដសម្រាប់បង្កើតការយោលនៃស្លឹកឈើ។ វាជាកូដមូលដ្ឋាន (គ្រាន់តែប្រើរលក sine គុណនឹងពេលវេលា និងទីតាំងអ័ក្ស ប៉ុន្តែដំណើរការបានល្អ)។ សូមកត់សម្គាល់ថាកម្លាំង (strength) ត្រូវបានគុណនឹងពណ៌។ អ័ក្សនីមួយៗប្រើមេគុណតូចៗផ្សេងគ្នាដែលនៅជិត 1.0 ដើម្បីកុំឱ្យអ័ក្សទាំងអស់យោលព្រមគ្នាពេក។


ជាចុងក្រោយ អ្វីដែលនៅសល់គឺ fragment shader៖

.. code-block:: glsl

    void fragment() {
        vec4 albedo_tex = texture(texture_albedo, UV);
        ALBEDO = albedo_tex.rgb;
        ALPHA = albedo_tex.a;
        METALLIC = 0.0;
        ROUGHNESS = 1.0;
        SSS_TRANSMITTANCE_COLOR = transmission.rgba;
    }

ហើយនេះគឺជាអ្វីៗទាំងអស់។

Shader សម្រាប់ដើមឈើ (trunk) គឺស្រដៀងគ្នា លើកលែងតែវាមិនសរសេរទៅកាន់ឆានែល alpha (ដូច្នេះមិនចាំបាច់មាន alpha prepass ទេ) និងមិនតម្រូវឱ្យមាន transmission ដើម្បីដំណើរការឡើយ។ Shader ទាំងពីរអាចត្រូវបានកែលម្អដោយបន្ថែម normal mapping, AO និង maps ផ្សេងៗទៀត។

ការកែលម្អ shader
----------------

មានធនធានជាច្រើនទៀតអំពីរបៀបធ្វើរឿងនេះដែលអ្នកអាចអានបាន។ ឥឡូវនេះអ្នកបានដឹងពីមូលដ្ឋានគ្រឹះហើយ ឯកសារដែលត្រូវបានណែនាំឱ្យអានគឺជំពូកមួយពី GPU Gems3 អំពីរបៀបដែល Crysis ធ្វើរឿងនេះ (ផ្តោតជាសំខាន់លើកូដ sway ព្រោះបច្ចេកទេសផ្សេងទៀតជាច្រើនដែលបង្ហាញនៅទីនោះហួសសម័យហើយ)៖

https://developer.nvidia.com/gpugems/GPUGems3/gpugems3_ch16.html
