.. _doc_godot_cpp_build_system:

ប្រព័ន្ធស្ថាបនាចម្បង៖ ការធ្វើការជាមួយ SCons
===========================================

.. seealso:: ទំព័រនេះចងក្រងឯកសារអំពីរបៀប compile godot-cpp។ ប្រសិនបើអ្នកកំពុងស្វែងរករបៀប compile Godot ជំនួសវិញ សូមមើល
             :ref:`doc_introduction_to_the_buildsystem`។

`godot-cpp <https://github.com/godotengine/godot-cpp>`__ ប្រើប្រាស់ `SCons <https://scons.org>`__ ជាប្រព័ន្ធស្ថាបនាចម្បងរបស់វា។
វាត្រូវបានយកគំរូតាម :ref:`ប្រព័ន្ធស្ថាបនារបស់ Godot <doc_compiling_index>` ហើយពាក្យបញ្ជាមួយចំនួនដែលមាននៅទីនោះ ក៏មាននៅក្នុងគម្រោង godot-cpp ផងដែរ។

ការចាប់ផ្តើម (Getting started)
------------------------------

ដើម្បី build គម្រោង godot-cpp ជាទូទៅវាគ្រប់គ្រាន់ហើយក្នុងការដំឡើង `SCons <https://scons.org>`__ ហើយគ្រាន់តែដំណើរការវា
នៅក្នុងថតគម្រោង៖

    scons

អ្នកប្រហែលជាចង់ស្វែងយល់អំពីជម្រើសដែលមាន៖

    scons --help

ដើម្បី re-build គម្រោងរបស់អ្នកឱ្យស្អាតឡើងវិញ សូមបន្ថែម ``--clean`` ទៅក្នុងពាក្យបញ្ជា build របស់អ្នក៖

    scons --clean

អ្នកអាចស្វែងរកព័ត៌មានបន្ថែមអំពី SCons arguments ទូទៅ និងទម្រង់ build នៅក្នុង
`មគ្គុទ្ទេសក៍អ្នកប្រើប្រាស់ SCons <https://scons.org/doc/latest/HTML/scons-user/index.html>`__។ ពាក្យបញ្ជាបន្ថែមអាចត្រូវបានបន្ថែមដោយ
គម្រោង godot-cpp នីមួយៗ ដូច្នេះសូមពិនិត្យមើលឯកសារជាក់លាក់របស់ពួកគេសម្រាប់ព័ត៌មានបន្ថែមអំពីពាក្យបញ្ជាទាំងនោះ។

ការកំណត់រចនាសម្ព័ន្ធ IDE
--------------------------

IDE ភាគច្រើនអាចប្រើឯកសារ ``compile_commands.json`` ដើម្បីយល់ពីគម្រោង C++។ អ្នកអាចបង្កើតវាជាមួយ godot-cpp ដោយប្រើ
ពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: shell

   # Generate compile_commands.json while compiling.
   scons compiledb=yes

   # Generate compile_commands.json without compiling.
   scons compiledb=yes compile_commands.json

សម្រាប់ព័ត៌មានបន្ថែម សូមពិនិត្យមើល :ref:`មគ្គុទ្ទេសក៍កំណត់រចនាសម្ព័ន្ធ IDE <doc_configuring_an_ide>`។
ទោះបីជាពួកវាត្រូវបានសរសេរសម្រាប់អ្នករួមចំណែក Godot engine ក៏ដោយ ក៏ពួកវាអាចអនុវត្តបានយ៉ាងទូលំទូលាយចំពោះគម្រោង godot-cpp ផងដែរ។

ការផ្ទុក GDExtension របស់អ្នកនៅក្នុង Godot
------------------------------------------

Godot ផ្ទុក GDExtensions ដោយស្វែងរកឯកសារ :ref:`.gdextension <doc_gdextension_file>` នៅក្នុងថតគម្រោង។
ឯកសារ ``.gdextension`` ត្រូវបានប្រើដើម្បីជ្រើសរើស និងផ្ទុក binary ដែលឆបគ្នាជាមួយកុំព្យូទ័រ / ប្រព័ន្ធប្រតិបត្តិការបច្ចុប្បន្ន។

`godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__ ក៏ដូចជា
:ref:`ផ្នែកចាប់ផ្តើម (Getting Started) <doc_godot_cpp_getting_started>` ផ្តល់នូវឧទាហរណ៍ឯកសារ ``.gdextension`` សម្រាប់ GDExtensions
ដែលឆបគ្នាយ៉ាងទូលំទូលាយជាមួយប្រព័ន្ធផ្សេងៗគ្នាជាច្រើន។

ការ Build សម្រាប់វេទិកាច្រើន (Building for multiple platforms)
--------------------------------------------------------------

GDExtensions ត្រូវបានរំពឹងថានឹងដំណើរការលើប្រព័ន្ធផ្សេងៗគ្នាជាច្រើន ដែលប្រព័ន្ធនីមួយៗមាន binaries និងការកំណត់រចនាសម្ព័ន្ធ build ដាច់ដោយឡែក។
ប្រសិនបើអ្នកកំពុងមានគម្រោងបោះពុម្ពផ្សាយ GDExtension របស់អ្នក យើងសូមណែនាំឱ្យអ្នកផ្តល់ binaries សម្រាប់ការកំណត់រចនាសម្ព័ន្ធទាំងអស់ដែលបាន
រៀបរាប់នៅក្នុង `.gdextension file <https://github.com/godotengine/godot-cpp-template/blob/main/demo/bin/example.gdextension>`__
របស់ `godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__។

មានវិធីពេញនិយមពីរយ៉ាងដែលអាចសម្រេចបាននូវ cross platform builds៖

- ឧបករណ៍ Cross-platform build
- Continuous Integration (CI)

`godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__ មានផ្ទុក
`ការដំឡើងគំរូ <https://github.com/godotengine/godot-cpp-template/tree/main/.github/workflows>`__
សម្រាប់លំហូរការងារ CI ដែលមានមូលដ្ឋានលើ GitHub។

ការប្រើប្រាស់ឯកសារ API ផ្ទាល់ខ្លួន
----------------------------------

រាល់ branch របស់ godot-cpp ភ្ជាប់មកជាមួយឯកសារ API (``extension_api.json``) ដែលសមស្របសម្រាប់
កំណែ Godot រៀងៗខ្លួន (ឧ. branch ``4.3`` ភ្ជាប់មកជាមួយឯកសារ API ដែលឆបគ្នា
ជាមួយ Godot កំណែ ``4.3`` និងកំណែក្រោយៗ)។

ទោះជាយ៉ាងណាក៏ដោយ អ្នកប្រហែលជាចង់ប្រើ ``extension_api.json`` ផ្ទាល់ខ្លួន ឧទាហរណ៍៖

* ប្រសិនបើអ្នកចង់ប្រើ APIs ចុងក្រោយបំផុតពី Godot ``master``។
* ប្រសិនបើអ្នក :ref:`build Godot ដោយខ្លួនឯង <doc_compiling_index>` ជាមួយជម្រើសខុសពី builds ផ្លូវការ (ឧ. ``disable_3d=yes`` ឬ ``precision=double``)។
* ប្រសិនបើអ្នកចង់ប្រើ APIs ដែលបង្ហាញដោយ custom modules។

ដើម្បីប្រើឯកសារ API ផ្ទាល់ខ្លួន ដំបូងអ្នកត្រូវបង្កើតវាចេញពី Godot executable ដែលសមស្រប៖

.. code-block:: shell

    godot --dump-extension-api

ឯកសារ ``extension_api.json`` ដែលជាលទ្ធផលនឹងត្រូវបានបង្កើតនៅក្នុងថតរបស់ executable។
ដើម្បីប្រើវា អ្នកអាចបន្ថែម ``custom_api_file`` ទៅក្នុងពាក្យបញ្ជា build របស់អ្នក៖

.. code-block:: shell

    scons platform=<platform> custom_api_file=<PATH_TO_FILE>

ម្យ៉ាងវិញទៀត អ្នកអាចបន្ថែមវាជាឯកសារ API លំនាំដើមទៅក្នុងគម្រោងរបស់អ្នក ដោយបន្ថែម
បន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ SConstruct របស់អ្នក៖

.. code-block:: python

    localEnv["custom_api_file"] = "extension_api.json"

.. _doc_godot_cpp_modifying_generated_files:

ការកែប្រែឯកសារដែលបានបង្កើត (Modifying generated files)
---------------------------------------------------------

ប្រសិនបើអ្នកត្រូវកែប្រែឯកសារដែលបង្កើតដោយ godot-cpp ប្រព័ន្ធ *hook system* របស់វាគឺជាវិធីត្រឹមត្រូវ
ក្នុងការធ្វើបែបនោះ។ យើងផ្តល់ជូនថ្នាក់ ``BindingGeneratorHooks`` ដែលមានទីតាំងនៅ ``godot-cpp/tools/binding_generator_hooks.py``។
Custom hooks របស់អ្នកគឺជាថ្នាក់ python ដែលពង្រីក (extends) ``BindingGeneratorHooks`` និងបដិសេធ (overrides)
វិធីសាស្ត្រ (មួយចំនួន) របស់វា។ បន្ទាប់ពីកំណត់ subclass របស់អ្នករួច អ្នកគួរតែ export instance របស់វា
ពី ``SConstruct`` របស់អ្នកជាមួយ key ``binding_hooks`` ទៅកាន់ ``SConstruct`` របស់ godot-cpp។
តាមវិធីនេះ អ្នកប្រាប់ ``SConstruct`` របស់ godot-cpp ឱ្យដឹងអំពីថ្នាក់របស់អ្នក សូមមើលឧទាហរណ៍ខាងក្រោមសម្រាប់
វិធីមួយក្នុងការធ្វើបែបនេះ។

ឧទាហរណ៍
~~~~~~~~

ឧទាហរណ៍នេះបន្ថែម string constant នៃរាល់ signal នៅក្នុងថ្នាក់មួយទៅក្នុង class header របស់វា។
ឧទាហរណ៍ នៅក្នុង ``base_button.hpp`` យើងនឹងបន្ថែម ``static constexpr char SIGNAL_PRESSED[] = "pressed";``
សម្រាប់ signal ``pressed``។ យើងនឹងប្រើឯកសារ ``SConstruct`` ពី `godot-cpp template <https://github.com/godotengine/godot-cpp-template>`__។
យើងចាប់ផ្តើមដោយបង្កើត `custom_generator.py` នៅ root នៃគម្រោងរបស់យើង។ វាគ្រាន់តែ override
``alter_engine_class_header`` ប៉ុណ្ណោះ ព្រោះនោះជាអ្វីទាំងអស់ដែលយើងត្រូវការ។

.. code-block:: python
    :caption: custom_generator.py

    import sys

    sys.path.insert(0, "godot-cpp")
    from tools.binding_generator_hooks import BindingGeneratorHooks

    class CustomBindingGeneratorHooks(BindingGeneratorHooks):
        def alter_engine_class_header(self, class_api, lines):
            signals = []
            if "signals" in class_api:
                for signal_api in class_api["signals"]:
                    name = signal_api["name"]
                    signal_constant = "\tstatic constexpr char SIGNAL_" + name.upper() + '[] = "' + name + '";'
                    signals.append(signal_constant)
                try:
                    idx = lines.index("public:") + 1
                    for signal_const in signals:
                        lines.insert(idx, signal_const)
                        idx += 1
                except ValueError:
                    print("no public keyword found, not adding signals")
            return lines

បន្ទាប់មក យើង import ថ្នាក់នេះនៅក្នុងឯកសារ ``SConstruct`` របស់យើង៖

.. code-block:: python

    from custom_generator import CustomBindingGeneratorHooks

លើសពីនេះ យើងកែសម្រួលបន្ទាត់ដែល export អថេរទៅកាន់ ``godot-cpp/SConstruct`` ដើម្បីបញ្ចូល instance នៃថ្នាក់របស់យើង ដូចតទៅ៖

.. code-block:: python

   env = SConscript("godot-cpp/SConstruct", {"env": env, "customs": customs, "binding_hooks": CustomBindingGeneratorHooks()})

នេះគឺជាអ្វីគ្រប់យ៉ាងដែលអ្នកត្រូវការ នៅពេលអ្នកបង្កើតឯកសារឡើងវិញ ពួកវាគួរតែមានផ្ទុក signal name constants សម្រាប់ signals ទាំងអស់នៅក្នុងឯកសារ API។
