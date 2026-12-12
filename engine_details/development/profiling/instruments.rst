.. _doc_profiler_instruments:

Instruments
===========

.. seealso:: សូមមើល :ref:`ការណែនាំអំពី sampling profiler <doc_sampling_profilers>`
             និង :ref:`ការណែនាំអំពី tracing profiler <doc_tracing_profilers>` សម្រាប់
             ព័ត៌មានបន្ថែម។

- បើក `Xcode <https://developer.apple.com/xcode/>`__។
  ជ្រើសរើស **Open Developer Tool** - **Instruments** ពីម៉ឺនុយកម្មវិធី **Xcode**៖
- ចុចពីរដងលើ **Time Profiler** នៅក្នុងផ្ទាំង **Instruments**៖

.. image:: img/cpp_profiler_xcode_menu.png

- នៅក្នុងផ្ទាំង Time Profiler សូមចុចលើម៉ឺនុយ **Target** ជ្រើសរើស **Choose target...**
  ហើយបញ្ជាក់ផ្លូវទៅកាន់ Godot binary, អាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា, និងអថេរបរិស្ថាន
  នៅក្នុងផ្ទាំងបន្ទាប់។

.. image:: img/cpp_profiler_time_profiler.png

- អ្នកក៏អាចភ្ជាប់ Time Profiler ទៅកាន់ដំណើរការដែលកំពុងដំណើរការដោយជ្រើសរើសវាពីម៉ឺនុយ **Target**
  ផងដែរ។

- ចុចប៊ូតុង **Start an immediate mode recording** ដើម្បីចាប់ផ្ដើមវិភាគដំណើរការ។

.. image:: img/cpp_profiler_time_profiler_record.png

- អនុវត្តសកម្មភាពដែលអ្នកចង់វិភាគដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល ឬគម្រោង។ នៅពេលអ្នករួចរាល់
  សូមចុចប៊ូតុង **Stop**។

- រង់ចាំឱ្យលទ្ធផលបង្ហាញឡើង។
- នៅផ្នែកខាងក្រោមនៃផ្ទាំង អ្នកនឹងឃើញ call tree សម្រាប់ CPU threads ទាំងអស់ដែលបានចាប់ផ្ដើម និង
  ទិដ្ឋភាពទូទៅ **Heaviest Stack Trace**។
- ជ្រើសរើស **Hide system libraries** នៅក្នុងម៉ឺនុយ **Call Tree** (នៅផ្នែកខាងក្រោមនៃផ្ទាំង) ដើម្បី
  ដកម៉ូឌុលខាងក្រៅចេញ។
- អ្នកអាចប្រើបន្ទាត់ពេលវេលានៅផ្នែកខាងលើនៃផ្ទាំងដើម្បីបង្ហាញព័ត៌មានលម្អិតសម្រាប់រយៈពេលជាក់លាក់។

.. image:: img/cpp_profiler_time_profiler_result.png
