.. _doc_configuring_an_ide_kdevelop:

KDevelop
========

`KDevelop <https://www.kdevelop.org>`_ គឺជា IDE ប្រភពបើកចំហ និងឥតគិតថ្លៃសម្រាប់ប្រព័ន្ធប្រតិបត្តិការកុំព្យូទ័រទាំងអស់។

ការនាំចូលគម្រោង
---------------

- ពីអេក្រង់មេរបស់ KDevelop សូមជ្រើសរើស **Open Project**។

.. figure:: img/kdevelop_newproject.webp
   :figclass: figure-w480
   :align: center

   អេក្រង់មេរបស់ KDevelop។

- ចូលទៅកាន់ថតឫសរបស់ Godot ហើយជ្រើសរើសវា។
- នៅលើអេក្រង់បន្ទាប់ សូមជ្រើសរើស **Custom Build System** សម្រាប់ **Project Manager**។

.. figure:: img/kdevelop_custombuild.webp
   :figclass: figure-w480
   :align: center

- បន្ទាប់ពីគម្រោងត្រូវបាននាំចូល សូមបើកការកំណត់រចនាសម្ព័ន្ធគម្រោងដោយចុចកណ្ដុរស្ដាំលើវា
  នៅក្នុងផ្ទាំង **Projects** ហើយជ្រើសរើសជម្រើស **Open Configuration..**។

.. figure:: img/kdevelop_openconfig.webp
   :figclass: figure-w480
   :align: center

- នៅក្រោម **Language Support** សូមបើកផ្ទាំង **Includes/Imports** ហើយបន្ថែមផ្លូវខាងក្រោម៖

  .. code-block:: none

     .  // A dot, to indicate the root of the Godot project
     core/
     core/os/
     core/math/
     drivers/
     platform/<your_platform>/  // Replace <your_platform> with a folder
                                   corresponding to your current platform

.. figure:: img/kdevelop_addincludes.webp
   :figclass: figure-w480
   :align: center

- អនុវត្តការផ្លាស់ប្តូរ។
- នៅក្រោម **Custom Build System** សូមបន្ថែម build configuration ថ្មីមួយជាមួយការកំណត់ខាងក្រោម៖

  +-----------------+--------------------------------------------------------------------------------+
  | Build Directory | *ទទេ*                                                                          |
  +-----------------+--------------------------------------------------------------------------------+
  | Enable          | **True**                                                                       |
  +-----------------+--------------------------------------------------------------------------------+
  | Executable      | **scons**                                                                      |
  +-----------------+--------------------------------------------------------------------------------+
  | Arguments       | សូមមើល :ref:`doc_introduction_to_the_buildsystem` សម្រាប់បញ្ជីអាគុយម៉ង់ពេញលេញ។ |
  +-----------------+--------------------------------------------------------------------------------+

.. figure:: img/kdevelop_buildconfig.webp
   :figclass: figure-w480
   :align: center

- អនុវត្តការផ្លាស់ប្តូរ ហើយបិទផ្ទាំងកំណត់រចនាសម្ព័ន្ធ។

ការបំបាត់កំហុសគម្រោង
--------------------

- ជ្រើសរើស **Run > Configure Launches...** ពីម៉ឺនុយខាងលើ។

.. figure:: img/kdevelop_configlaunches.webp
   :figclass: figure-w480
   :align: center

- ចុច **Add** ដើម្បីបង្កើត launch configuration ថ្មីមួយ។
- ជ្រើសរើសជម្រើស **Executable** ហើយបញ្ជាក់ផ្លូវទៅកាន់ឯកសារប្រតិបត្តិរបស់អ្នកដែលមានទីតាំងនៅក្នុង
  ថត ``<Godot root directory>/bin``។ ឈ្មោះអាស្រ័យលើការកំណត់រចនាសម្ព័ន្ធបង្កើតរបស់អ្នក
  ឧទាហរណ៍ ``godot.linuxbsd.editor.dev.x86_64`` សម្រាប់ប្រព័ន្ធប្រតិបត្តិការ LinuxBSD 64-bit ដែលមាន
  ``platform=linuxbsd``, ``target=editor``, និង ``dev_build=yes``។

.. figure:: img/kdevelop_configlaunches2.webp
   :figclass: figure-w480
   :align: center

ប្រសិនបើអ្នកជួបប្រទះបញ្ហាណាមួយ សូមសួររកជំនួយនៅក្នុង
`ប៉ុស្តិ៍សហគមន៍ណាមួយរបស់ Godot <https://godotengine.org/community>`__។
