.. _doc_custom_postprocessing:

Post-processing ផ្ទាល់ខ្លួន
===========================

សេចក្តីផ្តើម
------------

Godot ផ្តល់នូវបែបផែន post-processing ជាច្រើនដែលភ្ជាប់មកជាមួយស្រាប់ រួមមាន Bloom, DOF និង SSAO ដែលត្រូវបានពិពណ៌នានៅក្នុង :ref:`doc_environment_and_post_processing`។ ទោះជាយ៉ាងណាក៏ដោយ ករណីប្រើប្រាស់កម្រិតខ្ពស់អាចតម្រូវឱ្យមានបែបផែនផ្ទាល់ខ្លួន។ អត្ថបទនេះពន្យល់ពីរបៀបសរសេរបែបផែនផ្ទាល់ខ្លួនរបស់អ្នក។

វិធីងាយស្រួលបំផុតដើម្បីអនុវត្ត shader post-processing ផ្ទាល់ខ្លួនគឺត្រូវប្រើសមត្ថភាពភ្ជាប់មកជាមួយរបស់ Godot ដើម្បីអានពី screen texture។ ប្រសិនបើអ្នកមិនទាន់ស្គាល់រឿងនេះទេ អ្នកគួរតែអាន :ref:`មេរៀន Screen Reading Shaders <doc_screen-reading_shaders>` ជាមុនសិន។

Post-processing មួយដំណាក់កាល (Single pass)
--------------------------------------------

បែបផែន post-processing គឺជា shaders ដែលត្រូវបានអនុវត្តទៅលើ frame បន្ទាប់ពី Godot បាន render វារួច។ ដើម្បីអនុវត្ត shader ទៅលើ frame សូមបង្កើត :ref:`CanvasLayer <class_CanvasLayer>` មួយ ហើយដាក់ :ref:`ColorRect <class_ColorRect>` មួយនៅក្នុងនោះ។ ផ្តល់ :ref:`ShaderMaterial <class_ShaderMaterial>` ថ្មីមួយទៅឱ្យ ``ColorRect`` ដែលទើបបង្កើត ហើយកំណត់ anchor preset របស់ ``ColorRect`` ទៅជា Full Rect៖

.. figure:: img/custom_postprocessing_anchors_preset_full_rect.webp
   :align: center
   :alt: ការកំណត់ anchor preset ទៅជា Full Rect នៅលើ node ColorRect

   ការកំណត់ anchor preset ទៅជា Full Rect នៅលើ node ColorRect

scene tree របស់អ្នកនឹងមើលទៅដូចនេះ៖

.. image:: img/post_tree1.png

.. note::

   វិធីសាស្ត្រមួយទៀតដែលមានប្រសិទ្ធភាពជាងគឺប្រើ :ref:`BackBufferCopy <class_BackBufferCopy>` ដើម្បីចម្លងតំបន់មួយនៃអេក្រង់ទៅកាន់ buffer ហើយចូលប្រើវានៅក្នុងស្គ្រីប shader តាមរយៈ ``sampler2D`` ដោយប្រើ ``hint_screen_texture``។

.. note::

    គិតត្រឹមពេលសរសេរអត្ថបទនេះ Godot មិនទាន់គាំទ្រការ render ទៅកាន់ buffers ច្រើនក្នុងពេលតែមួយនៅឡើយទេ។ post-processing shader របស់អ្នកនឹងមិនអាចចូលប្រើ render passes និង buffers ផ្សេងទៀតដែលមិនត្រូវបានបង្ហាញដោយ Godot ទេ (ដូចជា depth ឬ normal/roughness)។ អ្នកអាចចូលប្រើបានតែ frame ដែលបាន render និង buffers ដែលបង្ហាញដោយ Godot ជា samplers ប៉ុណ្ណោះ។

សម្រាប់ការបង្ហាញនេះ យើងនឹងប្រើ :ref:`Sprite <class_Sprite2D>` នៃរូបចៀមនេះ។

.. image:: img/post_example1.png

ផ្តល់ :ref:`Shader <class_Shader>` ថ្មីមួយទៅឱ្យ ``ShaderMaterial`` របស់ ``ColorRect``។ អ្នកអាចចូលប្រើ texture និង UV របស់ frame ជាមួយ ``sampler2D`` ដោយប្រើ ``hint_screen_texture`` និង uniforms ``SCREEN_UV`` ដែលភ្ជាប់មកជាមួយ។

ចម្លងកូដខាងក្រោមទៅក្នុង shader របស់អ្នក។ កូដខាងក្រោមគឺជា hex pixelization shader ដោយ `arlez80 <https://bitbucket.org/arlez80/hex-mosaic/src/master/>`_,

.. code-block:: glsl

    shader_type canvas_item;

    uniform vec2 size = vec2(32.0, 28.0);
    // If you intend to read from mipmaps with `textureLod()` LOD values greater than `0.0`,
    // use `filter_nearest_mipmap` instead. This shader doesn't require it.
    uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

    void fragment() {
            vec2 norm_size = size * SCREEN_PIXEL_SIZE;
            bool less_than_half = mod(SCREEN_UV.y / 2.0, norm_size.y) / norm_size.y < 0.5;
            vec2 uv = SCREEN_UV + vec2(norm_size.x * 0.5 * float(less_than_half), 0.0);
            vec2 center_uv = floor(uv / norm_size) * norm_size;
            vec2 norm_uv = mod(uv, norm_size) / norm_size;
            center_uv += mix(vec2(0.0, 0.0),
                             mix(mix(vec2(norm_size.x, -norm_size.y),
                                     vec2(0.0, -norm_size.y),
                                     float(norm_uv.x < 0.5)),
                                 mix(vec2(0.0, -norm_size.y),
                                     vec2(-norm_size.x, -norm_size.y),
                                     float(norm_uv.x < 0.5)),
                                 float(less_than_half)),
                             float(norm_uv.y < 0.3333333) * float(norm_uv.y / 0.3333333 < (abs(norm_uv.x - 0.5) * 2.0)));

            COLOR = textureLod(screen_texture, center_uv, 0.0);
    }

រូបចៀមនឹងមើលទៅដូចនេះ៖

.. image:: img/post_example2.png

Post-processing ច្រើនដំណាក់កាល (Multi-pass)
---------------------------------------------

បែបផែន post-processing មួយចំនួនដូចជា blurs ប្រើប្រាស់ធនធានច្រើន។ អ្នកអាចធ្វើឱ្យពួកវាដំណើរការលឿនជាងមុនច្រើន ប្រសិនបើអ្នកបំបែកពួកវាជាច្រើន passes។ នៅក្នុង multipass material, pass នីមួយៗយកលទ្ធផលពី pass មុនជា input ហើយដំណើរការវា។

ដើម្បីបង្កើត multi-pass post-processing shader អ្នកត្រូវដាក់ ``CanvasLayer`` និង ``ColorRect`` nodes ជាបន្តបន្ទាប់គ្នា។ នៅក្នុងឧទាហរណ៍ខាងលើ អ្នកប្រើវត្ថុ ``CanvasLayer`` មួយដើម្បី render shader ដោយប្រើ frame នៅលើ layer ខាងក្រោម។ ក្រៅពីរចនាសម្ព័ន្ធ node ជំហានផ្សេងទៀតគឺដូចគ្នានឹង single-pass post-processing shader ដែរ។

scene tree របស់អ្នកនឹងមើលទៅដូចនេះ៖

.. image:: img/post_tree2.png

ជាឧទាហរណ៍ អ្នកអាចសរសេរបែបផែន Gaussian blur ពេញអេក្រង់ដោយភ្ជាប់កូដខាងក្រោមទៅនឹង ``ColorRect`` nodes នីមួយៗ។ លំដាប់ដែលអ្នកអនុវត្ត shaders អាស្រ័យលើទីតាំងរបស់ ``CanvasLayer`` នៅក្នុង scene tree ពោលគឺនៅខាងលើមានន័យថាដំណើរការមុន។ សម្រាប់ blur shader នេះ លំដាប់មិនសំខាន់ទេ។

.. code-block:: glsl

    shader_type canvas_item;

    uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

    // Blurs the screen in the X-direction.
    void fragment() {
        vec3 col = texture(screen_texture, SCREEN_UV).xyz * 0.16;
        col += texture(screen_texture, SCREEN_UV + vec2(SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.15;
        col += texture(screen_texture, SCREEN_UV + vec2(-SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.15;
        col += texture(screen_texture, SCREEN_UV + vec2(2.0 * SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.12;
        col += texture(screen_texture, SCREEN_UV + vec2(2.0 * -SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.12;
        col += texture(screen_texture, SCREEN_UV + vec2(3.0 * SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.09;
        col += texture(screen_texture, SCREEN_UV + vec2(3.0 * -SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.09;
        col += texture(screen_texture, SCREEN_UV + vec2(4.0 * SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.05;
        col += texture(screen_texture, SCREEN_UV + vec2(4.0 * -SCREEN_PIXEL_SIZE.x, 0.0)).xyz * 0.05;
        COLOR.xyz = col;
    }

.. code-block:: glsl

    shader_type canvas_item;

    uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

    // Blurs the screen in the Y-direction.
    void fragment() {
        vec3 col = texture(screen_texture, SCREEN_UV).xyz * 0.16;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, SCREEN_PIXEL_SIZE.y)).xyz * 0.15;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, -SCREEN_PIXEL_SIZE.y)).xyz * 0.15;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 2.0 * SCREEN_PIXEL_SIZE.y)).xyz * 0.12;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 2.0 * -SCREEN_PIXEL_SIZE.y)).xyz * 0.12;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 3.0 * SCREEN_PIXEL_SIZE.y)).xyz * 0.09;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 3.0 * -SCREEN_PIXEL_SIZE.y)).xyz * 0.09;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 4.0 * SCREEN_PIXEL_SIZE.y)).xyz * 0.05;
        col += texture(screen_texture, SCREEN_UV + vec2(0.0, 4.0 * -SCREEN_PIXEL_SIZE.y)).xyz * 0.05;
        COLOR.xyz = col;
    }

ដោយប្រើកូដខាងលើ អ្នកគួរតែទទួលបានបែបផែន blur ពេញអេក្រង់ដូចខាងក្រោម។

.. image:: img/post_example3.png
