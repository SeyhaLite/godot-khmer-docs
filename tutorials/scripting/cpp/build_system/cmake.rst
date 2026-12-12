.. _doc_godot_cpp_build_system_cmake:

ប្រព័ន្ធស្ថាបនាបន្ទាប់បន្សំ៖ ការធ្វើការជាមួយ CMake
==================================================

.. seealso::

    ទំព័រនេះចងក្រងឯកសារអំពីរបៀប compile godot-cpp។ ប្រសិនបើអ្នកកំពុងស្វែងរករបៀប compile
    Godot ជំនួសវិញ សូមមើល :ref:`doc_introduction_to_the_buildsystem`។

ក្រៅពីប្រព័ន្ធស្ថាបនាដែលមានមូលដ្ឋានលើ SCons_ godot-cpp ក៏ផ្តល់ឯកសារ CMakeLists.txt_
ដើម្បីគាំទ្រអ្នកប្រើប្រាស់ដែលចូលចិត្តប្រើ CMake_ ជាជាង SCons សម្រាប់ប្រព័ន្ធស្ថាបនារបស់ពួកគេ។

ខណៈពេលដែលត្រូវបានគាំទ្រយ៉ាងសកម្ម ប្រព័ន្ធ CMake ត្រូវបានចាត់ទុកថាជាជម្រើសបន្ទាប់បន្សំបន្ទាប់ពី
ប្រព័ន្ធស្ថាបនា SCons។ នេះមានន័យថាវាអាចខ្វះមុខងារមួយចំនួនដែលមានសម្រាប់គម្រោងដែលប្រើ SCons។

.. _CMakeLists.txt: https://github.com/godotengine/godot-cpp/blob/master/CMakeLists.txt
.. _CMake: http://cmake.org
.. _Scons: http://scons.org

សេចក្តីផ្តើម
------------

ការ compile godot-cpp ដោយឯករាជ្យពីគម្រោង extension គឺសំខាន់សម្រាប់
អ្នកអភិវឌ្ឍន៍ godot-cpp, package maintainers និង CI/CD។

ឧទាហរណ៍អំពីរបៀបប្រើ CMake ដើម្បីប្រើប្រាស់បណ្ណាល័យ godot-cpp ជាផ្នែកមួយនៃគម្រោង extension៖

* `godot-cpp-template <https://github.com/godotengine/godot-cpp-template/>`__
* `godot_roguelite <https://github.com/vorlac/godot-roguelite/>`__
* `godot-orchestrator <https://github.com/CraterCrash/godot-orchestrator/>`__

ឧទាហរណ៍សម្រាប់ការកំណត់រចនាសម្ព័ន្ធ godot-cpp ត្រូវបានរាយនៅផ្នែកខាងក្រោមនៃទំព័រ
ដែលភាគច្រើនអាចជួយក្នុងការកំណត់រចនាសម្ព័ន្ធគម្រោងរបស់អ្នក។

``Debug`` របស់ CMake ទល់នឹង ``template_debug`` របស់ Godot
----------------------------------------------------------

អ្វីមួយដែលបានលេចឡើងក្នុងអំឡុងពេលពិភាក្សាជាច្រើន គឺការច្រឡំគ្នារវាង
ការ compile កូដប្រភព C++ ជាមួយនឹង debug symbols ដែលបានបើក និងការ compile
Godot extension ជាមួយនឹងមុខងារ debug ដែលបានបើក។ គោលគំនិតទាំងពីរនេះមិនដាច់ចេញពីគ្នាទាំងស្រុងនោះទេ។

មុខងារ Debug (Debug Features)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បើកដំណើរការ pre-processor definition ដើម្បី compile កូដដោយជ្រើសរើស ដើម្បីជួយអ្នកប្រើប្រាស់នៃ
Godot extension ជាមួយគម្រោងផ្ទាល់ខ្លួនរបស់ពួកគេ។

មុខងារ Debug ត្រូវបានបើកនៅក្នុង ``editor`` និង ``template_debug`` builds ដែលអាច
ត្រូវបានបញ្ជាក់ក្នុងអំឡុងពេល configure phase ដូចតទៅ៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -DGODOTCPP_TARGET=<target choice>

Debug
~~~~~

កំណត់ compiler flags ដើម្បីឱ្យ debug symbols ត្រូវបានបង្កើតឡើង ដើម្បីជួយអ្នកអភិវឌ្ឍន៍ godot extension
បំបាត់កំហុស (debug) extension របស់ពួកគេ។

``Debug`` គឺជាប្រភេទ build លំនាំដើមសម្រាប់គម្រោង CMake ហើយវិធីជ្រើសរើសប្រភេទផ្សេងទៀត
គឺអាស្រ័យលើ generator ដែលបានប្រើ៖

* សម្រាប់ single configuration generators សូមបន្ថែម ``-DCMAKE_BUILD_TYPE=<type>`` ទៅក្នុង
  ពាក្យបញ្ជា configure។
* សម្រាប់ multi-config generators សូមបន្ថែម ``--config <type>`` ទៅក្នុងពាក្យបញ្ជា build។

ដែល ``<type>`` គឺជា ``Debug``, ``Release``, ``RelWithDebInfo`` ឬ ``MinSizeRel``។

ភាពខុសគ្នាពី SCons (SCons Deviations)
--------------------------------------

មិនមែនកូដទាំងអស់ពីប្រព័ន្ធ SCons អាចត្រូវបានតំណាងយ៉ាងល្អឥតខ្ចោះនៅក្នុង CMake នោះទេ
ខាងក្រោមនេះគឺជាភាពខុសគ្នាគួរឱ្យកត់សម្គាល់៖

- ``debug_symbols``

    លែងជាជម្រើសច្បាស់លាស់ទៀតហើយ ហើយត្រូវបានបើកនៅពេលប្រើការកំណត់រចនាសម្ព័ន្ធ build របស់ CMake គឺ
    ``Debug``, ``RelWithDebInfo``។

- ``dev_build``

    មិនកំណត់ ``NDEBUG`` នៅពេលបិទទេ ``NDEBUG`` ត្រូវបានកំណត់នៅពេលប្រើ
    ការកំណត់រចនាសម្ព័ន្ធ build របស់ CMake គឺ ``Release``, ``MinSizeRel``។

- ``arch``

    CMake កំណត់ស្ថាបត្យកម្មតាមរយៈ toolchain files ចំណែក macOS universal ត្រូវបាន
    គ្រប់គ្រងតាមរយៈ ``CMAKE_OSX_ARCHITECTURES`` property ដែលត្រូវបានចម្លងទៅ
    targets នៅពេលពួកវាត្រូវបានកំណត់។

- ``debug_crt``

    CMake គ្រប់គ្រងការភ្ជាប់ទៅកាន់ Windows runtime libraries ដោយចម្លងតម្លៃនៃ
    ``CMAKE_MSVC_RUNTIME_LIBRARIES`` ទៅកាន់ targets នៅពេលពួកវាត្រូវបានកំណត់។ godot-cpp
    នឹងកំណត់អថេរនេះ ប្រសិនបើវាមិនទាន់ត្រូវបានកំណត់។ ដូច្នេះ សូមបញ្ចូលវាមុន dependencies ផ្សេងទៀត
    ដើម្បីឱ្យតម្លៃនេះបញ្ជូនបន្តទៅទូទាំងគម្រោង។

លើសពីនេះ :ref:`ប្រព័ន្ធ hook <doc_godot_cpp_modifying_generated_files>` ដំណើរការ
ខុសគ្នាបន្តិចជាមួយ CMake៖

* Subclass របស់អ្នកត្រូវតែមានឈ្មោះថា ``CustomBindingGeneratorHooks``។
* បញ្ជូន filepath នៃឯកសារ python ដែលមានផ្ទុក subclass របស់អ្នកជាមួយជម្រើស ``GODOTCPP_BINDING_HOOK_FILE`` ទៅកាន់ CMake។

ការណែនាំជាជំហានមូលដ្ឋាន
-----------------------

Clone ឃ្លាំង git
~~~~~~~~~~~~~~~~

.. code-block:: shell

    git clone https://github.com/godotengine/godot-cpp.git
    Cloning into 'godot-cpp'...
    ...

កំណត់រចនាសម្ព័ន្ធ build
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -G Ninja

- ``-S`` បញ្ជាក់ថតប្រភព (source directory) ជា ``godot-cpp``
- ``-B`` បញ្ជាក់ថតស្ថាបនា (build directory) ជា ``cmake-build``
- ``-G`` បញ្ជាក់ Generator ជា ``Ninja``

ថតប្រភពនៅក្នុងឧទាហរណ៍នេះគឺជា source root សម្រាប់ godot-cpp ដែលទើបនឹង clone ថ្មីៗ។
CMake ក៏នឹងបកស្រាយផ្លូវដំបូងនៅក្នុងពាក្យបញ្ជាជា source path ផងដែរ ឬប្រសិនបើ build path ដែលមានស្រាប់
ត្រូវបានបញ្ជាក់ វានឹងទាញយក source path ពី build cache។

ពាក្យបញ្ជាទាំងបីខាងក្រោមនេះគឺមានន័យដូចគ្នា៖

.. code-block:: shell

    # Current working directory is the godot-cpp source root.
    cmake . -B build-dir

    # Current working directory is an empty godot-cpp/build-dir.
    cmake ../

    # Current working directory is an existing build path.
    cmake .

ថត build ត្រូវបានបញ្ជាក់ដើម្បីកុំឱ្យឯកសារដែលបានបង្កើតមករញ៉េរញ៉ៃនៅក្នុង
source tree ជាមួយនឹង build artifacts។

CMake មិន build កូដដោយផ្ទាល់ទេ វាបង្កើតឯកសារដែលឧបករណ៍ build ប្រើប្រាស់
ក្នុងករណីនេះ ``Ninja`` generator បង្កើតឯកសារ build របស់ Ninja_។

ដើម្បីមើលបញ្ជី generators សូមដំណើរការ ``cmake --help``។

.. _Ninja: https://ninja-build.org/

ជម្រើស Build (Build Options)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីរាយជម្រើសដែលមាន សូមប្រើ command flags ``-L[AH]``។ ``A`` គឺសម្រាប់
advanced និង ``H`` គឺសម្រាប់ help strings៖

.. code-block:: shell

    cmake -S godot-cpp -LH

ជម្រើសត្រូវបានបញ្ជាក់នៅលើ command line នៅពេលកំណត់រចនាសម្ព័ន្ធ ឧទាហរណ៍៖

.. code-block:: shell

    cmake -S godot-cpp -DGODOTCPP_USE_HOT_RELOAD:BOOL=ON \
        -DGODOTCPP_PRECISION:STRING=double \
        -DCMAKE_BUILD_TYPE:STRING=Debug

សូមមើល setting-build-variables_ និង build-configurations_ សម្រាប់ព័ត៌មានបន្ថែម។

.. _setting-build-variables: https://cmake.org/cmake/help/latest/guide/user-interaction/index.html#setting-build-variables
.. _build-configurations: https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html#build-configurations

បញ្ជីជម្រើសមិនទាន់ពេញលេញ៖
^^^^^^^^^^^^^^^^^^^^^^^^^^^


.. marked as glsl to highlight comments
.. code-block:: glsl

    // Path to a custom GDExtension API JSON file.
    // (takes precedence over GODOTCPP_GDEXTENSION_DIR)
    // ( /path/to/custom_api_file )
    GODOTCPP_CUSTOM_API_FILE:FILEPATH=

    // Force disabling exception handling code. (ON|OFF)
    GODOTCPP_DISABLE_EXCEPTIONS:BOOL=ON

    // Path to a custom directory containing the GDExtension interface
    // header and API JSON file. ( /path/to/gdextension_dir )
    GODOTCPP_GDEXTENSION_DIR:PATH=gdextension

    // Set the floating-point precision level. (single|double)
    GODOTCPP_PRECISION:STRING=single

    // Enable the extra accounting required to support hot reload. (ON|OFF)
    GODOTCPP_USE_HOT_RELOAD:BOOL=

    // Use the binding generator's hook system to modify generated files.
    // ( /path/to/custom_generator_file.py)
    GODOTCPP_BINDING_HOOK_FILE:FILEPATH=

ការ Compile (Compiling)
~~~~~~~~~~~~~~~~~~~~~~~

ប្រាប់ CMake ឱ្យហៅប្រព័ន្ធស្ថាបនាដែលវាបានបង្កើតនៅក្នុងថតដែលបានបញ្ជាក់។
Target លំនាំដើមគឺ ``template_debug`` ហើយការកំណត់រចនាសម្ព័ន្ធ build លំនាំដើមគឺ Debug។

.. code-block:: shell

    cmake --build cmake-build

ឧទាហរណ៍
--------

ឧទាហរណ៍ទាំងនេះ ខណៈដែលមានបំណងសម្រាប់អ្នកអភិវឌ្ឍន៍ godot-cpp, package maintainers
និង CI/CD អាចជួយអ្នកកំណត់រចនាសម្ព័ន្ធគម្រោង extension ផ្ទាល់ខ្លួនរបស់អ្នក។

ឧទាហរណ៍ជាក់ស្តែងសម្រាប់របៀបប្រើប្រាស់បណ្ណាល័យ godot-cpp ជាផ្នែកមួយនៃគម្រោង extension
ត្រូវបានរាយនៅក្នុង `សេចក្តីផ្តើម`_។

ការបើកការធ្វើតេស្តរួមបញ្ចូល (Enabling Integration Testing)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Testing target ``godot-cpp-test`` ត្រូវបានការពារដោយ ``GODOTCPP_ENABLE_TESTING``
ដែលត្រូវបានបិទតាមលំនាំដើម។

ដើម្បីកំណត់រចនាសម្ព័ន្ធ និង build គម្រោង godot-cpp ដើម្បីបើក integration testing targets
ពាក្យបញ្ជានឹងមានរូបរាងដូចខាងក្រោម៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -DGODOTCPP_ENABLE_TESTING=YES
    cmake --build cmake-build --target godot-cpp-test

Windows និង MSVC - Release
~~~~~~~~~~~~~~~~~~~~~~~~~~

ដរាបណា CMake ត្រូវបានដំឡើងពីទំព័រ `CMake Downloads`_ និងស្ថិតនៅក្នុង PATH
ហើយ Microsoft Visual Studio ត្រូវបានដំឡើងជាមួយនឹងការគាំទ្រ C++ នោះ CMake នឹងរកឃើញ
MSVC compiler។

សូមចំណាំថា Visual Studio គឺជា Multi-Config Generator ដូច្នេះការកំណត់រចនាសម្ព័ន្ធ build
ចាំបាច់ត្រូវបញ្ជាក់នៅពេល build ឧទាហរណ៍ ``--config Release``។

.. _CMake downloads: https://cmake.org/download/

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -DGODOTCPP_ENABLE_TESTING=YES
    cmake --build cmake-build -t godot-cpp-test --config Release

MSys2/clang64, "Ninja" - Debug
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សន្មតថា ``ming-w64-clang-x86_64``-toolchain ត្រូវបានដំឡើង។

សូមចំណាំថា Ninja គឺជា Single-Config Generator ដូច្នេះប្រភេទ build ចាំបាច់ត្រូវ
បញ្ជាក់នៅពេលកំណត់រចនាសម្ព័ន្ធ។

ការប្រើប្រាស់ ``msys2/clang64`` shell៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -G"Ninja" \
        -DGODOTCPP_ENABLE_TESTING=YES -DCMAKE_BUILD_TYPE=Release
    cmake --build cmake-build -t godot-cpp-test

MSys2/clang64, "Ninja Multi-Config" - dev_build, Debug Symbols
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

សន្មតថា ``ming-w64-clang-x86_64``-toolchain ត្រូវបានដំឡើង។

លើកនេះយើងកំពុងជ្រើសរើស 'Ninja Multi-Config' generator ដូច្នេះប្រភេទ build
ត្រូវបានបញ្ជាក់នៅពេល build។

ការប្រើប្រាស់ ``msys2/clang64`` shell៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build -G"Ninja Multi-Config" \
        -DGODOTCPP_ENABLE_TESTING=YES -DGODOTCPP_DEV_BUILD:BOOL=ON
    cmake --build cmake-build -t godot-cpp-test --config Debug

Emscripten សម្រាប់វេទិកា web
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

វិធីនេះត្រូវបានសាកល្បងតែលើ Windows ប៉ុណ្ណោះរហូតមកដល់ពេលនេះ។ អ្នកអាចប្រើលំហូរការងារគំរូនេះ៖

- Clone និងដំឡើងឧបករណ៍ Emscripten ចុងក្រោយបំផុតទៅ ``c:\emsdk``។
- ប្រើ ``C:\emsdk\emsdk.ps1 activate latest`` ដើម្បីបើកដំណើរការបរិស្ថានពី
  powershell នៅក្នុង shell បច្ចុប្បន្ន។
- ឧបករណ៍ ``emcmake.bat`` បន្ថែម emscripten toolchain ទៅក្នុងពាក្យបញ្ជា CMake។
  វាក៏អាចត្រូវបានបន្ថែមដោយដៃផងដែរ;
  ទីតាំងត្រូវបានរាយនៅខាងក្នុងឯកសារ ``emcmake.bat``

.. code-block:: powershell

    C:\emsdk\emsdk.ps1 activate latest
    emcmake.bat cmake -S godot-cpp -B cmake-build-web -DCMAKE_BUILD_TYPE=Release
    cmake --build cmake-build-web

Android Cross Compile ពី Windows
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

មានផ្លូវពីរដាច់ដោយឡែកពីគ្នាដែលអ្នកអាចជ្រើសរើសនៅពេលកំណត់រចនាសម្ព័ន្ធសម្រាប់ android។

ប្រើអថេរ ``CMAKE_ANDROID_*`` ដែលបានបញ្ជាក់នៅលើ command line ឬនៅក្នុង
toolchain file ផ្ទាល់ខ្លួនរបស់អ្នក ដូចដែលបានរាយនៅក្នុងឯកសារ cmake-toolchains_។

.. _cmake-toolchains: https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html#cross-compiling-for-android-with-the-ndk

ឬប្រើ toolchain និង scripts ដែលផ្តល់ដោយ Android SDK ហើយធ្វើការផ្លាស់ប្តូរ
ដោយប្រើអថេរ ``ANDROID_*`` ដែលបានរាយនៅទីនោះ។ ដែល ``<version>`` គឺជាកំណែ NDK
ណាមួយដែលអ្នកបានដំឡើង (បានសាកល្បងជាមួយ `28.1.13356709`) ហើយ ``<platform>``
គឺសម្រាប់ Android sdk platform (បានសាកល្បងជាមួយ ``android-29``)។

.. warning::

    website_ របស់ Android SDK បញ្ជាក់យ៉ាងច្បាស់ថាពួកគេមិនគាំទ្រការប្រើប្រាស់
    វិធីសាស្ត្រដែលមានស្រាប់របស់ CMake ទេ ហើយណែនាំឱ្យអ្នកប្រកាន់ខ្ជាប់នូវ toolchain
    files របស់ពួកគេ។

    .. _website: https://developer.android.com/ndk/guides/cmake

ការប្រើប្រាស់ toolchain file ផ្ទាល់ខ្លួនរបស់អ្នក
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ដូចដែលបានពិពណ៌នានៅក្នុងឯកសារ CMake៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build --toolchain my_toolchain.cmake
    cmake --build cmake-build -t template_release

ការធ្វើដូចគ្នានេះដោយគ្រាន់តែប្រើ command line៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build \
        -DCMAKE_SYSTEM_NAME=Android \
        -DCMAKE_SYSTEM_VERSION=<platform> \
        -DCMAKE_ANDROID_ARCH_ABI=<arch> \
        -DCMAKE_ANDROID_NDK=/path/to/android-ndk
    cmake --build cmake-build

ការប្រើប្រាស់ Android SDK toolchain file
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

វិធីនេះកំណត់លំនាំដើមទៅកំណែដែលគាំទ្រអប្បបរមា និង armv7-a៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build \
        --toolchain $ANDROID_HOME/ndk/<version>/build/cmake/android.toolchain.cmake
    cmake --build cmake-build

ការបញ្ជាក់ Android platform និង ABI៖

.. code-block:: shell

    cmake -S godot-cpp -B cmake-build \
        --toolchain $ANDROID_HOME/ndk/<version>/build/cmake/android.toolchain.cmake \
        -DANDROID_PLATFORM:STRING=android-29 \
        -DANDROID_ABI:STRING=armeabi-v7a
    cmake --build cmake-build
