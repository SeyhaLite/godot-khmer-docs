.. _doc_binding_to_external_libraries:

ការភ្ជាប់ទៅកាន់ libraries ខាងក្រៅ (Binding to external libraries)
=================================================================

ម៉ូឌុល
-------

ឧទាហរណ៍ Summator នៅក្នុង :ref:`doc_custom_modules_in_cpp` គឺល្អសម្រាប់ម៉ូឌុលតូចៗ
និងផ្ទាល់ខ្លួន ប៉ុន្តែចុះប្រសិនបើអ្នកចង់ប្រើប្រាស់ library ខាងក្រៅដែលធំជាងនេះវិញ?
ចូរក្រឡេកមើលឧទាហរណ៍ដោយប្រើ `Festival <https://www.cstr.ed.ac.uk/projects/festival/>`_
ដែលជា library សំយោគសំឡេង (text-to-speech) សរសេរជាភាសា C++។

ដើម្បីភ្ជាប់ទៅកាន់ library ខាងក្រៅ សូមរៀបចំថតម៉ូឌុលស្រដៀងគ្នាទៅនឹងឧទាហរណ៍ Summator៖

.. code-block:: none

    godot/modules/tts/

បន្ទាប់មក អ្នកនឹងបង្កើតឯកសារ header ដែលមាន class TTS៖

.. code-block:: cpp
    :caption: godot/modules/tts/tts.h

    #pragma once

    #include "core/object/ref_counted.h"

    class TTS : public RefCounted {
        GDCLASS(TTS, RefCounted);

    protected:
        static void _bind_methods();

    public:
        bool say_text(String p_txt);

        TTS();
    };

ហើយបន្ទាប់មក អ្នកនឹងបន្ថែមឯកសារ cpp។

.. code-block:: cpp
    :caption: godot/modules/tts/tts.cpp

    #include "tts.h"

    #include <festival.h>

    bool TTS::say_text(String p_txt) {

        //convert Godot String to Godot CharString to C string
        return festival_say_text(p_txt.ascii().get_data());
    }

    void TTS::_bind_methods() {

        ClassDB::bind_method(D_METHOD("say_text", "txt"), &TTS::say_text);
    }

    TTS::TTS() {
        festival_initialize(true, 210000); //not the best way to do it as this should only ever be called once.
    }

ដូចពីមុនដែរ class ថ្មីត្រូវតែចុះបញ្ជីតាមវិធីណាមួយ ដូច្នេះឯកសារពីរទៀត
ត្រូវតែត្រូវបានបង្កើត៖

.. code-block:: none

    register_types.h
    register_types.cpp

.. important::
    ឯកសារទាំងនេះត្រូវតែស្ថិតនៅក្នុងថតកម្រិតកំពូលនៃម៉ូឌុលរបស់អ្នក (នៅជាប់នឹង
    ឯកសារ ``SCsub`` និង ``config.py`` របស់អ្នក) ដើម្បីឱ្យម៉ូឌុលត្រូវបានចុះបញ្ជីយ៉ាងត្រឹមត្រូវ។

ឯកសារទាំងនេះគួរតែមានខ្លឹមសារដូចខាងក្រោម៖

.. code-block:: cpp
    :caption: godot/modules/tts/register_types.h

    void initialize_tts_module(ModuleInitializationLevel p_level);
    void uninitialize_tts_module(ModuleInitializationLevel p_level);
    /* yes, the word in the middle must be the same as the module folder name */

.. code-block:: cpp
    :caption: godot/modules/tts/register_types.cpp

    #include "register_types.h"

    #include "core/object/class_db.h"
    #include "tts.h"

    void initialize_tts_module(ModuleInitializationLevel p_level) {
        if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
            return;
        }
        ClassDB::register_class<TTS>();
    }

    void uninitialize_tts_module(ModuleInitializationLevel p_level) {
        // Nothing to do here in this example.
    }

បន្ទាប់មក អ្នកត្រូវបង្កើតឯកសារ ``SCsub`` ដើម្បីឱ្យប្រព័ន្ធ build compile
ម៉ូឌុលនេះ៖

.. code-block:: python
    :caption: godot/modules/tts/SCsub

    Import('env')

    env_tts = env.Clone()
    env_tts.add_source_files(env.modules_sources, "*.cpp") # Add all cpp files to the build

អ្នកនឹងត្រូវដំឡើង library ខាងក្រៅនៅលើម៉ាស៊ីនរបស់អ្នក ដើម្បីទទួលបានឯកសារ library .a។ សូមមើលឯកសារផ្លូវការរបស់ library
សម្រាប់ការណែនាំជាក់លាក់អំពីរបៀបធ្វើបែបនេះសម្រាប់ប្រព័ន្ធប្រតិបត្តិការរបស់អ្នក។ យើងបានបញ្ចូល
ពាក្យបញ្ជាដំឡើងសម្រាប់ Linux ខាងក្រោមជាឯកសារយោង។

.. code-block:: shell

    sudo apt-get install festival festival-dev  # Installs festival and speech_tools libraries
    apt-cache search festvox-*  # Displays list of voice packages
    sudo apt-get install festvox-don festvox-rablpc16k festvox-kallpc16k festvox-kdlpc16k  # Installs voices

.. important::
    សំឡេងដែល Festival ប្រើ (និងធនធានខាងក្រៅ/ភាគីទីបីដែលអាចមានផ្សេងទៀត)
    សុទ្ធតែមានអាជ្ញាប័ណ្ណ និងលក្ខខណ្ឌប្រើប្រាស់ផ្សេងៗគ្នា; ខ្លះ (ប្រសិនបើមិនមែនភាគច្រើនទេ) អាចនឹង
    បង្កបញ្ហាជាមួយ Godot ទោះបីជា Festival Library ខ្លួនឯងឆបគ្នាជាមួយអាជ្ញាប័ណ្ណ MIT ក៏ដោយ។
    សូមប្រាកដថាអ្នកបានពិនិត្យមើលអាជ្ញាប័ណ្ណ និងលក្ខខណ្ឌប្រើប្រាស់ឱ្យបានច្បាស់លាស់។

Library ខាងក្រៅក៏នឹងត្រូវដំឡើងនៅខាងក្នុងម៉ូឌុលរបស់អ្នកផងដែរ ដើម្បីធ្វើឱ្យឯកសារប្រភព
អាចចូលប្រើបានដោយ compiler ខណៈពេលដែលរក្សាកូដម៉ូឌុលឱ្យនៅដាច់ដោយឡែក។
Libraries របស់ festival និង speech_tools អាចត្រូវបានដំឡើងពីថត modules/tts/ តាមរយៈ
git ដោយប្រើពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: shell

    git clone https://github.com/festvox/festival
    git clone https://github.com/festvox/speech_tools

ប្រសិនបើអ្នកមិនចង់ឱ្យឯកសារប្រភពនៃឃ្លាំងកូដខាងក្រៅត្រូវបាន commit ចូលទៅក្នុងឃ្លាំងកូដរបស់អ្នកទេ
អ្នកអាចភ្ជាប់ទៅពួកវាជំនួសវិញដោយបន្ថែមពួកវាជា submodules (ពីខាងក្នុងថត modules/tts/) ដូចបានបង្ហាញខាងក្រោម៖

.. code-block:: shell

    git submodule add https://github.com/festvox/festival
    git submodule add https://github.com/festvox/speech_tools

.. important::
    សូមចំណាំថា Git submodules មិនត្រូវបានប្រើប្រាស់នៅក្នុងឃ្លាំងកូដ Godot ទេ។ ប្រសិនបើ
    អ្នកកំពុងអភិវឌ្ឍម៉ូឌុលដើម្បីបញ្ចូល (merge) ទៅក្នុងឃ្លាំងកូដ Godot ចម្បង អ្នកមិនគួរ
    ប្រើ submodules ឡើយ។ ប្រសិនបើម៉ូឌុលរបស់អ្នកមិនត្រូវបានបញ្ចូលទេ អ្នកតែងតែអាចសាកល្បងអនុវត្ត
    library ខាងក្រៅជា GDExtension បាន។

ដើម្បីបន្ថែមថត include សម្រាប់ឱ្យ compiler រកមើល អ្នកអាចបន្ថែមវាទៅក្នុង
paths របស់ environment៖

.. code-block:: python
    :caption: godot/modules/tts/SCsub

    # These paths are relative to /modules/tts/
    env_tts.Append(CPPPATH=["speech_tools/include", "festival/src/include"])

    # LIBPATH and LIBS need to be set on the real "env" (not the clone)
    # to link the specified libraries to the Godot executable.

    # This is an absolute path where your .a libraries reside.
    # If using a relative path, you must convert it to a
    # full path using a utility function, such as `Dir('...').abspath`.
    env.Append(LIBPATH=[Dir('libpath').abspath])

    # Check with the documentation of the external library to see which library
    # files should be included/linked.
    env.Append(LIBS=['Festival', 'estools', 'estbase', 'eststring'])

ប្រសិនបើអ្នកចង់បន្ថែម compiler flags ផ្ទាល់ខ្លួននៅពេល build ម៉ូឌុលរបស់អ្នក អ្នកត្រូវ clone
``env`` ជាមុនសិន ដើម្បីកុំឱ្យវាបន្ថែម flags ទាំងនោះទៅការ build ទាំងមូលរបស់ Godot (ដែលអាចបង្កឱ្យមានកំហុស)។
ឧទាហរណ៍ ``SCsub`` ដែលមាន custom flags៖

.. code-block:: python
    :caption: godot/modules/tts/SCsub

    Import('env')

    env_tts = env.Clone()
    env_tts.add_source_files(env.modules_sources, "*.cpp")
    # Append CCFLAGS flags for both C and C++ code.
    env_tts.Append(CCFLAGS=['-O2'])
    # If you need to, you can:
    # - Append CFLAGS for C code only.
    # - Append CXXFLAGS for C++ code only.

ម៉ូឌុលចុងក្រោយគួរតែមានរូបរាងដូចនេះ៖

.. code-block:: none

    godot/modules/tts/festival/
    godot/modules/tts/libpath/libestbase.a
    godot/modules/tts/libpath/libestools.a
    godot/modules/tts/libpath/libeststring.a
    godot/modules/tts/libpath/libFestival.a
    godot/modules/tts/speech_tools/
    godot/modules/tts/config.py
    godot/modules/tts/tts.h
    godot/modules/tts/tts.cpp
    godot/modules/tts/register_types.h
    godot/modules/tts/register_types.cpp
    godot/modules/tts/SCsub

ការប្រើប្រាស់ម៉ូឌុល
-------------------

ឥឡូវនេះអ្នកអាចប្រើប្រាស់ម៉ូឌុលដែលអ្នកទើបបង្កើតថ្មីពីស្គ្រីបណាមួយក៏បាន៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var t = TTS.new()
    var script = "Hello world. This is a test!"
    var is_spoken = t.say_text(script)
    print('is_spoken: ', is_spoken)

លទ្ធផលនឹងបង្ហាញ ``is_spoken: True`` ប្រសិនបើអត្ថបទត្រូវបាននិយាយ។
