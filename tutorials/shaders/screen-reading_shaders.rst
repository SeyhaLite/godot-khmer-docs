.. _doc_screen-reading_shaders:

Screen-reading shaders
======================

សេចក្តីផ្តើម
------------

ជារឿយៗគេចង់បង្កើត shader ដែលអានពីអេក្រង់ដូចគ្នាទៅនឹងអេក្រង់ដែលវាកំពុងសរសេរ។ 3D APIs ដូចជា OpenGL ឬ DirectX ធ្វើឱ្យរឿងនេះពិបាកខ្លាំងដោយសារដែនកំណត់ផ្នែក hardware ខាងក្នុង។ GPUs ដំណើរការស្របគ្នាខ្លាំងណាស់ ដូច្នេះការអាន និងការសរសេរក្នុងពេលតែមួយបង្កឱ្យមានបញ្ហា cache និង coherency គ្រប់ប្រភេទ។ ជាលទ្ធផល សូម្បីតែ hardware ទំនើបបំផុតក៏មិនគាំទ្ររឿងនេះបានត្រឹមត្រូវដែរ។

ដំណោះស្រាយគឺត្រូវចម្លងអេក្រង់ ឬផ្នែកមួយនៃអេក្រង់ទៅកាន់ back-buffer ហើយបន្ទាប់មកអានពីវាខណៈពេលកំពុងគូរ។ Godot ផ្តល់នូវឧបករណ៍មួយចំនួនដែលធ្វើឱ្យដំណើរការនេះមានភាពងាយស្រួល។

Screen texture
--------------

:ref:`doc_shading_language` របស់ Godot មាន texture ពិសេសមួយដើម្បីចូលប្រើខ្លឹមសារនៃអេក្រង់ដែលបាន render រួចហើយ។ វាត្រូវបានប្រើដោយបញ្ជាក់ hint នៅពេលប្រកាស ``sampler2D`` uniform៖ ``hint_screen_texture``។ varying ពិសេសដែលភ្ជាប់មកជាមួយ ``SCREEN_UV`` អាចត្រូវបានប្រើដើម្បីទទួលបាន UV ធៀបនឹងអេក្រង់សម្រាប់ fragment បច្ចុប្បន្ន។ ជាលទ្ធផល canvas_item fragment shader នេះបង្កើតបានជាវត្ថុមើលមិនឃើញ (invisible) ព្រោះវាបង្ហាញតែអ្វីដែលនៅពីក្រោយប៉ុណ្ណោះ៖

.. code-block:: glsl

    shader_type canvas_item;

    uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

    void fragment() {
        COLOR = textureLod(screen_texture, SCREEN_UV, 0.0);
    }

``textureLod`` ត្រូវបានប្រើនៅទីនេះ ព្រោះយើងចង់អានតែពី mipmap ខាងក្រោមបំផុតប៉ុណ្ណោះ។ ប្រសិនបើអ្នកចង់អានពីកំណែព្រិល (blurred) នៃ texture ជំនួសវិញ អ្នកអាចបង្កើនអាគុយម៉ង់ទីបីទៅឱ្យ ``textureLod`` ហើយប្តូរ hint ``filter_nearest`` ទៅជា ``filter_nearest_mipmap`` (ឬ filter ផ្សេងទៀតដែលមាន mipmaps បើក)។ ប្រសិនបើប្រើ filter ដែលមាន mipmaps នោះ Godot នឹងគណនា texture ព្រិលសម្រាប់អ្នកដោយស្វ័យប្រវត្តិ។

.. warning::

    ប្រសិនបើ filter mode មិនត្រូវបានប្តូរទៅជា filter mode ដែលមានពាក្យ ``mipmap`` នៅក្នុងឈ្មោះរបស់វាទេ នោះ ``textureLod`` ដែលមានប៉ារ៉ាម៉ែត្រ LOD ធំជាង ``0.0`` នឹងមានរូបរាងដូចគ្នាទៅនឹងប៉ារ៉ាម៉ែត្រ LOD ``0.0`` ដែរ។

ឧទាហរណ៍ Screen texture
-----------------------

screen texture អាចត្រូវបានប្រើសម្រាប់រឿងជាច្រើន។ មានការបង្ហាញពិសេសសម្រាប់ *Screen Space Shaders* ដែលអ្នកអាចទាញយកដើម្បីមើល និងរៀន។ ឧទាហរណ៍មួយគឺជា shader សាមញ្ញដើម្បីកែតម្រូវពន្លឺ (brightness) កម្រិតពណ៌ (contrast) និងភាពឆ្អែតពណ៌ (saturation)៖

.. code-block:: glsl

    shader_type canvas_item;

    uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

    uniform float brightness = 1.0;
    uniform float contrast = 1.0;
    uniform float saturation = 1.0;

    void fragment() {
        vec3 c = textureLod(screen_texture, SCREEN_UV, 0.0).rgb;

        c.rgb = mix(vec3(0.0), c.rgb, brightness);
        c.rgb = mix(vec3(0.5), c.rgb, contrast);
        c.rgb = mix(vec3(dot(vec3(1.0), c.rgb) * 0.33333), c.rgb, saturation);

        COLOR.rgb = c;
    }

អ្វីដែលកើតឡើងនៅពីក្រោយឆាក
---------------------------

ខណៈពេលដែលវាហាក់ដូចជាអស្ចារ្យ ប៉ុន្តែវាមិនមែនជាវេទមន្តទេ។ នៅក្នុង 2D នៅពេល ``hint_screen_texture`` ត្រូវបានរកឃើញជាលើកដំបូងនៅក្នុង node ដែលហៀបនឹងត្រូវបានគូរ Godot ធ្វើការចម្លងពេញអេក្រង់ទៅកាន់ back-buffer។ Nodes បន្តបន្ទាប់ដែលប្រើវានៅក្នុង shaders នឹងមិនមានការចម្លងអេក្រង់សម្រាប់ពួកវាទេ ព្រោះវាធ្វើឱ្យគ្មានប្រសិទ្ធភាព។ នៅក្នុង 3D អេក្រង់ត្រូវបានចម្លងបន្ទាប់ពី opaque geometry pass ប៉ុន្តែមុន transparent geometry pass ដូច្នេះវត្ថុថ្លា (transparent) នឹងមិនត្រូវបានចាប់យកនៅក្នុង screen texture ឡើយ។

ជាលទ្ធផល នៅក្នុង 2D ប្រសិនបើ shaders ដែលប្រើ ``hint_screen_texture`` ត្រួតលើគ្នា shader ទីពីរនឹងមិនប្រើលទ្ធផលនៃ shader ទីមួយទេ ដែលបណ្តាលឱ្យមានរូបភាពមិនរំពឹងទុក៖

.. image:: img/texscreen_demo1.png

នៅក្នុងរូបភាពខាងលើ ស្វ៊ែរទីពីរ (ខាងលើស្តាំ) កំពុងប្រើប្រភពដូចគ្នាសម្រាប់ screen texture ដូចស្វ៊ែរទីមួយនៅខាងក្រោម ដូច្នេះស្វ៊ែរទីមួយ "បាត់" ឬមើលមិនឃើញ។

នៅក្នុង 2D បញ្ហានេះអាចត្រូវបានកែតម្រូវតាមរយៈ node :ref:`BackBufferCopy <class_BackBufferCopy>` ដែលអាចត្រូវបានបង្កើត (instantiated) រវាងស្វ៊ែរទាំងពីរ។ BackBufferCopy អាចដំណើរការដោយបញ្ជាក់តំបន់អេក្រង់ ឬអេក្រង់ទាំងមូល៖

.. image:: img/texscreen_bbc.png

ជាមួយនឹងការចម្លង back-buffer ត្រឹមត្រូវ ស្វ៊ែរទាំងពីរលាយបញ្ចូលគ្នាបានត្រឹមត្រូវ៖

.. image:: img/texscreen_demo2.png

.. warning::

    នៅក្នុង 3D materials ដែលប្រើ ``hint_screen_texture`` ត្រូវបានចាត់ទុកថាថ្លា (transparent) ដោយខ្លួនឯង ហើយនឹងមិនបង្ហាញនៅក្នុង screen texture លទ្ធផលនៃ materials ផ្សេងទៀតឡើយ។ ប្រសិនបើអ្នកមានគម្រោង instantiate ឈុតឆាកដែលប្រើ material ជាមួយ ``hint_screen_texture`` អ្នកនឹងត្រូវប្រើ node BackBufferCopy។

នៅក្នុង 3D មានភាពបត់បែនតិចជាងមុនក្នុងការដោះស្រាយបញ្ហាពិសេសនេះ ពីព្រោះ screen texture ត្រូវបានចាប់យកតែម្តងគត់។ សូមប្រុងប្រយ័ត្ននៅពេលប្រើ screen texture នៅក្នុង 3D ព្រោះវានឹងមិនចាប់យកវត្ថុថ្លាទេ ហើយអាចចាប់យកវត្ថុស្រអាប់ (opaque) មួយចំនួនដែលនៅពីមុខវត្ថុដែលប្រើ screen texture។

អ្នកអាចបង្កើតតក្កវិជ្ជា back-buffer ឡើងវិញនៅក្នុង 3D ដោយបង្កើត :ref:`Viewport <class_Viewport>` ជាមួយកាមេរ៉ានៅទីតាំងដូចគ្នានឹងវត្ថុរបស់អ្នក ហើយបន្ទាប់មកប្រើ texture របស់ :ref:`Viewport <class_Viewport>` ជំនួសឱ្យ screen texture។

តក្កវិជ្ជា Back-buffer
----------------------

ដូច្នេះ ដើម្បីឱ្យកាន់តែច្បាស់ នេះគឺជារបៀបដែលតក្កវិជ្ជាចម្លង backbuffer ដំណើរការនៅក្នុង 2D ក្នុង Godot៖

-  ប្រសិនបើ node មួយប្រើ ``hint_screen_texture`` អេក្រង់ទាំងមូលត្រូវបានចម្លងទៅ back buffer មុនពេលគូរ node នោះ។ វាកើតឡើងតែលើកដំបូងប៉ុណ្ណោះ; nodes បន្តបន្ទាប់មិនបង្កឱ្យមានរឿងនេះទេ។
-  ប្រសិនបើ node BackBufferCopy ត្រូវបានដំណើរការមុនស្ថានភាពនៅក្នុងចំណុចខាងលើ (ទោះបីជា ``hint_screen_texture`` មិនត្រូវបានប្រើក៏ដោយ) ឥរិយាបថដែលបានពិពណ៌នានៅក្នុងចំណុចខាងលើមិនកើតឡើងទេ។ ម្យ៉ាងវិញទៀត ការចម្លងអេក្រង់ទាំងមូលដោយស្វ័យប្រវត្តិកើតឡើងតែនៅពេល ``hint_screen_texture`` ត្រូវបានប្រើនៅក្នុង node ជាលើកដំបូង ហើយគ្មាន node BackBufferCopy (ដែលមិនត្រូវបានបិទ) ត្រូវបានរកឃើញពីមុនតាមលំដាប់ tree-order ឡើយ។
-  BackBufferCopy អាចចម្លងអេក្រង់ទាំងមូល ឬតំបន់មួយ។ ប្រសិនបើកំណត់ឱ្យចម្លងតែតំបន់មួយ (មិនមែនអេក្រង់ទាំងមូល) ហើយ shader របស់អ្នកប្រើ pixels ដែលមិននៅក្នុងតំបន់ដែលបានចម្លង លទ្ធផលនៃការអាននោះគឺមិនត្រូវបានកំណត់ (undefined) ទេ (ទំនងជាទិន្នន័យសំណល់ពី frames មុន)។ ម្យ៉ាងវិញទៀត វាអាចទៅរួចក្នុងការប្រើ BackBufferCopy ដើម្បីចម្លងតំបន់មួយនៃអេក្រង់ ហើយបន្ទាប់មកអាន screen texture ពីតំបន់ផ្សេង។ ចៀសវាងឥរិយាបថនេះ!


Depth texture
-------------

សម្រាប់ 3D shaders វាក៏អាចចូលប្រើ screen depth buffer បានផងដែរ។ សម្រាប់រឿងនេះ hint ``hint_depth_texture`` ត្រូវបានប្រើ។ texture នេះមិនមែនជាលីនេអ៊ែរទេ; វាត្រូវតែបំប្លែងដោយប្រើ inverse projection matrix។

កូដខាងក្រោមទាញយកទីតាំង 3D នៅខាងក្រោម pixel ដែលកំពុងគូរ៖

.. code-block:: glsl

    uniform sampler2D depth_texture : hint_depth_texture, repeat_disable, filter_nearest;

    void fragment() {
        float depth = textureLod(depth_texture, SCREEN_UV, 0.0).r;
        vec4 upos = INV_PROJECTION_MATRIX * vec4(SCREEN_UV * 2.0 - 1.0, depth, 1.0);
        vec3 pixel_position = upos.xyz / upos.w;
    }

Normal-roughness texture
------------------------

.. note::

    Normal-roughness texture ត្រូវបានគាំទ្រតែនៅក្នុងវិធីសាស្ត្រ render Forward+ ប៉ុណ្ណោះ មិនមែន Mobile ឬ Compatibility ទេ។

ស្រដៀងគ្នានេះដែរ normal-roughness texture អាចត្រូវបានប្រើដើម្បីអាន normals និង roughness នៃវត្ថុដែលបាន render នៅក្នុង depth prepass។ normal ត្រូវបានរក្សាទុកនៅក្នុងឆានែល ``.xyz`` (ភ្ជាប់ទៅជួរ 0-1) ខណៈពេលដែល roughness ត្រូវបានរក្សាទុកនៅក្នុងឆានែល ``.w``។

.. code-block:: glsl

    uniform sampler2D normal_roughness_texture : hint_normal_roughness_texture, repeat_disable, filter_nearest;

    void fragment() {
        float screen_roughness = texture(normal_roughness_texture, SCREEN_UV).w;
        vec3 screen_normal = texture(normal_roughness_texture, SCREEN_UV).xyz;
        screen_normal = screen_normal * 2.0 - 1.0;

ការកំណត់ screen textures ឡើងវិញ
----------------------------------

screen texture hints (``hint_screen_texture``, ``hint_depth_texture``, និង ``hint_normal_roughness_texture``) អាចត្រូវបានប្រើជាមួយ uniforms ច្រើន។ ឧទាហរណ៍ អ្នកប្រហែលជាចង់អានពី texture ច្រើនដងជាមួយ repeat flag ឬ filter flag ខុសៗគ្នា។

ឧទាហរណ៍ខាងក្រោមបង្ហាញពី shader ដែលអាន screen space normal ជាមួយ linear filtering ប៉ុន្តែអាន screen space roughness ដោយប្រើ nearest neighbor filtering។

.. code-block:: glsl

    uniform sampler2D normal_roughness_texture : hint_normal_roughness_texture, repeat_disable, filter_nearest;
    uniform sampler2D normal_roughness_texture2 : hint_normal_roughness_texture, repeat_enable, filter_linear;

    void fragment() {
        float screen_roughness = texture(normal_roughness_texture, SCREEN_UV).w;
        vec3 screen_normal = texture(normal_roughness_texture2, SCREEN_UV).xyz;
        screen_normal = screen_normal * 2.0 - 1.0;
