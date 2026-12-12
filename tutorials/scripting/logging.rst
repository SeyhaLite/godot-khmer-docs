.. _doc_logging:

ការកត់ត្រា (Logging)
====================

Godot ភ្ជាប់មកជាមួយវិធីជាច្រើនដើម្បីរៀបចំ និងប្រមូលសារកំណត់ហេតុ (log messages)។

ការបោះពុម្ពសារ
--------------

.. seealso::

    សូមមើល :ref:`doc_output_panel_printing_messages` សម្រាប់ការណែនាំអំពីការបោះពុម្ពសារ។ លទ្ធផលដែលបានបោះពុម្ពជាទូទៅគឺដូចគ្នាបេះបិទទៅនឹងលទ្ធផលដែលបានកត់ត្រា។

    នៅពេលដំណើរការគម្រោងពី editor, editor នឹងបង្ហាញអត្ថបទដែលបានកត់ត្រានៅក្នុង :ref:`doc_output_panel`។

ការកំណត់គម្រោង (Project settings)
----------------------------------

មានការកំណត់គម្រោងជាច្រើនដើម្បីគ្រប់គ្រងឥរិយាបថនៃការកត់ត្រានៅក្នុង Godot៖

- **Application > Run > Disable stdout:** បិទការកត់ត្រាទៅកាន់ standard output ទាំងស្រុង។ នេះក៏ប៉ះពាល់ដល់អ្វីដែល custom loggers ទទួលបានផងដែរ។ វាអាចត្រូវបានគ្រប់គ្រងនៅពេលដំណើរការ (runtime) ដោយកំណត់ :ref:`Engine.print_to_stdout <class_Engine_property_print_to_stdout>`។
- **Application > Run > Disable stderr:** បិទការកត់ត្រាទៅកាន់ standard error ទាំងស្រុង។ នេះក៏ប៉ះពាល់ដល់អ្វីដែល custom loggers ទទួលបានផងដែរ។ វាអាចត្រូវបានគ្រប់គ្រងនៅពេលដំណើរការដោយកំណត់ :ref:`Engine.print_error_messages <class_Engine_property_print_error_messages>`។
- **Debug > Settings > stdout > Verbose stdout:** បើកការកត់ត្រាលម្អិត (verbose logging) ទៅកាន់ standard output។ ការបោះពុម្ពពី :ref:`print_verbose() <class_@GlobalScope_method_print_verbose>` អាចមើលឃើញបានលុះត្រាតែរបៀប verbose ត្រូវបានបើក។
- **Debug > Settings > stdout > Print FPS:** បោះពុម្ពចំនួនហ្វ្រេមក្នុងមួយវិនាទីរៀងរាល់វិនាទី ក៏ដូចជាស្ថានភាព V-Sync នៅពេលចាប់ផ្តើម (ព្រោះវាអាចកំណត់ដែនអតិបរមានៃ framerate)។
- **Debug > Settings > stdout > Print GPU Profile:** បោះពុម្ពរបាយការណ៍នៃការប្រើប្រាស់ GPU រៀងរាល់វិនាទី ដោយប្រើប្រភពទិន្នន័យដូចគ្នានឹង :ref:`doc_debugger_panel_visual_profiler`។

ការកំណត់គម្រោងទាំងនេះមួយចំនួនក៏អាចត្រូវបានបំពានដោយប្រើ :ref:`command line arguments <doc_command_line_tutorial>` ដូចជា ``--quiet``, ``--verbose`` និង ``--print-fps``។

ការកត់ត្រាឯកសារផ្ទាល់របស់ម៉ាស៊ីនហ្គេមក៏អាចកំណត់រចនាសម្ព័ន្ធបានដែរ ដូចដែលបានរៀបរាប់នៅក្នុងផ្នែកខាងក្រោម។

ការកត់ត្រាឯកសារដែលភ្ជាប់មកជាមួយ (Built-in file logging)
----------------------------------------------------------

តាមលំនាំដើម Godot សរសេរឯកសារកំណត់ហេតុនៅក្នុង ``user://logs/godot.log`` នៅលើវេទិកាកុំព្យូទ័រ។ អ្នកអាចផ្លាស់ប្តូរទីតាំងនេះដោយកែប្រែការកំណត់គម្រោង ``debug/file_logging/log_path``។ កំណត់ហេតុត្រូវបានបង្វិល (rotated) ដើម្បីរក្សាឯកសារចាស់ៗសម្រាប់ការត្រួតពិនិត្យ។ វគ្គនីមួយៗបង្កើតឯកសារកំណត់ហេតុថ្មីមួយ ដោយឯកសារចាស់ត្រូវបានប្តូរឈ្មោះដើម្បីផ្ទុកកាលបរិច្ឆេទដែលវាត្រូវបានបង្វិល។ ឯកសារកំណត់ហេតុរហូតដល់ 5 ត្រូវបានរក្សាទុកតាមលំនាំដើម ដែលអាចកែតម្រូវបានដោយប្រើការកំណត់គម្រោង ``debug/file_logging/max_log_files``។

ការកត់ត្រាឯកសារក៏អាចត្រូវបានបិទទាំងស្រុងផងដែរដោយប្រើការកំណត់គម្រោង ``debug/file_logging/enable_file_logging``។

នៅពេលគម្រោងគាំង (crash) កំណត់ហេតុគាំង (crash logs) ត្រូវបានសរសេរទៅឯកសារដូចគ្នានឹងឯកសារកំណត់ហេតុ។ កំណត់ហេតុគាំងនឹងមាន backtrace ដែលអាចប្រើបានលុះត្រាតែ binary ដែលត្រូវបានដំណើរការមានផ្ទុក debugging symbols ឬប្រសិនបើវាអាចរកឃើញឯកសារ debug symbols ដែលត្រូវនឹង binary នោះ។ Binary ផ្លូវការមិនផ្តល់ debugging symbols ទេ ដូច្នេះនេះតម្រូវឱ្យមាន custom build ដើម្បីដំណើរការ។ សូមមើល :ref:`Debugging symbols <doc_introduction_to_the_buildsystem_debugging_symbols>` សម្រាប់ការណែនាំអំពីការ compile binary ដែលបើក debugging symbols។

.. note::

    ឯកសារកំណត់ហេតុសម្រាប់ឃ្លា :ref:`print() <class_@GlobalScope_method_print>` ត្រូវបានធ្វើបច្ចុប្បន្នភាពនៅពេល standard output ត្រូវបាន *flush* ដោយម៉ាស៊ីនហ្គេម។
    Standard output ត្រូវបាន flush នៅរាល់ការបោះពុម្ពនៅក្នុង debug builds តែប៉ុណ្ណោះ។ នៅក្នុងគម្រោងដែលត្រូវបាននាំចេញក្នុង release mode, standard output ត្រូវបាន flush តែនៅពេលគម្រោងបិទ ឬគាំងប៉ុណ្ណោះ ដើម្បីបង្កើនប្រសិទ្ធភាព ជាពិសេសប្រសិនបើគម្រោងបោះពុម្ពអត្ថបទទៅ standard output ញឹកញាប់។

    ម្យ៉ាងវិញទៀត standard error stream (ប្រើដោយ :ref:`printerr() <class_@GlobalScope_method_printerr>`, :ref:`push_error() <class_@GlobalScope_method_push_error>` និង :ref:`push_warning() <class_@GlobalScope_method_push_warning>`) ត្រូវបាន flush ជានិច្ចនៅរាល់ការបោះពុម្ព សូម្បីតែនៅក្នុងគម្រោងដែលនាំចេញក្នុង release mode ក៏ដោយ។

    សម្រាប់ករណីប្រើប្រាស់មួយចំនួនដូចជា dedicated servers វាអាចល្អជាងក្នុងការឱ្យ release builds ធ្វើការ flush stdout ជានិច្ចនៅពេលបោះពុម្ព ដើម្បីឱ្យសេវាកម្មកត់ត្រាដូចជា journald អាចប្រមូលកំណត់ហេតុខណៈពេលដំណើរការកំពុងរត់។ នេះអាចធ្វើបានដោយបើក ``application/run/flush_stdout_on_print`` នៅក្នុង Project Settings។

Script backtraces
-----------------

ចាប់តាំងពី Godot 4.5 មក នៅពេលកូដ GDScript ជួបប្រទះកំហុស វានឹងកត់ត្រា backtrace ដែលចង្អុលទៅប្រភពដើមនៃកំហុស ខណៈពេលដែលផ្ទុក call stack ដែលនាំទៅដល់កំហុសនោះផងដែរ។ ឥរិយាបថនេះត្រូវបានបើកជានិច្ចនៅពេលដំណើរការនៅក្នុង editor ឬនៅពេលគម្រោងត្រូវបាននាំចេញក្នុង debug mode។

នៅក្នុងគម្រោងដែលនាំចេញក្នុង release mode, backtraces ត្រូវបានបិទតាមលំនាំដើមសម្រាប់ហេតុផលប្រសិទ្ធភាព។ អ្នកអាចបើកពួកវាដោយធីក **Debug > Settings > GDScript > Always Track Call Stacks** នៅក្នុង Project Settings។ ប្រសិនបើអ្នកប្រើប្រព័ន្ធកត់ត្រាផ្ទាល់ខ្លួនដែលរាយការណ៍ករណីលើកលែងទៅម៉ាស៊ីនមេពីចម្ងាយ វាត្រូវបានណែនាំឱ្យបើកវាដើម្បីធ្វើឱ្យកំហុសដែលបានរាយការណ៍កាន់តែងាយស្រួលដោះស្រាយ។

Crash backtraces
----------------

.. warning::

    Crash backtraces មានប្រយោជន៍លុះត្រាតែពួកវាត្រូវបានកត់ត្រានៅក្នុង build ដែលមានផ្ទុក :ref:`debugging symbols <doc_introduction_to_the_buildsystem_debugging_symbols>`។
    Binary ផ្លូវការរបស់ Godot មិនមានផ្ទុក debugging symbols ទេ ដូច្នេះអ្នកត្រូវតែ compile editor ផ្ទាល់ខ្លួន ឬ export template binary ដើម្បីទទួលបាន crash backtraces ដែលមានប្រយោជន៍។

នៅពេលគម្រោងគាំង crash backtrace ត្រូវបានបោះពុម្ពទៅ standard error stream។ នេះគឺជារូបរាងដែលវាអាចមើលទៅនៅក្នុង build ដែលមាន debug symbols៖

.. code-block:: none

    ================================================================
    handle_crash: Program crashed with signal 4
    Engine version: Godot Engine v4.5.beta.custom_build (6c9aa4c7d3b9b91cd50714c40eeb234874df7075)
    Dumping the backtrace. Please include this when reporting the bug to the project developer.
    [1] /lib64/libc.so.6(+0x1a070) [0x7f6e5e277070] (??:0)
    [2] godot() [0x4da3358] (/path/to/godot/core/core_bind.cpp:336 (discriminator 2))
    [3] godot() [0xdf5f2f] (/path/to/godot/modules/gdscript/gdscript.h:591)
    [4] godot() [0xbffd46] (/path/to/godot/modules/gdscript/gdscript.cpp:2065 (discriminator 1))
    [5] godot() [0x30f2ea4] (/path/to/godot/core/variant/variant.h:870)
    [6] godot() [0x550d4e1] (/path/to/godot/core/object/object.cpp:933)
    [7] godot() [0x30d996a] (/path/to/godot/scene/main/node.cpp:318 (discriminator 1))
    [8] godot() [0x3131a7f] (/path/to/godot/core/templates/hash_map.h:465)
    [9] godot() [0x424589] (/path/to/godot/platform/linuxbsd/os_linuxbsd.cpp:970)
    [10] /lib64/libc.so.6(+0x3575) [0x7f6e5e260575] (??:0)
    [11] /lib64/libc.so.6(__libc_start_main+0x88) [0x7f6e5e260628] (??:0)
    [12] godot() [0x464df5] (??:?)
    -- END OF C++ BACKTRACE --
    ================================================================
    GDScript backtrace (most recent call first):
        [0] _ready (res://test.gd:5)
    -- END OF GDSCRIPT BACKTRACE --
    ================================================================

ម្យ៉ាងវិញទៀត ដោយគ្មាន debug symbols វានឹងមើលទៅដូចនេះជំនួសវិញ៖

.. code-block:: none

    ================================================================
    handle_crash: Program crashed with signal 4
    Engine version: Godot Engine v4.5.beta.custom_build (6c9aa4c7d3b9b91cd50714c40eeb234874df7075)
    Dumping the backtrace. Please include this when reporting the bug to the project developer.
    [1] /lib64/libc.so.6(+0x1a070) [0x7fdfaf666070] (??:0)
    [2] godot() [0x4da3358] (??:0)
    [3] godot() [0xdf5f2f] (??:0)
    [4] godot() [0xbffd46] (??:0)
    [5] godot() [0x30f2ea4] (??:0)
    [6] godot() [0x550d4e1] (??:0)
    [7] godot() [0x30d996a] (??:0)
    [8] godot() [0x3131a7f] (??:0)
    [9] godot() [0x424589] (??:0)
    [10] /lib64/libc.so.6(+0x3575) [0x7fdfaf64f575] (??:0)
    [11] /lib64/libc.so.6(__libc_start_main+0x88) [0x7fdfaf64f628] (??:0)
    [12] godot() [0x464df5] (??:0)
    -- END OF C++ BACKTRACE --
    ================================================================
    GDScript backtrace (most recent call first):
        [0] _ready (res://test.gd:5)
    -- END OF GDSCRIPT BACKTRACE --
    ================================================================

backtrace នេះក៏ត្រូវបានកត់ត្រាទៅឯកសារសម្រាប់វគ្គបច្ចុប្បន្នផងដែរ ប៉ុន្តែវា **មិន** អាចមើលឃើញនៅក្នុងផ្ទាំង Output របស់ editor ទេ។ ដោយសារប្រព័ន្ធស្គ្រីបរបស់ម៉ាស៊ីនហ្គេមលែងដំណើរការទៀតហើយនៅពេលម៉ាស៊ីនហ្គេមកំពុងគាំង វាមិនអាចចូលប្រើវាពីស្គ្រីបនៅក្នុងវគ្គតែមួយបានទេ។ ទោះជាយ៉ាងណា អ្នកនៅតែអាចអាន crash backtrace នៅវគ្គបន្ទាប់ដោយផ្ទុកឯកសារកំណត់ហេតុ និងស្វែងរកខ្សែអក្សរ crash backtrace (``Program crashed with signal``) ដោយប្រើ :ref:`class_FileAccess`។ នេះអនុញ្ញាតឱ្យអ្នកចូលប្រើព័ត៌មាន backtrace សូម្បីតែបន្ទាប់ពីគាំងក៏ដោយ ដរាបណាអ្នកប្រើប្រាស់ចាប់ផ្តើមគម្រោងឡើងវិញ ហើយការកត់ត្រាឯកសារត្រូវបានបើក៖

.. code-block:: gdscript

    # This script can be made an autoload, so that it runs when the project starts.
    extends Node

    func _ready() -> void:
      var log_dir: String = String(ProjectSettings.get_setting("debug/file_logging/log_path")).get_base_dir()
      # Get the last log file by alphabetical order.
      # Since the timestamp is featured in the file name, it should always be the most recent
      # log file that was rotated. The non-timestamped log file is for the current session,
      # so we don't want to read that one.
      var last_log_file: String = log_dir.path_join(DirAccess.get_files_at(log_dir)[-1])
      var last_long_contents: String = FileAccess.get_file_as_string(last_log_file)

      var crash_begin_idx: int = last_long_contents.find("Program crashed with signal")
      if crash_begin_idx != -1:
          print("The previous session has crashed with the following backtrace:\n")
          print(last_long_contents.substr(crash_begin_idx))

អ្នកអាចប្ដូរសារដែលបង្ហាញនៅផ្នែកខាងលើនៃ backtrace តាមបំណងដោយប្រើការកំណត់គម្រោង **Debug > Settings > Crash Handler > Message**។ វាអាចត្រូវបានប្រើដើម្បីចង្អុលទៅ URL ឬអាសយដ្ឋានអ៊ីមែលដែលអ្នកប្រើប្រាស់អាចរាយការណ៍បញ្ហា។

ការបង្កើត custom loggers
------------------------

ចាប់តាំងពី Godot 4.5 មក វាអាចបង្កើត custom loggers បាន។ ការកត់ត្រាផ្ទាល់ខ្លួននេះអាចត្រូវបានប្រើសម្រាប់គោលបំណងជាច្រើន៖

- បង្ហាញ console ក្នុងហ្គេមជាមួយនឹងសារដូចគ្នាដែលបោះពុម្ពដោយម៉ាស៊ីនហ្គេម ដោយមិនចាំបាច់កែប្រែស្គ្រីបផ្សេងទៀតឡើយ។
- រាយការណ៍កំហុសដែលបានបោះពុម្ពពីម៉ាស៊ីនរបស់អ្នកលេងទៅកាន់ម៉ាស៊ីនមេពីចម្ងាយ។ នេះអាចធ្វើឱ្យអ្នកអភិវឌ្ឍន៍កាន់តែងាយស្រួលជួសជុលកំហុសនៅពេលហ្គេមត្រូវបានចេញផ្សាយរួចហើយ ឬអំឡុងពេល playtesting។
- រួមបញ្ចូលការនាំចេញ dedicated server ជាមួយវេទិកាត្រួតពិនិត្យ (monitoring platforms)។

custom logger អាចត្រូវបានចុះឈ្មោះដោយបង្កើតថ្នាក់ដែលទទួលមរតកពី :ref:`class_logger` បន្ទាប់មកបញ្ជូន instance នៃថ្នាក់នេះទៅ :ref:`OS.add_logger <class_OS_method_add_logger>` នៅក្នុងវិធីសាស្ត្រ :ref:`_init() <class_Object_private_method__init>` របស់ស្គ្រីប។ កន្លែងល្អដើម្បីធ្វើដូចនេះគឺ :ref:`autoload <doc_singletons_autoload>`។

ថ្នាក់ត្រូវតែកំណត់វិធីសាស្ត្រពីរ៖ :ref:`_log_message() <class_Logger_private_method__log_message>` និង :ref:`_log_error() <class_Logger_private_method__log_error>`។

នេះគឺជាឧទាហរណ៍ដំណើរការតិចតួចបំផុតនៃ custom logger ដោយបន្ថែមស្គ្រីបជា autoload៖

.. code-block:: gdscript

    extends Node

    class CustomLogger extends Logger:
        # Note that this method is not called for messages that use
        # `push_error()` and `push_warning()`, even though these are printed to stderr.
        func _log_message(message: String, error: bool) -> void:
            # Do something with `message`.
            # `error` is `true` for messages printed to the standard error stream (stderr) with `print_error()`.
            # Note that this method will be called from threads other than the main thread, possibly at the same
            # time, so you will need to have some kind of thread-safety as part of it, like a Mutex.
            pass

        func _log_error(
                function: String,
                file: String,
                line: int,
                code: String,
                rationale: String,
                editor_notify: bool,
                error_type: int,
                script_backtraces: Array[ScriptBacktrace]
        ) -> void:
            # Do something with the error. The error text is in `rationale`.
            # See the Logger class reference for details on other parameters.
            # Note that this method will be called from threads other than the main thread, possibly at the same
            # time, so you will need to have some kind of thread-safety as part of it, like a Mutex.
            pass

    # Use `_init()` to initialize the logger as early as possible, which ensures that messages
    # printed early are taken into account. However, even when using `_init()`, the engine's own
    # initialization messages are not accessible.
    func _init() -> void:
        OS.add_logger(CustomLogger.new())

សូមកត់សម្គាល់ថា ដើម្បីជៀសវាងការហៅត្រឡប់គ្មានទីបញ្ចប់ (infinite recursion) អ្នកមិនអាចប្រើ :ref:`print() <class_@GlobalScope_method_print>` និងវិធីសាស្ត្រពាក់ព័ន្ធរបស់វានៅក្នុង ``_log_message()`` បានទេ។ អ្នកក៏មិនអាចប្រើ :ref:`push_error() <class_@GlobalScope_method_push_error>` ឬ :ref:`push_warning() <class_@GlobalScope_method_push_warning>` នៅក្នុង ``_log_error()`` បានដែរ។ ការព្យាយាមធ្វើដូច្នេះនឹងបោះពុម្ពសារទៅកាន់ stream ដូចគ្នានឹងសារដើម។ សារនេះមិនអាចប្រើបាននៅក្នុង custom logger ទេ ដែលនេះជាអ្វីដែលការពារការហៅត្រឡប់គ្មានទីបញ្ចប់កុំឱ្យកើតឡើង៖

.. code-block:: none

    While attempting to print a message, another message was printed:
    ...

    While attempting to print an error, another error was printed:
    ...

.. seealso::

    អ្នកអាចរកឃើញឧទាហរណ៍នៃ console ក្នុងហ្គេមដែលបង្កើតដោយ custom logger នៅក្នុង
    `គម្រោងសាកល្បង Custom Logging <https://github.com/godotengine/godot-demo-projects/tree/master/misc/custom_logging>`__។
