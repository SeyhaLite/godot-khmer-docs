.. _doc_output_panel:

ផ្ទាំង Output (Output panel)
============================

ផ្ទាំង output មានទីតាំងនៅផ្នែកខាងក្រោមនៃអេក្រង់។ ចុចលើ **Output** ដើម្បីបើកវា។

.. image:: img/overview_output.webp

ផ្ទាំង output ផ្តល់នូវមុខងារជាច្រើនដើម្បីធ្វើឱ្យការមើលអត្ថបទដែលបានបោះពុម្ព (printed) ដោយ
គម្រោង (និង editor) កាន់តែងាយស្រួល។

.. note::

    ផ្ទាំង output បើកដោយស្វ័យប្រវត្តិនៅពេលដំណើរការគម្រោងតាមលំនាំដើម។
    អ្នកអាចគ្រប់គ្រងឥរិយាបថនេះដោយផ្លាស់ប្តូរការកំណត់ editor **Run > Bottom Panel > Action on Play**។

ប្រភេទសារ (Message categories)
-------------------------------

មានប្រភេទសារចំនួនបួនដែលអាចប្រើបាន៖

- **Log:** សារស្តង់ដារដែលបានបោះពុម្ពដោយគម្រោង។ បង្ហាញជាពណ៌ស ឬខ្មៅ
  (អាស្រ័យលើ theme របស់ editor)។
- **Error:** សារដែលបានបោះពុម្ពដោយគម្រោង ឬ editor ដែលបង្ហាញពីការបរាជ័យ
  ណាមួយ។ បង្ហាញជាពណ៌ក្រហម។
- **Warning:** សារដែលបានបោះពុម្ពដោយគម្រោង ឬ editor ដែលរាយការណ៍អំពីព័ត៌មានសំខាន់ៗ
  ប៉ុន្តែមិនបង្ហាញពីការបរាជ័យឡើយ។ បង្ហាញជាពណ៌លឿង។
- **Editor:** សារដែលបានបោះពុម្ពដោយ editor ដែលជាធម្មតាមានបំណងធ្វើជាដាននៃ
  សកម្មភាព undo/redo។ បង្ហាញជាពណ៌ប្រផេះ។

ការត្រងសារ (Filtering messages)
--------------------------------

ដោយចុចលើប៊ូតុងនៅខាងស្តាំ អ្នកអាចលាក់ប្រភេទសារមួយចំនួនបាន។
វិធីនេះអាចធ្វើឱ្យកាន់តែងាយស្រួលក្នុងការស្វែងរកសារជាក់លាក់ដែលអ្នកកំពុងស្វែងរក។

អ្នកក៏អាចត្រងសារតាមខ្លឹមសារអត្ថបទរបស់ពួកវាដោយប្រើប្រអប់ **Filter Messages**
នៅផ្នែកខាងក្រោមនៃផ្ទាំង Output។

ការសម្អាតសារ (Clearing messages)
---------------------------------

នៅពេលដំណើរការគម្រោង សារដែលមានស្រាប់ត្រូវបានសម្អាតដោយស្វ័យប្រវត្តិតាមលំនាំដើម។ នេះ
ត្រូវបានគ្រប់គ្រងដោយការកំណត់ editor **Run > Output > Always Clear Output on Play**។
លើសពីនេះ អ្នកអាចសម្អាតសារដោយដៃបានដោយចុចលើរូបតំណាង "ជក់សម្អាត" (cleaning brush)
នៅជ្រុងខាងស្តាំផ្នែកខាងលើនៃផ្ទាំង Output។

.. _doc_output_panel_printing_messages:

ការបោះពុម្ពសារ (Printing messages)
----------------------------------

មានវិធីសាស្ត្រជាច្រើនដើម្បីបោះពុម្ពសារ៖

- :ref:`print() <class_@GlobalScope_method_print>`: បោះពុម្ពសារមួយ។
  វិធីសាស្ត្រនេះទទួលយក arguments ច្រើនដែលត្រូវបានភ្ជាប់គ្នានៅពេលបោះពុម្ព។
  វិធីសាស្ត្រនេះមាន variants ដែលបំបែក arguments ដោយប្រើ tabs និង spaces រៀងគ្នា៖
  :ref:`printt() <class_@GlobalScope_method_printt>` និង :ref:`prints() <class_@GlobalScope_method_prints>`។
- :ref:`print_rich() <class_@GlobalScope_method_print_rich>`: ដូចគ្នាទៅនឹង ``print()`` ដែរ
  ប៉ុន្តែ BBCode អាចត្រូវបានប្រើដើម្បីធ្វើទ្រង់ទ្រាយអត្ថបទដែលត្រូវបានបោះពុម្ព (សូមមើលខាងក្រោម)។
- :ref:`push_error() <class_@GlobalScope_method_push_error>`: បោះពុម្ពសារកំហុស (error message)។
  នៅពេលកំហុសត្រូវបានបោះពុម្ពនៅក្នុងគម្រោងដែលកំពុងដំណើរការ វាត្រូវបានបង្ហាញនៅក្នុងផ្ទាំង **Debugger > Errors**
  ជំនួសវិញ។
- :ref:`push_warning() <class_@GlobalScope_method_push_warning>`: បោះពុម្ពសារព្រមាន (warning message)។
  នៅពេលការព្រមានត្រូវបានបោះពុម្ពនៅក្នុងគម្រោងដែលកំពុងដំណើរការ វាត្រូវបានបង្ហាញនៅក្នុងផ្ទាំង **Debugger > Errors**
  ជំនួសវិញ។

សម្រាប់ករណីប្រើប្រាស់ដែលស្មុគស្មាញជាងនេះ វិធីសាស្ត្រទាំងនេះអាចត្រូវបានប្រើ៖

- :ref:`print_verbose() <class_@GlobalScope_method_print_verbose>`: ដូចគ្នាទៅនឹង ``print()`` ដែរ
  ប៉ុន្តែបោះពុម្ពតែនៅពេល verbose mode ត្រូវបានបើកនៅក្នុង Project Settings
  ឬគម្រោងត្រូវបានដំណើរការជាមួយ command line argument ``--verbose`` ប៉ុណ្ណោះ។
- :ref:`printerr() <class_@GlobalScope_method_printerr>`: ដូចគ្នាទៅនឹង ``print()`` ដែរ
  ប៉ុន្តែបោះពុម្ពទៅកាន់ standard error stream ជំនួសឱ្យ standard output stream។
  ``push_error()`` គួរតែត្រូវបានជ្រើសរើសប្រើក្នុងករណីភាគច្រើន។
- :ref:`printraw() <class_@GlobalScope_method_printraw>`: ដូចគ្នាទៅនឹង ``print()`` ដែរ
  ប៉ុន្តែបោះពុម្ពដោយគ្មានបន្ទាត់ទទេនៅខាងចុង។ នេះគឺជាវិធីសាស្ត្រតែមួយគត់
  ដែល **មិន** បោះពុម្ពទៅកាន់ផ្ទាំង Output របស់ editor ឡើយ។
  វាបោះពុម្ពទៅកាន់ standard output stream *តែប៉ុណ្ណោះ* ដែលមានន័យថាវានៅតែត្រូវបានរួមបញ្ចូល
  នៅក្នុង file logging។
- :ref:`print_debug() <class_@GDScript_method_print_debug>`: ដូចគ្នាទៅនឹង ``print()`` ដែរ
  ប៉ុន្តែបន្ថែម stack frame បច្ចុប្បន្ននៅលើបន្ទាត់ថ្មីនៅខាងចុង។ គាំទ្រតែនៅពេល
  ដំណើរការពី editor ឬនៅពេលគម្រោងត្រូវបាន export ក្នុង debug mode ប៉ុណ្ណោះ។
- :ref:`print_stack() <class_@GDScript_method_print_stack>`: បោះពុម្ព stack trace
  ពីទីតាំងបច្ចុប្បន្ន។ គាំទ្រតែនៅពេលដំណើរការពី editor
  ឬនៅពេលគម្រោងត្រូវបាន export ក្នុង debug mode ប៉ុណ្ណោះ។
- :ref:`print_tree() <class_Node_method_print_tree>`: បោះពុម្ព scene tree
  ធៀបនឹង node បច្ចុប្បន្ន។ មានប្រយោជន៍សម្រាប់ការបំបាត់កំហុសរចនាសម្ព័ន្ធ node ដែលបង្កើតនៅពេល runtime។
- :ref:`print_tree_pretty() <class_Node_method_print_tree_pretty>`: ដូចគ្នាទៅនឹង
  ``print_tree()`` ដែរ ប៉ុន្តែជាមួយតួអក្សរ Unicode សម្រាប់រូបរាងដូចដើមឈើកាន់តែស្អាត។ វាពឹងផ្អែកលើ
  `box-drawing characters <https://en.wikipedia.org/wiki/Box-drawing_characters>`__
  ដូច្នេះវាប្រហែលជាមិនបង្ហាញបានត្រឹមត្រូវជាមួយពុម្ពអក្សរទាំងអស់នោះទេ។

ដើម្បីទទួលបានសមត្ថភាពធ្វើទ្រង់ទ្រាយកាន់តែខ្ពស់ សូមពិចារណាប្រើ
:ref:`doc_gdscript_printf` រួមជាមួយមុខងារបោះពុម្ពខាងលើ។

.. seealso::

    មុខងារ logging របស់ engine ត្រូវបានគ្របដណ្តប់នៅក្នុងឯកសារ :ref:`logging <doc_logging>`។

.. _doc_output_panel_printing_rich_text:

ការបោះពុម្ព rich text
~~~~~~~~~~~~~~~~~~~~~

ដោយប្រើ :ref:`print_rich() <class_@GlobalScope_method_print_rich>` អ្នកអាចបោះពុម្ព
rich text ទៅកាន់ផ្ទាំង Output របស់ editor និង standard output (អាចមើលឃើញនៅពេលអ្នកប្រើប្រាស់
ដំណើរការគម្រោងពី terminal)។ នេះដំណើរការដោយការបម្លែង BBCode ទៅជា
`ANSI escape codes <https://en.wikipedia.org/wiki/ANSI_escape_code>`__ ដែល terminal យល់។

នៅក្នុង editor output ស្លាក BBCode ទាំងអស់ត្រូវបានទទួលស្គាល់ដូចធម្មតា។ នៅក្នុង terminal output
មានតែស្លាក BBCode មួយផ្នែកតូចប៉ុណ្ណោះដែលនឹងដំណើរការ ដូចដែលបានចងក្រងនៅក្នុងការពិពណ៌នាវិធីសាស្ត្រ ``print_rich()``
ដែលបានភ្ជាប់ខាងលើ។ នៅក្នុង terminal ពណ៌នឹងមើលទៅខុសគ្នាអាស្រ័យលើ theme របស់អ្នកប្រើប្រាស់
ខណៈដែលពណ៌នៅក្នុង editor នឹងប្រើពណ៌ដូចគ្នាទៅនឹងពណ៌នៅក្នុងគម្រោង។

.. note::

    ការគាំទ្រ ANSI escape code ប្រែប្រួលទៅតាម terminal emulators។ ពណ៌ពិតប្រាកដ
    ដែលបង្ហាញនៅក្នុង terminal output ក៏អាស្រ័យលើ terminal theme ដែលជ្រើសរើសដោយអ្នកប្រើប្រាស់ផងដែរ។
