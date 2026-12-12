.. _doc_compiling_for_windows:

ការចងក្រងសម្រាប់ Windows
========================

.. highlight:: shell

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងកម្មវិធីកែសម្រួល Windows និងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ Windows វិញ សូមអាន :ref:`doc_exporting_for_windows`។

តម្រូវការ
---------

សម្រាប់ការចងក្រងនៅក្រោម Windows តម្រូវឱ្យមានដូចខាងក្រោម៖

- C++ compiler។ សូមប្រើមួយក្នុងចំណោមខាងក្រោម៖

    - `Visual Studio Community <https://www.visualstudio.com/vs/community/>`_,
      កំណែ 2019 ឬថ្មីជាងនេះ។ Visual Studio 2022 ត្រូវបានណែនាំ។
      **អំឡុងពេលដំឡើង សូមប្រាកដថាបានជ្រើសរើស C++ នៅក្នុងបញ្ជី workflows ហើយជ្រើសរើសសមាសធាតុនីមួយៗដូចខាងក្រោម៖**

      .. tabs::

          .. tab:: Visual Studio 2019
              - **MSVC v142 - VS 2019 C++ {arch} build tools (Latest)** សម្រាប់ស្ថាបត្យកម្មគោលដៅ។
              - **Windows 11 SDK (10.0.22621.0)** (កំណែជាក់លាក់)។

          .. tab:: Visual Studio 2022
              - **MSVC v143 - VS 2022 C++ {arch} build tools (Latest)** សម្រាប់ស្ថាបត្យកម្មគោលដៅ។
              - **Windows 11 SDK (10.0.22621.0)** ឬថ្មីជាងនេះ។

          .. tab:: Visual Studio 2026
              - **MSVC Build Tools for {arch} (Latest)** សម្រាប់ស្ថាបត្យកម្មគោលដៅ។
              - **Windows 11 SDK (10.0.22621.0)** ឬថ្មីជាងនេះ។

      ប្រសិនបើអ្នកបានដំឡើង Visual Studio រួចហើយដោយគ្មានការគាំទ្រ C++ សម្រាប់ស្ថាបត្យកម្មគោលដៅ
      ឬគ្មាន Windows SDK សូមដំណើរការកម្មវិធីដំឡើងម្ដងទៀត; វាគួរតែបង្ហាញប៊ូតុង **Modify** ដល់អ្នក។
      គាំទ្រ ``x86_64``, ``x86_32``, និង ``arm64``។
    - `MinGW-w64 <https://mingw-w64.org/>`_ ជាមួយ GCC អាចត្រូវបានប្រើជាជម្រើសជំនួស
      Visual Studio។ ត្រូវប្រាកដថាដំឡើង/កំណត់រចនាសម្ព័ន្ធវាឱ្យប្រើម៉ូដែល thread ``posix``។
      **សំខាន់៖** នៅពេលប្រើ MinGW ដើម្បីចងក្រងសាខា ``master`` អ្នកត្រូវការ GCC 12 ឬថ្មីជាងនេះ។
      គាំទ្រតែ ``x86_64`` និង ``x86_32`` ប៉ុណ្ណោះ។
    - `MinGW-LLVM <https://github.com/mstorsjo/llvm-mingw/releases>`_ ជាមួយ clang អាចត្រូវបានប្រើជា
      ជម្រើសជំនួស Visual Studio និង MinGW-w64។
      **សំខាន់៖** នៅពេលប្រើ MinGW ដើម្បីចងក្រងសាខា ``master`` អ្នកត្រូវការ clang 14 ឬថ្មីជាងនេះ។
      គាំទ្រ ``x86_64``, ``x86_32``, និង ``arm64``។
- `Python 3.10+ <https://www.python.org/downloads/windows/>`_។
  **ត្រូវប្រាកដថាបើកជម្រើសដើម្បីបន្ថែម Python ទៅក្នុង** ``PATH`` **នៅក្នុងកម្មវិធីដំឡើង។**

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`_។ ការប្រើប្រាស់
  កំណែចេញផ្សាយចុងក្រោយបំផុតត្រូវបានណែនាំ ជាពិសេសសម្រាប់ការគាំទ្រត្រឹមត្រូវនៃកំណែ Visual Studio ថ្មីៗ។
- :ref:`ភាពអាស្រ័យ Direct3D 12 <doc_compiling_for_windows_installing_d3d12_requirements>`
  (អាចរំលងបានជាមួយជម្រើស SCons ``d3d12=no`` ប្រសិនបើមិនចង់បានការគាំទ្រ Direct3D 12)។

.. note:: ប្រសិនបើអ្នកបានដំឡើង `Scoop <https://scoop.sh/>`_ អ្នកអាចដំឡើង
          MinGW និងភាពអាស្រ័យផ្សេងទៀតបានយ៉ាងងាយស្រួលដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

          ::

              scoop install python mingw

          SCons នឹងនៅតែត្រូវដំឡើងតាមរយៈ pip ដដែល
.. note::

    ប្រសិនបើអ្នកបានដំឡើង `MSYS2 <https://www.msys2.org/>`_ អ្នកអាចដំឡើង
    MinGW និងភាពអាស្រ័យផ្សេងទៀតបានយ៉ាងងាយស្រួលដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

    ::

        pacman -S mingw-w64-x86_64-gcc mingw-w64-i686-gcc make python-pip

    សម្រាប់ប្រព័ន្ធរង MSYS2 MinGW នីមួយៗ បន្ទាប់មកអ្នកគួរដំណើរការ
    ``pip3 install scons`` នៅក្នុង shell របស់វា។

.. seealso:: ដើម្បីទទួលបានកូដប្រភព Godot សម្រាប់ការចងក្រង សូមមើល
             :ref:`doc_getting_source`។

             សម្រាប់ទិដ្ឋភាពទូទៅនៃការប្រើប្រាស់ SCons សម្រាប់ Godot សូមមើល
             :ref:`doc_introduction_to_the_buildsystem`។

ការរៀបចំ SCons
--------------

ដើម្បីដំឡើង SCons សូមបើក command prompt ហើយដំណើរការពាក្យបញ្ជាខាងក្រោម៖

::

    python -m pip install scons

.. codespell:ignore-begin writeable

ប្រសិនបើអ្នកត្រូវបានជូនដំណឹងជាមួយសារ
``Defaulting to user installation because normal site-packages is not writeable``
អ្នកប្រហែលជាត្រូវដំណើរការពាក្យបញ្ជានោះម្ដងទៀតដោយប្រើសិទ្ធិកម្រិតខ្ពស់ (elevated permissions)។
បើក command prompt ថ្មីក្នុងនាមជា Administrator រួចដំណើរការពាក្យបញ្ជា
ម្ដងទៀតដើម្បីធានាថា SCons អាចប្រើបានពី ``PATH``។

.. codespell:ignore-end

ដើម្បីពិនិត្យមើលថាតើអ្នកបានដំឡើង Python និង SCons ត្រឹមត្រូវឬអត់ អ្នកអាច
វាយ ``python --version`` និង ``scons --version`` ចូលទៅក្នុង command prompt
(``cmd.exe``)។

ប្រសិនបើពាក្យបញ្ជាខាងលើមិនដំណើរការ សូមប្រាកដថាបានបន្ថែម Python ទៅក្នុងអថេរបរិស្ថាន ``PATH``
របស់អ្នកបន្ទាប់ពីដំឡើងវា រួចពិនិត្យម្តងទៀត។
អ្នកអាចធ្វើដូចនេះបានដោយដំណើរការកម្មវិធីដំឡើង Python ម្ដងទៀត ហើយបើកជម្រើស
ដើម្បីបន្ថែម Python ទៅក្នុង ``PATH``។

ប្រសិនបើ SCons មិនអាចរកឃើញការដំឡើង Visual Studio របស់អ្នកទេ វាអាចមកពីកំណែ
SCons របស់អ្នកចាស់ពេក។ សូមអាប់ដេតវាទៅកំណែចុងក្រោយបំផុតដោយប្រើ
``python -m pip install --upgrade scons``។

.. _doc_compiling_for_windows_install_vs:

ការទាញយកកូដប្រភពរបស់ Godot
---------------------------

សូមយោងទៅ :ref:`doc_getting_source` សម្រាប់ការណែនាំលម្អិត។

មេរៀននេះនឹងសន្មត់ចាប់ពីពេលនេះតទៅថា អ្នកបានដាក់កូដប្រភពនៅក្នុង
``C:\godot``។

.. warning::

    ដើម្បីការពារការយឺតយ៉ាវដែលបណ្តាលមកពីការស្កេនមេរោគជាបន្តបន្ទាប់អំឡុងពេលចងក្រង
    សូមបន្ថែមថតប្រភព Godot ទៅក្នុងបញ្ជីលើកលែង (exceptions) នៅក្នុងកម្មវិធីកម្ចាត់មេរោគរបស់អ្នក។

    សម្រាប់ Windows Defender សូមចុចគ្រាប់ចុច :kbd:`Windows` វាយ "Windows Security"
    រួចចុច :kbd:`Enter`។ ចុចលើ **Virus & threat protection** នៅលើបន្ទះខាងឆ្វេង។
    នៅក្រោម **Virus & threat protection settings** ចុចលើ **Manage Settings**
    ហើយរំកិលចុះក្រោមទៅ **Exclusions**។ ចុច **Add or remove exclusions** រួច
    បន្ថែមថតប្រភព Godot។

ការចងក្រង
---------

ការជ្រើសរើស compiler
~~~~~~~~~~~~~~~~~~~~

SCons នឹងស្វែងរក និងប្រើការដំឡើង Visual Studio ដែលមានស្រាប់ដោយស្វ័យប្រវត្តិ។
ប្រសិនបើអ្នកមិនបានដំឡើង Visual Studio ទេ វានឹងព្យាយាមប្រើ
MinGW ជំនួសវិញ។ ប្រសិនបើអ្នកបានដំឡើង Visual Studio រួចហើយ ហើយចង់
ប្រើ MinGW-w64 សូមបញ្ជូន ``use_mingw=yes`` ទៅកាន់បន្ទាត់ពាក្យបញ្ជា SCons។ ចំណាំថា MSVC
builds មិនអាចធ្វើឡើងពី MSYS2 ឬ MinGW shells បានទេ។ សូមប្រើ
``cmd.exe`` ឬ PowerShell ជំនួសវិញ។ ប្រសិនបើអ្នកកំពុងប្រើ MinGW-LLVM សូមបញ្ជូនទាំង
``use_mingw=yes`` និង ``use_llvm=yes`` ទៅកាន់បន្ទាត់ពាក្យបញ្ជា SCons។

.. tip::

    អំឡុងពេលអភិវឌ្ឍ ការប្រើ compiler របស់ Visual Studio ជាធម្មតាជាគំនិតល្អជាង
    ព្រោះវាភ្ជាប់ (links) ឯកសារគោល Godot លឿនជាង MinGW ច្រើន។ ទោះជាយ៉ាងណាក៏ដោយ MinGW
    អាចបង្កើតឯកសារគោលដែលបានបង្កើនប្រសិទ្ធភាពជាងមុនដោយប្រើ link-time optimization (សូមមើល
    ខាងក្រោម) ដែលធ្វើឱ្យវាក្លាយជាជម្រើសប្រសើរជាងសម្រាប់ការប្រើប្រាស់ជាក់ស្ដែង (production)។ ជាពិសេស
    សម្រាប់ GDScript VM ដែលដំណើរការបានល្អជាងច្រើនជាមួយ MinGW បើប្រៀបធៀបទៅនឹង
    MSVC។ ដូច្នេះ វាត្រូវបានណែនាំឱ្យប្រើ MinGW ដើម្បីផលិត builds ដែលអ្នក
    ចែកចាយទៅកាន់អ្នកលេង។

    ឯកសារគោល Godot ផ្លូវការទាំងអស់ត្រូវបានបង្កើតនៅក្នុង
    `កុងតឺន័រផ្ទាល់ខ្លួន <https://github.com/godotengine/build-containers>`__
    ដោយប្រើ MinGW។

ការដំណើរការ SCons
~~~~~~~~~~~~~~~~~

បន្ទាប់ពីបើក command prompt សូមប្តូរទៅថតឫសនៃ
កូដប្រភពម៉ាស៊ីន (ដោយប្រើ ``cd``) ហើយវាយ៖

.. code-block:: doscon

    C:\godot> scons platform=windows

.. note:: នៅពេលចងក្រងជាមួយ CPU threads ច្រើន SCons អាចព្រមានអំពី
          ការបាត់ pywin32។ អ្នកអាចមិនអើពើនឹងការព្រមាននេះដោយសុវត្ថិភាព។

.. tip::
    ប្រសិនបើអ្នកកំពុងចងក្រង Godot ដើម្បីធ្វើការកែប្រែ ឬរួមចំណែកដល់ម៉ាស៊ីន
    អ្នកប្រហែលជាចង់ប្រើជម្រើស SCons ``dev_build=yes`` ឬ ``dev_mode=yes``។
    សូមមើល :ref:`doc_introduction_to_the_buildsystem_development_and_production_aliases`
    សម្រាប់ព័ត៌មានបន្ថែម។

ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន ឯកសារប្រតិបត្តិគោលលទ្ធផលនឹងត្រូវបានដាក់នៅក្នុង
``C:\godot\bin\`` ជាមួយឈ្មោះ ``godot.windows.editor.x86_32.exe`` ឬ
``godot.windows.editor.x86_64.exe``។ តាមលំនាំដើម SCons នឹងបង្កើតឯកសារគោលដែលត្រូវគ្នានឹង
ស្ថាបត្យកម្ម CPU របស់អ្នក ប៉ុន្តែវាអាចត្រូវបានបដិសេធដោយប្រើ ``arch=x86_64``,
``arch=x86_32``, ឬ ``arch=arm64``។

ឯកសារប្រតិបត្តិនេះមានម៉ាស៊ីនទាំងមូល ហើយដំណើរការដោយគ្មានភាពអាស្រ័យ (dependencies)
អ្វីឡើយ។ ការដំណើរការវានឹងបើក Project Manager។

.. tip:: ប្រសិនបើអ្នកកំពុងចងក្រង Godot សម្រាប់ការប្រើប្រាស់ជាក់ស្ដែង (production) អ្នកអាច
         ធ្វើឱ្យឯកសារប្រតិបត្តិចុងក្រោយមានទំហំតូចជាង និងលឿនជាងមុន ដោយបន្ថែម
         ជម្រើស SCons ``production=yes``។ វាបើកដំណើរការការបង្កើនប្រសិទ្ធភាព compiler
         បន្ថែម និង link-time optimization (LTO)។

         LTO ត្រូវការពេលខ្លះដើម្បីដំណើរការ ហើយត្រូវការ RAM ទំនេររហូតដល់ 30 GB
         អំឡុងពេលចងក្រង (អាស្រ័យលើ toolchain)។ ប្រសិនបើអ្នកអស់អង្គចងចាំ
         ជាមួយជម្រើសខាងលើ សូមប្រើ ``production=yes lto=none`` ឬ ``production=yes lto=thin``
         (សម្រាប់តែ LLVM ប៉ុណ្ណោះ) សម្រាប់ទម្រង់ LTO ដែលស្រាលជាងប៉ុន្តែមានប្រសិទ្ធភាពតិចជាង។

.. note:: ប្រសិនបើអ្នកចង់ប្រើការកំណត់កម្មវិធីកែសម្រួលដាច់ដោយឡែកសម្រាប់ Godot builds ផ្ទាល់ខ្លួនរបស់អ្នក
          និងការចេញផ្សាយផ្លូវការ អ្នកអាចបើក
          :ref:`doc_data_paths_self_contained_mode` ដោយបង្កើតឯកសារឈ្មោះ
          ``._sc_`` ឬ ``_sc_`` នៅក្នុងថត ``bin/``។

.. _doc_compiling_for_windows_installing_d3d12_requirements:

ការដំឡើងតម្រូវការ Direct3D 12
-----------------------------

តាមលំនាំដើម Windows builds នៃ Godot មានការគាំទ្រសម្រាប់ Direct3D 12 graphics
API។ ការចងក្រងជាមួយការគាំទ្រ Direct3D 12 តម្រូវឱ្យដំឡើងភាពអាស្រ័យបន្ថែម។
ប្រសិនបើអ្នកចង់រំលងជំហាននេះ អ្នកអាចប្រើជម្រើស SCons ``d3d12=no``;
ការគាំទ្រ Vulkan និង OpenGL នឹងនៅតែមានប្រសិនបើអ្នកធ្វើដូច្នេះ។

អ្នកអាចដំឡើងភាពអាស្រ័យដែលត្រូវការដោយដំណើរការ
``python misc/scripts/install_d3d12_sdk_windows.py``
នៅក្នុងឃ្លាំងកូដប្រភព Godot។ បន្ទាប់ពីដំណើរការស្គ្រីបនេះ សូមចងក្រង Godot ដូចធម្មតា។
វានឹងប្រើផ្លូវលំនាំដើមសម្រាប់ភាពអាស្រ័យផ្សេងៗ ដែលត្រូវគ្នានឹង
ផ្លូវដែលប្រើក្នុងស្គ្រីប។

អ្នកអាចស្វែងរកជំហានលម្អិតខាងក្រោម ប្រសិនបើអ្នកចង់រៀបចំភាពអាស្រ័យ
ដោយដៃ ប៉ុន្តែស្គ្រីបខាងលើដោះស្រាយអ្វីៗគ្រប់យ៉ាងសម្រាប់អ្នក (រួមទាំងសមាសធាតុ
PIX និង Agility SDK ដែលជាជម្រើសស្រេចចិត្ត)។

- `បណ្ណាល័យ godot-nir-static <https://github.com/godotengine/godot-nir-static/releases/>`_។
  យើងចងក្រងបណ្ណាល័យ Mesa ដែលអ្នកនឹងត្រូវការទៅជាបណ្ណាល័យឋិតិវន្ត។ ទាញយកវា
  ទៅកន្លែងណាមួយ ពន្លាវា ហើយចងចាំផ្លូវទៅកាន់ថតដែលបានពន្លា អ្នកនឹង
  ត្រូវការវានៅខាងក្រោម។

.. note:: ជាជម្រើស អ្នកអាចបង្កើតបណ្ណាល័យ godot-nir-static ដោយខ្លួនឯងតាម
          ជំហានខាងក្រោម៖

          1. ដំឡើងកញ្ចប់ Python `mako <https://www.makotemplates.org>`_
             ដែលត្រូវការដើម្បីបង្កើតឯកសារមួយចំនួន។
          2. Clone ថត `godot-nir-static <https://github.com/godotengine/godot-nir-static>`_
             រួចចូលទៅកាន់ថតនោះ។
          3. ដំណើរការដូចខាងក្រោម៖

          ::

              git submodule update --init
              ./update_mesa.sh
              scons

          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW-w64 សូមបន្ថែម ``use_mingw=yes`` ទៅកាន់ពាក្យបញ្ជា ``scons``
          អ្នកក៏អាចបញ្ជាក់ស្ថាបត្យកម្ម build ដោយប្រើ ``arch={architecture}`` ផងដែរ។
          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW-LLVM សូមបន្ថែមទាំង ``use_mingw=yes`` និង
          ``use_llvm=yes`` ទៅកាន់ពាក្យបញ្ជា ``scons``។

          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW ហើយឯកសារគោលមិនមានទីតាំងនៅក្នុង
          ``PATH`` ទេ សូមបន្ថែម ``mingw_prefix="/path/to/mingw"`` ទៅកាន់ពាក្យបញ្ជា
          ``scons``។

          បណ្ណាល័យឋិតិវន្ត Mesa គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នា និង
          CRT ដូចគ្នា (ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW) ដែលអ្នកកំពុងប្រើសម្រាប់បង្កើត
          Godot។

ជាជម្រើស អ្នកអាចចងក្រងជាមួយចំណុចខាងក្រោមសម្រាប់មុខងារបន្ថែម៖

- `PIX <https://devblogs.microsoft.com/pix/download>`_ គឺជាកម្មវិធីកែសម្រួលប្រសិទ្ធភាព
  និងបំបាត់កំហុសសម្រាប់កម្មវិធី Direct3D12។ ប្រសិនបើអ្នកចងក្រងបញ្ចូល
  ការគាំទ្រសម្រាប់វា អ្នកអាចទទួលបានព័ត៌មានលម្អិតបន្ថែមជាច្រើនតាមរយៈ PIX ដែល
  នឹងជួយអ្នកបង្កើនប្រសិទ្ធភាពហ្គេមរបស់អ្នក និងដោះស្រាយបញ្ហាក្រាហ្វិក។ ដើម្បីប្រើវា
  សូមទាញយកកញ្ចប់ WinPixEventRuntime។ អ្នកនឹងត្រូវបាននាំទៅកាន់ទំព័រកញ្ចប់ NuGet
  ដែលអ្នកអាចចុច "Download package" ដើម្បីទទួលបានវា។ បន្ទាប់ពីទាញយករួច សូមប្តូរ
  កន្ទុយឯកសារទៅជា .zip ហើយពន្លាឯកសារទៅផ្លូវណាមួយ។
- `Agility SDK <https://devblogs.microsoft.com/directx/directx12agility>`_ អាច
  ត្រូវបានប្រើដើម្បីផ្តល់ការចូលប្រើមុខងារ Direct3D 12 ចុងក្រោយបំផុតដោយមិនចាំបាច់ពឹងផ្អែក
  លើការអាប់ដេតកម្មវិធីបញ្ជា (driver)។ ដើម្បីប្រើវា សូមទាញយកកញ្ចប់ Agility SDK ចុងក្រោយបំផុត។ អ្នក
  នឹងត្រូវបាននាំទៅកាន់ទំព័រកញ្ចប់ NuGet ដែលអ្នកអាចចុច "Download package"
  ដើម្បីទទួលបានវា។ បន្ទាប់ពីទាញយករួច សូមប្តូរកន្ទុយឯកសារទៅជា .zip ហើយពន្លា
  ឯកសារទៅផ្លូវណាមួយ។

.. note:: ប្រសិនបើអ្នកប្រើកំណែសាកល្បង (preview version) នៃ Agility SDK សូមចងចាំថាត្រូវបើក
          developer mode នៅក្នុង Windows; បើមិនដូច្នោះទេវានឹងមិនត្រូវបានប្រើឡើយ។

.. note:: ប្រសិនបើអ្នកចង់ប្រើ PIX ជាមួយ MinGW build សូមចូលទៅកាន់ថត PIX runtime
          ហើយប្រើពាក្យបញ្ជាខាងក្រោមដើម្បីបង្កើតបណ្ណាល័យនាំចូល (import library)៖

          ::

            # For x86-64:
            gendef ./bin/x64/WinPixEventRuntime.dll
            dlltool --machine i386:x86-64 --no-leading-underscore -d WinPixEventRuntime.def -D WinPixEventRuntime.dll -l ./bin/x64/libWinPixEventRuntime.a

            # For ARM64:
            gendef ./bin/ARM64/WinPixEventRuntime.dll
            dlltool --machine arm64 --no-leading-underscore -d WinPixEventRuntime.def -D WinPixEventRuntime.dll -l ./bin/ARM64/libWinPixEventRuntime.a

នៅពេលបង្កើត Godot អ្នកនឹងត្រូវប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យបន្ថែម៖

.. code-block:: doscon

    C:\godot> scons platform=windows mesa_libs=<...>

ឬជាមួយជម្រើសទាំងអស់ត្រូវបានបើក៖

.. code-block:: doscon

    C:\godot> scons platform=windows mesa_libs=<...> agility_sdk_path=<...> pix_path=<...>

.. note::

    ការគាំទ្រ PIX ត្រូវបានបិទតាមលំនាំដើម ទោះបីជាអ្នកបានដំឡើងវាក៏ដោយ។
    ដើម្បីបើកវា សូមបញ្ជូន ``use_pix=yes`` ទៅកាន់ SCons។

.. note::

    សម្រាប់ DLLs របស់ Agility SDK អ្នកត្រូវជ្រើសរើសប្រភេទនៃ
    workflow យ៉ាងច្បាស់លាស់។ Single-arch គឺជាលំនាំដើម (DLLs ត្រូវបានចម្លងទៅ ``bin/``)។ ប្រសិនបើអ្នកបញ្ជូន
    ``agility_sdk_multi_arch=yes`` ទៅកាន់ SCons អ្នកនឹងជ្រើសរើសប្រើ multi-arch។
    DLLs នឹងត្រូវបានចម្លងទៅកាន់ថតរង ``bin/<arch>/`` ដែលសមស្រប
    ហើយនៅពេលដំណើរការ (runtime) ឯកសារដែលត្រឹមត្រូវនឹងត្រូវបានផ្ទុក។

ការចងក្រងជាមួយការគាំទ្រ AccessKit
----------------------------------

AccessKit ផ្តល់ការគាំទ្រសម្រាប់កម្មវិធីអានអេក្រង់ (screen readers)។

ការចងក្រងជាមួយ AccessKit តម្រូវឱ្យដំឡើងភាពអាស្រ័យបន្ថែម។
ប្រសិនបើអ្នកចង់រំលងជំហាននេះ អ្នកអាចប្រើជម្រើស SCons ``accesskit=no``។

អ្នកអាចដំឡើងភាពអាស្រ័យដែលត្រូវការដោយដំណើរការ
``python misc/scripts/install_accesskit.py``
នៅក្នុងឃ្លាំងកូដប្រភព Godot។ បន្ទាប់ពីដំណើរការស្គ្រីបនេះ សូមចងក្រង Godot ដូចធម្មតា។

.. note:: ជាជម្រើស អ្នកអាចបង្កើតបណ្ណាល័យ AccessKit ដោយខ្លួនឯងតាម
          ជំហានខាងក្រោម៖

          1. Clone ថត `godot-accesskit-c-static <https://github.com/godotengine/godot-accesskit-c-static/>`_
             រួចចូលទៅកាន់ថតនោះ។
          2. ដំណើរការពាក្យបញ្ជាខាងក្រោម៖

          ::

              cd accesskit-c
              cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
              cmake --build build
              cmake --install build

          បណ្ណាល័យឋិតិវន្ត AccessKit គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នា និង
          CRT ដូចគ្នា (ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW) ដែលអ្នកកំពុងប្រើសម្រាប់បង្កើត
          Godot។

          ដើម្បីចងក្រង Godot ជាមួយនឹង build ផ្ទាល់ខ្លួនរបស់ AccessKit សូមបន្ថែម ``accesskit_sdk_path={path}`` ដើម្បី
          ប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យ AccessKit៖

          ::

              scons platform=windows accesskit_sdk_path=<...>

ការចងក្រងជាមួយការគាំទ្រ ANGLE
------------------------------

ANGLE ផ្តល់នូវស្រទាប់បកប្រែពី OpenGL ES 3.x ទៅ Direct3D 11 ហើយអាចត្រូវបានប្រើ
ដើម្បីកែលម្អការគាំទ្រសម្រាប់កម្មវិធីបង្ហាញរូបភាព Compatibility នៅលើ GPU ចាស់ៗមួយចំនួនដែលមាន
កម្មវិធីបញ្ជា OpenGL ហួសសម័យ និងនៅលើ Windows សម្រាប់ ARM។

ការចងក្រងជាមួយ ANGLE តម្រូវឱ្យដំឡើងភាពអាស្រ័យបន្ថែម។
ប្រសិនបើអ្នកចង់រំលងជំហាននេះ អ្នកអាចប្រើជម្រើស SCons ``angle=no``។

អ្នកអាចដំឡើងភាពអាស្រ័យដែលត្រូវការដោយដំណើរការ
``python misc/scripts/install_angle.py``
នៅក្នុងឃ្លាំងកូដប្រភព Godot។ បន្ទាប់ពីដំណើរការស្គ្រីបនេះ សូមចងក្រង Godot ដូចធម្មតា។

.. note:: ជាជម្រើស អ្នកអាចបង្កើតបណ្ណាល័យ godot-angle-static ដោយខ្លួនឯងតាម
          ជំហានខាងក្រោម៖

          1. Clone ថត `godot-angle-static <https://github.com/godotengine/godot-angle-static>`_
             រួចចូលទៅកាន់ថតនោះ។
          2. ដំណើរការពាក្យបញ្ជាខាងក្រោម៖

          ::

              git submodule update --init
              ./update_angle.sh
              scons

          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW សូមបន្ថែម ``use_mingw=yes`` ទៅកាន់ពាក្យបញ្ជា
          អ្នកក៏អាចបញ្ជាក់ស្ថាបត្យកម្ម build ដោយប្រើ ``arch={architecture}`` ផងដែរ។
          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW-LLVM សូមបន្ថែមទាំង ``use_mingw=yes`` និង
          ``use_llvm=yes`` ទៅកាន់ពាក្យបញ្ជា ``scons``។

          ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW ហើយឯកសារគោលមិនមានទីតាំងនៅក្នុង
          ``PATH`` ទេ សូមបន្ថែម ``mingw_prefix="/path/to/mingw"`` ទៅកាន់ពាក្យបញ្ជា
          ``scons``។

          បណ្ណាល័យឋិតិវន្ត ANGLE គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នា និង
          CRT ដូចគ្នា (ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW) ដែលអ្នកកំពុងប្រើសម្រាប់បង្កើត
          Godot។

          ដើម្បីចងក្រង Godot ជាមួយនឹង build ផ្ទាល់ខ្លួនរបស់ ANGLE សូមបន្ថែម ``angle_libs={path}`` ដើម្បី
          ប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យ ANGLE៖

          ::

              scons platform=windows angle_libs=<...>

ការអភិវឌ្ឍនៅក្នុង Visual Studio
--------------------------------

ការប្រើប្រាស់ IDE មិនត្រូវបានទាមទារដើម្បីចងក្រង Godot ទេ ព្រោះ SCons ដោះស្រាយអ្វីៗគ្រប់យ៉ាង។
ប៉ុន្តែប្រសិនបើអ្នកមានបំណងធ្វើការអភិវឌ្ឍម៉ាស៊ីន ឬបំបាត់កំហុសកូដ C++ របស់ម៉ាស៊ីន
អ្នកប្រហែលជាចាប់អារម្មណ៍ក្នុងការកំណត់រចនាសម្ព័ន្ធកម្មវិធីកែសម្រួលកូដ ឬ IDE។

កម្មវិធីកែសម្រួលដែលផ្អែកលើថត (Folder-based editors) មិនត្រូវការការរៀបចំពិសេសណាមួយដើម្បីចាប់ផ្តើមធ្វើការជាមួយកូដមូលដ្ឋានរបស់ Godot ឡើយ។
ដើម្បីកែសម្រួលគម្រោងជាមួយ Visual Studio ពួកវាត្រូវតែរៀបចំជា solution។

អ្នកអាចបង្កើត Visual Studio solution តាមរយៈ SCons ដោយដំណើរការ SCons ជាមួយ
ប៉ារ៉ាម៉ែត្រ ``vsproj=yes`` ដូចនេះ៖

::

   scons platform=windows vsproj=yes

ឥឡូវនេះអ្នកនឹងអាចបើកប្រភពរបស់ Godot នៅក្នុង Visual Studio solution ហើយ
អាចបង្កើត Godot ដោយប្រើប៊ូតុង **Build** របស់ Visual Studio។

.. seealso:: សូមមើល :ref:`doc_configuring_an_ide_vs` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

ការដោះស្រាយបញ្ហា
~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកជួបបញ្ហាការចងក្រងបរាជ័យនៅពេលប្រើ MSVC សូមប្រាកដថាបានអនុវត្ត
ការអាប់ដេតចុងក្រោយបំផុត។ អ្នកអាចធ្វើដូចនេះបានដោយចាប់ផ្តើម Visual Studio IDE ហើយប្រើ
:button:`Continue without code` បន្ទាប់មក :menu:`Help > Check for Updates` នៅក្នុង
របារម៉ឺនុយនៅផ្នែកខាងលើ។ ដំឡើងការអាប់ដេតទាំងអស់ រួចសាកល្បងចងក្រងម្ដងទៀត។

ការចងក្រងឆ្លងវេទិកាសម្រាប់ Windows ពីប្រព័ន្ធប្រតិបត្តិការផ្សេងទៀត
------------------------------------------------------------------

ប្រសិនបើអ្នកជាអ្នកប្រើប្រាស់ Linux ឬ macOS អ្នកត្រូវដំឡើង
`MinGW-w64 <https://www.mingw-w64.org/>`__ ដែលជាធម្មតាមានទម្រង់ 32-bit
និង 64-bit ឬ `MinGW-LLVM <https://github.com/mstorsjo/llvm-mingw/releases>`_
ដែលមកជាឯកសារបណ្ណសារតែមួយសម្រាប់គ្រប់ស្ថាបត្យកម្មគោលដៅទាំងអស់។
ឈ្មោះកញ្ចប់អាចខុសគ្នាអាស្រ័យលើ distribution របស់អ្នក ខាងក្រោមនេះគឺជាឈ្មោះដែលគេស្គាល់មួយចំនួន៖

+----------------+--------------------------------------------------------------+
| **Arch Linux** | ::                                                           |
|                |                                                              |
|                |     pacman -S mingw-w64                                      |
+----------------+--------------------------------------------------------------+
| **Debian** /   | ::                                                           |
| **Ubuntu**     |                                                              |
|                |     apt install mingw-w64                                    |
+----------------+--------------------------------------------------------------+
| **Fedora**     | ::                                                           |
|                |                                                              |
|                |     dnf install mingw64-gcc-c++ mingw64-winpthreads-static \ |
|                |                 mingw32-gcc-c++ mingw32-winpthreads-static   |
+----------------+--------------------------------------------------------------+
| **macOS**      | ::                                                           |
|                |                                                              |
|                |     brew install mingw-w64                                   |
+----------------+--------------------------------------------------------------+
| **Mageia**     | ::                                                           |
|                |                                                              |
|                |     urpmi mingw64-gcc-c++ mingw64-winpthreads-static \       |
|                |           mingw32-gcc-c++ mingw32-winpthreads-static         |
+----------------+--------------------------------------------------------------+

មុនពេលព្យាយាមចងក្រង SCons នឹងពិនិត្យរក
ឯកសារគោលដូចខាងក្រោមនៅក្នុងអថេរបរិស្ថាន ``PATH`` របស់អ្នក៖

::

    # for MinGW-w64
    i686-w64-mingw32-gcc
    x86_64-w64-mingw32-gcc

    # for MinGW-LLVM
    aarch64-w64-mingw32-clang
    i686-w64-mingw32-clang
    x86_64-w64-mingw32-clang

ប្រសិនបើឯកសារគោលមិនមានទីតាំងនៅក្នុង ``PATH`` (ឧទាហរណ៍ ``/usr/bin``)
អ្នកអាចកំណត់អថេរបរិស្ថានខាងក្រោមដើម្បីផ្តល់តម្រុយដល់
ប្រព័ន្ធបង្កើត៖

::

    export MINGW_PREFIX="/path/to/mingw"

ដែល ``/path/to/mingw`` គឺជាផ្លូវដែលមានថត ``bin`` ជាកន្លែងដែល
``i686-w64-mingw32-gcc`` និង ``x86_64-w64-mingw32-gcc`` ស្ថិតនៅ (ឧទាហរណ៍
``/opt/mingw-w64`` ប្រសិនបើឯកសារគោលស្ថិតនៅក្នុង ``/opt/mingw-w64/bin``)។

ដើម្បីប្រាកដថាអ្នកកំពុងធ្វើអ្វីៗបានត្រឹមត្រូវ ការប្រតិបត្តិពាក្យបញ្ជាខាងក្រោមនៅក្នុង
shell គួរតែបង្ហាញ compiler ដែលដំណើរការ (លទ្ធផលកំណែអាច
ខុសគ្នាអាស្រ័យលើប្រព័ន្ធរបស់អ្នក)៖

::

    ${MINGW_PREFIX}/bin/x86_64-w64-mingw32-gcc --version
    # x86_64-w64-mingw32-gcc (GCC) 13.2.0

.. note:: ប្រសិនបើអ្នកកំពុងបង្កើតជាមួយ MinGW-LLVM សូមបន្ថែម ``use_llvm=yes`` ទៅកាន់ពាក្យបញ្ជា ``scons``។
.. note:: នៅពេលចងក្រងឆ្លងវេទិកាសម្រាប់ Windows ដោយប្រើ MinGW-w64 សូមចងចាំថាមានតែ
          ស្ថាបត្យកម្ម ``x86_64`` និង ``x86_32`` ប៉ុណ្ណោះដែលត្រូវបានគាំទ្រ។ MinGW-LLVM គាំទ្រ
          ``arm64`` ផងដែរ។ ត្រូវប្រាកដថាបញ្ជាក់ជម្រើស ``arch=`` ឱ្យបានត្រឹមត្រូវនៅពេល
          ហៅ SCons ប្រសិនបើបង្កើតពីស្ថាបត្យកម្មផ្សេង។

ការដោះស្រាយបញ្ហា
~~~~~~~~~~~~~~~~

ការចងក្រងឆ្លងវេទិកាពីកំណែ Ubuntu មួយចំនួនអាចនាំឱ្យមាន
`កំហុស (bug) នេះ <https://github.com/godotengine/godot/issues/9258>`_
ដោយសារតែការកំណត់រចនាសម្ព័ន្ធលំនាំដើមខ្វះការគាំទ្រសម្រាប់ POSIX threading។

អ្នកអាចផ្លាស់ប្តូរការកំណត់រចនាសម្ព័ន្ធនោះដោយអនុវត្តតាមការណែនាំទាំងនោះ សម្រាប់ 64-bit៖

::

    sudo update-alternatives --config x86_64-w64-mingw32-gcc
    <choose x86_64-w64-mingw32-gcc-posix from the list>
    sudo update-alternatives --config x86_64-w64-mingw32-g++
    <choose x86_64-w64-mingw32-g++-posix from the list>

និងសម្រាប់ 32-bit៖

::

    sudo update-alternatives --config i686-w64-mingw32-gcc
    <choose i686-w64-mingw32-gcc-posix from the list>
    sudo update-alternatives --config i686-w64-mingw32-g++
    <choose i686-w64-mingw32-g++-posix from the list>

ការបង្កើតគំរូនាំចេញ Windows
---------------------------

គំរូនាំចេញ Windows ត្រូវបានបង្កើតឡើងដោយចងក្រង Godot ដោយគ្មានកម្មវិធីកែសម្រួល
ជាមួយនឹង flags ដូចខាងក្រោម៖

.. code-block:: doscon

    C:\godot> scons platform=windows target=template_debug arch=x86_32
    C:\godot> scons platform=windows target=template_release arch=x86_32
    C:\godot> scons platform=windows target=template_debug arch=x86_64
    C:\godot> scons platform=windows target=template_release arch=x86_64
    C:\godot> scons platform=windows target=template_debug arch=arm64
    C:\godot> scons platform=windows target=template_release arch=arm64

ប្រសិនបើអ្នកមានគម្រោងជំនួសគំរូនាំចេញស្តង់ដារ សូមចម្លងឯកសារទាំងនេះទៅកាន់
ទីតាំងខាងក្រោម ដោយជំនួស ``<version>`` ជាមួយនឹងឧបករណ៍កំណត់អត្តសញ្ញាណកំណែ
(ដូចជា ``4.2.1.stable`` ឬ ``4.3.dev``)៖

.. code-block:: none

    %APPDATA%\Godot\export_templates\<version>\

ជាមួយនឹងឈ្មោះដូចខាងក្រោម៖

::

    windows_debug_x86_32_console.exe
    windows_debug_x86_32.exe
    windows_debug_x86_64_console.exe
    windows_debug_x86_64.exe
    windows_debug_arm64_console.exe
    windows_debug_arm64.exe
    windows_release_x86_32_console.exe
    windows_release_x86_32.exe
    windows_release_x86_64_console.exe
    windows_release_x86_64.exe
    windows_release_arm64_console.exe
    windows_release_arm64.exe

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកកំពុងប្រើម៉ូឌុលផ្ទាល់ខ្លួន ឬកូដម៉ាស៊ីនផ្ទាល់ខ្លួន អ្នក
អាចកំណត់រចនាសម្ព័ន្ធឯកសារគោលរបស់អ្នកជាគំរូនាំចេញផ្ទាល់ខ្លួន
នៅក្នុងម៉ឺនុយនាំចេញគម្រោងជំនួសវិញ។ អ្នកត្រូវតែបើក **Advanced Options**
ដើម្បីកំណត់វា។

.. image:: img/wintemplates.webp

អ្នកមិនចាំបាច់ចម្លងពួកវាទេក្នុងករណីនេះ គ្រាន់តែយោងទៅកាន់ឯកសារលទ្ធផល
នៅក្នុងថត ``bin\`` នៃថតប្រភព Godot របស់អ្នក ដូច្នេះនៅពេលអ្នកបង្កើត
លើកក្រោយ អ្នកនឹងមានគំរូផ្ទាល់ខ្លួនដែលបានយោងរួចជាស្រេចដោយស្វ័យប្រវត្តិ។
