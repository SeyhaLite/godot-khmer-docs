.. _doc_profiler_tracy:

Tracy
=====

.. seealso:: សូមមើល :ref:`ការណែនាំអំពី tracing profiler <doc_tracing_profilers>` សម្រាប់ព័ត៌មានបន្ថែម។

`Tracy <https://github.com/wolfpld/tracy>`__ គឺជាកម្មវិធីវិភាគដំណើរការប្រភពបើកចំហដែលដំណើរការលើវេទិកាជាច្រើន
រួមមាន Windows, Linux, និង macOS។ ខណៈពេលដែលវាជា tracing profiler ជាចម្បង
វាក៏អាចយកគំរូទិន្នន័យជាទៀងទាត់ដូចជា
:ref:`sampling profiler <doc_sampling_profilers>` ផងដែរ ដែលផ្តល់នូវអត្ថប្រយោជន៍មួយចំនួន
នៃវិធីសាស្ត្រទាំងពីរ។

បង្កើត Godot ជាមួយការគាំទ្រ Tracy
----------------------------------

ដំបូង ក្លូនកំណែចុងក្រោយបំផុតនៃកូដប្រភព Tracy ("0.13.0" នៅពេល
សរសេរឯកសារនេះ) ដោយប្រើ Git៖

.. code-block:: shell

    git clone -b v0.13.0 --single-branch https://github.com/wolfpld/tracy.git

វានឹងបង្កើតថត ``tracy`` - អ្នកអាចដាក់វានៅកន្លែងណាក៏បាន។

បន្ទាប់មក បង្កើតគំរូ release សម្រាប់ប្រព័ន្ធប្រតិបត្តិការរបស់អ្នកដោយប្រើ ``scons`` ប៉ុន្តែបន្ថែម
អាគុយម៉ង់ ``profiler=tracy profiler_path=path/to/tracy`` ជាមួយផ្លូវពិតប្រាកដ
ទៅកាន់ថត ``tracy`` ក៏ដូចជា ``debug_symbols=yes`` ដើម្បីអនុញ្ញាតឱ្យមុខងារ
sampling របស់ Tracy ដំណើរការ។

.. note::

    អ្នកមិនចាំបាច់បង្កើតគំរូ release ទេ អ្នកក៏អាចបង្កើតគំរូ debug
    ឬសូម្បីតែកម្មវិធីកែសម្រួលផងដែរ។ ទោះជាយ៉ាងណាក៏ដោយ ជាទូទៅវាត្រូវបានណែនាំឱ្យ
    វិភាគដំណើរការគំរូ release ព្រោះនោះគឺជាកំណែដែលអ្នកលេងរបស់អ្នកនឹង
    ប្រើប្រាស់ ហើយវានឹងដំណើរការខុសពីប្រភេទនៃការបង្កើតផ្សេងទៀត។

ឧទាហរណ៍ ដើម្បីបង្កើតគំរូ release សម្រាប់ Windows៖

.. code-block:: shell

    scons platform=windows target=template_release debug_symbols=yes profiler=tracy profiler_path=path/to/tracy

ទទួលយក "server" របស់ Tracy
----------------------------

នៅក្នុងវាក្យសព្ទរបស់ Tracy កម្មវិធីដែលអ្នកកំពុងវិភាគដំណើរការគឺជា "client" ហើយ
កម្មវិធីដែលទទួលទិន្នន័យគឺជា "server"។

ប្រសិនបើអ្នកប្រើ Windows អ្នកអាចទាញយក ``tracy-profiler.exe`` ដែលបានបង្កើតជាមុន
ពី `ទំព័រចេញផ្សាយរបស់ Tracy <https://github.com/wolfpld/tracy/releases>`_។

ទោះជាយ៉ាងណាក៏ដោយ ប្រសិនបើអ្នកប្រើ Linux ឬ macOS អ្នកនឹងត្រូវស្វែងរក binary ដែលបានបង្កើតជាមុន
ពីកម្មវិធីគ្រប់គ្រងកញ្ចប់ (ដូចជា ``brew`` ឬ ``nix``) ឬបង្កើតវាពី
កូដប្រភពដោយខ្លួនឯង។

.. note::

    ប្រសិនបើអ្នកប្រើ binary ដែលបានបង្កើតជាមុន ត្រូវប្រាកដថាប្រើកំណែដូចគ្នាដែល
    អ្នកបានប្រើនៅពេលបង្កើត Godot។

បង្កើត Tracy server ពីកូដប្រភព
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ដើម្បីបង្កើត Tracy អ្នកនឹងត្រូវដំឡើង ``cmake`` ដែលអាច
ទាញយកបានពី `គេហទំព័រ CMake <https://cmake.org/download/>`_ ឬ
អាចដំឡើងតាមរយៈកម្មវិធីគ្រប់គ្រងកញ្ចប់ (ដូចជា ``brew`` ឬ ``nix``)។

ការណែនាំពេញលេញសម្រាប់ការបង្កើត Tracy ពីកូដប្រភពអាចរកបាននៅក្នុង
`សៀវភៅណែនាំ Tracy <https://github.com/wolfpld/tracy/releases/latest/download/tracy.pdf>`_
ប៉ុន្តែនេះគឺជាសេចក្តីសង្ខេបខ្លី៖

.. code-block:: shell

    # On Linux, Tracy uses Wayland by default, so if you use X11 add -DLEGACY=1
    cmake -B profiler/build -S profiler -DCMAKE_BUILD_TYPE=Release
    cmake --build profiler/build --config Release --parallel

វានឹងដាក់ binary នៅ ``tracy/profiler/build/tracy-profiler`` ឬ
``tracy/profiler/build/tracy-profiler.exe`` (នៅលើ Windows)។

ការកត់ត្រា trace
----------------

បើក Tracy server - អ្នកនឹងឃើញអ្វីមួយដូចនេះ៖

.. image:: img/cpp_profiler_tracy_start.webp

ចុច "connect"។ វានឹងធានាថា tracy ធ្វើការតភ្ជាប់ភ្លាមៗនៅពេល
ហ្គេមចាប់ផ្ដើម។ ប្រសិនបើអ្នកភ្លេចចុច "connect" Tracy នឹងរក្សាទុកព្រឹត្តិការណ៍ប្រព័ន្ធ
នៅក្នុង RAM ដែលអាចធ្វើឱ្យការប្រើប្រាស់អង្គចងចាំរបស់អ្នកកើនឡើងយ៉ាងឆាប់រហ័ស (សូមមើល
ឯកសារណែនាំ ``TRACY_ON_DEMAND``)។

ឥឡូវនេះ នាំចេញហ្គេមរបស់អ្នកដោយប្រើគំរូ release ដែលអ្នកបានបង្កើតខាងលើ ហើយដំណើរការវា។
ភ្លាមៗនៅពេលដែលទាំងពីរកំពុងដំណើរការ ហើយអ្នកបានចុចប៊ូតុង "Connect" នៅក្នុង
Tracy អ្នកនឹងឃើញទិន្នន័យចូលមក៖

.. image:: img/cpp_profiler_tracy_recording.webp

នៅពេលអ្នកគិតថាអ្នកបានប្រមូលទិន្នន័យគ្រប់គ្រាន់ហើយ សូមចុចប៊ូតុង "Stop"។ ប្រសិនបើអ្នក
បានចុចកន្លែងណាមួយ ហើយប្រអប់ដែលមានប៊ូតុង "Stop" បាត់ទៅ អ្នកអាច
ចុចរូបតំណាងនៅខាងឆ្វេងបំផុតផ្នែកខាងលើដើម្បីនាំវាត្រឡប់មកវិញ។

ការពិនិត្យមើល trace
-------------------

ខាងក្រោមនេះជាការគ្រប់គ្រងមូលដ្ឋានមួយចំនួន៖

- ពង្រីក/បង្រួមដោយប្រើកង់កណ្ដុរ (mouse wheel)
- ចុចកណ្ដុរស្ដាំ ហើយអូសដើម្បីផ្លាស់ទីទៅមុខ/ថយក្រោយនៅលើបន្ទាត់ពេលវេលា
- នៅក្នុងរបារខាងលើ សូមចុចប៊ូតុងព្រួញឆ្វេង និងស្ដាំនៅជាប់ "Frames" ដើម្បីផ្លាស់ទីមួយហ្វ្រេមនៅលើបន្ទាត់ពេលវេលា

ដើម្បីស្វែងយល់បន្ថែម សូមមើល
`សៀវភៅណែនាំ Tracy <https://github.com/wolfpld/tracy/releases/latest/download/tracy.pdf>`_។
