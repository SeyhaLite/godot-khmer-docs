.. _doc_internal_rendering_architecture:

ស្ថាបត្យកម្ម Rendering ខាងក្នុង
===============================

ទំព័រនេះគឺជាទិដ្ឋភាពទូទៅកម្រិតខ្ពស់នៃការរចនា renderer ខាងក្នុងរបស់ Godot 4។
វាមិនអនុវត្តចំពោះកំណែ Godot មុនៗទេ។

គោលដៅនៃទំព័រនេះគឺដើម្បីចងក្រងជាឯកសារអំពីការសម្រេចចិត្តរចនាដែលត្រូវបានធ្វើឡើងដើម្បីឱ្យសមស្របបំផុតទៅនឹង
`ទស្សនវិជ្ជារចនារបស់ Godot <https://contributing.godotengine.org/en/latest/development/engine/best_practices.html>`__
ខណៈពេលដែលផ្តល់នូវចំណុចចាប់ផ្តើមសម្រាប់អ្នករួមចំណែកផ្នែក rendering ថ្មីៗ។

ប្រសិនបើអ្នកមានសំណួរអំពីផ្នែកខាងក្នុងនៃ rendering ដែលមិនត្រូវបានឆ្លើយនៅទីនេះ សូមកុំស្ទាក់ស្ទើរក្នុងការសួរនៅក្នុងឆានែល ``#rendering`` នៃ
`Godot Contributors Chat <https://chat.godotengine.org/channel/rendering>`__។

.. note::

    ប្រសិនបើអ្នកមានការលំបាកក្នុងការយល់អំពីគោលគំនិតនៅលើទំព័រនេះ វាត្រូវបានណែនាំឱ្យសិក្សាមេរៀន OpenGL ដូចជា
    `LearnOpenGL <https://learnopengl.com/>`__។

    API កម្រិតទាបទំនើបៗ (Vulkan/Direct3D 12/Metal) ទាមទារចំណេះដឹងកម្រិតមធ្យមអំពី API កម្រិតខ្ពស់ជាង (OpenGL/Direct3D 11) ដើម្បីប្រើប្រាស់ប្រកបដោយប្រសិទ្ធភាព។ ជាសំណាងល្អ អ្នករួមចំណែកកម្រនឹងត្រូវធ្វើការដោយផ្ទាល់ជាមួយ API កម្រិតទាបណាស់។ Renderers របស់ Godot ត្រូវបានបង្កើតឡើងទាំងស្រុងនៅលើ OpenGL និង RenderingDevice ដែលជាស្រទាប់អរូបី (abstraction) របស់យើងលើ Vulkan/Direct3D 12/Metal។

.. _doc_internal_rendering_architecture_methods:

វិធីសាស្ត្រ Rendering
---------------------

Forward+
~~~~~~~~

នេះគឺជា forward renderer ដែលប្រើវិធីសាស្ត្រ *clustered* សម្រាប់ពន្លឺ។

Clustered lighting ប្រើ compute shader ដើម្បីដាក់ពន្លឺជាក្រុមទៅក្នុងក្រឡាចត្រង្គដែលតម្រឹមតាម 3D frustum។ បន្ទាប់មក នៅពេល render ភីកសែលអាចរកមើលថាតើពន្លឺណាខ្លះដែលប៉ះពាល់ដល់ក្រឡាដែលពួកវាស្ថិតនៅ ហើយដំណើរការការគណនាពន្លឺសម្រាប់តែពន្លឺដែលអាចប៉ះពាល់ដល់ភីកសែលនោះប៉ុណ្ណោះ។

វិធីសាស្ត្រនេះអាចបង្កើនល្បឿនដំណើរការ rendering យ៉ាងខ្លាំងនៅលើផ្នែករឹងកុំព្យូទ័រលើតុ ប៉ុន្តែមានប្រសិទ្ធភាពតិចជាងគួរឱ្យកត់សម្គាល់នៅលើទូរស័ព្ទចល័ត។

Mobile
~~~~~~

នេះគឺជា forward renderer ដែលប្រើវិធីសាស្ត្រ single-pass ប្រពៃណីសម្រាប់ពន្លឺ។
នៅខាងក្នុង វាត្រូវបានគេហៅថា **Forward Mobile**។

វាត្រូវបានបម្រុងទុកសម្រាប់វេទិកាទូរស័ព្ទចល័ត ប៉ុន្តែក៏អាចដំណើរការលើវេទិកាកុំព្យូទ័រលើតុផងដែរ។ វិធីសាស្ត្រ rendering នេះត្រូវបានបង្កើនប្រសិទ្ធភាពដើម្បីដំណើរការបានល្អនៅលើ GPU ទូរស័ព្ទចល័ត។ GPU ទូរស័ព្ទចល័តមានស្ថាបត្យកម្មខុសគ្នាខ្លាំងបើធៀបនឹង GPU កុំព្យូទ័រលើតុ ដោយសារដែនកំណត់ពិសេសរបស់វាជុំវិញការប្រើប្រាស់ថ្ម កំដៅ និងដែនកំណត់ bandwidth សរុបនៃការអាន និងសរសេរទិន្នន័យ។ Compute shaders ក៏មានការគាំទ្រមានកម្រិតខ្លាំង ឬមិនត្រូវបានគាំទ្រទាល់តែសោះ។ ជាលទ្ធផល mobile renderer ប្រើប្រាស់តែ raster-based shaders (fragment/vertex) សុទ្ធសាធ។

មិនដូច GPU កុំព្យូទ័រលើតុទេ GPU ទូរស័ព្ទចល័តធ្វើ *tile-based rendering*។ ជំនួសឱ្យការ render រូបភាពទាំងមូលជាឯកតាតែមួយ រូបភាពត្រូវបានបែងចែកជាក្រឡា (tiles) តូចៗដែលសមនឹងអង្គចងចាំខាងក្នុងដែលលឿនជាងរបស់ GPU ទូរស័ព្ទចល័ត។ ក្រឡានីមួយៗត្រូវបាន render ហើយបន្ទាប់មកសរសេរចេញទៅកាន់ texture គោលដៅ។ ទាំងអស់នេះកើតឡើងដោយស្វ័យប្រវត្តិនៅលើ graphics driver។

បញ្ហាគឺថា វាបង្កើតជាការកកស្ទះ (bottlenecks) នៅក្នុងវិធីសាស្ត្រប្រពៃណីរបស់យើង។ សម្រាប់ការ render លើកុំព្យូទ័រលើតុ យើង render រូបធរណីមាត្រស្រអាប់ (opaque geometry) ទាំងអស់ បន្ទាប់មកគ្រប់គ្រងផ្ទៃខាងក្រោយ បន្ទាប់មករូបធរណីមាត្រថ្លា (transparent geometry) បន្ទាប់មក post-processing។ ដំណាក់កាល (pass) នីមួយៗនឹងត្រូវអានលទ្ធផលបច្ចុប្បន្នទៅក្នុងអង្គចងចាំក្រឡា ធ្វើប្រតិបត្តិការរបស់វា ហើយបន្ទាប់មកសរសេរវាចេញម្តងទៀត។ បន្ទាប់មកយើងរង់ចាំឱ្យក្រឡាទាំងអស់បញ្ចប់ មុនពេលបន្តទៅដំណាក់កាលបន្ទាប់។

ការផ្លាស់ប្តូរសំខាន់ដំបូងនៅក្នុង mobile renderer គឺថា mobile renderer មិនប្រើទម្រង់ texture RGBA16F ដែល desktop (Forward+) renderer ប្រើនោះទេ។
ជំនួសវិញ វាប្រើទម្រង់ texture R10G10B10A2 UNORM លុះត្រាតែការកំណត់គម្រោង
:ref:`rendering/viewport/hdr_2d<class_ProjectSettings_property_rendering/viewport/hdr_2d>`
ត្រូវបានបើក។ វិធីនេះកាត់បន្ថយ bandwidth ដែលត្រូវការពាក់កណ្តាល និងមានការកែលម្អបន្ថែមទៀត ដោយសារផ្នែករឹងទូរស័ព្ទចល័តជាញឹកញាប់បង្កើនប្រសិទ្ធភាពបន្ថែមសម្រាប់ទម្រង់ 32-bit។
គុណវិបត្តិគឺថា តាមលំនាំដើម mobile renderer មានសមត្ថភាព HDR មានកម្រិត ដោយសារភាពជាក់លាក់ និងតម្លៃអតិបរមាដែលត្រូវបានកាត់បន្ថយនៅក្នុងទិន្នន័យពណ៌។

នៅពេលដែលការកំណត់គម្រោង :ref:`rendering/viewport/hdr_2d <class_ProjectSettings_property_rendering/viewport/hdr_2d>` ត្រូវបានបើក mobile renderer ប្រើ RGBA16F renderers ដូចគ្នានឹង Forward+ ដែរ។
វាអនុញ្ញាតឱ្យមានការគាំទ្រ HDR ពេញលេញ ប៉ុន្តែក៏បង្កើនការប្រើប្រាស់ bandwidth និងអាចកាត់បន្ថយដំណើរការលើ GPU ទូរស័ព្ទចល័ត ឬ integrated graphics។

ការផ្លាស់ប្តូរសំខាន់ទីពីរគឺការប្រើប្រាស់ sub-passes នៅពេលណាដែលអាចធ្វើទៅបាន។
Sub-passes អនុញ្ញាតឱ្យយើងអនុវត្តជំហាន rendering ពីដើមដល់ចប់ក្នុងមួយក្រឡា ដោយជួយសន្សំសំចៃលើបន្ទុកដែលកើតឡើងពីការអានពី និងការសរសេរទៅកាន់ក្រឡារវាងដំណាក់កាល rendering នីមួយៗ។ លទ្ធភាពក្នុងការប្រើប្រាស់ sub-passes ត្រូវបានកំណត់ដោយអសមត្ថភាពក្នុងការអានភីកសែលជិតខាង ដោយសារយើងត្រូវបានកំណត់ឱ្យធ្វើការនៅក្នុងក្រឡាតែមួយប៉ុណ្ណោះ។

ដែនកំណត់នៃ subpasses នេះបណ្តាលឱ្យមិនអាចអនុវត្តមុខងារដូចជា glow និង depth of field ប្រកបដោយប្រសិទ្ធភាពបានទេ។ ស្រដៀងគ្នានេះដែរ ប្រសិនបើមានតម្រូវការក្នុងការអានពី screen texture ឬ depth texture យើងត្រូវសរសេរចេញនូវលទ្ធផល rendering ទាំងស្រុង ដែលកំណត់លទ្ធភាពរបស់យើងក្នុងការប្រើប្រាស់ sub-passes។ នៅពេលដែលមុខងារបែបនេះត្រូវបានបើក ការលាយបញ្ចូលគ្នារវាង sub-passes និង passes ធម្មតាត្រូវបានប្រើ ហើយមុខងារទាំងនេះបណ្តាលឱ្យមានការធ្លាក់ចុះដំណើរការគួរឱ្យកត់សម្គាល់។

នៅលើវេទិកាកុំព្យូទ័រលើតុ ការប្រើប្រាស់ sub-passes នឹងមិនមានផលប៉ះពាល់ដល់ដំណើរការទេ។ ទោះយ៉ាងណាក៏ដោយ វិធីសាស្ត្រ rendering នេះនៅតែអាចដំណើរការបានល្អជាង Forward+ នៅក្នុងឈុតសាមញ្ញៗ ដោយសារភាពស្មុគស្មាញទាបជាង និងការប្រើប្រាស់ bandwidth ទាបជាងរបស់វា។ នេះគួរឱ្យកត់សម្គាល់ជាពិសេសនៅលើ GPU កម្រិតទាប integrated graphics ឬនៅក្នុងកម្មវិធី VR។

ដោយសារការផ្តោតលើកម្រិតទាបរបស់វា វិធីសាស្ត្រ rendering នេះមិនផ្តល់នូវមុខងារ rendering កម្រិតខ្ពស់ដូចជា SDFGI និង :ref:`doc_volumetric_fog` ទេ។ បែបផែន post-processing ជាច្រើនក៏មិនមានដែរ។

.. _doc_internal_rendering_architecture_compatibility:

Compatibility
~~~~~~~~~~~~~

.. note::

    នេះគឺជាវិធីសាស្ត្រ rendering តែមួយគត់ដែលអាចប្រើបាននៅពេលប្រើ OpenGL driver។
    វិធីសាស្ត្រ rendering នេះមិនអាចប្រើបាននៅពេលប្រើ Vulkan, Direct3D 12 ឬ Metal ទេ។

នេះគឺជា forward renderer ប្រពៃណី (non-clustered)។ នៅខាងក្នុង វាត្រូវបានគេហៅថា **GL Compatibility**។ វាត្រូវបានបម្រុងទុកសម្រាប់ GPU ចាស់ៗដែលមិនមានការគាំទ្រ Vulkan ប៉ុន្តែនៅតែដំណើរការយ៉ាងមានប្រសិទ្ធភាពលើផ្នែករឹងថ្មីៗ។ ជាពិសេស វាត្រូវបានបង្កើនប្រសិទ្ធភាពសម្រាប់ឧបករណ៍ចល័តចាស់ៗ និងកម្រិតទាប។ ទោះជាយ៉ាងណាក៏ដោយ ការបង្កើនប្រសិទ្ធភាពជាច្រើនត្រូវបានបន្តប្រើ ដែលធ្វើឱ្យវាក្លាយជាជម្រើសដ៏ល្អសម្រាប់កុំព្យូទ័រលើតុចាស់ៗ និងកម្រិតទាបផងដែរ។

ដូច Mobile renderer ដែរ Compatibility renderer ប្រើ R10G10B10A2 UNORM texture សម្រាប់ 3D rendering។ មិនដូច mobile renderer ទេ ពណ៌ត្រូវបាន tonemapped និងរក្សាទុកក្នុងទម្រង់ sRGB ដូច្នេះគ្មានការគាំទ្រ HDR ទេ។ វិធីនេះជៀសវាងតម្រូវការសម្រាប់ tonemapping pass និងអនុញ្ញាតឱ្យយើងប្រើ texture ប៊ីតទាបជាងដោយគ្មាន banding គួរឱ្យកត់សម្គាល់។

Compatibility renderer ប្រើវិធីសាស្ត្រ forward single-pass ប្រពៃណីដើម្បីគូរវត្ថុដែលមានពន្លឺ ប៉ុន្តែវាប្រើវិធីសាស្ត្រ multi-pass ដើម្បីគូរពន្លឺដែលមានស្រមោល។ ជាពិសេស នៅក្នុង pass ដំបូង វាអាចគូរពន្លឺច្រើនដោយគ្មានស្រមោល និង DirectionalLight3D រហូតដល់មួយដែលមានស្រមោល។ នៅក្នុង pass បន្តបន្ទាប់នីមួយៗ វាអាចគូរ OmniLight3D រហូតដល់មួយ SpotLight3D មួយ និង DirectionalLight3D មួយដែលមានស្រមោល។ ពន្លឺដែលមានស្រមោលនឹងប៉ះពាល់ដល់ឈុតខុសពីពន្លឺដែលគ្មានស្រមោល ដោយសារពន្លឺត្រូវបានលាយបញ្ចូលគ្នានៅក្នុងលំហ sRGB ជំនួសឱ្យលំហលីនេអ៊ែរ។ ភាពខុសគ្នានៃពន្លឺនេះនឹងប៉ះពាល់ដល់របៀបដែលឈុតមើលទៅ ហើយត្រូវចងចាំនៅពេលរចនាឈុតសម្រាប់ Compatibility renderer។

ដោយសារការផ្តោតលើកម្រិតទាបរបស់វា វិធីសាស្ត្រ rendering នេះមិនផ្តល់នូវមុខងារ rendering កម្រិតខ្ពស់ទេ (តិចជាង Mobile ទៅទៀត)។ បែបផែន post-processing ភាគច្រើនមិនមានទេ។

ហេតុអ្វីមិនប្រើ deferred rendering?
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Forward rendering ជាទូទៅផ្តល់នូវតុល្យភាពប្រសើរជាងរវាងដំណើរការ និងភាពបត់បែន ជាពិសេសនៅពេលប្រើវិធីសាស្ត្រ clustered សម្រាប់ពន្លឺ។ ខណៈពេលដែល deferred rendering អាចលឿនជាងក្នុងករណីខ្លះ វាក៏មិនសូវបត់បែនដែរ និងតម្រូវឱ្យប្រើវិធីសាស្ត្រកែច្នៃ (hacks) ដើម្បីអាចប្រើ MSAA បាន។ ដោយសារហ្គេមដែលមានរចនាប័ទ្មសិល្បៈមិនសូវប្រាកដនិយមអាចទទួលបានអត្ថប្រយោជន៍ច្រើនពី MSAA យើងបានជ្រើសរើសប្រើ forward rendering សម្រាប់ Godot 4 (ដូច Godot 3 ដែរ)។

ទោះជាយ៉ាងណាក៏ដោយ ផ្នែកខ្លះនៃ forward renderer *ត្រូវបាន* អនុវត្តជាមួយវិធីសាស្ត្រ deferred ដើម្បីអនុញ្ញាតឱ្យមានការបង្កើនប្រសិទ្ធភាពមួយចំនួននៅពេលដែលអាចធ្វើទៅបាន។ នេះអនុវត្តចំពោះ VoxelGI និង SDFGI ជាពិសេស។

Clustered deferred renderer អាចនឹងត្រូវបានអភិវឌ្ឍនាពេលអនាគត។ Renderer នេះអាចត្រូវបានប្រើក្នុងស្ថានភាពដែលដំណើរការត្រូវបានផ្តល់អាទិភាពជាងភាពបត់បែន។

Rendering drivers
-----------------

Godot 4 គាំទ្រ graphics APIs ដូចខាងក្រោម៖

Vulkan
~~~~~~

នេះគឺជា driver ចម្បងនៅក្នុង Godot 4 ដោយការផ្តោតអារម្មណ៍លើការអភិវឌ្ឍន៍ភាគច្រើនឆ្ពោះទៅរក driver នេះ។

Vulkan 1.0 ត្រូវបានទាមទារជាមូលដ្ឋាន ជាមួយនឹងមុខងារ Vulkan 1.1 និង 1.2 ជាជម្រើសដែលត្រូវបានប្រើនៅពេលមាន។ `volk <https://github.com/zeux/volk>`__ ត្រូវបានប្រើជា Vulkan loader និង
`Vulkan Memory Allocator <https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator>`__
ត្រូវបានប្រើសម្រាប់ការគ្រប់គ្រងអង្គចងចាំ។

ទាំង Forward+ និង Mobile
:ref:`doc_internal_rendering_architecture_methods` ត្រូវបានគាំទ្រនៅពេលប្រើ Vulkan driver។

**ការបង្កើតបរិបទ Vulkan៖**

- `drivers/vulkan/rendering_context_driver_vulkan.cpp <https://github.com/godotengine/godot/blob/4.6/drivers/vulkan/rendering_context_driver_vulkan.cpp>`__

**ការបង្កើតបរិបទ Direct3D 12៖**

- `drivers/d3d12/rendering_context_driver_d3d12.cpp <https://github.com/godotengine/godot/blob/4.6/drivers/d3d12/rendering_context_driver_d3d12.cpp>`__

Direct3D 12
~~~~~~~~~~~

ដូច Vulkan ដែរ Direct3D 12 driver កំណត់គោលដៅតែវេទិកាទំនើបៗប៉ុណ្ណោះ។ វាត្រូវបានរចនាឡើងដើម្បីកំណត់គោលដៅទាំង Windows និង Xbox (ខណៈដែល Vulkan មិនអាចប្រើដោយផ្ទាល់លើ Xbox បានទេ)។

ទាំង Forward+ និង Mobile :ref:`doc_internal_rendering_architecture_methods` អាចត្រូវបានប្រើជាមួយ Direct3D 12។

:ref:`doc_internal_rendering_architecture_core_shaders` ត្រូវបានចែករំលែកជាមួយ Vulkan renderer។ Shaders ត្រូវបានបម្លែងពី
:abbr:`SPIR-V (Standard Portable Intermediate Representation)` ទៅជា
:abbr:`DXIL (DirectX Intermediate Language)` ដោយប្រើ
Mesa NIR (`ព័ត៌មានបន្ថែម <https://godotengine.org/article/d3d12-adventures-in-shaderland/>`__)។

**Driver នេះនៅតែស្ថិតក្នុងដំណាក់កាលសាកល្បង ហើយមានតែនៅក្នុង Godot 4.3 និងថ្មីជាងនេះប៉ុណ្ណោះ។**
ខណៈពេលដែល Direct3D 12 អនុញ្ញាតឱ្យគាំទ្រមុខងារផ្តាច់មុខរបស់ Direct3D នៅលើ Windows 11 ដូចជា windowed optimizations និង Auto HDR, Vulkan នៅតែត្រូវបានណែនាំសម្រាប់គម្រោងភាគច្រើន។
សូមមើល `pull request ដែលបានណែនាំការគាំទ្រ Direct3D 12 <https://github.com/godotengine/godot/pull/70315>`__ សម្រាប់ព័ត៌មានបន្ថែម។

Metal
~~~~~

Godot ផ្តល់នូវ Metal driver ដើមដែលដំណើរការលើផ្នែករឹង Apple Silicon ទាំងអស់ (macOS ARM)។ បើធៀបនឹងការប្រើស្រទាប់បម្លែង MoltenVK វិធីនេះលឿនជាងគួរឱ្យកត់សម្គាល់ ជាពិសេសនៅក្នុងស្ថានភាពដែលពឹងផ្អែកលើ CPU (CPU-bound)។

ទាំង Forward+ និង Mobile :ref:`doc_internal_rendering_architecture_methods` អាចត្រូវបានប្រើជាមួយ Metal។

:ref:`doc_internal_rendering_architecture_core_shaders` ត្រូវបានចែករំលែកជាមួយ Vulkan renderer។ Shaders ត្រូវបានបម្លែងពី GLSL ទៅជា :abbr:`MSL (Metal Shading Language)` ដោយប្រើ SPIRV-Cross។

Godot ក៏គាំទ្រ Metal rendering តាមរយៈ `MoltenVK <https://github.com/KhronosGroup/MoltenVK>`__ ផងដែរ ដែលត្រូវបានប្រើជាជម្រើសបម្រុងនៅពេលដែលការគាំទ្រ Metal ដើមមិនមាន (ឧ. លើ x86 macOS)។

ចាប់តាំងពី Godot 4.7 មក Metal 4 ឥឡូវនេះត្រូវបានប្រើនៅពេលដែលត្រូវបានគាំទ្រ។ ផ្នែករឹង Apple Silicon ទាំងអស់គាំទ្រ Metal 4 ប៉ុន្តែវាត្រូវតែដំណើរការ macOS 26 ឬថ្មីជាងនេះ ឬ iOS 26 ឬថ្មីជាងនេះ។ Metal 3 ត្រូវបានប្រើដោយស្វ័យប្រវត្តិជាជម្រើសបម្រុងនៅលើកំណែ macOS និង iOS ចាស់ៗ។
សូមមើល `pull request ដែលបានណែនាំការគាំទ្រ Metal 4 <https://github.com/godotengine/godot/pull/114484>`__ សម្រាប់ព័ត៌មានបន្ថែម។

OpenGL
~~~~~~

Driver នេះប្រើ OpenGL ES 3.0 និងកំណត់គោលដៅឧបករណ៍ចាស់ៗ និងកម្រិតទាបដែលមិនគាំទ្រ Vulkan។ OpenGL 3.3 Core Profile ត្រូវបានប្រើនៅលើវេទិកាកុំព្យូទ័រលើតុដើម្បីដំណើរការ driver នេះ ដោយសារ graphics drivers ភាគច្រើននៅលើកុំព្យូទ័រលើតុមិនគាំទ្រ OpenGL ES ទេ។
WebGL 2.0 ត្រូវបានប្រើសម្រាប់ការនាំចេញគេហទំព័រ (web exports)។

វាអាចទៅរួចក្នុងការប្រើ OpenGL ES 3.0 ដោយផ្ទាល់នៅលើវេទិកាកុំព្យូទ័រលើតុដោយបញ្ជូនអាគុយម៉ង់ command line ``--rendering-driver opengl3_es`` ទោះបីជាវានឹងដំណើរការតែលើ graphics drivers ដែលមានការគាំទ្រ OpenGL ES ដើម (ដូចជា Mesa) ក៏ដោយ។

មានតែវិធីសាស្ត្រ rendering :ref:`doc_internal_rendering_architecture_compatibility` ប៉ុណ្ណោះដែលអាចប្រើជាមួយ OpenGL driver។

:ref:`doc_internal_rendering_architecture_core_shaders` ខុសគ្នាទាំងស្រុងពី Vulkan renderer។

មុខងារកម្រិតខ្ពស់ជាច្រើនមិនត្រូវបានគាំទ្រជាមួយ driver នេះទេ ដោយសារវាកំណត់គោលដៅឧបករណ៍កម្រិតទាបជាចម្បង។

សង្ខេបនៃ rendering drivers/methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ការរួមបញ្ចូលគ្នានៃ rendering API + rendering method ខាងក្រោមអាចធ្វើទៅបាននាពេលបច្ចុប្បន្ន៖

- Vulkan + Forward+ (ជាជម្រើសតាមរយៈ MoltenVK លើ macOS និង iOS)
- Vulkan + Mobile (ជាជម្រើសតាមរយៈ MoltenVK លើ macOS និង iOS)
- Direct3D 12 + Forward+
- Direct3D 12 + Mobile
- Metal + Forward+
- Metal + Mobile
- OpenGL + Compatibility (ជាជម្រើសតាមរយៈ ANGLE លើ Windows និង macOS)

ការរួមបញ្ចូលគ្នានីមួយៗមានដែនកំណត់ និងលក្ខណៈដំណើរការផ្ទាល់ខ្លួនរបស់វា។ ត្រូវប្រាកដថាសាកល្បងការផ្លាស់ប្តូររបស់អ្នកលើវិធីសាស្ត្រ rendering ទាំងអស់ប្រសិនបើអាចធ្វើទៅបាន មុនពេលបើក pull request។

ស្រទាប់អរូបី RenderingDevice (RenderingDevice abstraction)
----------------------------------------------------------

.. note::

    OpenGL driver មិនប្រើស្រទាប់អរូបី RenderingDevice ទេ។

ដើម្បីធ្វើឱ្យភាពស្មុគស្មាញនៃ graphics APIs កម្រិតទាបទំនើបៗកាន់តែងាយស្រួលគ្រប់គ្រង Godot ប្រើស្រទាប់អរូបីផ្ទាល់ខ្លួនរបស់វាដែលហៅថា RenderingDevice។

នេះមានន័យថា នៅពេលសរសេរកូដសម្រាប់វិធីសាស្ត្រ rendering ទំនើបៗ អ្នកពិតជាមិនប្រើ APIs របស់ Vulkan, Direct3D 12 ឬ Metal ដោយផ្ទាល់ទេ។ ខណៈពេលដែលវានៅតែមានកម្រិតទាបជាង API ដូចជា OpenGL វិធីនេះធ្វើឱ្យការងារលើ renderer កាន់តែងាយស្រួល ដោយសារ RenderingDevice នឹងលាក់បាំងភាពស្មុគស្មាញជាក់លាក់នៃ API ជាច្រើនសម្រាប់អ្នក។ RenderingDevice បង្ហាញកម្រិតអរូបីស្រដៀងនឹង WebGPU។

**ការអនុវត្ត Vulkan RenderingDevice៖**

- `drivers/vulkan/rendering_device_driver_vulkan.cpp <https://github.com/godotengine/godot/blob/4.6/drivers/vulkan/rendering_device_driver_vulkan.cpp>`__

**ការអនុវត្ត Direct3D 12 RenderingDevice៖**

- `drivers/d3d12/rendering_device_driver_d3d12.cpp <https://github.com/godotengine/godot/blob/4.6/drivers/d3d12/rendering_device_driver_d3d12.cpp>`__

**ការអនុវត្ត Metal RenderingDevice៖**

- `drivers/metal/rendering_device_driver_metal.cpp <https://github.com/godotengine/godot/blob/master/drivers/metal/rendering_device_driver_metal.cpp>`__ - Metal 4
- `drivers/metal/rendering_device_driver_metal3.cpp <https://github.com/godotengine/godot/blob/master/drivers/metal/rendering_device_driver_metal3.cpp>`__ - Metal 3

ស្ថាបត្យកម្មថ្នាក់ rendering ស្នូល
----------------------------------

ដ្យាក្រាមនេះតំណាងឱ្យរចនាសម្ព័ន្ធនៃថ្នាក់ rendering នៅក្នុង Godot រួមទាំងស្រទាប់អរូបី RenderingDevice៖

.. image:: img/rendering_architecture_diagram.webp

`មើលក្នុងទំហំពេញ <https://raw.githubusercontent.com/godotengine/godot-docs/master/engine_details/architecture/img/rendering_architecture_diagram.webp>`__

.. _doc_internal_rendering_architecture_core_shaders:

Core shaders
------------

ខណៈពេលដែល shaders នៅក្នុងគម្រោង Godot ត្រូវបានសរសេរដោយប្រើ
:ref:`ភាសាផ្ទាល់ខ្លួនដែលបំផុសគំនិតដោយ GLSL <doc_shading_language>` core shaders ត្រូវបានសរសេរដោយផ្ទាល់ជា GLSL។

Core shaders ទាំងនេះត្រូវបានបង្កប់នៅក្នុងប្រព័ន្ធគោលពីរនៃកម្មវិធីកែសម្រួល និងគំរូនាំចេញនៅពេលចងក្រង (compile-time)។ ដើម្បីមើលការផ្លាស់ប្តូរណាមួយដែលអ្នកបានធ្វើចំពោះ GLSL shaders ទាំងនោះ អ្នកត្រូវចងក្រងកម្មវិធីកែសម្រួល ឬប្រព័ន្ធគោលពីរនៃគំរូនាំចេញឡើងវិញ។

មុខងារសម្ភារៈ (material) មួយចំនួនដូចជា height mapping, refraction និង proximity fade មិនមែនជាផ្នែកនៃ core shaders ទេ ហើយត្រូវបានអនុវត្តនៅក្នុង BaseMaterial3D លំនាំដើមដោយប្រើភាសា Godot shader ជំនួសវិញ (មិនមែន GLSL)។ នេះត្រូវបានធ្វើឡើងដោយការបង្កើតកូដ shader ដែលត្រូវការតាមនីតិវិធី (procedurally) អាស្រ័យលើមុខងារដែលបានបើកនៅក្នុង material។

តាមទម្លាប់ ឯកសារ shader ដែលមាន ``_inc`` នៅក្នុងឈ្មោះរបស់ពួកវាត្រូវបានបញ្ចូលទៅក្នុងឯកសារ GLSL ផ្សេងទៀតសម្រាប់ការប្រើប្រាស់កូដឡើងវិញបានកាន់តែប្រសើរ។ Standard GLSL preprocessing ត្រូវបានប្រើដើម្បីសម្រេចការងារនេះ។

.. warning::

    Core material shaders នឹងត្រូវបានប្រើដោយរាល់ material នៅក្នុងឈុត – ទាំងជាមួយ BaseMaterial3D លំនាំដើម និង custom shaders។ ជាលទ្ធផល shaders ទាំងនេះត្រូវតែរក្សាឱ្យសាមញ្ញតាមដែលអាចធ្វើទៅបាន ដើម្បីជៀសវាងបញ្ហាដំណើរការ និងធានាថាការចងក្រង shader មិនយឺតពេក។

    ប្រសិនបើអ្នកប្រើ ``if`` branching នៅក្នុង shader ដំណើរការអាចថយចុះដោយសារការប្រើប្រាស់
    :abbr:`VGPR (Vector General-Purpose Register)` នឹងកើនឡើងនៅក្នុង shader។ នេះកើតឡើងទោះបីជាភីកសែលទាំងអស់វាយតម្លៃទៅ ``true`` ឬ ``false`` នៅក្នុងស៊ុម (frame) ដែលបានផ្តល់ឱ្យក៏ដោយ។

    ប្រសិនបើអ្នកប្រើ ``#if`` preprocessor branching ចំនួនកំណែ shader ដែលត្រូវការនឹងកើនឡើងនៅក្នុងឈុត។ ក្នុងស្ថានភាពអាក្រក់បំផុត ការបន្ថែម boolean ``#define`` តែមួយអាច *បង្កើនទ្វេដង* នូវចំនួនកំណែ shader ដែលប្រហែលជាត្រូវចងក្រងនៅក្នុងឈុតដែលបានផ្តល់ឱ្យ។ ក្នុងករណីខ្លះ Vulkan specialization constants អាចត្រូវបានប្រើជាជម្រើសលឿនជាង (ប៉ុន្តែមានកម្រិតជាង)។

    នេះមានន័យថាមានឧបសគ្គខ្ពស់ក្នុងការបន្ថែមមុខងារ material ភ្ជាប់មកជាមួយថ្មីៗនៅក្នុង Godot ទាំងនៅក្នុង core shaders និង BaseMaterial3D។ ខណៈពេលដែល BaseMaterial3D អាចប្រើប្រាស់ការបង្កើតកូដថាមវន្តដើម្បីបញ្ចូលកូដ shader តែនៅពេលដែលមុខងារត្រូវបានបើកក៏ដោយ វានៅតែតម្រូវឱ្យបង្កើតកំណែ shader បន្ថែមទៀតនៅពេលដែលមុខងារទាំងនេះត្រូវបានប្រើនៅក្នុងគម្រោង។ នេះអាចធ្វើឱ្យការរអាក់រអួលនៃការចងក្រង shader (shader compilation stutter) កាន់តែគួរឱ្យកត់សម្គាល់នៅក្នុងឈុត 3D ស្មុគស្មាញ។

    សូមមើលអត្ថបទប្លក់
    `The Shader Permutation Problem <https://therealmjp.github.io/posts/shader-permutations-part1/>`__
    និង
    `Branching on a GPU <https://medium.com/@jasonbooth_86226/branching-on-a-gpu-18bfc83694f2>`__
    សម្រាប់ព័ត៌មានបន្ថែម។

**Core GLSL material shaders៖**

- Forward+: `servers/rendering/renderer_rd/shaders/forward_clustered/scene_forward_clustered.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/forward_clustered/scene_forward_clustered.glsl>`__
- Mobile: `servers/rendering/renderer_rd/shaders/forward_mobile/scene_forward_mobile.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/forward_mobile/scene_forward_mobile.glsl>`__
- Compatibility: `drivers/gles3/shaders/scene.glsl <https://github.com/godotengine/godot/blob/4.6/drivers/gles3/shaders/scene.glsl>`__

**ការបង្កើត Material shader៖**

- `scene/resources/material.cpp <https://github.com/godotengine/godot/blob/4.6/scene/resources/material.cpp>`__

**GLSL shaders ផ្សេងទៀតសម្រាប់វិធីសាស្ត្រ rendering Forward+ និង Mobile៖**

- `servers/rendering/renderer_rd/shaders/ <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/>`__
- `modules/lightmapper_rd/ <https://github.com/godotengine/godot/blob/4.6/modules/lightmapper_rd>`__

**GLSL shaders ផ្សេងទៀតសម្រាប់វិធីសាស្ត្រ rendering Compatibility៖**

- `drivers/gles3/shaders/ <https://github.com/godotengine/godot/blob/4.6/drivers/gles3/shaders/>`__

ការបំបែក rendering 2D និង 3D
----------------------------

.. note::

    ចំណុចខាងក្រោមអនុវត្តតែនៅក្នុងវិធីសាស្ត្រ rendering Forward+ និង Mobile ប៉ុណ្ណោះ មិនមែននៅក្នុង Compatibility ទេ។ Viewports ច្រើនអាចត្រូវបានប្រើដើម្បីត្រាប់តាមវានៅពេលប្រើ Compatibility renderer ឬដើម្បីអនុវត្តការធ្វើមាត្រដ្ឋានគុណភាពបង្ហាញ 2D (2D resolution scaling)។

2D និង 3D ត្រូវបាន render ទៅកាន់ buffers ដាច់ដោយឡែកពីគ្នា ដោយសារ 2D rendering នៅក្នុង Godot ត្រូវបានអនុវត្តនៅក្នុងលំហ :abbr:`LDR (Low Dynamic Range)` sRGB ខណៈដែល 3D rendering ប្រើលំហលីនេអ៊ែរ :abbr:`HDR (High Dynamic Range)`។

ទម្រង់ពណ៌ដែលប្រើសម្រាប់ 2D rendering គឺ RGB8 (RGBA8 ប្រសិនបើលក្ខណសម្បត្តិ **Transparent** នៅលើ Viewport ត្រូវបានបើក)។ 3D rendering ប្រើ 24-bit unsigned normalized integer depth buffer ឬ 32-bit signed floating-point ប្រសិនបើ 24-bit depth buffer មិនត្រូវបានគាំទ្រដោយផ្នែករឹង។ 2D rendering មិនប្រើ depth buffer ទេ។

ការធ្វើមាត្រដ្ឋានគុណភាពបង្ហាញ 3D ត្រូវបានអនុវត្តខុសគ្នាអាស្រ័យលើថាតើការធ្វើមាត្រដ្ឋាន bilinear ឬ FSR 1.0 ត្រូវបានប្រើ។ នៅពេលដែលការធ្វើមាត្រដ្ឋាន bilinear ត្រូវបានប្រើ គ្មាន upscaling shader ពិសេសណាមួយត្រូវបានដំណើរការទេ។ ជំនួសវិញ texture របស់ viewport ត្រូវបានទាញពង្រីក និងបង្ហាញដោយប្រើ linear sampler (ដែលធ្វើឱ្យការត្រងកើតឡើងដោយផ្ទាល់នៅលើផ្នែករឹង)។ វិធីនេះអនុញ្ញាតឱ្យបង្កើនប្រសិទ្ធភាពអតិបរមានៃការធ្វើមាត្រដ្ឋាន bilinear 3D។

អនុគមន៍ ``configure()`` នៅក្នុង RenderSceneBuffersRD បែងចែក 2D/3D buffers ឡើងវិញនៅពេលដែលគុណភាពបង្ហាញ ឬការធ្វើមាត្រដ្ឋានផ្លាស់ប្តូរ។

.. UPDATE: Planned feature. When dynamic resolution scaling is supported,
.. update this paragraph.

ការធ្វើមាត្រដ្ឋានគុណភាពបង្ហាញថាមវន្ត (Dynamic resolution scaling) មិនទាន់ត្រូវបានគាំទ្រនៅឡើយទេ ប៉ុន្តែត្រូវបានគ្រោងទុកនៅក្នុងការចេញផ្សាយ Godot នាពេលអនាគត។

**កូដ C++ សម្រាប់ការកំណត់រចនាសម្ព័ន្ធ 2D និង 3D rendering buffer៖**

- `servers/rendering/renderer_rd/storage_rd/render_scene_buffers_rd.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/storage_rd/render_scene_buffers_rd.cpp>`__

**FSR 1.0៖**

- `servers/rendering/renderer_rd/effects/fsr.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/effects/fsr.cpp>`__
- `thirdparty/amd-fsr/ <https://github.com/godotengine/godot/tree/master/thirdparty/amd-fsr>`__

បច្ចេកទេស 2D rendering
-----------------------

2D light rendering ត្រូវបានអនុវត្តនៅក្នុង pass តែមួយដើម្បីអនុញ្ញាតឱ្យមានដំណើរការល្អប្រសើរជាងមុនជាមួយនឹងពន្លឺច្រើន។

វិធីសាស្ត្រ rendering ទាំងអស់មាន 2D batching ដើម្បីកែលម្អដំណើរការ ដែលគួរឱ្យកត់សម្គាល់ជាពិសេសជាមួយនឹងអត្ថបទច្រើននៅលើអេក្រង់។

MSAA អាចត្រូវបានបើកនៅក្នុង 2D ដើម្បីផ្តល់នូវបន្ទាត់ និងពហុកោណ antialiasing "ដោយស្វ័យប្រវត្តិ" ប៉ុន្តែ FXAA មិនប៉ះពាល់ដល់ 2D rendering ទេ ដោយសារវាត្រូវបានគណនាមុនពេល 2D rendering ចាប់ផ្តើម។ វិធីសាស្ត្រគូរ 2D របស់ Godot ដូចជា node Line2D ឬវិធីសាស្ត្រ ``draw_*()`` របស់ CanvasItem មួយចំនួនផ្តល់នូវវិធី antialiasing ផ្ទាល់ខ្លួនដោយផ្អែកលើបន្ទះត្រីកោណ និងពណ៌ vertex ដែលមិនតម្រូវឱ្យ MSAA ដំណើរការទេ។

2D signed distance field ដែលតំណាងឱ្យ nodes LightOccluder2D នៅក្នុង viewport ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ ប្រសិនបើ user shader ស្នើសុំវា។ វាអាចត្រូវបានប្រើសម្រាប់បែបផែនផ្សេងៗនៅក្នុង custom shaders ដូចជា 2D global illumination។ វាក៏ត្រូវបានប្រើដើម្បីគណនាការប៉ះទង្គិចភាគល្អិត (particle collisions) នៅក្នុង 2D ផងដែរ។

**GLSL shader សម្រាប់ការបង្កើត 2D SDF៖**

- `servers/rendering/renderer_rd/shaders/canvas_sdf.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/canvas_sdf.glsl>`__

បច្ចេកទេស 3D rendering
-----------------------

Reverse Z
~~~~~~~~~

Renderers ទាំងអស់របស់ Godot ប្រើ reverse Z។ នេះមានន័យថា depth buffer ត្រូវបានបញ្ច្រាស ដោយ ``1.0`` តំណាងឱ្យប្លង់ជិត (near plane) និង ``0.0`` តំណាងឱ្យប្លង់ឆ្ងាយ (far plane)។ វិធីនេះអនុញ្ញាតឱ្យមាន
`ភាពជាក់លាក់ប្រសើរជាងមុន <https://developer.nvidia.com/content/depth-precision-visualized>`__
ជាពិសេសនៅចម្ងាយឆ្ងាយ។

Batching និង instancing
~~~~~~~~~~~~~~~~~~~~~~~

នៅក្នុង Forward+ renderer, Vulkan instancing ត្រូវបានប្រើដើម្បីដាក់ជាក្រុមនូវការ render វត្ថុ opaque ឬ alpha-tested ដែលដូចគ្នាបេះបិទសម្រាប់ដំណើរការ។ (វត្ថុ alpha-blended មិនត្រូវបាន instanced ឡើយ។) វិធីនេះមិនលឿនដូចការរួមបញ្ចូលគ្នារវាង static mesh ទេ ប៉ុន្តែវានៅតែអនុញ្ញាតឱ្យ instances ត្រូវបាន culled ដាច់ដោយឡែកពីគ្នា។

ការ render ពន្លឺ, decal និង reflection probe
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Forward+ renderer ប្រើ clustered lighting។ វិធីនេះអនុញ្ញាតឱ្យប្រើពន្លឺច្រើនតាមដែលអ្នកចង់បាន; ដំណើរការភាគច្រើនអាស្រ័យលើការគ្របដណ្តប់អេក្រង់។ ពន្លឺដែលគ្មានស្រមោលអាចស្ទើរតែមិនប៉ះពាល់ដល់ដំណើរការ ប្រសិនបើពួកវាមិនកាន់កាប់ទំហំច្រើននៅលើអេក្រង់។

វិធីសាស្ត្រ rendering ទាំងអស់ក៏គាំទ្រការ render directional lights រហូតដល់ 8 ក្នុងពេលតែមួយផងដែរ (ទោះបីជាមានគុណភាពស្រមោលទាបជាងនៅពេលដែលពន្លឺច្រើនជាងមួយបានបើកស្រមោលក៏ដោយ)។

Mobile renderer ប្រើវិធីសាស្ត្រ single-pass lighting ដោយមានដែនកំណត់ 8 OmniLights + 8 SpotLights ដែលប៉ះពាល់ដល់ *ធនធាន* Mesh នីមួយៗ (បូកនឹងដែនកំណត់ 256 OmniLights + 256 SpotLights នៅក្នុងទិដ្ឋភាពកាមេរ៉ា)។ ដែនកំណត់ទាំងនេះត្រូវបានកំណត់ថេរ (hardcoded) ហើយមិនអាចកែសម្រួលនៅក្នុងការកំណត់គម្រោងបានទេ។

Compatibility renderer ប្រើវិធីសាស្ត្រ hybrid single-pass + multi-pass lighting។ ពន្លឺដែលគ្មានស្រមោលត្រូវបាន render នៅក្នុង pass តែមួយ។ ពន្លឺដែលមានស្រមោលត្រូវបាន render នៅក្នុង passes ច្រើន។ នេះត្រូវបានទាមទារសម្រាប់ហេតុផលដំណើរការនៅលើឧបករណ៍ចល័ត។ ជាលទ្ធផល ដំណើរការមិនល្អទេជាមួយនឹងពន្លឺដែលបញ្ចេញស្រមោលច្រើន។ វាត្រូវបានណែនាំឱ្យមានពន្លឺដែលមានស្រមោលតែមួយចំនួនតូចប៉ុណ្ណោះនៅក្នុង camera frustum ក្នុងពេលតែមួយ ហើយឱ្យពន្លឺទាំងនោះនៅដាច់ឆ្ងាយពីគ្នា ដើម្បីឱ្យវត្ថុនីមួយៗត្រូវបានប៉ះពាល់ដោយពន្លឺមានស្រមោលតែ 1 ឬ 2 ប៉ុណ្ណោះក្នុងពេលតែមួយ។ ចំនួនពន្លឺអតិបរមាដែលអាចមើលឃើញក្នុងពេលតែមួយអាចត្រូវបានកែសម្រួលនៅក្នុងការកំណត់គម្រោង។

.. UPDATE: Planned feature. When static and dynamic shadow rendering are
.. separated, update this paragraph.

នៅក្នុងវិធីសាស្ត្រទាំង 3 ពន្លឺដែលគ្មានស្រមោលចំណាយធនធានតិចជាងពន្លឺដែលមានស្រមោលឆ្ងាយណាស់។ ដើម្បីកែលម្អដំណើរការ ពន្លឺត្រូវបានធ្វើបច្ចុប្បន្នភាពតែនៅពេលដែលពន្លឺត្រូវបានកែប្រែ ឬនៅពេលដែលវត្ថុនៅក្នុងកាំរបស់វាត្រូវបានកែប្រែប៉ុណ្ណោះ។ បច្ចុប្បន្ន Godot មិនបំបែកការ render ស្រមោលឋិតិវន្ត (static shadow) ពីការ render ស្រមោលថាមវន្ត (dynamic shadow) ទេ ប៉ុន្តែនេះត្រូវបានគ្រោងទុកនៅក្នុងការចេញផ្សាយនាពេលអនាគត។

Clustering ក៏ត្រូវបានប្រើសម្រាប់ការ render reflection probes និង decals នៅក្នុង Forward+ renderer ផងដែរ។ នៅក្នុង Mobile និង Compatibility renderers វិធីសាស្ត្រ single-pass ត្រូវបានប្រើដើម្បី render reflection probes និង decals ដែលកំណត់ចំនួនអតិបរមានៃ reflection probes និង decals ដែលអាចមើលឃើញ។

Area lights ប្រើប្រាស់បច្ចេកទេស
`Linearly Transformed Cosines <https://eheitzresearch.wordpress.com/757-2/>`__។

Shadow mapping
~~~~~~~~~~~~~~

ទាំងវិធីសាស្ត្រ Forward+ និង Mobile ប្រើ
:abbr:`PCF (Percentage Closer Filtering)` ដើម្បីត្រង shadow maps និងបង្កើត soft penumbra។ ជំនួសឱ្យការប្រើលំនាំ PCF ថេរ វិធីសាស្ត្រទាំងនេះប្រើលំនាំ vogel disk ដែលអនុញ្ញាតឱ្យផ្លាស់ប្តូរចំនួន samples និងផ្លាស់ប្តូរគុណភាពយ៉ាងរលូន។

Godot ក៏គាំទ្រ percentage-closer soft shadows (PCSS) សម្រាប់ការ render shadow penumbra ដែលកាន់តែប្រាកដនិយមផងដែរ។ ស្រមោល PCSS ត្រូវបានកំណត់ចំពោះតែ Forward+ renderer ប៉ុណ្ណោះ ដោយសារពួកវាទាមទារធនធានខ្ពស់ពេកមិនអាចប្រើបាននៅក្នុង Mobile renderer។
PCSS ក៏ប្រើ kernel រាង vogel-disk ផងដែរ។

លើសពីនេះ បច្ចេកទេស shadow-mapping ទាំងពីរក៏បង្វិល kernel តាមមូលដ្ឋានភីកសែលនីមួយៗ ដើម្បីជួយបន្ទន់បញ្ហា under-sampling artifacts។

Compatibility renderer គាំទ្រ shadow mapping សម្រាប់ពន្លឺ DirectionalLight3D, OmniLight3D និង SpotLight3D។

Temporal antialiasing
~~~~~~~~~~~~~~~~~~~~~

.. note::

    មានតែនៅក្នុង Forward+ renderer ប៉ុណ្ណោះ មិនមាននៅក្នុង Mobile ឬ Compatibility renderers ទេ។

Godot ប្រើការអនុវត្ត TAA ផ្ទាល់ខ្លួនដោយផ្អែកលើការអនុវត្ត TAA ចាស់ពី
`Spartan Engine <https://github.com/PanosK92/SpartanEngine>`__។

Temporal antialiasing ទាមទារ motion vectors ដើម្បីដំណើរការ។ ប្រសិនបើ motion vectors មិនត្រូវបានបង្កើតត្រឹមត្រូវទេ បាតុភូត ghosting នឹងកើតឡើងនៅពេលកាមេរ៉ា ឬវត្ថុផ្លាស់ទី។

Motion vectors ត្រូវបានបង្កើតនៅលើ GPU នៅក្នុង main material shader។ នេះត្រូវបានធ្វើឡើងដោយការដំណើរការ vertex shader ដែលត្រូវគ្នានឹងស៊ុមដែលបាន render មុន (ជាមួយនឹងការបំប្លែងកាមេរ៉ាមុន) បន្ថែមលើ vertex shader សម្រាប់ស៊ុមដែលបាន render បច្ចុប្បន្ន បន្ទាប់មករក្សាទុកភាពខុសគ្នារវាងពួកវានៅក្នុង color buffer។

ម្យ៉ាងវិញទៀត FSR 2.2 អាចត្រូវបានប្រើជាដំណោះស្រាយ upscaling ដែលក៏ផ្តល់នូវក្បួនដោះស្រាយ temporal antialiasing ផ្ទាល់ខ្លួនផងដែរ។ FSR 2.2 ត្រូវបានអនុវត្តនៅលើស្រទាប់អរូបី RenderingDevice ជំនួសឱ្យការប្រើកូដយោងរបស់ AMD ដោយផ្ទាល់។

**TAA resolve៖**

- `servers/rendering/renderer_rd/shaders/effects/taa_resolve.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/taa_resolve.glsl>`__

**FSR 2.2៖**

- `servers/rendering/renderer_rd/effects/fsr2.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/effects/fsr2.cpp>`__
- `servers/rendering/renderer_rd/shaders/effects/fsr2/ <https://github.com/godotengine/godot/tree/master/servers/rendering/renderer_rd/shaders/effects/fsr2>`__
- `thirdparty/amd-fsr2/ <https://github.com/godotengine/godot/tree/master/thirdparty/amd-fsr2>`__

Global illumination
~~~~~~~~~~~~~~~~~~~

.. note::

    VoxelGI និង SDFGI មានតែនៅក្នុង Forward+ renderer ប៉ុណ្ណោះ មិនមាននៅក្នុង Mobile ឬ Compatibility renderers ទេ។

    LightmapGI *baking* មានតែនៅក្នុង Forward+ និង Mobile renderers ប៉ុណ្ណោះ ហើយអាចអនុវត្តបានតែនៅក្នុងកម្មវិធីកែសម្រួលប៉ុណ្ណោះ (មិនមែននៅក្នុងគម្រោងដែលបាននាំចេញទេ)។ LightmapGI *rendering* ត្រូវបានគាំទ្រដោយ Compatibility renderer។

Godot គាំទ្រ voxel-based GI (VoxelGI), signed distance field GI (SDFGI) និង lightmap baking និង rendering (LightmapGI)។ បច្ចេកទេសទាំងនេះអាចត្រូវបានប្រើក្នុងពេលដំណាលគ្នាប្រសិនបើចង់បាន។

Lightmap baking កើតឡើងនៅលើ GPU ដោយប្រើ Vulkan compute shaders។ GPU-based lightmapper ត្រូវបានអនុវត្តនៅក្នុងថ្នាក់ LightmapperRD ដែលទទួលមរតកពីថ្នាក់ Lightmapper។ នេះអនុញ្ញាតឱ្យអនុវត្ត lightmappers បន្ថែម ដែលត្រួសត្រាយផ្លូវសម្រាប់ការនាំយក CPU-based lightmapper ដែលមាននៅក្នុង Godot 3.x មកវិញនាពេលអនាគត។
នេះនឹងអនុញ្ញាតឱ្យ baking lightmaps ខណៈពេលកំពុងប្រើ Compatibility renderer។

**កូដ C++ សម្រាប់ Core GI៖**

- `servers/rendering/renderer_rd/environment/gi.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/environment/gi.cpp>`__
- `scene/3d/voxel_gi.cpp <https://github.com/godotengine/godot/blob/4.6/scene/3d/voxel_gi.cpp>`__ - VoxelGI node
- `editor/scene/3d/voxel_gi_editor_plugin.cpp <https://github.com/godotengine/godot/blob/4.6/editor/scene/3d/voxel_gi_editor_plugin.cpp>`__ - ចំណុចប្រទាក់កម្មវិធីកែសម្រួលសម្រាប់ VoxelGI node

**Core GI GLSL shaders៖**

- `servers/rendering/renderer_rd/shaders/environment/voxel_gi.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/voxel_gi.glsl>`__
- `servers/rendering/renderer_rd/shaders/environment/voxel_gi_debug.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/voxel_gi_debug.glsl>`__ - របៀបគូរ debug របស់ VoxelGI
- `servers/rendering/renderer_rd/shaders/environment/sdfgi_debug.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/sdfgi_debug.glsl>`__ - របៀបគូរ debug របស់ SDFGI Cascades
- `servers/rendering/renderer_rd/shaders/environment/sdfgi_debug_probes.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/sdfgi_debug_probes.glsl>`__ - របៀបគូរ debug របស់ SDFGI Probes
- `servers/rendering/renderer_rd/shaders/environment/sdfgi_integrate.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/sdfgi_integrate.glsl>`__
- `servers/rendering/renderer_rd/shaders/environment/sdfgi_preprocess.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/sdfgi_preprocess.glsl>`__
- `servers/rendering/renderer_rd/shaders/environment/sdfgi_direct_light.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/sdfgi_direct_light.glsl>`__

**កូដ C++ សម្រាប់ Lightmapper៖**

- `scene/3d/lightmap_gi.cpp <https://github.com/godotengine/godot/blob/4.6/scene/3d/lightmap_gi.cpp>`__ - LightmapGI node
- `editor/scene/3d/lightmap_gi_editor_plugin.cpp <https://github.com/godotengine/godot/blob/4.6/editor/scene/3d/lightmap_gi_editor_plugin.cpp>`__ - ចំណុចប្រទាក់កម្មវិធីកែសម្រួលសម្រាប់ LightmapGI node
- `scene/3d/lightmapper.cpp <https://github.com/godotengine/godot/blob/4.6/scene/3d/lightmapper.cpp>`__ - ថ្នាក់អរូបី (Abstract class)
- `modules/lightmapper_rd/lightmapper_rd.cpp <https://github.com/godotengine/godot/blob/4.6/modules/lightmapper_rd/lightmapper_rd.cpp>`__ - ការអនុវត្ត GPU-based lightmapper

**Lightmapper GLSL shaders៖**

- `modules/lightmapper_rd/lm_raster.glsl <https://github.com/godotengine/godot/blob/4.6/modules/lightmapper_rd/lm_raster.glsl>`__
- `modules/lightmapper_rd/lm_compute.glsl <https://github.com/godotengine/godot/blob/4.6/modules/lightmapper_rd/lm_compute.glsl>`__
- `modules/lightmapper_rd/lm_blendseams.glsl <https://github.com/godotengine/godot/blob/4.6/modules/lightmapper_rd/lm_blendseams.glsl>`__

Depth of field
~~~~~~~~~~~~~~

.. note::

    មានតែនៅក្នុង Forward+ និង Mobile renderers ប៉ុណ្ណោះ មិនមាននៅក្នុង Compatibility renderer ទេ។

Forward+ និង Mobile renderers ប្រើវិធីសាស្ត្រផ្សេងគ្នាសម្រាប់ DOF rendering ដែលមានលទ្ធផលរូបភាពខុសគ្នា។ នេះត្រូវបានធ្វើឡើងដើម្បីផ្គូផ្គងលក្ខណៈដំណើរការនៃផ្នែករឹងគោលដៅឱ្យបានល្អបំផុត។ នៅក្នុង Forward+, DOF ត្រូវបានអនុវត្តដោយប្រើ compute shader។ នៅក្នុង Mobile, DOF ត្រូវបានអនុវត្តដោយប្រើ fragment shader (raster)។

រូបរាង bokeh ប្រភេទ Box, hexagon និង circle អាចប្រើបាន (ពីលឿនបំផុតទៅយឺតបំផុត)។
Depth of field អាចត្រូវបាន jittered ជាជម្រើសរៀងរាល់ស៊ុម ដើម្បីកែលម្អរូបរាងរបស់វានៅពេលដែល temporal antialiasing ត្រូវបានបើក។

**កូដ C++ សម្រាប់ Depth of field៖**

- `servers/rendering/renderer_rd/effects/bokeh_dof.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/effects/bokeh_dof.cpp>`__

**Depth of field GLSL shader (compute - ប្រើសម្រាប់ Forward+)៖**

- `servers/rendering/renderer_rd/shaders/effects/bokeh_dof.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/bokeh_dof.glsl>`__

**Depth of field GLSL shader (raster - ប្រើសម្រាប់ Mobile)៖**

- `servers/rendering/renderer_rd/shaders/effects/bokeh_dof_raster.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/bokeh_dof_raster.glsl>`__

បែបផែន Screen-space (SSAO, SSIL, SSR, SSS)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. note::

    មានតែនៅក្នុង Forward+ renderer ប៉ុណ្ណោះ មិនមាននៅក្នុង Mobile ឬ Compatibility renderers ទេ។

Forward+ renderer គាំទ្រ screen-space ambient occlusion, screen-space indirect lighting, screen-space reflections និង subsurface scattering។

SSAO ប្រើការអនុវត្តដែលក្លាយមកពី
`ASSAO <https://www.intel.com/content/www/us/en/developer/articles/technical/adaptive-screen-space-ambient-occlusion.html>`__ របស់ Intel
(បម្លែងទៅជា Vulkan)។ SSIL ក្លាយមកពី SSAO ដើម្បីផ្តល់នូវ indirect lighting ដែលមានដំណើរការខ្ពស់។

នៅពេលដែលទាំង SSAO និង SSIL ត្រូវបានបើក ផ្នែកខ្លះនៃ SSAO និង SSIL ត្រូវបានចែករំលែកដើម្បីកាត់បន្ថយផលប៉ះពាល់ដល់ដំណើរការ។

SSAO, SSIL និង SSR ត្រូវបានអនុវត្តនៅគុណភាពបង្ហាញពាក់កណ្តាលតាមលំនាំដើមដើម្បីកែលម្អដំណើរការ។

SSR ប្រើប្រាស់ Hi-Z buffer ដើម្បីកែលម្អដំណើរការ។ Hi-Z buffer នេះត្រូវបានបង្កើតចេញពី depth buffer នៅក្នុង compute shader។ សូមមើល
`pull request ដែលបានកែលម្អ SSR <https://github.com/godotengine/godot/pull/111210>`__
សម្រាប់ព័ត៌មានបន្ថែម។

**កូដ C++ សម្រាប់បែបផែន Screen-space៖**

- `servers/rendering/renderer_rd/effects/ss_effects.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/effects/ss_effects.cpp>`__

**Screen-space ambient occlusion GLSL shader៖**

- `servers/rendering/renderer_rd/shaders/effects/ssao.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssao.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssao_blur.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssao_blur.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssao_interleave.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssao_interleave.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssao_importance_map.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssao_importance_map.glsl>`__

**Screen-space indirect lighting GLSL shader៖**

- `servers/rendering/renderer_rd/shaders/effects/ssil.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssil.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssil_blur.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssil_blur.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssil_interleave.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssil_interleave.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/ssil_importance_map.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/ssil_importance_map.glsl>`__

**Screen-space reflections GLSL shader៖**

- `servers/rendering/renderer_rd/shaders/effects/screen_space_reflection.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/screen_space_reflection.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_filter.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_filter.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_resolve.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_resolve.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_hiz.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_hiz.glsl>`__
- `servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_downsample.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/screen_space_reflection_downsample.glsl>`__

**Subsurface scattering GLSL៖**

- `servers/rendering/renderer_rd/shaders/effects/subsurface_scattering.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/effects/subsurface_scattering.glsl>`__

Sky rendering
~~~~~~~~~~~~~

.. seealso::

    :ref:`doc_sky_shader`

Godot គាំទ្រការប្រើប្រាស់ shaders ដើម្បី render ផ្ទៃខាងក្រោយមេឃ។ Radiance map (ដែលត្រូវបានប្រើដើម្បីផ្តល់ពន្លឺជុំវិញ និងការឆ្លុះបញ្ចាំងសម្រាប់ PBR materials) ត្រូវបានធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិដោយផ្អែកលើ sky shader។

ធនធាន SkyMaterial ដូចជា ProceduralSkyMaterial, PhysicalSkyMaterial និង PanoramaSkyMaterial បង្កើត shader ភ្ជាប់មកជាមួយសម្រាប់ sky rendering។ នេះគឺស្រដៀងទៅនឹងអ្វីដែល BaseMaterial3D ផ្តល់សម្រាប់ 3D scene materials។

ការអនុវត្តបច្ចេកទេសលម្អិតអាចត្រូវបានរកឃើញនៅក្នុងអត្ថបទ
`Custom sky shaders in Godot 4.0 <https://godotengine.org/article/custom-sky-shaders-godot-4-0>`__។

**កូដ C++ សម្រាប់ Sky rendering៖**

- `servers/rendering/renderer_rd/environment/sky.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/environment/sky.cpp>`__ - Sky rendering
- `scene/resources/sky.cpp <https://github.com/godotengine/godot/blob/4.6/scene/resources/sky.cpp>`__ - ធនធាន Sky (កុំច្រឡំជាមួយ sky rendering)
- `scene/resources/3d/sky_material.cpp <https://github.com/godotengine/godot/blob/4.6/scene/resources/3d/sky_material.cpp>`__ ធនធាន SkyMaterial (ប្រើនៅក្នុងធនធាន Sky)

**Sky rendering GLSL shader៖**

Volumetric fog
~~~~~~~~~~~~~~

.. note::

    មានតែនៅក្នុង Forward+ renderer ប៉ុណ្ណោះ មិនមាននៅក្នុង Mobile ឬ Compatibility renderers ទេ។

.. seealso::

    :ref:`doc_fog_shader`

Godot គាំទ្រវិធីសាស្ត្រ frustum-aligned voxel (froxel) សម្រាប់ការ render អ័ព្ទមានមាឌ (volumetric fog)។ ផ្ទុយពីតម្រង post-processing វិធីសាស្ត្រនេះមានគោលបំណងទូទៅជាង ដោយសារវាអាចដំណើរការជាមួយប្រភេទពន្លឺណាមួយ។ អ័ព្ទក៏អាចប្រើ shaders សម្រាប់ឥរិយាបថផ្ទាល់ខ្លួនផងដែរ ដែលអនុញ្ញាតឱ្យធ្វើចលនាអ័ព្ទ ឬប្រើ 3D texture ដើម្បីតំណាងឱ្យដង់ស៊ីតេ។

ធនធាន FogMaterial បង្កើត shader ភ្ជាប់មកជាមួយសម្រាប់ nodes FogVolume។ នេះគឺស្រដៀងទៅនឹងអ្វីដែល BaseMaterial3D ផ្តល់សម្រាប់ 3D scene materials។

ការពន្យល់បច្ចេកទេសលម្អិតអាចត្រូវបានរកឃើញនៅក្នុងអត្ថបទ
`Fog Volumes arrive in Godot 4.0 <https://godotengine.org/article/fog-volumes-arrive-in-godot-4>`__។

**កូដ C++ សម្រាប់ Volumetric fog៖**

- `servers/rendering/renderer_rd/environment/fog.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/environment/fog.cpp>`__ - Volumetric fog ទូទៅ
- `scene/3d/fog_volume.cpp <https://github.com/godotengine/godot/blob/4.6/scene/3d/fog_volume.cpp>`__ - FogVolume node
- `scene/resources/3d/fog_material.cpp <https://github.com/godotengine/godot/blob/4.6/scene/resources/3d/fog_material.cpp>`__ - ធនធាន FogMaterial (ប្រើដោយ FogVolume)

**Volumetric fog GLSL shaders៖**

- `servers/rendering/renderer_rd/shaders/environment/volumetric_fog.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/volumetric_fog.glsl>`__
- `servers/rendering/renderer_rd/shaders/environment/volumetric_fog_process.glsl <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_rd/shaders/environment/volumetric_fog_process.glsl>`__

Occlusion culling
~~~~~~~~~~~~~~~~~

ខណៈពេលដែល GPU ទំនើបៗអាចគ្រប់គ្រងការគូរត្រីកោណបានច្រើន ចំនួននៃ draw calls នៅក្នុងឈុតស្មុគស្មាញនៅតែអាចជាការកកស្ទះ (សូម្បីតែជាមួយ Vulkan, Direct3D 12 និង Metal ក៏ដោយ)។

Godot 4 គាំទ្រ occlusion culling ដើម្បីកាត់បន្ថយ overdraw (នៅពេលដែល depth prepass ត្រូវបានបិទ) និងកាត់បន្ថយ vertex throughput។
នេះត្រូវបានធ្វើឡើងដោយ rasterizing buffer គុណភាពបង្ហាញទាបនៅលើ CPU ដោយប្រើ
`Embree <https://github.com/embree/embree>`__។ គុណភាពបង្ហាញរបស់ buffer អាស្រ័យលើចំនួន CPU threads នៅលើប្រព័ន្ធ ដោយសារវាត្រូវបានធ្វើឡើងស្របគ្នា (in parallel)។
Buffer នេះរួមបញ្ចូលរូបរាង occluder ដែលត្រូវបាន baked នៅក្នុងកម្មវិធីកែសម្រួល ឬបង្កើតនៅពេលដំណើរការ (runtime)។ Occlusion culling buffer ត្រូវបាន jittered ក្នុងបរិមាណតិចតួចរៀងរាល់ស៊ុម ដើម្បីជួយកាត់បន្ថយ under-sampling artifacts ដែលនឹងនាំឱ្យមាន false positives (វត្ថុត្រូវបានបិទបាំងនៅពេលដែលពួកវាមិនគួរត្រូវបានបិទបាំង)។

ដោយសារ occluders ស្មុគស្មាញអាចដាក់សម្ពាធយ៉ាងខ្លាំងលើ CPU, baked occluders អាចត្រូវបានធ្វើឱ្យសាមញ្ញដោយស្វ័យប្រវត្តិនៅពេលបង្កើតនៅក្នុងកម្មវិធីកែសម្រួល។

Occlusion culling របស់ Godot មិនទាន់គាំទ្រ dynamic occluders នៅឡើយទេ ប៉ុន្តែ nodes OccluderInstance3D នៅតែអាចបិទបើកភាពមើលឃើញរបស់ពួកវា ឬផ្លាស់ទីបាន។
ទោះយ៉ាងណាក៏ដោយ វានឹងយឺតនៅពេលធ្វើបច្ចុប្បន្នភាព occluders ស្មុគស្មាញតាមវិធីនេះ។ ដូច្នេះ ការធ្វើបច្ចុប្បន្នភាព occluders នៅពេលដំណើរការគឺល្អបំផុតត្រូវធ្វើតែលើរូបរាង occluder សាមញ្ញៗដូចជា quads ឬ cuboids ប៉ុណ្ណោះ។

វិធីសាស្ត្រផ្អែកលើ CPU នេះមានគុណសម្បត្តិមួយចំនួនលើដំណោះស្រាយផ្សេងទៀត ដូចជា portals និង rooms ឬដំណោះស្រាយ culling ផ្អែកលើ GPU៖

- មិនតម្រូវឱ្យមានការរៀបចំដោយដៃទេ (ប៉ុន្តែអាចកែសម្រួលដោយដៃសម្រាប់ដំណើរការល្អបំផុត)។
- គ្មានការពន្យារពេលស៊ុម (frame delay) ដែលបង្កបញ្ហានៅក្នុង cutscenes អំឡុងពេលប្តូរប្លង់កាមេរ៉ា ឬនៅពេលកាមេរ៉ាផ្លាស់ទីលឿននៅពីក្រោយជញ្ជាំង។
- ដំណើរការដូចគ្នាលើ rendering drivers និងវិធីសាស្ត្រទាំងអស់ ដោយគ្មានឥរិយាបថដែលមិនអាចទាយទុកជាមុនបានអាស្រ័យលើ driver ឬផ្នែករឹង GPU ឡើយ។

Occlusion culling ត្រូវបានអនុវត្តដោយការចុះឈ្មោះ occluder meshes ដែលត្រូវបានធ្វើឡើងដោយប្រើ *nodes* OccluderInstance3D (ដែលពួកវាផ្ទាល់ប្រើ *ធនធាន* Occluder3D)។
បន្ទាប់មក RenderingServer អនុវត្ត occlusion culling ដោយហៅ Embree នៅក្នុង RendererSceneOcclusionCull។

**កូដ C++ សម្រាប់ Occlusion culling៖**

- `scene/3d/occluder_instance_3d.cpp <https://github.com/godotengine/godot/blob/4.6/scene/3d/occluder_instance_3d.cpp>`__
- `servers/rendering/renderer_scene_occlusion_cull.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_scene_occlusion_cull.cpp>`__

ជួរភាពមើលឃើញ (LOD)
--------------------

Godot គាំទ្រ hierarchical level of detail (HLOD) ដែលបង្កើតដោយដៃ ជាមួយនឹងចម្ងាយដែលបានបញ្ជាក់ដោយអ្នកប្រើប្រាស់នៅក្នុង inspector។

នៅក្នុង RenderingSceneCull អនុគមន៍ ``_scene_cull()`` និង ``_render_scene()`` គឺជាកន្លែងដែលការកំណត់ LOD ភាគច្រើនកើតឡើង។ Viewport នីមួយៗអាច render mesh ដូចគ្នាជាមួយ LODs ខុសៗគ្នា (ដើម្បីឱ្យការ render អេក្រង់បំបែក (split screen) មើលទៅត្រឹមត្រូវ)។

**កូដ C++ សម្រាប់ជួរភាពមើលឃើញ៖**

- `servers/rendering/renderer_scene_cull.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_scene_cull.cpp>`__

Mesh LOD ស្វ័យប្រវត្តិ
-----------------------

ថ្នាក់ ImporterMesh ត្រូវបានប្រើសម្រាប់លំហូរការងារនាំចូល 3D mesh នៅក្នុងកម្មវិធីកែសម្រួល។
អនុគមន៍ ``generate_lods()`` របស់វាគ្រប់គ្រងការបង្កើតដោយប្រើបណ្ណាល័យ
`meshoptimizer <https://meshoptimizer.org/>`__។

ការបង្កើត LOD mesh ក៏បង្កើត shadow meshes ក្នុងពេលតែមួយផងដែរ។ ទាំងនេះគឺជា meshes ដែលមាន vertices របស់ពួកវាផ្សារភ្ជាប់គ្នាដោយមិនគិតពី smoothing និង materials ឡើយ។
នេះត្រូវបានប្រើដើម្បីកែលម្អដំណើរការ shadow rendering ដោយបន្ថយ vertex throughput ដែលត្រូវការដើម្បី render ស្រមោល។

អនុគមន៍ ``_render_scene()`` របស់ថ្នាក់ RenderingSceneCull កំណត់ថាតើ mesh LOD មួយណាគួរត្រូវបានប្រើនៅពេល render។ Viewport នីមួយៗអាច render mesh ដូចគ្នាជាមួយ LODs ខុសៗគ្នា (ដើម្បីឱ្យការ render អេក្រង់បំបែកមើលទៅត្រឹមត្រូវ)។

Mesh LOD ត្រូវបានជ្រើសរើសដោយស្វ័យប្រវត្តិដោយផ្អែកលើរង្វាស់ការគ្របដណ្តប់អេក្រង់។ នេះគិតគូរពីការផ្លាស់ប្តូរគុណភាពបង្ហាញ និង FOV របស់កាមេរ៉ាដោយមិនចាំបាច់មានអន្តរាគមន៍ពីអ្នកប្រើប្រាស់ឡើយ។ មេគុណកម្រិត (threshold multiplier) អាចត្រូវបានកែសម្រួលនៅក្នុងការកំណត់គម្រោង។

ដើម្បីកែលម្អដំណើរការ shadow rendering និង reflection probe rendering ក៏ជ្រើសរើសកម្រិត mesh LOD ផ្ទាល់ខ្លួនរបស់ពួកវាផងដែរ (ដែលអាចខុសពីការ render ឈុតមេ)។

**កូដ C++ សម្រាប់ការបង្កើត Mesh LOD នៅពេលនាំចូល៖**

- `scene/resources/3d/importer_mesh.cpp <https://github.com/godotengine/godot/blob/4.6/scene/resources/3d/importer_mesh.cpp>`__

**កូដ C++ សម្រាប់ការកំណត់ Mesh LOD៖**

- `servers/rendering/renderer_scene_cull.cpp <https://github.com/godotengine/godot/blob/4.6/servers/rendering/renderer_scene_cull.cpp>`__
