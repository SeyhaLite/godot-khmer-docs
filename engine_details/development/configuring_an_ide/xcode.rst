.. _doc_configuring_an_ide_xcode:

Xcode
=====

`Xcode <https://developer.apple.com/xcode>`_ គឺជា IDE ឥតគិតថ្លៃសម្រាប់តែ macOS ប៉ុណ្ណោះ។ អ្នកអាច
ទាញយកវាពី Mac App Store។

ការនាំចូលគម្រោង
---------------

- ពីអេក្រង់មេរបស់ Xcode សូមបង្កើតគម្រោងថ្មីមួយដោយប្រើគំរូ **Other > External Build System**។

.. figure:: img/xcode_1_create_external_build_project.webp
   :figclass: figure-w480
   :align: center

- ឥឡូវនេះសូមជ្រើសរើសឈ្មោះសម្រាប់គម្រោងរបស់អ្នក ហើយកំណត់ផ្លូវទៅកាន់ឯកសារប្រតិបត្តិ scons នៅក្នុង build tool (ដើម្បីស្វែងរកផ្លូវ អ្នកអាចវាយ ``where scons`` នៅក្នុង terminal)។

.. figure:: img/xcode_2_set_external_build_project_parameters.webp
   :figclass: figure-w480
   :align: center

- បើក target មេពីផ្នែក **Targets** ហើយជ្រើសរើសផ្ទាំង **Info**។

.. figure:: img/xcode_3_configure_scons.webp
   :figclass: figure-w480
   :align: center

- បំពេញទម្រង់ជាមួយការកំណត់ខាងក្រោម៖

  +-----------+--------------------------------------------------------------------------------+
  | Arguments | សូមមើល :ref:`doc_introduction_to_the_buildsystem` សម្រាប់បញ្ជីអាគុយម៉ង់ពេញលេញ។ |
  +-----------+--------------------------------------------------------------------------------+
  | Directory | ផ្លូវពេញលេញទៅកាន់ថតឫសរបស់ Godot                                                |
  +-----------+--------------------------------------------------------------------------------+

- បន្ថែម Command Line Tool target ដែលនឹងត្រូវបានប្រើសម្រាប់ការធ្វើលិបិក្រមគម្រោងដោយ
  ជ្រើសរើស **File > New > Target...**។

.. figure:: img/xcode_4_add_new_target.webp
   :figclass: figure-w480
   :align: center

- ជ្រើសរើស **macOS > Application > Command Line Tool**។

.. figure:: img/xcode_5_select_command_line_target.webp
   :figclass: figure-w480
   :align: center

.. note:: ដាក់ឈ្មោះវាឱ្យច្បាស់ដើម្បីឱ្យអ្នកដឹងថាមិនត្រូវចងក្រងជាមួយ target នេះទេ (ឧទាហរណ៍ ``GodotXcodeIndex``)។

- សម្រាប់ target នេះ សូមបើកផ្ទាំង **Build Settings** ហើយស្វែងរក **Header Search Paths**។
- កំណត់ **Header Search Paths** ទៅជាផ្លូវដាច់ខាតទៅកាន់ថតឫសរបស់ Godot។ អ្នកក៏ត្រូវ
  រួមបញ្ចូលថតរងផងដែរ។ ដើម្បីសម្រេចបាននូវចំណុចនេះ សូមបន្ថែមសញ្ញាផ្កាយពីរ (``**``) នៅ
  ចុងបញ្ចប់នៃផ្លូវ ឧទាហរណ៍ ``/Users/me/repos/godot-source/**``។

- បន្ថែមកូដប្រភពរបស់ Godot ទៅក្នុងគម្រោងដោយអូស និងទម្លាក់វាចូលទៅក្នុងកម្មវិធីរុករកឯកសារគម្រោង។
- ជ្រើសរើស **Create groups** សម្រាប់ជម្រើស **Added folders** ហើយធីក *តែ*
  command line indexing target របស់អ្នកនៅក្នុងផ្នែក **Add to targets**។

.. figure:: img/xcode_6_after_add_godot_source_to_project.webp
   :figclass: figure-w480
   :align: center

- ឥឡូវនេះ Xcode នឹងធ្វើលិបិក្រមឯកសារ។ ដំណើរការនេះអាចចំណាយពេលពីរបីនាទី។
- នៅពេល Xcode ធ្វើលិបិក្រមរួចរាល់ អ្នកគួរតែមានមុខងារ jump-to-definition
  ការបំពេញដោយស្វ័យប្រវត្តិ និងការបន្លិចវាក្យសម្ព័ន្ធពេញលេញ។

ការបំបាត់កំហុសគម្រោង
--------------------

ដើម្បីបើកដំណើរការការគាំទ្រការបំបាត់កំហុស អ្នកត្រូវកែសម្រួល build និង run schemes របស់ external build target។

- បើក scheme editor នៃ external build target។
- ស្វែងរកផ្នែក **Build > Post Actions**។
- បន្ថែម script run action ថ្មីមួយ
- នៅក្រោម **Provide build settings from** សូមជ្រើសរើសគម្រោងរបស់អ្នក។ នេះអនុញ្ញាតឱ្យយោង
  ទៅថតគម្រោងនៅក្នុងស្គ្រីប។
- បង្កើតស្គ្រីបមួយដែលនឹងផ្តល់ឱ្យ binary នូវឈ្មោះដែល Xcode អាចស្គាល់បាន ឧទាហរណ៍៖

.. code-block:: shell

  ln -f ${PROJECT_DIR}/godot/bin/godot.macos.tools.64 ${PROJECT_DIR}/godot/bin/godot

.. figure:: img/xcode_7_setup_build_post_action.webp
   :figclass: figure-w480
   :align: center

- បង្កើត external build target។

- បើក scheme editor ម្តងទៀត ហើយជ្រើសរើស **Run**។

.. figure:: img/xcode_8_setup_run_scheme.webp
   :figclass: figure-w480
   :align: center

- កំណត់ **Executable** ទៅកាន់ឯកសារដែលអ្នកបានភ្ជាប់នៅក្នុងស្គ្រីប post-build action របស់អ្នក។
- ធីក **Debug executable**។
- អ្នកអាចបន្ថែមអាគុយម៉ង់ពីរនៅលើផ្ទាំង **Arguments**៖
  ទង់ ``-e`` បើកកម្មវិធីកែសម្រួលជំនួសឱ្យ Project Manager ហើយអាគុយម៉ង់ ``--path``
  ប្រាប់ឯកសារប្រតិបត្តិឱ្យបើកគម្រោងដែលបានបញ្ជាក់ (ត្រូវតែផ្តល់ជាផ្លូវ *ដាច់ខាត*
  ទៅកាន់ថតឫសនៃគម្រោង មិនមែនឯកសារ ``project.godot`` ទេ)។

ដើម្បីពិនិត្យមើលថាអ្វីៗគ្រប់យ៉ាងដំណើរការល្អ សូមដាក់ breakpoint នៅក្នុង ``platform/macos/godot_main_macos.mm`` ហើយ
ដំណើរការគម្រោង។

ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង
`ប៉ុស្តិ៍សហគមន៍ណាមួយរបស់ Godot <https://godotengine.org/community>`__។
