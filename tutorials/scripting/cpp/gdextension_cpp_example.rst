.. _doc_godot_cpp_getting_started:

ការចាប់ផ្តើម (Getting started)
==============================

ទិដ្ឋភាពទូទៅនៃលំហូរការងារ
---------------------------

ក្នុងនាមជា GDExtension godot-cpp មានភាពស្មុគស្មាញក្នុងការប្រើប្រាស់ជាង :ref:`GDScript <doc_gdscript>` និង :ref:`C# <doc_c_sharp>`។
ប្រសិនបើអ្នកសម្រេចចិត្តធ្វើការជាមួយវា ខាងក្រោមនេះគឺជាអ្វីដែលអ្នកអាចរំពឹងថាលំហូរការងាររបស់អ្នកនឹងមានរូបរាងដូច៖

* បង្កើតគម្រោង godot-cpp ថ្មី (ពី `template <https://github.com/godotengine/godot-cpp-template>`__ ឬពីដំបូង ដូចដែលបានពន្យល់ខាងក្រោម)។
* អភិវឌ្ឍកូដរបស់អ្នកជាមួយ :ref:`IDE ដែលអ្នកចូលចិត្ត <toc-devel-configuring_an_ide>` នៅលើម៉ាស៊ីនផ្ទាល់ (locally)។
* Build និងសាកល្បងកូដរបស់អ្នកជាមួយកំណែ Godot ដែលឆបគ្នាចាស់បំផុត។
* បង្កើត builds សម្រាប់វេទិកាទាំងអស់ដែលអ្នកចង់គាំទ្រ (ឧ. ដោយប្រើ `GitHub Actions <https://github.com/godotengine/godot-cpp-template/blob/main/.github/workflows/make_build.yml>`__)។
* ជម្រើសបន្ថែម៖ បោះពុម្ពផ្សាយនៅលើ `Godot Asset Store <https://store.godotengine.org/>`__។

គម្រោងគំរូ
----------

សម្រាប់គម្រោង godot-cpp ដំបូងរបស់អ្នក យើងសូមណែនាំឱ្យចាប់ផ្តើមជាមួយមគ្គុទ្ទេសក៍នេះ ដើម្បីយល់ពីបច្ចេកវិទ្យាដែលពាក់ព័ន្ធនឹង
godot-cpp។ បន្ទាប់ពីអ្នកបានបញ្ចប់ អ្នកអាចប្រើ `godot-cpp template <https://github.com/godotengine/godot-cpp-template>`__
ដែលមានការគ្របដណ្តប់មុខងារកាន់តែប្រសើរ ដូចជា GitHub action pipeline និងកូដគំរូ ``SConstruct`` ដែលមានប្រយោជន៍។
ទោះជាយ៉ាងណាក៏ដោយ template មិនបានពន្យល់ខ្លួនវាទៅដល់កម្រិតលម្អិតខ្ពស់នោះទេ ដែលជាមូលហេតុដែលយើងសូមណែនាំឱ្យឆ្លងកាត់
មគ្គុទ្ទេសក៍នេះជាមុនសិន។

ការរៀបចំគម្រោង
--------------

មានតម្រូវការជាមុនមួយចំនួនដែលអ្នកនឹងត្រូវការ៖

- កម្មវិធី Godot 4 executable។
- C++ compiler។
- SCons ជាឧបករណ៍ build។
- ច្បាប់ចម្លងនៃ `ឃ្លាំង godot-cpp <https://github.com/godotengine/godot-cpp>`__។

សូមមើលផងដែរ :ref:`ការកំណត់រចនាសម្ព័ន្ធ IDE <toc-devel-configuring_an_ide>`
និង :ref:`ការ Compiling <toc-devel-compiling>` ព្រោះឧបករណ៍ build គឺដូចគ្នាបេះបិទ
ទៅនឹងឧបករណ៍ដែលអ្នកត្រូវការដើម្បី compile Godot ពី source។

អ្នកអាចទាញយក `ឃ្លាំង godot-cpp <https://github.com/godotengine/godot-cpp>`__ ពី GitHub ឬឱ្យ Git ធ្វើការជំនួសអ្នក។

.. warning::
    GDExtensions ដែលផ្តោតលើកំណែមុនរបស់ Godot គួរតែដំណើរការនៅក្នុងកំណែតូចៗ (minor versions) បន្ទាប់បាន
    ប៉ុន្តែមិនអាចដំណើរការបញ្ច្រាសវិញបានទេ។ ឧទាហរណ៍ GDExtension ដែលផ្តោតលើ Godot 4.2
    គួរតែដំណើរការបានយ៉ាងល្អនៅក្នុង Godot 4.3 ប៉ុន្តែមួយដែលផ្តោតលើ Godot 4.3 នឹងមិនដំណើរការនៅក្នុង Godot 4.2 ឡើយ។

    មានករណីលើកលែងមួយចំពោះចំណុចនេះ៖ extensions ដែលផ្តោតលើ Godot 4.0 នឹង **មិន** ដំណើរការជាមួយ
    Godot 4.1 និងកំណែក្រោយៗឡើយ (សូមមើល :ref:`updating_your_gdextension_for_godot_4_1`)។

.. note::

    Branches នៃកំណែ GDExtension API ជាក់លាក់លែងត្រូវបានផ្តល់ជូនដោយឡែកពីគ្នាទៀតហើយ។ ជំនួសវិញ អ្នកគួរតែជ្រើសរើសកំណែនៃ
    GDExtension API ដែលអ្នកចង់ប្រើនៅក្នុងការ build របស់ scons ជាមួយ argument ``api_version=4.x``។

ប្រសិនបើអ្នកកំពុងគ្រប់គ្រងកំណែគម្រោងរបស់អ្នកដោយប្រើ Git វាត្រូវបានណែនាំឱ្យបន្ថែមវាជា
Git submodule៖

.. code-block:: none

    mkdir gdextension_cpp_example
    cd gdextension_cpp_example
    git init
    git submodule add https://github.com/godotengine/godot-cpp
    cd godot-cpp
    git submodule update --init

ម្យ៉ាងវិញទៀត អ្នកក៏អាច clone វាទៅក្នុងថតគម្រោងផងដែរ៖

.. code-block:: none

    mkdir gdextension_cpp_example
    cd gdextension_cpp_example
    git clone https://github.com/godotengine/godot-cpp

.. note::

    ប្រសិនបើអ្នកសម្រេចចិត្តទាញយកឃ្លាំង ឬ clone វាទៅក្នុងថតរបស់អ្នក
    សូមប្រាកដថារក្សាប្លង់ថតឱ្យដូចគ្នាទៅនឹងអ្វីដែលយើងបានរៀបចំនៅទីនេះ។ កូដភាគច្រើន
    ដែលយើងនឹងបង្ហាញនៅទីនេះសន្មតថាគម្រោងមានប្លង់នេះ។

ប្រសិនបើអ្នកបាន clone ឧទាហរណ៍ពីតំណភ្ជាប់ដែលបានបញ្ជាក់នៅក្នុងសេចក្តីផ្តើម
submodules មិនត្រូវបានចាប់ផ្តើម (initialized) ដោយស្វ័យប្រវត្តិទេ។ អ្នកនឹងត្រូវអនុវត្ត
ពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: none

    cd gdextension_cpp_example
    git submodule update --init

នេះនឹងចាប់ផ្តើម (initialize) ឃ្លាំងនៅក្នុងថតគម្រោងរបស់អ្នក។

ឥឡូវនេះអ្នកគួរតែរួចរាល់ដើម្បីបន្តទៅការបង្កើត plugin សាមញ្ញមួយ។

ការបង្កើត plugin សាមញ្ញមួយ
---------------------------

ឥឡូវនេះដល់ពេលត្រូវបង្កើត plugin ពិតប្រាកដហើយ។ យើងនឹងចាប់ផ្តើមដោយបង្កើតគម្រោង Godot ទទេមួយ
ដែលនៅក្នុងនោះយើងនឹងដាក់ឯកសារមួយចំនួន។

បើក Godot ហើយបង្កើតគម្រោងថ្មីមួយ។ សម្រាប់ឧទាហរណ៍នេះ យើងនឹងដាក់វានៅក្នុង
ថតដែលមានឈ្មោះថា ``project`` នៅខាងក្នុងរចនាសម្ព័ន្ធថតនៃ GDExtension របស់យើង។

នៅក្នុងគម្រោងរបស់យើង យើងនឹងបង្កើត scene មួយដែលមាន Node ឈ្មោះ "Main" ហើយ
យើងនឹងរក្សាទុកវាជា ``main.tscn``។ យើងនឹងត្រឡប់មករកវានៅពេលក្រោយ។

ត្រឡប់ទៅថត GDExtension module កម្រិតខាងលើវិញ យើងក៏នឹងបង្កើត
ថតរងមួយដែលមានឈ្មោះថា ``src`` ដែលនៅក្នុងនោះយើងនឹងដាក់ឯកសារប្រភព (source files) របស់យើង។

ឥឡូវនេះអ្នកគួរតែមានថត ``project``, ``godot-cpp`` និង ``src``
នៅក្នុង GDExtension module របស់អ្នក។

រចនាសម្ព័ន្ធថតរបស់អ្នកឥឡូវនេះគួរតែមើលទៅដូចនេះ៖

.. code-block:: none

    gdextension_cpp_example/
    |
    +--project/                  # game example/demo to test the extension
    |
    +--godot-cpp/             # C++ bindings
    |
    +--src/                   # source code of the extension we are building


នៅក្នុងថត ``src`` យើងនឹងចាប់ផ្តើមជាមួយការបង្កើតឯកសារ header របស់យើងសម្រាប់
GDExtension node ដែលយើងនឹងបង្កើត។ យើងនឹងដាក់ឈ្មោះវាថា ``gdexample.h``៖

.. code-block:: cpp
    :caption: gdextension_cpp_example/src/gdexample.h

    #pragma once

    #include <godot_cpp/classes/sprite2d.hpp>

    namespace godot {

    class GDExample : public Sprite2D {
        GDCLASS(GDExample, Sprite2D)

    private:
        double time_passed;

    protected:
        static void _bind_methods();

    public:
        GDExample();
        ~GDExample();

        void _process(double delta) override;
    };

    } // namespace godot

មានចំណុចមួយចំនួនដែលគួរកត់សម្គាល់ចំពោះកូដខាងលើ។ យើង include ``sprite2d.hpp`` ដែល
មាន bindings ទៅកាន់ថ្នាក់ Sprite2D។ យើងនឹងពង្រីក (extend) ថ្នាក់នេះនៅក្នុង module របស់យើង។

យើងកំពុងប្រើ namespace ``godot`` ព្រោះអ្វីៗគ្រប់យ៉ាងនៅក្នុង GDExtension ត្រូវបានកំណត់
នៅក្នុង namespace នេះ។

បន្ទាប់មកយើងមាននិយមន័យថ្នាក់ (class definition) របស់យើង ដែលទទួលមរតកពី Sprite2D របស់យើងតាមរយៈ
container class។ យើងនឹងឃើញផលប៉ះពាល់បន្តិចបន្តួចនៃរឿងនេះនៅពេលក្រោយ។ Macro ``GDCLASS``
រៀបចំរឿងខាងក្នុងមួយចំនួនសម្រាប់យើង។

បន្ទាប់ពីនោះ យើងប្រកាស member variable តែមួយគត់ដែលមានឈ្មោះថា ``time_passed``។

នៅក្នុងប្លុកបន្ទាប់ យើងកំពុងកំណត់វិធីសាស្ត្រ (methods) របស់យើង យើងមាន constructor
និង destructor ដែលបានកំណត់ ប៉ុន្តែមានមុខងារពីរផ្សេងទៀតដែលទំនងជាមើលទៅ
ធ្លាប់ស្គាល់សម្រាប់អ្នកខ្លះ និងវិធីសាស្ត្រថ្មីមួយ។

ទីមួយគឺ ``_bind_methods`` ដែលជា static function ដែល Godot នឹង
ហៅដើម្បីរកមើលថាតើវិធីសាស្ត្រណាខ្លះអាចត្រូវបានហៅ និង properties ណាខ្លះដែលវាបង្ហាញ។
ទីពីរគឺមុខងារ ``_process`` របស់យើង ដែលនឹងដំណើរការដូចគ្នាបេះបិទ
ទៅនឹងមុខងារ ``_process`` ដែលអ្នកធ្លាប់ប្រើនៅក្នុង GDScript។

.. note::

    IDE របស់អ្នកអាចរាយការណ៍ពីបញ្ហាជាមួយការ include ``sprite2d.hpp`` រហូតដល់ godot-cpp
    module ត្រូវបាន compile ជាលើកដំបូងនៅជំហានក្រោយ។ ក្នុងអំឡុងពេលជំហាននោះ ឯកសារ header
    មួយចំនួនត្រូវបានបង្កើតឡើង។

ចូរអនុវត្តមុខងាររបស់យើងដោយបង្កើតឯកសារ ``gdexample.cpp`` របស់យើង៖

.. code-block:: cpp
    :caption: gdextension_cpp_example/src/gdexample.cpp

    #include "gdexample.h"
    #include <godot_cpp/core/class_db.hpp>

    using namespace godot;

    void GDExample::_bind_methods() {
    }

    GDExample::GDExample() {
        // Initialize any variables here.
        time_passed = 0.0;
    }

    GDExample::~GDExample() {
        // Add your cleanup here.
    }

    void GDExample::_process(double delta) {
        time_passed += delta;

        Vector2 new_position = Vector2(10.0 + (10.0 * sin(time_passed * 2.0)), 10.0 + (10.0 * cos(time_passed * 1.5)));

        set_position(new_position);
    }

ឯកសារនេះគួរតែត្រង់ទៅត្រង់មក។ យើងកំពុងអនុវត្តវិធីសាស្ត្រនីមួយៗនៃថ្នាក់របស់យើង
ដែលយើងបានកំណត់នៅក្នុងឯកសារ header របស់យើង។

សូមកត់សម្គាល់មុខងារ ``_process`` របស់យើង ដែលតាមដានថាតើពេលវេលាប៉ុន្មានបានកន្លងផុតទៅ
ហើយគណនាទីតាំងថ្មីសម្រាប់ sprite របស់យើងដោយប្រើមុខងារ sine និង cosine។

មានឯកសារ C++ មួយទៀតដែលយើងត្រូវការ; យើងនឹងដាក់ឈ្មោះវាថា ``register_types.cpp``។
GDExtension plugin របស់យើងអាចមានថ្នាក់ច្រើន ដែលថ្នាក់នីមួយៗមានឯកសារ header និង source ផ្ទាល់ខ្លួន
ដូចដែលយើងបានអនុវត្ត ``GDExample`` ខាងលើ។ អ្វីដែលយើងត្រូវការឥឡូវនេះ
គឺកូដខ្លីមួយដែលប្រាប់ Godot អំពីថ្នាក់ទាំងអស់នៅក្នុង GDExtension plugin របស់យើង។

.. code-block:: cpp
    :caption: gdextension_cpp_example/src/register_types.cpp

    #include "register_types.h"

    #include "gdexample.h"

    #include <gdextension_interface.h>
    #include <godot_cpp/core/defs.hpp>
    #include <godot_cpp/godot.hpp>

    using namespace godot;

    void initialize_example_module(ModuleInitializationLevel p_level) {
        if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
            return;
        }

        GDREGISTER_CLASS(GDExample);
    }

    void uninitialize_example_module(ModuleInitializationLevel p_level) {
        if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
            return;
        }
    }

    extern "C" {
    // Initialization.
    GDExtensionBool GDE_EXPORT example_library_init(GDExtensionInterfaceGetProcAddress p_get_proc_address, const GDExtensionClassLibraryPtr p_library, GDExtensionInitialization *r_initialization) {
        godot::GDExtensionBinding::InitObject init_obj(p_get_proc_address, p_library, r_initialization);

        init_obj.register_initializer(initialize_example_module);
        init_obj.register_terminator(uninitialize_example_module);
        init_obj.set_minimum_library_initialization_level(MODULE_INITIALIZATION_LEVEL_SCENE);

        return init_obj.init();
    }
    }

មុខងារ ``initialize_example_module`` និង ``uninitialize_example_module`` ត្រូវបាន
ហៅរៀងៗខ្លួននៅពេល Godot ផ្ទុក plugin របស់យើង និងនៅពេលវាដកវាចេញ។ អ្វីទាំងអស់ដែលយើងកំពុងធ្វើនៅទីនេះ
គឺឆ្លងកាត់មុខងារនៅក្នុង bindings module របស់យើងដើម្បីចាប់ផ្តើម (initialize) ពួកវា ប៉ុន្តែអ្នកប្រហែលជាត្រូវរៀបចំអ្វីៗបន្ថែមទៀតអាស្រ័យលើ
តម្រូវការរបស់អ្នក។ យើងហៅ macro ``GDREGISTER_CLASS`` សម្រាប់ថ្នាក់នីមួយៗរបស់យើងនៅក្នុងបណ្ណាល័យរបស់យើង។

.. note::

    អ្នកអាចស្វែងរកព័ត៌មានអំពី ``GDREGISTER_CLASS`` (និងជម្រើសផ្សេងទៀត) នៅ :ref:`doc_object_class`។

មុខងារសំខាន់គឺមុខងារទីបីដែលមានឈ្មោះថា ``example_library_init``។
ដំបូងយើងហៅមុខងារមួយនៅក្នុងបណ្ណាល័យ bindings របស់យើងដែលបង្កើត initialization object។
Object នេះចុះឈ្មោះមុខងារចាប់ផ្តើម (initialization) និងបញ្ចប់ (termination) នៃ GDExtension។
លើសពីនេះ វាកំណត់កម្រិតនៃការចាប់ផ្តើម (core, servers, scene, editor, level)។

ជាចុងក្រោយ យើងត្រូវការឯកសារ header សម្រាប់ ``register_types.cpp`` ដែលមានឈ្មោះថា
``register_types.h``។

.. code-block:: cpp
    :caption: gdextension_cpp_example/src/register_types.h

    #pragma once

    #include <godot_cpp/core/class_db.hpp>

    using namespace godot;

    void initialize_example_module(ModuleInitializationLevel p_level);
    void uninitialize_example_module(ModuleInitializationLevel p_level);

ការ Compile plugin
------------------

ដើម្បី compile គម្រោង យើងត្រូវកំណត់ពីរបៀបដែល SCons គួរតែ compile វា
ដោយប្រើឯកសារ ``SConstruct`` ដែលយោងទៅលើឯកសារមួយនៅក្នុង ``godot-cpp``។
ការសរសេរវាពីដំបូងគឺហួសពីវិសាលភាពនៃមេរៀននេះ ប៉ុន្តែអ្នកអាចទាញយក
:download:`ឯកសារ SConstruct ដែលយើងបានរៀបចំ <files/cpp_example/SConstruct>`។
យើងនឹងគ្របដណ្តប់ឧទាហរណ៍លម្អិតដែលអាចប្ដូរតាមបំណងបានច្រើនជាងនេះអំពីរបៀបប្រើប្រាស់
ឯកសារ build ទាំងនេះនៅក្នុងមេរៀនបន្ទាប់។

.. note::

    ឯកសារ ``SConstruct`` នេះត្រូវបានសរសេរឡើងដើម្បីប្រើជាមួយ ``godot-cpp`` master ចុងក្រោយបំផុត
    អ្នកប្រហែលជាត្រូវធ្វើការផ្លាស់ប្តូរតិចតួចនៅពេលប្រើវាជាមួយកំណែចាស់ៗ ឬ
    យោងទៅលើឯកសារ ``SConstruct`` នៅក្នុងឯកសារ Godot 4.x។

នៅពេលអ្នកបានទាញយកឯកសារ ``SConstruct`` រួចហើយ សូមដាក់វានៅក្នុងរចនាសម្ព័ន្ធថត GDExtension របស់អ្នក
នៅជាប់នឹង ``godot-cpp``, ``src`` និង ``project`` បន្ទាប់មកដំណើរការ៖

.. code-block:: bash

    scons platform=<platform> api_version=4.x

អ្នកអាចលុបជម្រើស ``platform`` ចេញបាន ប្រសិនបើអ្នកកំពុង compile សម្រាប់វេទិកាដែលអ្នក
កំពុងប្រើប្រាស់បច្ចុប្បន្ន។ បញ្ជីនៃជម្រើស ``platform`` ដែលមានអាស្រ័យលើថាតើ
platform dependencies ណាខ្លះត្រូវបានដំឡើង (ប្រើ ``platform=list`` ដើម្បីមើលវេទិកាដែលមានទាំងអស់)។
សូមមើល :ref:`doc_introduction_to_the_buildsystem` សម្រាប់ព័ត៌មានលម្អិត។ ទោះជាយ៉ាងណាក៏ដោយ អ្នកត្រូវតែជ្រើសរើស
api_version ណាមួយដែលអ្នកកំពុងផ្តោតលើ (ឧ. 4.7)។

ឥឡូវនេះអ្នកគួរតែអាចរកឃើញបណ្ណាល័យដែលបាន compile រួចនៅក្នុង ``project/bin/``។

.. note::

    នៅទីនេះ យើងបាន compile ទាំង godot-cpp និងបណ្ណាល័យ gdexample របស់យើងជា debug
    builds ដែលជាលំនាំដើម។ សម្រាប់ optimized builds អ្នកគួរតែ compile
    ពួកវាដោយប្រើជម្រើស ``target=template_release``។

.. note::

    អាស្រ័យលើ IDE ឬ Language Server (ឧ. clangd) របស់អ្នក អ្នកក៏ប្រហែលជាចង់បង្កើត
    ឯកសារ ``compile_commands.json`` នៅក្នុងថត gdextension_cpp_example របស់អ្នកផងដែរ។ Language servers មួយចំនួន
    ត្រូវការឯកសារនេះដើម្បីផ្តល់ព័ត៌មាន include path និងការណែនាំបំពេញកូដ (completion recommendations)។ ដើម្បីធ្វើបែបនេះ
    សូមប្រាកដថាថតបច្ចុប្បន្នរបស់អ្នកគឺ ``gdextension_cpp_example``។

    ដំណើរការពាក្យបញ្ជាខាងក្រោមដើម្បីបង្កើត ``compile_commands.json``៖

    .. code-block:: none

        scons compiledb=yes api_version=4.x compile_commands.json

ការប្រើប្រាស់ GDExtension module
--------------------------------

មុនពេលយើងត្រឡប់ចូលទៅក្នុង Godot វិញ យើងត្រូវបង្កើតឯកសារមួយទៀតនៅក្នុង
``project/bin/``។

ឯកសារនេះប្រាប់ Godot ឱ្យដឹងថាតើ dynamic libraries ណាខ្លះគួរតែត្រូវបាន
ផ្ទុកសម្រាប់វេទិកានីមួយៗ និងមុខងារចូល (entry function) សម្រាប់ module។ វាត្រូវបានគេហៅថា ``gdexample.gdextension``។

.. code-block:: none

    [configuration]

    entry_symbol = "example_library_init"
    compatibility_minimum = "4.1"
    reloadable = true

    [libraries]

    macos.debug = "./libgdexample.macos.template_debug.dylib"
    macos.release = "./libgdexample.macos.template_release.dylib"
    windows.debug.x86_32 = "./gdexample.windows.template_debug.x86_32.dll"
    windows.release.x86_32 = "./gdexample.windows.template_release.x86_32.dll"
    windows.debug.x86_64 = "./gdexample.windows.template_debug.x86_64.dll"
    windows.release.x86_64 = "./gdexample.windows.template_release.x86_64.dll"
    linux.debug.x86_64 = "./libgdexample.linux.template_debug.x86_64.so"
    linux.release.x86_64 = "./libgdexample.linux.template_release.x86_64.so"
    linux.debug.arm64 = "./libgdexample.linux.template_debug.arm64.so"
    linux.release.arm64 = "./libgdexample.linux.template_release.arm64.so"
    linux.debug.rv64 = "./libgdexample.linux.template_debug.rv64.so"
    linux.release.rv64 = "./libgdexample.linux.template_release.rv64.so"

ឯកសារនេះមានផ្នែក ``configuration`` ដែលគ្រប់គ្រងមុខងារចូលនៃ module។
អ្នកក៏គួរតែកំណត់កំណែ Godot អប្បបរមាដែលឆបគ្នាជាមួយ ``compatibility_minimum``
ដែលការពារកំណែចាស់ៗរបស់ Godot ពីការព្យាយាមផ្ទុក extension របស់អ្នក។
ទង់ ``reloadable`` បើកដំណើរការការផ្ទុកឡើងវិញដោយស្វ័យប្រវត្តិនៃ extension របស់អ្នកដោយ editor រាល់ពេលដែលអ្នក recompile វា
ដោយមិនចាំបាច់បិទបើក editor ឡើងវិញឡើយ។ នេះដំណើរការតែនៅពេលអ្នក compile extension របស់អ្នកក្នុង debug mode (លំនាំដើម) ប៉ុណ្ណោះ។

ផ្នែក ``libraries`` គឺជាផ្នែកដ៏សំខាន់៖ វាប្រាប់ Godot ពីទីតាំងនៃ
dynamic library នៅក្នុង filesystem របស់គម្រោងសម្រាប់វេទិកាដែលគាំទ្រនីមួយៗ។ វា
ក៏នឹងនាំឱ្យ *មានតែ* ឯកសារនោះប៉ុណ្ណោះដែលត្រូវបាន export នៅពេលអ្នក export គម្រោង
ដែលមានន័យថា data pack នឹងមិនមានផ្ទុកបណ្ណាល័យដែលមិនឆបគ្នាជាមួយ
វេទិកាគោលដៅឡើយ។

អ្នកអាចស្វែងយល់បន្ថែមអំពីឯកសារ ``.gdextension`` នៅ :ref:`doc_gdextension_file`។

ខាងក្រោមនេះគឺជាទិដ្ឋភាពទូទៅមួយទៀតដើម្បីពិនិត្យមើលរចនាសម្ព័ន្ធឯកសារត្រឹមត្រូវ៖

.. code-block:: none

    gdextension_cpp_example/
    |
    +--project/                  # game example/demo to test the extension
    |   |
    |   +--main.tscn
    |   |
    |   +--bin/
    |       |
    |       +--gdexample.gdextension
    |
    +--godot-cpp/             # C++ bindings
    |
    +--src/                   # source code of the extension we are building
    |   |
    |   +--register_types.cpp
    |   +--register_types.h
    |   +--gdexample.cpp
    |   +--gdexample.h

ដល់ពេលត្រឡប់ចូលទៅក្នុង Godot វិញហើយ។ យើងផ្ទុក main scene ដែលយើងបានបង្កើតតាំងពី
ដំបូង ហើយឥឡូវនេះបន្ថែម GDExample node ដែលទើបមានថ្មីទៅក្នុង scene៖

.. image:: img/gdextension_cpp_nodes.webp

យើងនឹងកំណត់និមិត្តសញ្ញា Godot ទៅឱ្យ node នេះជា texture របស់យើង ហើយបិទ
property ``centered``៖

.. image:: img/gdextension_cpp_sprite.webp

ទីបំផុត យើងរួចរាល់ដើម្បីដំណើរការគម្រោងហើយ៖

.. video:: img/gdextension_cpp_animated.webm
   :alt: វីដេអូថតអេក្រង់នៃបង្អួចហ្គេម ដែលមាននិមិត្តសញ្ញា Godot កំពុងផ្លាស់ទីនៅជ្រុងខាងឆ្វេងផ្នែកខាងលើ
   :autoplay:
   :loop:
   :muted:
   :align: default

ការបន្ថែម properties
--------------------

GDScript អនុញ្ញាតឱ្យអ្នកបន្ថែម properties ទៅក្នុង script របស់អ្នកដោយប្រើពាក្យគន្លឹះ ``export``។
នៅក្នុង GDExtension អ្នកត្រូវចុះឈ្មោះ properties ជាមួយមុខងារ getter និង setter
ឬអនុវត្តវិធីសាស្ត្រ ``_get_property_list``, ``_get`` និង ``_set`` នៃ object ដោយផ្ទាល់
(ប៉ុន្តែនោះគឺហួសពីវិសាលភាពនៃមេរៀននេះឆ្ងាយណាស់)។

ចូរបន្ថែម property មួយដែលអនុញ្ញាតឱ្យយើងគ្រប់គ្រង amplitude នៃរលករបស់យើង។

នៅក្នុងឯកសារ ``gdexample.h`` របស់យើង យើងត្រូវបន្ថែម member variable និងមុខងារ getter និង setter៖

.. code-block:: cpp

    ...
    private:
        double time_passed;
        double amplitude;

    public:
        void set_amplitude(const double p_amplitude);
        double get_amplitude() const;
    ...

នៅក្នុងឯកសារ ``gdexample.cpp`` របស់យើង យើងត្រូវធ្វើការផ្លាស់ប្តូរមួយចំនួន យើងនឹងបង្ហាញតែ
វិធីសាស្ត្រដែលយើងបញ្ចប់ការផ្លាស់ប្តូរប៉ុណ្ណោះ កុំលុបបន្ទាត់ដែលយើងបានរំលងចោល៖

.. code-block:: cpp

    void GDExample::_bind_methods() {
        ClassDB::bind_method(D_METHOD("get_amplitude"), &GDExample::get_amplitude);
        ClassDB::bind_method(D_METHOD("set_amplitude", "p_amplitude"), &GDExample::set_amplitude);

        ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "amplitude"), "set_amplitude", "get_amplitude");
    }

    GDExample::GDExample() {
        // Initialize any variables here.
        time_passed = 0.0;
        amplitude = 10.0;
    }

    void GDExample::_process(double delta) {
        time_passed += delta;

        Vector2 new_position = Vector2(
            amplitude + (amplitude * sin(time_passed * 2.0)),
            amplitude + (amplitude * cos(time_passed * 1.5))
        );

        set_position(new_position);
    }

    void GDExample::set_amplitude(const double p_amplitude) {
        amplitude = p_amplitude;
    }

    double GDExample::get_amplitude() const {
        return amplitude;
    }

នៅពេលដែលអ្នក compile module ជាមួយនឹងការផ្លាស់ប្តូរទាំងនេះរួចរាល់ អ្នកនឹងឃើញថា
property មួយត្រូវបានបន្ថែមទៅក្នុងចំណុចប្រទាក់របស់យើង។ ឥឡូវនេះអ្នកអាចផ្លាស់ប្តូរ property នេះបាន ហើយ
នៅពេលអ្នកដំណើរការគម្រោងរបស់អ្នក អ្នកនឹងឃើញថារូបតំណាង Godot របស់យើងធ្វើដំណើរតាម
រាងធំជាងមុន។

ចូរធ្វើដូចគ្នានេះដែរ ប៉ុន្តែសម្រាប់ល្បឿននៃចលនា (animation) របស់យើង ហើយប្រើមុខងារ setter និង getter។
ឯកសារ header ``gdexample.h`` របស់យើងម្តងទៀតត្រូវការតែកូដបន្ថែមពីរបីបន្ទាត់ប៉ុណ្ណោះ៖

.. code-block:: cpp

    ...
        double amplitude;
        double speed;
    ...
        void _process(double delta) override;
        void set_speed(const double p_speed);
        double get_speed() const;
    ...

នេះតម្រូវឱ្យមានការផ្លាស់ប្តូរបន្តិចបន្តួចទៀតចំពោះឯកសារ ``gdexample.cpp`` របស់យើង ម្តងទៀតយើងកំពុងតែ
បង្ហាញវិធីសាស្ត្រដែលបានផ្លាស់ប្តូរប៉ុណ្ណោះ ដូច្នេះកុំលុបអ្វីដែលយើងកំពុងរំលងចោល៖

.. code-block:: cpp

    void GDExample::_bind_methods() {
        ...
        ClassDB::bind_method(D_METHOD("get_speed"), &GDExample::get_speed);
        ClassDB::bind_method(D_METHOD("set_speed", "p_speed"), &GDExample::set_speed);

        ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "speed", PROPERTY_HINT_RANGE, "0,20,0.01"), "set_speed", "get_speed");
    }

    GDExample::GDExample() {
        time_passed = 0.0;
        amplitude = 10.0;
        speed = 1.0;
    }

    void GDExample::_process(double delta) {
        time_passed += speed * delta;

        Vector2 new_position = Vector2(
            amplitude + (amplitude * sin(time_passed * 2.0)),
            amplitude + (amplitude * cos(time_passed * 1.5))
        );

        set_position(new_position);
    }

    ...

    void GDExample::set_speed(const double p_speed) {
        speed = p_speed;
    }

    double GDExample::get_speed() const {
        return speed;
    }

ឥឡូវនេះនៅពេលដែលគម្រោងត្រូវបាន compile យើងនឹងឃើញ property មួយទៀតឈ្មោះថា speed។
ការផ្លាស់ប្តូរតម្លៃរបស់វានឹងធ្វើឱ្យចលនាដើរលឿនជាងមុន ឬយឺតជាងមុន។
លើសពីនេះ យើងបានបន្ថែម property range ដែលពិពណ៌នាអំពីជួរដែលតម្លៃអាចស្ថិតនៅ។
Arguments ពីរដំបូងគឺជាតម្លៃអប្បបរមា និងអតិបរមា ហើយទីបីគឺទំហំជំហាន (step size)។

.. note::

    ដើម្បីភាពសាមញ្ញ យើងគ្រាន់តែប្រើ hint_range នៃវិធីសាស្ត្រ property ប៉ុណ្ណោះ។
    មានជម្រើសជាច្រើនទៀតដែលត្រូវជ្រើសរើស។ ជម្រើសទាំងនេះអាចត្រូវបានប្រើដើម្បី
    កំណត់រចនាសម្ព័ន្ធបន្ថែមទៀតអំពីរបៀបដែល properties ត្រូវបានបង្ហាញ និងកំណត់នៅខាង Godot។
    អ្នកអាចស្វែងរកព័ត៌មានបន្ថែមអំពី property hints នៅទីនេះ :ref:`@GlobalScope<enum_@GlobalScope_PropertyHint>`។

Signals
-------

ចុងក្រោយប៉ុន្តែមិនសំខាន់តិចទេ signals ក៏ដំណើរការពេញលេញនៅក្នុង GDExtension ផងដែរ។ ការឱ្យ extension របស់អ្នក
ឆ្លើយតបទៅនឹង signal ដែលបញ្ចេញដោយ object ផ្សេងទៀត តម្រូវឱ្យអ្នកហៅ ``connect``
នៅលើ object នោះ។ យើងមិនអាចនឹកឃើញឧទាហរណ៍ល្អសម្រាប់រូបតំណាង Godot ដែលញ័ររបស់យើងទេ យើង
នឹងត្រូវបង្ហាញឧទាហរណ៍ដែលពេញលេញជាងនេះឆ្ងាយណាស់។

នេះគឺជាវាក្យសម្ព័ន្ធដែលត្រូវការ៖

.. code-block:: cpp

    some_other_node->connect("the_signal", Callable(this, "my_method"));

ដើម្បីភ្ជាប់ signal ``the_signal`` របស់យើងពី node ផ្សេងទៀតជាមួយវិធីសាស្ត្ររបស់យើង
``my_method`` យើងត្រូវផ្តល់ឱ្យវិធីសាស្ត្រ ``connect`` នូវឈ្មោះនៃ signal
និង ``Callable`` មួយ។ ``Callable`` ផ្ទុកព័ត៌មានអំពី object ដែលវិធីសាស្ត្រមួយ
អាចត្រូវបានហៅនៅលើវា។ នៅក្នុងករណីរបស់យើង វាភ្ជាប់ object instance បច្ចុប្បន្នរបស់យើង ``this`` ជាមួយ
វិធីសាស្ត្រ ``my_method`` នៃ object។ បន្ទាប់មកវិធីសាស្ត្រ ``connect`` នឹងបន្ថែមវាទៅក្នុង
អ្នកសង្កេតការណ៍ (observers) នៃ ``the_signal``។ រាល់ពេលដែល ``the_signal`` ត្រូវបានបញ្ចេញឥឡូវនេះ Godot ដឹងថា
វិធីសាស្ត្រណាមួយនៃ object ណាមួយដែលវាត្រូវហៅ។

សូមចំណាំថាអ្នកអាចហៅ ``my_method`` បានលុះត្រាតែអ្នកបានចុះឈ្មោះវាពីមុននៅក្នុង
វិធីសាស្ត្រ ``_bind_methods`` របស់អ្នក។ បើមិនដូច្នោះទេ Godot នឹងមិនដឹងអំពីអត្ថិភាព
នៃ ``my_method`` ឡើយ។

ដើម្បីស្វែងយល់បន្ថែមអំពី ``Callable`` សូមពិនិត្យមើលឯកសារយោងថ្នាក់នៅទីនេះ៖ :ref:`Callable <class_Callable>`។

ការឱ្យ object របស់អ្នកបញ្ចេញ signals គឺជារឿងធម្មតាជាង។ សម្រាប់រូបតំណាង Godot ដែលញ័ររបស់យើង
យើងនឹងធ្វើអ្វីមួយដែលសាមញ្ញដើម្បីបង្ហាញពីរបៀបដែលវាដំណើរការ។ យើងនឹង
បញ្ចេញ signal រាល់ពេលដែលមួយវិនាទីបានកន្លងផុតទៅ ហើយបញ្ជូនទីតាំងថ្មីទៅជាមួយ។

នៅក្នុងឯកសារ header ``gdexample.h`` របស់យើង យើងត្រូវកំណត់ member ថ្មី ``time_emit``៖

.. code-block:: cpp

    ...
        double time_passed;
        double time_emit;
        double amplitude;
    ...

លើកនេះ ការផ្លាស់ប្តូរនៅក្នុង ``gdexample.cpp`` មានភាពលម្អិតជាងមុន។ ដំបូង
អ្នកនឹងត្រូវកំណត់ ``time_emit = 0.0;`` នៅក្នុងវិធីសាស្ត្រ ``_init`` របស់យើង ឬនៅក្នុង
constructor របស់យើង។ យើងនឹងពិនិត្យមើលការផ្លាស់ប្តូរចាំបាច់ 2 ផ្សេងទៀតម្តងមួយៗ។

នៅក្នុងវិធីសាស្ត្រ ``_bind_methods`` របស់យើង យើងត្រូវប្រកាស signal របស់យើង។ នេះត្រូវបានធ្វើ
ដូចខាងក្រោម៖

.. code-block:: cpp

    void GDExample::_bind_methods() {
        ...
        ADD_PROPERTY(PropertyInfo(Variant::FLOAT, "speed", PROPERTY_HINT_RANGE, "0,20,0.01"), "set_speed", "get_speed");

        ADD_SIGNAL(MethodInfo("position_changed", PropertyInfo(Variant::OBJECT, "node"), PropertyInfo(Variant::VECTOR2, "new_pos")));
    }

នៅទីនេះ macro ``ADD_SIGNAL`` របស់យើងអាចជាការហៅតែមួយជាមួយ ``MethodInfo`` argument។
Parameter ដំបូងរបស់ ``MethodInfo`` នឹងជាឈ្មោះរបស់ signal ហើយ parameters ដែលនៅសល់របស់វា
គឺជាប្រភេទ ``PropertyInfo`` ដែលពិពណ៌នាអំពីចំណុចសំខាន់ៗនៃ parameter នីមួយៗនៃវិធីសាស្ត្រ។
``PropertyInfo`` parameters ត្រូវបានកំណត់ដោយប្រភេទទិន្នន័យនៃ parameter និងបន្ទាប់មកឈ្មោះ
ដែល parameter នឹងមានតាមលំនាំដើម។

ដូច្នេះនៅទីនេះ យើងបន្ថែម signal មួយ ជាមួយ ``MethodInfo`` ដែលដាក់ឈ្មោះ signal ថា "position_changed"។
``PropertyInfo`` parameters ពិពណ៌នាអំពី arguments សំខាន់ពីរ មួយមានប្រភេទ ``Object`` មួយទៀត
មានប្រភេទ ``Vector2`` ដែលមានឈ្មោះរៀងៗខ្លួនថា "node" និង "new_pos"។

បន្ទាប់មក យើងនឹងត្រូវផ្លាស់ប្តូរវិធីសាស្ត្រ ``_process`` របស់យើង៖

.. code-block:: cpp

    void GDExample::_process(double delta) {
        time_passed += speed * delta;

        Vector2 new_position = Vector2(
            amplitude + (amplitude * sin(time_passed * 2.0)),
            amplitude + (amplitude * cos(time_passed * 1.5))
        );

        set_position(new_position);

        time_emit += delta;
        if (time_emit > 1.0) {
            emit_signal("position_changed", this, new_position);

            time_emit = 0.0;
        }
    }

បន្ទាប់ពីមួយវិនាទីបានកន្លងផុតទៅ យើងបញ្ចេញ signal របស់យើង ហើយកំណត់ counter របស់យើងឡើងវិញ។ យើងអាចបន្ថែម
តម្លៃ parameter របស់យើងដោយផ្ទាល់ទៅ ``emit_signal``។

នៅពេលដែលបណ្ណាល័យ GDExtension ត្រូវបាន compile យើងអាចចូលទៅក្នុង Godot ហើយជ្រើសរើស sprite node របស់យើង។
នៅក្នុង **Node** dock យើងអាចរកឃើញ signal ថ្មីរបស់យើង ហើយភ្ជាប់វាដោយចុច
ប៊ូតុង **Connect** ឬចុចពីរដងលើ signal។ យើងបានបន្ថែម script នៅលើ
main node របស់យើង ហើយអនុវត្ត signal របស់យើងដូចនេះ៖

.. code-block:: gdscript

    extends Node

    func _on_Sprite2D_position_changed(node, new_pos):
        print("The position of " + node.get_class() + " is now " + str(new_pos))

រៀងរាល់មួយវិនាទី យើងបង្ហាញទីតាំងរបស់យើងទៅកាន់ console។

ជំហានបន្ទាប់
------------

យើងសង្ឃឹមថាឧទាហរណ៍ខាងលើបានបង្ហាញអ្នកពីមូលដ្ឋានគ្រឹះ។ អ្នកអាចបង្កើតបន្ថែមលើឧទាហរណ៍នេះដើម្បីបង្កើត scripts ពេញលេញ
ដើម្បីគ្រប់គ្រង nodes នៅក្នុង Godot ដោយប្រើ C++!

ជំនួសឱ្យការផ្អែកគម្រោងរបស់អ្នកលើការដំឡើងឧទាហរណ៍ខាងលើ យើងសូមណែនាំឱ្យចាប់ផ្តើមឡើងវិញឥឡូវនេះដោយ clone
`godot-cpp template <https://github.com/godotengine/godot-cpp-template>`__ ហើយផ្អែកគម្រោងរបស់អ្នកលើវា។
វាមានការគ្របដណ្តប់មុខងារកាន់តែប្រសើរ ដូចជា GitHub build action និងកូដគំរូ ``SConstruct`` បន្ថែមដែលមានប្រយោជន៍។
