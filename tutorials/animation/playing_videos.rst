.. _doc_playing_videos:

ការចាក់វីដេអូ (Playing videos)
==============================

Godot គាំទ្រការចាក់វីដេអូជាមួយនឹង Node :ref:`class_VideoStreamPlayer`។

ទម្រង់ចាក់វីដេអូដែលគាំទ្រ (Supported playback formats)
-------------------------------------------------------

ទម្រង់តែមួយគត់ដែលគាំទ្រនៅក្នុង core គឺ **Ogg Theora** (កុំច្រឡំជាមួយសំឡេង Ogg Vorbis) ជាមួយនឹងត្រេកសំឡេង Ogg Vorbis ជាជម្រើស។ វាអាចទៅរួចសម្រាប់ extension ដើម្បីនាំមកនូវការគាំទ្រសម្រាប់ទម្រង់បន្ថែមទៀត។

H.264 និង H.265 មិនអាចគាំទ្រនៅក្នុង core Godot បានទេ ព្រោះវាទាំងពីរជាប់ពាក់ព័ន្ធនឹងប៉ាតង់កម្មវិធី។ AV1 មិនគិតថ្លៃសួយសារអាករទេ ប៉ុន្តែវានៅតែយឺតក្នុងការ decode នៅលើ CPU ហើយការគាំទ្រ hardware decoding មិនទាន់មានស្រាប់នៅលើ GPU ទាំងអស់ដែលកំពុងប្រើប្រាស់នៅឡើយទេ។

WebM ត្រូវបានគាំទ្រនៅក្នុង core ក្នុង Godot 3.x ប៉ុន្តែការគាំទ្រសម្រាប់វាត្រូវបានដកចេញនៅក្នុង 4.0 ព្រោះវាមានកំហុសច្រើន និងពិបាកថែទាំ។

.. note::

    អ្នកអាចរកឃើញវីដេអូដែលមានផ្នែកបន្ថែម ``.ogg`` ឬ ``.ogx`` ដែលជាផ្នែកបន្ថែមទូទៅសម្រាប់ទិន្នន័យនៅក្នុងកុងតឺន័រ Ogg។

    ការប្តូរឈ្មោះផ្នែកបន្ថែមឯកសារទាំងនេះទៅជា ``.ogv`` *អាច* អនុញ្ញាតឱ្យវីដេអូត្រូវបាននាំចូលទៅក្នុង Godot។ ទោះជាយ៉ាងណាក៏ដោយ មិនមែនឯកសារទាំងអស់ដែលមានផ្នែកបន្ថែម ``.ogg`` ឬ ``.ogx`` សុទ្ធតែជាវីដេអូទេ - ឯកសារខ្លះអាចផ្ទុកតែសំឡេងប៉ុណ្ណោះ។

ការរៀបចំ VideoStreamPlayer
----------------------------

1. បង្កើត Node VideoStreamPlayer ដោយប្រើប្រអប់ Create New Node។
2. ជ្រើសរើស Node VideoStreamPlayer នៅក្នុងផ្ទាំង scene tree ចូលទៅកាន់ inspector ហើយផ្ទុកឯកសារ ``.ogv`` នៅក្នុងលក្ខណៈសម្បត្តិ Stream។

   - ប្រសិនបើអ្នកមិនទាន់មានវីដេអូរបស់អ្នកជាទម្រង់ Ogg Theora នៅឡើយទេ សូមរំលងទៅ
     :ref:`doc_playing_videos_recommended_theora_encoding_settings`។

3. ប្រសិនបើអ្នកចង់ឱ្យវីដេអូចាក់ភ្លាមៗនៅពេលឈុតត្រូវបានផ្ទុក សូមធីក **Autoplay** នៅក្នុង inspector។ ប្រសិនបើមិនចង់ទេ សូមទុក **Autoplay** ឱ្យបិទ ហើយហៅ ``play()`` នៅលើ Node VideoStreamPlayer នៅក្នុង script ដើម្បីចាប់ផ្តើមចាក់នៅពេលដែលចង់បាន។

ការដោះស្រាយការប្តូរទំហំ និងសមាមាត្រទំហំផ្សេងៗគ្នា
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

តាមលំនាំដើម VideoStreamPlayer នឹងត្រូវបានប្តូរទំហំដោយស្វ័យប្រវត្តិដើម្បីឱ្យត្រូវនឹងកម្រិតភាពច្បាស់របស់វីដេអូ។ អ្នកអាចធ្វើឱ្យវាធ្វើតាមការកំណត់ទំហំ :ref:`class_Control` ធម្មតា ដោយបើក **Expand** នៅលើ Node VideoStreamPlayer។

ដើម្បីកែសម្រួលរបៀបដែល Node VideoStreamPlayer ប្តូរទំហំអាស្រ័យលើទំហំបង្អួច សូមកែសម្រួល anchor ដោយប្រើម៉ឺនុយ **Layout** នៅផ្នែកខាងលើនៃ viewport កម្មវិធីកែសម្រួល 2D។ ទោះជាយ៉ាងណាក៏ដោយ ការរៀបចំនេះប្រហែលជាមិនមានអានុភាពគ្រប់គ្រាន់ដើម្បីដោះស្រាយករណីប្រើប្រាស់ទាំងអស់ទេ ដូចជាការចាក់វីដេអូពេញអេក្រង់ដោយមិនធ្វើឱ្យខូចទ្រង់ទ្រាយវីដេអូ (ប៉ុន្តែមានចន្លោះទទេនៅលើគែមជំនួសវិញ)។ សម្រាប់ការគ្រប់គ្រងបន្ថែម អ្នកអាចប្រើ Node :ref:`class_AspectRatioContainer` ដែលត្រូវបានរចនាឡើងដើម្បីដោះស្រាយករណីប្រើប្រាស់ប្រភេទនេះ៖

បន្ថែម Node AspectRatioContainer។ ត្រូវប្រាកដថាវាមិនមែនជាកូនរបស់ Node container ផ្សេងទៀតទេ។ ជ្រើសរើស Node AspectRatioContainer បន្ទាប់មកកំណត់ **Layout** របស់វានៅផ្នែកខាងលើនៃកម្មវិធីកែសម្រួល 2D ទៅ **Full Rect**។ កំណត់ **Ratio** នៅក្នុង Node AspectRatioContainer ឱ្យត្រូវនឹងសមាមាត្រទំហំវីដេអូរបស់អ្នក។ អ្នកអាចប្រើរូបមន្តគណិតវិទ្យានៅក្នុង inspector ដើម្បីជួយខ្លួនឯង។ សូមចងចាំថាត្រូវធ្វើឱ្យ operand មួយជា float។ បើមិនដូច្នេះទេ លទ្ធផលនៃការចែកនឹងតែងតែជា integer។

.. figure:: img/playing_videos_aspect_ratio_container.png
   :figclass: figure-w480
   :align: center
   :alt: លក្ខណៈសម្បត្តិ Ratio របស់ AspectRatioContainer កំពុងត្រូវបានកែប្រែនៅក្នុង inspector នៃកម្មវិធីកែសម្រួល

   វានឹងគណនាទៅជា (ប្រហែល) 1.777778


នៅពេលអ្នកបានកំណត់រចនាសម្ព័ន្ធ AspectRatioContainer រួចរាល់ សូមប្តូរមេនៃ Node VideoStreamPlayer របស់អ្នកឱ្យទៅជាកូនរបស់ Node AspectRatioContainer។ ត្រូវប្រាកដថា **Expand** ត្រូវបានបើកនៅលើ VideoStreamPlayer។ វីដេអូរបស់អ្នកឥឡូវនេះគួរតែពង្រីក/បង្រួមដោយស្វ័យប្រវត្តិដើម្បីឱ្យសមនឹងអេក្រង់ទាំងមូល ខណៈពេលជៀសវាងការខូចទ្រង់ទ្រាយ។

.. seealso::

    សូមមើល :ref:`doc_multiple_resolutions` សម្រាប់គន្លឹះបន្ថែមអំពីការគាំទ្រសមាមាត្រទំហំច្រើននៅក្នុងគម្រោងរបស់អ្នក។

ការបង្ហាញវីដេអូនៅលើផ្ទៃ 3D
~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដោយប្រើ Node VideoStreamPlayer ជាកូនរបស់ Node :ref:`class_SubViewport` វាអាចទៅរួចក្នុងការបង្ហាញ Node 2D ណាមួយនៅលើផ្ទៃ 3D។ ឧទាហរណ៍ នេះអាចត្រូវបានប្រើដើម្បីបង្ហាញផ្ទាំងប៉ាណូមានចលនា នៅពេលដែលចលនាតាមហ្វ្រេមនឹងត្រូវការអង្គចងចាំច្រើនពេក។

នេះអាចត្រូវបានធ្វើតាមជំហានខាងក្រោម៖

1. បង្កើត Node :ref:`class_SubViewport`។ កំណត់ទំហំរបស់វាឱ្យត្រូវនឹងទំហំវីដេអូរបស់អ្នកជាភីកសែល។
2. បង្កើត Node VideoStreamPlayer *ជាកូនរបស់ Node SubViewport* ហើយបញ្ជាក់ផ្លូវវីដេអូនៅក្នុងវា។ ត្រូវប្រាកដថា **Expand** ត្រូវបានបិទ ហើយបើក **Autoplay** ប្រសិនបើចាំបាច់។
3. បង្កើត Node MeshInstance3D ជាមួយធនធាន PlaneMesh ឬ QuadMesh នៅក្នុងលក្ខណៈសម្បត្តិ Mesh របស់វា។ ប្តូរទំហំ mesh ឱ្យត្រូវនឹងសមាមាត្រទំហំវីដេអូ (បើមិនដូច្នេះទេ វានឹងលេចឡើងខូចទ្រង់ទ្រាយ)។
4. បង្កើតធនធាន StandardMaterial3D ថ្មីនៅក្នុងលក្ខណៈសម្បត្តិ **Material Override** នៅក្នុងផ្នែក GeometryInstance3D។
5. បើក **Local To Scene** នៅក្នុងផ្នែក Resource របស់ StandardMaterial3D (នៅខាងក្រោម)។ នេះត្រូវបាន *ទាមទារ* មុនពេលអ្នកអាចប្រើ ViewportTexture នៅក្នុងលក្ខណៈសម្បត្តិ Albedo Texture របស់វា។
6. នៅក្នុង StandardMaterial3D កំណត់លក្ខណៈសម្បត្តិ **Albedo > Texture** ទៅ **New ViewportTexture**។ កែសម្រួលធនធានថ្មីដោយចុចលើវា បន្ទាប់មកបញ្ជាក់ផ្លូវទៅកាន់ Node SubViewport នៅក្នុងលក្ខណៈសម្បត្តិ **Viewport Path**។
7. បើក **Albedo Texture Force sRGB** នៅក្នុង StandardMaterial3D ដើម្បីការពារពណ៌កុំឱ្យស្លេក។
8. ប្រសិនបើផ្ទាំងប៉ាណូត្រូវបញ្ចេញពន្លឺដោយខ្លួនឯង សូមកំណត់ **Shading Mode** ទៅ **Unshaded** ដើម្បីបង្កើនប្រសិទ្ធភាព rendering។

សូមមើល :ref:`doc_viewports` និង
`ការបង្ហាញ GUI in 3D <https://github.com/godotengine/godot-demo-projects/tree/master/viewport/gui_in_3d>`__
សម្រាប់ព័ត៌មានបន្ថែមអំពីការរៀបចំនេះ។

ការចាក់វីដេអូវិលជុំ (Looping a video)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សម្រាប់ការចាក់វីដេអូវិលជុំ លក្ខណៈសម្បត្តិ **Loop** អាចត្រូវបានបើក។ នេះនឹងចាប់ផ្តើមវីដេអូឡើងវិញយ៉ាងរលូននៅពេលវាឈានដល់ទីបញ្ចប់។

សូមចំណាំថាការកំណត់ការកំណត់គម្រោង **Video Delay Compensation** ទៅតម្លៃមិនមែនសូន្យអាចធ្វើឱ្យរង្វិលជុំរបស់អ្នកមិនរលូន ព្រោះការធ្វើសមកាលកម្មសំឡេង និងវីដេអូកើតឡើងនៅដើមនៃរង្វិលជុំនីមួយៗដែលបណ្តាលឱ្យមានការបាត់ហ្វ្រេមម្តងម្កាល។ កំណត់ **Video Delay Compensation** នៅក្នុងការកំណត់គម្រោងរបស់អ្នកទៅ **0** ដើម្បីជៀសវាងបញ្ហាធ្លាក់ហ្វ្រេម។

លក្ខខណ្ឌនៃការ decode វីដេអូ និងកម្រិតភាពច្បាស់ដែលបានណែនាំ
--------------------------------------------------------------

ការ decode វីដេអូត្រូវបានអនុវត្តនៅលើ CPU ព្រោះ GPU មិនមាន hardware acceleration សម្រាប់ decode វីដេអូ Theora ទេ។ CPU កុំព្យូទ័រលើតុទំនើបអាច decode វីដេអូ Ogg Theora នៅកម្រិត 1440p @ 60 FPS ឬច្រើនជាងនេះ ប៉ុន្តែ CPU ទូរស័ព្ទកម្រិតទាបទំនងជានឹងពិបាកជាមួយវីដេអូកម្រិតភាពច្បាស់ខ្ពស់។

ដើម្បីធានាថាវីដេអូរបស់អ្នក decode បានយ៉ាងរលូននៅលើផ្នែករឹងចម្រុះ៖

- នៅពេលអភិវឌ្ឍហ្គេមសម្រាប់វេទិកាកុំព្យូទ័រលើតុ វាត្រូវបានណែនាំឱ្យ encode នៅកម្រិត 1080p ច្រើនបំផុត (ល្អបំផុតនៅ 30 FPS)។ មនុស្សភាគច្រើននៅតែប្រើអេក្រង់កម្រិតភាពច្បាស់ 1080p ឬទាបជាងនេះ ដូច្នេះការ encode វីដេអូកម្រិតភាពច្បាស់ខ្ពស់ជាងនេះប្រហែលជាមិនសមនឹងទំហំឯកសារដែលកើនឡើង និងតម្រូវការ CPU នោះទេ។
- នៅពេលអភិវឌ្ឍហ្គេមសម្រាប់វេទិកាទូរស័ព្ទ ឬគេហទំព័រ វាត្រូវបានណែនាំឱ្យ encode នៅកម្រិត 720p ច្រើនបំផុត (ល្អបំផុតនៅ 30 FPS ឬទាបជាងនេះ)។ ភាពខុសគ្នានៃរូបភាពរវាងវីដេអូ 720p និង 1080p នៅលើឧបករណ៍ចល័តជាធម្មតាមិនសូវកត់សម្គាល់នោះទេ។

ដែនកំណត់នៃការចាក់ឡើងវិញ (Playback limitations)
-----------------------------------------------

មានដែនកំណត់មួយចំនួនជាមួយនឹងការអនុវត្តបច្ចុប្បន្ននៃការចាក់វីដេអូនៅក្នុង Godot៖

- ការ stream វីដេអូពី URL មិនត្រូវបានគាំទ្រទេ។
- មានតែលទ្ធផលសំឡេង mono និង stereo ប៉ុណ្ណោះដែលត្រូវបានគាំទ្រ។ វីដេអូដែលមានឆានែលសំឡេង 4, 5.1 និង 7.1 ត្រូវបានគាំទ្រ ប៉ុន្តែត្រូវបានបញ្ចូលចុះទៅជា stereo (down-mixed)។

.. _doc_playing_videos_recommended_theora_encoding_settings:

ការកំណត់ការ encode Theora ដែលបានណែនាំ
--------------------------------------

ដំបូន្មានមួយគឺ **ជៀសវាងការពឹងផ្អែកលើកម្មវិធីនាំចេញ Ogg Theora ដែលភ្ជាប់មកជាមួយ** (ភាគច្រើន)។
មានហេតុផល 2 យ៉ាងដែលអ្នកប្រហែលជាចង់ជ្រើសរើសប្រើកម្មវិធីខាងក្រៅដើម្បី encode វីដេអូរបស់អ្នក៖

- កម្មវិធីមួយចំនួនដូចជា Blender អាច render ទៅជា Ogg Theora បាន។ ទោះជាយ៉ាងណាក៏ដោយ ការកំណត់គុណភាពលំនាំដើមជាធម្មតាទាបណាស់តាមស្តង់ដារបច្ចុប្បន្ន។ អ្នកប្រហែលជាអាចបង្កើនជម្រើសគុណភាពនៅក្នុងកម្មវិធីដែលអ្នកកំពុងប្រើ ប៉ុន្តែអ្នកអាចយល់ថាលទ្ធផលគុណភាពនៅតែមិនល្អដូចបំណង (ធៀបនឹងទំហំឯកសារដែលកើនឡើង)។ ជាធម្មតានេះមានន័យថាកម្មវិធីគាំទ្រតែការ encode ទៅជាអត្រាប៊ីតថេរ (CBR) ជំនួសឱ្យអត្រាប៊ីតប្រែប្រួល (VBR)។ ការ encode បែប VBR គួរតែត្រូវបានផ្តល់អាទិភាពក្នុងសេណារីយ៉ូភាគច្រើន ព្រោះវាផ្តល់នូវសមាមាត្រគុណភាពធៀបនឹងទំហំឯកសារកាន់តែប្រសើរ។
- កម្មវិធីផ្សេងទៀតមួយចំនួនមិនអាច render ទៅជា Ogg Theora បានទាល់តែសោះ។

ក្នុងករណីនេះ អ្នកអាច **render វីដេអូទៅជាទម្រង់គុណភាពខ្ពស់កណ្តាល** (ដូចជាវីដេអូ H.264 កម្រិត bitrate ខ្ពស់) បន្ទាប់មក re-encode វាទៅជា Ogg Theora។ តាមឧត្តមគតិ អ្នកគួរតែប្រើទម្រង់ lossless ឬមិនបានបង្ហាប់ជាទម្រង់កណ្តាល ដើម្បីបង្កើនគុណភាពនៃវីដេអូ Ogg Theora លទ្ធផលឱ្យបានអតិបរមា ប៉ុន្តែវាអាចត្រូវការទំហំថាសច្រើន។

`FFmpeg <https://ffmpeg.org/>`__ (CLI) គឺជាឧបករណ៍ open source ដ៏ពេញនិយមសម្រាប់គោលបំណងនេះ។ FFmpeg ពិបាករៀន ប៉ុន្តែវាជាឧបករណ៍ដ៏មានឥទ្ធិពល។

ខាងក្រោមនេះជាឧទាហរណ៍ពាក្យបញ្ជា FFmpeg ដើម្បីបំប្លែងវីដេអូ MP4 ទៅជា Ogg Theora។ ដោយសារ FFmpeg គាំទ្រទម្រង់បញ្ចូលជាច្រើន អ្នកគួរតែអាចប្រើពាក្យបញ្ជាខាងក្រោមជាមួយទម្រង់វីដេអូបញ្ចូលស្ទើរតែទាំងអស់ (AVI, MOV, WebM, …)។

.. note::

   ត្រូវប្រាកដថាច្បាប់ចម្លង FFmpeg របស់អ្នកត្រូវបាន compile ជាមួយការគាំទ្រ libtheora និង libvorbis។ អ្នកអាចពិនិត្យមើលវាដោយដំណើរការ ``ffmpeg`` ដោយគ្មាន argument ណាមួយ បន្ទាប់មកមើលបន្ទាត់ ``configuration:`` នៅក្នុងលទ្ធផលពាក្យបញ្ជា។

.. warning::

   ការចេញផ្សាយ FFmpeg ផ្លូវការបច្ចុប្បន្នមានកំហុសមួយចំនួននៅក្នុង Ogg/Theora multiplexer របស់ពួកគេ។ វាត្រូវបានណែនាំយ៉ាងខ្លាំងឱ្យប្រើ static daily builds ចុងក្រោយបំផុតមួយ ឬ build ពី master branch របស់ពួកគេដើម្បីទទួលបានការជួសជុលចុងក្រោយបំផុត។

   នៅលើ Windows ត្រូវប្រាកដថាប្រើ FFmpeg ប្រភេទ 32-bit builds។ Windows 64-bit builds មានបញ្ហាដែលគេស្គាល់ជាមួយការ encode Theora ដែលបណ្តាលឱ្យមានស្នាមខូចរូបភាព (artifacts) នៅក្នុងឯកសារលទ្ធផល។

ការធ្វើឱ្យមានតុល្យភាពរវាងគុណភាព និងទំហំឯកសារ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

កម្រិត **គុណភាពវីដេអូ (video quality)** (``-q:v``) ត្រូវតែស្ថិតនៅចន្លោះ ``1`` និង ``10``។ គុណភាព ``6`` គឺជាការសម្របសម្រួលដ៏ល្អរវាងគុណភាព និងទំហំឯកសារ។ ប្រសិនបើ encode នៅកម្រិតភាពច្បាស់ខ្ពស់ (ដូចជា 1440p ឬ 4K) អ្នកប្រហែលជាចង់បន្ថយ ``-q:v`` ទៅ ``5`` ដើម្បីរក្សាទំហំឯកសារឱ្យសមហេតុផល។ ដោយសារដង់ស៊ីតេភីកសែលខ្ពស់ជាងនៅលើវីដេអូ 1440p ឬ 4K ការកំណត់គុណភាពទាបជាងនៅកម្រិតភាពច្បាស់ខ្ពស់នឹងមើលទៅស្អាតដូច ឬស្អាតជាងវីដេអូកម្រិតភាពច្បាស់ទាប។

កម្រិត **គុណភាពសំឡេង (audio quality)** (``-q:a``) ត្រូវតែស្ថិតនៅចន្លោះ ``-1`` និង ``10``។ គុណភាព ``6`` ផ្តល់នូវការសម្របសម្រួលដ៏ល្អរវាងគុណភាព និងទំហំឯកសារ។ ផ្ទុយពីគុណភាពវីដេអូ ការបង្កើនគុណភាពសំឡេងមិនបង្កើនទំហំឯកសារលទ្ធផលច្រើននោះទេ។ ដូច្នេះ ប្រសិនបើអ្នកចង់បានសំឡេងស្អាតបំផុតតាមដែលអាចធ្វើបាន អ្នកអាចបង្កើនវាទៅ ``9`` ដើម្បីទទួលបានសំឡេង *ស្ទើរតែមិនបាត់បង់គុណភាព (perceptually lossless)*។ នេះមានតម្លៃជាពិសេសប្រសិនបើឯកសារបញ្ចូលរបស់អ្នកប្រើការបង្ហាប់សំឡេងបែប lossy រួចហើយ។ សំឡេងគុណភាពខ្ពស់ជាងពិតជាបង្កើនការប្រើប្រាស់ CPU របស់ decoder ដូច្នេះវាអាចនាំឱ្យដាច់សំឡេងក្នុងករណីប្រព័ន្ធផ្ទុកធ្ងន់។ សូមមើល
`ទំព័រនេះ <https://wiki.hydrogenaud.io/index.php?title=Recommended_Ogg_Vorbis#Recommended_Encoder_Settings>`__
សម្រាប់តារាងដែលរាយការកំណត់គុណភាពសំឡេង Ogg Vorbis និងអត្រាប៊ីតប្រែប្រួលរៀងៗខ្លួន។

**ទំហំ GOP (Group of Pictures)** (``-g:v``) គឺជាចន្លោះពេលអតិបរមារវាង keyframe។ ការបង្កើនតម្លៃនេះអាចកែលម្អការបង្ហាប់ដោយស្ទើរតែគ្មានផលប៉ះពាល់ដល់គុណភាពឡើយ។ ទំហំលំនាំដើម (``12``) ទាបពេកសម្រាប់ប្រភេទមាតិកាភាគច្រើន ដូច្នេះវាត្រូវបានណែនាំឱ្យប្រើតម្លៃ GOP ខ្ពស់ជាងមុនពេលកាត់បន្ថយគុណភាពវីដេអូ។ ទោះជាយ៉ាងណាក៏ដោយ អត្ថប្រយោជន៍នៃការបង្ហាប់នឹងថយចុះនៅពេលទំហំ GOP កើនឡើង។ តម្លៃចន្លោះពី ``64`` និង ``512`` ជាធម្មតាផ្តល់នូវការបង្ហាប់ល្អបំផុត។

.. note::

   ទំហំ GOP ខ្ពស់ជាងនឹងបង្កើនរយៈពេល seek អតិបរមា ជាមួយនឹងការកើនឡើងភ្លាមៗនៅពេលលើសពីស្វ័យគុណនៃពីរដែលចាប់ផ្តើមពី ``64``។ រយៈពេល seek អតិបរមាជាមួយទំហំ GOP ``65`` អាចយូរជាងទំហំ GOP ``64`` ស្ទើរតែពីរដង អាស្រ័យលើល្បឿន decode។

FFmpeg៖ បំប្លែងខណៈពេលរក្សាកម្រិតភាពច្បាស់វីដេអូដើម
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ពាក្យបញ្ជាខាងក្រោមបំប្លែងវីដេអូខណៈពេលរក្សាកម្រិតភាពច្បាស់ដើមរបស់វា។ អត្រាប៊ីតរបស់វីដេអូ និងសំឡេងនឹងប្រែប្រួលដើម្បីបង្កើនគុណភាពឱ្យបានអតិបរមា ខណៈពេលសន្សំទំហំនៅក្នុងផ្នែកនៃវីដេអូ/សំឡេងដែលមិនត្រូវការអត្រាប៊ីតខ្ពស់ (ដូចជាឈុតស្ងៀម)។

::

    ffmpeg -i input.mp4 -q:v 6 -q:a 6 -g:v 64 output.ogv

FFmpeg៖ ប្តូរទំហំវីដេអូ រួចបំប្លែងវា
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ពាក្យបញ្ជាខាងក្រោមប្តូរទំហំវីដេអូឱ្យមានកម្ពស់ 720 ភីកសែល (720p) ខណៈពេលរក្សាសមាមាត្រទំហំដែលមានស្រាប់របស់វា។ វាជួយកាត់បន្ថយទំហំឯកសារយ៉ាងខ្លាំងប្រសិនបើប្រភពត្រូវបានថតនៅកម្រិតភាពច្បាស់ខ្ពស់ជាង 720p៖

::

    ffmpeg -i input.mp4 -vf "scale=-1:720" -q:v 6 -q:a 6 -g:v 64 output.ogv


.. Chroma Key Functionality Documentation

វីដេអូ Chroma Key (Chroma Key Videos)
--------------------------------------

Chroma key ដែលត្រូវបានគេស្គាល់ជាទូទៅថាជាឥទ្ធិពល "អេក្រង់បៃតង (green screen)" ឬ "អេក្រង់ខៀវ (blue screen)" អនុញ្ញាតឱ្យអ្នកលុបពណ៌ជាក់លាក់មួយចេញពីរូបភាព ឬវីដេអូ ហើយជំនួសវាដោយផ្ទៃខាងក្រោយផ្សេងទៀត។ ឥទ្ធិពលនេះត្រូវបានប្រើប្រាស់យ៉ាងទូលំទូលាយក្នុងការផលិតវីដេអូដើម្បីផ្សំធាតុផ្សេងៗចូលគ្នាយ៉ាងរលូន។

   .. image:: img/chroma_key_video.webp

យើងនឹងសម្រេចបានឥទ្ធិពល chroma key ដោយការសរសេរ shader ផ្ទាល់ខ្លួននៅក្នុង GDScript និងប្រើ Node ``VideoStreamPlayer`` ដើម្បីបង្ហាញមាតិកាវីដេអូ។

ការរៀបចំឈុត (Scene Setup)
~~~~~~~~~~~~~~~~~~~~~~~~~

ត្រូវប្រាកដថាឈុតមាន Node ``VideoStreamPlayer`` ដើម្បីចាក់វីដេអូ និង Node ``Control`` ដើម្បីផ្ទុកធាតុ UI សម្រាប់គ្រប់គ្រងឥទ្ធិពល chroma key។

   .. image:: img/chroma_key_scene.webp

ការសរសេរ Custom Shader
~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីអនុវត្តឥទ្ធិពល chroma key សូមធ្វើតាមជំហានទាំងនេះ៖

1. ជ្រើសរើស Node ``VideoStreamPlayer`` នៅក្នុងឈុត ហើយចូលទៅកាន់លក្ខណៈសម្បត្តិរបស់វា។ នៅក្រោម :menu:`CanvasItem > Material` បង្កើត shader ថ្មីមួយឈ្មោះថា "ChromaKeyShader.gdshader"។

2. នៅក្នុងឯកសារ "ChromaKeyShader.gdshader" សូមសរសេរកូដ custom shader ដូចបង្ហាញខាងក្រោម៖

.. code-block:: glsl

   shader_type canvas_item;

   // Uniform variables for chroma key effect
   uniform vec3 chroma_key_color : source_color = vec3(0.0, 1.0, 0.0);
   uniform float pickup_range : hint_range(0.0, 1.0) = 0.1;
   uniform float fade_amount : hint_range(0.0, 1.0) = 0.1;

   void fragment() {
       // Get the color from the texture at the given UV coordinates
       vec4 color = texture(TEXTURE, UV);

       // Calculate the distance between the current color and the chroma key color
       float distance = length(color.rgb - chroma_key_color);

       // If the distance is within the pickup range, discard the pixel
       // the lesser the distance more likely the colors are
       if (distance <= pickup_range) {
           discard;
       }

       // Calculate the fade factor based on the pickup range and fade amount
       float fade_factor = smoothstep(pickup_range, pickup_range + fade_amount, distance);

       // Set the output color with the original RGB values and the calculated fade factor
       COLOR = vec4(color.rgb, fade_factor);
   }

Shader ប្រើការគណនាចម្ងាយដើម្បីកំណត់ភីកសែលដែលនៅជិតពណ៌ chroma key ហើយបោះបង់ពួកវាចោល ដែលលុបពណ៌ដែលបានជ្រើសរើសចេញយ៉ាងមានប្រសិទ្ធភាព។ ភីកសែលដែលនៅឆ្ងាយជាងបន្តិចពីពណ៌ chroma key ត្រូវបានបន្ថយភាពច្បាស់ (faded) ដោយផ្អែកលើ fade_factor ដែលលាយពួកវាយ៉ាងរលូនជាមួយពណ៌ជុំវិញ។ ដំណើរការនេះបង្កើតឥទ្ធិពល chroma key ដែលចង់បាន ដែលធ្វើឱ្យវាមើលទៅដូចជាផ្ទៃខាងក្រោយត្រូវបានជំនួសដោយរូបភាព ឬវីដេអូផ្សេងទៀត។

កូដខាងលើតំណាងឱ្យការបង្ហាញដ៏សាមញ្ញនៃ Chroma Key shader ហើយអ្នកប្រើប្រាស់អាចកែសម្រួលវាតាមតម្រូវការជាក់លាក់របស់ពួកគេ។

ឧបករណ៍គ្រប់គ្រង UI (UI Controls)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីអនុញ្ញាតឱ្យអ្នកប្រើប្រាស់កែសម្រួលឥទ្ធិពល chroma key ក្នុងពេលជាក់ស្តែង យើងបានបង្កើតរបាររំកិល (sliders) នៅក្នុង Node ``Control``។ Script របស់ Node ``Control`` មានអនុគមន៍ដូចខាងក្រោម៖

.. tabs::
 .. code-tab:: gdscript

    extends Control

    func _on_color_picker_button_color_changed(color):
        # Update the "chroma_key_color" shader parameter of the VideoStreamPlayer's material.
        $VideoStreamPlayer.material.set("shader_parameter/chroma_key_color", color)

    func _on_h_slider_value_changed(value):
        # Update the "pickup_range" shader parameter of the VideoStreamPlayer's material.
        $VideoStreamPlayer.material.set("shader_parameter/pickup_range", value)

    func _on_h_slider_2_value_changed(value):
        # Update the "fade_amount" shader parameter of the VideoStreamPlayer's material.
        $VideoStreamPlayer.material.set("shader_parameter/fade_amount", value)

   func _on_video_stream_player_finished():
        # Restart the video playback when it's finished.
        $VideoStreamPlayer.play()

 .. code-tab:: csharp

    using Godot;

    public partial class MyControl : Control
    {
        private VideoStreamPlayer _videoStreamPlayer;

        public override void _Ready()
        {
            _videoStreamPlayer = GetNode<VideoStreamPlayer>("VideoStreamPlayer");
        }

        private void OnColorPickerButtonColorChanged(Color color)
        {
            // Update the "chroma_key_color" shader parameter of the VideoStreamPlayer's material.
            _videoStreamPlayer.Material.Set("shader_parameter/chroma_key_color", color);
        }

        private void OnHSliderValueChanged(double value)
        {
            // Update the "pickup_range" shader parameter of the VideoStreamPlayer's material.
            _videoStreamPlayer.Material.Set("shader_parameter/pickup_range", value);
        }

        private void OnHSlider2ValueChanged(double value)
        {
            // Update the "fade_amount" shader parameter of the VideoStreamPlayer's material.
            _videoStreamPlayer.Material.Set("shader_parameter/fade_amount", value);
        }

        private void OnVideoStreamPlayerFinished()
        {
            // Restart the video playback when it's finished.
            _videoStreamPlayer.Play();
        }
    }

ត្រូវប្រាកដផងដែរថាជួរនៃរបាររំកិលគឺសមរម្យ ការកំណត់របស់យើងគឺ៖

   .. image:: img/slider_range.webp

ការគ្រប់គ្រង Signal (Signal Handling)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ភ្ជាប់ signal ដែលសមរម្យពីធាតុ UI ទៅកាន់ script របស់ Node ``Control`` ដែលអ្នកបានបង្កើតនៅក្នុង script របស់ Node ``Control`` ដើម្បីគ្រប់គ្រងឥទ្ធិពល chroma key។ កម្មវិធីដោះស្រាយ signal ទាំងនេះនឹងធ្វើបច្ចុប្បន្នភាព uniform variables របស់ shader ដើម្បីឆ្លើយតបទៅនឹងការបញ្ចូលរបស់អ្នកប្រើប្រាស់។

រក្សាទុក ហើយដំណើរការឈុតដើម្បីមើលឥទ្ធិពល chroma key ក្នុងសកម្មភាព! ជាមួយនឹងឧបករណ៍គ្រប់គ្រង UI ដែលបានផ្តល់ជូន ឥឡូវនេះអ្នកអាចកែសម្រួលពណ៌ chroma key, pickup range និង fade amount ក្នុងពេលជាក់ស្តែង ដោយសម្រេចបាននូវមុខងារ chroma key ដែលចង់បានសម្រាប់មាតិកាវីដេអូរបស់អ្នក។
