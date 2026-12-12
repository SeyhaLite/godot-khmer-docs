.. _doc_project_settings:

ការកំណត់គម្រោង (Project Settings)
==================================

មានការកំណត់រាប់សិបដែលអ្នកអាចផ្លាស់ប្តូរដើម្បីគ្រប់គ្រងដំណើរការរបស់គម្រោង
រួមទាំងការកំណត់រូបវិទ្យា (physics) ការបង្ហាញរូបភាព (rendering) និងបង្អួច (windowing)។ ការកំណត់ទាំងនេះអាច
ផ្លាស់ប្តូរបានពីបង្អួច **Project Settings** ពីកូដ ឬដោយកែសម្រួល
ឯកសារ ``project.godot`` ដោយផ្ទាល់ដៃ។ អ្នកអាចមើលបញ្ជីពេញលេញនៃការកំណត់នៅក្នុង
class :ref:`ProjectSettings <class_ProjectSettings>`។

នៅផ្នែកខាងក្នុង Godot រក្សាទុកការកំណត់សម្រាប់គម្រោងមួយនៅក្នុងឯកសារ ``project.godot``
ដែលជាឯកសារអត្ថបទធម្មតាក្នុងទម្រង់ INI។ ខណៈពេលដែលវាអាចអានដោយមនុស្ស និងងាយស្រួលសម្រាប់ version control
វាមិនងាយស្រួលបំផុតក្នុងការកែសម្រួលទេ។ ដោយហេតុផលនោះ បង្អួច
**Project Settings** ត្រូវបានផ្តល់ជូនដើម្បីកែសម្រួលការកំណត់ទាំងនេះ។ ដើម្បីបើក
Project Settings សូមជ្រើសរើស **Project > Project Settings** ពីម៉ឺនុយមេ។

.. figure:: img/project_settings_basic.webp
    :align: center

    បង្អួច Project Settings

បង្អួច **Project Settings** ត្រូវបានប្រើជាចម្បងដើម្បីផ្លាស់ប្តូរការកំណត់នៅក្នុងផ្ទាំង
**General**។ បន្ថែមពីនេះ មានផ្ទាំងសម្រាប់
:ref:`Input Map <doc_input_examples_input_map>`,
:ref:`Localization <doc_internationalizing_games>`,
:ref:`Globals <doc_singletons_autoload>`,
:ref:`Plugins <doc_installing_plugins_enabling_a_plugin>`, និង
**Import Defaults**។ ការប្រើប្រាស់ផ្ទាំងផ្សេងទៀតទាំងនេះត្រូវបានចងក្រងជាឯកសារនៅកន្លែងផ្សេង។

ការផ្លាស់ប្តូរការកំណត់គម្រោង
-----------------------------

ផ្ទាំង **General** នៃបង្អួចការកំណត់គម្រោងដំណើរការស្រដៀងគ្នានឹង inspector ដែរ។
វាបង្ហាញបញ្ជីនៃការកំណត់គម្រោងដែលអ្នកអាចផ្លាស់ប្តូរបាន ដូចជាលក្ខណៈសម្បត្តិរបស់ inspector ដែរ។ មានបញ្ជីប្រភេទនៅផ្នែកខាងឆ្វេង ដែលអ្នកអាចប្រើដើម្បីជ្រើសរើស
ក្រុមនៃការកំណត់ដែលពាក់ព័ន្ធ។ អ្នកក៏អាចស្វែងរកការកំណត់ជាក់លាក់មួយជាមួយប្រអប់
**Filter Settings**។

ការកំណត់នីមួយៗមានតម្លៃលំនាំដើម។ ការកំណត់អាចត្រូវបានកំណត់ឡើងវិញទៅតម្លៃលំនាំដើមរបស់វា
ដោយចុចប៊ូតុងព្រួញរាងជារង្វង់ **Reset** នៅជាប់លក្ខណៈសម្បត្តិនីមួយៗ។

ការផ្លាស់ប្តូរការកំណត់គម្រោងពីកូដ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

អ្នកអាចប្រើ :ref:`set_setting() <class_ProjectSettings_method_set_setting>` ដើម្បី
ផ្លាស់ប្តូរតម្លៃនៃការកំណត់ពីកូដ៖

.. tabs::
    .. code-tab:: gdscript GDScript

        ProjectSettings.set_setting("application/run/max_fps", 60)
        ProjectSettings.set_setting("display/window/size/mode", DisplayServer.WINDOW_MODE_WINDOWED)

    .. code-tab:: csharp

        ProjectSettings.SetSetting("application/run/max_fps", 60);
        ProjectSettings.SetSetting("display/window/size/mode", (int)DisplayServer.WindowMode.Windowed);

ទោះជាយ៉ាងណាក៏ដោយ ការកំណត់គម្រោងជាច្រើនត្រូវបានអានតែម្តងគត់នៅពេលហ្គេមចាប់ផ្តើម។ បន្ទាប់ពី
នោះ ការផ្លាស់ប្តូរការកំណត់ជាមួយ ``set_setting()`` នឹងមិនមានប្រសិទ្ធភាពទេ។ ជំនួសមកវិញ
ការកំណត់ភាគច្រើនមានលក្ខណៈសម្បត្តិ ឬវិធីសាស្ត្រ (method) ដែលត្រូវគ្នានៅលើ runtime class ដូចជា
:ref:`Engine <class_Engine>` ឬ :ref:`DisplayServer <class_DisplayServer>`៖

.. tabs::
    .. code-tab:: gdscript GDScript

        Engine.max_fps = 60
        DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED)

    .. code-tab:: csharp

        Engine.MaxFps = 60;
        DisplayServer.WindowSetMode(DisplayServer.WindowMode.Windowed);

ជាទូទៅ ការកំណត់គម្រោងត្រូវបានចម្លងនៅពេល runtime នៅក្នុង classes
:ref:`Engine <class_Engine>`, :ref:`PhysicsServer2D <class_PhysicsServer2D>`,
:ref:`PhysicsServer3D <class_PhysicsServer3D>`,
:ref:`RenderingServer <class_RenderingServer>`,
:ref:`Viewport <class_Viewport>`, ឬ :ref:`Window <class_Window>`។ នៅក្នុងឯកសារយោង class
:ref:`ProjectSettings <class_ProjectSettings>` ការកំណត់នីមួយៗ
ភ្ជាប់ទៅកាន់លក្ខណៈសម្បត្តិ ឬវិធីសាស្ត្រ runtime ដែលសមមូលរបស់ពួកវា។

ការអានការកំណត់គម្រោង
----------------------

អ្នកអាចអានការកំណត់គម្រោងដោយប្រើ
:ref:`get_setting() <class_ProjectSettings_method_get_setting>` ឬ
:ref:`get_setting_with_override() <class_ProjectSettings_method_get_setting_with_override>`៖

.. tabs::
    .. code-tab:: gdscript GDScript

        var max_fps = ProjectSettings.get_setting("application/run/max_fps")
        var window_mode = ProjectSettings.get_setting("display/window/size/mode")

    .. code-tab:: csharp

        int maxFps = (int)ProjectSettings.GetSetting("application/run/max_fps");
        var windowMode = (DisplayServer.WindowMode)(int)ProjectSettings.GetSetting("display/window/size/mode");

ដោយសារការកំណត់គម្រោងជាច្រើនត្រូវបានអានតែម្តងគត់នៅពេលចាប់ផ្តើម តម្លៃនៅក្នុង
ការកំណត់គម្រោងអាចលែងត្រឹមត្រូវទៀតហើយ។ ក្នុងករណីទាំងនេះ វាជាការល្អប្រសើរជាងក្នុងការអាន
តម្លៃពីលក្ខណៈសម្បត្តិ ឬវិធីសាស្ត្រ runtime ដែលសមមូល៖

.. tabs::
    .. code-tab:: gdscript GDScript

        var max_fps = Engine.max_fps
        var window_mode = DisplayServer.window_get_mode()

    .. code-tab:: csharp

        int maxFps = Engine.MaxFps;
        DisplayServer.WindowMode windowMode = DisplayServer.WindowGetMode();

ការកែសម្រួល project.godot ដោយផ្ទាល់ដៃ
-------------------------------------

អ្នកអាចបើកឯកសារ ``project.godot`` ដោយប្រើកម្មវិធីកែសម្រួលអត្ថបទ ហើយផ្លាស់ប្តូរការកំណត់គម្រោង
ដោយផ្ទាល់ដៃ។ ចំណាំថា ប្រសិនបើឯកសារ ``project.godot`` មិនមាន
តម្លៃដែលបានរក្សាទុកសម្រាប់ការកំណត់ណាមួយទេ វាត្រូវបានចាត់ទុកថាជាតម្លៃលំនាំដើមនៃ
ការកំណត់នោះដោយស្វ័យប្រវត្តិ។ នេះមានន័យថា ប្រសិនបើអ្នកកំពុងកែសម្រួលឯកសារដោយដៃ អ្នកប្រហែលជា
ត្រូវសរសេរទាំងឈ្មោះការកំណត់ *និង* តម្លៃ។

ជាទូទៅ វាត្រូវបានណែនាំឱ្យប្រើបង្អួច Project Settings ជាជាង
កែសម្រួល ``project.godot`` ដោយដៃ។

ការកំណត់គម្រោងកម្រិតខ្ពស់
--------------------------

.. figure:: img/project_settings_advanced.webp
    :align: center

    ការកំណត់គម្រោងកម្រិតខ្ពស់

តាមលំនាំដើម មានតែការកំណត់គម្រោងមួយចំនួនប៉ុណ្ណោះដែលត្រូវបានបង្ហាញ។ ដើម្បីមើលការកំណត់គម្រោងទាំងអស់
សូមបើកប៊ូតុងបិទ/បើក **Advanced Settings**។
