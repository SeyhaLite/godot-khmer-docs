.. This page is only here to introduce the interface to the user broadly. To
   cover individual areas in greater detail, write the corresponding pages in
   the most appropriate section, and link them. E.g. the animation editor goes
   to the animation section. General pages, for instance, about the Project
   Manager, should go in the editor manual.

.. _doc_intro_to_the_editor_interface:

ទិដ្ឋភាពដំបូងនៃផ្ទៃប្រើប្រាស់របស់ Godot
=======================================

ទំព័រនេះនឹងផ្តល់ឱ្យអ្នកនូវទិដ្ឋភាពទូទៅដោយសង្ខេបអំពីផ្ទៃប្រើប្រាស់របស់ Godot។ យើងនឹងពិនិត្យមើលអេក្រង់មេ (main screens) និងផ្ទាំងចំហៀង (docks) ផ្សេងៗ ដើម្បីជួយឱ្យអ្នកស្គាល់ទីតាំងនីមួយៗ។

.. seealso:: សម្រាប់ការបកស្រាយលម្អិតពេញលេញអំពីផ្ទៃប្រើប្រាស់របស់កម្មវិធីកែសម្រួល និងរបៀបប្រើប្រាស់វា សូមមើល :ref:`សៀវភៅណែនាំកម្មវិធីកែសម្រួល <doc_editor_introduction>`។

កម្មវិធីគ្រប់គ្រងគម្រោង (Project Manager)
-----------------------------------------

នៅពេលអ្នកបើក Godot បង្អួចដំបូងដែលអ្នកឃើញគឺ Project Manager។ នៅក្នុងផ្ទាំងលំនាំដើម **Projects** អ្នកអាចគ្រប់គ្រងគម្រោងដែលមានស្រាប់ នាំចូល (import) ឬបង្កើតគម្រោងថ្មី និងមុខងារជាច្រើនទៀត។

.. image:: img/editor_intro_project_manager.webp

នៅផ្នែកខាងលើនៃបង្អួច មានផ្ទាំងមួយទៀតឈ្មោះថា **Asset Library**។ លើកដំបូងដែលអ្នកចូលទៅកាន់ផ្ទាំងនេះ អ្នកនឹងឃើញប៊ូតុង "Go Online"។ ដោយសារហេតុផលឯកជនភាព កម្មវិធីគ្រប់គ្រងគម្រោង Godot មិនភ្ជាប់អ៊ីនធឺណិតដោយស្វ័យប្រវត្តិទេ។ ដើម្បីផ្លាស់ប្តូរចំណុចនេះ សូមចុចប៊ូតុង "Go Online"។ អ្នកអាចផ្លាស់ប្តូរជម្រើសនេះនៅពេលក្រោយនៅក្នុងការកំណត់ (settings)។

នៅពេលដែលរបៀបបណ្តាញ (network mode) របស់អ្នកត្រូវបានកំណត់ជា "online" អ្នកអាចស្វែងរកគម្រោងគំរូ (demo projects) នៅក្នុងបណ្ណាល័យធនធានកូដបើកចំហ (asset library) ដែលរួមមានគម្រោងជាច្រើនដែលអភិវឌ្ឍដោយសហគមន៍៖

.. image:: img/editor_intro_project_templates.webp

ការកំណត់របស់ Project Manager អាចបើកបានដោយប្រើម៉ឺនុយ **Settings**៖

.. image:: img/editor_intro_settings.webp

ពីទីនេះ អ្នកអាចផ្លាស់ប្តូរភាសារបស់កម្មវិធីកែសម្រួល (លំនាំដើមគឺភាសារបស់ប្រព័ន្ធ) រចនាប័ទ្មផ្ទៃប្រើប្រាស់ (interface theme) មាត្រដ្ឋានបង្ហាញ (display scale) របៀបបណ្តាញ និងទម្រង់ឈ្មោះថតឯកសារ (directory naming convention)។

.. seealso:: ដើម្បីសិក្សាឱ្យស៊ីជម្រៅអំពី Project Manager សូមអាន :ref:`doc_project_manager`។


ទិដ្ឋភាពដំបូងនៃកម្មវិធីកែសម្រួល Godot
--------------------------------------

នៅពេលអ្នកបើកគម្រោងថ្មី ឬគម្រោងដែលមានស្រាប់ ផ្ទៃប្រើប្រាស់របស់កម្មវិធីកែសម្រួលនឹងបង្ហាញឡើង។ សូមពិនិត្យមើលផ្នែកសំខាន់ៗរបស់វា៖

.. image:: img/editor_intro_editor_empty.webp

តាមលំនាំដើម នៅតាមគែមខាងលើនៃបង្អួច វាមាន **ម៉ឺនុយមេ (main menu)** នៅខាងឆ្វេង ប៊ូតុងប្តូរ **កន្លែងធ្វើការ (workspace)** នៅកណ្តាល (workspace ដែលកំពុងសកម្មត្រូវបានរំលេចពណ៌) និងប៊ូតុង **សាកល្បងលេង (playtest)** ព្រមទាំងប៊ូតុងបិទបើក **Movie Maker Mode** នៅខាងស្តាំ៖

.. image:: img/editor_intro_top_menus.webp

នៅខាងក្រោមប៊ូតុង workspace បន្តិច :ref:`scenes <doc_key_concepts_overview_scenes>` ដែលបានបើកនឹងបង្ហាញជាផ្ទាំង (tabs)។ ប៊ូតុងបូក (+) នៅជាប់នឹងផ្ទាំងទាំងនោះនឹងបន្ថែម scene ថ្មីទៅក្នុងគម្រោង។ ជាមួយនឹងប៊ូតុងនៅខាងស្តាំបំផុត អ្នកអាចបិទបើករបៀបគ្មានការរំខាន (distraction-free mode) ដែលពង្រីក ឬស្ដារទំហំ **viewport** ដោយលាក់ **docks** នៅក្នុងផ្ទៃប្រើប្រាស់៖

.. image:: img/editor_intro_scene_selector.webp

នៅកណ្តាល ខាងក្រោមឧបករណ៍ជ្រើសរើស scene គឺជា **viewport** ដែលមាន **toolbar** របស់វានៅខាងលើ ជាកន្លែងដែលអ្នកនឹងរកឃើញឧបករណ៍ផ្សេងៗសម្រាប់ផ្លាស់ទី បង្រួមពង្រីក ឬចាក់សោ nodes របស់ scene (បច្ចុប្បន្ន workspace 3D កំពុងសកម្ម)៖

.. image:: img/editor_intro_3d_viewport.webp

Toolbar នេះផ្លាស់ប្តូរទៅតាមបរិបទ និង node ដែលបានជ្រើសរើស។ ខាងក្រោមនេះជា toolbar 2D៖

.. image:: img/editor_intro_toolbar_2d.webp

ខាងក្រោមនេះជា toolbar 3D៖

.. image:: img/editor_intro_toolbar_3d.webp

.. seealso:: ដើម្បីស្វែងយល់បន្ថែមអំពី workspaces សូមអាន :ref:`doc_intro_to_the_editor_interface_five_screens`។

.. seealso:: ដើម្បីស្វែងយល់បន្ថែមអំពី viewport 3D និង 3D ជាទូទៅ សូមអាន :ref:`doc_introduction_to_3d`។

នៅសងខាងនៃ viewport មាន **docks**។ ហើយនៅផ្នែកខាងក្រោមនៃបង្អួចមាន **bottom panel**។

សូមពិនិត្យមើល docks។ **FileSystem** dock រាយបញ្ជីឯកសារគម្រោងរបស់អ្នក រួមមាន scripts រូបភាព សំឡេង និងច្រើនទៀត៖

.. image:: img/editor_intro_filesystem_dock.webp

**Scene** dock រាយបញ្ជី nodes នៃ scene ដែលកំពុងសកម្ម៖

.. image:: img/editor_intro_scene_dock.webp

**Inspector** អនុញ្ញាតឱ្យអ្នកកែសម្រួល properties នៃ node ដែលបានជ្រើសរើស៖

.. image:: img/editor_intro_inspector_dock.webp

.. seealso:: ដើម្បីអានបន្ថែមអំពី inspector សូមមើល :ref:`doc_editor_inspector_dock`។

.. seealso:: Docks អាចត្រូវបានកែតម្រូវតាមចិត្ត។ អានបន្ថែមនៅ :ref:`doc_customizing_editor_moving_docks`។

**Bottom panel** ដែលស្ថិតនៅខាងក្រោម viewport គឺជាកន្លែងផ្ទុក debug console, កម្មវិធីកែសម្រួលចលនា (animation editor), ឧបករណ៍លាយសំឡេង (audio mixer) និងច្រើនទៀត។ ពួកវាអាចប្រើប្រាស់ទំហំអេក្រង់ច្រើន ហេតុដូច្នេះហើយទើបពួកវាត្រូវបានបត់ទុកជាលំនាំដើម៖

.. image:: img/editor_intro_bottom_panels.webp

នៅពេលអ្នកចុចលើមួយក្នុងចំណោមនោះ វានឹងលាតបញ្ឈរឡើង។ ខាងក្រោម អ្នកអាចឃើញកម្មវិធីកែសម្រួលចលនាដែលបានបើក៖

.. image:: img/editor_intro_bottom_panel_animation.webp

Bottom panels ក៏អាចបង្ហាញ ឬលាក់បានផងដែរ ដោយប្រើផ្លូវកាត់ (shortcuts) ដែលបានកំណត់នៅក្នុង **Editor Settings > Shortcuts** នៅក្រោមប្រភេទ **Bottom Panels**។

.. _doc_intro_to_the_editor_interface_five_screens:

អេក្រង់មេទាំងប្រាំ
------------------

មានប៊ូតុងអេក្រង់មេ (main screen) ចំនួនប្រាំនៅចំកណ្តាលផ្នែកខាងលើនៃកម្មវិធីកែសម្រួល៖ 2D, 3D, Script, Game និង Asset Library។

អ្នកនឹងប្រើ **អេក្រង់ 2D** សម្រាប់ហ្គេមគ្រប់ប្រភេទ។ បន្ថែមពីលើហ្គេម 2D អេក្រង់ 2D ក៏ជាកន្លែងដែលអ្នកនឹងបង្កើតផ្ទៃប្រើប្រាស់ (interfaces) របស់អ្នកផងដែរ។

.. image:: img/editor_intro_workspace_2d.webp

នៅក្នុង **អេក្រង់ 3D** អ្នកអាចធ្វើការជាមួយ meshes, ពន្លឺ (lights) និងរចនា levels សម្រាប់ហ្គេម 3D។

.. image:: img/editor_intro_workspace_3d.webp

.. note:: អាន :ref:`doc_introduction_to_3d` សម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពី **អេក្រង់មេ 3D**។

**អេក្រង់ Game** គឺជាកន្លែងដែលគម្រោងរបស់អ្នកនឹងបង្ហាញនៅពេលដំណើរការវាពីកម្មវិធីកែសម្រួល។ អ្នកអាចសាកល្បងលេងគម្រោងរបស់អ្នក ផ្អាកវា និងកែសម្រួលវាក្នុងពេលជាក់ស្តែង (real time)។ សូមចំណាំថា នេះគឺសម្រាប់សាកល្បងថាតើការកែសម្រួលដំណើរការយ៉ាងដូចម្តេច រាល់ការផ្លាស់ប្តូរដែលធ្វើនៅទីនេះមិនត្រូវបានរក្សាទុកឡើយនៅពេលហ្គេមឈប់ដំណើរការ។

.. image:: img/editor_intro_workspace_game.webp

**អេក្រង់ Script** គឺជាកម្មវិធីកែសម្រួលកូដពេញលេញ ដែលមាន debugger, មុខងារបំពេញកូដស្វ័យប្រវត្តិដ៏សម្បូរបែប និងឯកសារយោង class ភ្ជាប់មកជាមួយ។

.. image:: img/editor_intro_workspace_script.webp

ចុងក្រោយ **Asset Store** គឺជាឃ្លាំងនៃ addons, scripts, ឧបករណ៍ និងធនធានផ្សេងទៀតដែលដាក់ស្នើដោយអ្នកប្រើប្រាស់ ដើម្បីប្រើប្រាស់ក្នុងគម្រោងរបស់អ្នក។

.. image:: img/editor_intro_workspace_assetstore.webp

.. seealso::

    អ្នកអាចស្វែងយល់បន្ថែមអំពី Asset Store នៅក្នុង :ref:`doc_what_is_asset_store`។

.. _doc_intro_to_the_editor_interface_integrated_class_reference:

ឯកសារយោង class ដែលភ្ជាប់មកជាមួយ
-----------------------------------

Godot ភ្ជាប់មកជាមួយឯកសារយោង class ដែលបង្កប់ស្រាប់។

អ្នកអាចស្វែងរកព័ត៌មានអំពី class, method, property, constant, ឬ signal ដោយវិធីណាមួយក្នុងចំណោមវិធីខាងក្រោម៖

* ចុច :kbd:`F1` (ឬ :kbd:`Opt + Space` នៅលើ macOS ឬ :kbd:`Fn + F1` សម្រាប់កុំព្យូទ័រយួរដៃដែលមានគ្រាប់ចុច :kbd:`Fn`) នៅកន្លែងណាក៏បានក្នុងកម្មវិធីកែសម្រួល។
* ចុចប៊ូតុង "Search Help" នៅផ្នែកខាងស្តាំខាងលើនៃអេក្រង់មេ Script។
* ចុចលើម៉ឺនុយ Help និង Search Help។
* ចុច :kbd:`Ctrl + Click` (:kbd:`Cmd + Click` នៅលើ macOS) លើឈ្មោះ class, ឈ្មោះ function, ឬអថេរដែលមានស្រាប់នៅក្នុងកម្មវិធីកែសម្រួល script។

.. image:: img/editor_intro_search_help_button.webp

នៅពេលអ្នកធ្វើតាមវិធីណាមួយទាំងនេះ បង្អួចមួយនឹងលេចឡើង។ វាយបញ្ចូលដើម្បីស្វែងរកធាតុណាមួយ។ អ្នកក៏អាចប្រើវាដើម្បីរុករក objects និង methods ដែលមានផងដែរ។

.. image:: img/editor_intro_search_help.webp

ចុចពីរដង (double-click) លើធាតុណាមួយដើម្បីបើកទំព័រដែលត្រូវគ្នានៅក្នុងអេក្រង់មេ script។

.. image:: img/editor_intro_help_class_animated_sprite.webp

ម្យ៉ាងទៀត

* ចុចខណៈពេលកំពុងសង្កត់ :kbd:`Ctrl` (:kbd:`Cmd` នៅលើ macOS) លើឈ្មោះ class, ឈ្មោះ function, ឬអថេរដែលមានស្រាប់នៅក្នុងកម្មវិធីកែសម្រួល script។
* ចុចកណ្តុរស្តាំ (right-clicking) លើ nodes ហើយជ្រើសរើស **Open Documentation** ឬជ្រើសរើស **Lookup Symbol** សម្រាប់ធាតុនៅក្នុងកម្មវិធីកែសម្រួល script នឹងបើកឯកសាររបស់ពួកវាដោយផ្ទាល់។
