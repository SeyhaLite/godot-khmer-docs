.. _doc_custom_modules_in_cpp:

ម៉ូឌុលផ្ទាល់ខ្លួនក្នុង C++ (Custom modules in C++)
===================================================

ម៉ូឌុល
-------

Godot អនុញ្ញាតឱ្យពង្រីកម៉ាស៊ីនតាមរបៀបម៉ូឌុល។ ម៉ូឌុលថ្មីៗអាចត្រូវបាន
បង្កើត ហើយបន្ទាប់មកបើក/បិទ។ នេះអនុញ្ញាតឱ្យបន្ថែមមុខងារម៉ាស៊ីនថ្មីៗ
នៅគ្រប់កម្រិតដោយមិនចាំបាច់កែប្រែ core ដែលអាចត្រូវបានបំបែក
ដើម្បីប្រើប្រាស់ និងប្រើឡើងវិញនៅក្នុងម៉ូឌុលផ្សេងៗ។

ម៉ូឌុលមានទីតាំងនៅក្នុងថតរង ``modules/`` នៃប្រព័ន្ធ build។
តាមលំនាំដើម ម៉ូឌុលរាប់សិបត្រូវបានបើកដំណើរការ ដូចជា GDScript (ដែលពិតណាស់
មិនមែនជាផ្នែកនៃម៉ាស៊ីនមូលដ្ឋានទេ) ការគាំទ្រ GridMap ម៉ូឌុល regular expressions
និងម៉ូឌុលផ្សេងៗទៀត។ ម៉ូឌុលថ្មីៗជាច្រើនតាមការចង់បានអាចត្រូវបាន
បង្កើត និងបញ្ចូលគ្នា។ ប្រព័ន្ធ SCons build នឹងដោះស្រាយវាដោយរលូន។

ប្រើសម្រាប់អ្វី?
----------------

ខណៈពេលដែលវាត្រូវបានណែនាំថាភាគច្រើននៃហ្គេមគួរតែត្រូវបានសរសេរដោយប្រើ scripting (ព្រោះ
វាជាការសន្សំសំចៃពេលវេលាដ៏ច្រើនសន្ធឹកសន្ធាប់) វាពិតជាអាចទៅរួចទាំងស្រុងក្នុងការប្រើប្រាស់ C++
ជំនួសវិញ។ ការបន្ថែមម៉ូឌុល C++ អាចមានប្រយោជន៍ក្នុងសេណារីយ៉ូខាងក្រោម៖

-  ការភ្ជាប់ library ខាងក្រៅទៅកាន់ Godot (ដូចជា PhysX, FMOD ជាដើម)។
-  ការបង្កើនប្រសិទ្ធភាពផ្នែកសំខាន់ៗនៃហ្គេម។
-  ការបន្ថែមមុខងារថ្មីទៅកាន់ម៉ាស៊ីន និង/ឬ editor។
-  ការ port ហ្គេមដែលមានស្រាប់មកកាន់ Godot។
-  សរសេរហ្គេមថ្មីទាំងស្រុងជាភាសា C++ ព្រោះអ្នកមិនអាចរស់នៅដោយគ្មាន C++ បាន។


.. note::

    ខណៈពេលដែលអាចប្រើម៉ូឌុលសម្រាប់តក្កវិជ្ជាហ្គេមផ្ទាល់ខ្លួនបាន
    :ref:`GDExtension <doc_gdextension>` ជាទូទៅសមស្របជាង ព្រោះវាមិន
    តម្រូវឱ្យមានការ recompile ម៉ាស៊ីនបន្ទាប់ពីការផ្លាស់ប្តូរកូដរៀងរាល់លើកឡើយ។

    ម៉ូឌុល C++ ត្រូវបានត្រូវការជាចម្បងនៅពេលដែល GDExtension មិនគ្រប់គ្រាន់ ហើយការរួមបញ្ចូលម៉ាស៊ីន
    កាន់តែស៊ីជម្រៅត្រូវបានទាមទារ។

.. _doc_creating_custom_modules_in_cpp:

ការបង្កើតម៉ូឌុលថ្មី
-------------------

មុនពេលបង្កើតម៉ូឌុល សូមប្រាកដថាអ្នកបាន :ref:`ទាញយកកូដប្រភពរបស់ Godot
និង compile វា <toc-devel-compiling>`។

ដើម្បីបង្កើតម៉ូឌុលថ្មី ជំហានដំបូងគឺបង្កើតថតមួយនៅខាងក្នុង
``modules/``។ ប្រសិនបើអ្នកចង់ថែទាំម៉ូឌុលដោយឡែកពីគេ អ្នកអាច checkout
VCS ផ្សេងទៀតចូលទៅក្នុង modules ហើយប្រើប្រាស់វា។

ម៉ូឌុលឧទាហរណ៍នឹងត្រូវបានហៅថា "summator" (``godot/modules/summator``)។
នៅខាងក្នុង យើងនឹងបង្កើត class summator មួយ៖

.. code-block:: cpp
    :caption: godot/modules/summator/summator.h

    #pragma once

    #include "core/object/ref_counted.h"

    class Summator : public RefCounted {
        GDCLASS(Summator, RefCounted);

        int count;

    protected:
        static void _bind_methods();

    public:
        void add(int p_value);
        void reset();
        int get_total() const;

        Summator();
    };

ហើយបន្ទាប់មកឯកសារ cpp។

.. code-block:: cpp
    :caption: godot/modules/summator/summator.cpp

    #include "summator.h"

    #include "core/object/class_db.h"

    void Summator::add(int p_value) {
        count += p_value;
    }

    void Summator::reset() {
        count = 0;
    }

    int Summator::get_total() const {
        return count;
    }

    void Summator::_bind_methods() {
        ClassDB::bind_method(D_METHOD("add", "value"), &Summator::add);
        ClassDB::bind_method(D_METHOD("reset"), &Summator::reset);
        ClassDB::bind_method(D_METHOD("get_total"), &Summator::get_total);
    }

    Summator::Summator() {
        count = 0;
    }

បន្ទាប់មក class ថ្មីត្រូវតែចុះបញ្ជីតាមវិធីណាមួយ ដូច្នេះឯកសារពីរទៀត
ត្រូវតែត្រូវបានបង្កើត៖

.. code-block:: none

    register_types.h
    register_types.cpp

.. important::
    ឯកសារទាំងនេះត្រូវតែស្ថិតនៅក្នុងថតកម្រិតកំពូលនៃម៉ូឌុលរបស់អ្នក (នៅជាប់នឹង
    ឯកសារ ``SCsub`` និង ``config.py`` របស់អ្នក) ដើម្បីឱ្យម៉ូឌុលត្រូវបានចុះបញ្ជីយ៉ាងត្រឹមត្រូវ។

ឯកសារទាំងនេះគួរតែមានខ្លឹមសារដូចខាងក្រោម៖

.. code-block:: cpp
    :caption: godot/modules/summator/register_types.h

    #include "modules/register_module_types.h"

    void initialize_summator_module(ModuleInitializationLevel p_level);
    void uninitialize_summator_module(ModuleInitializationLevel p_level);
    /* yes, the word in the middle must be the same as the module folder name */

.. code-block:: cpp
    :caption: godot/modules/summator/register_types.cpp

    #include "register_types.h"

    #include "core/object/class_db.h"
    #include "summator.h"

    void initialize_summator_module(ModuleInitializationLevel p_level) {
        if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
            return;
        }
        ClassDB::register_class<Summator>();
    }

    void uninitialize_summator_module(ModuleInitializationLevel p_level) {
        if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
            return;
        }
       // Nothing to do here in this example.
    }

បន្ទាប់មក យើងត្រូវបង្កើតឯកសារ ``SCsub`` ដើម្បីឱ្យប្រព័ន្ធ build compile
ម៉ូឌុលនេះ៖

.. code-block:: python
    :caption: godot/modules/summator/SCsub

    # SCsub

    Import('env')

    env.add_source_files(env.modules_sources, "*.cpp") # Add all cpp files to the build

ជាមួយនឹងប្រភពច្រើន អ្នកក៏អាចបន្ថែមឯកសារនីមួយៗដោយឡែកពីគ្នាទៅក្នុងបញ្ជី string របស់ Python
បានផងដែរ៖

.. code-block:: python

    src_list = ["summator.cpp", "other.cpp", "etc.cpp"]
    env.add_source_files(env.modules_sources, src_list)

នេះអនុញ្ញាតឱ្យមានលទ្ធភាពដ៏មានអានុភាពដោយប្រើ Python ដើម្បីបង្កើតបញ្ជីឯកសារ
ដោយប្រើ loops និង logic statements។ សូមមើលម៉ូឌុលមួយចំនួនដែលភ្ជាប់មកជាមួយ Godot តាមលំនាំដើម
សម្រាប់ឧទាហរណ៍។

ដើម្បីបន្ថែមថត include សម្រាប់ឱ្យ compiler រកមើល អ្នកអាចបន្ថែមវាទៅក្នុង
paths របស់ environment៖

.. code-block:: python

    env.Append(CPPPATH=["mylib/include"]) # this is a relative path
    env.Append(CPPPATH=["#myotherlib/include"]) # this is an 'absolute' path

ប្រសិនបើអ្នកចង់បន្ថែម compiler flags ផ្ទាល់ខ្លួននៅពេល build ម៉ូឌុលរបស់អ្នក អ្នកត្រូវ clone
``env`` ជាមុនសិន ដើម្បីកុំឱ្យវាបន្ថែម flags ទាំងនោះទៅការ build ទាំងមូលរបស់ Godot (ដែលអាចបង្កឱ្យមានកំហុស)។
ឧទាហរណ៍ ``SCsub`` ដែលមាន custom flags៖

.. code-block:: python
    :caption: godot/modules/summator/SCsub

    Import('env')

    module_env = env.Clone()
    module_env.add_source_files(env.modules_sources, "*.cpp")
    # Append CCFLAGS flags for both C and C++ code.
    module_env.Append(CCFLAGS=['-O2'])
    # If you need to, you can:
    # - Append CFLAGS for C code only.
    # - Append CXXFLAGS for C++ code only.

ហើយចុងក្រោយ ឯកសារកំណត់រចនាសម្ព័ន្ធសម្រាប់ម៉ូឌុល នេះគឺជា
ស្គ្រីប Python ដែលត្រូវតែមានឈ្មោះថា ``config.py``៖

.. code-block:: python
    :caption: godot/modules/summator/config.py

    # config.py

    def can_build(env, platform):
        return True

    def configure(env):
        pass

ម៉ូឌុលត្រូវបានសួរថាតើវាអាច build សម្រាប់វេទិកាជាក់លាក់នោះបានឬអត់ (ក្នុង
ករណីនេះ ``True`` មានន័យថាវានឹង build សម្រាប់គ្រប់វេទិកាទាំងអស់)។

ហើយប៉ុណ្ណឹងឯង។ សង្ឃឹមថាវាមិនស្មុគស្មាញពេកទេ! ម៉ូឌុលរបស់អ្នកគួរតែមានរូបរាងដូច
ខាងក្រោម៖

.. code-block:: none

    godot/modules/summator/config.py
    godot/modules/summator/summator.h
    godot/modules/summator/summator.cpp
    godot/modules/summator/register_types.h
    godot/modules/summator/register_types.cpp
    godot/modules/summator/SCsub

បន្ទាប់មកអ្នកអាច zip វា ហើយចែករំលែកម៉ូឌុលជាមួយអ្នកដទៃទៀត។ នៅពេល
build សម្រាប់គ្រប់វេទិកាទាំងអស់ (ការណែនាំនៅក្នុងផ្នែកមុនៗ)
ម៉ូឌុលរបស់អ្នកនឹងត្រូវបានបញ្ចូល។

ការប្រើប្រាស់ម៉ូឌុល
-------------------

ឥឡូវនេះអ្នកអាចប្រើប្រាស់ម៉ូឌុលដែលអ្នកទើបបង្កើតថ្មីពីស្គ្រីបណាមួយក៏បាន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var s = Summator.new()
    s.add(10)
    s.add(20)
    s.add(30)
    print(s.get_total())
    s.reset()

លទ្ធផលនឹងបង្ហាញ ``60``។

.. seealso:: ឧទាហរណ៍ Summator ខាងលើគឺល្អសម្រាប់ម៉ូឌុលតូចៗ និងផ្ទាល់ខ្លួន
  ប៉ុន្តែចុះប្រសិនបើអ្នកចង់ប្រើប្រាស់ library ខាងក្រៅដែលធំជាងនេះវិញ? សូមយោងទៅ
  :ref:`doc_binding_to_external_libraries` សម្រាប់ព័ត៌មានលម្អិតអំពីការភ្ជាប់ទៅកាន់
  libraries ខាងក្រៅ។

.. warning:: ប្រសិនបើម៉ូឌុលរបស់អ្នកត្រូវបានបម្រុងទុកសម្រាប់ចូលប្រើពីគម្រោងដែលកំពុងដំណើរការ
             (មិនមែនគ្រាន់តែពី editor ទេ) អ្នកត្រូវតែ recompile គ្រប់ export
             template ដែលអ្នកមានគម្រោងប្រើផងដែរ បន្ទាប់មកបញ្ជាក់ path ទៅកាន់ custom
             template នៅក្នុង export preset នីមួយៗ។ បើមិនដូច្នោះទេ អ្នកនឹងជួបកំហុសនៅពេល
             ដំណើរការគម្រោង ដោយសារម៉ូឌុលមិនត្រូវបាន compile នៅក្នុង export
             template នោះទេ។ សូមមើលទំព័រ :ref:`Compiling <toc-devel-compiling>`
             សម្រាប់ព័ត៌មានបន្ថែម។

ការ Compile ម៉ូឌុលពីខាងក្រៅ
----------------------------

ការ compile ម៉ូឌុលពាក់ព័ន្ធនឹងការផ្លាស់ទីកូដប្រភពរបស់ម៉ូឌុលដោយផ្ទាល់ទៅក្រោម
ថត ``modules/`` របស់ម៉ាស៊ីន។ ខណៈពេលដែលនេះជាវិធីត្រង់បំផុតដើម្បី
compile ម៉ូឌុល មានហេតុផលមួយចំនួនដែលធ្វើឱ្យវាប្រហែលជាមិនមែនជា
រឿងជាក់ស្តែងដែលត្រូវធ្វើនោះទេ៖

1. ការដែលត្រូវចម្លងកូដប្រភពម៉ូឌុលដោយដៃរាល់ពេលដែលអ្នកចង់ compile
   ម៉ាស៊ីនដោយមាន ឬគ្មានម៉ូឌុល ឬការចាត់វិធានការបន្ថែមដែលត្រូវការដើម្បី
   បិទម៉ូឌុលដោយដៃក្នុងអំឡុងពេល compilation ជាមួយជម្រើស build ស្រដៀងនឹង
   ``module_summator_enabled=no``។ ការបង្កើត symbolic links ក៏អាចជាដំណោះស្រាយមួយដែរ
   ប៉ុន្តែអ្នកប្រហែលជាត្រូវជម្នះការរឹតត្បិតរបស់ OS បន្ថែមទៀត ដូចជាការត្រូវការ
   សិទ្ធិ symbolic link ប្រសិនបើធ្វើបែបនេះតាមរយៈស្គ្រីប។

2. អាស្រ័យលើថាតើអ្នកត្រូវធ្វើការជាមួយកូដប្រភពរបស់ម៉ាស៊ីនឬអត់ ឯកសារ
   ម៉ូឌុលដែលបន្ថែមដោយផ្ទាល់ទៅ ``modules/`` ផ្លាស់ប្តូរ working tree ទៅដល់
   ចំណុចដែលការប្រើប្រាស់ VCS (ដូចជា ``git``) បង្ហាញថាមានភាពស្មុគស្មាញ ព្រោះអ្នកត្រូវ
   ប្រាកដថាមានតែកូដដែលទាក់ទងនឹងម៉ាស៊ីនប៉ុណ្ណោះដែលត្រូវបាន commit ដោយការច្រោះ
   ការផ្លាស់ប្តូរ។

ដូច្នេះប្រសិនបើអ្នកយល់ថារចនាសម្ព័ន្ធឯករាជ្យនៃ custom modules គឺចាំបាច់ ចូរ
យកម៉ូឌុល "summator" របស់យើង ហើយផ្លាស់ទីវាទៅថតមេ (parent directory) របស់ម៉ាស៊ីន៖

.. code-block:: shell

    mkdir ../modules
    mv modules/summator ../modules

Compile ម៉ាស៊ីនជាមួយម៉ូឌុលរបស់យើងដោយផ្តល់ជម្រើស build ``custom_modules``
ដែលទទួលយកបញ្ជីនៃ directory paths ដែលបំបែកដោយសញ្ញាក្បៀសដែលមាន custom C++
modules ស្រដៀងគ្នាទៅនឹងខាងក្រោម៖

.. code-block:: shell

    scons custom_modules=../modules

ប្រព័ន្ធ build នឹងរកឃើញម៉ូឌុលទាំងអស់នៅក្រោមថត ``../modules``
ហើយ compile ពួកវាតាមនោះ រួមទាំងម៉ូឌុល "summator" របស់យើងផងដែរ។

.. warning::

    Path ណាមួយដែលបញ្ជូនទៅ ``custom_modules`` នឹងត្រូវបានបម្លែងទៅជា absolute path
    នៅខាងក្នុង ជាមធ្យោបាយមួយដើម្បីបែងចែករវាង custom និង built-in modules។ វា
    មានន័យថាកិច្ចការដូចជាការបង្កើតឯកសារម៉ូឌុលអាចពឹងផ្អែកលើ
    រចនាសម្ព័ន្ធ path ជាក់លាក់នៅលើម៉ាស៊ីនរបស់អ្នក។

.. seealso::

    :ref:`ការណែនាំអំពីប្រព័ន្ធ build - ជម្រើស build សម្រាប់ custom modules <doc_buildsystem_custom_modules>`។

ការកំណត់ការចាប់ផ្តើមប្រភេទម៉ូឌុលតាមបំណង
---------------------------------------

ម៉ូឌុលអាចធ្វើអន្តរកម្មជាមួយ built-in engine classes ផ្សេងទៀតនៅពេលដំណើរការ (runtime) និងថែមទាំង
ប៉ះពាល់ដល់របៀបដែល core types ត្រូវបានចាប់ផ្តើម។ រហូតមកដល់ពេលនេះ យើងបានប្រើ
``register_summator_types`` ជាវិធីមួយដើម្បីនាំយក module classes មកប្រើប្រាស់
នៅក្នុងម៉ាស៊ីន។

លំដាប់ត្រួសៗនៃការរៀបចំម៉ាស៊ីនអាចត្រូវបានសង្ខេបជាបញ្ជីនៃ
type registration methods ខាងក្រោម៖

.. code-block:: cpp

    preregister_module_types();
    preregister_server_types();
    register_core_singletons();
    register_server_types();
    register_scene_types();
    EditorNode::register_editor_types();
    register_platform_apis();
    register_module_types();
    initialize_physics();
    initialize_navigation_server();
    register_server_singletons();
    register_driver_types();
    ScriptServer::init_languages();

Class ``Summator`` របស់យើងត្រូវបានចាប់ផ្តើមក្នុងអំឡុងពេលហៅ ``register_module_types()``។
ស្រមៃថាយើងត្រូវការបំពេញតាម module runtime dependency ទូទៅមួយចំនួន
(ដូចជា singletons) ឬអនុញ្ញាតឱ្យយើងបដិសេធ (override) engine method callbacks ដែលមានស្រាប់
មុនពេលពួកវាអាចត្រូវបានកំណត់ដោយម៉ាស៊ីនខ្លួនឯង។ ក្នុងករណីនោះ យើងចង់
ធានាថា module classes របស់យើងត្រូវបានចុះបញ្ជី *មុន* built-in type ផ្សេងទៀតទាំងអស់។

នេះគឺជាកន្លែងដែលយើងអាចកំណត់ method ជម្រើស ``preregister_summator_types()``
ដែលនឹងត្រូវបានហៅមុនអ្វីៗទាំងអស់ក្នុងអំឡុងពេល
ដំណាក់កាលរៀបចំម៉ាស៊ីន ``preregister_module_types()``។

ឥឡូវនេះយើងត្រូវបន្ថែម method នេះទៅក្នុងឯកសារ header និង source របស់ ``register_types``៖

.. code-block:: cpp
    :caption: godot/modules/summator/register_types.h

    #define MODULE_SUMMATOR_HAS_PREREGISTER
    void preregister_summator_types();

    void register_summator_types();
    void unregister_summator_types();

.. note:: មិនដូច register methods ផ្សេងទៀតទេ យើងត្រូវកំណត់ដោយផ្ទាល់នូវ
          ``MODULE_SUMMATOR_HAS_PREREGISTER`` ដើម្បីឱ្យប្រព័ន្ធ build ដឹងថា
          method calls ពាក់ព័ន្ធណាខ្លះដែលត្រូវបញ្ចូលនៅពេល compile។ ឈ្មោះរបស់ម៉ូឌុល
          ក៏ត្រូវតែបម្លែងទៅជាអក្សរធំ (uppercase) ផងដែរ។

.. code-block:: cpp
    :caption: godot/modules/summator/register_types.cpp

    #include "register_types.h"

    #include "core/object/class_db.h"
    #include "summator.h"

    void preregister_summator_types() {
        // Called before any other core types are registered.
        // Nothing to do here in this example.
    }

    void register_summator_types() {
        ClassDB::register_class<Summator>();
    }

    void unregister_summator_types() {
       // Nothing to do here in this example.
    }

ការសរសេរឯកសារណែនាំផ្ទាល់ខ្លួន
------------------------------

ការសរសេរឯកសារណែនាំអាចមើលទៅដូចជាការងារគួរឱ្យធុញទ្រាន់ ប៉ុន្តែវាត្រូវបានណែនាំយ៉ាងខ្លាំង
ឱ្យសរសេរឯកសារសម្រាប់ម៉ូឌុលដែលអ្នកទើបបង្កើតថ្មី ដើម្បីធ្វើឱ្យអ្នកប្រើប្រាស់កាន់តែងាយស្រួលទទួលបានអត្ថប្រយោជន៍
ពីវា។ មិនបាច់និយាយទេ កូដដែលអ្នកបានសរសេរកាលពីមួយឆ្នាំមុនអាចក្លាយជា
មើលមិនស្គាល់ដូចកូដដែលសរសេរដោយអ្នកផ្សេង ដូច្នេះសូមធ្វើល្អចំពោះ
ខ្លួនអ្នកនៅពេលអនាគត!

មានជំហានជាច្រើនដើម្បីរៀបចំឯកសារផ្ទាល់ខ្លួនសម្រាប់ម៉ូឌុល៖

1. បង្កើតថតថ្មីមួយនៅក្នុងថតឫស (root) នៃម៉ូឌុល។ ឈ្មោះថតអាចជា
   អ្វីក៏បាន ប៉ុន្តែយើងនឹងប្រើឈ្មោះ ``doc_classes`` នៅទូទាំងផ្នែកនេះ។

2. ឥឡូវនេះ យើងត្រូវកែសម្រួល ``config.py`` ដោយបន្ថែមកូដខ្លីខាងក្រោម៖

   .. code-block:: python

        def get_doc_path():
            return "doc_classes"

        def get_doc_classes():
            return [
                "Summator",
            ]

អនុគមន៍ ``get_doc_path()`` ត្រូវបានប្រើដោយប្រព័ន្ធ build ដើម្បីកំណត់
ទីតាំងនៃឯកសារ។ ក្នុងករណីនេះ ពួកវានឹងស្ថិតនៅក្នុងថត
``modules/summator/doc_classes``។ ប្រសិនបើអ្នកមិនកំណត់វាទេ
doc path សម្រាប់ម៉ូឌុលរបស់អ្នកនឹងត្រឡប់ទៅប្រើថត ``doc/classes`` ចម្បងវិញ។

Method ``get_doc_classes()`` គឺចាំបាច់សម្រាប់ប្រព័ន្ធ build ដើម្បី
ដឹងថាតើ classes ដែលបានចុះបញ្ជីណាខ្លះជារបស់ម៉ូឌុល។ អ្នកត្រូវរាយឈ្មោះ
classes ទាំងអស់របស់អ្នកនៅទីនេះ។ Classes ដែលអ្នកមិនបានរាយឈ្មោះនឹងទៅស្ថិតនៅក្នុង
ថត ``doc/classes`` ចម្បង។

.. tip::

    អ្នកអាចប្រើ Git ដើម្បីពិនិត្យមើលថាតើអ្នកបានភ្លេច classes មួយចំនួនរបស់អ្នកឬអត់ ដោយពិនិត្យមើល
    ឯកសារដែលមិនទាន់បានតាមដាន (untracked files) ជាមួយ ``git status``។ ឧទាហរណ៍៖

    ::

        git status

    លទ្ធផលឧទាហរណ៍៖

    ::

        Untracked files:
            (use "git add <file>..." to include in what will be committed)

            doc/classes/MyClass2D.xml
            doc/classes/MyClass4D.xml
            doc/classes/MyClass5D.xml
            doc/classes/MyClass6D.xml
            ...


3. ឥឡូវនេះយើងអាចបង្កើតឯកសារណែនាំបានហើយ៖

យើងអាចធ្វើបែបនេះតាមរយៈការដំណើរការ doctool របស់ Godot ពោលគឺ ``godot --doctool <path>``
ដែលនឹងទាញយកឯកសារយោង API របស់ម៉ាស៊ីនទៅកាន់ ``<path>`` ដែលបានផ្តល់ឱ្យជាទម្រង់ XML។

ក្នុងករណីរបស់យើង យើងនឹងចង្អុលវាទៅកាន់ថតឫសនៃឃ្លាំងកូដដែលបាន clone។ អ្នកអាចចង្អុលវា
ទៅកាន់ថតផ្សេងទៀត ហើយគ្រាន់តែចម្លងឯកសារដែលអ្នកត្រូវការប៉ុណ្ណោះ។

ដំណើរការពាក្យបញ្ជា៖

::

    bin/<godot_binary> --doctool .

ឥឡូវនេះប្រសិនបើអ្នកចូលទៅកាន់ថត ``godot/modules/summator/doc_classes`` អ្នកនឹងឃើញ
ថាវាមានឯកសារ ``Summator.xml`` ឬ classes ផ្សេងទៀត ដែលអ្នកបានយោង
នៅក្នុងអនុគមន៍ ``get_doc_classes`` របស់អ្នក។

កែសម្រួលឯកសារដោយអនុវត្តតាម `មគ្គុទ្ទេសក៍ class reference <https://docs.godotengine.org/en/latest/engine_details/class_reference/index.html>`__ ហើយ recompile ម៉ាស៊ីន។

នៅពេលដំណើរការ compile ត្រូវបានបញ្ចប់ ឯកសារណែនាំនឹងអាចចូលមើលបាននៅក្នុង
ប្រព័ន្ធឯកសារណែនាំដែលភ្ជាប់មកជាមួយរបស់ម៉ាស៊ីន។

ដើម្បីរក្សាឯកសារណែនាំឱ្យទាន់សម័យ អ្វីដែលអ្នកត្រូវធ្វើគឺគ្រាន់តែកែប្រែ
ឯកសារ XML មួយ ហើយ recompile ម៉ាស៊ីនចាប់ពីពេលនេះតទៅ។

ប្រសិនបើអ្នកផ្លាស់ប្តូរ API នៃម៉ូឌុលរបស់អ្នក អ្នកក៏អាចទាញយកឯកសារឡើងវិញបានផងដែរ ពួកវានឹងមានផ្ទុក
អ្វីដែលអ្នកបានបន្ថែមពីមុន។ ជាការពិតណាស់ ប្រសិនបើអ្នកចង្អុលវាទៅកាន់ថត godot របស់អ្នក
សូមប្រាកដថាអ្នកមិនបាត់បង់ការងារដោយការទាញយកឯកសារចាស់ៗពី engine build ចាស់
ជាន់ពីលើឯកសារថ្មីៗនោះទេ។

សូមចំណាំថាប្រសិនបើអ្នកមិនមានសិទ្ធិសរសេរទៅកាន់ ``<path>`` ដែលអ្នកបានផ្តល់ឱ្យទេ
អ្នកអាចនឹងជួបកំហុសស្រដៀងនឹងខាងក្រោម៖

.. code-block:: console

    ERROR: Can't write doc file: docs/doc/classes/@GDScript.xml
       At: editor/doc/doc_data.cpp:956

.. _doc_custom_module_unit_tests:

ការសរសេរ unit tests ផ្ទាល់ខ្លួន
--------------------------------

វាអាចទៅរួចក្នុងការសរសេរ unit tests ដោយឡែកពីគេជាផ្នែកមួយនៃម៉ូឌុល C++។ ប្រសិនបើអ្នក
មិនទាន់ស៊ាំនឹងដំណើរការ unit testing នៅក្នុង Godot ទេ សូមយោងទៅ
:ref:`doc_unit_testing`។

នីតិវិធីមានដូចខាងក្រោម៖

1. បង្កើតថតថ្មីមួយឈ្មោះ ``tests/`` នៅក្រោមថតឫសនៃម៉ូឌុលរបស់អ្នក៖

.. code-block:: console

    cd modules/summator
    mkdir tests
    cd tests

2. បង្កើត test suite ថ្មីមួយ៖ ``test_summator.h``។ ឈ្មោះ header ត្រូវតែមានបុព្វបទ
   ``test_`` ដើម្បីឱ្យប្រព័ន្ធ build អាចប្រមូលវា និងបញ្ចូលវាជាផ្នែកមួយ
   នៃ ``tests/test_main.cpp`` ដែលជាកន្លែងដែល tests ត្រូវបានដំណើរការ។

3. សរសេរ test cases មួយចំនួន។ នេះគឺជាឧទាហរណ៍មួយ៖

.. code-block:: cpp
    :caption: godot/modules/summator/tests/test_summator.h

    #pragma once

    #include "tests/test_macros.h"

    #include "modules/summator/summator.h"

    namespace TestSummator {

    TEST_CASE("[Modules][Summator] Adding numbers") {
        Ref<Summator> s = memnew(Summator);
        CHECK(s->get_total() == 0);

        s->add(10);
        CHECK(s->get_total() == 10);

        s->add(20);
        CHECK(s->get_total() == 30);

        s->add(30);
        CHECK(s->get_total() == 60);

        s->reset();
        CHECK(s->get_total() == 0);
    }

    } // namespace TestSummator

4. Compile ម៉ាស៊ីនជាមួយ ``scons tests=yes`` ហើយដំណើរការ tests ជាមួយ
   ពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: console

    ./bin/<godot_binary> --test --source-file="*test_summator*" --success

ឥឡូវនេះអ្នកគួរតែឃើញ assertions ដែលជាប់ (passing assertions) ហើយ។

.. _doc_custom_module_icons:

ការបន្ថែមរូបតំណាង editor ផ្ទាល់ខ្លួន
------------------------------------

ស្រដៀងគ្នាទៅនឹងរបៀបដែលអ្នកអាចសរសេរឯកសារណែនាំដោយឡែកពីគេនៅក្នុងម៉ូឌុលដែរ
អ្នកក៏អាចបង្កើតរូបតំណាងផ្ទាល់ខ្លួនសម្រាប់ classes ដើម្បីបង្ហាញនៅក្នុង editor ផងដែរ។

សម្រាប់ដំណើរការជាក់ស្តែងនៃការបង្កើតរូបតំណាង editor ដើម្បីបញ្ចូលទៅក្នុងម៉ាស៊ីន
សូមយោងទៅ :ref:`doc_editor_icons` ជាមុនសិន។

នៅពេលដែលអ្នកបានបង្កើតរូបតំណាងរបស់អ្នករួចហើយ សូមបន្តជំហានខាងក្រោម៖

1. បង្កើតថតថ្មីមួយនៅក្នុងថតឫសនៃម៉ូឌុលដែលមានឈ្មោះថា ``icons``។ នេះគឺជា
   path លំនាំដើមសម្រាប់ឱ្យម៉ាស៊ីនស្វែងរករូបតំណាង editor របស់ម៉ូឌុល។

2. ផ្លាស់ទីរូបតំណាង ``svg`` ដែលអ្នកទើបបង្កើតថ្មី (ទោះបីជាបានបង្កើនប្រសិទ្ធភាព ឬអត់ក៏ដោយ) ចូលទៅក្នុងថតនោះ។

3. Recompile ម៉ាស៊ីន ហើយដំណើរការ editor។ ឥឡូវនេះរូបតំណាងនឹងបង្ហាញនៅក្នុង
   ចំណុចប្រទាក់របស់ editor នៅកន្លែងដែលសមស្រប។

ប្រសិនបើអ្នកចង់រក្សាទុករូបតំណាងរបស់អ្នកនៅកន្លែងផ្សេងទៀតនៅក្នុងម៉ូឌុលរបស់អ្នក
សូមបន្ថែមកូដខ្លីខាងក្រោមទៅ ``config.py`` ដើម្បីបដិសេធ path លំនាំដើម៖

   .. code-block:: python

       def get_icons_path():
           return "path/to/icons"

សង្ខេប
------

សូមចងចាំថាត្រូវ៖

-  ប្រើ macro ``GDCLASS`` សម្រាប់ inheritance ដើម្បីឱ្យ Godot អាច wrap វាបាន។
-  ប្រើ ``_bind_methods`` ដើម្បីភ្ជាប់អនុគមន៍របស់អ្នកទៅកាន់ scripting និងដើម្បី
   អនុញ្ញាតឱ្យពួកវាដំណើរការជា callbacks សម្រាប់ signals។
-  **ជៀសវាង multiple inheritance សម្រាប់ classes ដែលបង្ហាញទៅកាន់ Godot** ព្រោះ ``GDCLASS``
   មិនគាំទ្រវាទេ។ អ្នកនៅតែអាចប្រើ multiple inheritance នៅក្នុង classes ផ្ទាល់ខ្លួនរបស់អ្នកបាន
   ដរាបណាពួកវាមិនត្រូវបានបង្ហាញទៅកាន់ scripting API របស់ Godot។

ប៉ុន្តែនេះមិនទាន់អស់ទេ អាស្រ័យលើអ្វីដែលអ្នកធ្វើ អ្នកនឹងទទួលបាន
ការភ្ញាក់ផ្អើល (សង្ឃឹមថាជាវិជ្ជមាន) មួយចំនួន។

-  ប្រសិនបើអ្នកស្នង (inherit) ពី :ref:`class_Node` (ឬ derived node type ណាមួយ ដូចជា
   Sprite2D) class ថ្មីរបស់អ្នកនឹងបង្ហាញនៅក្នុង editor នៅក្នុង inheritance
   tree ក្នុងផ្ទាំង "Add Node"។
-  ប្រសិនបើអ្នកស្នងពី :ref:`class_Resource` វានឹងបង្ហាញនៅក្នុងបញ្ជី resource
   ហើយលក្ខណៈសម្បត្តិដែលបានបង្ហាញទាំងអស់អាចត្រូវបាន serialize នៅពេល
   រក្សាទុក/ផ្ទុក។
-  តាមតក្កវិជ្ជាដូចគ្នានេះ អ្នកអាចពង្រីក Editor និងស្ទើរតែគ្រប់ផ្នែកទាំងអស់នៃ
   ម៉ាស៊ីន។
