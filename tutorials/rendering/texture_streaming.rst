.. _doc_texture_streaming:

ការស្ទ្រីម Texture (Texture streaming)
=======================================

.. warning::

    Texture streaming គឺ **ស្ថិតក្នុងដំណាក់កាលសាកល្បង (experimental)**។ ការកំណត់គម្រោង ជម្រើសនាំចូល និង API របស់វាអាចផ្លាស់ប្តូរនៅក្នុងការចេញផ្សាយ Godot នាពេលអនាគត។

Texture streaming អនុញ្ញាតឱ្យ Godot រក្សាទុកតែកម្រិត mipmap ដែល texture ពិតជាត្រូវការនៅក្នុង VRAM ហើយផ្ទុក ឬដកចេញនូវកម្រិតដែលនៅសល់ខណៈពេលហ្គេមកំពុងដំណើរការ។
albedo texture ទំហំ 4096×4096 ដែលគ្របដណ្តប់តែពីរបីដប់ភីកសែលនៅលើអេក្រង់ប៉ុណ្ណោះ មិនត្រូវការ mipmap គុណភាពបង្ហាញពេញរបស់វានៅជាប់ក្នុងអង្គចងចាំទេ ហើយ texture ដែលមិនមើលឃើញទាល់តែសោះមិនត្រូវការអ្វីច្រើនឡើយ។

នេះធ្វើឱ្យវាអាចប្រើប្រាស់ textures គុណភាពបង្ហាញខ្ពស់ដោយមិនចាំបាច់ចំណាយ VRAM នៃការផ្ទុកពួកវាទាំងអស់។

Streaming មានប្រយោជន៍បំផុតសម្រាប់គម្រោងដែលជាប់កម្រិត VRAM (VRAM-bound)៖ ឈុត 3D ធំៗដែលមាន materials គុណភាពបង្ហាញខ្ពស់ប្លែកៗជាច្រើន។ គម្រោងដែលអាចផ្ទុកក្នុង VRAM រួចហើយនឹងមិនទទួលបានអត្ថប្រយោជន៍អ្វីពីវាទេ ហើយគួរតែបិទវាចោល។

.. figure:: img/texture_streaming_comparison.webp
   :align: center
   :alt: ឈុតដូចគ្នាជាមួយ texture streaming ដែលត្រូវបានបង្ខំទៅគុណភាពអតិបរមា និងទៅ Min LOD កម្រិតខ្លាំង

   ឈុតដូចគ្នាជាមួយ texture streaming ដែលត្រូវបានបង្ខំទៅគុណភាពអតិបរមា (ឆ្វេង) និង Min LOD កម្រិតខ្លាំង (ស្តាំ) ដោយម៉ូនីទ័រ ``video/streaming_texture_mem_used`` បង្ហាញពីភាពខុសគ្នានៃការប្រើប្រាស់ VRAM។

.. note::

    Texture streaming ដំណើរការតែសម្រាប់ textures ដែលប្រើក្នុង **ការបង្ហាញរូបភាព 3D** ប៉ុណ្ណោះ ហើយតម្រូវឱ្យមានកម្មវិធីបង្ហាញរូបភាព **Forward+** ឬ **Mobile**។ វាមិនមានប្រសិទ្ធភាពជាមួយកម្មវិធីបង្ហាញរូបភាព **Compatibility** ទេ ដែលបង្ហាញការព្រមាននៅពេលចាប់ផ្តើមនៅពេលបើក streaming។

    Textures ដែលប្រើតែក្នុង 2D ឬក្នុង UI មិនបង្កើតមតិកែលម្អ streaming ទេ ហើយនឹងនៅតែស្ថិតក្នុងគុណភាពទាបបំផុតដែលត្រូវបានអនុញ្ញាត។ សូមបន្តប្រើកម្មវិធីនាំចូល Texture2D ធម្មតាសម្រាប់ពួកវា។

របៀបដែលវាដំណើរការ
------------------

Streaming ត្រូវបានជំរុញដោយ *មតិកែលម្អពីការបង្ហាញរូបភាពផ្ទាល់ (feedback from the rendering itself)* ជាជាងតាមរយៈការប៉ាន់ស្មានចម្ងាយ ឬកម្រិត LOD ដែលបានកំណត់ដោយដៃ៖

1. ខណៈពេលបង្ហាញរូបភាព fragment shader គណនាកម្រិត mipmap ដែល textures របស់ material ត្រូវការ។ material នីមួយៗដែលប្រើ streamed textures សរសេរកម្រិតគុណភាពខ្ពស់បំផុតដែលវាត្រូវការទៅក្នុង feedback buffer។
2. feedback buffer ត្រូវបានអានត្រឡប់មកវិញជាទៀងទាត់ និងដំណើរការ។ កម្រិតដែលបានស្នើសុំត្រូវបានកម្រិត (clamped) ទៅជួរ LOD ដែលត្រូវបានអនុញ្ញាត។ ប្រសិនបើថវិកាអង្គចងចាំ (memory budget) ត្រូវបានកំណត់ កម្រិតត្រូវបានកែសម្រួលដើម្បីឱ្យ streamed textures ទាំងអស់សមនឹងថវិកានោះ។
3. Textures ដែលមិនត្រូវបានស្នើសុំមួយរយៈ ធ្លាក់ចុះបន្តិចម្តងៗឆ្ពោះទៅរកគុណភាពទាប ដូច្នេះអង្គចងចាំត្រូវបានទាមទារមកវិញពីវត្ថុដែលចេញពីអេក្រង់។
4. រាល់ពេលដែលកម្រិតគោលដៅរបស់ texture ខុសពីកម្រិតបច្ចុប្បន្ននៅក្នុង VRAM ការផ្ទុកឡើងវិញត្រូវបានដាក់ជួរនៅលើ I/O thread ដែលអាន mipmaps ដែលត្រូវការពីឯកសារ ``.stex`` ដែលបាននាំចូល ហើយជំនួស texture នោះ។ ចំនួននៃប្រតិបត្តិការទាំងនេះក្នុងមួយវិនាទីអាចត្រូវបានកម្រិតតាមរយៈការកំណត់។

ដោយសារមតិកែលម្អត្រូវបានប្រមូលតាម material នោះ streamed textures ទាំងអស់ដែលប្រើដោយ material តែមួយចែករំលែកការសម្រេចចិត្តដូចគ្នា។ នេះដំណើរការល្អសម្រាប់ករណីធម្មតាដែល albedo, normal និង roughness maps របស់ material មានមាត្រដ្ឋាន UV ដូចគ្នា។

កម្រិត LOD (LOD levels)
-----------------------

អ្វីៗគ្រប់យ៉ាងនៅក្នុងប្រព័ន្ធ streaming ត្រូវបានបង្ហាញជាកម្រិត mipmap ដែល **0 គឺជារូបភាពគុណភាពបង្ហាញពេញ** ហើយកម្រិតនីមួយៗខាងលើនោះកាត់បន្ថយគុណភាពបង្ហាញពាក់កណ្តាល។
ឧទាហរណ៍ សម្រាប់ texture 4096x4096៖

+------------+-------------------------+
| កម្រិត LOD | ទំហំនៃ texture 4096²    |
+============+=========================+
| 0          | 4096×4096               |
+------------+-------------------------+
| 1          | 2048×2048               |
+------------+-------------------------+
| 2          | 1024×1024               |
+------------+-------------------------+
| 3          | 512×512                 |
+------------+-------------------------+
| 4          | 256×256                 |
+------------+-------------------------+
| …          | …                       |
+------------+-------------------------+
| 13         | 1×1 (ទាបបំផុតដែលគាំទ្រ) |
+------------+-------------------------+

ដែនកំណត់ពីរគ្រប់គ្រងជួរដែល texture អាចប្រើបាន៖

- **Min LOD** គឺជាគុណភាព *ល្អបំផុត* ដែល texture ត្រូវបានអនុញ្ញាតឱ្យឈានដល់។ ``0`` អនុញ្ញាតឱ្យមានគុណភាពបង្ហាញពេញ។ ការបង្កើនវាកម្រិតគុណភាពបង្ហាញនៃ streamed texture នីមួយៗ ដែលជាវិធីងាយស្រួលក្នុងការផ្តល់ជម្រើស "គុណភាព texture" នៅលើផ្នែករឹងកម្រិតទាប។
- **Max LOD** គឺជាគុណភាព *អន់បំផុត* ដែល texture អាចធ្លាក់ចុះទៅ ហើយក៏ជាកម្រិតដែល texture ត្រូវបានផ្ទុកជាលើកដំបូងផងដែរ។ ឧទាហរណ៍ ជាមួយកម្រិត max LOD ``3`` texture 4096x4096 មិនដែលធ្លាក់ចុះក្រោម 512×512 ឡើយ។

តម្លៃតែងតែត្រូវបានកម្រិតដើម្បីឱ្យ ``Min LOD <= Max LOD``។

គម្លាតរវាង **Min LOD** និង **Max LOD** គួរតែត្រូវបានរក្សាទុកឱ្យតូចតាមដែលអង្គចងចាំអនុញ្ញាត៖ textures ចាប់ផ្តើមនៅ **Max LOD** ហើយធ្លាក់ចុះត្រឡប់ទៅវាវិញ ដូច្នេះគម្លាតកាន់តែធំ កម្រិតកាន់តែច្រើនដែល texture ឡើងឆ្លងកាត់ ហើយការធ្វើឱ្យច្បាស់កាន់តែអាចកត់សម្គាល់បាន។ គម្លាតដែលធំល្មមសម្រាប់ textures របស់អ្នកសមល្មម ធ្វើឱ្យការផ្លាស់ប្តូរខ្លី និងស្រាល។

ការកំណត់ **Min LOD** និង **Max LOD** ទៅតម្លៃដូចគ្នា ភ្ជាប់រាល់ streamed texture ទៅកម្រិតនោះ៖ គុណភាពនៅតែថេរ ហើយគ្មានការផ្លាស់ប្តូរ streaming កើតឡើងទេ ខណៈពេលដែលកម្រិត mipmap ច្បាស់ជាងនេះមិនត្រូវបានផ្ទុកឡើយ។ នេះអាចត្រូវបានប្រើដើម្បីអនុវត្តការកំណត់ "គុណភាព texture"។

ជាទូទៅ **Min LOD** និង **Max LOD** ត្រូវបានកំណត់រចនាសម្ព័ន្ធជាសកលសម្រាប់ textures ទាំងអស់។
ទោះជាយ៉ាងណាក៏ដោយ ទាំងនេះក៏អាចត្រូវបានបដិសេធ (overridden) នៅលើមូលដ្ឋាន texture នីមួយៗផងដែរ។
textures មួយចំនួនអាចត្រូវការការកំណត់ **Max LOD** ដែលការពារវាពីការបាត់បង់ព័ត៌មានលម្អិតសំខាន់ៗដូចជា alpha channels ដែលប្រើសម្រាប់ alpha scissors ឬព័ត៌មានលម្អិតល្អិតល្អន់ផ្សេងទៀតដូចជា atlas។

ការបើកដំណើរការ streaming
------------------------

Streaming មានតម្រូវការពីរ៖ វាត្រូវតែបើកដំណើរការនៅក្នុង project settings ហើយ textures ត្រូវតែនាំចូលទៅក្នុងទម្រង់ដែលអាចស្ទ្រីមបាន។

1. បើកដំណើរការ :ref:`Rendering > Textures > Streaming > Enabled <class_ProjectSettings_property_rendering/textures/streaming/enabled>` នៅក្នុង Project Settings (ការកំណត់កម្រិតខ្ពស់ត្រូវតែបើកដើម្បីមើលឃើញវា)។
   ការកំណត់នេះតម្រូវឱ្យចាប់ផ្តើមកម្មវិធីឡើងវិញដើម្បីឱ្យមានប្រសិទ្ធភាព។
2. នាំចូល textures ដែលអ្នកចង់ស្ទ្រីមជាមួយកម្មវិធីនាំចូល **Texture2D Streamed** ដូចដែលបានពិពណ៌នាខាងក្រោម។

Textures ដែលមិនត្រូវបាននាំចូលជា streamed textures មានឥរិយាបថដូចមុន៖ ពួកវានៅក្នុង VRAM។ Streaming អាចត្រូវបានដាក់ឱ្យប្រើប្រាស់បន្តិចម្តងៗ ដោយចាប់ផ្តើមពី textures ធំបំផុតនៅក្នុងគម្រោង។

ការនាំចូល streamed textures
---------------------------

ជ្រើសរើសរូបភាពមួយ ឬច្រើននៅក្នុង :ui:`FileSystem` dock បើក :ui:`Import` dock ហើយកំណត់ **Importer** ទៅជា **Texture2D Streamed** បន្ទាប់មកចុច :button:`Reimport`។ រូបភាពត្រូវបាននាំចូលទៅជាទម្រង់ ``.stex`` របស់ Godot ដែលរក្សាទុកកម្រិត mipmap នីមួយៗដើម្បីឱ្យកម្រិតនីមួយៗអាចអានបានតាមតម្រូវការ ហើយការផ្ទុកពួកវាបង្កើត :ref:`class_StreamedTexture2D` ជំនួសឱ្យ :ref:`class_CompressedTexture2D`។

.. figure:: img/texture_streaming_import_dock.webp
   :align: center
   :alt: ជម្រើសនាំចូលដែលបង្ហាញបន្ទាប់ពីកំណត់កម្មវិធីនាំចូលទៅជា Texture2D Streamed

   ជម្រើសនាំចូលដែលបង្ហាញបន្ទាប់ពីកំណត់កម្មវិធីនាំចូលទៅជា Texture2D Streamed

ជម្រើសបង្ហាប់ (**High Quality**, **HDR Compression**, **Normal Map**, **Channel Pack**) និងជម្រើស roughness មានឥរិយាបថដូចគ្នានឹងនៅក្នុងកម្មវិធីនាំចូល Texture2D ធម្មតា។ ការកំណត់គម្រោងមួយក្នុងចំណោម :ref:`Import S3TC BPTC <class_ProjectSettings_property_rendering/textures/vram_compression/import_s3tc_bptc>` ឬ :ref:`Import ETC2 ASTC <class_ProjectSettings_property_rendering/textures/vram_compression/import_etc2_astc>` គួរតែត្រូវបានបើកដំណើរការ។

ជម្រើសពីរគឺជាក់លាក់សម្រាប់ streaming៖ **Streaming > Min LOD Override** និង **Streaming > Max LOD Override** ជំនួសដែនកំណត់ LOD ទូទាំងគម្រោងសម្រាប់តែ texture នេះប៉ុណ្ណោះ។ **Settings** (លំនាំដើម) បន្តប្រើការកំណត់គម្រោង; បើមិនដូច្នោះទេ សូមជ្រើសរើសកម្រិត LOD ច្បាស់លាស់។ ប្រើវាសម្រាប់ textures ដែលត្រូវការច្បាស់ជាងលំនាំដើមរបស់គម្រោង (hero asset ដែលមើលពីជិត) ឬដែលមិនចាំបាច់ច្បាស់ (ground texture ធំដែលមើលឃើញតែពីចម្ងាយ)។

ដែនកំណត់ទាំងពីរដូចគ្នានេះក៏ត្រូវបានបង្ហាញនៅលើធនធានដែលបានផ្ទុកជា :ref:`StreamedTexture2D.min_lod_override <class_StreamedTexture2D_property_min_lod_override>` និង :ref:`StreamedTexture2D.max_lod_override <class_StreamedTexture2D_property_max_lod_override>` ដែលអាចត្រូវបានផ្លាស់ប្តូរពីស្គ្រីប។

ឯកសារ DDS និង KTX បច្ចុប្បន្នមិនអាចនាំចូលជា streamed textures បានទេ។

.. note::

    មានតែ 2D textures ប៉ុណ្ណោះដែលអាចស្ទ្រីមបាន។ Texture arrays, cubemaps និង 3D textures (:ref:`class_ResourceImporterLayeredTexture`) មិនមែនជាផ្នែកនៃប្រព័ន្ធ streaming ទេ។

ការកំណត់គម្រោង (Project settings)
----------------------------------

ការកំណត់ទាំងអស់ស្ថិតនៅក្រោម **Rendering > Textures > Streaming** ហើយអាចមើលឃើញនៅពេលបើកការកំណត់កម្រិតខ្ពស់៖

- :ref:`Enabled <class_ProjectSettings_property_rendering/textures/streaming/enabled>`
  (លំនាំដើម ``false``)៖ បិទបើកមុខងារសកល។ តម្រូវឱ្យចាប់ផ្តើមឡើងវិញនៅពេលផ្លាស់ប្តូរ។
- :ref:`Min LOD <class_ProjectSettings_property_rendering/textures/streaming/min_lod>`
  (លំនាំដើម ``0``)៖ គុណភាពល្អបំផុតដែល streamed texture ណាមួយអាចឈានដល់។
- :ref:`Max LOD <class_ProjectSettings_property_rendering/textures/streaming/max_lod>`
  (លំនាំដើម ``3``)៖ គុណភាពអន់បំផុតដែល streamed texture អាចធ្លាក់ចុះទៅ និងជាកម្រិតដែល textures ត្រូវបានផ្ទុកជាលើកដំបូង។
- :ref:`Memory Budget Enabled <class_ProjectSettings_property_rendering/textures/streaming/memory_budget_enabled>`
  (លំនាំដើម ``false``)៖ បើកដំណើរការការកំណត់ថវិកា video RAM ខាងក្រោម។
- :ref:`Memory Budget Mb <class_ProjectSettings_property_rendering/textures/streaming/memory_budget_mb>`
  (លំនាំដើម ``512``)៖ ថវិកា video RAM សម្រាប់ streamed textures ទាំងអស់រួមគ្នា គិតជា MB។
- :ref:`Max Ops Per Second <class_ProjectSettings_property_rendering/textures/streaming/max_ops_per_second>`
  (លំនាំដើម ``200``)៖ កម្រិតល្បឿនលើប្រតិបត្តិការ mipmap។ តម្លៃខ្ពស់ជាងសម្របខ្លួនបានលឿនជាង ប៉ុន្តែធ្វើការងារ I/O និង texture ច្រើនជាងក្នុងមួយស៊ុម។
- :ref:`Inactivity Decay Rate Ms <class_ProjectSettings_property_rendering/textures/streaming/inactivity_decay_rate_ms>`
  (លំនាំដើម ``5000``)៖ ពេលវេលាក្នុងមួយកម្រិត LOD នៃការធ្លាក់ចុះគុណភាពសម្រាប់ textures ដែលឈប់ត្រូវបានស្នើសុំ។

ថវិកាអង្គចងចាំ (The memory budget)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលថវិកាអង្គចងចាំត្រូវបានកំណត់ និងបើកដំណើរការ ប្រព័ន្ធ streaming នឹងមិនគ្រាន់តែផ្តល់ឱ្យ texture នីមួយៗនូវគុណភាពបង្ហាញដែលវាបានស្នើសុំប៉ុណ្ណោះទេ។ ប្រសិនបើសរុបលើសពីថវិកា វាចាប់ផ្តើមកាត់បន្ថយ textures រហូតដល់សរុបសមល្មម ដោយផ្តល់អាទិភាពតាមលំដាប់លំដោយ ចំពោះ textures ដែលបច្ចុប្បន្នមានគុណភាពបង្ហាញ *ច្រើនជាង* អ្វីដែលពួកវាបានស្នើសុំ, textures ដែលមិនត្រូវបានស្នើសុំយូរបំផុត និង textures ដែលនឹងដោះលែងអង្គចងចាំច្រើនបំផុត។

ថវិកានេះគ្របដណ្តប់តែ streamed textures ប៉ុណ្ណោះ។ Render targets, meshes, shadow atlases និង textures ដែលមិនស្ទ្រីមមិនត្រូវបានរាប់បញ្ចូលទេ ដូច្នេះថវិកាត្រូវតែកំណត់ឱ្យទាបជាង VRAM សរុបដែលអ្នករំពឹងថានឹងមាន។

ថវិកាមិនត្រូវបានតម្រូវជាដាច់ខាតទេ។ ដោយគ្មានថវិកា texture នីមួយៗគ្រាន់តែទទួលបានអ្វីដែលមតិកែលម្អស្នើសុំនៅក្នុងជួរ LOD របស់វា ដែលជៀសវាងការរក្សាទុក mipmaps គុណភាពបង្ហាញពេញសម្រាប់ផ្ទៃឆ្ងាយ ឬក្រៅអេក្រង់រួចទៅហើយ។

ការកែសម្រួល streaming នៅក្នុងកម្មវិធីកែសម្រួល
----------------------------------------------

នៅពេលបើកដំណើរការ streaming របារឧបករណ៍ viewport 3D បើកដំណើរការប៊ូតុង :button:`Textures`។ វាបើកផ្ទាំងមួយដែលមានការកំណត់គុណភាពជាមុន (**Very Low** ដល់ **Max**), គ្រាប់រំកិលសម្រាប់ **Min LOD** និង **Max LOD** និងប្រអប់ធីក **Limit Maximum Texture Memory Budget** ជាមួយគ្រាប់រំកិលថវិកា។

.. figure:: img/texture_streaming_editor_panel.webp
   :align: center
   :alt: ផ្ទាំង Textures នៅក្នុងរបារឧបករណ៍ viewport 3D

   ផ្ទាំង Textures នៅក្នុងរបារឧបករណ៍ viewport 3D។

ការផ្លាស់ប្តូរត្រូវបានអនុវត្តភ្លាមៗជាការបដិសេធពេលដំណើរការ (runtime overrides) ដូច្នេះអ្នកអាចមើលឃើញផលប៉ះពាល់របស់ពួកវានៅក្នុង viewport។ នេះផ្តល់មធ្យោបាយដ៏ល្អដើម្បីស្វែងរកជួរ LOD និងថវិកាដែលគម្រោងរបស់អ្នកអាចដំណើរការបាន។ ចុច :button:`Save to Project Settings` ដើម្បីរក្សាទុកតម្លៃបច្ចុប្បន្នទៅក្នុង project settings។

ការគ្រប់គ្រង streaming នៅពេលដំណើរការ
-------------------------------------

singleton :ref:`class_TextureStreaming` បង្ហាញជម្រើសដូចគ្នាទៅកាន់ស្គ្រីប ដែលអាចត្រូវបានប្រើដើម្បីអនុវត្តជម្រើសគុណភាពក្រាហ្វិកនៅក្នុងហ្គេមរបស់អ្នក៖

.. tabs::
 .. code-tab:: gdscript

    # Cap texture quality: no texture is loaded above 1/4 of its resolution.
    TextureStreaming.min_lod_override = 2
    # Never let textures drop below 1/32 resolution.
    TextureStreaming.max_lod_override = 5
    # Limit streamed textures to 256 MB of VRAM.
    TextureStreaming.memory_budget_mb_override = 256

ការបដិសេធទាំងនេះមានអាទិភាពលើ project settings។ ការកំណត់ការបដិសេធ LOD លើសពី ``13`` ឬការបដិសេធថវិកាទៅ ``2**32 - 1`` នឹងសម្អាតការបដិសេធ ហើយត្រឡប់ទៅការកំណត់គម្រោងវិញ។

ការលាក់ streaming អំឡុងពេលអេក្រង់ផ្ទុក (loading screens)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Streaming ឆ្លើយតបទៅនឹងអ្វីដែលត្រូវបានបង្ហាញរួចហើយ ដូច្នេះភ្លាមៗបន្ទាប់ពីការផ្ទុកឈុត ឬការ teleport នៅក្នុងឈុត textures នៅតែស្ថិតក្នុងគុណភាពបង្ហាញទាប ហើយកើនឡើងគុណភាពនៅក្នុងស៊ុមបន្ទាប់។ ដើម្បីកាត់បន្ថយការរំខានរូបភាព អ្នកអាចហៅ :ref:`flush_texture_streaming() <class_TextureStreaming_method_flush_texture_streaming>` ដើម្បីបញ្ចប់ការងារ streaming ដែលកំពុងរង់ចាំទាំងអស់ភ្លាមៗ ដោយព្រងើយកន្តើយនឹងការកម្រិតល្បឿនណាមួយ។ បន្ទាប់មក វាបញ្ចេញ :ref:`flush_completed <class_TextureStreaming_signal_flush_completed>` នៅពេលដែល texture នីមួយៗបានឈានដល់គុណភាពបង្ហាញគោលដៅរបស់វា។

.. tabs::
 .. code-tab:: gdscript

    func _ready() -> void:
        TextureStreaming.flush_completed.connect(_on_streaming_flushed)

    func finish_level_load() -> void:
        # Keep the loading screen visible until textures are resident.
        TextureStreaming.flush_texture_streaming()

    func _on_streaming_flushed() -> void:
        loading_screen.hide()

ការត្រួតពិនិត្យការប្រើប្រាស់ VRAM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:ref:`TextureStreaming.get_memory_budget_bytes_used() <class_TextureStreaming_method_get_memory_budget_bytes_used>` ត្រឡប់ថាតើ streamed textures បច្ចុប្បន្នប្រើប្រាស់ VRAM ប៉ុន្មាន។ តម្លៃដូចគ្នានេះមានជាម៉ូនីទ័រ ``video/streaming_texture_mem_used`` នៅក្នុងផ្ទាំង **Debugger > Monitors** របស់កម្មវិធីកែសម្រួល និងតាមរយៈ :ref:`Performance.get_monitor() <class_Performance_method_get_monitor>` ជាមួយ :ref:`Performance.RENDER_STREAMING_TEXTURE_MEM_USED <class_Performance_constant_RENDER_STREAMING_TEXTURE_MEM_USED>`។

Custom shaders
--------------

មតិកែលម្អត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិសម្រាប់ spatial shaders ដែលប្រើ ``UV`` ដែលគ្របដណ្តប់ :ref:`class_BaseMaterial3D` និង custom shaders ភាគច្រើន។ កម្រិតដែលបានស្នើសុំសម្រាប់ភីកសែលនីមួយៗគឺផ្អែកលើរបៀបដែល ``UV`` ផ្លាស់ប្តូរយ៉ាងលឿនរវាងភីកសែលជិតខាង។

Shaders ដែលសំណាក (sample) streamed textures តាមវិធីផ្សេងទៀត (ដូចជា world-space ឬ triplanar projection) មិនបង្កើតមតិកែលម្អទេ; textures នឹងធ្លាក់ចុះទៅ **Max LOD**។ ដើម្បីជៀសវាងបញ្ហានេះ shaders ទាំងនេះអាចសរសេរកម្រិតដែលពួកវាត្រូវការទៅ ``STREAMING_LOD`` នៅក្នុង ``fragment()`` ជំនួសវិញ។ នៅពេល shader សរសេរ ``STREAMING_LOD`` នោះ ``UV`` លែងត្រូវបានប្រើសម្រាប់មតិកែលម្អរបស់វាទៀតហើយ។

ការជ្រើសរើសកម្រិត
~~~~~~~~~~~~~~~~~

``STREAMING_LOD`` គឺជាកម្រិត LOD សម្រាប់ texture 4096×4096។ textures តូចជាងដកមួយកម្រិតរាល់ពេលដែលទំហំរបស់វាថយចុះពាក់កណ្តាល; ឧទាហរណ៍ តម្លៃ ``3.0`` ផ្ទុកកម្រិត 2 នៃ texture 2048×2048។ តម្លៃត្រូវបានកម្រិតចន្លោះ ``-32.0`` និង ``32.0``។

material មួយរាយការណ៍កម្រិតមួយសម្រាប់ streamed textures ទាំងអស់របស់វា ដូច្នេះ textures ទាំងនោះគួរតែចែករំលែកមាត្រដ្ឋាន UV ដូចគ្នា។ កម្រិតគុណភាពខ្ពស់បំផុតដែលសរសេរដោយភីកសែលណាមួយត្រូវបានប្រើ ហើយភីកសែលដែលមិនសរសេរ ``STREAMING_LOD`` ត្រូវបានព្រងើយកន្តើយ។

ដើម្បីគណនាកម្រិតពីកូអរដោនេផ្សេងទៀតតាមរបៀបដូចគ្នាដែលប្រព័ន្ធ streaming ធ្វើសម្រាប់ ``UV`` សូមយក screen-space derivatives នៃកូអរដោនេទាំងនោះ៖

.. code-block:: glsl

    shader_type spatial;

    uniform sampler2D albedo_texture;
    uniform float scale = 0.25;

    void fragment() {
        vec2 world_uv = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xz * scale;
        ALBEDO = texture(albedo_texture, world_uv).rgb;

        vec2 uv_ddx = dFdx(world_uv);
        vec2 uv_ddy = dFdy(world_uv);
        float px_sq = dot(uv_ddx, uv_ddx);
        float py_sq = dot(uv_ddy, uv_ddy);
        // Use the shorter axis, limited to 16× anisotropy, like the streaming
        // system does for UV. 0.5 * log2() of a squared length is log2() of the length,
        // and 12.0 converts it to levels of the 4096×4096 reference texture.
        STREAMING_LOD = 0.5 * log2(max(min(px_sq, py_sq), max(px_sq, py_sq) / 256.0)) + 12.0;
    }

ដែនកំណត់ (Limitations)
-----------------------

- Streaming តម្រូវឱ្យមានកម្មវិធីបង្ហាញរូបភាព Forward+ ឬ Mobile។ កម្មវិធីបង្ហាញរូបភាព Compatibility ព្រងើយកន្តើយនឹងវា។
- មតិកែលម្អមកពីការបង្ហាញរូបភាព 3D (spatial) ប៉ុណ្ណោះ។ streamed texture ដែលប្រើផ្តាច់មុខនៅក្នុង 2D, ក្នុង UI ឬនៅក្នុង shader ដែលមិនបង្កើតមតិកែលម្អ មិនទទួលបានសំណើទេ ហើយដូច្នេះស្ថិតនៅ **Max LOD**។ សូមប្រើកម្មវិធីនាំចូល Texture2D ធម្មតាសម្រាប់ textures ទាំងនោះ។
- Depth-only passes (shadow maps, depth prepass) មិនរួមចំណែកមតិកែលម្អទេ។
- មតិកែលម្អគឺតាម material មិនមែនតាម texture ទេ ដូច្នេះ textures ដែលប្រើដោយ material ដូចគ្នាជាមួយមាត្រដ្ឋាន UV ខុសគ្នាខ្លាំង ទាំងអស់អនុវត្តតាមការសម្រេចចិត្តដូចគ្នា។
- texture តែងតែរាយការណ៍វិមាត្រពេញលេញរបស់វា (:ref:`Texture2D.get_width() <class_Texture2D_method_get_width>` និង :ref:`Texture2D.get_height() <class_Texture2D_method_get_height>`) សូម្បីតែនៅពេលដែល mipmap ទាបជាងកំពុងស្ថិតក្នុងអង្គចងចាំក៏ដោយ ហើយ :ref:`Texture2D.get_image() <class_Texture2D_method_get_image>` តែងតែអានរូបភាពគុណភាពបង្ហាញពេញពីថាស (disk)។
- នៅក្នុង shaders, streamed textures មានតែ mipmaps ដែលបានផ្ទុកបច្ចុប្បន្នប៉ុណ្ណោះ៖ ``textureSize()`` ត្រឡប់ទំហំដែលបានផ្ទុក ហើយកម្រិតដែលបានបញ្ជូនទៅ ``textureLod()`` រាប់ពី mipmap ល្អិតបំផុតដែលបានផ្ទុក។ តម្លៃត្រឡប់នៃអនុគមន៍ទាំងពីរនឹងផ្លាស់ប្តូរនៅពេលកម្រិត LOD របស់ texture ផ្លាស់ប្តូរ។
- Streaming អានពីឯកសារ ``.stex`` ដែលបាននាំចូលអំឡុងពេលលេងហ្គេម ដូច្នេះវាដោះដូរ VRAM សម្រាប់ disk I/O។ នៅលើឧបករណ៍ផ្ទុកដែលមានភាពយឺតយ៉ាវខ្ពស់ (ដូចជា hard drives មេកានិច) សូមរំពឹងថា textures នឹងចំណាយពេលយូរជាងមុនដើម្បីច្បាស់។

.. seealso::

    :ref:`doc_importing_images` គ្របដណ្តប់លំហូរការងារនាំចូល texture ធម្មតាដែលមិនស្ទ្រីម និងជម្រើសបង្ហាប់យ៉ាងលម្អិតបន្ថែមទៀត។
