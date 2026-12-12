.. _doc_compiling_for_ios:

ការចងក្រងសម្រាប់ iOS
====================

.. highlight:: shell

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញ iOS ពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ iOS វិញ សូមអាន :ref:`doc_exporting_for_ios`។

តម្រូវការ
---------

- `Python 3.10+ <https://www.python.org/downloads/macos/>`_។

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`_។
- `Xcode <https://apps.apple.com/us/app/xcode/id497799835>`_។
    - បើកដំណើរការ Xcode ម្ដង ហើយដំឡើងការគាំទ្រ iOS។ ប្រសិនបើអ្នកបានបើកដំណើរការ
      Xcode រួចហើយ ហើយត្រូវការដំឡើងការគាំទ្រ iOS សូមចូលទៅកាន់ *Xcode -> Settings... -> Platforms*។
    - ចូលទៅកាន់ *Xcode -> Settings... -> Locations -> Command Line Tools* ហើយជ្រើសរើស
      កំណែដែលបានដំឡើង។ ទោះបីជាមានមួយត្រូវបានជ្រើសរើសរួចហើយក៏ដោយ សូមជ្រើសរើសវាម្ដងទៀត។
-  ទាញយក និងអនុវត្តតាមការណែនាំក្នុង README ដើម្បីបង្កើត ``.xcframework`` ឋិតិវន្ត (static)
   ពី `MoltenVK SDK <https://github.com/KhronosGroup/MoltenVK#fetching-moltenvk-source-code>`__។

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

បើក Terminal រួចចូលទៅកាន់ថតឫស (root folder) នៃកូដប្រភពម៉ាស៊ីន (engine) ហើយវាយពាក្យបញ្ជា
ខាងក្រោមដើម្បីចងក្រង build សម្រាប់បំបាត់កំហុស (debug build)៖

::

    scons platform=ios target=template_debug generate_bundle=yes

ដើម្បីចងក្រង build សម្រាប់ចេញផ្សាយ (release build)៖

::

    scons platform=ios target=template_release generate_bundle=yes

ដើម្បីបង្កើតគម្រោង Xcode ដូចនៅក្នុង build ផ្លូវការ អ្នកត្រូវប្រើគំរូ (template)
ដែលមានទីតាំងនៅ ``misc/dist/apple_embedded_xcode``។ បណ្ណាល័យ release និង debug
គួរត្រូវបានដាក់ក្នុង ``libgodot.ios.debug.xcframework`` និង
``libgodot.ios.release.xcframework`` រៀងគ្នា។ បណ្ណាល័យម៉ូឌុលកាមេរ៉ា
គួរត្រូវបានដាក់ក្នុង ``libgodot_camera.ios.debug.xcframework`` និង
``libgodot_camera.ios.release.xcframework``។ ដំណើរការនេះអាចធ្វើដោយស្វ័យប្រវត្តិ
ដោយប្រើជម្រើស ``generate_bundle=yes`` នៅលើពាក្យបញ្ជា SCons *ចុងក្រោយ* ដែលប្រើដើម្បី
បង្កើតគំរូនាំចេញ (ដើម្បីឱ្យឯកសារគោលទាំងអស់អាចត្រូវបានបញ្ចូល)។

ថត ``.xcframework`` ឋិតិវន្តរបស់ MoltenVK ក៏ត្រូវតែដាក់នៅក្នុងថត
``apple_embedded_xcode`` ផងដែរ បន្ទាប់ពីវាត្រូវបានបង្កើត។ MoltenVK តែងតែត្រូវបានភ្ជាប់ជា
លក្ខណៈឋិតិវន្ត (statically linked) នៅលើ iOS; មិនមានជម្រើសភ្ជាប់ថាមវន្ត (dynamic linking) ទេ មិនដូច macOS ឡើយ។

.. warning::

    កម្មវិធីក្លែងធ្វើ iOS (iOS simulator) គាំទ្រតែកម្មវិធីបង្ហាញរូបភាព ``Compatibility`` ប៉ុណ្ណោះ។

    ម៉ាស៊ីន Mac ដែលប្រើបន្ទះឈីប Apple Silicon អាចដំណើរការកម្មវិធី iOS ដោយផ្ទាល់បាន ដូច្នេះអ្នកអាចដំណើរការគម្រោង iOS ដែលបាននាំចេញ
    ដោយផ្ទាល់នៅលើ Apple Silicon Mac ដោយគ្មានដែនកំណត់របស់កម្មវិធីក្លែងធ្វើ iOS ឡើយ។

ការដំណើរការ
-----------

ដើម្បីដំណើរការនៅលើឧបករណ៍ សូមអនុវត្តតាមការណែនាំទាំងនេះ៖
:ref:`doc_exporting_for_ios`។

ការនាំចេញសម្រាប់ iOS អាចដំណើរការដោយផ្ទាល់នៅលើ Apple Silicon Mac។ ដើម្បីដំណើរការគម្រោង iOS ដែលបាននាំចេញ
នៅលើ Mac សូមបើកគម្រោងដែលបាននាំចេញក្នុង Xcode ហើយជ្រើសរើស ``My Mac`` នៅក្នុងបញ្ជីទម្លាក់ចុះ ``Run Destinations``។

ការដោះស្រាយបញ្ហា
----------------

កំហុសធ្ងន់ធ្ងរ៖ រកមិនឃើញឯកសារ 'cstdint'
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ប្រសិនបើអ្នកទទួលបានកំហុសក្នុងការចងក្រងទម្រង់នេះនៅដំណាក់កាលដំបូង វាទំនងជាដោយសារតែ
ការដំឡើង Xcode command line tools ត្រូវការជួសជុលបន្ទាប់ពី
ការអាប់ដេត macOS ឬ Xcode៖

::

    ./core/typedefs.h:45:10: fatal error: 'cstdint' file not found
    45 | #include <cstdint>
       |          ^~~~~~~~~

ដំណើរការពាក្យបញ្ជាទាំងពីរនេះដើម្បីដំឡើង Xcode command line tools ឡើងវិញ
(បញ្ចូលពាក្យសម្ងាត់អ្នកគ្រប់គ្រងរបស់អ្នកតាមតម្រូវការ)៖

::

    sudo rm -rf /Library/Developer/CommandLineTools
    sudo xcode-select --install

ប្រសិនបើវានៅតែមិនដំណើរការ សូមសាកល្បងអាប់ដេត Xcode ពី Mac App Store រួចសាកល្បងម្ដងទៀត។
