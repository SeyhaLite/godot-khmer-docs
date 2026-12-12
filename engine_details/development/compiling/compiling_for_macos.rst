.. _doc_compiling_for_macos:

ការចងក្រងសម្រាប់ macOS
======================

.. highlight:: shell

.. note::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងកម្មវិធីកែសម្រួល macOS និងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ macOS វិញ សូមអាន :ref:`doc_exporting_for_macos`។

តម្រូវការ
---------

សម្រាប់ការចងក្រងនៅក្រោម macOS តម្រូវឱ្យមានដូចខាងក្រោម៖

- `Python 3.10+ <https://www.python.org/downloads/macos/>`_។

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`_។
- `Xcode <https://apps.apple.com/us/app/xcode/id497799835>`_
  (ឬ Command Line Tools for Xcode ដែលមានទំហំស្រាលជាង)។
- `Vulkan SDK <https://sdk.lunarg.com/sdk/download/latest/mac/vulkan-sdk.dmg>`_
  សម្រាប់ MoltenVK (macOS មិនគាំទ្រ Vulkan ដោយផ្ទាល់ពីដើមឡើយ)។
  កំណែ Vulkan SDK ចុងក្រោយបំផុតអាចត្រូវបានដំឡើងយ៉ាងរហ័សដោយដំណើរការ
  ``misc/scripts/install_vulkan_sdk_macos.sh`` នៅក្នុងឃ្លាំងកូដប្រភព Godot។

.. note:: ប្រសិនបើអ្នកបានដំឡើង `Homebrew <https://brew.sh/>`_ អ្នកអាចដំឡើង
          SCons បានយ៉ាងងាយស្រួលដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

          ::

              brew install scons

          ការដំឡើង Homebrew ក៏នឹងទាញយក Command Line Tools
          សម្រាប់ Xcode ដោយស្វ័យប្រវត្តិផងដែរ ប្រសិនបើអ្នកមិនទាន់មានវា។

          ស្រដៀងគ្នានេះដែរ ប្រសិនបើអ្នកបានដំឡើង `MacPorts <https://www.macports.org/>`_
          អ្នកអាចដំឡើង SCons បានយ៉ាងងាយស្រួលដោយប្រើ
          ពាក្យបញ្ជាខាងក្រោម៖

          ::

              sudo port install scons

.. seealso:: ដើម្បីទទួលបានកូដប្រភព Godot សម្រាប់ការចងក្រង សូមមើល
             :ref:`doc_getting_source`។

             សម្រាប់ទិដ្ឋភាពទូទៅនៃការប្រើប្រាស់ SCons សម្រាប់ Godot សូមមើល
             :ref:`doc_introduction_to_the_buildsystem`។

ការចងក្រង
---------

បើក terminal រួចចូលទៅកាន់ថតឫស (root directory) នៃកូដប្រភពម៉ាស៊ីន (engine)។

ដើម្បីចងក្រងសម្រាប់ Mac ដែលប្រើបន្ទះឈីប Intel (x86-64) សូមប្រើ៖

::

    scons platform=macos arch=x86_64

ដើម្បីចងក្រងសម្រាប់ Mac ដែលប្រើបន្ទះឈីប Apple Silicon (ARM64) សូមប្រើ៖

::

    scons platform=macos arch=arm64

.. tip::
    ប្រសិនបើអ្នកកំពុងចងក្រង Godot ដើម្បីធ្វើការកែប្រែ ឬរួមចំណែកដល់ម៉ាស៊ីន
    អ្នកប្រហែលជាចង់ប្រើជម្រើស SCons ``dev_build=yes`` ឬ ``dev_mode=yes``។
    សូមមើល :ref:`doc_introduction_to_the_buildsystem_development_and_production_aliases`
    សម្រាប់ព័ត៌មានបន្ថែម។

ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន ឯកសារប្រតិបត្តិគោលលទ្ធផលនឹងត្រូវបានដាក់នៅក្នុង
ថតរង ``bin/``។ ឯកសារប្រតិបត្តិនេះមានម៉ាស៊ីនទាំងមូល ហើយ
ដំណើរការដោយគ្មានភាពអាស្រ័យ (dependencies) អ្វីឡើយ។ ការដំណើរការវានឹងបើក Project
Manager។

.. note:: ការប្រើប្រាស់ឯកសារប្រតិបត្តិកម្មវិធីកែសម្រួលតែឯង (standalone) មិនត្រូវបានណែនាំទេ វាគួរតែត្រូវបានវេចខ្ចប់ទៅក្នុង
          ``.app`` bundle ជានិច្ច ដើម្បីជៀសវាងបញ្ហាការដំណើរការ UI។

.. note:: ប្រសិនបើអ្នកចង់ប្រើការកំណត់កម្មវិធីកែសម្រួលដាច់ដោយឡែកសម្រាប់ Godot builds ផ្ទាល់ខ្លួនរបស់អ្នក
          និងការចេញផ្សាយផ្លូវការ អ្នកអាចបើក
          :ref:`doc_data_paths_self_contained_mode` ដោយបង្កើតឯកសារឈ្មោះ
          ``._sc_`` ឬ ``_sc_`` នៅក្នុងថត ``bin/``។

ការចងក្រងជាមួយការគាំទ្រ AccessKit
----------------------------------

AccessKit ផ្តល់ការគាំទ្រសម្រាប់កម្មវិធីអានអេក្រង់ (screen readers)។

ការចងក្រងជាមួយ AccessKit តម្រូវឱ្យដំឡើងភាពអាស្រ័យ (dependencies) បន្ថែម។
ប្រសិនបើអ្នកចង់រំលងជំហាននេះ អ្នកអាចប្រើជម្រើស SCons ``accesskit=no``។

អ្នកអាចដំឡើងភាពអាស្រ័យដែលត្រូវការដោយដំណើរការ
``python misc/scripts/install_accesskit.py``
នៅក្នុងឃ្លាំងកូដប្រភព Godot។ បន្ទាប់ពីដំណើរការស្គ្រីបនេះ សូមចងក្រង Godot ដូចធម្មតា។

.. note:: ជាជម្រើស អ្នកអាចបង្កើតបណ្ណាល័យ godot-accesskit-static ដោយខ្លួនឯងតាម
          ជំហានខាងក្រោម៖

          1. Clone ថត `godot-accesskit-c-static <https://github.com/godotengine/godot-accesskit-c-static/>`_
             រួចចូលទៅកាន់ថតនោះ។
          2. ដំណើរការពាក្យបញ្ជាខាងក្រោម៖

          ::

              cd accesskit-c
              cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
              cmake --build build
              cmake --install build

          បណ្ណាល័យឋិតិវន្ត AccessKit គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នាដែលអ្នកកំពុង
          ប្រើសម្រាប់បង្កើត Godot។

          ដើម្បីចងក្រង Godot ជាមួយនឹង build ផ្ទាល់ខ្លួនរបស់ AccessKit សូមបន្ថែម ``accesskit_sdk_path={path}`` ដើម្បី
          ប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យ AccessKit៖

          ::

              scons platform=macos accesskit_sdk_path=<...>

ការចងក្រងជាមួយការគាំទ្រ ANGLE
------------------------------

ANGLE ផ្តល់នូវស្រទាប់បកប្រែពី OpenGL ES 3.x ទៅ Metal ហើយអាចត្រូវបានប្រើ
ដើម្បីកែលម្អការគាំទ្រសម្រាប់កម្មវិធីបង្ហាញរូបភាព Compatibility នៅលើ GPU ចាស់ៗមួយចំនួនដែលមាន
កម្មវិធីបញ្ជា (drivers) OpenGL ហួសសម័យ។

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

          អ្នកក៏អាចបញ្ជាក់ស្ថាបត្យកម្ម build ដោយប្រើ ``arch={architecture}`` ផងដែរ។

          បណ្ណាល័យឋិតិវន្ត ANGLE គួរតែត្រូវបានបង្កើតដោយប្រើ compiler ដូចគ្នាដែលអ្នកកំពុង
          ប្រើសម្រាប់បង្កើត Godot។

          ដើម្បីចងក្រង Godot ជាមួយនឹង build ផ្ទាល់ខ្លួនរបស់ ANGLE សូមបន្ថែម ``angle_libs={path}`` ដើម្បី
          ប្រាប់ SCons ពីកន្លែងដែលត្រូវរកបណ្ណាល័យ ANGLE៖

          ::

              scons platform=macos angle_libs=<...>

ការបង្កើត ``.app`` bundle ដោយស្វ័យប្រវត្តិ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីបង្កើត ``.app`` bundle ដោយស្វ័យប្រវត្តិដូចនៅក្នុង build ផ្លូវការ សូមប្រើជម្រើស ``generate_bundle=yes`` នៅលើពាក្យបញ្ជា
SCons *ចុងក្រោយ* ដែលប្រើដើម្បីបង្កើតកម្មវិធីកែសម្រួល៖

::

    scons platform=macos arch=x86_64
    scons platform=macos arch=arm64 generate_bundle=yes

ការបង្កើត ``.app`` bundle ដោយដៃ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីគាំទ្រស្ថាបត្យកម្មទាំងពីរនៅក្នុងឯកសារគោល "Universal 2" តែមួយ
សូមដំណើរការពាក្យបញ្ជាទាំងពីរខាងលើ រួចប្រើ ``lipo`` ដើម្បីបញ្ចូលវាជាមួយគ្នា៖

::

    lipo -create bin/godot.macos.editor.x86_64 bin/godot.macos.editor.arm64 -output bin/godot.macos.editor.universal

ដើម្បីបង្កើត ``.app`` bundle អ្នកត្រូវប្រើគំរូដែលមានទីតាំងនៅ ``misc/dist/macos_tools.app``។ ជាធម្មតា សម្រាប់ឯកសារគោល
កម្មវិធីកែសម្រួលដែលបានបង្កើនប្រសិទ្ធភាពដោយបង្កើតជាមួយ ``dev_build=yes``៖

::

    cp -r misc/dist/macos_tools.app ./bin/Godot.app
    mkdir -p bin/Godot.app/Contents/MacOS
    cp bin/godot.macos.editor.universal bin/Godot.app/Contents/MacOS/Godot
    chmod +x bin/Godot.app/Contents/MacOS/Godot
    codesign --force --timestamp --options=runtime --entitlements misc/dist/macos/editor.entitlements -s - bin/Godot.app

.. note::

    ប្រសិនបើអ្នកកំពុងបង្កើតសាខា ``master`` អ្នកក៏ត្រូវរួមបញ្ចូលការគាំទ្រ
    សម្រាប់បណ្ណាល័យភាពចល័ត MoltenVK Vulkan ផងដែរ។ តាមលំនាំដើម វានឹងត្រូវបានភ្ជាប់
    ជាលក្ខណៈឋិតិវន្ត (statically) ពីការដំឡើង Vulkan SDK សម្រាប់ macOS របស់អ្នក។
    អ្នកក៏អាចជ្រើសរើសភ្ជាប់វាជាលក្ខណៈថាមវន្ត (dynamically) ដោយបញ្ជូន ``use_volk=yes`` និង
    រួមបញ្ចូលបណ្ណាល័យថាមវន្តនៅក្នុង ``.app`` bundle របស់អ្នក៖

    ::

        mkdir -p <Godot bundle name>.app/Contents/Frameworks
        cp <Vulkan SDK path>/macOS/lib/libMoltenVK.dylib <Godot bundle name>.app/Contents/Frameworks/libMoltenVK.dylib

ការដំណើរការ headless/server build
----------------------------------

ដើម្បីដំណើរការក្នុងរបៀប *headless* ដែលផ្តល់មុខងារកម្មវិធីកែសម្រួលសម្រាប់នាំចេញ
គម្រោងដោយស្វ័យប្រវត្តិ សូមប្រើ build ធម្មតា៖

::

    scons platform=macos target=editor

ហើយបន្ទាប់មកប្រើអាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា ``--headless``៖

::

    ./bin/godot.macos.editor.x86_64 --headless

ដើម្បីចងក្រង debug *server* build ដែលអាចប្រើជាមួយ
:ref:`ឧបករណ៍បំបាត់កំហុសពីចម្ងាយ <doc_command_line_tutorial>` សូមប្រើ៖

::

    scons platform=macos target=template_debug

ដើម្បីចងក្រង release *server* build ដែលត្រូវបានបង្កើនប្រសិទ្ធភាពដើម្បីដំណើរការម៉ាស៊ីនមេហ្គេមដាច់ដោយឡែក សូមប្រើ៖

::

    scons platform=macos target=template_release production=yes

ការបង្កើតគំរូនាំចេញ
-------------------

ដើម្បីបង្កើតគំរូនាំចេញ macOS អ្នកត្រូវចងក្រងដោយប្រើគោលដៅដែលគ្មាន
កម្មវិធីកែសម្រួល៖ ``target=template_release`` (គំរូ release) និង
``target=template_debug``។

គំរូផ្លូវការគឺជាឯកសារគោល *Universal 2* ដែលគាំទ្រទាំងស្ថាបត្យកម្ម ARM64 និង Intel
x86_64។

- ដើម្បីគាំទ្រ ARM64 (Apple Silicon) + Intel x86_64៖

    ::

        scons platform=macos target=template_debug arch=arm64
        scons platform=macos target=template_release arch=arm64
        scons platform=macos target=template_debug arch=x86_64
        scons platform=macos target=template_release arch=x86_64 generate_bundle=yes

- ដើម្បីគាំទ្រតែ ARM64 (Apple Silicon) ប៉ុណ្ណោះ (ទំហំឯកសារតូចជាង ប៉ុន្តែឆបគ្នាតិចជាងជាមួយផ្នែករឹងចាស់ៗ)៖

    ::

        scons platform=macos target=template_debug arch=arm64
        scons platform=macos target=template_release arch=arm64 generate_bundle=yes

ដើម្បីបង្កើត ``.app`` bundle ដូចនៅក្នុង build ផ្លូវការ អ្នកត្រូវប្រើ
គំរូដែលមានទីតាំងនៅ ``misc/dist/macos_template.app``។ ដំណើរការនេះអាចធ្វើដោយស្វ័យប្រវត្តិដោយប្រើ
ជម្រើស ``generate_bundle=yes`` នៅលើពាក្យបញ្ជា SCons *ចុងក្រោយ* ដែលប្រើដើម្បីបង្កើតគំរូនាំចេញ
(ដើម្បីឱ្យឯកសារគោលទាំងអស់អាចត្រូវបានបញ្ចូល)។ វានឹងបង្កើតឯកសារ ``godot_macos.zip`` នៅក្នុង ``bin/``
ហើយថែមទាំងហៅ ``lipo`` ដើម្បីបង្កើតឯកសារគោល *Universal 2* ពីឯកសារគោល ARM64 និង x86_64
ដាច់ដោយឡែកពីរ (ប្រសិនបើទាំងពីរត្រូវបានចងក្រងទុកជាមុន)។

.. note::

    អ្នកក៏ត្រូវរួមបញ្ចូលការគាំទ្រសម្រាប់បណ្ណាល័យភាពចល័ត MoltenVK Vulkan
    ផងដែរ។ តាមលំនាំដើម វានឹងត្រូវបានភ្ជាប់ជាលក្ខណៈឋិតិវន្តពីការដំឡើង
    Vulkan SDK សម្រាប់ macOS របស់អ្នក។ អ្នកក៏អាចជ្រើសរើសភ្ជាប់វាជាលក្ខណៈថាមវន្តដោយ
    បញ្ជូន ``use_volk=yes`` និងរួមបញ្ចូលបណ្ណាល័យថាមវន្តនៅក្នុង ``.app``
    bundle របស់អ្នក៖

    ::

        mkdir -p macos_template.app/Contents/Frameworks
        cp <Vulkan SDK path>/macOS/libs/libMoltenVK.dylib macos_template.app/Contents/Frameworks/libMoltenVK.dylib

    ក្នុងករណីភាគច្រើន ការភ្ជាប់ឋិតិវន្តគួរត្រូវបានជ្រើសរើសជាង ព្រោះវាធ្វើឱ្យការចែកចាយ
    កាន់តែងាយស្រួល។ គុណសម្បត្តិចម្បងនៃការភ្ជាប់ថាមវន្តគឺថា វាអនុញ្ញាតឱ្យអាប់ដេត
    MoltenVK ដោយមិនចាំបាច់ចងក្រងគំរូនាំចេញឡើងវិញ។

ប្រសិនបើអ្នកបានបង្កើត ``.app`` ដោយដៃ អ្នកអាច zip ថត ``macos_template.app``
ដើម្បីបង្កើតគំរូ ``macos.zip`` ឡើងវិញដូចការចែកចាយ Godot ផ្លូវការ៖

::

    zip -r9 macos.zip macos_template.app

ដើម្បីប្រើគំរូនាំចេញផ្ទាល់ខ្លួនរបស់អ្នក អ្នកអាចជ្រើសរើសឯកសារ ``godot_macos.zip`` នៅក្នុង
ជម្រើសកម្រិតខ្ពស់ (advanced options) នៃការកំណត់ការនាំចេញ (export presets) របស់អ្នក៖

.. image:: img/mactemplates.webp

ម្យ៉ាងទៀត ប្រសិនបើអ្នកចង់ឱ្យ presets ទាំងអស់របស់អ្នកប្រើគំរូនាំចេញផ្ទាល់ខ្លួនរបស់អ្នក អ្នក
អាចប្តូរឈ្មោះឯកសារ ``godot_macos.zip`` ទៅជា ``macos.zip`` ហើយផ្លាស់ទីវាទៅទីតាំងលំនាំដើម
សម្រាប់គំរូនាំចេញ៖

::
    ~/Library/Application Support/Godot/export_templates/<GODOT_VERSION>/macos.zip

ការចងក្រងឆ្លងវេទិកាសម្រាប់ macOS ពី Linux
-----------------------------------------

វាអាចទៅរួចក្នុងការចងក្រងសម្រាប់ macOS នៅក្នុងបរិស្ថាន Linux (ហើយប្រហែលជានៅក្នុង
Windows ផងដែរដោយប្រើ Windows Subsystem for Linux)។ សម្រាប់ការនោះ អ្នកនឹងត្រូវដំឡើង
`OSXCross <https://github.com/tpoechtrager/osxcross>`__ ដើម្បីអាចប្រើ macOS
ជាគោលដៅបាន។ ជាដំបូង សូមអនុវត្តតាមការណែនាំដើម្បីដំឡើងវា៖

Clone `ឃ្លាំងកូដ OSXCross <https://github.com/tpoechtrager/osxcross>`__
នៅកន្លែងណាមួយលើម៉ាស៊ីនរបស់អ្នក (ឬទាញយកឯកសារ ZIP ហើយពន្លាវានៅកន្លែងណាមួយ) ឧទាហរណ៍៖

::

    git clone --depth=1 https://github.com/tpoechtrager/osxcross.git "$HOME/osxcross"

1. អនុវត្តតាមការណែនាំដើម្បីវេចខ្ចប់ SDK៖
   https://github.com/tpoechtrager/osxcross#packaging-the-sdk
2. អនុវត្តតាមការណែនាំដើម្បីដំឡើង OSXCross៖
   https://github.com/tpoechtrager/osxcross#installation

បន្ទាប់ពីនោះ អ្នកនឹងត្រូវកំណត់ ``OSXCROSS_ROOT`` ជាផ្លូវទៅកាន់
ការដំឡើង OSXCross (កន្លែងដូចគ្នាដែលអ្នកបាន clone
ឃ្លាំងកូដ/ពន្លា zip) ឧទាហរណ៍៖

::

    export OSXCROSS_ROOT="$HOME/osxcross"

ឥឡូវនេះអ្នកអាចចងក្រងជាមួយ SCons ដូចធម្មតាបានហើយ៖

::

    scons platform=macos

ប្រសិនបើអ្នកមានកំណែ OSXCross SDK ខុសពីកំណែដែលរំពឹងទុកដោយប្រព័ន្ធបង្កើត SCons អ្នកអាចបញ្ជាក់កំណែផ្ទាល់ខ្លួនជាមួយអាគុយម៉ង់ ``osxcross_sdk``៖

::

    scons platform=macos osxcross_sdk=darwin15

ការដោះស្រាយបញ្ហា
----------------

កំហុសធ្ងន់ធ្ងរ៖ រកមិនឃើញឯកសារ 'cstdint'
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកទទួលបានកំហុសក្នុងការចងក្រងទម្រង់នេះនៅដំណាក់កាលដំបូង វាទំនងជាដោយសារតែ
ការដំឡើង Xcode command line tools ត្រូវការជួសជុលបន្ទាប់ពី
ការអាប់ដេត macOS ឬ Xcode៖

.. code:: text

    ./core/typedefs.h:45:10: fatal error: 'cstdint' file not found
    45 | #include <cstdint>
       |          ^~~~~~~~~

ដំណើរការពាក្យបញ្ជាទាំងពីរនេះដើម្បីដំឡើង Xcode command line tools ឡើងវិញ
(បញ្ចូលពាក្យសម្ងាត់អ្នកគ្រប់គ្រងរបស់អ្នកតាមតម្រូវការ)៖

::

    sudo rm -rf /Library/Developer/CommandLineTools
    sudo xcode-select --install

ប្រសិនបើវានៅតែមិនដំណើរការ សូមសាកល្បងអាប់ដេត Xcode ពី Mac App Store រួចសាកល្បងម្ដងទៀត។
