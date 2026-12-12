.. _doc_compiling_with_dotnet:

ការចងក្រងជាមួយ .NET
===================

.. highlight:: shell

តម្រូវការ
---------

- `.NET SDK 10.0+ <https://dotnet.microsoft.com/download>`_

  អ្នកអាចប្រើ ``dotnet --info`` ដើម្បីពិនិត្យមើលថាតើកំណែ .NET SDK ណាខ្លះត្រូវបានដំឡើង។

ការបើកដំណើរការម៉ូឌុល .NET
--------------------------

.. note:: ពីមុនមក ការគាំទ្រ C# សម្រាប់ Godot បានប្រើប្រាស់
          `Mono <https://www.mono-project.com/>`_ runtime ជំនួសឱ្យ
          `.NET Runtime <https://github.com/dotnet/runtime>`_ ហើយនៅផ្នែកខាងក្នុង
          អ្វីៗជាច្រើននៅតែមានឈ្មោះថា ``mono`` ជំនួសឱ្យ ``dotnet`` ឬ
          ត្រូវបានហៅថា ``mono`` ដដែល។

ដោយលំនាំដើម ម៉ូឌុល .NET ត្រូវបានបិទនៅពេលបង្កើត។ ដើម្បីបើកដំណើរការវា សូមបន្ថែម
ជម្រើស ``module_mono_enabled=yes`` ទៅក្នុងបន្ទាត់ពាក្យបញ្ជា SCons ខណៈពេលដែល
អនុវត្តតាមការណែនាំសម្រាប់ការបង្កើត Godot binaries ដែលអ្នកចង់បាន។

ការបង្កើត glue
--------------

ផ្នែកខ្លះនៃកូដប្រភពរបស់ managed libraries ត្រូវបានបង្កើតចេញពី ClassDB។
ឯកសារកូដប្រភពទាំងនេះត្រូវតែបង្កើតជាមុនសិន មុនពេលបង្កើត managed libraries។
ពួកវាអាចត្រូវបានបង្កើតដោយ Godot editor binary ណាមួយដែលបានបើក .NET ដោយដំណើរការវាជាមួយ
ប៉ារ៉ាម៉ែត្រ ``--headless --generate-mono-glue`` បន្តដោយទីតាំងទៅកាន់
ថតលទ្ធផល។
ទីតាំងនេះត្រូវតែជា ``modules/mono/glue`` នៅក្នុងថត Godot៖

::

    <godot_binary> --headless --generate-mono-glue modules/mono/glue

ពាក្យបញ្ជានេះនឹងប្រាប់ Godot ឱ្យបង្កើត C# bindings សម្រាប់ Godot API នៅ
``modules/mono/glue/GodotSharp/GodotSharp/Generated`` និង C# bindings សម្រាប់
ឧបករណ៍កម្មវិធីកែសម្រួលនៅ ``modules/mono/glue/GodotSharp/GodotSharpEditor/Generated``។
នៅពេលឯកសារទាំងនេះត្រូវបានបង្កើតរួច អ្នកអាចបង្កើត managed libraries របស់ Godot សម្រាប់
គោលដៅទាំងអស់ដែលអ្នកចង់បាន ដោយមិនចាំបាច់ធ្វើដំណើរការនេះម្តងទៀតឡើយ។

``<godot_binary>`` សំដៅលើ editor binary ដែលអ្នកបានចងក្រងជាមួយម៉ូឌុល .NET
ដែលបានបើកដំណើរការ។ ឈ្មោះពិតប្រាកដរបស់វានឹងខុសគ្នាអាស្រ័យលើប្រព័ន្ធ និងការកំណត់រចនាសម្ព័ន្ធរបស់អ្នក ប៉ុន្តែ
គួរតែមានទម្រង់ ``bin/godot.<platform>.editor.<arch>.mono`` ឧទាហរណ៍
``bin/godot.linuxbsd.editor.x86_64.mono`` ឬ
``bin/godot.windows.editor.x86_32.mono.exe``។ សូមប្រុងប្រយ័ត្នជាពិសេសចំពោះ
ផ្នែកបន្ថែម **.mono**! ប្រសិនបើអ្នកធ្លាប់បានចងក្រង Godot ដោយគ្មានការគាំទ្រ .NET ពីមុនមក
អ្នកប្រហែលជាមាន binaries ដែលមានឈ្មោះស្រដៀងគ្នាដោយគ្មានផ្នែកបន្ថែមនេះ។ binaries ទាំងនោះមិនអាច
ប្រើដើម្បីបង្កើត .NET glue បានទេ។

.. note:: កូដប្រភព glue ត្រូវតែបង្កើតឡើងវិញរាល់ពេលដែល API ដែលបានចុះបញ្ជីក្នុង ClassDB
          មានការផ្លាស់ប្តូរ។ ឧទាហរណ៍ នៅពេលដែល method ថ្មីមួយត្រូវបានចុះបញ្ជីទៅក្នុង
          scripting API ឬប៉ារ៉ាម៉ែត្រមួយនៃ method បែបនោះមានការផ្លាស់ប្តូរ។
          Godot នឹងបង្ហាញកំហុសនៅពេលចាប់ផ្តើម ប្រសិនបើមានភាពមិនស៊ីគ្នានៃ API
          រវាង ClassDB និងកូដប្រភព glue។

ការបង្កើត managed libraries
---------------------------

នៅពេលអ្នកបានបង្កើត .NET glue រួចហើយ អ្នកអាចបង្កើត managed libraries ដោយប្រើ
ស្គ្រីប ``build_assemblies.py``៖

::

    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir=./bin

ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន ថត ``GodotSharp`` ដែលមានផ្ទុក managed
libraries គួរតែត្រូវបានបង្កើតនៅក្នុងថត ``bin``។

.. note:: ដោយលំនាំដើម រាល់ការបង្កើតសម្រាប់ការអភិវឌ្ឍទាំងអស់ប្រើលេខកំណែដូចគ្នា ដែលអាច
          បង្កបញ្ហាមួយចំនួនជាមួយនឹងការរក្សាទុកក្នុង cache នៃកញ្ចប់ NuGet។ ដើម្បីដោះស្រាយ
          បញ្ហានេះ សូមប្រើ ``GODOT_VERSION_STATUS`` ដើម្បីផ្តល់កំណែពិសេសមួយដល់ការបង្កើតនីមួយៗ
          ឬលុប ``GodotNuGetFallbackFolder`` បន្ទាប់ពីការបង្កើតនីមួយៗ ដើម្បី
          សម្អាត package cache។

ខុសពីការបង្កើត Godot "បែបធម្មតា" នៅពេលបង្កើតដោយបើកម៉ូឌុល .NET
(និងអាស្រ័យលើប្រព័ន្ធគោលដៅ) ថតទិន្នន័យមួយអាចត្រូវបានបង្កើតឡើងទាំង
សម្រាប់កម្មវិធីកែសម្រួល និងសម្រាប់គម្រោងដែលបាននាំចេញ។ ថតនេះមានសារៈសំខាន់សម្រាប់
ដំណើរការត្រឹមត្រូវ ហើយត្រូវតែចែកចាយរួមគ្នាជាមួយ Godot។
ព័ត៌មានលម្អិតបន្ថែមអំពីថតនេះមាននៅក្នុង
:ref:`ថតទិន្នន័យ <compiling_with_dotnet_data_directory>`។

ប្រព័ន្ធសម្រាប់បង្កើត
~~~~~~~~~~~~~~~~~~~~~

ផ្តល់អាគុយម៉ង់ ``--godot-platform=<platform>`` ដើម្បីគ្រប់គ្រងថាតើ libraries ត្រូវបានបង្កើតឡើង
សម្រាប់ប្រព័ន្ធជាក់លាក់ណាមួយ។ មិនបាច់ដាក់អាគុយម៉ង់នេះទេ ដើម្បីបង្កើតសម្រាប់
ប្រព័ន្ធបច្ចុប្បន្ន។

បច្ចុប្បន្ន ជម្រើសនេះគ្រប់គ្រងតែការបញ្ចូលការគាំទ្រសម្រាប់ Visual Studio ជា
កម្មវិធីកែសម្រួលខាងក្រៅប៉ុណ្ណោះ ចំណែកឯ libraries ផ្សេងទៀតគឺដូចគ្នាទាំងអស់។

កញ្ចប់ NuGet
~~~~~~~~~~~~

API assemblies, source generators និង custom MSBuild project SDK ត្រូវបាន
ចែកចាយជាកញ្ចប់ NuGet។ ដំណើរការនេះមានតម្លាភាពចំពោះអ្នកប្រើប្រាស់ ប៉ុន្តែវាអាច
ធ្វើឱ្យមានភាពស្មុគស្មាញខ្លះក្នុងអំឡុងពេលអភិវឌ្ឍ។

ដើម្បីប្រើប្រាស់ Godot ជាមួយនឹងកំណែអភិវឌ្ឍន៍នៃកញ្ចប់ទាំងនោះ ប្រភព NuGet ក្នុងមូលដ្ឋាន (local NuGet source)
ត្រូវតែត្រូវបានបង្កើតឡើង ជាកន្លែងដែល MSBuild អាចស្វែងរកពួកវាបាន។

ដំបូង សូមជ្រើសរើសទីតាំងសម្រាប់ប្រភព NuGet ក្នុងមូលដ្ឋាន។ ប្រសិនបើអ្នកមិនមាន
ចំណូលចិត្តជាក់លាក់ទេ សូមបង្កើតថតទទេមួយនៅទីតាំងណែនាំណាមួយដូចខាងក្រោម៖

- នៅលើ Windows៖ ``C:\Users\<username>\MyLocalNugetSource``
- នៅលើ Linux, \*BSD ។ល។៖ ``~/MyLocalNugetSource``

ទីតាំងនេះត្រូវបានសំដៅនៅពេលក្រោយថាជា ``<my_local_source>``។

បន្ទាប់ពីជ្រើសរើសថតរួច សូមដំណើរការពាក្យបញ្ជា .NET CLI នេះ ដើម្បីកំណត់រចនាសម្ព័ន្ធ NuGet ឱ្យប្រើ
ប្រភពក្នុងមូលដ្ឋានរបស់អ្នក៖

::

    dotnet nuget add source <my_local_source> --name MyLocalNugetSource

នៅពេលអ្នកដំណើរការស្គ្រីប ``build_assemblies.py`` សូមបញ្ជូន ``<my_local_source>`` ទៅកាន់
ជម្រើស ``--push-nupkgs-local``៖

::

    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir ./bin --push-nupkgs-local <my_local_source>

ជម្រើសនេះធានាថាកញ្ចប់នានានឹងត្រូវបានបន្ថែមទៅក្នុងប្រភព NuGet ក្នុងមូលដ្ឋានដែលបានបញ្ជាក់
ហើយកំណែដែលមានជម្លោះនៃកញ្ចប់ត្រូវបានដកចេញពី NuGet
cache។ វាត្រូវបានណែនាំឱ្យប្រើជម្រើសនេះជានិច្ចនៅពេលបង្កើត C# solutions
ក្នុងអំឡុងពេលអភិវឌ្ឍ ដើម្បីជៀសវាងកំហុសឆ្គង។

ការបង្កើតដោយមិនពឹងផ្អែកលើមុខងារដែលឈប់ប្រើ (NO_DEPRECATED)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលបង្កើត Godot ដោយគ្មានថ្នាក់ និងអនុគមន៍ដែលឈប់ប្រើ ពោលគឺអាគុយម៉ង់ ``deprecated=no``
សម្រាប់ scons នោះ managed libraries ក៏ត្រូវតែបង្កើតដោយគ្មានភាពអាស្រ័យលើកូដដែលឈប់ប្រើផងដែរ។
ការងារនេះត្រូវធ្វើដោយបញ្ជូនអាគុយម៉ង់ ``--no-deprecated``៖

::

    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir ./bin --push-nupkgs-local <my_local_source> --no-deprecated

ការគាំទ្រ Double Precision (REAL_T_IS_DOUBLE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅពេលបង្កើត Godot ដោយមានការគាំទ្រ double precision ពោលគឺអាគុយម៉ង់ ``precision=double``
សម្រាប់ scons នោះ managed libraries ត្រូវតែកែសម្រួលឱ្យត្រូវគ្នាដោយបញ្ជូន
អាគុយម៉ង់ ``--precision=double``៖

::

    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir ./bin --push-nupkgs-local <my_local_source> --precision=double

ឧទាហរណ៍
-------

ឧទាហរណ៍ (Windows)
~~~~~~~~~~~~~~~~~

::

    # Build editor binary
    scons platform=windows target=editor module_mono_enabled=yes
    # Build export templates
    scons platform=windows target=template_debug module_mono_enabled=yes
    scons platform=windows target=template_release module_mono_enabled=yes

    # Generate glue sources
    bin/godot.windows.editor.x86_64.mono --headless --generate-mono-glue modules/mono/glue
    # Build .NET assemblies
    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir ./bin --push-nupkgs-local <my_local_source> --godot-platform=windows


ឧទាហរណ៍ (Linux, \*BSD)
~~~~~~~~~~~~~~~~~~~~~~

::

    # Build editor binary
    scons platform=linuxbsd target=editor module_mono_enabled=yes
    # Build export templates
    scons platform=linuxbsd target=template_debug module_mono_enabled=yes
    scons platform=linuxbsd target=template_release module_mono_enabled=yes

    # Generate glue sources
    bin/godot.linuxbsd.editor.x86_64.mono --headless --generate-mono-glue modules/mono/glue
    # Generate binaries
    ./modules/mono/build_scripts/build_assemblies.py --godot-output-dir ./bin --push-nupkgs-local <my_local_source> --godot-platform=linuxbsd

.. _compiling_with_dotnet_data_directory:

ថតទិន្នន័យ
----------

ថតទិន្នន័យគឺជាភាពអាស្រ័យមួយសម្រាប់ Godot binaries ដែលបានបង្កើតដោយបើកម៉ូឌុល .NET។
វាមានផ្ទុកឯកសារសំខាន់ៗសម្រាប់ដំណើរការត្រឹមត្រូវរបស់ Godot។ វាត្រូវតែ
ចែកចាយរួមគ្នាជាមួយឯកសារប្រតិបត្តិរបស់ Godot។

កម្មវិធីកែសម្រួល (Editor)
~~~~~~~~~~~~~~~~~~~~~~~~~

ឈ្មោះនៃថតទិន្នន័យសម្រាប់ Godot editor នឹងតែងតែជា
``GodotSharp``។ ថតនេះមានផ្ទុកថតរង ``Api`` ដែលមាន Godot
API assemblies និងថតរង ``Tools`` ដែលមានឧបករណ៍ចាំបាច់ដោយ
កម្មវិធីកែសម្រួល ដូចជា ``GodotTools`` assemblies និងភាពអាស្រ័យរបស់វា។

នៅលើ macOS ប្រសិនបើ Godot editor ត្រូវបានចែកចាយជា bundle ថត ``GodotSharp``
អាចត្រូវបានដាក់នៅក្នុងថត ``<bundle_name>.app/Contents/Resources/``
នៅខាងក្នុង bundle។

គំរូនាំចេញ (Export templates)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ថតទិន្នន័យសម្រាប់គម្រោងដែលបាននាំចេញត្រូវបានបង្កើតដោយកម្មវិធីកែសម្រួលក្នុងអំឡុងពេល
នាំចេញ។ វាមានឈ្មោះថា ``data_<APPNAME>_<ARCH>`` ដែល ``<APPNAME>`` គឺជា
ឈ្មោះកម្មវិធីដូចដែលបានបញ្ជាក់នៅក្នុងការកំណត់គម្រោង ``application/config/name``
និង ``<ARCH>`` គឺជាស្ថាបត្យកម្មបច្ចុប្បន្ននៃការនាំចេញ។

ក្នុងករណីនាំចេញពហុស្ថាបត្យកម្ម ថតទិន្នន័យបែបនេះច្រើននឹងត្រូវបានបង្កើត។

ជម្រើសបន្ទាត់ពាក្យបញ្ជា
-----------------------

ខាងក្រោមនេះគឺជាបញ្ជីនៃជម្រើសបន្ទាត់ពាក្យបញ្ជាដែលមាននៅពេលបង្កើតជាមួយ
ម៉ូឌុល .NET៖

- **module_mono_enabled**\ =yes | **no**

  - បង្កើត Godot ដោយបើកដំណើរការម៉ូឌុល .NET។
