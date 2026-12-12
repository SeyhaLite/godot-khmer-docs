.. _doc_common_engine_methods_and_macros:

វិធីសាស្ត្រ និងម៉ាក្រូម៉ាស៊ីនហ្គេមទូទៅ
======================================

កូដប្រភព C++ របស់ Godot ប្រើប្រាស់វិធីសាស្ត្រ និងម៉ាក្រូផ្ទាល់ខ្លួនរាប់សិបដែលត្រូវបានប្រើប្រាស់
នៅក្នុងស្ទើរតែគ្រប់ឯកសារ។ ទំព័រនេះត្រូវបានរៀបចំឡើងសម្រាប់អ្នករួមចំណែកថ្មីថ្មោង
ប៉ុន្តែវាក៏អាចមានប្រយោជន៍ផងដែរសម្រាប់អ្នកដែលសរសេរម៉ូឌុល C++ ផ្ទាល់ខ្លួន។

បោះពុម្ពអត្ថបទ (Print text)
---------------------------

.. code-block:: cpp

    // Prints a message to standard output.
    print_line("Message");

    // Non-String arguments are automatically converted to String for printing.
    // If passing several arguments, they will be concatenated together with a
    // space between each argument.
    print_line("There are", 123, "nodes");

    // Prints a message to standard output, but only when the engine
    // is started with the `--verbose` command line argument.
    print_verbose("Message");

    // Prints a rich-formatted message using BBCode to standard output.
    // This supports a subset of BBCode tags supported by RichTextLabel
    // and will also appear formatted in the editor Output panel.
    // On Windows, this requires Windows 10 or later to work in the terminal.
    print_line_rich("[b]Bold[/b], [color=red]Red text[/color]")

    // Prints a formatted error or warning message with a trace.
    ERR_PRINT("Message");
    WARN_PRINT("Message");

    // Prints an error or warning message only once per session.
    // This can be used to avoid spamming the console output.
    ERR_PRINT_ONCE("Message");
    WARN_PRINT_ONCE("Message");

ប្រសិនបើអ្នកត្រូវការបន្ថែមកន្លែងដាក់តម្លៃ (placeholders) នៅក្នុងសាររបស់អ្នក សូមប្រើ format strings
ដូចបានពិពណ៌នាខាងក្រោម។

ធ្វើទ្រង់ទ្រាយខ្សែអក្សរ (Format a string)
-----------------------------------------

អនុគមន៍ ``vformat()`` ត្រឡប់ :ref:`class_String` ដែលបានធ្វើទ្រង់ទ្រាយរួច។ វាដំណើរការ
ស្រដៀងគ្នាទៅនឹង ``sprintf()`` របស់ភាសា C៖

.. code-block:: cpp

    vformat("My name is %s.", "Godette");
    vformat("%d bugs on the wall!", 1234);
    vformat("Pi is approximately %f.", 3.1416);

    // Converts the resulting String into a `const char *`.
    // You may need to do this if passing the result as an argument
    // to a method that expects a `const char *` instead of a String.
    vformat("My name is %s.", "Godette").utf8().get_data();

ក្នុងករណីភាគច្រើន សូមព្យាយាមប្រើ ``vformat()`` ជំនួសឱ្យការភ្ជាប់ខ្សែអក្សរ (string concatenation)
ព្រោះវាធ្វើឱ្យកូដងាយស្រួលអានជាង។

បម្លែងចំនួនគត់ ឬចំនួនទសភាគទៅជាខ្សែអក្សរ
---------------------------------------

ការធ្វើបែបនេះមិនចាំបាច់ទេនៅពេលបោះពុម្ពលេខដោយប្រើ ``print_line()`` ប៉ុន្តែអ្នកអាចនៅតែ
ត្រូវការធ្វើការបម្លែងដោយដៃសម្រាប់ករណីប្រើប្រាស់ផ្សេងទៀតមួយចំនួន។

.. code-block:: cpp

    // Stores the string "42" using integer-to-string conversion.
    String int_to_string = itos(42);

    // Stores the string "123.45" using real-to-string conversion.
    String real_to_string = rtos(123.45);

ធ្វើឱ្យខ្សែអក្សរជាអន្តរជាតិ (Internationalize a string)
-------------------------------------------------------

មានការបកប្រែជាអន្តរជាតិពីរប្រភេទនៅក្នុងកូដប្រភពរបស់ Godot៖

- ``TTR()``៖ **ការបកប្រែសម្រាប់កម្មវិធីកែសម្រួល ("tools")** នឹងត្រូវបានដំណើរការតែនៅក្នុង
  editor ប៉ុណ្ណោះ។ ប្រសិនបើអ្នកប្រើប្រាស់ប្រើអត្ថបទដូចគ្នានៅក្នុងគម្រោងណាមួយរបស់ពួកគេ
  វានឹងមិនត្រូវបានបកប្រែទេ បើទោះបីជាពួកគេផ្តល់ការបកប្រែសម្រាប់វាក៏ដោយ។ នៅពេលរួមចំណែកដល់
  ម៉ាស៊ីនហ្គេម ជាទូទៅនេះគឺជាម៉ាក្រូដែលអ្នកគួរប្រើសម្រាប់ខ្សែអក្សរដែលអាចបកប្រែតាមតំបន់បាន។
- ``RTR()``៖ **ការបកប្រែពេលដំណើរការ (Runtime translations)** នឹងត្រូវបានបកប្រែដោយស្វ័យប្រវត្តិនៅក្នុង
  គម្រោង ប្រសិនបើពួកគេផ្តល់ការបកប្រែសម្រាប់ខ្សែអក្សរដែលបានផ្តល់ឱ្យ។ ការបកប្រែប្រភេទនេះ
  មិនគួរត្រូវបានប្រើនៅក្នុងកូដសម្រាប់តែ editor នោះទេ។

.. code-block:: cpp

    // Returns the translated string that matches the user's locale settings.
    // Translations are located in `editor/translations`.
    // The localization template is generated automatically; don't modify it.
    TTR("Exit the editor?");

ដើម្បីបញ្ចូល placeholders នៅក្នុងខ្សែអក្សរដែលអាចបកប្រែបាន សូមរុំម៉ាក្រូបកប្រែនៅក្នុង
ការហៅ ``vformat()`` ដូចខាងក្រោម៖

.. code-block:: cpp

    String file_path = "example.txt";
    vformat(TTR("Couldn't open \"%s\" for reading."), file_path);

.. note::

    នៅពេលប្រើ ``vformat()`` និងម៉ាក្រូបកប្រែជាមួយគ្នា ត្រូវរុំម៉ាក្រូបកប្រែនៅក្នុង
    ``vformat()`` ជានិច្ច មិនមែនធ្វើផ្ទុយមកវិញទេ។ បើមិនដូច្នោះទេ ខ្សែអក្សរនឹងមិនត្រូវគ្នាជាមួយ
    ការបកប្រែឡើយ ព្រោះវានឹងមាន placeholder ដែលត្រូវបានជំនួសរួចហើយនៅពេលវាត្រូវបានបញ្ជូនទៅ TranslationServer។

កំណត់ដែនតម្លៃ (Clamp a value)
-------------------------------

Godot ផ្តល់ម៉ាក្រូសម្រាប់កំណត់ដែនតម្លៃជាមួយនឹងដែនក្រោម (``MAX``), ដែនលើ
(``MIN``) ឬទាំងពីរ (``CLAMP``)៖

.. code-block:: cpp

    int a = 3;
    int b = 5;

    MAX(b, 6); // 6
    MIN(2, a); // 2
    CLAMP(a, 10, 30); // 10

វិធីនេះដំណើរការជាមួយប្រភេទទិន្នន័យណាមួយដែលអាចប្រៀបធៀបទៅនឹងតម្លៃផ្សេងទៀតបាន (ដូចជា ``int`` និង
``float``)។

ការវាស់ល្បឿនកូដខ្នាតតូច (Microbenchmarking)
-------------------------------------------

ប្រសិនបើអ្នកចង់វាស់ល្បឿនផ្នែកមួយនៃកូដ ប៉ុន្តែមិនដឹងពីរបៀបប្រើ profiler ទេ
សូមប្រើកូដខ្លីនេះ៖

.. code-block:: cpp

    uint64_t begin = Time::get_singleton()->get_ticks_usec();

    // Your code here...

    uint64_t end = Time::get_singleton()->get_ticks_usec();
    print_line(vformat("Snippet took %d microseconds", end - begin));

វិធីនេះនឹងបោះពុម្ពពេលវេលាដែលបានចំណាយរវាងការប្រកាស ``begin`` និងការប្រកាស ``end``។

.. note::

    អ្នកអាចត្រូវការ ``#include "core/os/time.h"`` ប្រសិនបើវាមិនទាន់មានរួចហើយ។

    នៅពេលបើក pull request សូមប្រាកដថាអ្នកបានលុបកូដខ្លីនេះ ក៏ដូចជា
    include ផងដែរ ប្រសិនបើវាមិនមាននៅទីនោះពីមុនមក។

ទាញយកការកំណត់គម្រោង/កម្មវិធីកែសម្រួល
--------------------------------------

មានម៉ាក្រូចំនួនបួនសម្រាប់កិច្ចការនេះ៖

.. code-block:: cpp

    // Returns the specified project setting's value,
    // defaulting to `false` if it doesn't exist.
    GLOBAL_DEF("section/subsection/value", false);

    // Returns the specified editor setting's value,
    // defaulting to "Untitled" if it doesn't exist.
    EDITOR_DEF("section/subsection/value", "Untitled");

ប្រសិនបើតម្លៃលំនាំដើមត្រូវបានកំណត់នៅកន្លែងផ្សេងរួចហើយ សូមកុំកំណត់វាម្តងទៀតដើម្បីជៀសវាង
ការសរសេរស្ទួន៖

.. code-block:: cpp

    // Returns the value of the project setting.
    GLOBAL_GET("section/subsection/value");
    // Returns the value of the editor setting.
    EDITOR_GET("section/subsection/value");

វាត្រូវបានណែនាំឱ្យប្រើ ``GLOBAL_DEF``/``EDITOR_DEF`` តែម្តងគត់សម្រាប់ការកំណត់នីមួយៗ ហើយ
ប្រើ ``GLOBAL_GET``/``EDITOR_GET`` នៅគ្រប់កន្លែងផ្សេងទៀតដែលវាត្រូវបានយោង។

.. _doc_common_engine_methods_and_macros_error_macros:

ម៉ាក្រូកំហុស (Error macros)
----------------------------

Godot មានម៉ាក្រូកំហុសជាច្រើនដើម្បីធ្វើឱ្យការរាយការណ៍កំហុសកាន់តែងាយស្រួល។

.. warning::

    លក្ខខណ្ឌនៅក្នុងម៉ាក្រូកំហុសដំណើរការ **ផ្ទុយគ្នា** ពីអនុគមន៍ ``assert()`` ដែលមានស្រាប់របស់
    GDScript។ កំហុសនឹងកើតឡើងប្រសិនបើលក្ខខណ្ឌខាងក្នុងវាយតម្លៃទៅជា ``true`` មិនមែន ``false`` ទេ។

.. note::

    មានតែទម្រង់ដែលមានសារផ្ទាល់ខ្លួនប៉ុណ្ណោះដែលត្រូវបានចងក្រងជាឯកសារនៅទីនេះ ព្រោះទម្រង់ទាំងនេះគួរតែ
    ត្រូវបានប្រើជានិច្ចនៅក្នុងការរួមចំណែកថ្មីៗ។ សូមប្រាកដថាសារផ្ទាល់ខ្លួនដែលបានផ្តល់ឱ្យ
    រួមបញ្ចូលព័ត៌មានគ្រប់គ្រាន់សម្រាប់មនុស្សដើម្បីវិនិច្ឆ័យបញ្ហា បើទោះបីជាពួកគេ
    មិនចេះ C++ ក៏ដោយ។ ក្នុងករណីដែលវិធីសាស្ត្រមួយត្រូវបានបញ្ជូន arguments មិនត្រឹមត្រូវ អ្នកអាចបោះពុម្ព
    តម្លៃមិនត្រឹមត្រូវនោះដើម្បីជួយសម្រួលដល់ការកែកំហុស (debugging)។

    សម្រាប់ការពិនិត្យកំហុសខាងក្នុង ដែលការបង្ហាញសារងាយស្រួលអានសម្រាប់មនុស្សមិនចាំបាច់
    សូមលុប ``_MSG`` នៅចុងបញ្ចប់នៃឈ្មោះម៉ាក្រូ ហើយកុំផ្តល់ message argument។

    ម្យ៉ាងទៀត ត្រូវព្យាយាមត្រឡប់ទិន្នន័យដែលអាចដំណើរការបានជានិច្ច ដើម្បីឱ្យម៉ាស៊ីនហ្គេមអាចបន្តដំណើរការ
    បានល្អ។

.. code-block:: cpp

    // Conditionally prints an error message and returns from the function.
    // Use this in methods which don't return a value.
    ERR_FAIL_COND_MSG(!mesh.is_valid(), vformat("Couldn't load mesh at: %s", path));

    // Conditionally prints an error message and returns `0` from the function.
    // Use this in methods which must return a value.
    ERR_FAIL_COND_V_MSG(rect.x < 0 || rect.y < 0, 0,
            "Couldn't calculate the rectangle's area.");

    // Prints an error message if `index` is < 0 or >= `SomeEnum::QUALITY_MAX`,
    // then returns from the function.
    ERR_FAIL_INDEX_MSG(index, SomeEnum::QUALITY_MAX,
            vformat("Invalid quality: %d. See SomeEnum for allowed values.", index));

    // Prints an error message if `index` is < 0 >= `some_array.size()`,
    // then returns `-1` from the function.
    ERR_FAIL_INDEX_V_MSG(index, some_array.size(), -1,
            vformat("Item %d is out of bounds.", index));

    // Unconditionally prints an error message and returns from the function.
    // Only use this if you need to perform complex error checking.
    if (!complex_error_checking_routine()) {
        ERR_FAIL_MSG("Couldn't reload the filesystem cache.");
    }

    // Unconditionally prints an error message and returns `false` from the function.
    // Only use this if you need to perform complex error checking.
    if (!complex_error_checking_routine()) {
        ERR_FAIL_V_MSG(false, "Couldn't parse the input arguments.");
    }

    // Crashes the engine. This should generally never be used
    // except for testing crash handling code. Godot's philosophy
    // is to never crash, both in the editor and in exported projects.
    CRASH_NOW_MSG("Can't predict the future! Aborting.");


.. seealso::

    សូមមើល `core/error/error_macros.h <https://github.com/godotengine/godot/blob/master/core/error/error_macros.h>`__
    នៅក្នុងកូដប្រភពរបស់ Godot សម្រាប់ព័ត៌មានបន្ថែមអំពីម៉ាក្រូកំហុសនីមួយៗ។

    អនុគមន៍មួយចំនួនត្រឡប់កូដកំហុស (តំណាងដោយប្រភេទតម្លៃត្រឡប់ ``Error``)។
    តម្លៃនេះអាចត្រូវបានត្រឡប់ដោយផ្ទាល់ពីម៉ាក្រូកំហុស។
    សូមមើលបញ្ជីកូដកំហុសដែលមាននៅក្នុង
    `core/error/error_list.h <https://github.com/godotengine/godot/blob/master/core/error/error_list.h>`__។
