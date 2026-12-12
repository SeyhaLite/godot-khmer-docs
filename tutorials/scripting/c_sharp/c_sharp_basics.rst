មូលដ្ឋានគ្រឹះ C# (C# basics)
============================

សេចក្តីផ្តើម
------------

ទំព័រនេះផ្តល់នូវការណែនាំសង្ខេបអំពី C# ទាំងអត្ថន័យរបស់វា និង
របៀបប្រើប្រាស់វានៅក្នុង Godot។ បន្ទាប់មក អ្នកប្រហែលជាចង់មើល
:ref:`របៀបប្រើមុខងារជាក់លាក់ <doc_c_sharp_features>`, អានអំពី
:ref:`ភាពខុសគ្នារវាង C# និង GDScript API <doc_c_sharp_differences>`,
និងចូលមើល (ម្តងទៀត) :ref:`ផ្នែក Scripting <doc_scripting>` នៃ
មេរៀនជាជំហានៗ។

C# គឺជាភាសាសរសេរកម្មវិធីកម្រិតខ្ពស់ដែលបង្កើតឡើងដោយ Microsoft។ នៅក្នុង Godot
វាត្រូវបានអនុវត្តជាមួយ .NET runtime ទំនើប។

.. attention::

    គម្រោងដែលសរសេរជា C# ដោយប្រើ Godot 4 បច្ចុប្បន្នមិនអាចនាំចេញទៅវេទិកាគេហទំព័រ (web)
    បានទេ។ ដើម្បីប្រើ C# នៅលើវេទិកាគេហទំព័រ សូមពិចារណាប្រើ Godot 3 ជំនួសវិញ។
    ការគាំទ្រវេទិកា Android និង iOS មានចាប់ពី Godot 4.2 ប៉ុន្តែស្ថិតក្នុង
    ដំណាក់កាលសាកល្បង និង :ref:`មានដែនកំណត់មួយចំនួន <doc_c_sharp_platforms>`។

.. note::

    នេះ **មិនមែន** ជាមេរៀនពេញលេញអំពីភាសា C# ទាំងមូលនោះទេ។
    ប្រសិនបើអ្នកមិនទាន់ស៊ាំជាមួយវាក្យសម្ព័ន្ធ ឬមុខងាររបស់វាទេ សូមមើល
    `មគ្គុទ្ទេសក៍ C# របស់ Microsoft <https://docs.microsoft.com/en-us/dotnet/csharp/index>`_
    ឬស្វែងរកការណែនាំដែលសមស្របនៅកន្លែងផ្សេង។

.. _doc_c_sharp_setup:

តម្រូវការជាមុន (Prerequisites)
------------------------------

Godot ភ្ជាប់មកជាមួយផ្នែកនៃ .NET ដែលត្រូវការដើម្បីដំណើរការហ្គេមដែលបាន compile រួចហើយ។
ទោះជាយ៉ាងណាក៏ដោយ Godot មិនភ្ជាប់មកជាមួយឧបករណ៍ដែលត្រូវការដើម្បី build និង compile
ហ្គេមនោះទេ ដូចជា MSBuild និង C# compiler។ ឧបករណ៍ទាំងនេះត្រូវបាន
រួមបញ្ចូលនៅក្នុង .NET SDK ហើយត្រូវដំឡើងដោយឡែកពីគ្នា។

សរុបមក អ្នកត្រូវតែដំឡើង .NET SDK **និង** កំណែ Godot ដែលគាំទ្រ .NET។

ទាញយក និងដំឡើងកំណែស្ថិរភាពចុងក្រោយបំផុតនៃ SDK ពី
`ទំព័រទាញយក .NET <https://dotnet.microsoft.com/download>`__។
Godot 4.8 តម្រូវឱ្យមាន .NET 10 ឬថ្មីជាងនេះ។

.. important::

    សូមប្រាកដថាអ្នកដំឡើង SDK កំណែ 64-bit
    ប្រសិនបើអ្នកកំពុងប្រើ Godot កំណែ 64-bit។

ប្រសិនបើអ្នកកំពុង build Godot ពីកូដប្រភព សូមប្រាកដថាបានអនុវត្តតាមជំហានដើម្បីបើកដំណើរការ
ការគាំទ្រ .NET នៅក្នុង build របស់អ្នកដូចបានរៀបរាប់នៅក្នុងទំព័រ :ref:`doc_compiling_with_dotnet`។

.. _doc_c_sharp_setup_external_editor:

ការកំណត់រចនាសម្ព័ន្ធកម្មវិធីកែសម្រួលខាងក្រៅ (External editor)
---------------------------------------------------------------

ការគាំទ្រ C# នៅក្នុងកម្មវិធីកែសម្រួលស្គ្រីបដែលភ្ជាប់មកជាមួយរបស់ Godot មានកម្រិតតិចតួចប៉ុណ្ណោះ។ សូមពិចារណាប្រើ
IDE ឬកម្មវិធីកែសម្រួលខាងក្រៅ ដូចជា `Visual Studio Code <https://code.visualstudio.com/>`__
ឬ `Visual Studio <https://visualstudio.microsoft.com/>`__។ កម្មវិធីទាំងនេះផ្តល់នូវការបំពេញកូដស្វ័យប្រវត្តិ (autocompletion), ការបំបាត់កំហុស (debugging) និងមុខងារមានប្រយោជន៍
ផ្សេងទៀតសម្រាប់ C#។ ដើម្បីជ្រើសរើសកម្មវិធីកែសម្រួលខាងក្រៅនៅក្នុង Godot
សូមចុចលើ **Editor → Editor Settings** ហើយរំកិលចុះក្រោមទៅ
**Dotnet**។ នៅក្រោម **Dotnet** ចុចលើ **Editor** ហើយជ្រើសរើស
កម្មវិធីកែសម្រួលខាងក្រៅតាមជម្រើសរបស់អ្នក។ បច្ចុប្បន្ន Godot គាំទ្រ
កម្មវិធីកែសម្រួលខាងក្រៅដូចខាងក្រោម៖

- Visual Studio 2026
- Visual Studio Code
- MonoDevelop
- Visual Studio for Mac
- JetBrains Rider

សូមមើលផ្នែកខាងក្រោមសម្រាប់របៀបកំណត់រចនាសម្ព័ន្ធកម្មវិធីកែសម្រួលខាងក្រៅ៖

JetBrains Rider
~~~~~~~~~~~~~~~

បន្ទាប់ពីអានផ្នែក "តម្រូវការជាមុន" អ្នកអាចទាញយក និងដំឡើង
`JetBrains Rider <https://www.jetbrains.com/rider/download>`__។

នៅក្នុងម៉ឺនុយ **Editor → Editor Settings** របស់ Godot៖

- កំណត់ **Dotnet** -> **Editor** -> **External Editor** ទៅជា **JetBrains Rider**។

នៅក្នុង Rider៖

- កំណត់ **MSBuild version** ទៅជា **.NET Core**។
- ប្រសិនបើអ្នកកំពុងប្រើ Rider កំណែក្រោម 2024.2 សូមដំឡើង plugin **Godot support**។ មុខងារនេះឥឡូវនេះត្រូវបានបញ្ចូលក្នុង Rider ស្រាប់។

Visual Studio Code
~~~~~~~~~~~~~~~~~~

បន្ទាប់ពីអានផ្នែក "តម្រូវការជាមុន" អ្នកអាចទាញយក និងដំឡើង
`Visual Studio Code <https://code.visualstudio.com/download>`__ (ឬ VS Code)។

នៅក្នុងម៉ឺនុយ **Editor → Editor Settings** របស់ Godot៖

- កំណត់ **Dotnet** -> **Editor** -> **External Editor** ទៅជា **Visual Studio Code**។

នៅក្នុង Visual Studio Code៖

- ដំឡើង extension `C# <https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp>`__។

ដើម្បីកំណត់រចនាសម្ព័ន្ធគម្រោងសម្រាប់ debugging អ្នកត្រូវការឯកសារ ``tasks.json`` និង ``launch.json`` នៅក្នុង
ថត ``.vscode`` ជាមួយនឹងការកំណត់រចនាសម្ព័ន្ធចាំបាច់។

នេះគឺជាឧទាហរណ៍ ``launch.json``៖

.. code-block:: json

    {
        "version": "0.2.0",
        "configurations": [
            {
                "name": "Play",
                "type": "coreclr",
                "request": "launch",
                "preLaunchTask": "build",
                "program": "${env:GODOT4}",
                "args": [],
                "cwd": "${workspaceFolder}",
                "stopAtEntry": false,
            }
        ]
    }

ដើម្បីឱ្យការកំណត់រចនាសម្ព័ន្ធ launch នេះដំណើរការ អ្នកត្រូវតែដំឡើងអថេរបរិស្ថាន (environment variable) GODOT4
ដែលចង្អុលទៅកម្មវិធីប្រតិបត្តិ Godot ឬជំនួសប៉ារ៉ាម៉ែត្រ ``program``
ជាមួយនឹងផ្លូវទៅកាន់កម្មវិធីប្រតិបត្តិ Godot។

នេះគឺជាឧទាហរណ៍ ``tasks.json``៖

.. code-block:: json

    {
        "version": "2.0.0",
        "tasks": [
            {
                "label": "build",
                "command": "dotnet",
                "type": "process",
                "args": [
                    "build"
                ],
                "problemMatcher": "$msCompile"
            }
        ]
    }

ឥឡូវនេះ នៅពេលអ្នកចាប់ផ្តើម debugger នៅក្នុង Visual Studio Code គម្រោង Godot របស់អ្នកនឹងដំណើរការ។

Visual Studio (សម្រាប់តែ Windows ប៉ុណ្ណោះ)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ទាញយក និងដំឡើងកំណែចុងក្រោយបំផុតនៃ
`Visual Studio <https://visualstudio.microsoft.com/downloads/>`__។
Visual Studio នឹងរួមបញ្ចូល SDKs ដែលត្រូវការ ប្រសិនបើអ្នកបានជ្រើសរើស workloads
ត្រឹមត្រូវ ដូច្នេះអ្នកមិនចាំបាច់ដំឡើងដោយដៃនូវរបស់របរ
ដែលបានរាយក្នុងផ្នែក "តម្រូវការជាមុន" នោះទេ។

ខណៈពេលដំឡើង Visual Studio សូមជ្រើសរើស workload នេះ៖

- .NET desktop development

នៅក្នុងម៉ឺនុយ **Editor → Editor Settings** របស់ Godot៖

- កំណត់ **Dotnet** -> **Editor** -> **External Editor** ទៅជា **Visual Studio**។

.. note:: ប្រសិនបើអ្នកឃើញកំហុសដូចជា "Unable to find package Godot.NET.Sdk"
          ការកំណត់រចនាសម្ព័ន្ធ NuGet របស់អ្នកអាចមិនត្រឹមត្រូវ ហើយត្រូវការជួសជុល។

          វិធីសាមញ្ញមួយដើម្បីជួសជុលឯកសារកំណត់រចនាសម្ព័ន្ធ NuGet គឺបង្កើតវាឡើងវិញ។
          នៅក្នុងបង្អួច file explorer សូមចូលទៅកាន់ ``%AppData%\NuGet``។ ប្តូរឈ្មោះ ឬលុប
          ឯកសារ ``NuGet.Config``។ នៅពេលអ្នក build គម្រោង Godot របស់អ្នកម្តងទៀត
          ឯកសារនេះនឹងត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិជាមួយនឹងតម្លៃលំនាំដើម។

ដើម្បី debug ស្គ្រីប C# របស់អ្នកដោយប្រើ Visual Studio សូមបើកឯកសារ .sln ដែលត្រូវបានបង្កើត
បន្ទាប់ពីបើកស្គ្រីប C# ដំបូងនៅក្នុងកម្មវិធីកែសម្រួល។ នៅក្នុងម៉ឺនុយ **Debug** សូមចូលទៅកាន់
ធាតុម៉ឺនុយ **Debug Properties** សម្រាប់គម្រោងរបស់អ្នក។ ចុចប៊ូតុង **Create a new profile**
ហើយជ្រើសរើស **Executable**។ នៅក្នុងប្រអប់ **Executable** សូមរុករកទៅផ្លូវ
នៃកំណែ C# របស់កម្មវិធីកែសម្រួល Godot ឬវាយ ``%GODOT4%`` ប្រសិនបើអ្នកបានបង្កើត
អថេរបរិស្ថានសម្រាប់ផ្លូវកម្មវិធីប្រតិបត្តិ Godot។ វាត្រូវតែជាផ្លូវទៅកាន់កម្មវិធីប្រតិបត្តិ Godot មេ
មិនមែនកំណែ 'console' ទេ។ សម្រាប់ **Working Directory** សូមវាយសញ្ញាចុចមួយ
`` . `` ដែលមានន័យថាថតបច្ចុប្បន្ន។ ម្យ៉ាងទៀត សូមធីកប្រអប់ **Enable native code debugging**។
ឥឡូវនេះអ្នកអាចបិទបង្អួចនេះ ចុចព្រួញចុះក្រោមនៅលើ dropdown នៃ debug profile
ហើយជ្រើសរើស launch profile ថ្មីរបស់អ្នក។ ចុចប៊ូតុងចាប់ផ្តើមពណ៌បៃតង ហើយហ្គេមរបស់អ្នក
នឹងចាប់ផ្តើមលេងក្នុងទម្រង់ debug។


ការបង្កើតស្គ្រីប C# (Creating a C# script)
------------------------------------------

បន្ទាប់ពីអ្នកដំឡើង C# សម្រាប់ Godot ដោយជោគជ័យ អ្នកគួរតែឃើញជម្រើសដូចខាងក្រោម
នៅពេលជ្រើសរើស **Attach Script** នៅក្នុងម៉ឺនុយបរិបទនៃ node ក្នុង scene របស់អ្នក៖

.. image:: img/attachcsharpscript.webp

សូមចំណាំថា ខណៈពេលដែលព័ត៌មានលម្អិតមួយចំនួនផ្លាស់ប្តូរ គោលគំនិតភាគច្រើនដំណើរការដូចគ្នា
នៅពេលប្រើ C# សម្រាប់ការសរសេរស្គ្រីប។ ប្រសិនបើអ្នកជាអ្នកថ្មីថ្មោងជាមួយ Godot អ្នកប្រហែលជាចង់តាមដាន
មេរៀននៅលើ :ref:`doc_scripting` នៅចំណុចនេះ។
ខណៈពេលដែលទំព័រឯកសារមួយចំនួននៅខ្វះឧទាហរណ៍ C# គំនិតភាគច្រើន
អាចត្រូវបានផ្ទេរពី GDScript បាន។

ការដំឡើងគម្រោង និងលំហូរការងារ (Project setup and workflow)
------------------------------------------------------------

នៅពេលអ្នកបង្កើតស្គ្រីប C# ដំបូង Godot នឹងចាប់ផ្តើមបង្កើតឯកសារគម្រោង C#
សម្រាប់គម្រោង Godot របស់អ្នក។ នេះរួមបញ្ចូលទាំងការបង្កើត C# solution (``.sln``)
និងឯកសារគម្រោង (``.csproj``) ក៏ដូចជាឯកសារ និងថតឧបករណ៍ប្រើប្រាស់មួយចំនួន
(``.godot/mono``)។
ឯកសារទាំងអស់នេះលើកលែងតែ ``.godot/mono`` គឺសំខាន់ ហើយគួរត្រូវបាន commit ទៅក្នុង
ប្រព័ន្ធគ្រប់គ្រងកំណែ (version control system) របស់អ្នក។ អ្វីគ្រប់យ៉ាងនៅក្រោម ``.godot`` អាចត្រូវបានបន្ថែមដោយសុវត្ថិភាពទៅក្នុង
បញ្ជីមិនអើពើ (ignore list) នៃ VCS របស់អ្នក។
នៅពេលដោះស្រាយបញ្ហា ជួនកាលវាអាចជួយបានដោយការលុបថត ``.godot/mono``
ហើយទុកឱ្យវាបង្កើតឡើងវិញ។

ឧទាហរណ៍ (Example)
------------------

នេះគឺជាស្គ្រីប C# ទទេមួយដែលមានមតិយោបល់មួយចំនួនដើម្បីបង្ហាញពីរបៀបដែលវាដំណើរការ។

.. code-block:: csharp

    using Godot;

    public partial class YourCustomClass : Node
    {
        // Member variables here, example:
        private int _a = 2;
        private string _b = "textvar";

        public override void _Ready()
        {
            // Called every time the node is added to the scene.
            // Initialization here.
            GD.Print("Hello from C# to Godot :)");
        }

        public override void _Process(double delta)
        {
            // Called every frame. Delta is time since the last frame.
            // Update game logic here.
        }
    }

ដូចដែលអ្នកអាចឃើញ អនុគមន៍ដែលជាធម្មតានៅក្នុងវិសាលភាពសកល (global scope) នៅក្នុង GDScript ដូចជា
អនុគមន៍ ``print`` របស់ Godot មាននៅក្នុងថ្នាក់ static ``GD`` ដែលជាផ្នែកមួយនៃ
namespace ``Godot``។ សម្រាប់បញ្ជីពេញលេញនៃវិធីសាស្ត្រនៅក្នុងថ្នាក់ ``GD`` សូមមើល
ទំព័រយោងថ្នាក់សម្រាប់
:ref:`@GDScript <class_@gdscript>` និង :ref:`@GlobalScope <class_@globalscope>`។

.. note::

    សូមចងចាំថា ថ្នាក់ដែលអ្នកចង់ភ្ជាប់ទៅ node របស់អ្នកគួរតែមានឈ្មោះដូចគ្នា
    នឹងឯកសារ ``.cs``។ បើមិនដូច្នោះទេ អ្នកនឹងទទួលបានកំហុសដូចខាងក្រោម៖

    *"Cannot find class XXX for script res://XXX.cs"*

.. _doc_c_sharp_general_differences:

ភាពខុសគ្នាទូទៅរវាង C# និង GDScript
------------------------------------

C# API ប្រើ ``PascalCase`` ជំនួសឱ្យ ``snake_case`` នៅក្នុង GDScript/C++។
នៅកន្លែងដែលអាចធ្វើទៅបាន fields និង getters/setters ត្រូវបានបម្លែងទៅជា properties។
ជាទូទៅ C# Godot API ខិតខំធ្វើឱ្យមានលក្ខណៈស្តង់ដារតាមភាសា (idiomatic) តាមដែលអាចធ្វើទៅបាន។

សម្រាប់ព័ត៌មានបន្ថែម សូមមើលទំព័រ :ref:`doc_c_sharp_differences`។

.. warning::

    អ្នកត្រូវតែ (re)build project assemblies រាល់ពេលដែលអ្នកចង់ឃើញ
    exported variables ឬ signals ថ្មីៗនៅក្នុងកម្មវិធីកែសម្រួល។ ការ build នេះអាចត្រូវបាន
    ចាប់ផ្តើមដោយដៃដោយចុចប៊ូតុង **Build** នៅជ្រុងខាងស្តាំផ្នែកខាងលើនៃ
    កម្មវិធីកែសម្រួល។

    .. image:: img/build_dotnet.webp

    អ្នកក៏នឹងត្រូវ rebuild project assemblies ដើម្បីអនុវត្តការផ្លាស់ប្តូរនៅក្នុង
    ស្គ្រីប "tool" ផងដែរ។

ចំណុចគួរប្រុងប្រយ័ត្ន និងបញ្ហាដែលគេដឹងនាពេលបច្ចុប្បន្ន
--------------------------------------------------------

ដោយសារការគាំទ្រ C# នៅថ្មីនៅក្នុង Godot មានការលំបាកដំបូងមួយចំនួន និងរឿងរ៉ាវ
ដែលត្រូវដោះស្រាយ។ ខាងក្រោមនេះគឺជាបញ្ជីនៃបញ្ហាសំខាន់បំផុត
ដែលអ្នកគួរដឹងនៅពេលចាប់ផ្តើមប្រើ C# នៅក្នុង Godot ប៉ុន្តែប្រសិនបើមានចម្ងល់ សូម
ពិនិត្យមើលផងដែរលើ
`issue tracker ផ្លូវការសម្រាប់បញ្ហា .NET <https://github.com/godotengine/godot/labels/topic%3Adotnet>`_។

- ការសរសេរ editor plugins គឺអាចធ្វើទៅបាន ប៉ុន្តែបច្ចុប្បន្នវានៅតែមានភាពស្មុគស្មាញ។
- បច្ចុប្បន្ន State មិនត្រូវបានរក្សាទុក និងស្តារឡើងវិញនៅពេល hot-reloading ទេ
  លើកលែងតែ exported variables។
- ស្គ្រីប C# ដែលបានភ្ជាប់គួរតែយោងទៅថ្នាក់ដែលមានឈ្មោះថ្នាក់
  ត្រូវគ្នានឹងឈ្មោះឯកសារ។
- មានវិធីសាស្ត្រមួយចំនួនដូចជា ``Get()``/``Set()``, ``Call()``/``CallDeferred()``
  និងវិធីសាស្ត្រភ្ជាប់ signal ``Connect()`` ដែលពឹងផ្អែកលើទម្លាប់ដាក់ឈ្មោះ ``snake_case``
  របស់ Godot API។
  ដូច្នេះនៅពេលប្រើ ឧទាហរណ៍ ``CallDeferred("AddChild")``, ``AddChild`` នឹងមិនដំណើរការទេ ព្រោះ
  API រំពឹងទុកកំណែ ``snake_case`` ដើមគឺ ``add_child``។ ទោះជាយ៉ាងណាក៏ដោយ អ្នក
  អាចប្រើ custom properties ឬ methods ណាមួយដោយគ្មានដែនកំណត់នេះ។
  គួរប្រើ ``StringName`` ដែលបានបង្ហាញនៅក្នុង ``PropertyName``, ``MethodName`` និង
  ``SignalName`` ដើម្បីជៀសវាងការបែងចែកអង្គចងចាំ ``StringName`` បន្ថែម និងការព្រួយបារម្ភអំពីការដាក់ឈ្មោះ snake_case។


ចាប់ពី Godot 4.0 មក ការនាំចេញគម្រោង .NET ត្រូវបានគាំទ្រសម្រាប់វេទិកាកុំព្យូទ័រលើតុ
(Linux, Windows និង macOS)។ វេទិកាផ្សេងទៀតនឹងទទួលបានការគាំទ្រនៅក្នុងការចេញផ្សាយ 4.x នាពេលអនាគត។

បញ្ហាទូទៅ (Common pitfalls)
---------------------------

អ្នកអាចជួបប្រទះកំហុសខាងក្រោមនៅពេលព្យាយាមកែប្រែតម្លៃមួយចំនួននៅក្នុង Godot
objects ឧទាហរណ៍ នៅពេលព្យាយាមផ្លាស់ប្តូរកូអរដោណេ X នៃ ``Node2D``៖

.. code-block:: csharp
    :emphasize-lines: 5

    public partial class MyNode2D : Node2D
    {
        public override void _Ready()
        {
            Position.X = 100.0f;
            // CS1612: Cannot modify the return value of 'Node2D.Position' because
            // it is not a variable.
        }
    }

នេះគឺជារឿងធម្មតាទាំងស្រុង។ Structs (ក្នុងឧទាហរណ៍នេះគឺ ``Vector2``) នៅក្នុង C# ត្រូវបាន
ចម្លងនៅពេលកំណត់តម្លៃ (copied on assignment) ដែលមានន័យថានៅពេលអ្នកទាញយក object បែបនេះពី
property ឬ indexer អ្នកទទួលបានច្បាប់ចម្លងរបស់វា មិនមែន object ផ្ទាល់នោះទេ។ ការកែប្រែ
ច្បាប់ចម្លងនោះដោយមិនកំណត់តម្លៃវាឡើងវិញនៅពេលក្រោយនឹងមិនមានប្រសិទ្ធភាពអ្វីឡើយ។

ដំណោះស្រាយគឺសាមញ្ញ៖ ទាញយក struct ទាំងមូល កែប្រែតម្លៃដែលអ្នកចង់
កែប្រែ ហើយកំណត់តម្លៃ property ឡើងវិញ។

.. code-block:: csharp

    var newPosition = Position;
    newPosition.X = 100.0f;
    Position = newPosition;

ចាប់តាំងពី C# 10 មក អ្នកក៏អាចប្រើ `with expressions <https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/with-expression>`_
នៅលើ structs ដែលអនុញ្ញាតឱ្យអ្នកធ្វើរឿងដូចគ្នានៅក្នុងបន្ទាត់តែមួយ។

.. code-block:: csharp

    Position = Position with { X = 100.0f };

អ្នកអាចអានបន្ថែមអំពីកំហុសនេះនៅលើ `C# language reference <https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/compiler-messages/cs1612>`_។

ដំណើរការនៃ C# នៅក្នុង Godot
----------------------------

.. seealso::

    សម្រាប់ការប្រៀបធៀបដំណើរការនៃភាសាដែល Godot គាំទ្រ
    សូមមើល :ref:`doc_faq_which_programming_language_is_fastest`។

លក្ខណៈសម្បត្តិភាគច្រើននៃ Godot C# objects ដែលផ្អែកលើ ``GodotObject``
(ឧទាហរណ៍ ``Node`` ណាមួយដូចជា ``Control`` ឬ ``Node3D`` ដូចជា ``Camera3D``) តម្រូវឱ្យមានការហៅ native (interop) នៅពេលពួកវាទាក់ទងទៅ
ស្នូល C++ របស់ Godot។
ពិចារណាកំណត់តម្លៃនៃលក្ខណៈសម្បត្តិទាំងនោះទៅក្នុងអថេរមូលដ្ឋាន ប្រសិនបើអ្នកត្រូវការកែប្រែ ឬអានពួកវាច្រើនដងនៅ
ទីតាំងកូដតែមួយ៖

.. code-block:: csharp

    using Godot;

    public partial class YourCustomClass : Node3D
    {
        private void ExpensiveReposition()
        {
            for (var i = 0; i < 10; i++)
            {
                // Position is read and set 10 times which incurs native interop.
                // Furthermore the object is repositioned 10 times in 3D space which
                // takes additional time.
                Position += new Vector3(i, i);
            }
        }

        private void Reposition()
        {
            // A variable is used to avoid native interop for Position on every loop.
            var newPosition = Position;
            for (var i = 0; i < 10; i++)
            {
                newPosition += new Vector3(i, i);
            }
            // Setting Position only once avoids native interop and repositioning in 3D space.
            Position = newPosition;
        }
    }

ការបញ្ជូន raw arrays (ដូចជា ``byte[]``) ឬ ``string`` ទៅ Godot's C# API តម្រូវឱ្យមាន marshalling ដែល
ចំណាយធនធានខ្ពស់គួរសម។

ការបម្លែងដោយប្រយោលពី ``string`` ទៅជា ``NodePath`` ឬ ``StringName`` ត្រូវចំណាយទាំងថ្លៃ native interop និង marshalling
ព្រោះ ``string`` ត្រូវតែត្រូវបាន marshal និងបញ្ជូនទៅ native constructor រៀងៗខ្លួន។

ការប្រើប្រាស់កញ្ចប់ NuGet នៅក្នុង Godot
---------------------------------------

កញ្ចប់ `NuGet <https://www.nuget.org/>`_ អាចត្រូវបានដំឡើង និងប្រើប្រាស់ជាមួយ Godot
ដូចគ្នានឹងគម្រោង C# ណាមួយដែរ។ IDEs ជាច្រើនអាចបន្ថែមកញ្ចប់ដោយផ្ទាល់បាន។
ពួកវាក៏អាចត្រូវបានបន្ថែមដោយដៃដោយបន្ថែម package reference នៅក្នុង
ឯកសារ ``.csproj`` ដែលស្ថិតនៅក្នុង root នៃគម្រោង៖

.. code-block:: xml
    :emphasize-lines: 2

        <ItemGroup>
            <PackageReference Include="Newtonsoft.Json" Version="11.0.2" />
        </ItemGroup>
        ...
    </Project>

Godot ទាញយក និងដំឡើងកញ្ចប់ NuGet ដែលទើបបន្ថែមថ្មីដោយស្វ័យប្រវត្តិ
នៅពេលដែលវា build គម្រោងលើកក្រោយ។

ការធ្វើ Profiling កូដ C# របស់អ្នក
---------------------------------

ឧបករណ៍ខាងក្រោមអាចត្រូវបានប្រើសម្រាប់ performance និង memory profiling នៃ managed code របស់អ្នក៖

- JetBrains Rider ជាមួយ plugin dotTrace/dotMemory។
- JetBrains dotTrace/dotMemory ដាច់ដោយឡែក។
- Visual Studio។

ការធ្វើ Profiling ទាំង managed និង unmanaged code ក្នុងពេលតែមួយគឺអាចធ្វើទៅបានជាមួយទាំងឧបករណ៍ JetBrains និង Visual Studio ប៉ុន្តែមានកម្រិតសម្រាប់តែ Windows ប៉ុណ្ណោះ។
