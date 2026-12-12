:allow_comments: False

.. _doc_list_of_features:

បញ្ជីមុខងារ
===========

ទំព័រនេះមានបំណងរាយបញ្ជីមុខងារ **ទាំងអស់** ដែលត្រូវបានគាំទ្រដោយ Godot នាពេលបច្ចុប្បន្ន។

.. note::

    ទំព័រនេះរាយបញ្ជីមុខងារដែលត្រូវបានគាំទ្រដោយកំណែស្ថិរភាពបច្ចុប្បន្នរបស់ Godot ។
    មុខងារមួយចំនួនទាំងនេះមិនមាននៅក្នុង
    `ស៊េរីចេញផ្សាយ 3.x <https://docs.godotengine.org/en/3.6/about/list_of_features.html>`__ ទេ។

វេទិកា
------

.. seealso::

    សូមមើល :ref:`doc_system_requirements` សម្រាប់តម្រូវការផ្នែករឹង និងកំណែកម្មវិធី។

.. note::

    សម្រាប់ព័ត៌មានអំពីការគាំទ្រម៉ាស៊ីនហ្គេម (console) សូមមើល `គេហទំព័រ Godot <https://godotengine.org/consoles/>`_ ។

**អាចដំណើរការទាំងកម្មវិធីកែសម្រួល និងគម្រោងដែលបាននាំចេញ៖**

- Windows (x86 និង ARM, 64-bit និង 32-bit)។
- macOS (x86 និង ARM, 64-bit ប៉ុណ្ណោះ)។
- Linux (x86 និង ARM, 64-bit និង 32-bit)។

   - ឯកសារគោលពីរត្រូវបានភ្ជាប់ជា static (statically linked) ហើយអាចដំណើរការលើការចែកចាយណាមួយ
     ប្រសិនបើត្រូវបានចងក្រងលើការចែកចាយមូលដ្ឋានដែលចាស់គ្រប់គ្រាន់។
   - ឯកសារគោលពីរផ្លូវការត្រូវបានចងក្រងដោយប្រើ
     `Godot Engine buildroot <https://github.com/godotengine/buildroot>`__
     ដែលអនុញ្ញាតឱ្យឯកសារគោលពីរដំណើរការនៅលើការចែកចាយ Linux ទូទៅ។

- Android (ការគាំទ្រកម្មវិធីកែសម្រួលគឺស្ថិតក្នុងដំណាក់កាលសាកល្បង)។
- :ref:`កម្មវិធីរុករកតាមអ៊ីនធឺណិត <doc_using_the_web_editor>` ។ ស្ថិតក្នុងដំណាក់កាលសាកល្បងនៅក្នុង 4.0
  ការប្រើប្រាស់ Godot 3.x ត្រូវបានណែនាំជំនួសវិញនៅពេលកំណត់គោលដៅ HTML5 ។

.. note::

    Linux គាំទ្រ rv64 (RISC-V), ppc64 & ppc32 (PowerPC) និង loongarch64 ។ ទោះជាយ៉ាងណាក៏ដោយ
    អ្នកត្រូវតែចងក្រងកម្មវិធីកែសម្រួលសម្រាប់វេទិកានោះ (ព្រមទាំងគំរូនាំចេញ) ដោយខ្លួនឯង
    ព្រោះបច្ចុប្បន្នមិនមានការទាញយកជាផ្លូវការត្រូវបានផ្តល់ជូនទេ។ សេចក្តីណែនាំអំពីការចងក្រង RISC-V
    អាចរកបាននៅលើទំព័រ :ref:`doc_compiling_for_linuxbsd` ។

**ដំណើរការគម្រោងដែលបាននាំចេញ៖**

- iOS ។

Godot មានគោលដៅឯករាជ្យពីវេទិកាឱ្យបានច្រើនតាមដែលអាចធ្វើទៅបាន ហើយអាចត្រូវបាន
:ref:`បញ្ជូនទៅកាន់វេទិកាថ្មីៗ <doc_custom_platform_ports>` ដោយងាយស្រួល។

.. note::

    គម្រោងដែលសរសេរជា C# ដោយប្រើ Godot 4 បច្ចុប្បន្នមិនអាចនាំចេញទៅកាន់វេទិកាគេហទំព័រ (web) បានទេ។
    ដើម្បីប្រើ C# នៅលើវេទិកានោះ សូមពិចារណាប្រើ Godot 3 ជំនួសវិញ។
    ការគាំទ្រវេទិកា Android និង iOS អាចប្រើបានចាប់ពី Godot 4.2 ប៉ុន្តែស្ថិតក្នុងដំណាក់កាលសាកល្បង
    ហើយ :ref:`មានដែនកំណត់មួយចំនួនត្រូវបានអនុវត្ត <doc_c_sharp_platforms>` ។

កម្មវិធីកែសម្រួល
----------------

**មុខងារ៖**

- កម្មវិធីកែសម្រួល Scene tree ។
- កម្មវិធីកែសម្រួលស្គ្រីបភ្ជាប់មកជាមួយ។ ក៏គាំទ្រការកែសម្រួលឯកសារអត្ថបទ និងការប្រើប្រាស់ syntax highlighters ផ្ទាល់ខ្លួនផងដែរ។
- ការគាំទ្រសម្រាប់ :ref:`កម្មវិធីកែសម្រួលស្គ្រីបខាងក្រៅ <doc_external_editor>` ដូចជា
  Visual Studio Code ឬ Vim ។
- :ref:`កម្មវិធីបំបាត់កំហុស (debugger) <doc_debugger_panel>` GDScript ។

   - គាំទ្រការបំបាត់កំហុសនៅក្នុង threads ។

- ការប្តូរឈ្មោះនិមិត្តសញ្ញា GDScript (refactoring) ។
- កម្មវិធីវិភាគរូបភាព (Visual profiler) ដែលមានការបង្ហាញពេលវេលា CPU និង GPU សម្រាប់ជំហាននីមួយៗនៃ
  បំពង់បង្ហាញរូបភាព (rendering pipeline) ។
- ឧបករណ៍តាមដានដំណើរការ រួមទាំង
  :ref:`កម្មវិធីតាមដានដំណើរការផ្ទាល់ខ្លួន <doc_custom_performance_monitors>` ។
- គាំទ្រ :ref:`tracing profilers <doc_tracing_profilers>` ដូចជា
  :ref:`doc_profiler_tracy` និង :ref:`doc_profiler_perfetto` សម្រាប់កិច្ចការបង្កើនប្រសិទ្ធភាពកាន់តែស៊ីជម្រៅ។
- ស្គ្រីបណាមួយអាចត្រូវបាន :ref:`ដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល <doc_running_code_in_the_editor>`
  និងផ្តល់មុខងារផ្ទាល់ខ្លួនដូចជាប៊ូតុងដែលអាចចុចបាននៅក្នុង inspector
  ដោយមិនចាំបាច់បង្កើតកម្មវិធីជំនួយកម្មវិធីកែសម្រួលឡើយ។
- ការផ្ទុកស្គ្រីបឡើងវិញផ្ទាល់ (Live script reloading) ។
- ការកែសម្រួល Scene ផ្ទាល់ (Live scene editing) ។

   - ការផ្លាស់ប្តូរ *នឹង* ឆ្លុះបញ្ចាំងនៅក្នុងកម្មវិធីកែសម្រួល ហើយ *នឹង* ត្រូវបានរក្សាទុកបន្ទាប់ពីបិទគម្រោងដែលកំពុងដំណើរការ។

- ការចម្លងកាមេរ៉ាផ្ទាល់ (Live camera replication - បិទតាមលំនាំដើម) ។

   - ផ្លាស់ទីកាមេរ៉ាក្នុងកម្មវិធីកែសម្រួល ហើយមើលលទ្ធផលនៅក្នុងគម្រោងដែលកំពុងដំណើរការ។

- Remote inspector ។

   - ការផ្លាស់ប្តូរ *នឹងមិន* ឆ្លុះបញ្ចាំងនៅក្នុងកម្មវិធីកែសម្រួល ហើយ *នឹងមិន* ត្រូវបានរក្សាទុកបន្ទាប់ពីបិទគម្រោងដែលកំពុងដំណើរការឡើយ។

- ដំណើរការគម្រោងច្រើនដងក្នុងពេលតែមួយពីកម្មវិធីកែសម្រួលតែមួយ
  (មានប្រយោជន៍សម្រាប់ការសាកល្បង client/server) ។
- ជម្រើស :ref:`ការបង្កប់ហ្គេម <doc_game_embedding>` ដើម្បីដំណើរការគម្រោងនៅក្នុងបន្ទះមួយក្នុងកម្មវិធីកែសម្រួល។

  - ជ្រើសរើស 2D និង 3D nodes នៅក្នុង viewport របស់គម្រោង ដើម្បីត្រួតពិនិត្យពួកវានៅក្នុងកម្មវិធីកែសម្រួល។
  - ផ្លាស់ទីកាមេរ៉ានៅក្នុងគម្រោងដោយប្រើ 2D និង 3D camera overrides ។
  - គាំទ្រការកែតម្រូវមាត្រដ្ឋានពេលវេលា ការផ្អាក និងការរំកិលតាម frame ។
  - គាំទ្រការបិទសំឡេងគម្រោង។

- ឧបករណ៍បន្ទាត់ដើម្បីវាស់ចម្ងាយក្នុង 2D និង 3D ។
- ការគាំទ្រ Vertex snapping ក្នុង 3D ។
- ការគាំទ្រសម្រាប់ការតាមដានអ្វីដែលបានជ្រើសរើសនៅពេលវាផ្លាស់ទីក្នុង 3D ដោយប្រើ Focus Selection ពីរដង។
- ឯកសារយោង class ក្រៅបណ្តាញភ្ជាប់មកជាមួយ។
- ប្រើប្រាស់កម្មវិធីកែសម្រួលជាភាសារាប់សិបដែលរួមចំណែកដោយសហគមន៍។

**កម្មវិធីជំនួយ (Plugins)៖**

- កម្មវិធីជំនួយកម្មវិធីកែសម្រួលអាចត្រូវបានទាញយកពី
  :ref:`Asset Store <doc_what_is_asset_store>` ដើម្បីពង្រីកមុខងារកម្មវិធីកែសម្រួល។
- :ref:`បង្កើតកម្មវិធីជំនួយផ្ទាល់ខ្លួនរបស់អ្នក <doc_making_plugins>` ដោយប្រើ GDScript ដើម្បីបន្ថែមមុខងារថ្មីៗ
  ឬបង្កើនល្បឿនដំណើរការការងាររបស់អ្នក។
- :ref:`ទាញយកគម្រោងពី Asset Store <doc_using_asset_store_editor>`
  នៅក្នុង Project Manager ហើយនាំចូលពួកវាដោយផ្ទាល់។

ការបង្ហាញរូបភាព (Rendering)
---------------------------

Godot 4 រួមបញ្ចូលកម្មវិធីបង្ហាញរូបភាពចំនួនបី៖

- **Forward+**. កម្មវិធីបង្ហាញរូបភាពទំនើបបំផុត ស័ក្តិសមសម្រាប់តែវេទិកា desktop ប៉ុណ្ណោះ។
  ប្រើជាលំនាំដើមនៅលើវេទិកា desktop ។ កម្មវិធីបង្ហាញរូបភាពនេះប្រើ **Vulkan**, **Direct3D 12**
  ឬ **Metal** ជា rendering driver ហើយប្រើ **RenderingDevice** backend ។
- **Mobile**. មុខងារតិចជាង ប៉ុន្តែបង្ហាញឈុតសាមញ្ញបានលឿនជាង។ ស័ក្តិសមសម្រាប់វេទិកាចល័ត
  និង desktop ។ ប្រើជាលំនាំដើមនៅលើវេទិកាចល័ត។ កម្មវិធីបង្ហាញរូបភាពនេះប្រើ
  **Vulkan**, **Direct3D 12** ឬ **Metal** ជា rendering driver ហើយប្រើ
  **RenderingDevice** backend ។
- **Compatibility**, ជួនកាលហៅថា **GL Compatibility** ។ កម្មវិធីបង្ហាញរូបភាពកម្រិតទាបបំផុត
  ស័ក្តិសមសម្រាប់វេទិកា desktop កម្រិតទាប និងវេទិកាចល័ត។ ប្រើជាលំនាំដើមនៅលើ
  វេទិកាគេហទំព័រ (web) ។ កម្មវិធីបង្ហាញរូបភាពនេះប្រើ **OpenGL** ជា rendering driver ។

.. seealso::

    សូមមើល :ref:`doc_renderers` សម្រាប់ការប្រៀបធៀបលម្អិតនៃវិធីសាស្រ្តបង្ហាញរូបភាព។

ក្រាហ្វិក 2D
------------

- ការបង្ហាញ Sprite, polygon និងបន្ទាត់។

   - ឧបករណ៍កម្រិតខ្ពស់ដើម្បីគូរបន្ទាត់ និង polygons ដូចជា
     :ref:`class_Polygon2D` និង :ref:`class_Line2D` ដោយមានការគាំទ្រសម្រាប់ texturing ។

- :ref:`class_AnimatedSprite2D` ជាឧបករណ៍ជំនួយសម្រាប់បង្កើត animated sprites ។
- ស្រទាប់ Parallax ។

   - ការគាំទ្រ Pseudo-3D រួមទាំងការមើលជាមុននៅក្នុងកម្មវិធីកែសម្រួល។

- :ref:`ពន្លឺ 2D <doc_2d_lights_and_shadows>` ជាមួយ normal maps និង specular maps ។

   - ពន្លឺ 2D ប្រភេទ Point (omni/spot) និង directional ។
   - ស្រមោលរឹង ឬទន់ (អាចកែតម្រូវបានតាមពន្លឺនីមួយៗ)។
   - Custom shaders អាចចូលប្រើតំណាង :abbr:`SDF (Signed Distance Field)` ក្នុងពេលជាក់ស្តែង
     នៃឈុត 2D ដោយផ្អែកលើ :ref:`class_LightOccluder2D` nodes
     ដែលអាចប្រើសម្រាប់បែបផែនពន្លឺ 2D កាន់តែប្រសើរ រួមទាំង 2D global illumination ។

- :ref:`ការបង្ហាញពុម្ពអក្សរ <doc_gui_using_fonts>` ដោយប្រើ bitmaps, rasterization ដោយប្រើ FreeType
  ឬ multi-channel signed distance fields (MSDF) ។

   - ពុម្ពអក្សរ Bitmap អាចត្រូវបាននាំចេញដោយប្រើឧបករណ៍ដូចជា BMFont ឬនាំចូលពីរូបភាព
     (សម្រាប់តែពុម្ពអក្សរទទឹងថេរប៉ុណ្ណោះ)។
   - ពុម្ពអក្សរថាមវន្ត (Dynamic fonts) គាំទ្រពុម្ពអក្សរពណ៌តែមួយ ក៏ដូចជាពុម្ពអក្សរមានពណ៌ (ឧទាហរណ៍ សម្រាប់ emoji) ។
     ទម្រង់ដែលគាំទ្រគឺ TTF, OTF, WOFF1 និង WOFF2 ។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រជម្រើសគ្រោងពុម្ពអក្សរ (font outlines) ដែលអាចកែតម្រូវទទឹង និងពណ៌បាន។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រ variable fonts និងមុខងារ OpenType រួមទាំង ligatures ។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រការក្លែងធ្វើអក្សរដិត និងអក្សរទ្រេត នៅពេលឯកសារពុម្ពអក្សរខ្វះរចនាប័ទ្មទាំងនោះ។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រ oversampling ដើម្បីរក្សាពុម្ពអក្សរឱ្យច្បាស់នៅកម្រិតបង្ហាញខ្ពស់។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រ subpixel positioning ដើម្បីធ្វើឱ្យពុម្ពអក្សរកាន់តែច្បាស់នៅទំហំតូច។
   - ពុម្ពអក្សរថាមវន្តគាំទ្រការបង្កើនប្រសិទ្ធភាព LCD subpixel ដើម្បីធ្វើឱ្យពុម្ពអក្សរកាន់តែច្បាស់នៅទំហំតូច។
   - ពុម្ពអក្សរ Signed distance field អាចត្រូវបានពង្រីកបង្រួមនៅកម្រិតបង្ហាញណាមួយ
     ដោយមិនចាំបាច់ធ្វើ re-rasterization ឡើយ។ ការប្រើប្រាស់ Multi-channel ធ្វើឱ្យពុម្ពអក្សរ SDF បង្រួមទៅទំហំតូចជាងបានប្រសើរជាងពុម្ពអក្សរ SDF ពណ៌តែមួយ។

- :ref:`Oversampling <doc_multiple_resolutions_font_and_image_oversampling>` សម្រាប់រូបភាព SVG
  ដោយប្រើប្រភេទនាំចូល :ref:`class_DPITexture` ។ នេះអនុញ្ញាតឱ្យទទួលបានលទ្ធផលច្បាស់ជាងមុននៅពេលពង្រីក
  texture ដោយធ្វើ re-rasterizing រូបភាពប្រភព SVG ទៅកម្រិតបង្ហាញថ្មីនៅពេលដំណើរការ។

  - Oversampling អាចគិតគូរពីមាត្រដ្ឋាន :ref:`class_CanvasItem` នីមួយៗជាជម្រើស
    សម្រាប់ការបង្ហាញកាន់តែច្បាស់នៅពេលពង្រីកបង្រួម nodes ។

- :ref:`ភាគល្អិត (particles) <doc_particle_systems_2d>` ដែលមានមូលដ្ឋានលើ GPU ជាមួយការគាំទ្រសម្រាប់
  :ref:`custom particle shaders <doc_particle_shader>` ។
- ភាគល្អិតដែលមានមូលដ្ឋានលើ CPU ។
- ជម្រើស :ref:`ការបង្ហាញ 2D HDR <doc_environment_and_post_processing_using_glow_in_2d>`
  សម្រាប់សមត្ថភាព glow កាន់តែប្រសើរ។
- ជម្រើស debanding ដើម្បីកាត់បន្ថយបញ្ហាឆ្នូតៗនៅក្នុង gradients ។
- :ref:`លទ្ធផល HDR <doc_hdr_output>` នៅលើវេទិកា និងកម្មវិធីបង្ហាញរូបភាពដែលគាំទ្រ។

ឧបករណ៍ 2D
---------

- :ref:`TileMaps <doc_using_tilemaps>` សម្រាប់ការរចនាកម្រិតហ្គេម 2D ដែលផ្អែកលើក្រឡា (tile-based) ។
- កាមេរ៉ា 2D ដែលមាន smoothing និង drag margins ភ្ជាប់មកជាមួយ។
- Path2D node ដើម្បីតំណាងឱ្យផ្លូវក្នុងលំហ 2D ។

   - អាចគូរនៅក្នុងកម្មវិធីកែសម្រួល ឬបង្កើតតាមបែប procedural ។
   - PathFollow2D node ដើម្បីធ្វើឱ្យ nodes ដើរតាម Path2D ។

- :ref:`class ជំនួយធរណីមាត្រ 2D <class_Geometry2D>` ។

រូបវិទ្យា 2D
------------

**Physics bodies:**

- Static bodies ។
- Animatable bodies (សម្រាប់វត្ថុដែលផ្លាស់ទីដោយស្គ្រីប ឬចលនាប៉ុណ្ណោះ ដូចជាទ្វារ និងវេទិកា)។
- Rigid bodies ។
- Character bodies ។
- Joints ។
- Areas ដើម្បីចាប់សញ្ញា bodies ដែលចូល ឬចាកចេញពីវា។
- :ref:`Physics interpolation <doc_physics_interpolation>` ។

**ការចាប់សញ្ញាការប៉ះទង្គិច (Collision detection)៖**

- រាងភ្ជាប់មកជាមួយ៖ បន្ទាត់, ប្រអប់, រង្វង់, កន្សោម (capsule), ព្រំដែនពិភពលោក (ប្លង់គ្មានដែនកំណត់)។
- Collision polygons (អាចគូរដោយដៃ ឬបង្កើតពី sprite នៅក្នុងកម្មវិធីកែសម្រួល)។

ក្រាហ្វិក 3D
------------

- ការគណនាពន្លឺខាងក្នុងបែប Linear HDR ។
- ជម្រើស debanding ដើម្បីកាត់បន្ថយបញ្ហាឆ្នូតៗនៅក្នុង gradients ។
- :ref:`លទ្ធផល HDR <doc_hdr_output>` នៅលើវេទិកា និងកម្មវិធីបង្ហាញរូបភាពដែលគាំទ្រ។
- កាមេរ៉ា Perspective, orthographic និង frustum-offset ។
- ការគាំទ្រសាកល្បងសម្រាប់ custom camera projections (រចនាឡើងសម្រាប់ការប្រើប្រាស់ XR) ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Forward+ នោះ depth prepass ត្រូវបានប្រើដើម្បីបង្កើនដំណើរការ
  នៅក្នុងឈុតស្មុគស្មាញដោយកាត់បន្ថយការចំណាយលើ overdraw ។
- :ref:`doc_variable_rate_shading` នៅលើ GPU ដែលគាំទ្រក្នុង Forward+ និង Mobile ។

**Physically-based rendering (មុខងារ material ភ្ជាប់មកជាមួយ)៖**

- អនុវត្តតាមគំរូ Disney PBR ។
- គាំទ្ររបៀប diffuse shading៖ Burley, Lambert, Lambert Wrap (half-Lambert) និង Toon ។
- គាំទ្ររបៀប specular shading៖ Schlick-GGX, Toon និង Disabled ។
- ប្រើប្រាស់លំហូរការងារ roughness-metallic ជាមួយការគាំទ្រសម្រាប់ ORM textures ។
- ប្រើប្រាស់ horizon specular occlusion (គំរូ Filament) ដើម្បីកែលម្អរូបរាង material ។
- Normal mapping ។
- Parallax/relief mapping ជាមួយកម្រិតលម្អិតដោយស្វ័យប្រវត្តិដោយផ្អែកលើចម្ងាយ។
- Detail mapping សម្រាប់ albedo និង normal maps ។
- Subsurface scattering និង transmittance ។
- Screen-space refraction ជាមួយការគាំទ្រសម្រាប់ material roughness (បណ្តាលឱ្យមាន refraction ព្រាលៗ)។
- Proximity fade (soft particles) និង distance fade ។
- Distance fade អាចប្រើ alpha blending ឬ dithering ដើម្បីជៀសវាងការឆ្លងកាត់ transparent pipeline ។
- Dithering អាចត្រូវបានកំណត់តាម per-pixel ឬ per-object ។

**ពន្លឺក្នុងពេលជាក់ស្តែង (Real-time lighting)៖**

- :ref:`Directional lights <doc_lights_and_shadows_directional_light>` (ព្រះអាទិត្យ/ព្រះច័ន្ទ)។
- :ref:`Omnidirectional lights <doc_lights_and_shadows_omni_light>` ។
- :ref:`Spot lights <doc_lights_and_shadows_spot_light>` ដែលអាចកែតម្រូវមុំកោណ និង attenuation បាន។
- :ref:`Rectangular area lights <doc_lights_and_shadows_area_light>` ដែលមានជម្រើស texture
  ដើម្បីកំណត់រាង និងពណ៌។
- ថាមពល Specular, indirect light និង volumetric fog អាចត្រូវបានកែតម្រូវតាមពន្លឺនីមួយៗ។
- អាចកែតម្រូវ "ទំហំ" ពន្លឺសម្រាប់ spherical omni និង disc spot lights (ក៏នឹងធ្វើឱ្យស្រមោលព្រាលជាងមុន
  ជាមួយ variable penumbra ផងដែរ)។
- ជម្រើសប្រព័ន្ធ distance fade ដើម្បីបន្ថយពន្លឺនៅឆ្ងាយ និងស្រមោលរបស់វា ដែលជួយបង្កើនដំណើរការ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Forward+ (លំនាំដើមនៅលើ desktop) ពន្លឺត្រូវបានបង្ហាញ
  ជាមួយនឹងការបង្កើនប្រសិទ្ធភាព clustered forward ដើម្បីកាត់បន្ថយការចំណាយនីមួយៗរបស់ពួកវា។
  Clustered rendering ក៏ដកចេញនូវដែនកំណត់លើចំនួនពន្លឺដែលអាចប្រើលើ mesh ផងដែរ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Mobile ពន្លឺ omni រហូតដល់ 8, spot lights 8 និង area lights 8
  អាចត្រូវបានបង្ហាញក្នុងមួយ mesh resource ។ Baked lighting អាចត្រូវបានប្រើដើម្បីជម្នះដែនកំណត់នេះ
  ប្រសិនបើចាំបាច់។

**Shadow mapping៖**

- *DirectionalLight3D:* Orthogonal (លឿនបំផុត), PSSM 2-split និង 4-split ។
  គាំទ្រការលាយបញ្ចូលគ្នារវាង splits ។
- *OmniLight3D:* Dual paraboloid (លឿន) ឬ cubemap (យឺតជាងប៉ុន្តែត្រឹមត្រូវជាង)។
  គាំទ្រ colored projector textures ក្នុងទម្រង់ជា panoramas ។
- *SpotLight3D:* Single texture ។ គាំទ្រ colored projector textures ។
- *AreaLight3D:* Single texture ជាមួយ dual paraboloid distortion ដើម្បីប៉ាន់ស្មានរាងរបស់ពន្លឺ។
- Shadow normal offset bias និង shadow pancaking ដើម្បីកាត់បន្ថយបរិមាណ shadow acne និង peter-panning ដែលមើលឃើញ។
- ភាពព្រាលស្រមោលស្រដៀងនឹង :abbr:`PCSS (Percentage Closer Soft Shadows)` ដោយផ្អែកលើ
  ទំហំពន្លឺ និងចម្ងាយពីផ្ទៃដែលស្រមោលធ្លាក់លើ។ គាំទ្រសម្រាប់គ្រប់ប្រភេទពន្លឺទាំងអស់។
- អាចកែតម្រូវភាពព្រាលស្រមោលតាមពន្លឺនីមួយៗ។
- ជម្រើស screen-space contact shadows សម្រាប់ព័ត៌មានលម្អិតស្រមោលបន្ថែម (សម្រាប់តែ directional lights ប៉ុណ្ណោះ)។

**Global illumination ជាមួយ indirect lighting៖**

- :ref:`Baked lightmaps <doc_using_lightmap_gi>` (លឿន ប៉ុន្តែមិនអាចធ្វើបច្ចុប្បន្នភាពនៅពេលដំណើរការបានទេ)។

   - គាំទ្រការ bake តែ indirect light ឬ bake ទាំង direct និង indirect lighting ។
     របៀប bake អាចត្រូវបានកែតម្រូវតាមពន្លឺនីមួយៗ ដើម្បីអនុញ្ញាតឱ្យមានការរៀបចំ hybrid light baking ។
   - គាំទ្រការបំភ្លឺវត្ថុថាមវន្តដោយប្រើ probes ដែលដាក់ដោយស្វ័យប្រវត្តិ និងដោយដៃ។
   - ជាជម្រើស គាំទ្រ directional lighting ដោយផ្អែកលើ spherical harmonics
     ក៏ដូចជាការប៉ាន់ស្មាន specular light ដោយផ្អែកលើ directional lighting ។
   - ជាជម្រើស គាំទ្រការ bake shadowmask សម្រាប់ស្រមោល static directional នៅឆ្ងាយ។
   - ជម្រើស supersampling នៅពេល bake ដើម្បីកែលម្អគុណភាព និងកាត់បន្ថយការលេចធ្លាយពន្លឺ
     ប៉ុន្តែត្រូវចំណាយពេល bake និងការប្រើប្រាស់អង្គចងចាំកើនឡើងក្នុងអំឡុងពេល bake ។
   - Lightmaps ត្រូវបាន bake នៅលើ GPU ដោយប្រើ compute shaders (លឿនជាង CPU lightmapping ឆ្ងាយណាស់)។
     ការ bake អាចធ្វើបានតែពីកម្មវិធីកែសម្រួលប៉ុណ្ណោះ មិនមែននៅក្នុងគម្រោងដែលបាននាំចេញទេ។
   - គាំទ្រ :ref:`ការលុបសំឡេងរំខាន (denoising) <doc_using_lightmap_gi_denoising>` ដែលមានមូលដ្ឋានលើ GPU
     ជាមួយ JNLM ស្រាប់ ឬការលុបសំឡេងរំខានលើ CPU/GPU គុណភាពខ្ពស់ជាងជាមួយ OIDN (តម្រូវឱ្យទាញយក OIDN ដោយឡែកពីគ្នា)។
   - Lightmaps ត្រូវបានបង្ហាញជាមួយ bicubic filtering ដើម្បីកាត់បន្ថយបញ្ហាក្នុងការពង្រីកបង្រួម។

- :ref:`Voxel-based GI probes <doc_using_voxel_gi>` ។ គាំទ្រ
  dynamic lights *និង* dynamic occluders ខណៈពេលដែលគាំទ្រការឆ្លុះបញ្ចាំង (reflections) ផងដែរ។
  តម្រូវឱ្យមានជំហាន bake រហ័សដែលអាចអនុវត្តនៅក្នុងកម្មវិធីកែសម្រួល ឬនៅពេលដំណើរការ (រួមទាំងពីគម្រោងដែលបាននាំចេញ)។
- :ref:`Signed-distance field GI <doc_using_sdfgi>` រចនាឡើងសម្រាប់ពិភពបើកចំហធំៗ។
  គាំទ្រ dynamic lights ប៉ុន្តែមិនគាំទ្រ dynamic occluders ទេ។ គាំទ្រការឆ្លុះបញ្ចាំង។
  មិនតម្រូវឱ្យមានការ bake ឡើយ។
- :ref:`Screen-space indirect lighting (SSIL) <doc_environment_and_post_processing_ssil>`
  នៅកម្រិតបង្ហាញពាក់កណ្តាល ឬពេញ។ ក្នុងពេលជាក់ស្តែងពេញលេញ និងគាំទ្រប្រភពពន្លឺបញ្ចេញពន្លឺគ្រប់ប្រភេទ (រួមទាំង decals)។
- VoxelGI និង SDFGI ប្រើប្រាស់ deferred pass ដើម្បីអនុញ្ញាតឱ្យបង្ហាញ GI នៅកម្រិតបង្ហាញពាក់កណ្តាល
  ដើម្បីបង្កើនដំណើរការ (ខណៈពេលដែលនៅតែមានការគាំទ្រ MSAA ដែលដំណើរការបាន)។

**ការឆ្លុះបញ្ចាំង (Reflections)៖**

- ការឆ្លុះបញ្ចាំងផ្អែកលើ Voxel (នៅពេលប្រើ GI probes) និងការឆ្លុះបញ្ចាំងផ្អែកលើ SDF
  (នៅពេលប្រើ signed distance field GI) ។ ការឆ្លុះបញ្ចាំងផ្អែកលើ Voxel អាចមើលឃើញនៅលើផ្ទៃថ្លា
  ខណៈពេលដែលការឆ្លុះបញ្ចាំងផ្អែកលើ SDF គ្រើមអាចមើលឃើញនៅលើផ្ទៃថ្លា។
- ការឆ្លុះបញ្ចាំង baked រហ័ស ឬការឆ្លុះបញ្ចាំងក្នុងពេលជាក់ស្តែងយឺតដោយប្រើ ReflectionProbe ។
  Parallax box correction អាចត្រូវបានបើកជាជម្រើស។
- Screen-space reflections ជាមួយការគាំទ្រសម្រាប់ material roughness ។
- បច្ចេកទេសឆ្លុះបញ្ចាំងអាចត្រូវបានលាយបញ្ចូលគ្នាដើម្បីភាពត្រឹមត្រូវ ឬភាពបត់បែនកាន់តែប្រសើរ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Forward+ (លំនាំដើមនៅលើ desktop) reflection probes ត្រូវបានបង្ហាញ
  ជាមួយនឹងការបង្កើនប្រសិទ្ធភាព clustered forward ដើម្បីកាត់បន្ថយការចំណាយនីមួយៗរបស់ពួកវា។
  Clustered rendering ក៏ដកចេញនូវដែនកំណត់លើចំនួន reflection probes ដែលអាចប្រើលើ mesh ផងដែរ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Mobile អាចបង្ហាញ reflection probes រហូតដល់ 8 ក្នុងមួយ mesh resource ។
  នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Compatibility អាចបង្ហាញ reflection probes រហូតដល់ 2 ក្នុងមួយ mesh resource ។

**Decals៖**

- :ref:`គាំទ្រ albedo <doc_using_decals>`, emissive, :abbr:`ORM (Occlusion Roughness Metallic)`
  និង normal mapping ។
- Texture channels ត្រូវបានដាក់ត្រួតលើគ្នាយ៉ាងរលូននៅលើ material ខាងក្រោម
  ដោយមានការគាំទ្រសម្រាប់ normal/ORM-only decals ។
- ការគាំទ្រសម្រាប់ normal fade ដើម្បីបន្ថយ decal អាស្រ័យលើមុំប៉ះរបស់វា។
- មិនពឹងផ្អែកលើការបង្កើត mesh នៅពេលដំណើរការទេ។ នេះមានន័យថា decals អាចត្រូវបានប្រើនៅលើ
  skinned meshes ស្មុគស្មាញដោយមិនបាត់បង់ដំណើរការ ទោះបីជា decal ផ្លាស់ទីរៀងរាល់ frame ក៏ដោយ។
- ការគាំទ្រសម្រាប់ nearest, bilinear, trilinear ឬ anisotropic texture filtering (កំណត់រចនាសម្ព័ន្ធជាសកល)។
- ជម្រើសប្រព័ន្ធ distance fade ដើម្បីបន្ថយ decals នៅឆ្ងាយ ដែលជួយបង្កើនដំណើរការ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Forward+ (លំនាំដើមនៅលើ desktop) decals ត្រូវបានបង្ហាញ
  ជាមួយនឹងការបង្កើនប្រសិទ្ធភាព clustered forward ដើម្បីកាត់បន្ថយការចំណាយនីមួយៗរបស់ពួកវា។
  Clustered rendering ក៏ដកចេញនូវដែនកំណត់លើចំនួន decals ដែលអាចប្រើលើ mesh ផងដែរ។
- នៅពេលប្រើកម្មវិធីបង្ហាញរូបភាព Mobile និង Compatibility អាចបង្ហាញ decals រហូតដល់ 8 ក្នុងមួយ mesh resource ។

**មេឃ (Sky)៖**

- Panorama sky (ដោយប្រើ HDRI) ។
- Procedural sky និង Physically-based sky ដែលឆ្លើយតបទៅនឹង DirectionalLights នៅក្នុងឈុត។
- ការគាំទ្រសម្រាប់ :ref:`custom sky shaders <doc_sky_shader>` ដែលអាចធ្វើចលនាបាន។
- Radiance map ដែលប្រើសម្រាប់ ambient និង specular light អាចត្រូវបានធ្វើបច្ចុប្បន្នភាពនៅក្នុង
  ពេលជាក់ស្តែង អាស្រ័យលើការកំណត់គុណភាពដែលបានជ្រើសរើស។

**អ័ព្ទ (Fog)៖**

- Exponential depth fog ។
- Exponential height fog ។
- ការគាំទ្រសម្រាប់ពណ៌អ័ព្ទដោយស្វ័យប្រវត្តិអាស្រ័យលើពណ៌មេឃ (aerial perspective) ។
- ការគាំទ្រសម្រាប់ការបំបែកពន្លឺព្រះអាទិត្យនៅក្នុងអ័ព្ទ (sun scattering) ។
- ការគាំទ្រសម្រាប់ការគ្រប់គ្រងថាតើការបង្ហាញអ័ព្ទគួរតែប៉ះពាល់ដល់មេឃប៉ុណ្ណា
  ដោយមានការគ្រប់គ្រងដាច់ដោយឡែកសម្រាប់អ័ព្ទប្រពៃណី និង volumetric fog ។
- ការគាំទ្រសម្រាប់ការធ្វើឱ្យ materials ជាក់លាក់មិនអើពើនឹងអ័ព្ទ។

**Volumetric fog៖**

- :ref:`Volumetric fog <doc_volumetric_fog>` សកលដែលមានប្រតិកម្មទៅនឹងពន្លឺ និងស្រមោល។
- Volumetric fog អាចគិតគូរពី indirect light នៅពេលប្រើ VoxelGI ឬ SDFGI ។
- Fog volume nodes ដែលអាចដាក់ដើម្បីបន្ថែមអ័ព្ទទៅតំបន់ជាក់លាក់ (ឬដកអ័ព្ទចេញពីតំបន់ជាក់លាក់)។
  រាងដែលគាំទ្ររួមមាន box, ellipse, cone, cylinder និង 3D texture-based density maps ។
- Fog volume នីមួយៗអាចមាន custom shader ផ្ទាល់ខ្លួនរបស់វា។
- អាចប្រើរួមគ្នាជាមួយអ័ព្ទប្រពៃណីបាន។

**ភាគល្អិត (Particles)៖**

- ភាគល្អិតដែលមានមូលដ្ឋានលើ GPU ជាមួយការគាំទ្រសម្រាប់ subemitters (2D + 3D), trails (2D + 3D),
  attractors (សម្រាប់តែ 3D) និង collision (2D + 3D) ។

  - រាង 3D particle attractor ដែលគាំទ្រ៖ box, sphere និង 3D vector fields ។
  - រាង 3D particle collision ដែលគាំទ្រ៖ box, sphere, baked signed distance field
    និង real-time heightmap (ស័ក្តិសមសម្រាប់បែបផែនអាកាសធាតុពិភពបើកចំហ)។
  - ការប៉ះទង្គិចភាគល្អិត 2D ត្រូវបានគ្រប់គ្រងដោយប្រើ signed distance field ដែលបង្កើតក្នុងពេលជាក់ស្តែង
    ដោយផ្អែកលើ :ref:`class_LightOccluder2D` nodes នៅក្នុងឈុត។
  - Trails អាចប្រើ ribbon trail និង tube trail meshes ភ្ជាប់មកជាមួយ ឬ custom meshes ជាមួយ skeletons ។
  - ការគាំទ្រសម្រាប់ custom particle shaders ជាមួយការបញ្ចេញដោយដៃ (manual emission) ។

- ភាគល្អិតដែលមានមូលដ្ឋានលើ CPU ។
- :ref:`Trails <doc_using_trail_3d>` សម្រាប់ VFX ។

**Post-processing៖**

- Tonemapping (Linear, Reinhard, Filmic, ACES, AgX) ។
- ការកែតម្រូវ exposure ដោយស្វ័យប្រវត្តិដោយផ្អែកលើពន្លឺ viewport (និង manual exposure override) ។
- Near និង far depth of field ជាមួយការក្លែងធ្វើ bokeh ដែលអាចកែតម្រូវបាន (box, hexagon, circle) ។
- Screen-space ambient occlusion (SSAO) នៅកម្រិតបង្ហាញពាក់កណ្តាល ឬពេញ
  ជាមួយការគាំទ្រសម្រាប់ការប៉ាន់ស្មាន multi-bounce ambient occlusion ។
- Glow/bloom ជាមួយជម្រើស bicubic upscaling និងរបៀបលាយពណ៌ (blend modes) ជាច្រើន៖
  Screen, Soft Light, Add, Replace, Mix ។
- Glow អាចមាន colored dirt map texture ដែលដើរតួជាបែបផែនធូលីលើកែវ (lens dirt) ។
- Glow អាចត្រូវបាន :ref:`ប្រើជាបែបផែនព្រាល screen-space <doc_environment_and_post_processing_using_glow_to_blur_the_screen>` ។
- ការកែតម្រូវពណ៌ដោយប្រើ one-dimensional ramp ឬ 3D LUT texture ។
- Roughness limiter ដើម្បីកាត់បន្ថយផលប៉ះពាល់នៃ specular aliasing ។
- ការកែតម្រូវ Brightness, contrast និង saturation ។

**Texture filtering៖**

- Nearest, bilinear, trilinear ឬ anisotropic filtering ។
- ជម្រើស Filtering ត្រូវបានកំណត់តាមការប្រើប្រាស់នីមួយៗ មិនមែនតាម texture នីមួយៗទេ។
- Transparent texture mipmaps អាច
  :ref:`រក្សា alpha test coverage នៅពេលនាំចូល <doc_importing_images_mipmaps_preserve_alpha_test_coverage>` ជាជម្រើស
  ដែលការពារវត្ថុពីការក្លាយជាថ្លាជាងការគ្រោងទុកនៅចម្ងាយឆ្ងាយ។

**ការបង្ហាប់ Texture VRAM៖**

- BPTC (សម្រាប់ការបង្ហាប់គុណភាពខ្ពស់ដែលកំណត់គោលដៅវេទិកា desktop) ។
- ASTC (សម្រាប់ការបង្ហាប់គុណភាពខ្ពស់ដែលកំណត់គោលដៅវេទិកាចល័ត) ។
- ETC2 (សម្រាប់ការបង្ហាប់រហ័សដែលកំណត់គោលដៅវេទិកាចល័ត) ។
- S3TC (សម្រាប់ការបង្ហាប់រហ័សដែលកំណត់គោលដៅវេទិកា desktop) ។
- Basis Universal (យឺត ប៉ុន្តែត្រូវការការអ៊ិនកូដតែមួយគត់សម្រាប់គ្រប់វេទិកាទាំងអស់) ។
- ការគាំទ្រសម្រាប់ :ref:`texture streaming <doc_texture_streaming>` ។

**Antialiasing៖**

- Temporal :ref:`antialiasing <doc_3d_antialiasing>` (TAA) ។
- AMD FidelityFX Super Resolution 2.2 :ref:`antialiasing <doc_3d_antialiasing>` (FSR2)
  ដែលអាចប្រើនៅកម្រិតបង្ហាញដើមជាទម្រង់នៃ temporal antialiasing គុណភាពខ្ពស់។
- Multi-sample antialiasing (MSAA) សម្រាប់ទាំង :ref:`doc_2d_antialiasing` និង :ref:`doc_3d_antialiasing` ។
- Fast approximate antialiasing (FXAA) ។
- Super-sample antialiasing (SSAA) ដោយប្រើ bilinear 3D scaling និងមាត្រដ្ឋានបង្ហាញ 3D លើសពី 1.0 ។
- Alpha antialiasing, MSAA alpha to coverage និង alpha hashing តាម material នីមួយៗ។

**Resolution scaling៖**

- ការគាំទ្រសម្រាប់ :ref:`ការបង្ហាញ 3D នៅកម្រិតបង្ហាញទាបជាង <doc_resolution_scaling>`
  ខណៈពេលរក្សាការបង្ហាញ 2D នៅមាត្រដ្ឋានដើម។ នេះអាចត្រូវបានប្រើដើម្បីបង្កើនដំណើរការ
  នៅលើប្រព័ន្ធកម្រិតទាប ឬកែលម្អរូបភាពនៅលើប្រព័ន្ធកម្រិតខ្ពស់។
- Resolution scaling ប្រើប្រាស់ nearest-neighbor filtering, bilinear filtering,
  AMD FidelityFX Super Resolution 1.0 (FSR1) ឬ AMD FidelityFX Super Resolution 2.2.1 (FSR2) ។
- Texture mipmap LOD bias ត្រូវបានកែតម្រូវដោយស្វ័យប្រវត្តិដើម្បីកែលម្អគុណភាពនៅមាត្រដ្ឋានបង្ហាញទាបជាង។
  វាក៏អាចត្រូវបានកែប្រែជាមួយនឹង manual offset ផងដែរ។

បែបផែនភាគច្រើនដែលបានរាយខាងលើអាចត្រូវបានកែតម្រូវសម្រាប់ដំណើរការកាន់តែប្រសើរ ឬដើម្បីកែលម្អគុណភាពបន្ថែមទៀត។
នេះអាចមានប្រយោជន៍នៅពេល
:ref:`ប្រើប្រាស់ Godot សម្រាប់ការបង្ហាញរូបភាពក្រៅបណ្តាញ (offline rendering) <doc_creating_movies>` ។

ឧបករណ៍ 3D
---------

- Meshes ភ្ជាប់មកជាមួយ៖ cube, cylinder/cone, (hemi)sphere, prism, plane, quad, torus, ribbon, tube ។
- :ref:`GridMaps <doc_using_gridmaps>` សម្រាប់ការរចនាកម្រិតហ្គេម 3D ដែលផ្អែកលើក្រឡា (tile-based) ។
- :ref:`Constructive solid geometry <doc_csg_tools>` (បម្រុងទុកសម្រាប់ការបង្កើតគំរូដើម)។
- ឧបករណ៍សម្រាប់ :ref:`ការបង្កើតធរណីមាត្របែប procedural <doc_procedural_geometry>` ។
- Path3D node ដើម្បីតំណាងឱ្យផ្លូវក្នុងលំហ 3D ។

   - អាចគូរនៅក្នុងកម្មវិធីកែសម្រួល ឬបង្កើតតាមបែប procedural ។
   - PathFollow3D node ដើម្បីធ្វើឱ្យ nodes ដើរតាម Path3D ។

- :ref:`class ជំនួយធរណីមាត្រ 3D <class_Geometry3D>` ។
- ការគាំទ្រសម្រាប់ការនាំចេញឈុតបច្ចុប្បន្នជាឯកសារ glTF 2.0 ទាំងពីកម្មវិធីកែសម្រួល
  និងនៅពេលដំណើរការពីគម្រោងដែលបាននាំចេញ។

រូបវិទ្យា 3D
------------

**Physics bodies:**

- Static bodies ។
- Animatable bodies (សម្រាប់វត្ថុដែលផ្លាស់ទីដោយស្គ្រីប ឬចលនាប៉ុណ្ណោះ ដូចជាទ្វារ និងវេទិកា)។
- Rigid bodies ។
- Character bodies ។
- Vehicle bodies (បម្រុងទុកសម្រាប់ arcade physics មិនមែនការក្លែងធ្វើពិតប្រាកដទេ)។
- Joints ។
- :ref:`Soft bodies <doc_soft_body>` ។
- :ref:`Ragdolls <doc_ragdoll_system>` ។
- Areas ដើម្បីចាប់សញ្ញា bodies ដែលចូល ឬចាកចេញពីវា។
- :ref:`Physics interpolation <doc_physics_interpolation>` ។

**ការចាប់សញ្ញាការប៉ះទង្គិច (Collision detection)៖**

- រាងភ្ជាប់មកជាមួយ៖ cuboid, sphere, capsule, cylinder, world boundary (ប្លង់គ្មានដែនកំណត់)។
- បង្កើត triangle collision shapes សម្រាប់ mesh ណាមួយពីកម្មវិធីកែសម្រួល។
- បង្កើត convex collision shapes មួយ ឬច្រើនសម្រាប់ mesh ណាមួយពីកម្មវិធីកែសម្រួល។

Shaders
-------

- *2D:* Custom vertex, fragment និង light shaders ។
- *3D:* Custom vertex, fragment, light, sky និង fog shaders ។
- Custom shaders អាចបង្កើត និងកែប្រែ textures តាមបែប procedural ក្នុងពេលជាក់ស្តែងដោយប្រើ
  :ref:`class_DrawableTexture2D` ។
- Text-based shaders ដោយប្រើ :ref:`ភាសា shader ដែលបំផុសគំនិតដោយ GLSL <doc_shading_language>` ។
- Syntax highlighting ត្រូវបានផ្តល់ជូននៅលើ GitHub ដោយប្រើ ``gdshader``
  ជាឈ្មោះភាសានៅក្នុងប្លុកកូដ Markdown ។
- កម្មវិធីកែសម្រួល Visual shader ។

   - ការគាំទ្រសម្រាប់ :ref:`កម្មវិធីជំនួយ visual shader <doc_visual_shader_plugins>` ។
   - Visual shaders អាចប្រើប្រាស់ node groups (ត្រូវបានគេស្គាល់ផងដែរថាជា subgraphs ឬ functions)
     ដើម្បីរៀបចំ និងប្រើប្រាស់ឡើងវិញនូវផ្នែកខ្លះនៃ shader ។

ការសរសេរស្គ្រីប
---------------

**ទូទៅ៖**

- លំនាំរចនា Object-oriented ជាមួយស្គ្រីបដែលពង្រីក nodes ។
- Signals និង groups សម្រាប់ការទំនាក់ទំនងរវាងស្គ្រីប។
- ការគាំទ្រសម្រាប់ :ref:`ការសរសេរស្គ្រីបឆ្លងភាសា <doc_cross_language_scripting>` ។
- ប្រភេទទិន្នន័យពិជគណិតលីនេអ៊ែរ 2D, 3D និង 4D ជាច្រើនដូចជា vectors និង transforms ។
- :ref:`ភាសា Expression <doc_evaluating_expressions>` ដើម្បីវាយតម្លៃកន្សោមសាមញ្ញៗ
  នៅក្នុងម៉ាស៊ីនហ្គេម ដោយឯករាជ្យពីភាសាស្គ្រីបណាមួយ។
- Regular expressions ជាមួយ :ref:`class_RegEx` ។
- Fuzzy search ជាមួយ :ref:`class_FuzzySearch` ។
- វិធីសាស្ត្រជំនួយគណិតវិទ្យាទូទៅជាង 100 នៅក្នុង :ref:`class_@GlobalScope` ដែលរចនាឡើងសម្រាប់ការអភិវឌ្ឍហ្គេម។
- :ref:`ការបង្កើតលេខចៃដន្យ <doc_random_number_generation>` ។

:ref:`GDScript: <doc_gdscript>`

- :ref:`ភាសាបកប្រែកម្រិតខ្ពស់ (High-level interpreted language) <doc_gdscript_reference>` ជាមួយ
  :ref:`ជម្រើស static typing <doc_gdscript_static_typing>` ។
- វាក្យសម្ព័ន្ធបំផុសគំនិតដោយ Python ។ ទោះជាយ៉ាងណាក៏ដោយ GDScript **មិន** ផ្អែកលើ Python ទេ។
- Syntax highlighting ត្រូវបានផ្តល់ជូននៅលើ GitHub ដោយប្រើ ``gdscript``
  ជាឈ្មោះភាសានៅក្នុងប្លុកកូដ Markdown ។
- :ref:`ប្រើប្រាស់ threads <doc_using_multiple_threads>` ដើម្បីអនុវត្តសកម្មភាព asynchronous
  ឬប្រើប្រាស់ processor cores ច្រើន។

:ref:`C#: <doc_c_sharp>`

- ខ្ចប់ក្នុងឯកសារគោលពីរដាច់ដោយឡែកដើម្បីរក្សាទំហំឯកសារ និង dependencies ឱ្យទាប។
- គាំទ្រ .NET 10 និងខ្ពស់ជាងនេះ។

   - ការគាំទ្រពេញលេញសម្រាប់វាក្យសម្ព័ន្ធ និងមុខងារ C# 14.0 ។

- គាំទ្រ Windows, Linux និង macOS ។ ចាប់តាំងពី Godot 4.2 មក ការគាំទ្រសាកល្បងសម្រាប់
  Android និង iOS ក៏អាចប្រើបានផងដែរ។

   - នៅលើវេទិកា iOS មានតែស្ថាបត្យកម្មមួយចំនួនប៉ុណ្ណោះដែលត្រូវបានគាំទ្រ៖ ``arm64`` ។
   - វេទិកាគេហទំព័រ (web) បច្ចុប្បន្នមិនត្រូវបានគាំទ្រទេ។ ដើម្បីប្រើ C# នៅលើវេទិកានោះ
     សូមពិចារណាប្រើ Godot 3 ជំនួសវិញ។

- ការប្រើប្រាស់កម្មវិធីកែសម្រួលខាងក្រៅត្រូវបានណែនាំដើម្បីទទួលបានអត្ថប្រយោជន៍ពីមុខងារ IDE ។

**GDExtension (C, C++, Rust, D, ...):**

- នៅពេលអ្នកត្រូវការ ភ្ជាប់ទៅ native libraries សម្រាប់ដំណើរការខ្ពស់ជាង និងការរួមបញ្ចូលភាគីទីបី។

   - សម្រាប់ការសរសេរស្គ្រីបតក្កវិជ្ជាហ្គេម GDScript ឬ C# ត្រូវបានណែនាំ ប្រសិនបើដំណើរការរបស់ពួកវាសមស្រប។

- ការភ្ជាប់ GDExtension ផ្លូវការសម្រាប់ `C++ <https://github.com/godotengine/godot-cpp>`__ ។

   - ការភ្ជាប់ផ្លូវការគាំទ្រ SCons និង CMake ជាប្រព័ន្ធបង្កើត។

- ការភ្ជាប់ GDExtension ដែលកំពុងអភិវឌ្ឍយ៉ាងសកម្មសម្រាប់ `D <https://github.com/godot-dlang/godot-dlang>`__,
  `Swift <https://github.com/migueldeicaza/SwiftGodot>`__ និង `Rust <https://github.com/godot-rust/gdextension>`__
  ដែលផ្តល់ដោយសហគមន៍។ (ការភ្ជាប់មួយចំនួនទាំងនេះអាចស្ថិតក្នុងដំណាក់កាលសាកល្បង និងមិនទាន់រួចរាល់សម្រាប់ផលិតកម្ម)។

សំឡេង (Audio)
-------------

**មុខងារ៖**

- លទ្ធផល Mono, stereo, 5.1 និង 7.1 ។
- ការចាក់សំឡេង Non-positional និង positional ក្នុង 2D និង 3D ។

   - ជម្រើស Doppler effect ក្នុង 2D និង 3D ។

- ការគាំទ្រសម្រាប់ :ref:`audio buses <doc_audio_buses>` ដែលអាចបញ្ជូនបន្តបាន និងបែបផែន
  ជាមួយនឹងបែបផែនរាប់សិបដែលបានបញ្ចូលស្រាប់។
- ការគាំទ្រសម្រាប់ polyphony (ការចាក់សំឡេងជាច្រើនពី :ref:`class_AudioStreamPlayer` node តែមួយ)។
- ការគាំទ្រសម្រាប់កម្រិតសំឡេង និងកម្រិតសំឡេងខ្ពស់ទាប (pitch) ចៃដន្យ។
- ការគាំទ្រសម្រាប់ការកែតម្រូវ pitch ក្នុងពេលជាក់ស្តែង។
- ការគាំទ្រសម្រាប់ការជ្រើសរើសសំឡេងគំរូតាមលំដាប់/ចៃដន្យជាមួយ
  :ref:`class_AudioStreamRandomizer` រួមទាំងការការពារការចាក់ឡើងវិញនៅពេលប្រើការជ្រើសរើសសំឡេងគំរូចៃដន្យ។
- :ref:`class_AudioListener2D` និង :ref:`class_AudioListener3D` nodes ដើម្បីស្តាប់ពីទីតាំងផ្សេងពីកាមេរ៉ា។
- ការគាំទ្រសម្រាប់ :ref:`ការបង្កើតសំឡេងបែប procedural <class_AudioStreamGenerator>` ។
- ការបញ្ចូលសំឡេងដើម្បីថតមីក្រូហ្វូន។
- :ref:`អត្ថបទទៅជាការនិយាយ (Text to speech) <doc_text_to_speech>` ដោយប្រើម៉ាស៊ីន TTS ដែលផ្តល់ដោយវេទិកា។
- ការបញ្ចូល MIDI ។

   - មិនទាន់មានការគាំទ្រសម្រាប់លទ្ធផល MIDI នៅឡើយទេ។

**APIs ដែលប្រើប្រាស់៖**

- *Windows:* WASAPI ។
- *macOS:* CoreAudio ។
- *Linux:* PulseAudio ឬ ALSA ។

ការនាំចូល (Import)
------------------

- ការគាំទ្រសម្រាប់ :ref:`កម្មវិធីជំនួយនាំចូលផ្ទាល់ខ្លួន <doc_import_plugins>` ។

**ទម្រង់៖**

- *រូបភាព៖* សូមមើល :ref:`doc_importing_images` ។
- *សំឡេង៖*

   - WAV ជាមួយជម្រើសការបង្ហាប់ :abbr:`QOA (Quite OK Audio)` ឬ IMA-ADPCM ។
   - Ogg Vorbis ។
   - MP3 ។

- *ឈុត 3D៖* សូមមើល :ref:`doc_importing_3d_scenes` ។

   - glTF 2.0 *(ត្រូវបានណែនាំ)* ។
   - ``.blend`` (ដោយហៅមុខងារនាំចេញ glTF របស់ Blender ដោយស្វ័យប្រវត្តិ)។
   - FBX (ដោយហៅ `FBX2glTF <https://github.com/godotengine/FBX2glTF>`__ ដោយស្វ័យប្រវត្តិ)។
   - Collada (.dae) ។
   - Wavefront OBJ (សម្រាប់តែឈុត static ប៉ុណ្ណោះ អាចផ្ទុកដោយផ្ទាល់ជា mesh ឬនាំចូលជាឈុត 3D)។

- ការគាំទ្រសម្រាប់ការផ្ទុកឈុត glTF 2.0 នៅពេលដំណើរការ រួមទាំងពីគម្រោងដែលបាននាំចេញ។
- 3D meshes ប្រើប្រាស់ `Mikktspace <http://www.mikktspace.com/>`__ ដើម្បីបង្កើត tangents
  នៅពេលនាំចូល ដែលធានាបាននូវភាពស៊ីសង្វាក់គ្នាជាមួយកម្មវិធី 3D ផ្សេងទៀតដូចជា Blender ។

ការបញ្ចូល (Input)
-----------------

- :ref:`ប្រព័ន្ធផ្គូផ្គងការបញ្ចូល (Input mapping system) <doc_input_examples>` ដោយប្រើព្រឹត្តិការណ៍បញ្ចូលដែលសរសេររឹង (hardcoded)
  ឬសកម្មភាពបញ្ចូលដែលអាចកំណត់ឡើងវិញបាន។

   - តម្លៃ Axis អាចត្រូវបានផ្គូផ្គងទៅនឹងសកម្មភាពពីរផ្សេងគ្នាជាមួយនឹង deadzone ដែលអាចកំណត់រចនាសម្ព័ន្ធបាន។
   - ប្រើកូដដូចគ្នាដើម្បីគាំទ្រទាំងក្តារចុច និងឧបករណ៍បញ្ជាហ្គេម (gamepads)។

- ការបញ្ចូលក្តារចុច។

   - គ្រាប់ចុចអាចត្រូវបានផ្គូផ្គងក្នុងរបៀប "physical" ដើម្បីឱ្យឯករាជ្យពីប្លង់ក្តារចុច។

- ការបញ្ចូលកណ្តុរ។

   - ទស្សន៍ទ្រនិចកណ្តុរអាចមើលឃើញ លាក់ ចាប់យក ឬកំណត់នៅក្នុងបង្អួច។
   - រូបរាងរបស់ទស្សន៍ទ្រនិចកណ្តុរអាចត្រូវបានផ្លាស់ប្តូរទៅជារូបភាពផ្ទាល់ខ្លួន ឬទស្សន៍ទ្រនិចប្រព័ន្ធណាមួយ។
   - នៅពេលចាប់យក raw input ត្រូវបានប្រើនៅលើ Windows និង Linux ដើម្បីជៀសវាងការកំណត់បង្កើនល្បឿនកណ្តុររបស់ OS ។

- :ref:`ការបញ្ចូល Gamepad <doc_controllers_gamepads_joysticks>`
  (រហូតដល់ឧបករណ៍បញ្ជា 8 ក្នុងពេលតែមួយ)។

  - ការគាំទ្រសម្រាប់ :ref:`ការផ្លាស់ប្តូរពណ៌ LED <doc_controller_features_led_color>`
    នៅលើឧបករណ៍បញ្ជាដែលគាំទ្រ។
  - ការគាំទ្រសម្រាប់ :ref:`ការអានឧបករណ៍ចាប់សញ្ញាចលនា <doc_controller_features_motion_sensors>`
    នៅលើឧបករណ៍បញ្ជាដែលគាំទ្រ (ប្រើដើម្បីអនុវត្ត gyro aiming)។
  - ការគាំទ្រសម្រាប់ :ref:`ការអានការបញ្ចូល touchpad <doc_controller_features_touchpad>`
    នៅលើឧបករណ៍បញ្ជាដែលគាំទ្រ។

- ការបញ្ចូលប៊ិច/ថេប្លេតគូររូបជាមួយការគាំទ្រសម្ពាធ និងភាពទ្រេត។

ការរុករក (Navigation)
---------------------

- ក្បួនដោះស្រាយ A* ក្នុង :ref:`2D <class_AStar2D>` និង :ref:`3D <class_AStar3D>` ។
- Navigation meshes ជាមួយការគេចវេសឧបសគ្គថាមវន្តក្នុង
  :ref:`2D <doc_navigation_overview_2d>` និង :ref:`3D <doc_navigation_overview_3d>` ។
- បង្កើត navigation meshes ពីកម្មវិធីកែសម្រួល ឬនៅពេលដំណើរការ (រួមទាំងពីគម្រោងដែលបាននាំចេញ)។

បណ្តាញ (Networking)
-------------------

- បណ្តាញ TCP កម្រិតទាបដោយប្រើ :ref:`class_StreamPeer` និង :ref:`class_TCPServer` ។
- បណ្តាញ UDP កម្រិតទាបដោយប្រើ :ref:`class_PacketPeer` និង :ref:`class_UDPServer` ។
- សំណើ HTTP កម្រិតទាបដោយប្រើ :ref:`class_HTTPClient` ។
- សំណើ HTTP កម្រិតខ្ពស់ដោយប្រើ :ref:`class_HTTPRequest` ។

   - គាំទ្រ HTTPS ស្រាប់ដោយប្រើវិញ្ញាបនបត្រដែលភ្ជាប់មកជាមួយ។

- API :ref:`អ្នកលេងច្រើនកម្រិតខ្ពស់ <doc_high_level_multiplayer>` ដោយប្រើ UDP និង ENet ។

   - ការចម្លងដោយស្វ័យប្រវត្តិដោយប្រើ remote procedure calls (RPCs) ។
   - គាំទ្រការផ្ទេរ unreliable, reliable និង ordered ។

- :ref:`WebSocket <doc_websocket>` client និង server អាចប្រើបាននៅលើគ្រប់វេទិកាទាំងអស់។
- :ref:`WebRTC <doc_webrtc>` client និង server អាចប្រើបាននៅលើគ្រប់វេទិកាទាំងអស់។
- ការគាំទ្រសម្រាប់ :ref:`UPnP <class_UPNP>` ដើម្បីជៀសវាងតម្រូវការក្នុងការបញ្ជូនបន្ត ports (forward ports)
  នៅពេលបង្ហោះ server នៅពីក្រោយ NAT ។

ភាសាអន្តរជាតិ (Internationalization)
------------------------------------

- ការគាំទ្រពេញលេញសម្រាប់ Unicode រួមទាំង emoji ។
- ការគាំទ្រសម្រាប់ការផ្ទុកពុម្ពអក្សរប្រព័ន្ធនៅលើ Windows, macOS និង Linux ។

  - តាមលំនាំដើម ពុម្ពអក្សរប្រព័ន្ធត្រូវបានប្រើជា fallback ដើម្បីបង្ហាញតួអក្សរដែលមិនគាំទ្រ។
    នេះអនុញ្ញាតឱ្យបង្ហាញអត្ថបទច្រើនភាសាបានត្រឹមត្រូវ ដោយមិនចាំបាច់ភ្ជាប់ឯកសារពុម្ពអក្សរធំៗជាមួយគម្រោងឡើយ។

- រក្សាទុកអត្ថបទបកប្រែដោយប្រើ :ref:`CSV <doc_internationalizing_games>`
  ឬ :ref:`gettext <doc_localization_using_gettext>` ។

  - ការគាំទ្រសម្រាប់ការបង្កើតឯកសារ gettext POT និង PO ពីកម្មវិធីកែសម្រួល។

- ប្រើប្រាស់អត្ថបទដែលបានបកប្រែនៅក្នុងគម្រោងរបស់អ្នកដោយស្វ័យប្រវត្តិនៅក្នុងធាតុ GUI ឬដោយប្រើអនុគមន៍ ``tr()`` ។
- ការគាំទ្រសម្រាប់ពហុវចនៈ (pluralization) និងបរិបទបកប្រែ។
- ការគាំទ្រសម្រាប់ :ref:`ការរៀបចំអក្សរទ្វេទិស <doc_internationalizing_games_bidi>`,
  text shaping និងទម្រង់មូលដ្ឋាន OpenType ។
- ការឆ្លុះ UI ដោយស្វ័យប្រវត្តិសម្រាប់ភាសាដែលសរសេរពីស្តាំទៅឆ្វេង។
- ការគាំទ្រសម្រាប់ :ref:`pseudolocalization <doc_pseudolocalization>` ដើម្បីសាកល្បងគម្រោងរបស់អ្នក
  សម្រាប់ភាពងាយស្រួលក្នុងការបកប្រែ (i18n-friendliness) ។

ការគ្រប់គ្រងបង្អួច និងការរួមបញ្ចូល OS
-------------------------------------

- បង្កើតបង្អួចឯករាជ្យច្រើននៅក្នុងដំណើរការតែមួយ។
- ផ្លាស់ទី ប្តូរទំហំ បង្រួមអប្បបរមា និងពង្រីកអតិបរមាបង្អួចដែលបង្កើតដោយគម្រោង។
- ផ្លាស់ប្តូរចំណងជើងបង្អួច និងរូបតំណាង។
- បង្កើតបង្អួចថ្លាដើម្បីប្រើជា overlays ជាមួយការគាំទ្រ polygon-based mouse passthrough ។
- ស្នើសុំការចាប់អារម្មណ៍ (នឹងធ្វើឱ្យរបារចំណងជើងលោតភ្លឹបភ្លែតៗនៅលើវេទិកាភាគច្រើន)។
- របៀបពេញអេក្រង់ (borderless និង exclusive) ។
- បង្អួចគ្មានស៊ុម (ពេញអេក្រង់ ឬមិនពេញអេក្រង់)។
- រក្សាបង្អួចឱ្យនៅខាងលើគេជានិច្ច។
- ធ្វើឱ្យបង្អួចមិនអើពើនឹង focus (មានប្រយោជន៍សម្រាប់ overlays) ។
- ប្រកាសបង្អួចជា popup (លាក់ពី task switcher)
  ឬ exclusive (រារាំងការប្រាស្រ័យទាក់ទងជាមួយបង្អួចផ្សេងទៀតពីដំណើរការដូចគ្នា)។
- ការគាំទ្រប្រអប់ឯកសារដើម (Native file dialog) នៅលើ Windows, macOS, Linux និង Android ។
- ការគាំទ្រការជូនដំណឹងលើ desktop (toast) នៅលើ Windows និង macOS ។
- ការគាំទ្ររូបតំណាង Tray នៅលើ Windows និង macOS ។
- ការរាយការណ៍វឌ្ឍនភាពលើ Taskbar/Dock នៅលើ Windows និង macOS ។
- ការរួមបញ្ចូលម៉ឺនុយសកល (Global menu) នៅលើ macOS ។
- Client-side decorations នៅលើ macOS ។
- ប្រតិបត្តិពាក្យបញ្ជាក្នុងរបៀប blocking ឬ non-blocking (រួមទាំងការដំណើរការគម្រោងដូចគ្នាច្រើនដង)។
- បើកផ្លូវឯកសារ និង URLs ដោយប្រើ protocol handlers លំនាំដើម ឬផ្ទាល់ខ្លួន (ប្រសិនបើបានចុះឈ្មោះនៅលើប្រព័ន្ធ)។
- ញែក custom command line arguments ។
- ការគាំទ្រសម្រាប់កម្មវិធីអានអេក្រង់ (screen readers) នៅលើ Windows, macOS និង Linux ជាមួយ :ref:`class_AccessibilityServer` ។
- ឯកសារគោលពីរ Godot ណាមួយ (កម្មវិធីកែសម្រួល ឬគម្រោងដែលបាននាំចេញ) អាចត្រូវបាន
  :ref:`ប្រើជា headless server <doc_exporting_for_dedicated_servers>`
  ដោយចាប់ផ្តើមវាជាមួយ ``--headless`` command line argument ។
  នេះអនុញ្ញាតឱ្យដំណើរការម៉ាស៊ីនហ្គេមដោយគ្មាន GPU ឬ display server ។

.. seealso::

    សូមមើល :ref:`doc_creating_applications` សម្រាប់ព័ត៌មានលម្អិតអំពីការប្រើប្រាស់មុខងារទាំងនេះ។

ទូរស័ព្ទចល័ត (Mobile)
---------------------

- :ref:`Virtual joystick <class_VirtualJoystick>` និង :ref:`ប៊ូតុង <class_TouchScreenButton>`
  សម្រាប់ការបញ្ចូលតាមការប៉ះ (touch input) ។
- ការទិញក្នុងកម្មវិធី (In-app purchases) នៅលើ :ref:`Android <doc_android_in_app_purchases>`
  និង `iOS <https://github.com/godot-sdk-integrations/godot-storekit2>`_ ។
- ការគាំទ្រសម្រាប់ការផ្សាយពាណិជ្ជកម្មដោយប្រើម៉ូឌុលភាគីទីបី។
- ការគាំទ្រសម្រាប់របៀប picture-in-picture នៅលើ Android ។

.. _doc_xr_support:

ការគាំទ្រ XR (AR និង VR)
------------------------

- ការគាំទ្រសម្រាប់កាស desktop ដោយប្រើ :ref:`OpenXR <doc_setting_up_xr>` ។ ប្រសិនបើកាសដំណើរការជាមួយ SteamVR
  វាគួរតែដំណើរការជាមួយ Godot ។

   - Godot ក៏គាំទ្រ Quest over Link, AndroidXR Direct Preview និង Pico Connect ផងដែរ។

- ការគាំទ្រសម្រាប់ :ref:`កាសដែលមានមូលដ្ឋានលើ Android <doc_deploying_to_android>` ដោយប្រើ OpenXR ។
  រួមទាំងការគាំទ្រសម្រាប់កាស standalone ខាងក្រោម៖

   - Meta Quest 1/2/3 និង Pro
   - Pico 4/4 Ultra
   - Magic Leap 2
   - Lynx R1
   - HTC Vive Focus Vision
   - កាស Android XR

- ការគាំទ្រសម្រាប់វ៉ែនតា optical see-through XREAL Aura នៅលើ Android XR ។

- ការគាំទ្រសម្រាប់ Steam Frame standalone ដែលមានមូលដ្ឋានលើ Linux ដោយប្រើ OpenXR ។

- ការគាំទ្រមានកម្រិតសម្រាប់កាស Apple visionOS ។

  - បច្ចុប្បន្នមានតែការនាំចេញកម្មវិធីសម្រាប់ប្រើលើប្លង់រាបស្មើនៅក្នុងកាសប៉ុណ្ណោះដែលត្រូវបានគាំទ្រ។
    បទពិសោធន៍បែប Immersive មិនទាន់ត្រូវបានគាំទ្រនៅឡើយទេ។

- ឧបករណ៍ផ្សេងទៀតត្រូវបានគាំទ្រតាមរយៈរចនាសម្ព័ន្ធ XR plugin ។
- មាន toolkits កម្រិតខ្ពស់ជាច្រើនដែលអនុវត្តមុខងារទូទៅដែលត្រូវការដោយកម្មវិធី XR ។

ប្រព័ន្ធ GUI
------------

GUI របស់ Godot ត្រូវបានបង្កើតឡើងដោយប្រើ Control nodes ដូចគ្នាដែលប្រើដើម្បីបង្កើតហ្គេមនៅក្នុង Godot ។
UI របស់កម្មវិធីកែសម្រួលអាចត្រូវបានពង្រីកយ៉ាងងាយស្រួលតាមវិធីជាច្រើនដោយប្រើ add-ons ។

**Nodes:**

- ប៊ូតុង (Buttons) ។
- Checkboxes, check buttons, radio buttons ។
- ការបញ្ចូលអត្ថបទដោយប្រើ :ref:`class_LineEdit` (មួយបន្ទាត់), :ref:`class_TextEdit`
  (ច្រើនបន្ទាត់) និង :ref:`class_CodeEdit` (គាំទ្រ syntax highlighting, លេខបន្ទាត់ និងច្រើនទៀត)។
- ម៉ឺនុយទម្លាក់ចុះដោយប្រើ :ref:`class_PopupMenu` និង :ref:`class_OptionButton`
  ជាមួយការគាំទ្រសម្រាប់របារស្វែងរកជាជម្រើស។
- Scrollbars ។
- Labels ។
- RichTextLabel សម្រាប់ :ref:`អត្ថបទដែលមានទម្រង់ដោយប្រើ BBCode <doc_bbcode_in_richtextlabel>`
  ជាមួយការគាំទ្រសម្រាប់បែបផែនចលនាផ្ទាល់ខ្លួន។
- Trees (ក៏អាចប្រើដើម្បីតំណាងឱ្យតារាងផងដែរ)។
- Color picker ជាមួយរបៀប RGB, HSV និង OKHSL ក៏ដូចជា color palettes ផ្ទាល់ខ្លួន។
- Controls អាចត្រូវបានបង្វិល និងពង្រីកបង្រួម។
- ការគាំទ្រ Drag-and-drop ។
- ការគាំទ្រអេក្រង់ប៉ះនៅក្នុង control nodes ជាច្រើន ជាមួយនឹងសកម្មភាពងាយយល់។

**ការកំណត់ទំហំ (Sizing)៖**

- Anchors ដើម្បីរក្សាធាតុ GUI នៅជ្រុងជាក់លាក់ គែម ឬកណ្តាល។
- Containers ដើម្បីដាក់ធាតុ GUI ដោយស្វ័យប្រវត្តិតាមក្បួនជាក់លាក់។

   - ប្លង់ :ref:`Stack <class_BoxContainer>` ។
   - ប្លង់ :ref:`Grid <class_GridContainer>` ។
   - ប្លង់ :ref:`Flow <class_FlowContainer>` (ស្រដៀងនឹងការរុំអត្ថបទដោយស្វ័យប្រវត្តិ)។
   - ប្លង់ :ref:`Margin <class_MarginContainer>`, :ref:`កណ្តាល <class_CenterContainer>`
     និង :ref:`សមាមាត្រ <class_AspectRatioContainer>` ។
   - ប្លង់ :ref:`Draggable splitter <class_SplitContainer>` ។
   - ប្លង់ :ref:`ផ្នែកដែលអាចបត់បាន <class_FoldableContainer>` ។

- ធ្វើមាត្រដ្ឋានទៅ :ref:`កម្រិតបង្ហាញច្រើន <doc_multiple_resolutions>` ដោយប្រើ
  របៀប stretch ``canvas_items`` ឬ ``viewport`` ។
- គាំទ្រសមាមាត្រអេក្រង់ណាមួយដោយប្រើ anchors និង stretch aspect ``expand`` ។
- ជម្រើស Label និង RichTextLabel ដើម្បីកែតម្រូវទំហំរបស់វាដោយស្វ័យប្រវត្តិដោយផ្អែកលើខ្លឹមសារ។

**ការរចនា Theme (Theming)៖**

- កម្មវិធីកែសម្រួល theme ភ្ជាប់មកជាមួយ។

   - បង្កើត theme ដោយផ្អែកលើការកំណត់ theme របស់កម្មវិធីកែសម្រួលបច្ចុប្បន្ន។

- ការរចនា theme ផ្អែកលើវ៉ិចទ័រ procedural ដោយប្រើ :ref:`class_StyleBoxFlat` ។

   - គាំទ្រជ្រុងមូល/កាត់ជ្រុង ស្រមោលធ្លាក់ ទទឹងស៊ុមនីមួយៗ និង antialiasing ។

- ការរចនា theme ផ្អែកលើ texture ដោយប្រើ :ref:`class_StyleBoxTexture` ។
- Sound theme items ដើម្បីចាក់សំឡេងលើព្រឹត្តិការណ៍ទូទៅ (ដូចជាការចុចប៊ូតុង)។

ទំហំចែកចាយតូចរបស់ Godot អាចធ្វើឱ្យវាក្លាយជាជម្រើសសមរម្យជំនួសឱ្យ frameworks ដូចជា Electron ឬ Qt ។

ចលនា (Animation)
----------------

- Direct kinematics និង inverse kinematics ។
- ការគាំទ្រសម្រាប់ការធ្វើចលនាលើ property ណាមួយជាមួយ easing ដែលអាចប្ដូរតាមបំណងបាន។
- ការគាំទ្រសម្រាប់ nearest, linear, cubic និង Makima interpolation ។
- ការគាំទ្រសម្រាប់ការហៅ methods នៅក្នុង animation tracks ។
- ការគាំទ្រសម្រាប់ការចាក់សំឡេងនៅក្នុង animation tracks ។
- ការគាំទ្រសម្រាប់ Bézier curves នៅក្នុងចលនា។

ទម្រង់ឯកសារ
-----------

- Scenes និង resources អាចត្រូវបានរក្សាទុកក្នុងទម្រង់ :ref:`ផ្អែកលើអត្ថបទ <doc_tscn_file_format>` ឬទម្រង់គោលពីរ (binary) ។

   - ទម្រង់ផ្អែកលើអត្ថបទងាយស្រួលអានដោយមនុស្ស និងងាយស្រួលជាងសម្រាប់ version control ។
   - ទម្រង់គោលពីរលឿនជាងក្នុងការរក្សាទុក/ផ្ទុកសម្រាប់ scenes/resources ធំៗ។

- អាន និងសរសេរឯកសារអត្ថបទ ឬគោលពីរដោយប្រើ :ref:`class_FileAccess` ។

   - អាចបង្ហាប់ ឬអ៊ិនគ្រីបជាជម្រើស។

- អាន និងសរសេរឯកសារ :ref:`class_JSON` ។
- អាន និងសរសេរឯកសារកំណត់រចនាសម្ព័ន្ធរចនាប័ទ្ម INI ដោយប្រើ :ref:`class_ConfigFile` ។

   - អាច (de)serialize ប្រភេទទិន្នន័យ Godot ណាមួយ រួមទាំង Vector2/3, Color ។ល។

- អានឯកសារ XML ដោយប្រើ :ref:`class_XMLParser` ។
- :ref:`ផ្ទុក និងរក្សាទុករូបភាព សំឡេង/វីដេអូ ពុម្ពអក្សរ និងបណ្ណសារ ZIP <doc_runtime_loading_and_saving>`
  នៅក្នុងគម្រោងដែលបាននាំចេញដោយមិនចាំបាច់ឆ្លងកាត់ប្រព័ន្ធនាំចូលរបស់ Godot ឡើយ។
- ខ្ចប់ទិន្នន័យហ្គេមទៅក្នុងឯកសារ PCK (ទម្រង់ផ្ទាល់ខ្លួនដែលបានបង្កើនប្រសិទ្ធភាពសម្រាប់ការស្វែងរករហ័ស)
  ទៅក្នុងបណ្ណសារ ZIP ឬដោយផ្ទាល់ទៅក្នុងឯកសារប្រតិបត្តិសម្រាប់ការចែកចាយជាឯកសារតែមួយ។
- :ref:`នាំចេញឯកសារ PCK បន្ថែម<doc_exporting_pcks>` ដែលអាចត្រូវបានអានដោយម៉ាស៊ីនហ្គេម
  ដើម្បីគាំទ្រ mods និង DLCs ។

ផ្សេងៗ
------

- :ref:`ការចាក់វីដេអូ <doc_playing_videos>` ជាមួយការគាំទ្រភ្ជាប់មកជាមួយសម្រាប់ Ogg Theora ។
- :ref:`របៀប Movie Maker <doc_creating_movies>` ដើម្បីថតវីដេអូពីគម្រោងដែលកំពុងដំណើរការ
  ជាមួយសំឡេងស៊ីសង្វាក់គ្នា និងល្បឿន frame ល្អឥតខ្ចោះ។
- :ref:`ការចូលប្រើកម្រិតទាបទៅ servers <doc_using_servers>` ដែលអនុញ្ញាតឱ្យរំលង
  បន្ទុករបស់ scene tree នៅពេលចាំបាច់។
- :ref:`ចំណុចប្រទាក់ Command line <doc_command_line_tutorial>` សម្រាប់ស្វ័យប្រវត្តិកម្ម។

   - នាំចេញ និងដាក់ពង្រាយគម្រោងដោយប្រើវេទិកា continuous integration ។
   - `ស្គ្រីបបំពេញ Shell <https://github.com/godotengine/godot/tree/master/misc/dist/shell>`__
     មានសម្រាប់ Bash, zsh និង fish ។
   - បោះពុម្ពអត្ថបទមានពណ៌ទៅ standard output នៅលើគ្រប់វេទិកាទាំងអស់ដោយប្រើ
     :ref:`print_rich <class_@GlobalScope_method_print_rich>` ។

- កម្មវិធីកែសម្រួលអាច
  :ref:`រកឃើញមុខងារដែលប្រើក្នុងគម្រោង និងបង្កើតទម្រង់ចងក្រង (compilation profile) <doc_engine_compilation_configuration_editor>`
  ដែលអាចត្រូវបានប្រើដើម្បីបង្កើតឯកសារគោលពីរគំរូនាំចេញដែលមានទំហំតូចជាងមុន
  ដោយបិទមុខងារដែលមិនចាំបាច់។
- ការគាំទ្រសម្រាប់ :ref:`ម៉ូឌុល C++ <doc_custom_modules_in_cpp>` ដែលភ្ជាប់ជា static ទៅក្នុងឯកសារគោលពីរម៉ាស៊ីនហ្គេម។

  - ម៉ូឌុលភ្ជាប់មកជាមួយភាគច្រើនអាចត្រូវបានបិទនៅពេលចងក្រងដើម្បីកាត់បន្ថយទំហំឯកសារគោលពីរ
    នៅក្នុង custom builds ។ សូមមើល :ref:`doc_optimizing_for_size` សម្រាប់ព័ត៌មានលម្អិត។

- ម៉ាស៊ីនហ្គេម និងកម្មវិធីកែសម្រួលសរសេរជា C++17 ។

   - អាចត្រូវបាន :ref:`ចងក្រង <doc_introduction_to_the_buildsystem>` ដោយប្រើ GCC,
     Clang និង MSVC ។ MinGW ក៏ត្រូវបានគាំទ្រផងដែរ។
   - ងាយស្រួលសម្រាប់អ្នកវេចខ្ចប់ (packagers) ។ ក្នុងករណីភាគច្រើន បណ្ណាល័យប្រព័ន្ធអាចត្រូវបានប្រើ
     ជំនួសឱ្យបណ្ណាល័យដែលផ្តល់ដោយ Godot ។ ប្រព័ន្ធបង្កើតមិនទាញយកអ្វីទាំងអស់។
     Builds អាចផលិតឡើងវិញបានទាំងស្រុង (fully reproducible) ។

- ម៉ាស៊ីនហ្គេមអាចត្រូវបាន :ref:`ប្រើជាបណ្ណាល័យ <doc_faq_use_godot_as_library>` នៅលើ
  វេទិកា desktop (សាកល្បង)។

- ផ្តល់អាជ្ញាប័ណ្ណក្រោមអាជ្ញាប័ណ្ណ MIT ។

   - ដំណើរការអភិវឌ្ឍន៍បើកចំហជាមួយ `ការស្វាគមន៍ការរួមចំណែក <https://contributing.godotengine.org/en/latest/index.html>`__ ។

.. seealso::

    `ឃ្លាំងកូដ Godot proposals <https://github.com/godotengine/godot-proposals>`__
    រាយបញ្ជីមុខងារដែលត្រូវបានស្នើសុំដោយសហគមន៍ ហើយអាចត្រូវបានអនុវត្តនៅក្នុងការចេញផ្សាយ Godot នាពេលអនាគត។
