.. _doc_profiler_perfetto:

Perfetto
========

.. seealso:: សូមមើល :ref:`ការណែនាំអំពី tracing profiler <doc_tracing_profilers>` សម្រាប់ព័ត៌មានបន្ថែម។

`Perfetto <https://perfetto.dev>`__ គឺជាប្រព័ន្ធតាមដានលំនាំដើមសម្រាប់ Android។ តាមពិត សេវាកម្មតាមដានប្រព័ន្ធរបស់វា
ត្រូវបានបញ្ចូលទៅក្នុងវេទិកានេះតាំងពី Android 9 មកម្ល៉េះ។

ការប្រើប្រាស់គំរូ Perfetto ផ្លូវការ
------------------------------------

ចាប់ពី Godot 4.7 តទៅ គំរូនាំចេញ Perfetto ត្រូវបានផ្តល់ជូនសម្រាប់រាល់ការចេញផ្សាយ Godot ដែលមានស្ថិរភាព ហើយអាច
ទាញយកបានពី `ទំព័រ GitHub Releases <https://github.com/godotengine/godot/releases/>`_។

ការប្រើប្រាស់គំរូបង្កើត Gradle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ចូលទៅកាន់ទំព័រចេញផ្សាយ ហើយទាញយកឯកសារចេញផ្សាយ ``Godot_v<godot_version>_android_source.perfetto.zip``
  ដែល ``godot_version`` ត្រូវគ្នានឹងកំណែនៃម៉ាស៊ីនដែលកំពុងប្រើប្រាស់។
- នៅក្នុងប្រអប់ **Project > Export** ត្រូវតែបើកដំណើរការ **Advanced Options** និង **Use Gradle Build**។
- ចង្អុល **Android Source Template** ទៅកាន់គំរូនាំចេញដែលបានទាញយក។

.. image:: img/cpp_profiler_perfetto_gradle_build_config.webp

អនុវត្តតាមការណែនាំនៅក្នុង :ref:`ផ្នែកការកំណត់រចនាសម្ព័ន្ធ <doc_profiler_perfetto_configuration>` ដើម្បី
ស្វែងយល់ពីរបៀបកំណត់រចនាសម្ព័ន្ធ និងបង្កើត trace។

ការប្រើប្រាស់គំរូបង្កើតដែលមិនមែនជា Gradle
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ចូលទៅកាន់ទំព័រចេញផ្សាយ ហើយទាញយកឯកសារចេញផ្សាយខាងក្រោម
  ដែល ``godot_version`` ត្រូវគ្នានឹងកំណែនៃម៉ាស៊ីនដែលកំពុងប្រើប្រាស់៖

  - ``Godot_v<godot_version>_android_debug.perfetto.apk`` (សម្រាប់ការបង្កើត debug)
  - ``Godot_v<godot_version>_android_release.perfetto.apk`` (សម្រាប់ការបង្កើត release)

- នៅក្នុងប្រអប់ **Project > Export**៖

  - **Advanced Options** ត្រូវតែបើកដំណើរការ
  - **Use Gradle Build** ត្រូវតែបិទ

- ចង្អុល **Custom Template** ទៅកាន់គំរូនាំចេញដែលបានទាញយក។

.. image:: img/cpp_profiler_perfetto_non_gradle_build_config.webp

អនុវត្តតាមការណែនាំនៅក្នុង :ref:`ផ្នែកការកំណត់រចនាសម្ព័ន្ធ <doc_profiler_perfetto_configuration>` ដើម្បី
ស្វែងយល់ពីរបៀបកំណត់រចនាសម្ព័ន្ធ និងបង្កើត trace។

ការបង្កើត Godot ផ្ទាល់ខ្លួនជាមួយការគាំទ្រ Perfetto
---------------------------------------------------

ពីថតឫស ``godot`` សូមដំណើរការស្គ្រីប python ខាងក្រោមដើម្បីដំឡើង
កំណែចុងក្រោយបំផុតនៃ Perfetto SDK នៅក្រោម ``thirdparty/perfetto``៖

.. code-block:: shell

    python misc/scripts/install_perfetto.py

បន្ទាប់មក បង្កើតគំរូ Android debug ឬ release សម្រាប់ស្ថាបត្យកម្មរបស់អ្នកដោយប្រើ
``scons`` (យោងតាម :ref:`ការចងក្រងសម្រាប់ Android <doc_compiling_for_android>`) ប៉ុន្តែ
បន្ថែមអាគុយម៉ង់ ``profiler=perfetto``។

.. note::

    ជាទូទៅ វាត្រូវបានណែនាំឱ្យវិភាគដំណើរការគំរូ release ព្រោះនោះគឺជា
    កំណែដែលអ្នកលេងរបស់អ្នកនឹងប្រើប្រាស់ ហើយវានឹងដំណើរការខុសពី
    ប្រភេទនៃការបង្កើតផ្សេងទៀត។ ទោះជាយ៉ាងណាក៏ដោយ ក្នុងករណី Android ពេលខ្លះវា
    អាចមានប្រយោជន៍ក្នុងការប្រើគំរូ debug ព្រោះ Godot អាចធ្វើការបំបាត់កំហុសពីចម្ងាយ (remote debugging)
    បានតែហ្គេមដែលនាំចេញពីគំរូ debug ប៉ុណ្ណោះ។

ឧទាហរណ៍ ដើម្បីបង្កើតគំរូ release សម្រាប់ arm64៖

.. code-block:: shell

    scons platform=android target=template_release arch=arm64 generate_android_binaries=yes profiler=perfetto

.. _doc_profiler_perfetto_configuration:

ការកំណត់រចនាសម្ព័ន្ធ
---------------------

Perfetto តម្រូវឱ្យមានឯកសារកំណត់រចនាសម្ព័ន្ធដើម្បីប្រាប់វាថាត្រូវតាមដានព្រឹត្តិការណ៍ណាខ្លះ។

បង្កើតឯកសារមួយឈ្មោះ ``godot.config`` ជាមួយខ្លឹមសារនេះ៖

.. code-block:: text

    # Trace for 10 seconds.
    duration_ms: 10000

    buffers {
        size_kb: 32768
        fill_policy: RING_BUFFER
    }

    # Write to file once every second to prevent overflowing the buffer.
    write_into_file: true
    file_write_period_ms: 1000

    # Track events in the "godot" category.
    data_sources {
        config {
            name: "track_event"
            track_event_config {
                enabled_categories: "godot"
            }
        }
    }

.. note::

    Godot កត់ត្រាព្រឹត្តិការណ៍តាមដានពីរប្រភេទ៖

    - **godot**៖ ប្រើសម្រាប់កត់ត្រាព្រឹត្តិការណ៍ម៉ាស៊ីន Godot។ នេះត្រូវបានប្រើសម្រាប់ការវិភាគដំណើរការ។
      បន្ទុកនៃការតាមដានព្រឹត្តិការណ៍មិនគួរប៉ះពាល់ដល់ដំណើរការគួរឱ្យកត់សម្គាល់ទេ។
      នេះគួរតែជារបៀបតាមដានធម្មតាសម្រាប់អ្នកអភិវឌ្ឍន៍ភាគច្រើន។
    - **godot_scripting**៖ ប្រើសម្រាប់កត់ត្រាព្រឹត្តិការណ៍ស្គ្រីប Godot។
      នេះគឺជាប្រភេទយឺត ព្រោះវាវិភាគតក្កវិជ្ជាស្គ្រីបហ្គេមទាំងមូល។
      នេះត្រូវបានប្រើសម្រាប់ការយល់ដឹងអំពីកូដ / ការបំបាត់កំហុស / ការស្វែងរកអ្វីដែលបណ្តាលឱ្យមានការរអាក់ហ្វ្រេម (frame hitch)។
      ដំណើរការគឺយឺតជាងមុនច្រើន ប៉ុន្តែវាជួយស្វែងរកការហៅអនុគមន៍ដែលមានបញ្ហាមួយដែលត្រូវបានលាក់បាំង។

ការកត់ត្រា trace
----------------

ចុងក្រោយ ចាប់ផ្ដើមហ្គេមរបស់អ្នកនៅលើឧបករណ៍ Android ដោយប្រើគំរូនាំចេញដែលអ្នកបាន
បង្កើតពីមុន។

នៅពេលអ្នករួចរាល់ដើម្បីកត់ត្រា trace (ឧទាហរណ៍ នៅពេលអ្នកបានឈានដល់ផ្នែកនៃ
ហ្គេមរបស់អ្នកដែលកំពុងបង្ហាញបញ្ហាដំណើរការ) អ្នកអាច
ប្រើ `ស្គ្រីបនេះពីឃ្លាំង GitHub របស់ Perfetto <https://github.com/google/perfetto/blob/main/tools/record_android_trace>`_។

.. code-block:: shell

    ./record_android_trace -c /path/to/godot.config

វានឹងកត់ត្រារយៈពេល 10 វិនាទី (តាមការកំណត់រចនាសម្ព័ន្ធ) ឬរហូតដល់អ្នកចុច
:kbd:`Ctrl + C`។

ការពិនិត្យមើល trace
-------------------

ភ្លាមៗនៅពេលដែលស្គ្រីបនោះបិទ វានឹងបើក Perfetto UI នៅក្នុងកម្មវិធីរុករកបណ្តាញ។

ដើម្បីមើលព្រឹត្តិការណ៍ Godot សូមពង្រីកជួរសម្រាប់កម្មវិធីរបស់អ្នកដោយចុចលើ
Android *Unique Name* / *Package Name* / *App ID* របស់វា (Perfetto ក៏នឹងរួមបញ្ចូលព្រឹត្តិការណ៍មួយចំនួនពីសេវាកម្មប្រព័ន្ធ
នៅក្នុង trace ផងដែរ)។

.. image:: img/cpp_profiler_perfetto.webp

បន្ទាប់មកអ្នកអាចប្រើគ្រាប់ចុច ``WASD`` ដើម្បីរុករកក្រាហ្វ៖

- ចុច :kbd:`A` ឬ :kbd:`D` ដើម្បីផ្លាស់ទីទៅមុខ ឬថយក្រោយតាមបន្ទាត់ពេលវេលា
- ចុច :kbd:`W` ឬ :kbd:`S` ដើម្បីពង្រីក ឬបង្រួម

អ្នកប្រហែលជាត្រូវពង្រីកបន្តិចមុនពេលអ្នកអាចមើលឃើញព្រឹត្តិការណ៍នីមួយៗ
ពី Godot។

ដើម្បីស្វែងយល់បន្ថែម សូមមើល
`ឯកសារណែនាំ Perfetto UI <https://perfetto.dev/docs/visualization/perfetto-ui>`_។
