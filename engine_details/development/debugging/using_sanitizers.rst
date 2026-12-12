.. _doc_using_sanitizers:

ការប្រើប្រាស់ Sanitizers
========================

តើ Sanitizers គឺជាអ្វី?
------------------------

Sanitizers គឺជាឧបករណ៍វិភាគកូដឋិតិវន្ត (static instrumentation tools) ដែលជួយស្វែងរកកំហុសដែលកម្មវិធីបំបាត់កំហុសបែបបុរាណ
ជាធម្មតាមិនអាចចាប់បាន។ នេះមានប្រយោជន៍ជាពិសេសនៅពេលប្រើរួមគ្នាជាមួយ
:ref:`doc_unit_testing` នៅក្នុងការរួមបញ្ចូលជាបន្តបន្ទាប់ (continuous integration)។

Sanitizers អាចប្រើនៅលើ Windows, macOS និង Linux ដោយប្រើកម្មវិធីចងក្រង Clang (LLVM),
GCC ឬ Visual Studio។
:ref:`ប្រព័ន្ធប្រតិបត្តិការមួយចំនួន <doc_using_sanitizers_platform_specific_sanitizers>`
ក៏អាចមាន sanitizers ផ្ទាល់ខ្លួនផងដែរ។
ក្នុងស្ថានភាពដែល sanitizer តែមួយត្រូវបានផ្តល់ដោយកម្មវិធីចងក្រងផ្សេងៗគ្នាជាច្រើន
សូមចងចាំថាលទ្ធផល និងឥរិយាបថរបស់វានឹងខុសគ្នាបន្តិចបន្តួច។

ការប្រើប្រាស់ Sanitizers លើ Godot
----------------------------------

Sanitizers **តម្រូវឱ្យ** ចងក្រង binary ឡើងវិញ។ នេះមានន័យថាអ្នកមិនអាចប្រើ
binary ផ្លូវការរបស់ Godot ដើម្បីដំណើរការ sanitizers បានទេ។

នៅពេល :ref:`ចងក្រង <toc-devel-compiling>` ជាមួយនឹង sanitizer ណាមួយដែលបានបើកដំណើរការ
binary លទ្ធផលនឹងមានពាក្យបន្ថែម ``.san`` នៅខាងចុងឈ្មោះរបស់វា ដើម្បី
បែងចែកវាពី binary ដែលគ្មាន sanitizers។

វាមានផលប៉ះពាល់ដល់ដំណើរការ ព្រោះការត្រួតពិនិត្យពេលដំណើរការបន្ថែមជាច្រើនត្រូវតែ
អនុវត្ត។ ការប្រើប្រាស់អង្គចងចាំក៏នឹងកើនឡើងផងដែរ។ វាអាចទៅរួចក្នុងការបើកដំណើរការ
ការរួមបញ្ចូលគ្នានៃ sanitizers ច្រើននៅក្នុងការបង្កើតតែមួយ។ ទោះជាយ៉ាងណាក៏ដោយ សូមប្រុងប្រយ័ត្នចំពោះ
ផលប៉ះពាល់ដល់ដំណើរការនៅពេលប្រើ sanitizers ច្រើនក្នុងពេលតែមួយ ព្រោះ
binary លទ្ធផលអាចដំណើរការយឺតខ្លាំង។

ជម្រើសមួយចំនួនអាចបញ្ជូនទៅកាន់ sanitizers ដោយមិនចាំបាច់ចងក្រង
binary ឡើងវិញ ដោយប្រើអថេរបរិស្ថាន។

.. _doc_using_sanitizers_address_sanitizer:

Address sanitizer (ASAN)
------------------------

- មាននៅក្នុង Clang និង GCC។
- **ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ៖** Linux, macOS, Windows (Visual Studio), Web
- `ឯកសារណែនាំ Clang ASAN <https://clang.llvm.org/docs/AddressSanitizer.html>`__

Address sanitizer ជាទូទៅគឺជា sanitizer ដែលត្រូវបានប្រើប្រាស់ញឹកញាប់បំផុត។ វាអាច
វិនិច្ឆ័យបញ្ហាដូចជា buffer overruns និងការចូលប្រើក្រៅដែនកំណត់ (out-of-bounds access)។ ប្រសិនបើម៉ាស៊ីន
គាំងជាមួយសារដូចជា ``free(): invalid pointer`` នេះជាធម្មតា
ជាលទ្ធផលនៃ buffer overrun។ (សារនេះត្រូវបានបោះពុម្ពដោយ C runtime មិនមែន
Godot ទេ។)

ក្នុងស្ថានភាពមួយចំនួន (ដូចជាការរកឃើញការអានអង្គចងចាំដែលមិនទាន់បានកំណត់តម្លៃដំបូង)
address sanitizer មិនគ្រប់គ្រាន់ទេ។ គួរប្រើ :ref:`doc_using_sanitizers_memory_sanitizer`
ជំនួសវិញ។

វាក៏អាចរកឃើញស្ថានភាព use-after-return ផងដែរ ដោយបញ្ជាក់អថេរបរិស្ថាន
``ASAN_OPTIONS=detect_stack_use_after_return=1`` មុនពេល
*ដំណើរការ* Godot (មិនមែនពេលចងក្រងវាទេ)។ វាបង្កើនបន្ទុកដំណើរការរបស់ address sanitizer
ដូច្នេះសូមបើកដំណើរការមុខងារនេះតែនៅពេលអ្នកពិតជាត្រូវការវាប៉ុណ្ណោះ។

ដើម្បីបើកដំណើរការ address sanitizer នៅក្នុងការបង្កើត Godot សូមបញ្ជូនជម្រើស SCons ``use_asan=yes``
នៅពេលចងក្រង។ ការបើកដំណើរការ ASAN ជាទូទៅធ្វើឱ្យ binary លទ្ធផល
យឺតជាងមុនប្រហែល 2 ដង។

.. warning::

    ដោយសារតែ `ការសម្រេចចិត្តផ្នែករចនា
    <https://stackoverflow.com/questions/36971902/why-cant-clang-enable-all-sanitizers/>`__
    address, memory និង thread sanitizers មិនអាចប្រើរួមគ្នាបានទេ។ នេះមានន័យថា
    អ្នកអាចប្រើបានតែមួយក្នុងចំណោម sanitizers ទាំងនោះនៅក្នុង binary មួយប៉ុណ្ណោះ។

Leak sanitizer (LSAN)
---------------------

- មាននៅក្នុង Clang និង GCC។
- **ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ៖** Linux, Web
- `ឯកសារណែនាំ Clang LSAN <https://clang.llvm.org/docs/LeakSanitizer.html>`__

Leak sanitizer អាចរកឃើញការលេចធ្លាយអង្គចងចាំ (memory leaks) ដែលជាស្ថានភាពដែលអង្គចងចាំ
ដែលលែងប្រើប្រាស់មិនត្រូវបានដោះលែងដោយកម្មវិធីដែលកំពុងដំណើរការ។ នេះអាច
នាំឱ្យមានស្ថានភាពអស់អង្គចងចាំ ប្រសិនបើកម្មវិធីដំណើរការយូរ
គ្រប់គ្រាន់។ ដោយសារ Godot អាចដំណើរការនៅលើ
:ref:`ម៉ាស៊ីនមេដាច់ដោយឡែក <doc_exporting_for_dedicated_servers>` អស់រយៈពេលជាច្រើនខែ ឬ
រាប់ឆ្នាំដោយមិនចាប់ផ្ដើមឡើងវិញ វាជារឿងសំខាន់ក្នុងការជួសជុលការលេចធ្លាយអង្គចងចាំនៅពេលវាកើតឡើង។

ដើម្បីបើកដំណើរការ leak sanitizer នៅក្នុងការបង្កើត Godot សូមបញ្ជូនជម្រើស SCons ``use_lsan=yes``
នៅពេលចងក្រង។ ការបើកដំណើរការ LSAN មានបន្ទុកដំណើរការតិចតួចប៉ុណ្ណោះ ប៉ុន្តែ
កម្មវិធីនឹងចំណាយពេលយូរជាងមុនក្នុងការបិទ ព្រោះការរកឃើញការលេចធ្លាយកើតឡើងនៅពេលដែល
កម្មវិធីបិទ។

.. _doc_using_sanitizers_memory_sanitizer:

Memory sanitizer (MSAN)
-----------------------

- មាននៅក្នុង Clang តែប៉ុណ្ណោះ មិនមានក្នុង GCC ទេ។
- **ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ៖** Linux
- `ឯកសារណែនាំ Clang MSAN <https://clang.llvm.org/docs/MemorySanitizer.html>`__

Memory sanitizer បំពេញបន្ថែមដល់
:ref:`doc_using_sanitizers_address_sanitizer`។ មិនដូច address sanitizer ទេ
memory sanitizer អាចរកឃើញការអានអង្គចងចាំដែលមិនទាន់បានកំណត់តម្លៃដំបូង។

ដើម្បីបើកដំណើរការ memory sanitizer នៅក្នុងការបង្កើត Godot សូមបញ្ជូនជម្រើស SCons ``use_msan=yes``
នៅពេលចងក្រង។ ការបើកដំណើរការ MSAN ជាទូទៅធ្វើឱ្យ binary លទ្ធផល
យឺតជាងមុនប្រហែល 3 ដង។

.. warning::

    ដោយសារតែ `ការសម្រេចចិត្តផ្នែករចនា
    <https://stackoverflow.com/questions/36971902/why-cant-clang-enable-all-sanitizers/>`__
    address, memory និង thread sanitizers មិនអាចប្រើរួមគ្នាបានទេ។ នេះមានន័យថា
    អ្នកអាចប្រើបានតែមួយក្នុងចំណោម sanitizers ទាំងនោះនៅក្នុង binary មួយប៉ុណ្ណោះ។

Thread sanitizer (TSAN)
-----------------------

- មាននៅក្នុង Clang និង GCC។
- **ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ៖** Linux, macOS
- `ឯកសារណែនាំ Clang TSAN <https://clang.llvm.org/docs/ThreadSanitizer.html>`__

Thread sanitizer ត្រូវបានប្រើដើម្បីតាមដាន race conditions ដែលទាក់ទងនឹង
multithreading។ Race condition គឺជាពេលដែល threads ច្រើនព្យាយាមកែប្រែទិន្នន័យដូចគ្នា
ក្នុងពេលតែមួយ។ ដោយសារការកំណត់កាលវិភាគ thread អាចត្រូវបានរៀបចំតាមលំដាប់ណាមួយដោយ
ប្រព័ន្ធប្រតិបត្តិការ នេះនាំឱ្យមានឥរិយាបថមិនត្រឹមត្រូវដែលកើតឡើងតែ
ម្តងម្កាលប៉ុណ្ណោះ (ហើយអាចពិបាកក្នុងការតាមដានជាលទ្ធផល)។ ដើម្បីការពារ race
condition អ្នកត្រូវបន្ថែម lock ដើម្បីធានាថាមានតែ thread មួយប៉ុណ្ណោះដែលអាចចូលប្រើ
ទិន្នន័យរួមនៅពេលណាមួយ។

ដើម្បីបើកដំណើរការ thread sanitizer នៅក្នុងការបង្កើត Godot សូមបញ្ជូនជម្រើស SCons ``use_tsan=yes``
នៅពេលចងក្រង។ ការបើកដំណើរការ TSAN ជាទូទៅធ្វើឱ្យ binary លទ្ធផលយឺតជាងមុន 10 ដង
ខណៈពេលដែលក៏គុណការប្រើប្រាស់អង្គចងចាំប្រហែល 8 ដងផងដែរ។

.. warning::

    ដោយសារតែ `ការសម្រេចចិត្តផ្នែករចនា
    <https://stackoverflow.com/questions/36971902/why-cant-clang-enable-all-sanitizers/>`__
    address, memory និង thread sanitizers មិនអាចប្រើរួមគ្នាបានទេ។ នេះមានន័យថា
    អ្នកអាចប្រើបានតែមួយក្នុងចំណោម sanitizers ទាំងនោះនៅក្នុង binary មួយប៉ុណ្ណោះ។

.. note::

    នៅលើ Linux ប្រសិនបើអ្នកជួបប្រទះកំហុសខាងក្រោម៖

    ``FATAL: ThreadSanitizer: unexpected memory mapping``

    អ្នកអាចនឹងត្រូវបន្ថយ Address Space Layout Randomization (ASLR) entropy ជាបណ្តោះអាសន្ននៅក្នុងប្រព័ន្ធរបស់អ្នកជាមួយ៖

    .. code:: sh

        sudo sysctl vm.mmap_rnd_bits=28

    ឬគួរបិទវាទាំងស្រុងជាមួយ៖

    .. code:: sh

        sudo sysctl kernel.randomize_va_space=0

    ហើយភ្លាមៗនៅពេលអ្នកបញ្ចប់ការប្រើប្រាស់ thread sanitizer សូមបង្កើន ASLR entropy ឡើងវិញជាមួយ៖

    .. code:: sh

        sudo sysctl vm.mmap_rnd_bits=32

    ឬបើកដំណើរការ ASLR ឡើងវិញជាមួយ៖

    .. code:: sh

        sudo sysctl kernel.randomize_va_space=2

    ការចាប់ផ្ដើមម៉ាស៊ីនរបស់អ្នកឡើងវិញក៏នឹងត្រឡប់ស្ថានភាព ASLR ទៅតម្លៃលំនាំដើមរបស់វាវិញផងដែរ។

    វាជារឿងសំខាន់ក្នុងការត្រឡប់ការផ្លាស់ប្តូរឱ្យបានឆាប់តាមដែលអាចធ្វើទៅបាន ព្រោះការបន្ថយ ASLR entropy ឬការបិទ ASLR ទាំងស្រុងអាចជាហានិភ័យសុវត្ថិភាព។

Undefined behavior sanitizer (UBSAN)
------------------------------------

- មាននៅក្នុង Clang និង GCC។
- **ប្រព័ន្ធប្រតិបត្តិការដែលគាំទ្រ៖** Linux, macOS, Web
- `ឯកសារណែនាំ Clang UBSAN <https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html>`__

Undefined behavior sanitizer ត្រូវបានប្រើដើម្បីតាមដានស្ថានភាពដែល
កម្មវិធីបង្ហាញឥរិយាបថចៃដន្យ និងមិនអាចទាយទុកជាមុនបាន។ នេះគឺដោយសារតែកូដ C/C++
ដែលត្រូវបានទទួលយកដោយកម្មវិធីចងក្រង ប៉ុន្តែមិន *ត្រឹមត្រូវ*។ ការចងក្រងជាមួយនឹង
សំណុំនៃការបង្កើនប្រសិទ្ធភាពផ្សេងគ្នាក៏អាចផ្លាស់ប្តូរលទ្ធផលដែលបានសង្កេតនៃ undefined
behavior ផងដែរ។

ដើម្បីបើកដំណើរការ undefined behavior sanitizer នៅក្នុងការបង្កើត Godot សូមបញ្ជូន
ជម្រើស SCons ``use_ubsan=yes`` នៅពេលចងក្រង។ ការបើកដំណើរការ UBSAN មាន
បន្ទុកដំណើរការតិចតួចប៉ុណ្ណោះ។

.. _doc_using_sanitizers_platform_specific_sanitizers:

Sanitizers ជាក់លាក់តាមប្រព័ន្ធប្រតិបត្តិការ
--------------------------------------------

Web
~~~

នៅពេល :ref:`ចងក្រងសម្រាប់ Web <doc_compiling_for_web>`
មានជម្រើស SCons sanitizer បន្ថែមចំនួន 2 ដែលអាចប្រើបាន៖

- ``use_assertions=yes`` បើកដំណើរការ Emscripten runtime assertions ដែលអាចចាប់
  បញ្ហាផ្សេងៗ។
- ``use_safe_heap=yes`` បើកដំណើរការ `SAFE_HEAP sanitizer របស់ Emscripten <https://emscripten.org/docs/debugging/Sanitizers.html>`__។
  វាផ្តល់មុខងារស្រដៀងគ្នាទៅនឹង ASAN ប៉ុន្តែវាផ្តោតលើបញ្ហាដែល
  ជាក់លាក់សម្រាប់ WebAssembly។ ``SAFE_HEAP`` មិនត្រូវបានធានាថានឹងឆបគ្នា
  ជាមួយ ASAN និង UBSAN នៅក្នុង binary តែមួយទេ ដូច្នេះអ្នកអាចនឹងត្រូវបង្កើតវាដោយឡែកពីគ្នា។
