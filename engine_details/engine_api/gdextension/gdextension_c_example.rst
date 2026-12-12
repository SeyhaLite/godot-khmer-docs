.. _doc_gdextension_c_example:

ឧទាហរណ៍ GDExtension ជាភាសា C
================================

សេចក្តីផ្តើម
----------------

នេះគឺជាឧទាហរណ៍សាមញ្ញមួយអំពីរបៀបប្រើប្រាស់ GDExtension ដោយផ្ទាល់ជាមួយកូដភាសា C ។
សូមចំណាំថា API នេះមិនត្រូវបានរចនាឡើងសម្រាប់ប្រើប្រាស់ដោយផ្ទាល់នោះទេ ដូច្នេះកូដនឹងមានលក្ខណៈវែងឆ្ងាយ
និងត្រូវការជំហានច្រើន សូម្បីតែសម្រាប់ឧទាហរណ៍តូចមួយក៏ដោយ។ ទោះជាយ៉ាងណាក៏ដោយ វាមានប្រយោជន៍
ជាឯកសារយោងសម្រាប់ការបង្កើត binding ទៅកាន់ភាសាកម្មវិធីផ្សេងទៀត។ អ្នកនៅតែអាចប្រើប្រាស់ API
នេះដោយផ្ទាល់បាន ប្រសិនបើអ្នកចូលចិត្ត ដែលវាអាចមានភាពងាយស្រួលនៅពេលភ្ជាប់ជាមួយបណ្ណាល័យភាគីទីបី
(third-party library) តែប៉ុណ្ណោះ។

នៅក្នុងឧទាហរណ៍នេះ យើងនឹងបង្កើតណូដផ្ទាល់ខ្លួន (custom node) មួយដែលធ្វើឱ្យ sprite ផ្លាស់ទីលើអេក្រង់
ដោយផ្អែកលើប៉ារ៉ាម៉ែត្ររបស់អ្នកប្រើប្រាស់។ ទោះបីជាវាសាមញ្ញក៏ដោយ វាជួយបង្ហាញពីរបៀបធ្វើកិច្ចការមួយចំនួន
ជាមួយ GDExtension ដូចជាការចុះឈ្មោះថ្នាក់ផ្ទាល់ខ្លួន (custom class) ជាមួយនឹងមេតូដ លក្ខណសម្បត្តិ
និងសញ្ញា (signals) ។ វាផ្តល់នូវការយល់ដឹងអំពី GDExtension API ។

ការរៀបចំគម្រោង
------------------

មានតម្រូវការជាមុនមួយចំនួនដែលអ្នកត្រូវការ៖

- កម្មវិធី Godot 4.2 (ឬជំនាន់ថ្មីជាងនេះ),
- កម្មវិធីបកប្រែកូដភាសា C (C compiler),
- SCons ជាឧបករណ៍ស្ថាបនា (build tool) ។

ដោយសារឧទាហរណ៍នេះប្រើប្រាស់ API ដោយផ្ទាល់ អ្នកមិនចាំបាច់ប្រើប្រាស់
`ឃ្លាំងកូដ godot-cpp <https://github.com/godotengine/godot-cpp>`__ នោះទេ។

រចនាសម្ព័ន្ធឯកសារ
---------------------

ដើម្បីរៀបចំឯកសាររបស់យើងឱ្យមានរបៀប យើងនឹងបែងចែកវាជាថតធំៗចំនួនពីរ៖

.. code-block:: none

    gdextension_c_example/
    |
    +--project/                  # game example/demo to test the extension
    |
    +--src/                   # source code of the extension we are building


យើងក៏ត្រូវការច្បាប់ចម្លងនៃឯកសារ header ``gdextension_interface.h`` ពីកូដប្រភពរបស់ Godot ផងដែរ
ដែលអាចទាញយកបានដោយផ្ទាល់ពីកម្មវិធី Godot តាមរយៈការដំណើរការពាក្យបញ្ជាខាងក្រោម៖

.. code-block:: none

    godot --dump-gdextension-interface


ពាក្យបញ្ជានេះនឹងបង្កើតឯកសារ header នៅក្នុងថតបច្ចុប្បន្ន ដូច្នេះអ្នកអាចចម្លងវាទៅកាន់ថត ``src``
នៅក្នុងគម្រោងឧទាហរណ៍បាន។

ចុងក្រោយ មានប្រភពព័ត៌មានមួយទៀតដែលយើងត្រូវយោងទៅ គឺឯកសារ JSON ដែលមានឯកសារយោង API របស់ Godot ។
ឯកសារនេះនឹងមិនត្រូវបានប្រើប្រាស់ដោយផ្ទាល់នៅក្នុងកូដនោះទេ យើងគ្រាន់តែប្រើវាដើម្បីទាញយកព័ត៌មានមួយចំនួនដោយដៃប៉ុណ្ណោះ។

ដើម្បីទទួលបានឯកសារ JSON នេះ គ្រាន់តែហៅពាក្យបញ្ជាកម្មវិធី Godot៖

.. code-block:: none

    godot --dump-extension-api


ឯកសារ ``extension_api.json`` ដែលទទួលបាននឹងត្រូវបានបង្កើតនៅក្នុងថតបច្ចុប្បន្ន។
អ្នកអាចចម្លងឯកសារនេះទៅកាន់ថតគម្រោងឧទាហរណ៍ ដើម្បីងាយស្រួលប្រើប្រាស់។

.. note::
    ផ្នែកបន្ថែមនេះកំណត់គោលដៅលើ Godot 4.2 ប៉ុន្តែវាក៏គួរតែដំណើរការលើជំនាន់ក្រោយៗទៀតផងដែរ។
    ប្រសិនបើអ្នកចង់កំណត់គោលដៅលើជំនាន់អប្បបរមាផ្សេង សូមប្រាកដថាអ្នកបានទាញយក header និងឯកសារ JSON
    ពីជំនាន់ Godot ដែលអ្នកកំពុងកំណត់គោលដៅ។

ប្រព័ន្ធស្ថាបនា (Buildsystem)
---------------------------------

ការប្រើប្រាស់ប្រព័ន្ធស្ថាបនាជួយឱ្យការងាររបស់យើងកាន់តែងាយស្រួលនៅពេលធ្វើការជាមួយកូដភាសា C ។
ដើម្បីភាពងាយស្រួល យើងនឹងប្រើប្រាស់ SCons ព្រោះវាជាឧបករណ៍ដូចគ្នានឹងអ្វីដែល Godot ខ្លួនឯងប្រើប្រាស់។

ឯកសារ ``SConstruct`` ខាងក្រោមគឺជាឯកសារសាមញ្ញមួយ ដែលនឹងស្ថាបនាផ្នែកបន្ថែមរបស់អ្នកសម្រាប់ប្រព័ន្ធប្រតិបត្តិការបច្ចុប្បន្ន
ដែលអ្នកកំពុងប្រើ មិនថាជា Linux, macOS ឬ Windows នោះទេ។ ការស្ថាបនានេះនឹងមិនធ្វើការបង្កើនប្រសិទ្ធភាព (non-optimized)
ដើម្បីងាយស្រួលក្នុងការស្វែងរកកំហុស (debugging) ។ វាក៏សន្មត់ថាជាការស្ថាបនា 64-bit ផងដែរ ដែលពាក់ព័ន្ធនឹងផ្នែកខ្លះនៃកូដឧទាហរណ៍។
ការបង្កើតប្រភេទ build ផ្សេងទៀត និងការ compile ឆ្លងប្រព័ន្ធ (cross-compilation) គឺហួសពីវិសាលភាពនៃមេរៀននេះ។
សូមរក្សាទុកឯកសារនេះនៅក្នុងថតមេ (root folder) ។

.. code-block:: python

    #!/bin/env python
    from SCons.Script import Environment
    from os import path
    import sys

    env = Environment()

    # Set the target path and name.
    target_path = "project/bin/"
    target_name = "libgdexample"

    # Set the compiler and flags.
    env.Append(CPPPATH=["src"])  # Add the src folder to the include path.
    env.Append(CFLAGS=["-O0", "-g"])  # Make it a debug build.

    # Use Clang on macOS.
    if sys.platform == "darwin":
        env["CC"] = "clang"

    # Add all C files in "src" folder as sources.
    sources = env.Glob("src/*.c")

    # Create a shared library.
    library = env.SharedLibrary(
        target=path.join(target_path, target_name),
        source=sources,
    )

    # Set the library as the default target.
    env.Default(library)


វានឹងរាប់បញ្ចូលឯកសារ C ទាំងអស់នៅក្នុងថត ``src`` ដូច្នេះយើងមិនចាំបាច់កែប្រែឯកសារនេះទេនៅពេលបន្ថែមឯកសារកូដប្រភពថ្មី។

ការចាប់ផ្តើមដំណើរការផ្នែកបន្ថែម (Initializing the extension)
----------------------------------------------------------------

កូដដំបូងគេនឹងទទួលខុសត្រូវក្នុងការចាប់ផ្តើមដំណើរការ (initialize) ផ្នែកបន្ថែម។ នេះគឺជាអ្វីដែលធ្វើឱ្យ Godot
ដឹងអំពីអ្វីដែល GDExtension របស់យើងផ្តល់ជូន ដូចជាថ្នាក់ (classes) និងកម្មវិធីបន្ថែម (plugins) ជាដើម។

បង្កើតឯកសារ ``init.h`` នៅក្នុងថត ``src`` ដោយដាក់ខ្លឹមសារដូចខាងក្រោម៖

.. code-block:: c

    #pragma once

    #include "defs.h"

    #include "gdextension_interface.h"

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level);
    void deinitialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level);
    GDExtensionBool GDE_EXPORT gdexample_library_init(GDExtensionInterfaceGetProcAddress p_get_proc_address, GDExtensionClassLibraryPtr p_library, GDExtensionInitialization *r_initialization);


អនុគមន៍ដែលបានប្រកាសនៅទីនេះមានទម្រង់ហត្ថលេខា (signatures) តាមការរំពឹងទុករបស់ GDExtension API ។

សូមចំណាំការដាក់បញ្ចូលឯកសារ ``defs.h`` ។ នេះគឺជាឯកសារជំនួយមួយរបស់យើង ដើម្បីសម្រួលដល់ការសរសេរកូដផ្នែកបន្ថែម។
សម្រាប់ពេលនេះ វានឹងមានតែនិយមន័យនៃ ``GDE_EXPORT`` ប៉ុណ្ណោះ ដែលជា macro មួយធ្វើឱ្យអនុគមន៍មានលក្ខណៈសាធារណៈ
នៅក្នុងបណ្ណាល័យរួម (shared library) ដើម្បីឱ្យ Godot អាចហៅវាបានត្រឹមត្រូវ។ Macro នេះជួយបំប្លែងភាពខុសគ្នានៃអ្វីដែល compiler នីមួយៗរំពឹងទុក។

បង្កើតឯកសារ ``defs.h`` នៅក្នុងថត ``src`` ដោយដាក់ខ្លឹមសារដូចខាងក្រោម៖

.. code-block:: c

    #pragma once

    #include <stdbool.h>
    #include <stddef.h>
    #include <stdint.h>

    #if !defined(GDE_EXPORT)
    #if defined(_WIN32)
    #define GDE_EXPORT __declspec(dllexport)
    #elif defined(__GNUC__)
    #define GDE_EXPORT __attribute__((visibility("default")))
    #else
    #define GDE_EXPORT
    #endif
    #endif // ! GDE_EXPORT


យើងក៏បានដាក់បញ្ចូលឯកសារ header ស្តង់ដារមួយចំនួនផងដែរ ដើម្បីឱ្យការងារកាន់តែងាយស្រួល។
ឥឡូវនេះ យើងគ្រាន់តែបញ្ចូល ``defs.h`` ហើយឯកសារ header ទាំងនោះនឹងត្រូវបានបញ្ចូលមកជាមួយដោយស្វ័យប្រវត្តិ។

ឥឡូវនេះ ចូរយើងអនុវត្តអនុគមន៍ដែលយើងទើបតែបានប្រកាស។ បង្កើតឯកសារឈ្មោះ ``init.c`` នៅក្នុងថត ``src``
ហើយបន្ថែមកូដនេះ៖

.. code-block:: c

    #include "init.h"

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
    }

    void deinitialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
    }

    GDExtensionBool GDE_EXPORT gdexample_library_init(GDExtensionInterfaceGetProcAddress p_get_proc_address, GDExtensionClassLibraryPtr p_library, GDExtensionInitialization *r_initialization)
    {
        r_initialization->initialize = initialize_gdexample_module;
        r_initialization->deinitialize = deinitialize_gdexample_module;
        r_initialization->userdata = NULL;
        r_initialization->minimum_initialization_level = GDEXTENSION_INITIALIZATION_SCENE;

        return true;
    }


អ្វីដែលកូដនេះធ្វើគឺកំណត់ទិន្នន័យចាប់ផ្តើម (initialization data) ដែល Godot រំពឹងទុក។
អនុគមន៍សម្រាប់ចាប់ផ្តើម (initialize) និងបញ្ឈប់ដំណើរការ (deinitialize) ត្រូវបានកំណត់ ដើម្បីឱ្យ Godot ហៅពួកវានៅពេលចាំបាច់។
វាក៏កំណត់កម្រិតនៃការចាប់ផ្តើម (initialization level) ដែលប្រែប្រួលទៅតាមផ្នែកបន្ថែមនីមួយៗផងដែរ។
ដោយសារយើងមានគម្រោងបន្ថែមណូដផ្ទាល់ខ្លួន កម្រិត ``SCENE`` គឺគ្រប់គ្រាន់ហើយ។

យើងនឹងបំពេញអនុគមន៍ ``initialize_gdexample_module()`` នៅពេលក្រោយ ដើម្បីចុះឈ្មោះថ្នាក់ផ្ទាល់ខ្លួនរបស់យើង។

ថ្នាក់មូលដ្ឋាន (A basic class)
----------------------------------

ដើម្បីបង្កើតណូដពិតប្រាកដមួយ ជាដំបូងយើងនឹងបង្កើត C struct មួយសម្រាប់ផ្ទុកទិន្នន័យ និងអនុគមន៍ដែលនឹងដើរតួជាមេតូដ។
គម្រោងគឺបង្កើតណូដផ្ទាល់ខ្លួននេះឱ្យទទួលមរតក (inherit) ពី :ref:`Sprite2D <class_Sprite2D>` ។

បង្កើតឯកសារឈ្មោះ ``gdexample.h`` នៅក្នុងថត ``src`` ដោយដាក់ខ្លឹមសារដូចខាងក្រោម៖

.. code-block:: c

    #pragma once

    #include "gdextension_interface.h"

    #include "defs.h"

    // Struct to hold the node data.
    typedef struct
    {
        // Metadata.
        GDExtensionObjectPtr object; // Stores the underlying Godot object.
    } GDExample;

    // Constructor for the node.
    void gdexample_class_constructor(GDExample *self);

    // Destructor for the node.
    void gdexample_class_destructor(GDExample *self);

    // Bindings.
    void gdexample_class_bind_methods();


អ្វីដែលគួរឱ្យកត់សម្គាល់នៅទីនេះគឺវាល ``object`` ដែលផ្ទុក pointer ទៅកាន់វត្ថុ (object) របស់ Godot
និងអនុគមន៍ ``gdexample_class_bind_methods()`` ដែលនឹងចុះឈ្មោះទិន្នន័យមេតា (metadata) នៃថ្នាក់ផ្ទាល់ខ្លួនរបស់យើង
(លក្ខណសម្បត្តិ មេតូដ និងសញ្ញា) ។ ចំណុចចុងក្រោយនេះមិនមែនជាការចាំបាច់ទាំងស្រុងនោះទេ ព្រោះយើងអាចធ្វើវានៅពេលចុះឈ្មោះថ្នាក់បាន
ប៉ុន្តែវាធ្វើឱ្យកូដកាន់តែច្បាស់លាស់ក្នុងការបែងចែកតួនាទី និងអនុញ្ញាតឱ្យថ្នាក់របស់យើងចុះឈ្មោះទិន្នន័យមេតារបស់វាដោយខ្លួនឯង។

វាល ``object`` គឺចាំបាច់ ព្រោះថ្នាក់របស់យើងនឹងទទួលមរតកពីថ្នាក់របស់ Godot ។
ដោយសារយើងមិនអាចទទួលមរតកដោយផ្ទាល់បាន ព្រោះយើងមិនបានធ្វើការជាមួយកូដប្រភពផ្ទាល់ (ហើយភាសា C ក៏មិនមានថ្នាក់ដែរ)
ជំនួសមកវិញ យើងប្រាប់ Godot ឱ្យបង្កើតវត្ថុនៃប្រភេទដែលវាស្គាល់ រួចភ្ជាប់ផ្នែកបន្ថែមរបស់យើងទៅនឹងវា។
យើងនឹងត្រូវការសេចក្តីយោងទៅកាន់វត្ថុទាំងនោះនៅពេលហៅមេតូដនៅលើថ្នាក់មេ (parent class) ជាដើម។

ចូរយើងបង្កើតឯកសារកូដប្រភពសម្រាប់ header នេះ។ បង្កើតឯកសារ ``gdexample.c`` នៅក្នុងថត ``src``
ហើយបន្ថែមកូដខាងក្រោមទៅក្នុងវា៖

.. code-block:: c

    #include "gdexample.h"

    void gdexample_class_constructor(GDExample *self)
    {
    }

    void gdexample_class_destructor(GDExample *self)
    {
    }

    void gdexample_class_bind_methods()
    {
    }



ដោយសារយើងមិនទាន់មានអ្វីត្រូវធ្វើជាមួយអនុគមន៍ទាំងនោះនៅឡើយ ពួកវានឹងនៅទទេសិនមួយរយៈ។

ជំហានបន្ទាប់គឺការចុះឈ្មោះថ្នាក់របស់យើង។ ទោះជាយ៉ាងណាក៏ដោយ ដើម្បីធ្វើដូច្នេះបាន យើងត្រូវបង្កើត
:ref:`StringName <class_StringName>` មួយ ហើយសម្រាប់ការងារនោះ យើងត្រូវទាញយកអនុគមន៍ពី GDExtension API ។
ដោយសារយើងនឹងត្រូវការវាច្រើនដង ហើយក៏ត្រូវការអ្វីផ្សេងទៀតដែរ ចូរយើងបង្កើត wrapper API មួយដើម្បីសម្រួលដល់ការងារប្រភេទនេះ។

Wrapper API
---------------

យើងនឹងចាប់ផ្តើមដោយបង្កើតឯកសារ ``api.h`` នៅក្នុងថត ``src`` ៖

.. code-block:: c

    #pragma once

    /*
    This file works as a collection of helpers to call the GDExtension API
    in a less verbose way, as well as a cache for methods from the discovery API,
    just so we don't have to keep loading the same methods again.
    */

    #include "gdextension_interface.h"

    #include "defs.h"

    extern GDExtensionClassLibraryPtr class_library;

    // API methods.

    extern struct Constructors
    {
        GDExtensionInterfaceStringNameNewWithLatin1Chars string_name_new_with_latin1_chars;
    } constructors;

    extern struct Destructors
    {
        GDExtensionPtrDestructor string_name_destructor;
    } destructors;

    extern struct API
    {
        GDExtensionInterfaceClassdbRegisterExtensionClass2 classdb_register_extension_class2;
    } api;

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address);


ឯកសារនេះនឹងរាប់បញ្ចូលអនុគមន៍ជំនួយជាច្រើនទៀតនៅពេលដែលយើងបំពេញផ្នែកបន្ថែមរបស់យើងជាមួយនឹងមុខងារមានប្រយោជន៍។
សម្រាប់ពេលនេះ វាមានតែ pointer ទៅកាន់អនុគមន៍ដែលបង្កើត StringName ពី C string (ក្នុងការអ៊ិនកូដ Latin-1)
និងមួយទៀតសម្រាប់បំផ្លាញ (destruct) StringName ដែលយើងនឹងត្រូវប្រើដើម្បីជៀសវាងការលេចធ្លាយអង្គចងចាំ (memory leak)
ព្រមទាំងអនុគមន៍សម្រាប់ចុះឈ្មោះថ្នាក់ ដែលជាគោលដៅដំបូងរបស់យើង។

យើងក៏រក្សាទុកសេចក្តីយោងទៅកាន់ ``class_library`` នៅទីនេះផងដែរ។ នេះគឺជាអ្វីដែល Godot ផ្តល់ឱ្យយើងនៅពេលចាប់ផ្តើមផ្នែកបន្ថែម
ហើយយើងនឹងត្រូវប្រើវានៅពេលចុះឈ្មោះអ្វីដែលយើងបង្កើត ដើម្បីឱ្យ Godot អាចដឹងថាផ្នែកបន្ថែមណាមួយកំពុងធ្វើការហៅ។

ក៏មានអនុគមន៍មួយដើម្បីផ្ទុក (load) function pointers ទាំងនោះពី GDExtension API ផងដែរ។

ចូរយើងធ្វើការលើឯកសារកូដប្រភពសម្រាប់ header នេះ។ បង្កើតឯកសារ ``api.c`` នៅក្នុងថត ``src``
ដោយបន្ថែមកូដខាងក្រោម៖

.. code-block:: c

    #include "api.h"

    GDExtensionClassLibraryPtr class_library = NULL;

    struct Constructors constructors;
    struct Destructors destructors;
    struct API api;

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // Get helper functions first.
        GDExtensionInterfaceVariantGetPtrDestructor variant_get_ptr_destructor = (GDExtensionInterfaceVariantGetPtrDestructor)p_get_proc_address("variant_get_ptr_destructor");

        // API.
        api.classdb_register_extension_class2 = (GDExtensionInterfaceClassdbRegisterExtensionClass2)p_get_proc_address("classdb_register_extension_class2");

        // Constructors.
        constructors.string_name_new_with_latin1_chars = (GDExtensionInterfaceStringNameNewWithLatin1Chars)p_get_proc_address("string_name_new_with_latin1_chars");

        // Destructors.
        destructors.string_name_destructor = variant_get_ptr_destructor(GDEXTENSION_VARIANT_TYPE_STRING_NAME);
    }


រឿងសំខាន់ដំបូងនៅទីនេះគឺ ``p_get_proc_address`` ។ នេះគឺជាអនុគមន៍ពី GDExtension API ដែលត្រូវបានបញ្ជូនមកក្នុងអំឡុងពេលចាប់ផ្តើម។
អ្នកអាចប្រើអនុគមន៍នេះដើម្បីស្នើសុំអនុគមន៍ជាក់លាក់ពី API តាមឈ្មោះរបស់វា។ នៅទីនេះ យើងកំពុងរក្សាទុកលទ្ធផលជាបណ្តោះអាសន្ន (cache)
ដើម្បីកុំឱ្យយើងត្រូវរក្សាទុកសេចក្តីយោងសម្រាប់ ``p_get_proc_address`` នៅគ្រប់ទីកន្លែង ហើយប្រើ wrapper របស់យើងជំនួសវិញ។

នៅពេលចាប់ផ្តើម យើងស្នើសុំអនុគមន៍ ``variant_get_ptr_destructor()`` ។ វានឹងមិនត្រូវបានប្រើនៅខាងក្រៅអនុគមន៍នេះទេ
ដូច្នេះយើងមិនបន្ថែមវាទៅក្នុង wrapper របស់យើងឡើយ ហើយគ្រាន់តែរក្សាទុកវាជាអថេរក្នុងតំបន់ (local) ប៉ុណ្ណោះ។
ការបំប្លែងប្រភេទ (cast) គឺចាំបាច់ដើម្បីបំបាត់សារព្រមានរបស់ compiler ។

បន្ទាប់មក យើងទាញយកអនុគមន៍ដែលបង្កើត StringName ពី C string ដែលជាអនុគមន៍ចាំបាច់ដូចដែលយើងបានលើកឡើងពីមុន។
យើងរក្សាទុកវានៅក្នុង struct ``constructors`` របស់យើង។

បន្ទាប់ទៀត យើងប្រើអនុគមន៍ ``variant_get_ptr_destructor()`` ដែលយើងទើបតែទទួលបាន ដើម្បីសួររក destructor សម្រាប់ StringName
ដោយប្រើតម្លៃ enum ពី API ``gdextension_interface.h`` ជាប៉ារ៉ាម៉ែត្រ។ យើងអាចទាញយក destructors សម្រាប់ប្រភេទផ្សេងទៀតតាមរបៀបស្រដៀងគ្នាដែរ
ប៉ុន្តែយើងនឹងកំណត់ត្រឹមតែអ្វីដែលចាំបាច់សម្រាប់ឧទាហរណ៍នេះប៉ុណ្ណោះ។

ចុងក្រោយ យើងទាញយកអនុគមន៍ ``classdb_register_extension_class2()`` ដែលយើងនឹងត្រូវការដើម្បីចុះឈ្មោះថ្នាក់ផ្ទាល់ខ្លួនរបស់យើង។

.. note::
    អ្នកប្រហែលជាឆ្ងល់ថាហេតុអ្វីបានជាមានលេខ ``2`` នៅក្នុងឈ្មោះអនុគមន៍។ នេះមានន័យថាវាជាជំនាន់ទីពីរនៃអនុគមន៍នេះ។
    ជំនាន់ចាស់ត្រូវបានរក្សាទុកដើម្បីធានាភាពឆបគ្នាថយក្រោយ (backwards compatibility) ជាមួយផ្នែកបន្ថែមចាស់ៗ
    ប៉ុន្តែដោយសារយើងមានជំនាន់ទីពីរសម្រាប់ប្រើប្រាស់ វាជាការល្អបំផុតក្នុងការប្រើជំនាន់ថ្មីនេះ ព្រោះយើងមិនមានគម្រោងគាំទ្រជំនាន់ Godot ចាស់ៗ
    នៅក្នុងឧទាហរណ៍នេះទេ។

    ឯកសារ header ``gdextension_interface.h`` មានកត់ត្រាទុកថាអនុគមន៍នីមួយៗត្រូវបានណែនាំនៅក្នុងជំនាន់ Godot ណា។

យើងក៏បានកំណត់អថេរ ``class_library`` នៅទីនេះផងដែរ ដែលនឹងត្រូវបានកំណត់តម្លៃក្នុងអំឡុងពេលចាប់ផ្តើម។

និយាយអំពីការចាប់ផ្តើម ឥឡូវនេះយើងត្រូវកែប្រែឯកសារ ``init.c`` ដើម្បីបំពេញអ្វីដែលយើងទើបតែបានបន្ថែម៖

.. code-block:: c

    GDExtensionBool GDE_EXPORT gdexample_library_init(GDExtensionInterfaceGetProcAddress p_get_proc_address, GDExtensionClassLibraryPtr p_library, GDExtensionInitialization *r_initialization)
    {
        class_library = p_library;
        load_api(p_get_proc_address);

        ...


នៅទីនេះ យើងកំណត់ ``class_library`` តាមការចាំបាច់ ហើយហៅអនុគមន៍ ``load_api()`` ថ្មីរបស់យើង។
កុំភ្លេចបញ្ចូល header ថ្មីនៅផ្នែកខាងលើនៃឯកសារនេះផងដែរ៖

.. code-block:: c

    #include "init.h"

    #include "api.h"
    #include "gdexample.h"
    ...


ដោយសារយើងនៅទីនេះស្រាប់ យើងអាចចុះឈ្មោះថ្នាក់ផ្ទាល់ខ្លួនថ្មីរបស់យើងបាន។ ចូរយើងបំពេញអនុគមន៍ ``initialize_gdexample_module()`` ៖

.. code-block:: c

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
        if (p_level != GDEXTENSION_INITIALIZATION_SCENE)
        {
            return;
        }

        // Register class.
        StringName class_name;
        constructors.string_name_new_with_latin1_chars(&class_name, "GDExample", false);
        StringName parent_class_name;
        constructors.string_name_new_with_latin1_chars(&parent_class_name, "Sprite2D", false);

        GDExtensionClassCreationInfo2 class_info = {
            .is_virtual = false,
            .is_abstract = false,
            .is_exposed = true,
            .set_func = NULL,
            .get_func = NULL,
            .get_property_list_func = NULL,
            .free_property_list_func = NULL,
            .property_can_revert_func = NULL,
            .property_get_revert_func = NULL,
            .validate_property_func = NULL,
            .notification_func = NULL,
            .to_string_func = NULL,
            .reference_func = NULL,
            .unreference_func = NULL,
            .create_instance_func = gdexample_class_create_instance,
            .free_instance_func = gdexample_class_free_instance,
            .recreate_instance_func = NULL,
            .get_virtual_func = NULL,
            .get_virtual_call_data_func = NULL,
            .call_virtual_with_data_func = NULL,
            .get_rid_func = NULL,
            .class_userdata = NULL,
        };

        api.classdb_register_extension_class2(class_library, &class_name, &parent_class_name, &class_info);

        // Bind methods.
        gdexample_class_bind_methods();

        // Destruct things.
        destructors.string_name_destructor(&class_name);
        destructors.string_name_destructor(&parent_class_name);
    }


Struct ដែលផ្ទុកព័ត៌មានថ្នាក់គឺជារឿងធំបំផុតនៅទីនេះ។ គ្មានវាលណាមួយរបស់វាត្រូវបានទាមទារជាចាំបាច់ឡើយ លើកលែងតែ
``create_instance_func`` និង ``free_instance_func`` ។ យើងមិនទាន់បានបង្កើតអនុគមន៍ទាំងនោះនៅឡើយទេ ដូច្នេះយើងនឹងត្រូវធ្វើការលើពួកវាក្នុងពេលឆាប់ៗនេះ។
សូមចំណាំថាយើងរំលងការចាប់ផ្តើម ប្រសិនបើវាមិនស្ថិតនៅកម្រិត ``SCENE`` ។ អនុគមន៍នេះអាចត្រូវបានហៅច្រើនដង គឺម្តងសម្រាប់កម្រិតនីមួយៗ
ប៉ុន្តែយើងចង់ចុះឈ្មោះថ្នាក់របស់យើងតែម្តងគត់។

របស់មួយទៀតដែលមិនទាន់បានកំណត់នៅទីនេះគឺ ``StringName`` ។ នេះនឹងក្លាយជា opaque struct ដែលមានបំណងផ្ទុកទិន្នន័យនៃ
Godot StringName នៅក្នុងផ្នែកបន្ថែមរបស់យើង។ យើងនឹងកំណត់វានៅក្នុងឯកសារ ``defs.h`` ដែលមានឈ្មោះសមស្រប៖

.. code-block:: c

    ...
    // The sizes can be obtained from the extension_api.json file.
    #ifdef BUILD_32
    #define STRING_NAME_SIZE 4
    #else
    #define STRING_NAME_SIZE 8
    #endif

    // Types.

    typedef struct
    {
        uint8_t data[STRING_NAME_SIZE];
    } StringName;


ដូចដែលបានរៀបរាប់នៅក្នុង comment ទំហំទាំងនេះអាចរកបាននៅក្នុងឯកសារ ``extension_api.json`` ដែលយើងបានបង្កើតពីមុន
នៅក្រោមលក្ខណសម្បត្តិ ``builtin_class_sizes`` ។ ``BUILD_32`` មិនត្រូវបានកំណត់ឡើយ ព្រោះយើងសន្មត់ថាយើងកំពុងធ្វើការជាមួយការស្ថាបនា
64-bit នៃ Godot នៅទីនេះ ប៉ុន្តែប្រសិនបើអ្នកត្រូវការវា អ្នកអាចបន្ថែម ``env.Append(CPPDEFINES=["BUILD_32"])`` ទៅក្នុងឯកសារ ``SConstruct`` របស់អ្នកបាន។

Comment ``// Types.`` បង្ហាញជាមុនថាយើងនឹងបន្ថែមប្រភេទទិន្នន័យជាច្រើនទៀតទៅក្នុងឯកសារនេះ។ ចូរទុកវាសម្រាប់ពេលក្រោយ។

Struct ``StringName`` នៅទីនេះគ្រាន់តែសម្រាប់ផ្ទុកទិន្នន័យរបស់ Godot ប៉ុណ្ណោះ ដូច្នេះយើងមិនខ្វល់ថាមានអ្វីនៅខាងក្នុងវាឡើយ។
ទោះបីជាយ៉ាងណាក៏ដោយ ក្នុងករណីនេះ វាគ្រាន់តែជា pointer ទៅកាន់ទិន្នន័យនៅក្នុង heap ប៉ុណ្ណោះ។ យើងនឹងប្រើ struct នេះនៅពេលដែលយើងត្រូវការបែងចែកទិន្នន័យសម្រាប់
StringName ដោយខ្លួនឯង ដូចជាអ្វីដែលយើងកំពុងធ្វើនៅពេលចុះឈ្មោះថ្នាក់របស់យើង។

ត្រឡប់ទៅការចុះឈ្មោះវិញ យើងត្រូវធ្វើការលើអនុគមន៍បង្កើត (create) និងរំដោះអង្គចងចាំ (free) របស់យើង។
ចូរយើងដាក់បញ្ចូលពួកវានៅក្នុង ``gdexample.h`` ព្រោះពួកវាជាអនុគមន៍ជាក់លាក់សម្រាប់ថ្នាក់ផ្ទាល់ខ្លួន៖

.. code-block:: c

    ...
    // Bindings.
    void gdexample_class_bind_methods();
    GDExtensionObjectPtr gdexample_class_create_instance(void *p_class_userdata);
    void gdexample_class_free_instance(void *p_class_userdata, GDExtensionClassInstancePtr p_instance);
    ...


មុនពេលយើងអាចអនុវត្តអនុគមន៍ទាំងនោះបាន យើងនឹងត្រូវការអ្វីមួយចំនួនទៀតនៅក្នុង API របស់យើង។
យើងត្រូវការវិធីមួយដើម្បីបែងចែក (allocate) និងរំដោះ (free) អង្គចងចាំ។ ខណៈពេលដែលយើងអាចធ្វើរឿងនេះជាមួយ ``malloc()`` ធម្មតាបាន
ជំនួសមកវិញ យើងអាចប្រើប្រាស់អនុគមន៍គ្រប់គ្រងអង្គចងចាំរបស់ Godot ។ យើងក៏នឹងត្រូវការវិធីមួយដើម្បីបង្កើតវត្ថុ Godot និងកំណត់វាជាមួយ instance ផ្ទាល់ខ្លួនរបស់យើងផងដែរ។

ដូច្នេះ ចូរយើងកែប្រែ ``api.h`` ដើម្បីដាក់បញ្ចូលអនុគមន៍ថ្មីទាំងនេះ៖

.. code-block:: c

    ...
    extern struct API
    {
        GDExtensionInterfaceClassdbRegisterExtensionClass2 classdb_register_extension_class2;
        GDExtensionInterfaceClassdbConstructObject classdb_construct_object;
        GDExtensionInterfaceObjectSetInstance object_set_instance;
        GDExtensionInterfaceObjectSetInstanceBinding object_set_instance_binding;
        GDExtensionInterfaceMemAlloc mem_alloc;
        GDExtensionInterfaceMemFree mem_free;
    } api;


បន្ទាប់មក យើងកែប្រែអនុគមន៍ ``load_api()`` នៅក្នុង ``api.c`` ដើម្បីទាញយកអនុគមន៍ថ្មីទាំងនេះ៖

.. code-block:: c

    ...
    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        ...
        // API.
        api.classdb_register_extension_class2 = p_get_proc_address("classdb_register_extension_class2");
        api.classdb_construct_object = (GDExtensionInterfaceClassdbConstructObject)p_get_proc_address("classdb_construct_object");
        api.object_set_instance = (GDExtensionInterfaceObjectSetInstance)p_get_proc_address("object_set_instance");
        api.object_set_instance_binding = (GDExtensionInterfaceObjectSetInstanceBinding)p_get_proc_address("object_set_instance_binding");
        api.mem_alloc = (GDExtensionInterfaceMemAlloc)p_get_proc_address("mem_alloc");
        api.mem_free = (GDExtensionInterfaceMemFree)p_get_proc_address("mem_free");
    }


ឥឡូវនេះ យើងអាចត្រឡប់ទៅ ``gdexample.c`` ហើយកំណត់អនុគមន៍ថ្មីទាំងនោះ ដោយកុំភ្លេចដាក់បញ្ចូល header ``api.h`` ៖

.. code-block:: c

    #include "gdexample.h"

    #include "api.h"

    ...

    const GDExtensionInstanceBindingCallbacks gdexample_class_binding_callbacks = {
        .create_callback = NULL,
        .free_callback = NULL,
        .reference_callback = NULL,
    };

    GDExtensionObjectPtr gdexample_class_create_instance(void *p_class_userdata)
    {
        // Create native Godot object;
        StringName class_name;
        constructors.string_name_new_with_latin1_chars(&class_name, "Sprite2D", false);
        GDExtensionObjectPtr object = api.classdb_construct_object(&class_name);
        destructors.string_name_destructor(&class_name);

        // Create extension object.
        GDExample *self = (GDExample *)api.mem_alloc(sizeof(GDExample));
        gdexample_class_constructor(self);
        self->object = object;

        // Set the extension instance in the native Godot object.
        constructors.string_name_new_with_latin1_chars(&class_name, "GDExample", false);
        api.object_set_instance(object, &class_name, self);
        api.object_set_instance_binding(object, class_library, self, &gdexample_class_binding_callbacks);
        destructors.string_name_destructor(&class_name);

        return object;
    }

    void gdexample_class_free_instance(void *p_class_userdata, GDExtensionClassInstancePtr p_instance)
    {
        if (p_instance == NULL)
        {
            return;
        }
        GDExample *self = (GDExample *)p_instance;
        gdexample_class_destructor(self);
        api.mem_free(self);
    }


នៅពេលបង្កើត instance នៃវត្ថុមួយ ជាដំបូងយើងបង្កើតវត្ថុ Sprite2D ថ្មីមួយ ព្រោះនោះគឺជាថ្នាក់មេនៃថ្នាក់របស់យើង។
បន្ទាប់មក យើងបែងចែកអង្គចងចាំសម្រាប់ struct ផ្ទាល់ខ្លួនរបស់យើង ហើយហៅ constructor របស់វា។
យើងរក្សាទុក pointer ទៅកាន់វត្ថុ Godot នៅក្នុង struct នោះផងដែរ ដូចដែលយើងបានលើកឡើងពីមុន។

បន្ទាប់មក យើងកំណត់ struct ផ្ទាល់ខ្លួនរបស់យើងជាទិន្នន័យ instance ។ នេះនឹងធ្វើឱ្យ Godot ដឹងថាវត្ថុនេះគឺជា instance នៃថ្នាក់ផ្ទាល់ខ្លួនរបស់យើង
ហើយហៅមេតូដផ្ទាល់ខ្លួនរបស់យើងបានត្រឹមត្រូវ ព្រមទាំងបញ្ជូនទិន្នន័យនេះត្រឡប់មកវិញផងដែរ។

សូមចំណាំថាយើងត្រឡប់ (return) វត្ថុ Godot ដែលយើងបានបង្កើត មិនមែនត្រឡប់ struct ផ្ទាល់ខ្លួនរបស់យើងនោះទេ។

សម្រាប់អនុគមន៍ ``gdextension_free_instance()`` យើងគ្រាន់តែហៅ destructor និងរំដោះអង្គចងចាំដែលយើងបានបែងចែកសម្រាប់ទិន្នន័យផ្ទាល់ខ្លួនប៉ុណ្ណោះ។
វាមិនចាំបាច់បំផ្លាញវត្ថុ Godot នោះទេ ព្រោះរឿងនោះនឹងត្រូវបានដោះស្រាយដោយម៉ាស៊ីនហ្គេម (engine) ខ្លួនឯង។

គម្រោងសាកល្បង (A demo project)
----------------------------------

ឥឡូវនេះ ដោយសារយើងអាចបង្កើត និងរំដោះវត្ថុផ្ទាល់ខ្លួនរបស់យើងបានហើយ យើងគួរតែអាចសាកល្បងវានៅក្នុងគម្រោងពិតប្រាកដមួយ។
សម្រាប់ការងារនេះ អ្នកត្រូវបើក Godot ហើយបង្កើតគម្រោងថ្មីមួយនៅក្នុងថត ``project`` ។
កម្មវិធីគ្រប់គ្រងគម្រោង (project manager) អាចនឹងព្រមានអ្នកថាថតនោះមិនទទេទេ ប្រសិនបើអ្នកបាន compile ផ្នែកបន្ថែមពីមុនមក
អ្នកអាចមិនអើពើនឹងការព្រមាននេះបានដោយសុវត្ថិភាពសម្រាប់ពេលនេះ។

ប្រសិនបើអ្នកមិនទាន់បាន compile ផ្នែកបន្ថែមនៅឡើយទេ នេះជាពេលដែលត្រូវធ្វើវាហើយ។
ដើម្បីធ្វើដូច្នេះ សូមបើក terminal ឬ command prompt ចូលទៅកាន់ថតមេនៃផ្នែកបន្ថែម ហើយដំណើរការ ``scons`` ។
វាគួរតែ compile បានយ៉ាងលឿន ព្រោះផ្នែកបន្ថែមនេះមានលក្ខណៈសាមញ្ញបំផុត។

បន្ទាប់មក បង្កើតឯកសារឈ្មោះ ``gdexample.gdextension`` នៅក្នុងថត ``project`` ។
នេះគឺជាធនធាន (resource) របស់ Godot ដែលពិពណ៌នាអំពីផ្នែកបន្ថែម ដែលអនុញ្ញាតឱ្យម៉ាស៊ីនហ្គេមផ្ទុកវាបានត្រឹមត្រូវ។
ដាក់ខ្លឹមសារខាងក្រោមទៅក្នុងឯកសារនេះ៖

.. code-block::

    [configuration]

    entry_symbol = "gdexample_library_init"
    compatibility_minimum = "4.2"

    [libraries]
    macos.debug = "res://bin/libgdexample.dylib"
    linux.debug = "res://bin/libgdexample.so"
    windows.debug = "res://bin/libgdexample.dll"


ដូចដែលអ្នកអាចឃើញ ``gdexample_library_init()`` គឺជាឈ្មោះដូចគ្នានឹងអនុគមន៍ដែលយើងបានកំណត់នៅក្នុងឯកសារ ``init.c`` របស់យើង។
វាសំខាន់ណាស់ដែលឈ្មោះទាំងនោះត្រូវតែត្រូវគ្នា ព្រោះវាជារបៀបដែល Godot ហៅចំណុចចាប់ផ្តើម (entry point) នៃផ្នែកបន្ថែម។

យើងក៏បានកំណត់ compatibility minimum ទៅ 4.2 ផងដែរ ព្រោះយើងកំពុងកំណត់គោលដៅលើជំនាន់នេះ។
វានៅតែគួរតែដំណើរការលើជំនាន់ក្រោយៗទៀត។ ប្រសិនបើអ្នកកំពុងប្រើជំនាន់ Godot ក្រោយ ហើយពឹងផ្អែកលើមុខងារថ្មីៗ
អ្នកត្រូវបង្កើនតម្លៃនេះទៅជាលេខជំនាន់ដែលមានអ្វីគ្រប់យ៉ាងដែលអ្នកប្រើ។
សូមមើល :ref:`doc_what_is_gdextension_version_compatibility` សម្រាប់ព័ត៌មានបន្ថែម។

នៅក្នុងផ្នែក ``[libraries]`` យើងកំណត់ផ្លូវ (paths) ទៅកាន់បណ្ណាល័យរួមនៅលើប្រព័ន្ធប្រតិបត្តិការផ្សេងៗគ្នា។
នៅទីនេះមានតែជំនាន់ debug ប៉ុណ្ណោះ ព្រោះនោះជាអ្វីដែលយើងកំពុងធ្វើការសម្រាប់ឧទាហរណ៍នេះ។
ដោយប្រើប្រាស់ :ref:`ស្លាកមុខងារ (feature tags) <doc_feature_tags>` អ្នកអាចកែសម្រួលបន្ថែមដើម្បីផ្តល់ជូនជំនាន់ release
បន្ថែមប្រព័ន្ធប្រតិបត្តិការគោលដៅផ្សេងទៀត ព្រមទាំងផ្តល់ជូនឯកសារប្រព័ន្ធ 32-bit និង 64-bit ផងដែរ។

អ្នកក៏អាចបន្ថែម library dependencies និងរូបតំណាងផ្ទាល់ខ្លួនសម្រាប់ថ្នាក់របស់អ្នកនៅក្នុងឯកសារនេះផងដែរ
ប៉ុន្តែរឿងនេះគឺហួសពីវិសាលភាពនៃមេរៀននេះ។

បន្ទាប់ពីរក្សាទុកឯកសាររួច សូមត្រឡប់ទៅកាន់ editor វិញ។ Godot គួរតែផ្ទុកផ្នែកបន្ថែមដោយស្វ័យប្រវត្តិ។
នឹងមិនមានអ្វីបង្ហាញឱ្យឃើញទេ ព្រោះផ្នែកបន្ថែមរបស់យើងគ្រាន់តែចុះឈ្មោះថ្នាក់ថ្មីមួយប៉ុណ្ណោះ។
ដើម្បីប្រើថ្នាក់នេះ សូមបន្ថែម ``Node2D`` ជាណូដមេ (root) នៃឈុត (scene) ។ រំកិលវាទៅកណ្តាលនៃ viewport ដើម្បីងាយស្រួលមើល។
បន្ទាប់មក បន្ថែមណូដកូន (child node) ថ្មីមួយទៅកាន់ណូដមេ ហើយនៅក្នុងប្រអប់ **Create New Node** សូមស្វែងរកពាក្យ "GDExample"
ដែលជាឈ្មោះថ្នាក់របស់យើង ព្រោះវាគួរតែមានបញ្ជីឈ្មោះនៅទីនោះ។ ប្រសិនបើវាមិនមានទេ មានន័យថា Godot មិនបានផ្ទុកផ្នែកបន្ថែមបានត្រឹមត្រូវឡើយ
ដូច្នេះសូមសាកល្បងបើក editor ឡើងវិញ ហើយពិនិត្យមើលជំហានឡើងវិញដើម្បីរកមើលថាតើមានអ្វីបាត់បង់ឬអត់។

ថ្នាក់ផ្ទាល់ខ្លួនរបស់យើងត្រូវបានទាញយកមរតកពី ``Sprite2D`` ដូច្នេះវាមានលក្ខណសម្បត្តិ **Texture** នៅក្នុងផ្ទាំង Inspector ។
កំណត់វាទៅជាឯកសារ ``icon.svg`` ដែល Godot បានបង្កើតយ៉ាងងាយស្រួលសម្រាប់យើងនៅពេលបង្កើតគម្រោង។
រក្សាទុកឈុតនេះជា ``main.tscn`` ហើយដំណើរការវា។ អ្នកប្រហែលជាចង់កំណត់វាជាឈុតមេ (main scene) ដើម្បីភាពងាយស្រួល។

.. image:: img/gdextension_c_running.webp


រួចរាល់ហើយ! យើងមានណូដផ្ទាល់ខ្លួនកំពុងដំណើរការនៅក្នុង Godot ។ ទោះជាយ៉ាងណាក៏ដោយ វាមិនទាន់ធ្វើអ្វីទាំងអស់
ហើយគ្មានអ្វីខុសប្លែកពីណូដ ``Sprite2D`` ធម្មតានោះទេ។ យើងនឹងកែសម្រួលរឿងនោះនៅជំហានបន្ទាប់
ដោយបន្ថែមមេតូដ និងលក្ខណសម្បត្តិផ្ទាល់ខ្លួន។

មេតូដផ្ទាល់ខ្លួន (Custom methods)
-------------------------------------

រឿងទូទៅមួយនៅក្នុងផ្នែកបន្ថែមគឺការបង្កើតមេតូដសម្រាប់ថ្នាក់ផ្ទាល់ខ្លួន និងបង្ហាញពួកវាទៅកាន់ Godot API ។
យើងនឹងបង្កើត getters និង setters មួយចំនួនដែលចាំបាច់សម្រាប់ការភ្ជាប់ (binding) លក្ខណសម្បត្តិនៅពេលក្រោយ។

ជាដំបូង ចូរយើងបន្ថែមវាលថ្មីនៅក្នុង struct របស់យើង ដើម្បីផ្ទុកតម្លៃសម្រាប់ ``amplitude`` និង ``speed``
ដែលយើងនឹងប្រើប្រាស់នៅពេលក្រោយនៅពេលបង្កើតឥរិយាបថសម្រាប់ណូដ។ បន្ថែមពួកវាទៅក្នុងឯកសារ ``gdexample.h``
ដោយកែប្រែ struct ``GDExample`` ៖

.. code-block:: c

    ...

    typedef struct
    {
        // Public properties.
        double amplitude;
        double speed;
        // Metadata.
        GDExtensionObjectPtr object; // Stores the underlying Godot object.
    } GDExample;

    ...



នៅក្នុងឯកសារដដែលនេះ បន្ថែមការប្រកាស (declaration) សម្រាប់ getters និង setters នៅខាងក្រោយ destructor ភ្លាមៗ៖

.. code-block:: c

    ...

    // Destructor for the node.
    void gdexample_class_destructor(GDExample *self);

    // Properties.
    void gdexample_class_set_amplitude(GDExample *self, double amplitude);
    double gdexample_class_get_amplitude(const GDExample *self);
    void gdexample_class_set_speed(GDExample *self, double speed);
    double gdexample_class_get_speed(const GDExample *self);

    ...


នៅក្នុងឯកសារ ``gdexample.c`` យើងនឹងកំណត់តម្លៃចាប់ផ្តើមទាំងនេះនៅក្នុង constructor
ហើយបន្ថែមការអនុវត្តសម្រាប់អនុគមន៍ថ្មីទាំងនោះ ដែលមានលក្ខណៈសាមញ្ញបំផុត៖

.. code-block:: c

    void gdexample_class_constructor(GDExample *self)
    {
        self->amplitude = 10.0;
        self->speed = 1.0;
    }

    void gdexample_class_set_amplitude(GDExample *self, double amplitude)
    {
        self->amplitude = amplitude;
    }

    double gdexample_class_get_amplitude(const GDExample *self)
    {
        return self->amplitude;
    }

    void gdexample_class_set_speed(GDExample *self, double speed)
    {
        self->speed = speed;
    }

    double gdexample_class_get_speed(const GDExample *self)
    {
        return self->speed;
    }


ដើម្បីឱ្យអនុគមន៍សាមញ្ញទាំងនោះដំណើរការនៅពេលត្រូវបានហៅដោយ Godot យើងនឹងត្រូវការ wrappers មួយចំនួន
ដើម្បីជួយយើងបំប្លែងទិន្នន័យទៅមកពីម៉ាស៊ីនហ្គេមឱ្យបានត្រឹមត្រូវ។

ជាដំបូង យើងនឹងបង្កើត wrappers សម្រាប់ ``ptrcall`` ។ នេះគឺជាអ្វីដែល Godot ប្រើនៅពេលដែលប្រភេទនៃតម្លៃត្រូវបានដឹងច្បាស់លាស់
ដែលជួយជៀសវាងការប្រើប្រាស់ Variant ។ យើងនឹងត្រូវការវាចំនួនពីរ៖ មួយសម្រាប់អនុគមន៍ដែលមិនទទួល arguments
ហើយត្រឡប់ ``double`` (សម្រាប់ getters) និងមួយទៀតសម្រាប់អនុគមន៍ដែលទទួល argument ប្រភេទ ``double`` តែមួយ
ហើយមិនត្រឡប់តម្លៃអ្វីទេ (សម្រាប់ setters) ។

បន្ថែមការប្រកាសទៅក្នុងឯកសារ ``api.h`` ៖

.. code-block:: c

    void ptrcall_0_args_ret_float(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret);
    void ptrcall_1_float_arg_no_ret(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret);



អនុគមន៍ទាំងពីរនេះអនុវត្តតាមប្រភេទ ``GDExtensionClassMethodPtrCall`` ដូចដែលបានកំណត់នៅក្នុង ``gdextension_interface.h`` ។
យើងប្រើ ``float`` ជាឈ្មោះនៅទីនេះ ព្រោះនៅក្នុង Godot ប្រភេទ ``float`` មានភាពជាក់លាក់ទ្វេដង (double precision)
ដូច្នេះយើងរក្សាទម្លាប់ដាក់ឈ្មោះនេះ។

បន្ទាប់មក យើងអនុវត្តអនុគមន៍ទាំងនោះនៅក្នុងឯកសារ ``api.c`` ៖

.. code-block:: c

    void ptrcall_0_args_ret_float(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret)
    {
        // Call the function.
        double (*function)(void *) = method_userdata;
        *((double *)r_ret) = function(p_instance);
    }

    void ptrcall_1_float_arg_no_ret(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret)
    {
        // Call the function.
        void (*function)(void *, double) = method_userdata;
        function(p_instance, *((double *)p_args[0]));
    }


Argument ``method_userdata`` គឺជាតម្លៃផ្ទាល់ខ្លួនដែលយើងផ្តល់ឱ្យ Godot ក្នុងករណីនេះ យើងនឹងកំណត់វាជា function pointer
សម្រាប់អនុគមន៍ដែលយើងចង់ហៅ។ ដូច្នេះ ជាដំបូងយើងបំប្លែងវាទៅជាប្រភេទអនុគមន៍ រួចយើងគ្រាន់តែហៅវាដោយបញ្ជូន arguments នៅពេលចាំបាច់
ឬកំណត់តម្លៃត្រឡប់។

Argument ``p_instance`` មានផ្ទុក instance ផ្ទាល់ខ្លួននៃថ្នាក់របស់យើង ដែលយើងបានផ្តល់ជូនតាមរយៈ ``object_set_instance()`` នៅពេលបង្កើតវត្ថុ។

``p_args`` គឺជា array នៃ arguments ។ សូមចំណាំថាវាមានផ្ទុក **pointers** ទៅកាន់តម្លៃ។
នោះហើយជាមូលហេតុដែលយើង dereference វានៅពេលបញ្ជូនទៅអនុគមន៍របស់យើង។ ចំនួន arguments នឹងត្រូវបានប្រកាសនៅពេលភ្ជាប់ (bind) អនុគមន៍
(ដែលយើងនឹងធ្វើក្នុងពេលឆាប់ៗនេះ) ហើយវានឹងរាប់បញ្ចូលតម្លៃលំនាំដើម (default) ជានិច្ច ប្រសិនបើមាន។

ចុងក្រោយ ``r_ret`` គឺជា pointer ទៅកាន់អថេរដែលតម្លៃត្រឡប់ត្រូវកំណត់ចូល។
ដូចទៅនឹង arguments ដែរ វានឹងជាប្រភេទត្រឹមត្រូវតាមដែលបានប្រកាស។ សម្រាប់អនុគមន៍ដែលមិនត្រឡប់តម្លៃ យើងត្រូវជៀសវាងការកំណត់តម្លៃឱ្យវា។

សូមចំណាំថាចំនួនប្រភេទ និង arguments គឺជាក់លាក់ ដូច្នេះប្រសិនបើយើងត្រូវការប្រភេទផ្សេងៗគ្នា ឧទាហរណ៍ យើងនឹងត្រូវបង្កើត wrappers បន្ថែមទៀត។
ការងារនេះអាចធ្វើដោយស្វ័យប្រវត្តិដោយប្រើការបង្កើតកូដ (code generation) ប៉ុន្តែវាហួសពីវិសាលភាពនៃមេរៀននេះ។

ខណៈពេលដែលអនុគមន៍ ``ptrcall`` ត្រូវបានប្រើនៅពេលប្រភេទទិន្នន័យជាក់លាក់ ជួនកាល Godot មិនអាចដឹងថាតើវាជាករណីនោះឬអត់ទេ
(នៅពេលការហៅមកពីភាសាដែលកំណត់ប្រភេទបត់បែន ដូចជា GDScript) ។ ក្នុងស្ថានភាពទាំងនោះ វាប្រើអនុគមន៍ ``call`` ធម្មតា
ដូច្នេះយើងត្រូវផ្តល់ជូនពួកវាផងដែរនៅពេលភ្ជាប់។

ចូរយើងបង្កើត wrappers ថ្មីពីរនៅក្នុងឯកសារ ``api.h`` ៖

.. code-block:: c

    void call_0_args_ret_float(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstVariantPtr *p_args, GDExtensionInt p_argument_count, GDExtensionVariantPtr r_return, GDExtensionCallError *r_error);
    void call_1_float_arg_no_ret(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstVariantPtr *p_args, GDExtensionInt p_argument_count, GDExtensionVariantPtr r_return, GDExtensionCallError *r_error);


ទាំងនេះអនុវត្តតាមប្រភេទ ``GDExtensionClassMethodCall`` ដែលខុសគ្នាបន្តិចបន្តួច។
ជាដំបូង អ្នកទទួលបាន pointers ទៅកាន់ Variants ជំនួសឱ្យប្រភេទជាក់លាក់។ ក៏មានចំនួន arguments និង struct កំហុស (error struct)
ដែលអ្នកអាចកំណត់បាន ប្រសិនបើមានអ្វីមួយខុសប្រក្រតី។

ដើម្បីពិនិត្យមើលប្រភេទ និងទាញយក ឬធ្វើការជាមួយ Variant យើងនឹងត្រូវការអនុគមន៍មួយចំនួនទៀតពី GDExtension API ។
ដូច្នេះ ចូរយើងពង្រីក wrapper structs របស់យើង៖

.. code-block:: c

    extern struct Constructors {
        ...
        GDExtensionVariantFromTypeConstructorFunc variant_from_float_constructor;
        GDExtensionTypeFromVariantConstructorFunc float_from_variant_constructor;
    } constructors;

    extern struct API
    {
        ...
        GDExtensionInterfaceGetVariantFromTypeConstructor get_variant_from_type_constructor;
        GDExtensionInterfaceGetVariantToTypeConstructor get_variant_to_type_constructor;
        GDExtensionInterfaceVariantGetType variant_get_type;
    } api;


ឈ្មោះទាំងនោះបង្ហាញពីអ្វីដែលពួកវាធ្វើរួចស្រេចហើយ។ យើងមាន constructors ពីរសម្រាប់បង្កើត និងទាញយកតម្លៃទសភាគ (floating point)
ទៅ និងមកពី Variant ។ យើងក៏មានអនុគមន៍ជំនួយពីរសម្រាប់ទាញយក constructors ទាំងនោះ ព្រមទាំងអនុគមន៍មួយដើម្បីស្វែងរកប្រភេទនៃ Variant ផងដែរ។

ចូរយើងទាញយកពួកវាពី API ដូចដែលយើងបានធ្វើពីមុន ដោយកែប្រែអនុគមន៍ ``load_api()`` នៅក្នុងឯកសារ ``api.c`` ៖

.. code-block:: c

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        ...

        // API.
        ...
        api.get_variant_from_type_constructor = (GDExtensionInterfaceGetVariantFromTypeConstructor)p_get_proc_address("get_variant_from_type_constructor");
        api.get_variant_to_type_constructor = (GDExtensionInterfaceGetVariantToTypeConstructor)p_get_proc_address("get_variant_to_type_constructor");
        api.variant_get_type = (GDExtensionInterfaceVariantGetType)p_get_proc_address("variant_get_type");
        ...

        // Constructors.
        ...
        constructors.variant_from_float_constructor = api.get_variant_from_type_constructor(GDEXTENSION_VARIANT_TYPE_FLOAT);
        constructors.float_from_variant_constructor = api.get_variant_to_type_constructor(GDEXTENSION_VARIANT_TYPE_FLOAT);
        ...
    }


ឥឡូវនេះ ដោយសារយើងបានរៀបចំទាំងនេះរួចហើយ យើងអាចអនុវត្ត call wrappers របស់យើងនៅក្នុងឯកសារដដែល៖

.. code-block:: c

    void call_0_args_ret_float(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstVariantPtr *p_args, GDExtensionInt p_argument_count, GDExtensionVariantPtr r_return, GDExtensionCallError *r_error)
    {
        // Check argument count.
        if (p_argument_count != 0)
        {
            r_error->error = GDEXTENSION_CALL_ERROR_TOO_MANY_ARGUMENTS;
            r_error->expected = 0;
            return;
        }

        // Call the function.
        double (*function)(void *) = method_userdata;
        double result = function(p_instance);
        // Set resulting Variant.
        constructors.variant_from_float_constructor(r_return, &result);
    }

    void call_1_float_arg_no_ret(void *method_userdata, GDExtensionClassInstancePtr p_instance, const GDExtensionConstVariantPtr *p_args, GDExtensionInt p_argument_count, GDExtensionVariantPtr r_return, GDExtensionCallError *r_error)
    {
        // Check argument count.
        if (p_argument_count < 1)
        {
            r_error->error = GDEXTENSION_CALL_ERROR_TOO_FEW_ARGUMENTS;
            r_error->expected = 1;
            return;
        }
        else if (p_argument_count > 1)
        {
            r_error->error = GDEXTENSION_CALL_ERROR_TOO_MANY_ARGUMENTS;
            r_error->expected = 1;
            return;
        }

        // Check the argument type.
        GDExtensionVariantType type = api.variant_get_type(p_args[0]);
        if (type != GDEXTENSION_VARIANT_TYPE_FLOAT)
        {
            r_error->error = GDEXTENSION_CALL_ERROR_INVALID_ARGUMENT;
            r_error->expected = GDEXTENSION_VARIANT_TYPE_FLOAT;
            r_error->argument = 0;
            return;
        }

        // Extract the argument.
        double arg1;
        constructors.float_from_variant_constructor(&arg1, (GDExtensionVariantPtr)p_args[0]);

        // Call the function.
        void (*function)(void *, double) = method_userdata;
        function(p_instance, arg1);
    }


អនុគមន៍ទាំងនេះវែងបន្តិច ប៉ុន្តែងាយស្រួលយល់។ ជាដំបូង ពួកវាពិនិត្យមើលថាតើចំនួន argument ត្រូវតាមការរំពឹងទុកឬអត់
ហើយប្រសិនបើមិនត្រូវទេ ពួកវាកំណត់ error struct រួចត្រឡប់ចេញ។ សម្រាប់អនុគមន៍ដែលមានប៉ារ៉ាម៉ែត្រមួយ វាក៏ពិនិត្យមើលថាតើប្រភេទ argument
ត្រឹមត្រូវឬអត់ផងដែរ។ នេះជារឿងសំខាន់ ព្រោះការមិនត្រូវគ្នានៃប្រភេទនៅពេលទាញយកចេញពី Variant អាចបណ្តាលឱ្យកម្មវិធីគាំង (crash) បាន។

បន្ទាប់មក វាបន្តទាញយក argument ដោយប្រើ constructor ដែលយើងបានរៀបចំពីមុន។
ចំណែកអនុគមន៍ដែលគ្មាន arguments វិញ គឺកំណត់តម្លៃត្រឡប់បន្ទាប់ពីហៅអនុគមន៍រួច។
សូមចំណាំពីរបៀបដែលពួកវាប្រើ pointer ទៅកាន់អថេរ ``double`` ព្រោះនោះជាអ្វីដែល constructors ទាំងនោះរំពឹងទុក។

មុនពេលយើងអាចភ្ជាប់មេតូដរបស់យើងបាន យើងត្រូវការវិធីមួយដើម្បីបង្កើត instances នៃ ``GDExtensionPropertyInfo`` ។
ខណៈពេលដែលយើងអាចធ្វើវានៅក្នុងអនុគមន៍ភ្ជាប់ដែលយើងនឹងអនុវត្តនៅពេលក្រោយបាន វាងាយស្រួលជាងក្នុងការមានអនុគមន៍ជំនួយសម្រាប់វា
ព្រោះយើងនឹងត្រូវការវាច្រើនដង រួមទាំងនៅពេលដែលយើងភ្ជាប់លក្ខណសម្បត្តិផងដែរ។

ចូរយើងបង្កើតអនុគមន៍ទាំងពីរនេះនៅក្នុងឯកសារ ``api.h`` ៖

.. code-block:: c

    // Create a PropertyInfo struct.
    GDExtensionPropertyInfo make_property(
        GDExtensionVariantType type,
        const char *name);

    GDExtensionPropertyInfo make_property_full(
        GDExtensionVariantType type,
        const char *name,
        uint32_t hint,
        const char *hint_string,
        const char *class_name,
        uint32_t usage_flags);

    void destruct_property(GDExtensionPropertyInfo *info);


អនុគមន៍ទីមួយគឺជាជំនាន់សាមញ្ញនៃអនុគមន៍ទីពីរ ព្រោះជាធម្មតាយើងមិនត្រូវការ arguments ទាំងអស់សម្រាប់លក្ខណសម្បត្តិទេ
ហើយអាចប្រើតម្លៃលំនាំដើមបាន។ បន្ទាប់មក យើងក៏មានអនុគមន៍សម្រាប់បំផ្លាញ PropertyInfo ផងដែរ ព្រោះយើងត្រូវបង្កើត Strings
និង StringNames ដែលត្រូវការការបំផ្លាញចោលឱ្យបានត្រឹមត្រូវ។

និយាយអំពីរឿងនេះ យើងក៏ត្រូវការវិធីមួយដើម្បីបង្កើត និងបំផ្លាញ Strings ផងដែរ ដូច្នេះយើងនឹងបន្ថែមទៅក្នុង structs ដែលមានស្រាប់នៅក្នុងឯកសារដដែលនេះ។
យើងក៏នឹងទាញយកអនុគមន៍ API ថ្មីមួយសម្រាប់ភ្ជាប់មេតូដផ្ទាល់ខ្លួនរបស់យើងផងដែរ។

.. code-block:: c

    extern struct Constructors
    {
        ...
        GDExtensionInterfaceStringNewWithUtf8Chars string_new_with_utf8_chars;
    } constructors;

    extern struct Destructors
    {
        ...
        GDExtensionPtrDestructor string_destructor;
    } destructors;

    extern struct API
    {
        ...
        GDExtensionInterfaceClassdbRegisterExtensionClassMethod classdb_register_extension_class_method;
    } api;


មុនពេលអនុវត្តអនុគមន៍ទាំងនោះ ចូរយើងឈប់បន្តិចនៅឯកសារ ``defs.h`` ហើយដាក់បញ្ចូលទំហំនៃប្រភេទ ``String`` និង enums មួយចំនួន៖

.. code-block:: c

    // The sizes can be obtained from the extension_api.json file.
    #ifdef BUILD_32
    #define STRING_SIZE 4
    #define STRING_NAME_SIZE 4
    #else
    #define STRING_SIZE 8
    #define STRING_NAME_SIZE 8
    #endif

    ...

    typedef struct
    {
        uint8_t data[STRING_SIZE];
    } String;

    // Enums.

    typedef enum
    {
        PROPERTY_HINT_NONE = 0,
    } PropertyHint;

    typedef enum
    {
        PROPERTY_USAGE_NONE = 0,
        PROPERTY_USAGE_STORAGE = 2,
        PROPERTY_USAGE_EDITOR = 4,
        PROPERTY_USAGE_DEFAULT = PROPERTY_USAGE_STORAGE | PROPERTY_USAGE_EDITOR,
    } PropertyUsageFlags;


ទោះបីជាវាមានទំហំដូចគ្នានឹង ``StringName`` ក៏ដោយ វាមានភាពច្បាស់លាស់ជាងក្នុងការប្រើឈ្មោះផ្សេងសម្រាប់វា។

Enums នៅទីនេះគ្រាន់តែជាជំនួយដើម្បីផ្តល់ឈ្មោះដល់លេខដែលពួកវាតំណាងឱ្យប៉ុណ្ណោះ។
ព័ត៌មានអំពីពួកវាមាននៅក្នុងឯកសារ ``extension_api.json`` ។ នៅទីនេះ យើងគ្រាន់តែរៀបចំ enums ដែលយើងត្រូវការសម្រាប់មេរៀនប៉ុណ្ណោះ
ដើម្បីឱ្យវាកាន់តែខ្លី និងសង្ខេប។

ឥឡូវនេះ ចូលទៅកាន់ ``api.c`` យើងត្រូវផ្ទុក pointers ទៅកាន់អនុគមន៍ថ្មីដែលយើងបានបន្ថែមទៅក្នុង API ៖

.. code-block:: c

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        ...
        // API
        ...
        api.classdb_register_extension_class_method = (GDExtensionInterfaceClassdbRegisterExtensionClassMethod)p_get_proc_address("classdb_register_extension_class_method");

        // Constructors.
        ...
        constructors.string_new_with_utf8_chars = (GDExtensionInterfaceStringNewWithUtf8Chars)p_get_proc_address("string_new_with_utf8_chars");

        // Destructors.
        ...
        destructors.string_destructor = variant_get_ptr_destructor(GDEXTENSION_VARIANT_TYPE_STRING);
    }


បន្ទាប់មក យើងក៏អាចអនុវត្តអនុគមន៍ដើម្បីបង្កើត struct ``PropertyInfo`` ផងដែរ៖

.. code-block:: c

    GDExtensionPropertyInfo make_property(
        GDExtensionVariantType type,
        const char *name)
    {

        return make_property_full(type, name, PROPERTY_HINT_NONE, "", "", PROPERTY_USAGE_DEFAULT);
    }

    GDExtensionPropertyInfo make_property_full(
        GDExtensionVariantType type,
        const char *name,
        uint32_t hint,
        const char *hint_string,
        const char *class_name,
        uint32_t usage_flags)
    {

        StringName *prop_name = api.mem_alloc(sizeof(StringName));
        constructors.string_name_new_with_latin1_chars(prop_name, name, false);
        String *prop_hint_string = api.mem_alloc(sizeof(String));
        constructors.string_new_with_utf8_chars(prop_hint_string, hint_string);
        StringName *prop_class_name = api.mem_alloc(sizeof(StringName));
        constructors.string_name_new_with_latin1_chars(prop_class_name, class_name, false);

        GDExtensionPropertyInfo info = {
            .name = prop_name,
            .type = type,
            .hint = hint,
            .hint_string = prop_hint_string,
            .class_name = prop_class_name,
            .usage = usage_flags,
        };

        return info;
    }

    void destruct_property(GDExtensionPropertyInfo *info)
    {
        destructors.string_name_destructor(info->name);
        destructors.string_destructor(info->hint_string);
        destructors.string_name_destructor(info->class_name);
        api.mem_free(info->name);
        api.mem_free(info->hint_string);
        api.mem_free(info->class_name);
    }



ជំនាន់សាមញ្ញនៃ ``make_property()`` គ្រាន់តែហៅជំនាន់ពេញលេញជាមួយនឹង arguments លំនាំដើមមួយចំនួនប៉ុណ្ណោះ។
តើតម្លៃទាំងនោះមានន័យយ៉ាងណាឱ្យប្រាកដ គឺហួសពីវិសាលភាពនៃមេរៀននេះ សូមពិនិត្យមើលទំព័រអំពី :ref:`ថ្នាក់ Object <doc_object_class>`
សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីការភ្ជាប់មេតូដ និងលក្ខណសម្បត្តិ។

ជំនាន់ពេញលេញមានលក្ខណៈស្មុគស្មាញជាង។ ជាដំបូង វាបង្កើត ``String`` និង ``StringName`` សម្រាប់វាលដែលត្រូវការ
ដោយបែងចែកអង្គចងចាំ និងហៅ constructors របស់ពួកវា។ បន្ទាប់មក វាបង្កើត struct ``GDExtensionPropertyInfo`` ហើយកំណត់វាលទាំងអស់
ជាមួយនឹង arguments ដែលបានផ្តល់ឱ្យ។ ចុងក្រោយ វាត្រឡប់ struct ដែលបានបង្កើតនេះ។

អនុគមន៍ ``destruct_property()`` គឺត្រង់ទៅត្រង់មក វាគ្រាន់តែហៅ destructors សម្រាប់វត្ថុដែលបានបង្កើត និងរំដោះអង្គចងចាំដែលបានបែងចែកសម្រាប់ពួកវា។

ចូរយើងត្រឡប់ទៅឯកសារ header ``api.h`` ម្តងទៀត ដើម្បីបង្កើតអនុគមន៍ដែលនឹងភ្ជាប់មេតូដពិតប្រាកដ៖

.. code-block:: c

    // Version for 0 arguments, with return.
    void bind_method_0_r(
        const char *class_name,
        const char *method_name,
        void *function,
        GDExtensionVariantType return_type);

    // Version for 1 argument, no return.
    void bind_method_1(
        const char *class_name,
        const char *method_name,
        void *function,
        const char *arg1_name,
        GDExtensionVariantType arg1_type);


បន្ទាប់មក ប្តូរទៅឯកសារ ``api.c`` វិញ ដើម្បីអនុវត្តអនុគមន៍ទាំងនេះ៖

.. code-block:: c

    // Version for 0 arguments, with return.
    void bind_method_0_r(
        const char *class_name,
        const char *method_name,
        void *function,
        GDExtensionVariantType return_type)
    {
        StringName method_name_string;
        constructors.string_name_new_with_latin1_chars(&method_name_string, method_name, false);

        GDExtensionClassMethodCall call_func = call_0_args_ret_float;
        GDExtensionClassMethodPtrCall ptrcall_func = ptrcall_0_args_ret_float;

        GDExtensionPropertyInfo return_info = make_property(return_type, "");

        GDExtensionClassMethodInfo method_info = {
            .name = &method_name_string,
            .method_userdata = function,
            .call_func = call_func,
            .ptrcall_func = ptrcall_func,
            .method_flags = GDEXTENSION_METHOD_FLAGS_DEFAULT,
            .has_return_value = true,
            .return_value_info = &return_info,
            .return_value_metadata = GDEXTENSION_METHOD_ARGUMENT_METADATA_NONE,
            .argument_count = 0,
        };

        StringName class_name_string;
        constructors.string_name_new_with_latin1_chars(&class_name_string, class_name, false);

        api.classdb_register_extension_class_method(class_library, &class_name_string, &method_info);

        // Destruct things.
        destructors.string_name_destructor(&method_name_string);
        destructors.string_name_destructor(&class_name_string);
        destruct_property(&return_info);
    }

    // Version for 1 argument, no return.
    void bind_method_1(
        const char *class_name,
        const char *method_name,
        void *function,
        const char *arg1_name,
        GDExtensionVariantType arg1_type)
    {

        StringName method_name_string;
        constructors.string_name_new_with_latin1_chars(&method_name_string, method_name, false);

        GDExtensionClassMethodCall call_func = call_1_float_arg_no_ret;
        GDExtensionClassMethodPtrCall ptrcall_func = ptrcall_1_float_arg_no_ret;

        GDExtensionPropertyInfo args_info[] = {
            make_property(arg1_type, arg1_name),
        };
        GDExtensionClassMethodArgumentMetadata args_metadata[] = {
            GDEXTENSION_METHOD_ARGUMENT_METADATA_NONE,
        };

        GDExtensionClassMethodInfo method_info = {
            .name = &method_name_string,
            .method_userdata = function,
            .call_func = call_func,
            .ptrcall_func = ptrcall_func,
            .method_flags = GDEXTENSION_METHOD_FLAGS_DEFAULT,
            .has_return_value = false,
            .argument_count = 1,
            .arguments_info = args_info,
            .arguments_metadata = args_metadata,
        };

        StringName class_name_string;
        constructors.string_name_new_with_latin1_chars(&class_name_string, class_name, false);

        api.classdb_register_extension_class_method(class_library, &class_name_string, &method_info);

        // Destruct things.
        destructors.string_name_destructor(&method_name_string);
        destructors.string_name_destructor(&class_name_string);
        destruct_property(&args_info[0]);
    }


អនុគមន៍ទាំងពីរគឺស្រដៀងគ្នាណាស់។ ជាដំបូង ពួកវាបង្កើត ``StringName`` មួយជាមួយនឹងឈ្មោះមេតូដ។
វាត្រូវបានបង្កើតនៅក្នុង stack ព្រោះយើងមិនចាំបាច់រក្សាទុកវាបន្ទាប់ពីអនុគមន៍បញ្ចប់នោះទេ។
បន្ទាប់មក ពួកវាបង្កើតអថេរក្នុងតំបន់ដើម្បីផ្ទុក ``call_func`` និង ``ptrcall_func`` ដោយចង្អុលទៅកាន់អនុគមន៍ជំនួយដែលយើងបានកំណត់ពីមុន។

នៅជំហានបន្ទាប់ ពួកវាខុសគ្នាបន្តិច។ អនុគមន៍ទីមួយបង្កើតលក្ខណសម្បត្តិសម្រាប់តម្លៃត្រឡប់ ដែលមានឈ្មោះទទេព្រោះវាមិនចាំបាច់។
អនុគមន៍មួយទៀតបង្កើត array នៃលក្ខណសម្បត្តិសម្រាប់ arguments ដែលក្នុងករណីនេះមានធាតុតែមួយគត់។
វាក៏មាន array នៃទិន្នន័យមេតាផងដែរ ដែលអាចប្រើបានប្រសិនបើមានអ្វីពិសេសអំពី argument
(ឧទាហរណ៍ ប្រសិនបើតម្លៃ ``int`` មានប្រវែង 32 bits ជំនួសឱ្យតម្លៃលំនាំដើម 64 bits) ។

បន្ទាប់មក ពួកវាបង្កើត ``GDExtensionClassMethodInfo`` ជាមួយនឹងវាលដែលត្រូវការសម្រាប់ករណីនីមួយៗ។
រួចហើយពួកវាបង្កើត ``StringName`` សម្រាប់ឈ្មោះថ្នាក់ ដើម្បីភ្ជាប់មេតូដជាមួយថ្នាក់។
បន្ទាប់ទៀត ពួកវាហៅអនុគមន៍ API ដើម្បីភ្ជាប់មេតូដនេះទៅនឹងថ្នាក់ពិតប្រាកដ។
ចុងក្រោយ យើងបំផ្លាញវត្ថុដែលយើងបានបង្កើត ព្រោះវាមិនត្រូវការទៀតទេ។

.. note::
    អនុគមន៍ជំនួយសម្រាប់ភ្ជាប់នៅទីនេះប្រើអនុគមន៍ជំនួយ call ដែលយើងបានបង្កើតពីមុន ដូច្នេះសូមចំណាំថា
    អនុគមន៍ជំនួយ call ទាំងនោះទទួលយកតែប្រភេទ ``FLOAT`` របស់ Godot ប៉ុណ្ណោះ (ដែលស្មើនឹង ``double`` នៅក្នុងភាសា C) ។
    ប្រសិនបើអ្នកមានបំណងប្រើវាសម្រាប់ប្រភេទផ្សេងទៀត អ្នកនឹងត្រូវពិនិត្យមើលប្រភេទនៃ arguments និងប្រភេទត្រឡប់
    ហើយជ្រើសរើស function callback ដែលសមស្រប។ ការងារនេះត្រូវបានជៀសវាងនៅទីនេះ ដើម្បីកុំឱ្យឧទាហរណ៍កាន់តែវែងឆ្ងាយ។

ឥឡូវនេះ ដោយសារយើងមានមធ្យោបាយដើម្បីភ្ជាប់មេតូដហើយ យើងអាចធ្វើវានៅក្នុងថ្នាក់ផ្ទាល់ខ្លួនរបស់យើងបាន។
ចូលទៅកាន់ឯកសារ ``gdexample.c`` ហើយបំពេញអនុគមន៍ ``gdexample_class_bind_methods()`` ៖

.. code-block:: c

    void gdexample_class_bind_methods()
    {
        bind_method_0_r("GDExample", "get_amplitude", gdexample_class_get_amplitude, GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_method_1("GDExample", "set_amplitude", gdexample_class_set_amplitude, "amplitude", GDEXTENSION_VARIANT_TYPE_FLOAT);

        bind_method_0_r("GDExample", "get_speed", gdexample_class_get_speed, GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_method_1("GDExample", "set_speed", gdexample_class_set_speed, "speed", GDEXTENSION_VARIANT_TYPE_FLOAT);
    }


ដោយសារអនុគមន៍នេះត្រូវបានហៅរួចហើយដោយដំណើរការចាប់ផ្តើម យើងអាចឈប់នៅត្រឹមនេះបាន។
អនុគមន៍នេះមានភាពត្រង់ទៅត្រង់មកជាងមុនបន្ទាប់ពីយើងបានបង្កើតហេដ្ឋារចនាសម្ព័ន្ធទាំងអស់ដើម្បីឱ្យវាដំណើរការ។
អ្នកអាចឃើញថាការអនុវត្តអនុគមន៍ភ្ជាប់ដោយផ្ទាល់នៅទីនេះនឹងចំណាយកន្លែងច្រើន និងមានលក្ខណៈដដែលៗ។
របៀបនេះក៏ធ្វើឱ្យមានភាពងាយស្រួលក្នុងការបន្ថែមមេតូដផ្សេងទៀតនាពេលអនាគតផងដែរ។

ប្រសិនបើអ្នក compile កូដ ហើយបើកគម្រោង Godot ឡើងវិញ ដំបូងឡើយនឹងគ្មានអ្វីខុសប្លែកទេ ព្រោះយើងគ្រាន់តែបន្ថែមមេតូដថ្មីពីរប៉ុណ្ណោះ។
ដើម្បីធានាថាពួកវាត្រូវបានចុះឈ្មោះត្រឹមត្រូវ អ្នកអាចស្វែងរក ``GDExample`` នៅក្នុងជំនួយរបស់ editor (editor help)
ហើយផ្ទៀងផ្ទាត់ថាពួកវាមានវត្តមាននៅក្នុងទំព័រឯកសារ។

.. image:: img/gdextension_c_methods_doc.webp


លក្ខណសម្បត្តិផ្ទាល់ខ្លួន (Custom properties)
------------------------------------------------

ដោយសារឥឡូវនេះយើងមាន getter និង setter សម្រាប់លក្ខណសម្បត្តិរបស់យើងដែលបានភ្ជាប់រួចហើយ
យើងអាចឈានទៅមុខដើម្បីបង្កើតលក្ខណសម្បត្តិពិតប្រាកដ ដែលនឹងត្រូវបានបង្ហាញនៅក្នុងផ្ទាំង Inspector របស់ Godot editor ។

ដោយសារការរៀបចំយ៉ាងទូលំទូលាយរបស់យើងនៅក្នុងផ្នែកមុន មានរឿងតិចតួចប៉ុណ្ណោះដែលត្រូវការដើម្បីអនុញ្ញាតឱ្យយើងភ្ជាប់លក្ខណសម្បត្តិ។
ជាដំបូង ចូរយើងទាញយកអនុគមន៍ API ថ្មីមួយនៅក្នុងឯកសារ ``api.h`` ៖

.. code-block:: c

    extern struct API {
        ...
        GDExtensionInterfaceClassdbRegisterExtensionClassProperty classdb_register_extension_class_property;
    } api;


ចូរយើងក៏ប្រកាសអនុគមន៍មួយនៅទីនេះដើម្បីភ្ជាប់លក្ខណសម្បត្តិផងដែរ៖

.. code-block:: c

    void bind_property(
        const char *class_name,
        const char *name,
        GDExtensionVariantType type,
        const char *getter,
        const char *setter);


នៅក្នុងឯកសារ ``api.c`` យើងអាចផ្ទុកអនុគមន៍ API ថ្មី៖

.. code-block:: c

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // API
        ...
        api.classdb_register_extension_class_property = (GDExtensionInterfaceClassdbRegisterExtensionClassProperty)p_get_proc_address("classdb_register_extension_class_property");

        ...
    }


បន្ទាប់មក យើងអាចអនុវត្តអនុគមន៍ជំនួយថ្មីរបស់យើងនៅក្នុងឯកសារដដែលនេះ៖

.. code-block:: c

    void bind_property(
        const char *class_name,
        const char *name,
        GDExtensionVariantType type,
        const char *getter,
        const char *setter)
    {
        StringName class_string_name;
        constructors.string_name_new_with_latin1_chars(&class_string_name, class_name, false);
        GDExtensionPropertyInfo info = make_property(type, name);
        StringName getter_name;
        constructors.string_name_new_with_latin1_chars(&getter_name, getter, false);
        StringName setter_name;
        constructors.string_name_new_with_latin1_chars(&setter_name, setter, false);

        api.classdb_register_extension_class_property(class_library, &class_string_name, &info, &setter_name, &getter_name);

        // Destruct things.
        destructors.string_name_destructor(&class_string_name);
        destruct_property(&info);
        destructors.string_name_destructor(&getter_name);
        destructors.string_name_destructor(&setter_name);
    }


អនុគមន៍នេះស្រដៀងនឹងអនុគមន៍សម្រាប់ភ្ជាប់មេតូដដែរ។ ភាពខុសគ្នាចម្បងគឺថាយើងមិនត្រូវការ struct បន្ថែមទេ
ព្រោះយើងអាចប្រើ ``GDExtensionPropertyInfo`` ដែលត្រូវបានបង្កើតដោយអនុគមន៍ជំនួយរបស់យើងបានដោយសាមញ្ញ ដូច្នេះវាកាន់តែត្រង់ទៅត្រង់មក។
វាគ្រាន់តែបង្កើតតម្លៃ ``StringName`` ពី C strings បង្កើត property info struct ដោយប្រើអនុគមន៍ជំនួយរបស់យើង
ហៅអនុគមន៍ API ដើម្បីចុះឈ្មោះលក្ខណសម្បត្តិនៅក្នុងថ្នាក់ រួចហើយបំផ្លាញវត្ថុទាំងអស់ដែលយើងបានបង្កើត។

ដោយធ្វើរឿងនេះរួចរាល់ យើងអាចពង្រីកអនុគមន៍ ``gdexample_class_bind_methods()`` នៅក្នុងឯកសារ ``gdexample.c`` ៖

.. code-block:: c

    void gdexample_class_bind_methods()
    {
        bind_method_0_r("GDExample", "get_amplitude", gdexample_class_get_amplitude, GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_method_1("GDExample", "set_amplitude", gdexample_class_set_amplitude, "amplitude", GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_property("GDExample", "amplitude", GDEXTENSION_VARIANT_TYPE_FLOAT, "get_amplitude", "set_amplitude");

        bind_method_0_r("GDExample", "get_speed", gdexample_class_get_speed, GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_method_1("GDExample", "set_speed", gdexample_class_set_speed, "speed", GDEXTENSION_VARIANT_TYPE_FLOAT);
        bind_property("GDExample", "speed", GDEXTENSION_VARIANT_TYPE_FLOAT, "get_speed", "set_speed");
    }


ប្រសិនបើអ្នកស្ថាបនាផ្នែកបន្ថែមជាមួយ ``scons`` អ្នកនឹងឃើញនៅក្នុង Godot editor នូវលក្ខណសម្បត្តិថ្មីដែលបង្ហាញមិនត្រឹមតែនៅលើទំព័រឯកសារ
សម្រាប់ថ្នាក់ផ្ទាល់ខ្លួនប៉ុណ្ណោះទេ ប៉ុន្តែក៏នៅក្នុងផ្ទាំង Inspector ផងដែរនៅពេលដែលណូដ ``GDExample`` ត្រូវបានជ្រើសរើស។

.. image:: img/gdextension_c_inspector_properties.webp


ការភ្ជាប់មេតូដនិម្មិត (Binding virtual methods)
---------------------------------------------------

ឥឡូវនេះ ណូដផ្ទាល់ខ្លួនរបស់យើងមានលក្ខណសម្បត្តិដើម្បីជះឥទ្ធិពលដល់របៀបដែលវាដំណើរការ ប៉ុន្តែវានៅតែមិនទាន់ធ្វើអ្វីទាំងអស់។
នៅក្នុងផ្នែកនេះ យើងនឹងភ្ជាប់មេតូដនិម្មិត :ref:`_process() <class_Node_private_method__process>`
ហើយធ្វើឱ្យ sprite ផ្ទាល់ខ្លួនរបស់យើងផ្លាស់ទីបន្តិច។

នៅក្នុងឯកសារ ``gdexample.h`` ចូរយើងបន្ថែមអនុគមន៍មួយដែលតំណាងឱ្យមេតូដ ``_process()`` ផ្ទាល់ខ្លួន៖

.. code-block:: c

    // Methods.
    void gdexample_class_process(GDExample *self, double delta);


យើងក៏នឹងបន្ថែមវាល "ឯកជន" (private) មួយផងដែរ ដើម្បីតាមដានពេលវេលាដែលបានកន្លងផុតទៅនៅក្នុង struct ផ្ទាល់ខ្លួនរបស់យើង។
វាមានលក្ខណៈ "ឯកជន" ត្រឹមតែន័យថាវានឹងមិនត្រូវបានភ្ជាប់ទៅកាន់ Godot API ប៉ុណ្ណោះ ទោះបីជាវាជាសាធារណៈនៅខាងភាសា C ក៏ដោយ
ដោយសារភាសានេះខ្វះ access modifiers ។

.. code-block:: c

    typedef struct
    {
        // Private properties.
        double time_passed;
        ...
    } GDExample;


នៅក្នុងឯកសារកូដប្រភព ``gdexample.c`` យើងត្រូវកំណត់តម្លៃចាប់ផ្តើមសម្រាប់វាលថ្មីនៅក្នុង constructor ៖

.. code-block:: c

    void gdexample_class_constructor(GDExample *self)
    {
        self->time_passed = 0.0;
        self->amplitude = 10.0;
        self->speed = 1.0;
    }


បន្ទាប់មក យើងអាចបង្កើតការអនុវត្តដ៏សាមញ្ញបំផុតសម្រាប់មេតូដ ``_process`` ៖

.. code-block:: c

    void gdexample_class_process(GDExample *self, double delta)
    {
        self->time_passed += self->speed * delta;
    }


សម្រាប់ពេលនេះ វានឹងមិនធ្វើអ្វីក្រៅពីធ្វើបច្ចុប្បន្នភាពវាលឯកជនដែលយើងបានបង្កើតនោះទេ។
យើងនឹងត្រឡប់មករកវាវិញបន្ទាប់ពីមេតូដត្រូវបានភ្ជាប់ត្រឹមត្រូវ។

មេតូដនិម្មិតគឺខុសគ្នាបន្តិចពីការភ្ជាប់ធម្មតា។ ជំនួសឱ្យការចុះឈ្មោះមេតូដខ្លួនឯងដោយផ្ទាល់ យើងនឹងចុះឈ្មោះអនុគមន៍ពិសេសមួយ
ដែល Godot នឹងហៅដើម្បីសួរថាតើមេតូដនិម្មិតជាក់លាក់ណាមួយត្រូវបានអនុវត្តនៅក្នុងផ្នែកបន្ថែមរបស់យើងឬអត់។
ម៉ាស៊ីនហ្គេមនឹងបញ្ជូន ``StringName`` មួយជា argument ដូច្នេះដោយអនុវត្តតាមស្មារតីនៃមេរៀននេះ
យើងនឹងបង្កើតអនុគមន៍ជំនួយមួយដើម្បីពិនិត្យមើលថាតើវាស្មើនឹង C string ឬអត់។

ចូរយើងបន្ថែមការប្រកាសទៅក្នុងឯកសារ ``api.h`` ៖

.. code-block:: c

    // Compare a StringName with a C string.
    bool is_string_name_equal(GDExtensionConstStringNamePtr p_a, const char *p_b);


យើងក៏នឹងបន្ថែម struct ថ្មីមួយទៅក្នុងឯកសារនេះផងដែរ ដើម្បីផ្ទុក function pointers សម្រាប់ custom operators ៖

.. code-block:: c

    extern struct Operators
    {
        GDExtensionPtrOperatorEvaluator string_name_equal;
    } operators;


បន្ទាប់មកនៅក្នុងឯកសារ ``api.c`` យើងនឹងផ្ទុក function pointer ពី API ៖

.. code-block:: c

    struct Operators operators;

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // Get helper functions first.
        ...
        GDExtensionInterfaceVariantGetPtrOperatorEvaluator variant_get_ptr_operator_evaluator = (GDExtensionInterfaceVariantGetPtrOperatorEvaluator)p_get_proc_address("variant_get_ptr_operator_evaluator");

        ...

        // Operators.
        operators.string_name_equal = variant_get_ptr_operator_evaluator(GDEXTENSION_VARIANT_OP_EQUAL, GDEXTENSION_VARIANT_TYPE_STRING_NAME, GDEXTENSION_VARIANT_TYPE_STRING_NAME);
    }


ដូចដែលអ្នកអាចឃើញ យើងត្រូវការអនុគមន៍ជំនួយក្នុងតំបន់ថ្មីមួយនៅទីនេះ ដើម្បីទាញយក function pointer សម្រាប់ operator ។

ដោយមានរបស់នេះនៅក្នុងដៃ យើងអាចបង្កើតអនុគមន៍ប្រៀបធៀបរបស់យើងបានយ៉ាងងាយស្រួលនៅក្នុងឯកសារដដែល៖

.. code-block:: c

    bool is_string_name_equal(GDExtensionConstStringNamePtr p_a, const char *p_b)
    {
        // Create a StringName for the C string.
        StringName string_name;
        constructors.string_name_new_with_latin1_chars(&string_name, p_b, false);

        // Compare both StringNames.
        bool is_equal = false;
        operators.string_name_equal(p_a, &string_name, &is_equal);

        // Destroy the created StringName.
        destructors.string_name_destructor(&string_name);

        // Return the result.
        return is_equal;
    }


អនុគមន៍នេះបង្កើត ``StringName`` មួយពី argument ប្រៀបធៀបវាជាមួយមួយទៀតដោយប្រើ operator function pointer
ហើយត្រឡប់លទ្ធផល។ សូមចំណាំថាតម្លៃត្រឡប់សម្រាប់ operator ត្រូវបានបញ្ជូនជា out reference ដែលនេះជារឿងធម្មតានៅក្នុង API ។

ចូរយើងត្រឡប់ទៅឯកសារ ``gdexample.h`` ហើយបន្ថែមអនុគមន៍ពីរដែលនឹងត្រូវប្រើជា callbacks សម្រាប់ Godot API ៖

.. code-block:: c

    void *gdexample_class_get_virtual_with_data(void *p_class_userdata, GDExtensionConstStringNamePtr p_name);
    void gdexample_class_call_virtual_with_data(GDExtensionClassInstancePtr p_instance, GDExtensionConstStringNamePtr p_name, void *p_virtual_call_userdata, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret);


តាមពិតទៅ មានវិធីពីរយ៉ាងក្នុងការចុះឈ្មោះមេតូដនិម្មិត។ មានវិធីតែមួយគត់ដែលមានផ្នែក ``get`` ដែលអ្នកផ្តល់ឱ្យ Godot
នូវ function pointer ដែលរៀបចំត្រឹមត្រូវសម្រាប់ហៅ។ សម្រាប់វិធីនេះ យើងនឹងត្រូវបង្កើតអនុគមន៍ជំនួយមួយទៀតសម្រាប់មេតូដនិម្មិតនីមួយៗ
ដែលជារឿងមិនសូវងាយស្រួលប៉ុន្មានទេ។ ជំនួសមកវិញ យើងប្រើវិធីទីពីរដែលអនុញ្ញាតឱ្យយើងត្រឡប់ទិន្នន័យណាមួយ ហើយបន្ទាប់មក Godot
នឹងហៅ callback ទីពីរ និងផ្តល់ទិន្នន័យនេះត្រឡប់មកឱ្យយើងវិញរួមជាមួយព័ត៌មាននៃការហៅ។
យើងគ្រាន់តែផ្តល់ function pointer របស់យើងផ្ទាល់ជាទិន្នន័យផ្ទាល់ខ្លួន រួចហើយមាន callback តែមួយសម្រាប់មេតូដនិម្មិតទាំងអស់។
ទោះបីជានៅក្នុងឧទាហរណ៍នេះយើងនឹងប្រើវាសម្រាប់មេតូដតែមួយក៏ដោយ វិធីនេះគឺងាយស្រួលពង្រីកបន្ថែមជាង។

ដូច្នេះ ចូរយើងអនុវត្តអនុគមន៍ទាំងពីរនោះនៅក្នុងឯកសារ ``gdexample.c`` ៖

.. code-block:: c

    void *gdexample_class_get_virtual_with_data(void *p_class_userdata, GDExtensionConstStringNamePtr p_name)
    {
        // If it is the "_process" method, return a pointer to the gdexample_class_process function.
        if (is_string_name_equal(p_name, "_process"))
        {
            return (void *)gdexample_class_process;
        }
        // Otherwise, return NULL.
        return NULL;
    }

    void gdexample_class_call_virtual_with_data(GDExtensionClassInstancePtr p_instance, GDExtensionConstStringNamePtr p_name, void *p_virtual_call_userdata, const GDExtensionConstTypePtr *p_args, GDExtensionTypePtr r_ret)
    {
        // If it is the "_process" method, call it with a helper.
        if (p_virtual_call_userdata == &gdexample_class_process)
        {
            ptrcall_1_float_arg_no_ret(p_virtual_call_userdata, p_instance, p_args, r_ret);
        }
    }


អនុគមន៍ទាំងនោះក៏មានភាពត្រង់ទៅត្រង់មកដែរ បន្ទាប់ពីបានបង្កើតអនុគមន៍ជំនួយទាំងអស់ពីមុនមក។

សម្រាប់អនុគមន៍ទីមួយ យើងគ្រាន់តែពិនិត្យមើលថាតើឈ្មោះអនុគមន៍ដែលបានស្នើសុំគឺ ``_process`` ឬអត់ ហើយប្រសិនបើមែន
យើងត្រឡប់ function pointer ទៅកាន់ការអនុវត្តរបស់យើង។ បើមិនដូច្នោះទេ យើងត្រឡប់ ``NULL`` ដែលផ្តល់សញ្ញាថាមេតូដនេះមិនត្រូវបាន override ទេ។
យើងមិនប្រើ ``p_class_userdata`` នៅទីនេះទេ ព្រោះអនុគមន៍នេះមានបំណងសម្រាប់ថ្នាក់តែមួយគត់ ហើយយើងគ្មានទិន្នន័យណាមួយភ្ជាប់ជាមួយវាឡើយ។

អនុគមន៍ទីពីរគឺស្រដៀងគ្នា។ ប្រសិនបើវាជាមេតូដ ``_process()`` វាប្រើ function pointer ដែលបានផ្តល់ឱ្យដើម្បីហៅអនុគមន៍ជំនួយ ``ptrcall``
ដោយបញ្ជូន arguments នៃការហៅទៅមុខ។ បើមិនដូច្នោះទេ វាមិនធ្វើអ្វីទាំងអស់ ព្រោះយើងមិនមានមេតូដនិម្មិតផ្សេងទៀតដែលកំពុងត្រូវបានអនុវត្តទេ។

រឿងតែមួយគត់ដែលនៅខ្វះគឺការប្រើប្រាស់ callbacks ទាំងនោះនៅពេលដែលថ្នាក់ត្រូវបានចុះឈ្មោះ។
ចូលទៅកាន់ឯកសារ ``init.c`` ហើយកែប្រែការចាប់ផ្តើម ``class_info`` ដើម្បីដាក់បញ្ចូលពួកវា ដោយជំនួសតម្លៃ ``NULL`` ដែលបានប្រើពីមុន៖

.. code-block:: c

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
        ...

        GDExtensionClassCreationInfo2 class_info = {
            ...
            .get_virtual_call_data_func = gdexample_class_get_virtual_with_data,
            .call_virtual_with_data_func = gdexample_class_call_virtual_with_data,
            ...
        };

        ...
    }


ប៉ុណ្ណឹងគឺគ្រប់គ្រាន់ដើម្បីភ្ជាប់មេតូដនិម្មិតហើយ។ ប្រសិនបើអ្នកស្ថាបនាផ្នែកបន្ថែម ហើយដំណើរការគម្រោង Godot ម្តងទៀត
អនុគមន៍ ``_process()`` នឹងត្រូវបានហៅ។ អ្នកគ្រាន់តែមិនអាចមើលដឹងប៉ុណ្ណោះ ព្រោះអនុគមន៍ខ្លួនឯងមិនទាន់ធ្វើអ្វីដែលអាចមើលឃើញ។
យើងនឹងដោះស្រាយរឿងនេះឥឡូវនេះ ដោយធ្វើឱ្យណូដផ្ទាល់ខ្លួនផ្លាស់ទីតាមលំនាំមួយ។

ដើម្បីឱ្យណូដរបស់យើងធ្វើការងារបាន យើងនឹងត្រូវហៅមេតូដរបស់ Godot ។ មិនត្រឹមតែអនុគមន៍ GDExtension API ដូចដែលយើងបានធ្វើកន្លងមកប៉ុណ្ណោះទេ
ប៉ុន្តែជាមេតូដម៉ាស៊ីនហ្គេមពិតប្រាកដ ដូចដែលយើងធ្វើជាមួយការសរសេរស្គ្រីបដែរ។ ជាធម្មតា រឿងនេះត្រូវការការរៀបចំបន្ថែមមួយចំនួន។

ជាដំបូង ចូរយើងបន្ថែម :ref:`class_Vector2` ទៅក្នុងឯកសារ ``defs.h`` របស់យើង ដើម្បីឱ្យយើងអាចប្រើវានៅក្នុងមេតូដរបស់យើង៖

.. code-block:: c

    // The sizes can be obtained from the extension_api.json file.
    ...
    #ifdef REAL_T_IS_DOUBLE
    #define VECTOR2_SIZE 16
    #else
    #define VECTOR2_SIZE 8
    #endif

    ...

    // Types.

    ...

    typedef struct
    {
        uint8_t data[VECTOR2_SIZE];
    } Vector2;


និយមន័យ ``REAL_T_IS_DOUBLE`` គឺចាំបាច់លុះត្រាតែជំនាន់ Godot របស់អ្នកត្រូវបានស្ថាបនាដោយមានការគាំទ្រ double precision
ដែលមិនមែនជាតម្លៃលំនាំដើមនោះទេ។

ឥឡូវនេះ នៅក្នុងឯកសារ ``api.h`` យើងនឹងបន្ថែមអ្វីមួយចំនួនទៅក្នុង API structs រួមទាំង struct ថ្មីមួយសម្រាប់ផ្ទុកមេតូដម៉ាស៊ីនហ្គេមដែលត្រូវហៅ៖

.. code-block:: c

    extern struct Constructors
    {
        ...
        GDExtensionPtrConstructor vector2_constructor_x_y;
    } constructors;

    ...

    extern struct Methods
    {
        GDExtensionMethodBindPtr node2d_set_position;
    } methods;

    extern struct API
    {
        ...
        GDExtensionInterfaceClassdbGetMethodBind classdb_get_method_bind;
        GDExtensionInterfaceObjectMethodBindPtrcall object_method_bind_ptrcall;
    } api;


បន្ទាប់មកនៅក្នុងឯកសារ ``api.c`` យើងអាចទាញយក function pointers ពី Godot ៖

.. code-block::

    struct Methods methods;

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // Get helper functions first.
        ...
        GDExtensionInterfaceVariantGetPtrConstructor variant_get_ptr_constructor = (GDExtensionInterfaceVariantGetPtrConstructor)p_get_proc_address("variant_get_ptr_constructor");

        // API.
        ...
        api.classdb_get_method_bind = (GDExtensionInterfaceClassdbGetMethodBind)p_get_proc_address("classdb_get_method_bind");
        api.object_method_bind_ptrcall = (GDExtensionInterfaceObjectMethodBindPtrcall)p_get_proc_address("object_method_bind_ptrcall");

        // Constructors.
        ...
        constructors.vector2_constructor_x_y = variant_get_ptr_constructor(GDEXTENSION_VARIANT_TYPE_VECTOR2, 3); // See extension_api.json for indices.

        ...
    }


ផ្នែកដែលគួរឱ្យកត់សម្គាល់តែមួយគត់នៅទីនេះគឺ constructor នៃ ``Vector2`` ដែលយើងស្នើសុំលិបិក្រម (index) ``3`` ។
ដោយសារមាន constructors ច្រើនដែលមានប្រភេទ arguments ខុសៗគ្នា យើងត្រូវបញ្ជាក់ថាយើងចង់បានមួយណា។
ក្នុងករណីនេះ យើងកំពុងទាញយកមួយដែលទទួលលេខទសភាគពីរជាកូអរដោណេ ``x`` និង ``y`` ដូច្នេះទើបមានឈ្មោះបែបនេះ។
លិបិក្រមនេះអាចទាញយកបានពីឯកសារ ``extension_api.json`` ។ សូមចំណាំថាយើងក៏ត្រូវការអនុគមន៍ជំនួយក្នុងតំបន់ថ្មីមួយដើម្បីទាញយកវាផងដែរ។

សូមប្រយ័ត្នថាយើងមិនទាញយកអ្វីសម្រាប់ methods struct នៅទីនេះទេ។
នេះគឺដោយសារតែអនុគមន៍នេះត្រូវបានហៅលឿនពេកនៅក្នុងដំណើរការចាប់ផ្តើម ដូច្នេះថ្នាក់ទាំងឡាយមិនទាន់ត្រូវបានចុះឈ្មោះត្រឹមត្រូវនៅឡើយទេ។

ជំនួសមកវិញ យើងនឹងប្រើ initialization level callback ដើម្បីទាញយកពួកវានៅពេលដែលយើងកំពុងចុះឈ្មោះថ្នាក់ផ្ទាល់ខ្លួនរបស់យើង។
បន្ថែមកូដនេះទៅក្នុងឯកសារ ``init.c`` ៖

.. code-block:: c

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
        if (p_level != GDEXTENSION_INITIALIZATION_SCENE)
        {
            return;
        }

        // Get ClassDB methods here because the classes we need are all properly registered now.
        // See extension_api.json for hashes.
        StringName native_class_name;
        StringName method_name;

        constructors.string_name_new_with_latin1_chars(&native_class_name, "Node2D", false);
        constructors.string_name_new_with_latin1_chars(&method_name, "set_position", false);
        methods.node2d_set_position = api.classdb_get_method_bind(&native_class_name, &method_name, 743155724);
        destructors.string_name_destructor(&native_class_name);
        destructors.string_name_destructor(&method_name);

        ...
    }


នៅទីនេះ យើងបង្កើត ``StringName`` សម្រាប់ថ្នាក់ និងមេតូដដែលយើងចង់ទាញយក បន្ទាប់មកប្រើ GDExtension API
ដើម្បីទាញយក ``MethodBind`` របស់ពួកវា ដែលជាវត្ថុតំណាងឱ្យមេតូដដែលបានភ្ជាប់។
យើងទាញយកមេតូដ ``set_position`` ពី ``Node2D`` ព្រោះនោះជាកន្លែងដែលវាត្រូវបានចុះឈ្មោះ ទោះបីជាយើងនឹងប្រើវានៅក្នុង ``Sprite2D``
ដែលជាថ្នាក់ទាញយកមរតកក៏ដោយ។

លេខដែលមើលទៅហាក់ដូចជាចៃដន្យសម្រាប់ទាញយក bind តាមពិតគឺជា hash នៃហត្ថលេខារបស់មេតូដ (method signature) ។
នេះអនុញ្ញាតឱ្យ Godot ផ្គូផ្គងមេតូដដែលអ្នកកំពុងស្នើសុំ ទោះបីជានៅក្នុងជំនាន់ Godot នាពេលអនាគតហត្ថលេខានេះផ្លាស់ប្តូរក៏ដោយ
តាមរយៈការផ្តល់មេតូដឆបគ្នាដែលត្រូវនឹងអ្វីដែលអ្នកកំពុងស្នើសុំ។ នេះគឺជាប្រព័ន្ធមួយក្នុងចំណោមប្រព័ន្ធដែលអនុញ្ញាតឱ្យម៉ាស៊ីនហ្គេមផ្ទុកផ្នែកបន្ថែម
ដែលបង្កើតឡើងសម្រាប់ជំនាន់មុនៗ។ អ្នកអាចទទួលបានតម្លៃនៃ hash នេះពីឯកសារ ``extension_api.json`` ។

ជាមួយនឹងអ្វីៗទាំងអស់នោះ ទីបំផុតយើងអាចអនុវត្តមេតូដ ``_process()`` ផ្ទាល់ខ្លួនរបស់យើងនៅក្នុងឯកសារ ``gdexample.c`` ៖

.. code-block:: c

    ...

    #include <math.h>

    ...

    void gdexample_class_process(GDExample *self, double delta)
    {
        self->time_passed += self->speed * delta;

        Vector2 new_position;

        // Set up the arguments for the Vector2 constructor.
        double x = self->amplitude + (self->amplitude * sin(self->time_passed * 2.0));
        double y = self->amplitude + (self->amplitude * cos(self->time_passed * 1.5));
        GDExtensionConstTypePtr args[] = {&x, &y};
        // Call the Vector2 constructor.
        constructors.vector2_constructor_x_y(&new_position, args);

        // Set up the arguments for the set_position method.
        GDExtensionConstTypePtr args2[] = {&new_position};
        // Call the set_position method.
        api.object_method_bind_ptrcall(methods.node2d_set_position, self->object, args2, NULL);
    }


បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាពពេលវេលាដែលបានកន្លងផុតទៅដែលគុណនឹងលក្ខណសម្បត្តិ ``speed`` វាបង្កើតតម្លៃ ``x`` និង ``y``
ដោយផ្អែកលើវា ដែលត្រូវបានកែសម្រួលដោយលក្ខណសម្បត្តិ ``amplitude`` ផងដែរ។ នេះជាអ្វីដែលនឹងផ្តល់នូវឥទ្ធិពលលំនាំចលនា។
ឯកសារ header ``math.h`` គឺចាំបាច់សម្រាប់អនុគមន៍ ``sin()`` និង ``cos()`` ដែលប្រើនៅទីនេះ។

បន្ទាប់មក វារៀបចំ array នៃ arguments ដើម្បីបង្កើត ``Vector2`` តាមដោយការហៅ constructor ។
វារៀបចំ array នៃ arguments មួយទៀត ហើយប្រើវាដើម្បីហៅមេតូដ ``set_position()`` តាមរយៈ bind ដែលយើងទទួលបានពីមុន។

ដោយសារគ្មានអ្វីនៅទីនេះបែងចែកអង្គចងចាំទេ វាមិនចាំបាច់ធ្វើការសម្អាត (cleanup) ឡើយ។

ឥឡូវនេះ យើងអាចស្ថាបនាផ្នែកបន្ថែមម្តងទៀត ហើយបើក Godot ឡើងវិញ។ សូម្បីតែនៅក្នុង editor ក៏អ្នកនឹងឃើញ sprite ផ្ទាល់ខ្លួនកំពុងផ្លាស់ទីដែរ។

.. image:: img/gdextension_c_moving_sprite.gif


សាកល្បងផ្លាស់ប្តូរលក្ខណសម្បត្តិ **Speed** និង **Amplitude** ហើយមើលថាតើ sprite មានប្រតិកម្មយ៉ាងណា។

ការចុះឈ្មោះ និងការបញ្ចេញសញ្ញា (Registering and emitting a signal)
---------------------------------------------------------------------

ដើម្បីបញ្ចប់មេរៀននេះ ចូរយើងមើលពីរបៀបដែលអ្នកអាចចុះឈ្មោះសញ្ញាផ្ទាល់ខ្លួន (custom signal) ហើយបញ្ចេញ (emit) វានៅពេលសមស្រប។
ដូចដែលអ្នកប្រហែលជាបានទាយទុកមុន យើងនឹងត្រូវការ function pointers ពី API បន្ថែមទៀត និងអនុគមន៍ជំនួយបន្ថែមទៀត។

នៅក្នុងឯកសារ ``api.h`` យើងកំពុងបន្ថែមរបស់ពីរ។ មួយគឺជាអនុគមន៍ API ដើម្បីចុះឈ្មោះសញ្ញា មួយទៀតគឺជាអនុគមន៍ជំនួយដើម្បីរុំការភ្ជាប់សញ្ញា (signal binding) ។

.. code-block:: c

    extern struct API
    {
        ...
        GDExtensionInterfaceClassdbRegisterExtensionClassSignal classdb_register_extension_class_signal;
    } api;

    ...

    // Version for 1 argument.
    void bind_signal_1(
        const char *class_name,
        const char *signal_name,
        const char *arg1_name,
        GDExtensionVariantType arg1_type);


ក្នុងករណីនេះ យើងមានតែជំនាន់សម្រាប់ argument មួយប៉ុណ្ណោះ ព្រោះនោះជាអ្វីដែលយើងនឹងប្រើ។

ផ្លាស់ទីទៅឯកសារ ``api.c`` យើងអាចផ្ទុក function pointer ថ្មីនេះ និងអនុវត្តអនុគមន៍ជំនួយ៖

.. code-block:: c

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // API.
        ...
        api.classdb_register_extension_class_signal = (GDExtensionInterfaceClassdbRegisterExtensionClassSignal)p_get_proc_address("classdb_register_extension_class_signal");

        ...
    }

    void bind_signal_1(
        const char *class_name,
        const char *signal_name,
        const char *arg1_name,
        GDExtensionVariantType arg1_type)
    {
        StringName class_string_name;
        constructors.string_name_new_with_latin1_chars(&class_string_name, class_name, false);
        StringName signal_string_name;
        constructors.string_name_new_with_latin1_chars(&signal_string_name, signal_name, false);

        GDExtensionPropertyInfo args_info[] = {
            make_property(arg1_type, arg1_name),
        };

        api.classdb_register_extension_class_signal(class_library, &class_string_name, &signal_string_name, args_info, 1);

        // Destruct things.
        destructors.string_name_destructor(&class_string_name);
        destructors.string_name_destructor(&signal_string_name);
        destruct_property(&args_info[0]);
    }


អនុគមន៍នេះគឺស្រដៀងគ្នាខ្លាំងទៅនឹងអនុគមន៍សម្រាប់ភ្ជាប់មេតូដដែរ។ ភាពខុសគ្នាចម្បងគឺថាយើងមិនចាំបាច់បំពេញ struct ផ្សេងទៀតទេ
យើងគ្រាន់តែបញ្ជូនឈ្មោះដែលត្រូវការ និង array នៃ arguments ។ លេខ ``1`` នៅខាងចុងមានន័យថាចំនួន arguments ដែលសញ្ញាផ្តល់ជូន។

ជាមួយនឹងរឿងនេះ យើងអាចភ្ជាប់សញ្ញានៅក្នុង ``gdexample.c`` ៖

.. code-block:: c

    void gdexample_class_bind_methods()
    {
        ...
        bind_signal_1("GDExample", "position_changed", "new_position", GDEXTENSION_VARIANT_TYPE_VECTOR2);
    }


ដើម្បីបញ្ចេញសញ្ញា យើងត្រូវហៅមេតូដ :ref:`emit_signal() <class_Object_method_emit_signal>` នៅលើណូដផ្ទាល់ខ្លួនរបស់យើង។
ដោយសារនេះគឺជាអនុគមន៍ ``vararg`` (មានន័យថាវាទទួលយកចំនួន arguments ណាមួយក៏បាន) យើងមិនអាចប្រើ ``ptrcall`` បានទេ។
ដើម្បីធ្វើការហៅធម្មតា យើងត្រូវបង្កើត Variants ដែលទាមទារជំហានរៀបចំបន្ថែមមួយចំនួនទៀត។

ជាដំបូង នៅក្នុងឯកសារ ``defs.h`` យើងបង្កើតនិយមន័យសម្រាប់ Variant ៖

.. code-block:: c

    ...

    // The sizes can be obtained from the extension_api.json file.
    ...
    #ifdef REAL_T_IS_DOUBLE
    #define VARIANT_SIZE 40
    #define VECTOR2_SIZE 16
    #else
    #define VARIANT_SIZE 24
    #define VECTOR2_SIZE 8
    #endif

    ...

    // Types.

    ...

    typedef struct
    {
        uint8_t data[VARIANT_SIZE];
    } Variant;



ជាដំបូង យើងកំណត់ទំហំនៃ Variant រួមជាមួយនឹងទំហំនៃ Vector2 ដែលយើងបានបន្ថែមពីមុន។
បន្ទាប់មក យើងប្រើវាដើម្បីបង្កើត opaque struct ដែលគ្រប់គ្រាន់សម្រាប់ផ្ទុកទិន្នន័យ Variant ។
ម្តងទៀត យើងកំណត់ទំហំសម្រាប់ double precision builds ជាជម្រើសបម្រុង ព្រោះការស្ថាបនាផ្លូវការរបស់ Godot ប្រើប្រាស់ single precision ។

អនុគមន៍ ``emit_signal()`` នឹងត្រូវបានហៅជាមួយនឹង arguments ចំនួនពីរ។ ទីមួយគឺជាឈ្មោះនៃសញ្ញាដែលត្រូវបញ្ចេញ
ហើយទីពីរគឺជា argument ដែលយើងកំពុងបញ្ជូនទៅកាន់ការតភ្ជាប់សញ្ញា ដែលជា Vector2 ដូចដែលយើងបានប្រកាសនៅពេលភ្ជាប់វា។
ដូច្នេះ យើងនឹងបង្កើតអនុគមន៍ជំនួយមួយដែលអាចហៅ MethodBind ជាមួយនឹងប្រភេទទាំងនេះ។ ទោះបីជាវាត្រឡប់តម្លៃអ្វីមួយ (កូដកំហុស) ក៏ដោយ
យើងមិនចាំបាច់ដោះស្រាយវាទេ ដូច្នេះសម្រាប់ពេលនេះយើងគ្រាន់តែមិនអើពើនឹងវាប៉ុណ្ណោះ។

នៅក្នុង ``api.h`` យើងកំពុងបន្ថែមអ្វីមួយចំនួនទៅក្នុង structs ដែលមានស្រាប់ បូករួមទាំងអនុគមន៍ជំនួយថ្មីមួយសម្រាប់ការហៅ៖

.. code-block:: c

    extern struct Constructors
    {
        ...
        GDExtensionVariantFromTypeConstructorFunc variant_from_string_name_constructor;
        GDExtensionVariantFromTypeConstructorFunc variant_from_vector2_constructor;
    } constructors;

    extern struct Destructors
    {
        ..
        GDExtensionInterfaceVariantDestroy variant_destroy;
    } destructors;

    ...

    extern struct Methods
    {
        ...
        GDExtensionMethodBindPtr object_emit_signal;
    } methods;

    extern struct API
    {
        ...
        GDExtensionInterfaceObjectMethodBindCall object_method_bind_call;
    } api;

    ...

    // Helper to call with Variant arguments.
    void call_2_args_stringname_vector2_no_ret_variant(
        GDExtensionMethodBindPtr p_method_bind,
        GDExtensionObjectPtr p_instance,
        const GDExtensionTypePtr p_arg1,
        const GDExtensionTypePtr p_arg2);


ឥឡូវនេះ ចូរយើងប្តូរទៅឯកសារ ``api.c`` ដើម្បីផ្ទុក function pointers ថ្មីទាំងនេះ និងអនុវត្តអនុគមន៍ជំនួយ៖

.. code-block:: c

    void load_api(GDExtensionInterfaceGetProcAddress p_get_proc_address)
    {
        // API.
        ...
        api.object_method_bind_call = (GDExtensionInterfaceObjectMethodBindCall)p_get_proc_address("object_method_bind_call");

        // Constructors.
        ...
        constructors.variant_from_string_name_constructor = api.get_variant_from_type_constructor(GDEXTENSION_VARIANT_TYPE_STRING_NAME);
        constructors.variant_from_vector2_constructor = api.get_variant_from_type_constructor(GDEXTENSION_VARIANT_TYPE_VECTOR2);

        // Destructors.
        ...
        destructors.variant_destroy = (GDExtensionInterfaceVariantDestroy)p_get_proc_address("variant_destroy");

        ...
    }

    ...

    void call_2_args_stringname_vector2_no_ret_variant(GDExtensionMethodBindPtr p_method_bind, GDExtensionObjectPtr p_instance, const GDExtensionTypePtr p_arg1, const GDExtensionTypePtr p_arg2)
    {
        // Set up the arguments for the call.
        Variant arg1;
        constructors.variant_from_string_name_constructor(&arg1, p_arg1);
        Variant arg2;
        constructors.variant_from_vector2_constructor(&arg2, p_arg2);
        GDExtensionConstVariantPtr args[] = {&arg1, &arg2};

        // Add dummy return value storage.
        Variant ret;

        // Call the function.
        api.object_method_bind_call(p_method_bind, p_instance, args, 2, &ret, NULL);

        // Destroy the arguments.
        destructors.variant_destroy(&arg1);
        destructors.variant_destroy(&arg2);
        destructors.variant_destroy(&ret);
    }


អនុគមន៍ជំនួយនេះមានកូដដដែលៗមួយចំនួន ប៉ុន្តែមានភាពត្រង់ទៅត្រង់មក។ វារៀបចំ arguments ទាំងពីរនៅខាងក្នុង Variants ដែលបានបែងចែកលើ stack
បន្ទាប់មកបង្កើត array មួយដែលមាន pointers ទៅកាន់ពួកវា។ វាក៏រៀបចំ Variant មួយទៀតដើម្បីរក្សាទុកតម្លៃត្រឡប់
ដែលយើងមិនចាំបាច់ construct វាទេ ព្រោះការហៅរំពឹងថាវាមិនទាន់បានកំណត់តម្លៃដំបូង (uninitialized) ។

បន្ទាប់មក វាហៅ MethodBind ពិតប្រាកដដោយប្រើ instance ដែលយើងបានផ្តល់ឱ្យ និង arguments ។
``NULL`` នៅខាងចុងគឺជា pointer ទៅកាន់ struct ``GDExtensionCallError`` ។ នេះអាចត្រូវបានប្រើដើម្បីដោះស្រាយកំហុសដែលអាចកើតមាននៅពេលហៅអនុគមន៍
(ដូចជា arguments ខុសជាដើម) ។ ដើម្បីភាពសាមញ្ញ យើងនឹងមិនដោះស្រាយរឿងនោះនៅទីនេះទេ។

នៅចុងបញ្ចប់ យើងត្រូវបំផ្លាញ Variants ដែលយើងបានបង្កើត។ ទោះបីជាតាមបច្ចេកទេស Vector2 មិនតម្រូវឱ្យបំផ្លាញក៏ដោយ
វាកាន់តែច្បាស់លាស់ក្នុងការសម្អាតអ្វីៗគ្រប់យ៉ាង។

យើងក៏ត្រូវផ្ទុក MethodBind ផងដែរ ដែលយើងនឹងធ្វើនៅក្នុងឯកសារ ``init.c`` នៅខាងក្រោយការផ្ទុកសម្រាប់មេតូដ ``set_position`` ដែលយើងបានធ្វើពីមុន៖

.. code-block:: c

    void initialize_gdexample_module(void *p_userdata, GDExtensionInitializationLevel p_level)
    {
        ...

        constructors.string_name_new_with_latin1_chars(&native_class_name, "Object", false);
        constructors.string_name_new_with_latin1_chars(&method_name, "emit_signal", false);
        methods.object_emit_signal = api.classdb_get_method_bind(&native_class_name, &method_name, 4047867050);
        destructors.string_name_destructor(&native_class_name);
        destructors.string_name_destructor(&method_name);

        // Register class.
        ...
    }


សូមចំណាំថាយើងប្រើប្រាស់អថេរ ``native_class_name`` និង ``method_name`` ឡើងវិញនៅទីនេះ ដូច្នេះយើងមិនចាំបាច់ប្រកាសអថេរថ្មីទេ។

ឥឡូវនេះ ចូលទៅកាន់ឯកសារ ``gdexample.h`` ដែលយើងនឹងបន្ថែមវាលពីរ៖

.. code-block:: c

    typedef struct
    {
        // Private properties.
        ..
        double time_emit;
        ..
        // Metadata.
        StringName position_changed; // For signal.
    } GDExample;


វាលទីមួយនឹងរក្សាទុកពេលវេលាដែលបានកន្លងផុតទៅចាប់តាំងពីសញ្ញាចុងក្រោយត្រូវបានបញ្ចេញ ព្រោះយើងនឹងធ្វើដូច្នេះតាមចន្លោះពេលទៀងទាត់។
វាលមួយទៀតគ្រាន់តែសម្រាប់ cache ឈ្មោះសញ្ញា ដើម្បីកុំឱ្យយើងត្រូវបង្កើត StringName ថ្មីរៀងរាល់ពេល។

នៅក្នុងឯកសារកូដប្រភព ``gdexample.c`` យើងអាចកែប្រែ constructor និង destructor ដើម្បីដោះស្រាយជាមួយវាលថ្មីទាំងនេះ៖

.. code-block:: c

    void gdexample_class_constructor(GDExample *self)
    {
        ...
        self->time_emit = 0.0;

        // Construct the StringName for the signal.
        constructors.string_name_new_with_latin1_chars(&self->position_changed, "position_changed", false);
    }

    void gdexample_class_destructor(GDExample *self)
    {
        // Destruct the StringName for the signal.
        destructors.string_name_destructor(&self->position_changed);
    }


វាសំខាន់ណាស់ក្នុងការបំផ្លាញ StringName ដើម្បីជៀសវាងការលេចធ្លាយអង្គចងចាំ។

ឥឡូវនេះ យើងអាចបន្ថែមទៅក្នុងអនុគមន៍ ``gdexample_class_process()`` ដើម្បីបញ្ចេញសញ្ញាពិតប្រាកដ៖

.. code-block:: c

    void gdexample_class_process(GDExample *self, double delta)
    {
        ...

        self->time_emit += delta;
        if (self->time_emit >= 1.0)
        {
            // Call the emit_signal method.
            call_2_args_stringname_vector2_no_ret_variant(methods.object_emit_signal, self->object, &self->position_changed, &new_position);
            self->time_emit = 0.0;
        }
    }


វាធ្វើបច្ចុប្បន្នភាពពេលវេលាដែលបានកន្លងផុតទៅសម្រាប់ការបញ្ចេញសញ្ញា ហើយប្រសិនបើវាលើសពីមួយវិនាទី
វាហៅអនុគមន៍ ``emit_signal()`` នៅលើ instance បច្ចុប្បន្ន ដោយបញ្ជូនឈ្មោះសញ្ញា និងទីតាំងថ្មីជា arguments ។

ឥឡូវនេះ យើងបានបញ្ចប់ C GDExtension របស់យើងហើយ។ ស្ថាបនាវាម្តងទៀត ហើយបើកគម្រោង Godot ឡើងវិញនៅក្នុង editor ។

នៅក្នុងទំព័រឯកសារសម្រាប់ ``GDExample`` អ្នកអាចឃើញសញ្ញាថ្មីដែលយើងបានភ្ជាប់៖

.. image:: img/gdextension_c_signal_doc.webp


ដើម្បីពិនិត្យមើលថាវាដំណើរការ ចូរយើងបន្ថែមស្គ្រីបតូចមួយទៅកាន់ណូដមេ (root node) ដែលជាមេនៃណូដផ្ទាល់ខ្លួនរបស់យើង
ដែលបោះពុម្ពទីតាំងទៅកាន់ output រៀងរាល់ពេលដែលវាទទួលបានសញ្ញា៖

.. code-block:: gdscript

    extends Node2D

    func _ready():
        $GDExample.position_changed.connect(on_position_changed)

    func on_position_changed(new_position):
        prints("New position:", new_position)


ដំណើរការគម្រោង ហើយអ្នកអាចសង្កេតមើលតម្លៃដែលកំពុងត្រូវបានបោះពុម្ពនៅក្នុងផ្ទាំង Output នៅក្នុង editor ៖

.. image:: img/gdextension_c_signal_print.webp


សេចក្តីសន្និដ្ឋាន
---------------------

មេរៀននេះបង្ហាញពីផ្នែកបន្ថែមមូលដ្ឋានមួយជាមួយនឹងមេតូដ លក្ខណសម្បត្តិ និងសញ្ញាផ្ទាល់ខ្លួន។
ទោះបីជាវាត្រូវការកូដដដែលៗច្រើនគួរសមក៏ដោយ វាអាចពង្រីកបានល្អតាមរយៈការបង្កើតអនុគមន៍ជំនួយដើម្បីដោះស្រាយកិច្ចការដែលគួរឱ្យធុញទ្រាន់។

នេះគួរតែជាមូលដ្ឋានដ៏ល្អមួយដើម្បីយល់អំពី GDExtension API និងជាចំណុចចាប់ផ្តើមដើម្បីបង្កើត custom binding generators ។
តាមពិតទៅ វាអាចទៅរួចក្នុងការបង្កើត bindings សម្រាប់ភាសា C ដោយប្រើ generator ប្រភេទនេះ
ដែលធ្វើឱ្យការសរសេរកូដពិតប្រាកដមើលទៅដូចឯកសារ ``gdexample.c`` នៅក្នុងឧទាហរណ៍នេះ ដែលមានភាពត្រង់ទៅត្រង់មក និងមិនសូវវែងឆ្ងាយ។

ប្រសិនបើអ្នកចង់បង្កើតផ្នែកបន្ថែមពិតប្រាកដ វាត្រូវបានណែនាំឱ្យប្រើ C++ bindings ជំនួសវិញ
ព្រោះវាជួយកាត់បន្ថយកូដដដែលៗទាំងអស់ចេញពីកូដរបស់អ្នក។ សូមពិនិត្យមើល
:ref:`ឯកសារ godot-cpp <doc_godot_cpp>` ដើម្បីមើលពីរបៀបដែលអ្នកអាចធ្វើរឿងនេះបាន។
