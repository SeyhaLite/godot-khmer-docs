.. _doc_introduction_to_editor_development:

សេចក្តីផ្តើមអំពីការអភិវឌ្ឍកម្មវិធីកែសម្រួល
==========================================

នៅលើទំព័រនេះ អ្នកនឹងបានសិក្សាអំពី៖

- **ការសម្រេចចិត្តផ្នែករចនា** នៅពីក្រោយ Godot editor។
- របៀបធ្វើការប្រកបដោយប្រសិទ្ធភាពលើកូដ C++ របស់ Godot editor។

ការណែនាំនេះសំដៅទៅលើអ្នករួមចំណែកម៉ាស៊ីនបច្ចុប្បន្ន ឬអនាគត។
ដើម្បីបង្កើតកម្មវិធីជំនួយកម្មវិធីកែសម្រួល (editor plugins) នៅក្នុង GDScript សូមមើល :ref:`doc_making_plugins` ជំនួសវិញ។

.. seealso::

    ប្រសិនបើអ្នកថ្មីសម្រាប់ Godot យើងសូមណែនាំឱ្យអ្នកអាន
    :ref:`doc_godot_design_philosophy` មុនពេលបន្ត។ ដោយសារ Godot editor
    គឺជាគម្រោង Godot ដែលសរសេរជាភាសា C++ ទស្សនវិជ្ជាភាគច្រើនរបស់ម៉ាស៊ីនអនុវត្ត
    ចំពោះកម្មវិធីកែសម្រួលផងដែរ។

ជម្រើសបច្ចេកទេស
----------------

Godot editor ត្រូវបានគូរដោយប្រើកម្មវិធីបង្ហាញរូបភាព (renderer) និង
:ref:`ប្រព័ន្ធ UI <doc_user_interface>` របស់ Godot។ វា *មិន* ពឹងផ្អែកលើ toolkit
ដូចជា GTK ឬ Qt ទេ។ នេះគឺស្រដៀងគ្នាក្នុងគោលគំនិតទៅនឹងកម្មវិធីដូចជា Blender។
ខណៈពេលដែលការប្រើប្រាស់ toolkits ធ្វើឱ្យកាន់តែងាយស្រួលក្នុងការទទួលបានរូបរាង "ដើម" (native) ពួកវា
ក៏ធ្ងន់ណាស់ដែរ ហើយអាជ្ញាប័ណ្ណរបស់ពួកវាមិនឆបគ្នាជាមួយអាជ្ញាប័ណ្ណរបស់ Godot ទេ។

កម្មវិធីកែសម្រួលត្រូវបានសរសេរទាំងស្រុងជាភាសា C++។ វាមិនអាចមានកូដ GDScript ឬ C# ណាមួយឡើយ។

រចនាសម្ព័ន្ធថតឯកសារ
---------------------

កូដរបស់កម្មវិធីកែសម្រួលត្រូវបានដាក់ដោយឯករាជ្យទាំងស្រុងនៅក្នុងថត
`editor/ <https://github.com/godotengine/godot/tree/master/editor>`__
នៃឃ្លាំងប្រភព Godot។

មុខងារកម្មវិធីកែសម្រួលមួយចំនួនក៏ត្រូវបានអនុវត្តតាមរយៈ
:ref:`ម៉ូឌុល <doc_custom_modules_in_cpp>` ផងដែរ។ ម៉ូឌុលទាំងនេះមួយចំនួនត្រូវបានបើកដំណើរការតែនៅក្នុង
ការបង្កើតកម្មវិធីកែសម្រួលប៉ុណ្ណោះ ដើម្បីកាត់បន្ថយទំហំ binary នៃគំរូនាំចេញ។ សូមមើលថត
`modules/ <https://github.com/godotengine/godot/tree/master/modules>`__
នៅក្នុងឃ្លាំងប្រភព Godot។

ឯកសារសំខាន់ៗមួយចំនួននៅក្នុងកម្មវិធីកែសម្រួលគឺ៖

- `editor/editor_node.cpp <https://github.com/godotengine/godot/blob/master/editor/editor_node.cpp>`__៖
  ឯកសារចាប់ផ្ដើមកម្មវិធីកែសម្រួលមេ។ មានប្រសិទ្ធភាពជា "main scene" នៃកម្មវិធីកែសម្រួល។
- `editor/project_manager/project_manager.cpp <https://github.com/godotengine/godot/blob/master/editor/project_manager/project_manager.cpp>`__៖
  ឯកសារចាប់ផ្ដើម Project Manager មេ។ មានប្រសិទ្ធភាពជា "main scene" នៃ Project Manager។
- `editor/scene/canvas_item_editor_plugin.cpp <https://github.com/godotengine/godot/blob/master/editor/scene/canvas_item_editor_plugin.cpp>`__៖
  viewport របស់កម្មវិធីកែសម្រួល 2D និងមុខងារពាក់ព័ន្ធ (របារឧបករណ៍នៅផ្នែកខាងលើ, របៀបកែសម្រួល, ឧបករណ៍ជំនួយ/បន្ទះដែលត្រួតលើគ្នា, …)។
- `editor/scene/3d/node_3d_editor_plugin.cpp <https://github.com/godotengine/godot/blob/master/editor/scene/3d/node_3d_editor_plugin.cpp>`__៖
  viewport របស់កម្មវិធីកែសម្រួល 3D និងមុខងារពាក់ព័ន្ធ (របារឧបករណ៍នៅផ្នែកខាងលើ, របៀបកែសម្រួល, បន្ទះដែលត្រួតលើគ្នា, …)។
- `editor/scene/3d/node_3d_editor_gizmos.cpp <https://github.com/godotengine/godot/blob/master/editor/scene/3d/node_3d_editor_gizmos.cpp>`__៖
  កន្លែងដែល 3D editor gizmos ត្រូវបានកំណត់ និងគូរ។
  ឯកសារនេះមិនមានឯកសារសមមូល 2D ទេ ព្រោះ 2D gizmos ត្រូវបានគូរដោយ nodes ខ្លួនឯងផ្ទាល់។

ភាពអាស្រ័យរបស់កម្មវិធីកែសម្រួលនៅក្នុងឯកសារ ``scene/``
------------------------------------------------------

នៅពេលធ្វើការលើមុខងារកម្មវិធីកែសម្រួល អ្នកអាចនឹងត្រូវកែប្រែឯកសារនៅក្នុង
GUI nodes របស់ Godot ដែលអ្នកអាចរកបាននៅក្នុងថត ``scene/``។

ច្បាប់មួយដែលត្រូវចងចាំគឺថាអ្នក **មិន** ត្រូវណែនាំភាពអាស្រ័យថ្មីទៅកាន់
includes របស់ ``editor/`` នៅក្នុងថតផ្សេងទៀតដូចជា ``scene/`` ឡើយ។ នេះអនុវត្តសូម្បីតែពេល
អ្នកប្រើ ``#ifdef TOOLS_ENABLED`` ក៏ដោយ។

ដើម្បីធ្វើឱ្យកូដមូលដ្ឋានកាន់តែងាយស្រួលតាមដាន និងឯករាជ្យជាងមុន លំដាប់ភាពអាស្រ័យដែលអនុញ្ញាតគឺ៖

- ``editor/`` -> ``scene/`` -> ``servers/`` -> ``core/``

នេះមានន័យថាឯកសារនៅក្នុង ``editor/`` អាចពឹងផ្អែកលើ includes ពី ``scene/``,
``servers/``, និង ``core/``។ ប៉ុន្តែ ឧទាហរណ៍ ខណៈពេលដែល ``scene/`` អាចពឹងផ្អែកលើ includes
ពី ``servers/`` និង ``core/`` វាមិនអាចពឹងផ្អែកលើ includes ពី ``editor/`` បានទេ។

បច្ចុប្បន្ន មានភាពអាស្រ័យមួយចំនួនទៅកាន់ includes របស់ ``editor/`` នៅក្នុងឯកសារ ``scene/``
ប៉ុន្តែ
`ពួកវាកំពុងស្ថិតក្នុងដំណើរការលុបចេញ <https://github.com/godotengine/godot/issues/53295>`__។

គន្លឹះអភិវឌ្ឍន៍
---------------

ដើម្បីធ្វើការកែលម្អយ៉ាងរហ័សនៅលើកម្មវិធីកែសម្រួល យើងសូមណែនាំឱ្យដំឡើងគម្រោងសាកល្បងមួយ ហើយ
:ref:`បើកវាពីបន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>` បន្ទាប់ពីចងក្រង
កម្មវិធីកែសម្រួល។ តាមវិធីនេះ អ្នកមិនចាំបាច់ឆ្លងកាត់ Project Manager រាល់
ពេលដែលអ្នកចាប់ផ្ដើម Godot នោះទេ។
