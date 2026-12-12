.. _doc_configuring_an_ide_vscode:

Visual Studio Code
==================

.. note::

    ឯកសារនេះគឺសម្រាប់ការរួមចំណែកដល់ម៉ាស៊ីនហ្គេម មិនមែនសម្រាប់ការប្រើប្រាស់
    Visual Studio Code ជាកម្មវិធីកែសម្រួល C# ឬ GDScript នោះទេ។ ដើម្បីសរសេរកូដ C# ឬ GDScript នៅក្នុងកម្មវិធីកែសម្រួលខាងក្រៅ សូមមើល
    :ref:`ការណែនាំអំពី C# ដើម្បីកំណត់រចនាសម្ព័ន្ធកម្មវិធីកែសម្រួលខាងក្រៅ <doc_c_sharp_setup_external_editor>` ឬ
    :ref:`ការណែនាំអំពី GDScript ដើម្បីប្រើកម្មវិធីកែសម្រួលអត្ថបទខាងក្រៅ <doc_external_editor>`។

`Visual Studio Code <https://code.visualstudio.com>`_ គឺជាកម្មវិធីកែសម្រួលកូដឆ្លងប្រព័ន្ធប្រតិបត្តិការឥតគិតថ្លៃ
ដោយ `Microsoft <https://microsoft.com>`_ (កុំច្រឡំជាមួយ :ref:`doc_configuring_an_ide_vs`)។

ការនាំចូលគម្រោង
---------------

- ត្រូវប្រាកដថាផ្នែកបន្ថែម C/C++ ត្រូវបានដំឡើង។ អ្នកអាចស្វែងរកការណែនាំនៅក្នុង
  `ឯកសារណែនាំផ្លូវការ <https://code.visualstudio.com/docs/languages/cpp>`_។
  ម្យ៉ាងវិញទៀត `clangd <https://open-vsx.org/extension/llvm-vs-code-extensions/vscode-clangd>`_
  ក៏អាចប្រើជំនួសបានដែរ។
- នៅពេលប្រើផ្នែកបន្ថែម clangd សូមដំណើរការ ``scons compiledb=yes``។
- ពីអេក្រង់មេរបស់ Visual Studio Code សូមបើកថតឫសរបស់ Godot ដោយប្រើ
  **File > Open Folder...**។
- ចុច :kbd:`Ctrl + Shift + P` ដើម្បីបើកផ្ទាំង command prompt ហើយបញ្ចូល *Configure Task*។

.. figure:: img/vscode_configure_task.png
   :align: center

- ជ្រើសរើសជម្រើស **Create tasks.json file from template**។

.. figure:: img/vscode_create_tasksjson.png
   :align: center

- បន្ទាប់មកជ្រើសរើស **Others**។

.. figure:: img/vscode_create_tasksjson_others.png
   :align: center

- ប្រសិនបើមិនមានជម្រើស **Create tasks.json file from template** ទេ សូមលុបឯកសារនោះប្រសិនបើវាមាននៅក្នុងថតរបស់អ្នករួចហើយ ឬបង្កើតឯកសារ ``.vscode/tasks.json`` ដោយដៃ។ សូមមើល `Tasks in Visual Studio Code <https://code.visualstudio.com/docs/editor/tasks#_custom-tasks>`_ សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពី tasks។

- នៅក្នុងឯកសារ ``tasks.json`` សូមស្វែងរកអារេ ``"tasks"`` ហើយបន្ថែមផ្នែកថ្មីមួយទៅក្នុងវា៖

  .. code-block:: js
    :caption: .vscode/tasks.json

    {
      "label": "build",
      "group": "build",
      "type": "shell",
      "command": "scons",
      "args": [
        // enable for debugging with breakpoints
        "dev_build=yes",
      ],
      "problemMatcher": "$msCompile"
    }

.. figure:: img/vscode_3_tasks.json.png
   :figclass: figure-w480
   :align: center

   ឧទាហរណ៍នៃ ``tasks.json`` ដែលបានបំពេញរួចរាល់។

អាគុយម៉ង់អាចខុសគ្នាអាស្រ័យលើការដំឡើង និងតម្រូវការផ្ទាល់ខ្លួនរបស់អ្នក។ សូមមើល
:ref:`doc_introduction_to_the_buildsystem` សម្រាប់បញ្ជីអាគុយម៉ង់ពេញលេញ។

ការបំបាត់កំហុសគម្រោង
--------------------

ដើម្បីដំណើរការ និងបំបាត់កំហុសគម្រោង អ្នកត្រូវបង្កើតការកំណត់រចនាសម្ព័ន្ធថ្មីមួយនៅក្នុងឯកសារ ``launch.json``។

- ចុច :kbd:`Ctrl + Shift + D` ដើម្បីបើកផ្ទាំង Run។
- ប្រសិនបើឯកសារ ``launch.json`` បាត់ អ្នកនឹងត្រូវបានស្នើឱ្យបង្កើតឯកសារថ្មីមួយ។

.. figure:: img/vscode_1_create_launch.json.png
   :align: center

- ជ្រើសរើស **C++ (GDB/LLDB)**។ អាចមានជម្រើសជាក់លាក់តាមប្រព័ន្ធប្រតិបត្តិការផ្សេងទៀតនៅទីនេះ។ ប្រសិនបើបានជ្រើសរើស
  សូមកែសម្រួលឧទាហរណ៍ការកំណត់រចនាសម្ព័ន្ធដែលបានផ្តល់ឱ្យទៅតាមនោះ។
- នៅក្នុងឯកសារ ``launch.json`` សូមស្វែងរកអារេ ``"configurations"`` ហើយបន្ថែមផ្នែកថ្មីមួយទៅក្នុងវា៖

.. tabs::
  .. code-tab:: js LinuxBSD

    {
      "name": "Launch Project",
      "type": "lldb",
      "request": "launch",
      // Change to godot.linuxbsd.editor.dev.x86_64.llvm for llvm-based builds.
      "program": "${workspaceFolder}/bin/godot.linuxbsd.editor.dev.x86_64",
      // Change the arguments below for the project you want to test with.
      // To run the project instead of editing it, remove the "--editor" argument.
      "args": [ "--editor", "--path", "path-to-your-godot-project-folder" ],
      "stopAtEntry": false,
      "cwd": "${workspaceFolder}",
      "environment": [],
      "externalConsole": false,
      "preLaunchTask": "build"
    }
  .. code-tab:: js LinuxBSD_gdb

    {
      "name": "Launch Project",
      "type": "cppdbg",
      "request": "launch",
      // Change to godot.linuxbsd.editor.dev.x86_64.llvm for llvm-based builds.
      "program": "${workspaceFolder}/bin/godot.linuxbsd.editor.dev.x86_64",
      // Change the arguments below for the project you want to test with.
      // To run the project instead of editing it, remove the "--editor" argument.
      "args": [ "--editor", "--path", "path-to-your-godot-project-folder" ],
      "stopAtEntry": false,
      "cwd": "${workspaceFolder}",
      "environment": [],
      "externalConsole": false,
      "setupCommands":
      [
        {
          "description": "Enable pretty-printing for gdb",
          "text": "-enable-pretty-printing",
          "ignoreFailures": true
        },
        {
            "description": "Load custom pretty-printers for Godot types.",
            "text": "source ${workspaceRoot}/misc/utility/godot_gdb_pretty_print.py"
        }
      ],
      "preLaunchTask": "build"
    }

  .. code-tab:: js Windows

    {
      "name": "Launch Project",
      "type": "cppvsdbg",
      "request": "launch",
      "program": "${workspaceFolder}/bin/godot.windows.editor.dev.x86_64.exe",
      // Change the arguments below for the project you want to test with.
      // To run the project instead of editing it, remove the "--editor" argument.
      "args": [ "--editor", "--path", "path-to-your-godot-project-folder" ],
      "stopAtEntry": false,
      "cwd": "${workspaceFolder}",
      "environment": [],
      "console": "internalConsole",
      "visualizerFile": "${workspaceFolder}/platform/windows/godot.natvis",
      "preLaunchTask": "build"
    }

  .. code-tab:: js macOS_x86_64

    {
      "name": "Launch Project",
      "type": "lldb",
      "request": "launch",
      "program": "${workspaceFolder}/bin/godot.macos.editor.dev.x86_64",
      // Change the arguments below for the project you want to test with.
      // To run the project instead of editing it, remove the "--editor" argument.
      "args": ["--editor", "--path", "path-to-your-godot-project-folder"],
      "cwd": "${workspaceFolder}",
      "preLaunchTask": "build"
    }

  .. code-tab:: js macOS_arm64

    {
      "name": "Launch Project",
      "type": "lldb",
      "request": "launch",
      "program": "${workspaceFolder}/bin/godot.macos.editor.dev.arm64",
      // Change the arguments below for the project you want to test with.
      // To run the project instead of editing it, remove the "--editor" argument.
      "args": ["--editor", "--path", "path-to-your-godot-project-folder"],
      "cwd": "${workspaceFolder}",
      "preLaunchTask": "build"
    }

.. figure:: img/vscode_2_launch.json.png
   :figclass: figure-w480
   :align: center

   ឧទាហរណ៍នៃ ``launch.json`` ដែលបានបំពេញរួចរាល់។


.. note::

    ដោយសារបញ្ហាដំណើរការដែលកើតឡើងម្តងម្កាល វាត្រូវបានណែនាំឱ្យប្រើ LLDB ជំនួស GDB នៅលើប្រព័ន្ធប្រតិបត្តិការដែលផ្អែកលើ Unix។
    ត្រូវប្រាកដថា `ផ្នែកបន្ថែម CodeLLDB <https://marketplace.visualstudio.com/items?itemName=vadimcn.vscode-lldb>`_
    ត្រូវបានដំឡើងសម្រាប់ការកំណត់រចនាសម្ព័ន្ធដែលប្រើ ``lldb``។

    ប្រសិនបើអ្នកជួបបញ្ហាជាមួយ lldb អ្នកអាចពិចារណាប្រើ gdb (សូមមើលការកំណត់រចនាសម្ព័ន្ធ LinuxBSD_gdb)។

    សូមចំណាំថា lldb អាចដំណើរការល្អប្រសើរជាងជាមួយការបង្កើតដែលផ្អែកលើ LLVM។ សូមមើល :ref:`doc_compiling_for_linuxbsd` សម្រាប់ព័ត៌មានបន្ថែម។

ឈ្មោះនៅក្រោម ``program`` អាស្រ័យលើការកំណត់រចនាសម្ព័ន្ធបង្កើតរបស់អ្នក
ឧទាហរណ៍ ``godot.linuxbsd.editor.dev.x86_64`` សម្រាប់ប្រព័ន្ធប្រតិបត្តិការ LinuxBSD 64-bit ដែលមាន
``target=editor`` និង ``dev_build=yes``។

ការកំណត់រចនាសម្ព័ន្ធ IntelliSense
---------------------------------

សម្រាប់ផ្នែកបន្ថែម C/C++៖

ដើម្បីជួសជុលកំហុស include ដែលអ្នកអាចជួបប្រទះ អ្នកត្រូវកំណត់រចនាសម្ព័ន្ធការកំណត់មួយចំនួននៅក្នុងឯកសារ ``c_cpp_properties.json``។

- ជាដំបូង ត្រូវប្រាកដថាបានបង្កើតគម្រោងជាមុនសិន ព្រោះឯកសារមួយចំនួនត្រូវតែបង្កើតឡើង។

- កែសម្រួលឯកសារ C/C++ Configuration តាមរយៈ UI ឬតាមរយៈអត្ថបទ៖

.. figure:: img/vscode_edit_configurations.webp
   :align: center

- បន្ថែមផ្លូវ include សម្រាប់ប្រព័ន្ធប្រតិបត្តិការរបស់អ្នក ឧទាហរណ៍ ``${workspaceFolder}/platform/windows``។

- បន្ថែម defines សម្រាប់កម្មវិធីកែសម្រួល ``TOOLS_ENABLED``, ការបង្កើតបំបាត់កំហុស ``DEBUG_ENABLED``, និងការធ្វើតេស្ត ``TESTS_ENABLED``។

- ត្រូវប្រាកដថាផ្លូវកម្មវិធីចងក្រងត្រូវបានកំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវទៅកាន់កម្មវិធីចងក្រងដែលអ្នកកំពុងប្រើ។ សូមមើល :ref:`doc_introduction_to_the_buildsystem` សម្រាប់ព័ត៌មានបន្ថែមអំពីប្រព័ន្ធប្រតិបត្តិការរបស់អ្នក។

- ឯកសារ ``c_cpp_properties.json`` គួរតែមើលទៅស្រដៀងនឹងឧទាហរណ៍នេះសម្រាប់ Windows៖

  .. code-block:: js
    :caption: .vscode/c_cpp_properties.json

    {
      "configurations": [
        {
          "name": "Win32",
          "includePath": [
            "${workspaceFolder}/**",
            "${workspaceFolder}/platform/windows"
          ],
          "defines": [
            "_DEBUG",
            "UNICODE",
            "_UNICODE",
            "TOOLS_ENABLED",
            "DEBUG_ENABLED",
            "TESTS_ENABLED"
          ],
          "windowsSdkVersion": "10.0.22621.0",
          "compilerPath": "C:/Program Files/Microsoft Visual Studio/2022/Community/VC/Tools/MSVC/14.39.33519/bin/Hostx64/x64/cl.exe",
          "cStandard": "c17",
          "cppStandard": "c++17",
          "intelliSenseMode": "windows-msvc-x64"
        }
      ],
      "version": 4
    }

- ម្យ៉ាងវិញទៀត អ្នកអាចប្រើអាគុយម៉ង់ scons ``compiledb=yes`` ហើយកំណត់ការកំណត់ compile commands ``compileCommands`` ទៅជា ``compile_commands.json`` ដែលមាននៅក្នុងផ្នែកកម្រិតខ្ពស់នៃ C/C++ Configuration UI។

  - អាគុយម៉ង់នេះអាចបន្ថែមទៅក្នុង build task របស់អ្នកនៅក្នុង ``tasks.json`` ព្រោះវាត្រូវដំណើរការរាល់ពេលដែលឯកសារត្រូវបានបន្ថែម ឬផ្លាស់ទី។

ការពិនិត្យកំហុសឯកសារ XML class reference
-------------------------------------------

ដើម្បីទទួលបានការពិនិត្យកំហុស (linting) លើឯកសារ XML class reference សូមដំឡើង
`ផ្នែកបន្ថែម vscode-xml <https://marketplace.visualstudio.com/items?itemName=redhat.vscode-xml>`__។

ការបង្ហាញឯកសារណែនាំនៅពេលដាក់ទស្សន៍ទ្រនិចពីលើ
----------------------------------------------

ដោយការដំឡើង
`ផ្នែកបន្ថែម Godot Hover Docs <https://marketplace.visualstudio.com/items?itemName=RedMser.godot-hover-docs>`__
អ្នកអាចធ្វើឱ្យឯកសារណែនាំ class reference បង្ហាញឡើងនៅពេលដាក់ទស្សន៍ទ្រនិចពីលើនិមិត្តសញ្ញានៅក្នុងឯកសារប្រភព
ឬ header C++។ ព័ត៌មានត្រូវបានទាញយកពីឯកសារ XML ក្នុងមូលដ្ឋាន ដូច្នេះវាដំណើរការក្រៅបណ្តាញ (offline)។

.. note::

    នេះមានប្រសិទ្ធភាពសម្រាប់តែនិមិត្តសញ្ញាដែលត្រូវបានចងក្រងជាឯកសារនៅក្នុង class reference XML ប៉ុណ្ណោះ
    ពោលគឺនិមិត្តសញ្ញាដែលត្រូវបានបង្ហាញទៅកាន់ scripting API។ និមិត្តសញ្ញាម៉ាស៊ីនខាងក្នុងនឹងមិន
    បង្ហាញឯកសារណែនាំនៅពេលដាក់ទស្សន៍ទ្រនិចពីលើទេ លុះត្រាតែវាមានមតិយោបល់ (comment) នៅខាងលើការប្រកាសរបស់វា។

ការដោះស្រាយបញ្ហា
----------------

ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង
`ប៉ុស្តិ៍សហគមន៍ណាមួយរបស់ Godot <https://godotengine.org/community>`__។
