.. _doc_using_trail_3d:

ការប្រើប្រាស់ Trail3D
=====================

.. seealso::

    ណូដ Trail3D គឺដាច់ដោយឡែកពីមុខងារ
    :ref:`particle trails <doc_3d_particles_trails>`
    ដែលមាននៅក្នុង GPUParticles3D។

    Particle trails ត្រូវបានគាំទ្រតែនៅក្នុងកម្មវិធីបង្ហាញរូបភាព Forward+ និង Mobile ប៉ុណ្ណោះ
    ខណៈដែល Trail3D ដំណើរការជាមួយគ្រប់កម្មវិធីបង្ហាញរូបភាពទាំងអស់។ ទោះជាយ៉ាងណា Trail3D មិនគាំទ្រ
    ការបង្ហាញ trails នៅពីក្រោយភាគល្អិតនីមួយៗឡើយ។ ផ្ទុយទៅវិញ Trail3D ត្រូវបានរចនាឡើង
    សម្រាប់បែបផែន trail ដាច់ដោយឡែក។

ចាប់តាំងពី Godot 4.8 មក Godot មានណូដ :ref:`class_Trail3D` ដែលអាចត្រូវបានប្រើដើម្បី
បង្កើត trails នៅក្នុងលំហ 3D។ ណូដនេះត្រូវបានរចនាឡើងសម្រាប់ប្រើក្នុងបែបផែន trail ដាច់ដោយឡែក
ដូចជាស្នាមកាប់ដាវ ឬស្នាមកង់ឡាន។

.. seealso::

    អ្នកអាចមើលពីរបៀបដែល trails ដំណើរការនៅក្នុង
    `គម្រោងសាកល្បង 3D Trails <https://github.com/godotengine/godot-demo-projects/tree/master/3d/trails>`__។

លក្ខណៈសម្បត្តិរបស់ Trail3D
--------------------------

Emitting
^^^^^^^^

ប្រសិនបើបើក trail នឹងបញ្ចេញយ៉ាងសកម្ម។ វាអាចត្រូវបានបិទដើម្បីបញ្ឈប់ trail
ពីការបញ្ចេញកំណាត់ថ្មីៗ ខណៈពេលដែលនៅតែអនុញ្ញាតឱ្យកំណាត់ដែលមានស្រាប់
រលាយបាត់បន្តិចម្តងៗតាមពេលវេលា។

ប្រសិនបើអ្នកបើកលក្ខណៈសម្បត្តិ **Emitting** ឡើងវិញបន្ទាប់ពីបិទវា trail នឹង
កំណត់ឡើងវិញ (reset) ដែលមានន័យថាកំណាត់ដែលមានស្រាប់ទាំងអស់នឹងត្រូវបានសម្អាតចោល។ បន្ទាប់មកវានឹងចាប់ផ្តើម
បញ្ចេញកំណាត់ថ្មីពីទីតាំងបច្ចុប្បន្ននៃណូដ Trail3D។

.. tip::

    លើកលែងតែ **Emitting**, **Limit Mode**, និង **Mesh Alignment**
    លក្ខណៈសម្បត្តិផ្សេងទៀតទាំងអស់អាចត្រូវបានកែសម្រួលនៅពេលដំណើរការដោយមិនធ្វើឱ្យ trail
    ត្រូវបានកំណត់ឡើងវិញឡើយ។

    Trail ត្រូវបានបញ្ចេញដោយផ្អែកលើចលនារបស់ណូដ។ ប្រសិនបើអ្នកត្រូវការមើលឃើញវា
    ខណៈពេលកំពុងផ្លាស់ប្តូរលក្ខណៈសម្បត្តិ សូមពិចារណាកំណត់ **Limit Mode** របស់វាទៅជា **Length**
    រួចរំកិលវាជុំវិញ និងកែសម្រួលលក្ខណៈសម្បត្តិ។

Limit Mode
^^^^^^^^^^

- **Time:** Trail រលាយបាត់ក្នុងរយៈពេលដែលបានកំណត់នៅក្នុង **Lifetime**។ ប្រវែងរបស់ trail
  ត្រូវបានកំណត់យ៉ាងមានប្រសិទ្ធភាពដោយល្បឿនចលនារបស់ណូដ ដោយ trail
  មើលទៅវែងជាងនៅពេលមានល្បឿនលឿន។
- **Length:** ប្រវែងរបស់ trail គឺថេរ ហើយត្រូវបានកំណត់ដោយលក្ខណៈសម្បត្តិ **Max Length**។
  អាយុកាលរបស់ trail ត្រូវបានកំណត់យ៉ាងមានប្រសិទ្ធភាពដោយល្បឿនចលនារបស់ណូដ។
  ប្រសិនបើ trail មិនផ្លាស់ទីទេ វានៅតែអាចមើលឃើញជារៀងរហូត។

Width
^^^^^

ទទឹងរបស់ trail គិតជាម៉ែត្រ។

Width Curve
^^^^^^^^^^^

ខ្សែកោងនេះដើរតួជាមេគុណសម្រាប់ទទឹងរបស់ trail តាមបណ្តោយប្រវែងនៃ
trail។ ប្រើវាដើម្បីបង្កើត trails ដែលរួមតូចទៅចុង ឬមានរូបរាងជាក់លាក់។
អ័ក្សដេកនៃខ្សែកោងតំណាងឱ្យប្រវែងរបស់ trail (ដោយ X = 0 ជា
ចំណុចចាប់ផ្តើមនៃ trail) ខណៈដែលអ័ក្សឈរតំណាងឱ្យមេគុណទទឹង។

Width curve ត្រូវបានអនុវត្តលើមូលដ្ឋាន per-vertex។ ប្រសិនបើខ្សែកោងមើលទៅហាក់ដូចជាត្រូវបាន
អនុវត្តមិនត្រឹមត្រូវ សូមសាកល្បងបន្ថយលក្ខណៈសម្បត្តិ **Min Section Length** ដើម្បី
បង្កើត vertices កាន់តែច្រើនតាមបណ្តោយ trail។

Color
^^^^^

ពណ៌ និងភាពស្រអាប់របស់ trail (កំណត់ដោយ alpha channel របស់ពណ៌)។

.. note::

    សម្រាប់ទាំង **Color** និង **Color Gradient** ពណ៌ត្រូវបានកំណត់ដោយប្រើ vertex
    colors។ ប្រសិនបើប្រើ custom shader សូមប្រាកដថាបានគុណ ``ALBEDO`` និង
    ``ALPHA`` ជាមួយ ``COLOR.rgb`` និង ``COLOR.a`` រៀងគ្នានៅក្នុង ``fragment()``។

    ពណ៌ HDR ពីលក្ខណៈសម្បត្តិនេះត្រូវបានកាត់ត្រឹមកម្រិត SDR (clamped) ដោយសារ vertex colors
    នៅក្នុង Godot ត្រូវបានកាត់ត្រឹមចន្លោះ ``0.0`` និង ``1.0`` សម្រាប់ channel នីមួយៗ។ ដើម្បីទទួលបាន
    ពណ៌ភ្លឺជាងនេះពីលក្ខណៈសម្បត្តិនេះ សូមកំណត់ material mode ទៅជា **Custom**
    ហើយនៅក្នុង custom shader សូមបន្ថែម ``float`` uniform ជាមេគុណពន្លឺ
    ទៅក្នុង shader ហើយប្រើវាដើម្បីគុណពណ៌ចុងក្រោយនៅក្នុង ``fragment()``។

Color Gradient
^^^^^^^^^^^^^^

ជម្រាលពណ៌ (gradient) នេះដើរតួជាមេគុណសម្រាប់ពណ៌របស់ trail តាមបណ្តោយប្រវែងនៃ
trail។ ប្រើវាដើម្បីបង្កើត trails ដែលរលាយបាត់ ឬប្តូរពណ៌តាមពេលវេលា។
អ័ក្សដេកនៃ gradient តំណាងឱ្យប្រវែងរបស់ trail (ដោយ X = 0 ជា
ចំណុចចាប់ផ្តើមនៃ trail) ខណៈដែលអ័ក្សឈរតំណាងឱ្យមេគុណពណ៌។

Color gradient ត្រូវបានអនុវត្តលើមូលដ្ឋាន per-vertex។ ប្រសិនបើ gradient មើលទៅហាក់ដូចជា
ត្រូវបានអនុវត្តមិនត្រឹមត្រូវ សូមសាកល្បងបន្ថយលក្ខណៈសម្បត្តិ **Min Section Length** ដើម្បី
បង្កើត vertices កាន់តែច្រើនតាមបណ្តោយ trail។

Mesh Alignment
^^^^^^^^^^^^^^

នៅពេលប្រើម៉ូដ **Local** mesh ដែលបានបង្កើតត្រូវបានតម្រឹមទៅតាមលំហមូលដ្ឋាន (local space)
នៃ trail។ នេះមានន័យថា mesh បង្វិល និងផ្លាស់ប្តូរទំហំដោយផ្អែកលើចលនា និងទិសដៅរបស់ trail។
ឧទាហរណ៍ ប្រសិនបើអ្នកកំពុងប្រើការដំឡើង :ref:`class_Path3D` +
:ref:`class_PathFollow3D` ដើម្បីគូរ trail តាមបណ្តោយផ្លូវ ភាពទ្រេត (tilt) នៃផ្លូវ
ត្រូវបានយកមកគិត។ ជាទូទៅ នេះជាម៉ូដដែលត្រូវប្រើសម្រាប់បែបផែនដូចជាស្នាមកាប់ដាវ។

នៅពេលប្រើម៉ូដ **Billboard** trail នឹងតែងតែបែរមុខរកកាមេរ៉ាជានិច្ច
ដោយមិនគិតពីទិសដៅ ឬចលនារបស់វាឡើយ។ មាត្រដ្ឋាន (scale) របស់ណូដក៏ត្រូវបានមិនអើពើផងដែរ។
ម៉ូដនេះមានប្រយោជន៍សម្រាប់បង្កើតបែបផែនដែលត្រូវមើលឃើញពីគ្រប់មុំ
ដូចជាដានផ្សែង ឬដានភ្លើង។

.. figure:: img/using_trail_3d_mesh_alignment_comparison.webp
   :align: center
   :alt: ការប្រៀបធៀបរវាងម៉ូដ local និង billboard mesh alignment (ដោយបើក shading ដើម្បីងាយស្រួលមើល)

   ការប្រៀបធៀបរវាងម៉ូដ local និង billboard mesh alignment (ដោយបើក shading ដើម្បីងាយស្រួលមើល)

Material Mode
^^^^^^^^^^^^^

គ្រប់គ្រងថាតើសម្ភារៈ (material) អ្វីដែលត្រូវប្រើដើម្បីបង្ហាញ trail។ ជម្រើសដែលមានគឺ៖

- **Default:** ផ្តល់នូវសម្ភារៈ unshaded ជាមួយនឹងការលាយបញ្ចូលគ្នាបែប "mix"។
- **Default Additive:** ដូចគ្នានឹងសម្ភារៈ Default ដែរ ប៉ុន្តែប្រើ additive blending
  ជំនួសវិញ។ អ្នកអាចប្រើវាសម្រាប់បែបផែនផ្អែកលើថាមពល ដូចជាឡាស៊ែរ ឬមន្តអាគម។
- **Custom:** :ref:`spatial shader <doc_spatial_shader>` ដែលផ្តល់ដោយអ្នកប្រើប្រាស់ ដែល
  អាចកែសម្រួលបាន។ វាត្រូវបានបំពេញទុកជាមុនជាមួយនឹង shader ដែលផ្តល់នូវម៉ូដ
  billboarding ដែលចង់បាន ដោយផ្អែកលើតម្លៃនៃលក្ខណៈសម្បត្តិ **Mesh Alignment**
  នៅពេលអ្នកជ្រើសរើសម៉ូដសម្ភារៈ **Custom**។ អ្នកអាចកែសម្រួល shader នេះ
  ដើម្បីបង្កើតបែបផែនផ្ទាល់ខ្លួនរបស់អ្នក ដូចជាការបង្ហាញ textures ឬការបង្ខូចទ្រង់ទ្រាយ
  vertices របស់ trail។

.. figure:: img/using_trail_3d_texture_comparison.webp
   :align: center
   :alt: ការប្រៀបធៀបរវាង trails គ្មាន texture និងមាន texture (ជាមួយ GradientTexture2D សម្រាប់ trails រួមតូច ឬដាច់ៗ)

   ការប្រៀបធៀបរវាង trails គ្មាន texture និងមាន texture (ជាមួយ GradientTexture2D សម្រាប់ trails រួមតូច ឬដាច់ៗ)

.. figure:: img/using_trail_3d_vertex_distortion.webp
   :align: center
   :alt: ឧទាហរណ៍នៃ trails ដែលប្រើ textures និង vertex distortion ដើម្បីសម្រេចបានបែបផែនរន្ទះ ឬផ្សែង

   ឧទាហរណ៍នៃ trails ដែលប្រើ textures និង vertex distortion ដើម្បីសម្រេចបានបែបផែនរន្ទះ ឬផ្សែង

មានឧទាហរណ៍ជាច្រើននៃ custom trail shaders នៅក្នុង
`គម្រោងសាកល្បង 3D Trails <https://github.com/godotengine/godot-demo-projects/tree/master/3d/trails>`__។

.. note::

    ប្រសិនបើអ្នកផ្លាស់ប្តូរលក្ខណៈសម្បត្តិ **Mesh Alignment** បន្ទាប់ពីប្តូរទៅម៉ូដសម្ភារៈ **Custom**
    អ្នកនឹងត្រូវកែសម្រួល custom shader របស់អ្នកទៅតាមនោះដែរ៖

    - ប្រសិនបើប្រើម៉ូដ **Local** សូមដកកូដ billboarding ខាងក្រោមចេញពីអនុគមន៍ ``vertex()``។
    - ប្រសិនបើប្រើម៉ូដ **Billboard** សូមប្រាកដថាកូដ billboarding មានវត្តមាននៅក្នុងអនុគមន៍ ``vertex()``៖

    .. code-block:: glsl

        void vertex() {
            // Billboarding code for trails.
            // `CUSTOM0` contains the tangent and width of the trail.
            if (dot(CUSTOM0.xyz, CUSTOM0.xyz) > 0.0) {
                vec3 p = (inverse(MODELVIEW_MATRIX) * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
                p = VERTEX - p;
                vec3 t = CUSTOM0.xyz;
                vec3 binormal = normalize(cross(p, t));
                vec3 normal = normalize(cross(t, binormal));
                vec3 tangent = normalize(cross(binormal, normal));
                VERTEX += CUSTOM0.w * binormal;
                NORMAL = normal;
                TANGENT = tangent;
                BINORMAL = binormal;
            }
        }

Tiling Mode
^^^^^^^^^^^

.. note::

    Tiling mode នេះមានឥទ្ធិពលមើលឃើញតែលើ trails ដែលប្រើ custom shader ប៉ុណ្ណោះ
    ព្រោះបច្ចុប្បន្នមិនមានវិធីផ្គត់ផ្គង់ texture នៅក្នុង default shader ឡើយ។

មាន tiling modes ចំនួនពីរសម្រាប់ UV map របស់ Trail3D៖

- **Unit:** UV លាតសន្ធឹងពេញប្រវែងទាំងមូលនៃ trail។ សមាមាត្ររូបភាព (aspect ratio) របស់ UV នឹង
  ផ្លាស់ប្តូរទៅតាមប្រវែងរបស់ trail ដែលអាចបណ្តាលឱ្យមានការទាញយឺត (stretching)
  នៃ texture។
- **Length:** UV មានប្រវែងថេរនៅក្នុង world space។ សមាមាត្ររូបភាពរបស់ UV
  មិនរងផលប៉ះពាល់ដោយប្រវែងរបស់ trail ឡើយ។

នៅក្នុងម៉ូដទាំងពីរ លក្ខណៈសម្បត្តិ **Tiling Multiplier** អាចត្រូវបានប្រើដើម្បីធ្វើមាត្រដ្ឋាន UVs។
នៅពេលប្រើ tiling mode ជា **Unit** តម្លៃ ``1.0`` មានន័យថា UVs នឹងលាតសន្ធឹង
ពេញប្រវែងទាំងមូលនៃ trail ខណៈដែលតម្លៃ ``2.0`` នឹងធ្វើឱ្យ texture ច្រំដែល
ពីរដងតាមបណ្តោយប្រវែងនៃ trail។ តម្លៃនេះអាចកំណត់ជាលេខអវិជ្ជមានដើម្បី
ត្រឡប់ (flip) UVs។

នៅពេល **Tiling Mode** ត្រូវបានកំណត់ទៅ **Length** អ្នកក៏អាចបើក **Pin UV** ដើម្បីធានាថា UVs
មិនផ្លាស់ទីនៅក្នុង world space នៅពេលដែល trail ផ្លាស់ទី៖

.. video:: video/using_trail_3d_pin_uv_comparison.webm
   :alt: ការប្រៀបធៀបនៃម៉ូដ UV របស់ Trail3D
   :autoplay:
   :loop:
   :muted:
   :align: default

Min Section Length
^^^^^^^^^^^^^^^^^^

លក្ខណៈសម្បត្តិ **Min Section Length** កំណត់កម្រិតភាពលម្អិតរបស់ trail។ តម្លៃទាប
ផ្តល់លទ្ធផលជា trail ដែលមានកំណាត់ច្រើនជាងមុន ខណៈដែលតម្លៃខ្ពស់បង្កើត trail
ដែលមានកំណាត់តិចជាងមុន។ Trails ដែលមានកំណាត់ច្រើននឹងមើលទៅរលោងជាងនៅត្រង់ផ្នែកកោង
ហើយអនុញ្ញាតឱ្យខ្សែកោងទទឹង/ពណ៌ត្រូវបានតំណាងកាន់តែត្រឹមត្រូវ។

កែសម្រួលតម្លៃនេះដោយផ្អែកលើល្បឿនចលនាធម្មតារបស់ trail បែបផែនរូបភាពដែលចង់បាន
និងការពិចារណាលើល្បឿនដំណើរការ (តម្លៃទាបទាមទារធនធាន CPU និង GPU ច្រើនជាង)។
Trails ដែលមានអាយុកាលខ្លីជាងជាទូទៅអាចប្រើតម្លៃទាបជាង
ខណៈដែល trails ដែលមានអាយុកាលវែងជាងអាចត្រូវការតម្លៃខ្ពស់ជាង ដើម្បីជៀសវាងចំនួនកំណាត់ច្រើនជ្រុល។

.. figure:: img/using_trail_3d_min_section_length_comparison.webp
   :align: center
   :alt: ការប្រៀបធៀបតម្លៃ Min Section Length ផ្សេងៗគ្នាលើបែបផែន trail រាងគូទខ្យង

   ការប្រៀបធៀបតម្លៃ Min Section Length ផ្សេងៗគ្នាលើបែបផែន trail រាងគូទខ្យង

តម្លៃទាបជាងក៏អនុញ្ញាតឱ្យ trail ដើរតាមវត្ថុបានល្អជាងមុនផងដែរ ដោយមានគម្លាតមើលឃើញតិចជាងមុន
រវាងវត្ថុ និងចំណុចចាប់ផ្តើមនៃ trail៖

.. figure:: img/using_trail_3d_min_section_length_comparison_2.webp
   :align: center
   :alt: ការប្រៀបធៀបតម្លៃ Min Section Length ផ្សេងៗគ្នាលើបែបផែនស្នាមកាប់ដាវ

   ការប្រៀបធៀបតម្លៃ Min Section Length ផ្សេងៗគ្នាលើបែបផែនស្នាមកាប់ដាវ

.. note::

    មានដែនកំណត់រឹងចំនួន 65,536 vertices ក្នុងមួយ trail។ ប្រសិនបើដល់ដែនកំណត់នេះ
    ការព្រមាននឹងត្រូវបានបោះពុម្ព ហើយ trail នឹងមើលទៅមិនត្រឹមត្រូវ។ ក្នុងករណីនេះ អ្នកគួរតែបង្កើន
    **Min Section Length** ឬបន្ថយអាយុកាល ឬប្រវែងអតិបរមារបស់ trail ដើម្បីកាត់បន្ថយចំនួន
    vertex របស់វា។
