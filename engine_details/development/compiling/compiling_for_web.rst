.. _doc_compiling_for_web:

ការចងក្រងសម្រាប់បណ្ដាញ (Web)
============================

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបចងក្រងកម្មវិធីកែសម្រួល HTML5 និងឯកសារគោល (binaries) សម្រាប់គំរូនាំចេញពីកូដប្រភព។
    ប្រសិនបើអ្នកកំពុងស្វែងរកវិធីនាំចេញគម្រោងរបស់អ្នកទៅ HTML5 វិញ សូមអាន :ref:`doc_exporting_for_web`។

.. highlight:: shell

តម្រូវការ
---------

ដើម្បីចងក្រងគំរូនាំចេញសម្រាប់បណ្ដាញ (Web) តម្រូវឱ្យមានដូចខាងក្រោម៖

- `Emscripten 6.0.12+ <https://emscripten.org>`__។
- `Python 3.10+ <https://www.python.org/>`__។

  - ប្រសិនបើប្រើ Python 3.10 ដល់ 3.13 សូមដំណើរការ ``pip install --user zstandard`` ផងដែរ ដើម្បីដំឡើងការគាំទ្រ Zstandard សម្រាប់ Python។
    ជំហាននេះមិនចាំបាច់ទេនៅលើ Python 3.14 និងកំណែខ្ពស់ជាងនេះ ដែលមានភ្ជាប់មកជាមួយការគាំទ្រ Zstandard តាមលំនាំដើម។

- ប្រព័ន្ធបង្កើត (build system) `SCons 4.4+ <https://scons.org/pages/download.html>`__។

.. seealso:: ដើម្បីទទួលបានកូដប្រភព Godot សម្រាប់ការចងក្រង សូមមើល
             :ref:`doc_getting_source`។

             សម្រាប់ទិដ្ឋភាពទូទៅនៃការប្រើប្រាស់ SCons សម្រាប់ Godot សូមមើល
             :ref:`doc_introduction_to_the_buildsystem`។

ការបង្កើតគំរូនាំចេញ
-------------------

មុនពេលចាប់ផ្ដើម សូមបញ្ជាក់ថា ``emcc`` មាននៅក្នុង PATH របស់អ្នក។ ជាធម្មតា វាត្រូវបានកំណត់រចនាសម្ព័ន្ធ
ដោយ Emscripten SDK ឧទាហរណ៍នៅពេលហៅ ``emsdk activate``
និង ``source ./emsdk_env.sh``/``emsdk_env.bat``។

បើក terminal ហើយចូលទៅកាន់ថតឫស (root directory) នៃកូដប្រភពម៉ាស៊ីន (engine)។
បន្ទាប់មកណែនាំ SCons ឱ្យបង្កើតវេទិកា Web។ បញ្ជាក់ ``target`` ជា
``template_release`` សម្រាប់ release build ឬ ``template_debug`` សម្រាប់ debug build៖

::

    scons platform=web target=template_release
    scons platform=web target=template_debug

តាមលំនាំដើម :ref:`JavaScriptBridge singleton <doc_web_javascript_bridge>` នឹងត្រូវបានបង្កើត
ចូលទៅក្នុងម៉ាស៊ីន។ គំរូនាំចេញផ្លូវការក៏បានបើកដំណើរការ JavaScript singleton ផងដែរ។
ដោយសារការហៅ ``eval()`` អាចជាបញ្ហាសុវត្ថិភាព ជម្រើស
``javascript_eval`` អាចត្រូវបានប្រើដើម្បីបង្កើតដោយគ្មាន singleton នេះ៖

::

    scons platform=web target=template_release javascript_eval=no
    scons platform=web target=template_debug javascript_eval=no

តាមលំនាំដើម ការគាំទ្រ WebWorker threads ត្រូវបានបើក។ ដើម្បីបិទវា និងប្រើតែ thread តែមួយ
ជម្រើស ``threads`` អាចត្រូវបានប្រើដើម្បីបង្កើតគំរូបណ្ដាញដោយគ្មានការគាំទ្រ threads៖

::

    scons platform=web target=template_release threads=no
    scons platform=web target=template_debug threads=no

ឥឡូវនេះម៉ាស៊ីននឹងត្រូវបានចងក្រងទៅជា WebAssembly ដោយ Emscripten។ នៅពេលបញ្ចប់
ឯកសារលទ្ធផលនឹងត្រូវបានដាក់ក្នុងថតរង ``bin``។ ឈ្មោះរបស់វាគឺ
``godot.web.template_release.wasm32.zip`` សម្រាប់ release ឬ ``godot.web.template_debug.wasm32.zip``
សម្រាប់ debug។

ជាចុងក្រោយ សូមប្ដូរឈ្មោះឯកសារ zip ទៅជា ``web_release.zip`` សម្រាប់
គំរូ release៖

::

    mv bin/godot.web.template_release.wasm32.zip bin/web_release.zip

និង ``web_debug.zip`` សម្រាប់គំរូ debug៖

::

    mv bin/godot.web.template_debug.wasm32.zip bin/web_debug.zip

GDExtension
-----------

គំរូនាំចេញលំនាំដើមមិនរួមបញ្ចូលការគាំទ្រ GDExtension ទេ ដោយសារ
ហេតុផលប្រសិទ្ធភាព និងភាពឆបគ្នា។ សូមមើល
:ref:`ជម្រើសនាំចេញបណ្ដាញ <doc_javascript_export_options>` សម្រាប់ព័ត៌មានបន្ថែម។

អ្នកអាចបង្កើតគំរូនាំចេញដោយប្រើជម្រើស ``dlink_enabled=yes``
ដើម្បីបើកការគាំទ្រ GDExtension៖

::

    scons platform=web dlink_enabled=yes target=template_release
    scons platform=web dlink_enabled=yes target=template_debug

នៅពេលបញ្ចប់ ឯកសារលទ្ធផលនឹងត្រូវបានដាក់ក្នុងថតរង ``bin``។
ឈ្មោះរបស់វានឹងមានបន្ថែម ``.dlink``។

ជាចុងក្រោយ សូមប្ដូរឈ្មោះឯកសារ zip ទៅជា ``web_dlink_release.zip`` និង
``web_dlink_debug.zip`` សម្រាប់គំរូ release និង debug៖

::

    mv bin/godot.web.template_release.wasm32.dlink.zip bin/web_dlink_release.zip
    mv bin/godot.web.template_debug.wasm32.dlink.zip bin/web_dlink_debug.zip

ការបង្កើតកម្មវិធីកែសម្រួល (Editor)
-----------------------------------

វាក៏អាចទៅរួចដែរក្នុងការបង្កើតកំណែកម្មវិធីកែសម្រួល Godot ដែលអាចដំណើរការក្នុង
កម្មវិធីរុករកបណ្ដាញ (browser)។ កំណែកម្មវិធីកែសម្រួលនេះមិនត្រូវបានណែនាំឱ្យប្រើ
ជំនួសកំណែដើម (native build) ឡើយ។ អ្នកអាចបង្កើតកម្មវិធីកែសម្រួលដោយប្រើ៖

::

    scons platform=web target=editor

នៅពេលបញ្ចប់ ឯកសារលទ្ធផលនឹងត្រូវបានដាក់ក្នុងថតរង ``bin``។
ឈ្មោះរបស់វានឹងជា ``godot.web.editor.wasm32.zip``។ អ្នកអាចផ្ទុកឡើងនូវ
មាតិកា zip ទៅកាន់ម៉ាស៊ីនមេបណ្ដាញ (web server) របស់អ្នក ហើយចូលមើលវាជាមួយកម្មវិធីរុករកដើម្បីប្រើកម្មវិធីកែសម្រួល។

សូមយោងទៅ :ref:`ជម្រើសនាំចេញបណ្ដាញ <doc_javascript_export_options>` សម្រាប់តម្រូវការ
ម៉ាស៊ីនមេបណ្ដាញ។

.. tip::

    ឃ្លាំងកូដ Godot រួមបញ្ចូល
    `ស្គ្រីប Python សម្រាប់បង្ហោះម៉ាស៊ីនមេបណ្ដាញមូលដ្ឋាន <https://raw.githubusercontent.com/godotengine/godot/master/platform/web/serve.py>`__។
    វាអាចត្រូវបានប្រើដើម្បីសាកល្បងកម្មវិធីកែសម្រួលបណ្ដាញនៅលើម៉ាស៊ីនផ្ទាល់ខ្លួន។

    បន្ទាប់ពីចងក្រងកម្មវិធីកែសម្រួលរួច សូមពន្លាឯកសារ ZIP ដែលត្រូវបានបង្កើតនៅក្នុង
    ថត ``bin/`` រួចដំណើរការពាក្យបញ្ជាខាងក្រោមនៅក្នុងថតឫសនៃឃ្លាំងកូដ Godot៖

    ::

        # You may need to replace `python` with `python3` on some platforms.
        python platform/web/serve.py

    វានឹងបម្រើមាតិកានៃថត ``bin/`` ហើយបើកកម្មវិធីរុករកបណ្ដាញលំនាំដើម
    ដោយស្វ័យប្រវត្តិ។ នៅក្នុងទំព័រដែលបើកឡើង សូមចូលទៅកាន់ ``godot.editor.html``
    ហើយអ្នកគួរតែអាចសាកល្បងកម្មវិធីកែសម្រួលបណ្ដាញតាមវិធីនេះបាន។

    ចំណាំថា សម្រាប់ការប្រើប្រាស់ជាក់ស្ដែង (production) ម៉ាស៊ីនមេបណ្ដាញដែលផ្អែកលើ Python នេះមិនគួរ
    ត្រូវបានប្រើឡើយ។ ផ្ទុយទៅវិញ អ្នកគួរប្រើម៉ាស៊ីនមេបណ្ដាញដែលមានស្ថិរភាពដូចជា Apache ឬ
    nginx។
