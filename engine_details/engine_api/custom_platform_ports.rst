.. _doc_custom_platform_ports:

ការ Port ទៅកាន់វេទិកាផ្ទាល់ខ្លួន (Custom platform ports)
========================================================

ស្រដៀងគ្នាទៅនឹង :ref:`doc_custom_modules_in_cpp` ដែរ ស្ថាបត្យកម្មពហុវេទិការបស់ Godot
ត្រូវបានរចនាឡើងតាមរបៀបដែលអនុញ្ញាតឱ្យបង្កើត platform ports ដោយមិនចាំបាច់កែប្រែ
កូដប្រភពដែលមានស្រាប់ណាមួយឡើយ។

ឧទាហរណ៍មួយនៃ custom platform port ដែលត្រូវបានចែកចាយដោយឯករាជ្យពីម៉ាស៊ីន
គឺ `FRT <https://github.com/efornara/frt>`__ ដែលផ្តោតលើកុំព្យូទ័រ single-board។
សូមចំណាំថា platform port នេះបច្ចុប្បន្នផ្តោតលើ Godot 3.x; ដូច្នេះហើយ
វាមិនប្រើប្រាស់អរូបីកម្ម :ref:`class_DisplayServer` ដែលជាមុខងារថ្មីនៅក្នុង Godot 4 នោះទេ។

មូលហេតុមួយចំនួនដើម្បីបង្កើត custom platform ports អាចមានដូចជា៖

- អ្នកចង់ port ហ្គេមរបស់អ្នកទៅកាន់ម៉ាស៊ីនហ្គេម (consoles)
  (សូមមើលផងដែរនូវ `គេហទំព័រ Godot អំពីការគាំទ្រ console <https://godotengine.org/consoles/>`_)
  ប៉ុន្តែចង់សរសេរស្រទាប់វេទិកាដោយខ្លួនឯង។ នេះគឺជាដំណើរការដ៏វែងឆ្ងាយ និងលំបាក ព្រោះវា
  តម្រូវឱ្យមានការចុះហត្ថលេខាលើ NDA ជាមួយក្រុមហ៊ុនផលិត console ប៉ុន្តែវាអនុញ្ញាតឱ្យអ្នកមាន
  ការគ្រប់គ្រងពេញលេញលើដំណើរការ porting ទៅកាន់ console។
- អ្នកចង់ port Godot ទៅកាន់វេទិកាពិសេស (exotic platform) ដែលបច្ចុប្បន្នមិនទាន់មានការគាំទ្រ។

ប្រសិនបើអ្នកមានសំណួរអំពីការបង្កើត custom platform port សូមសួរនៅក្នុង
ឆានែល ``#platforms`` នៃ
`Godot Contributors Chat <https://chat.godotengine.org/channel/platforms>`__។

.. note::

    Godot គឺជាម៉ាស៊ីនទំនើបដែលមានតម្រូវការផ្នែកធនធានទំនើប។ ទោះបីជាអ្នកគ្រាន់តែ
    មានបំណងដំណើរការគម្រោង 2D សាមញ្ញនៅលើវេទិកាគោលដៅក៏ដោយ វានៅតែត្រូវការ
    ទំហំអង្គចងចាំ (memory) ដែលធ្វើឱ្យវាមិនអាចដំណើរការបាននៅលើ console ចាស់ៗភាគច្រើន។
    ជាឯកសារយោង នៅក្នុង Godot 4 គម្រោងទទេដែលគ្មានអ្វីមើលឃើញត្រូវការ
    RAM ប្រហែល 100 MB ដើម្បីដំណើរការនៅលើ Linux (50 MB ក្នុង headless mode)។

    ប្រសិនបើអ្នកចង់ដំណើរការ Godot នៅលើវេទិកាដែលមានកម្រិតអង្គចងចាំតឹងតែងខ្លាំង កំណែ Godot ចាស់ៗ
    មានតម្រូវការអង្គចងចាំទាបជាង។ ដំណើរការ porting គឺ
    ស្រដៀងគ្នា លើកលែងតែ :ref:`class_DisplayServer` មិនត្រូវបានបំបែក
    ចេញពី singleton :ref:`class_OS` នោះទេ។

Platform ports ផ្លូវការ
-----------------------

Platform ports ផ្លូវការអាចត្រូវបានប្រើជាឯកសារយោងនៅពេលបង្កើត custom platform port៖

- `Windows <https://github.com/godotengine/godot/tree/master/platform/windows>`__
- `macOS <https://github.com/godotengine/godot/tree/master/platform/macos>`__
- `Linux/\*BSD <https://github.com/godotengine/godot/tree/master/platform/linuxbsd>`__
- `Android <https://github.com/godotengine/godot/tree/master/platform/android>`__
- `iOS <https://github.com/godotengine/godot/tree/master/platform/ios>`__
- `Web <https://github.com/godotengine/godot/tree/master/platform/web>`__

ខណៈពេលដែលកូដវេទិកាជាធម្មតាមានលក្ខណៈឯករាជ្យ ក៏មានករណីលើកលែងចំពោះវិធាននេះដែរ។
ឧទាហរណ៍ កម្មវិធីបញ្ជាសំឡេង (audio drivers) ដែលត្រូវបានចែករំលែកនៅទូទាំងវេទិកាជាច្រើន និង
កម្មវិធីបញ្ជាបង្ហាញរូបភាព (rendering drivers) មានទីតាំងនៅក្នុង
`ថត drivers/ <https://github.com/godotengine/godot/tree/master/drivers>`__
នៃកូដប្រភព Godot។

ការបង្កើត custom platform port
------------------------------

ការបង្កើត custom platform port គឺជាការងារដ៏ធំមួយដែលតម្រូវឱ្យមានចំណេះដឹងជាមុន
អំពី SDK របស់វេទិកានោះ។ អាស្រ័យលើមុខងារដែលអ្នកត្រូវការ
ទំហំការងារដែលត្រូវការអាចប្រែប្រួល៖

មុខងារចាំបាច់របស់ platform port
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

យ៉ាងហោចណាស់ platform port ត្រូវតែមាន methods ពី singleton :ref:`class_OS`
ដែលបានអនុវត្តរួចរាល់ ដើម្បីអាច build និងប្រើប្រាស់សម្រាប់ប្រតិបត្តិការ headless បាន។
រូបភាពវ៉ិចទ័រ ``logo.svg`` (32×32) ក៏ត្រូវតែមាននៅក្នុងថតវេទិកាផងដែរ។
រូបសញ្ញានេះត្រូវបានបង្ហាញនៅក្នុងផ្ទាំង Export សម្រាប់ export preset នីមួយៗ
ដែលផ្តោតលើវេទិកានោះ។

សូមមើល `ការអនុវត្តនេះ <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/os_linuxbsd.cpp>`__
សម្រាប់វេទិកា Linux/\*BSD ជាឧទាហរណ៍។ សូមមើលផងដែរនូវ
`OS singleton header <https://github.com/godotengine/godot/blob/master/core/os/os.h>`__
ជាឯកសារយោង។

.. note::

    ប្រសិនបើវេទិកាគោលដៅរបស់អ្នកមានលក្ខណៈដូច UNIX (UNIX-like) សូមពិចារណាការស្នង (inherit) ពី class ``OS_Unix``
    ដើម្បីឱ្យការងារភាគច្រើនត្រូវបានធ្វើដោយស្វ័យប្រវត្តិ។

    ប្រសិនបើវេទិកាមិនមែនជា UNIX-like ទេ អ្នកអាចប្រើ
    `Windows port <https://github.com/godotengine/godot/blob/master/platform/windows/os_windows.cpp>`__
    ជាឯកសារយោង។

**ឯកសារ detect.py**

ឯកសារ ``detect.py`` ត្រូវតែត្រូវបានបង្កើតនៅក្នុងថតរបស់វេទិកា ដោយមាន methods ទាំងអស់
ត្រូវបានអនុវត្ត។ ឯកសារនេះត្រូវបានទាមទារសម្រាប់ SCons ដើម្បីរកឃើញវេទិកានេះជា
ជម្រើសត្រឹមត្រូវសម្រាប់ការ compile។ សូមមើល
`ឯកសារ detect.py <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/detect.py>`__
សម្រាប់វេទិកា Linux/\*BSD ជាឧទាហរណ៍។

Methods ទាំងអស់គួរតែត្រូវបានអនុវត្តនៅក្នុង ``detect.py`` ដូចខាងក្រោម៖

- ``is_active()``៖ អាចប្រើដើម្បីបិទការ build សម្រាប់វេទិកាមួយជាបណ្ដោះអាសន្ន។
  ជាទូទៅវាគួរតែត្រឡប់ ``True`` ជានិច្ច។
- ``get_name()``៖ ត្រឡប់ឈ្មោះដែលអ្នកប្រើប្រាស់អាចមើលឃើញរបស់វេទិកាជា string។
- ``can_build()``៖ ត្រឡប់ ``True`` ប្រសិនបើប្រព័ន្ធម៉ាស៊ីនមេ (host system) អាច build សម្រាប់
  វេទិកាគោលដៅបាន និង ``False`` ក្នុងករណីផ្សេងទៀត។ កុំដាក់ការពិនិត្យដែលយឺតនៅទីនេះ ព្រោះវាត្រូវបាន
  សួរនៅពេលអ្នកប្រើប្រាស់ស្នើសុំបញ្ជីវេទិកា។ សូមប្រើ
  ``configure()`` សម្រាប់ការពិនិត្យ dependency ទូលំទូលាយជំនួសវិញ។
- ``get_opts()``៖ ត្រឡប់បញ្ជីនៃជម្រើស SCons build ដែលអាចកំណត់ដោយ
  អ្នកប្រើប្រាស់សម្រាប់វេទិកានេះ។
- ``get_flags()``៖ ត្រឡប់បញ្ជីនៃ SCons flags ដែលត្រូវបានបដិសេធ (overridden) សម្រាប់វេទិកានេះ។
- ``configure()``៖ អនុវត្តការកំណត់រចនាសម្ព័ន្ធ build ដូចជាការជ្រើសរើសជម្រើស compiler
  អាស្រ័យលើជម្រើស SCons ដែលបានជ្រើសរើស។

មុខងារបន្ថែម (ជម្រើស) របស់ platform port
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

នៅក្នុងការអនុវត្តជាក់ស្តែង ប្រតិបត្តិការ headless មិនគ្រប់គ្រាន់ទេ ប្រសិនបើអ្នកចង់ឃើញអ្វីមួយនៅលើ
អេក្រង់ និងគ្រប់គ្រងឧបករណ៍បញ្ចូល (input devices)។ អ្នកក៏ប្រហែលជាចង់បានសំឡេងចេញ (audio output) សម្រាប់ហ្គេមភាគច្រើនផងដែរ។

*តំណភ្ជាប់មួយចំនួននៅលើបញ្ជីនេះចង្អុលទៅកាន់ការអនុវត្តវេទិកា Linux/\*BSD ជាឯកសារយោង។*

- `DisplayServers <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/x11/display_server_x11.cpp>`__ មួយ ឬច្រើន
  ដែលមាន windowing methods ត្រូវបានអនុវត្ត។ DisplayServer ក៏គ្របដណ្តប់លើមុខងារដូចជា
  ការគាំទ្រ mouse ការគាំទ្រ touchscreen និង tablet driver (សម្រាប់ការបញ្ចូលដោយប៊ិច)។
  សូមមើល
  `DisplayServer singleton header <https://github.com/godotengine/godot/blob/master/servers/display/display_server.h>`__
  ជាឯកសារយោង។

  - សម្រាប់វេទិកាដែលមិនមានការគាំទ្រ windowing ពេញលេញ (ឬប្រសិនបើវាមិនពាក់ព័ន្ធ
    សម្រាប់ port ដែលអ្នកកំពុងបង្កើត) មុខងារ windowing ភាគច្រើនអាចទុកចោលដោយមិនបាច់អនុវត្តភាគច្រើនបាន។
    មុខងារទាំងនេះអាចត្រូវបានបង្កើតឡើងដើម្បីពិនិត្យមើលតែថាតើ window ID គឺជា
    ``MAIN_WINDOW_ID`` ឬអត់ ហើយប្រតិបត្តិការជាក់លាក់ដូចជាការប្តូរទំហំ (resizing) អាចភ្ជាប់ទៅនឹង
    មុខងារគុណភាពបង្ហាញអេក្រង់របស់វេទិកា (ប្រសិនបើពាក់ព័ន្ធ)។ រាល់ការប៉ុនប៉ងបង្កើត
    ឬកែសម្រួល window IDs ផ្សេងទៀតអាចត្រូវបានបដិសេធ។
- *ប្រសិនបើវេទិកាគោលដៅគាំទ្រ graphics APIs ដែលពាក់ព័ន្ធ៖* Rendering
  context សម្រាប់ `Vulkan <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/x11/rendering_context_driver_vulkan_x11.cpp>`__,
  `Direct3D 12 <https://github.com/godotengine/godot/blob/master/drivers/d3d12/rendering_context_driver_d3d12.cpp>`__,
  `OpenGL 3.3 ឬ OpenGL ES 3.0 <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/x11/gl_manager_x11.cpp>`__។
- កម្មវិធីគ្រប់គ្រងការបញ្ចូល (input handlers) សម្រាប់ `ក្តារចុច <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/x11/key_mapping_x11.cpp>`__
  និង `controller <https://github.com/godotengine/godot/blob/master/drivers/sdl/joypad_sdl.cpp>`__។
- `Audio drivers <https://github.com/godotengine/godot/blob/master/drivers/pulseaudio/audio_driver_pulseaudio.cpp>`__ មួយ ឬច្រើន។
  Audio driver អាចស្ថិតនៅក្នុងថត ``platform/`` (នេះត្រូវបានធ្វើសម្រាប់
  វេទិកា Android និង Web) ឬនៅក្នុងថត ``drivers/`` ប្រសិនបើវេទិកាជាច្រើន
  អាចប្រើប្រាស់ audio driver នេះ។ សូមមើល
  `AudioServer singleton header <https://github.com/godotengine/godot/blob/master/servers/audio/audio_server.h>`__
  ជាឯកសារយោង។
- `Crash handler <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/crash_handler_linuxbsd.cpp>`__
  សម្រាប់បង្ហាញ crash backtraces នៅពេលហ្គេមគាំង។ នេះអនុញ្ញាតឱ្យការដោះស្រាយបញ្ហាកាន់តែងាយស្រួល
  នៅលើវេទិកាដែល logs មិនងាយស្រួលចូលមើល។
- `Text-to-speech driver <https://github.com/godotengine/godot/blob/master/platform/linuxbsd/tts_linux.cpp>`__
  (សម្រាប់មុខងារភាពងាយស្រួលប្រើប្រាស់ / accessibility)។
- `Export handler <https://github.com/godotengine/godot/tree/master/platform/linuxbsd/export>`__
  (សម្រាប់ការ export ចេញពី editor រួមទាំង :ref:`doc_one-click_deploy`)។
  មិនចាំបាច់ទេ ប្រសិនបើអ្នកមានបំណង export តែឯកសារ PCK ពី editor ប៉ុណ្ណោះ រួចដំណើរការ
  export template binary ដោយផ្ទាល់ដោយប្តូរឈ្មោះវាឱ្យត្រូវនឹងឯកសារ PCK។ សូមមើល
  `EditorExportPlatform header <https://github.com/godotengine/godot/blob/master/editor/export/editor_export_platform.h>`__
  ជាឯកសារយោង។
  ``run_icon.svg`` (16×16) គួរតែមាននៅក្នុងថតវេទិកា ប្រសិនបើ
  :ref:`doc_one-click_deploy` ត្រូវបានអនុវត្តសម្រាប់វេទិកាគោលដៅ។ រូបតំណាងនេះ
  ត្រូវបានបង្ហាញនៅផ្នែកខាងលើនៃ editor នៅពេលដែល one-click deploy ត្រូវបានដំឡើងសម្រាប់
  វេទិកាគោលដៅ។

ប្រសិនបើវេទិកាគោលដៅមិនគាំទ្រការដំណើរការ Vulkan, Direct3D 12, OpenGL 3.3,
ឬ OpenGL ES 3.0 ទេ អ្នកមានជម្រើសពីរ៖

- ប្រើប្រាស់ library នៅពេលដំណើរការ (runtime) ដើម្បីបកប្រែការហៅ Vulkan ឬ OpenGL ទៅកាន់ graphics API ផ្សេងទៀត។
  ឧទាហរណ៍ `MoltenVK <https://moltengl.com/moltenvk/>`__ ត្រូវបានប្រើនៅលើ macOS
  ដើម្បីបកប្រែ Vulkan ទៅជា Metal នៅពេលដំណើរការ។
- បង្កើត renderer ថ្មីពីដំបូង។ នេះគឺជាការងារដ៏ធំមួយ ជាពិសេសប្រសិនបើ
  អ្នកចង់គាំទ្រទាំងការបង្ហាញ 2D និង 3D ជាមួយនឹងមុខងារកម្រិតខ្ពស់។

ការចែកចាយ custom platform port
--------------------------------

.. danger::

    មុនពេលចែកចាយ custom platform port សូមប្រាកដថាអ្នកត្រូវបានអនុញ្ញាតឱ្យ
    ចែកចាយកូដទាំងអស់ដែលត្រូវបានភ្ជាប់ (linked) ជាមួយ។ Console SDKs ជាធម្មតា
    ស្ថិតនៅក្រោម NDAs ដែលហាមឃាត់ការចែកចាយឡើងវិញជាសាធារណៈ។

Platform ports ត្រូវបានរចនាឡើងដើម្បីឱ្យមានលក្ខណៈឯករាជ្យតាមដែលអាចធ្វើទៅបាន។ កូដភាគច្រើន
អាចត្រូវបានរក្សាទុកក្នុងថតតែមួយដែលមានទីតាំងនៅក្នុង ``platform/``។ ដូចគ្នាទៅនឹង
:ref:`doc_custom_modules_in_cpp` ដែរ នេះអនុញ្ញាតឱ្យសម្រួលដំណើរការ build
ដោយធ្វើឱ្យវាអាច ``git clone`` ថតវេទិកាមួយនៅក្នុងថត ``platform/`` នៃ clone របស់ឃ្លាំងកូដ Godot
បន្ទាប់មកដំណើរការ ``scons platform=<name>``។ គ្មានជំហានផ្សេងទៀត
ដែលចាំបាច់សម្រាប់ការ build នោះទេ លុះត្រាតែ dependencies ភាគីទីបីជាក់លាក់សម្រាប់វេទិកាត្រូវតែ
ត្រូវបានដំឡើងជាមុនសិន។

ទោះជាយ៉ាងណាក៏ដោយ នៅពេលដែលត្រូវការ custom rendering driver ថតមួយទៀតត្រូវតែត្រូវបានបន្ថែម
នៅក្នុង ``drivers/``។ ក្នុងករណីនេះ platform port អាចត្រូវបានចែកចាយជា fork នៃ
ឃ្លាំងកូដ Godot ឬជាបណ្តុំនៃថតជាច្រើនដែលអាចបន្ថែម
ពីលើ Godot Git repository clone។
