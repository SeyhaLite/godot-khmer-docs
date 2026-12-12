.. _doc_version_control_systems:

ប្រព័ន្ធគ្រប់គ្រងកំណែ (Version control systems)
===============================================

សេចក្តីផ្តើម
------------

Godot មានគោលបំណងធ្វើឱ្យមានភាពងាយស្រួលជាមួយ VCS (VCS-friendly) និងបង្កើតឯកសារដែលភាគច្រើនអាចអានបាន និងអាច merge បាន។

Plugin សម្រាប់ Version control
------------------------------

Godot ក៏គាំទ្រការប្រើប្រាស់ប្រព័ន្ធគ្រប់គ្រងកំណែនៅក្នុង editor ផ្ទាល់ផងដែរ។ ទោះជាយ៉ាងណាក៏ដោយ version control នៅក្នុង editor តម្រូវឱ្យមាន plugin សម្រាប់ VCS ជាក់លាក់ដែលអ្នកកំពុងប្រើប្រាស់។

គិតត្រឹមខែតុលា ឆ្នាំ 2025 មានតែ Git plugin មួយប៉ុណ្ណោះដែលអាចប្រើបាន ប៉ុន្តែសហគមន៍អាចបង្កើត VCS plugin បន្ថែមទៀត។

Git plugin ផ្លូវការ
~~~~~~~~~~~~~~~~~~~

ការប្រើប្រាស់ Git ពីខាងក្នុង editor ត្រូវបានគាំទ្រដោយ plugin ផ្លូវការ។ អ្នកអាចស្វែងរកកំណែចុងក្រោយបំផុតនៅលើ `GitHub <https://github.com/godotengine/godot-git-plugin/releases>`__។

ឯកសារណែនាំអំពីរបៀបប្រើប្រាស់ Git plugin អាចរកបាននៅលើ `wiki <https://github.com/godotengine/godot-git-plugin/wiki>`__ របស់វា។

ឯកសារដែលត្រូវដកចេញពី VCS
-------------------------

.. note::

    ចំណុចនេះរាយបញ្ជីឯកសារ និងថតដែលគួរតែត្រូវបានមិនអើពើពី version control នៅក្នុង Godot 4.1 និងជំនាន់ក្រោយៗ។

    បញ្ជីឯកសារ ឬថតដែលគួរតែត្រូវបានមិនអើពើពី version control នៅក្នុង Godot 3.x និង Godot 4.0 គឺខុសគ្នា **ទាំងស្រុង**។ នេះគឺសំខាន់ណាស់ ព្រោះ Godot 3.x និង 4.0 អាចរក្សាទុកព័ត៌មានសម្ងាត់សំខាន់ៗនៅក្នុង ``export_presets.cfg`` (ខុសពី Godot 4.1 និងជំនាន់ក្រោយៗ)។

    ប្រសិនបើអ្នកកំពុងប្រើ Godot 3 សូមពិនិត្យមើលទំព័រឯកសារកំណែ ``3.6`` ជំនួសវិញ។

មានឯកសារ និងថតមួយចំនួនដែល Godot បង្កើតដោយស្វ័យប្រវត្តិនៅពេលបើកគម្រោងនៅក្នុង editor ជាលើកដំបូង។ ដើម្បីជៀសវាងការធ្វើឱ្យឃ្លាំង version control របស់អ្នកហើមធំដោយសារទិន្នន័យដែលបានបង្កើត អ្នកគួរតែបន្ថែមពួកវាទៅក្នុង VCS ignore របស់អ្នក៖

- ``.godot/``៖ ថតនេះរក្សាទុកទិន្នន័យ cache ផ្សេងៗរបស់គម្រោង។
- ``*.translation``៖ ឯកសារទាំងនេះគឺជា :ref:`ការបកប្រែ <doc_internationalizing_games>` ដែលបាននាំចូលជាប្រព័ន្ធគោលពីរ (binary) ដែលបង្កើតចេញពីឯកសារ CSV។

អ្នកអាចឱ្យកម្មវិធីគ្រប់គ្រងគម្រោង Godot បង្កើត version control metadata ឱ្យអ្នកដោយស្វ័យប្រវត្តិនៅពេលបង្កើតគម្រោង។ នៅពេលជ្រើសរើសជម្រើស **Git** វានឹងបង្កើតឯកសារ ``.gitignore`` និង ``.gitattributes`` នៅក្នុង root នៃគម្រោង៖

.. figure:: img/version_control_systems_generate_metadata.webp
   :align: center
   :alt: ការបង្កើត version control metadata នៅក្នុងប្រអប់ New Project របស់កម្មវិធីគ្រប់គ្រងគម្រោង

   ការបង្កើត version control metadata នៅក្នុងប្រអប់ **New Project** របស់កម្មវិធីគ្រប់គ្រងគម្រោង

នៅក្នុងគម្រោងដែលមានស្រាប់ សូមជ្រើសរើសម៉ឺនុយ **Project** នៅផ្នែកខាងលើនៃ editor បន្ទាប់មកជ្រើសរើស **Version Control > Generate Version Control Metadata**។ នេះបង្កើតឯកសារដូចគ្នានឹងពេលអនុវត្តប្រតិបត្តិការនៅក្នុងកម្មវិធីគ្រប់គ្រងគម្រោងដែរ។

ការធ្វើការជាមួយ Git នៅលើ Windows
---------------------------------

កម្មវិធី Git for Windows ភាគច្រើនត្រូវបានកំណត់រចនាសម្ព័ន្ធដោយដាក់ ``core.autocrlf`` ទៅជា ``true``។ នេះអាចនាំឱ្យឯកសារត្រូវបានសម្គាល់ថាបានកែប្រែដោយ Git ដោយមិនចាំបាច់ ដោយសារ line endings របស់វាត្រូវបានបំប្លែងពី LF ទៅ CRLF ដោយស្វ័យប្រវត្តិ។

វាជាការប្រសើរក្នុងការកំណត់ជម្រើសនេះដូចខាងក្រោម៖

::

    git config --global core.autocrlf input

ការបង្កើត version control metadata ដោយប្រើកម្មវិធីគ្រប់គ្រងគម្រោង ឬ editor នឹងអនុវត្ត LF line endings ដោយស្វ័យប្រវត្តិតាមរយៈឯកសារ ``.gitattributes``។ ក្នុងករណីនេះ អ្នកមិនចាំបាច់ផ្លាស់ប្តូរការកំណត់រចនាសម្ព័ន្ធ Git របស់អ្នកទេ។

Git LFS
-------

Git LFS (Large File Storage) គឺជាផ្នែកបន្ថែម Git ដែលអនុញ្ញាតឱ្យអ្នកគ្រប់គ្រងឯកសារធំៗនៅក្នុង repository របស់អ្នក។ វាជំនួសឯកសារធំៗដោយ text pointers នៅខាងក្នុង Git ខណៈពេលដែលរក្សាទុកមាតិកាឯកសារនៅលើ remote server។ នេះមានប្រយោជន៍សម្រាប់ការគ្រប់គ្រង asset ធំៗ ដូចជា textures, ឯកសារសំឡេង និង 3D models ដោយមិនធ្វើឱ្យ Git repository របស់អ្នកហើមធំឡើយ។

.. note::

    នៅពេលប្រើប្រាស់ Git LFS អ្នកគួរតែប្រាកដថាវាត្រូវបានដំឡើង និងរៀបចំរួចរាល់មុនពេលអ្នក commit ឯកសារណាមួយទៅកាន់ repository របស់អ្នក។ ប្រសិនបើអ្នកបាន commit ឯកសារទៅកាន់ repository របស់អ្នករួចហើយ អ្នកនឹងត្រូវលុបពួកវាចេញពី repository ហើយបន្ថែមពួកវាម្តងទៀតបន្ទាប់ពីរៀបចំ Git LFS រួច។

    អ្នកអាចប្រើ ``git lfs migrate`` ដើម្បីបំប្លែងឯកសារដែលមានស្រាប់នៅក្នុង repository របស់អ្នក ប៉ុន្តែវិធីនេះមានភាពស៊ីជម្រៅជាង និងតម្រូវឱ្យមានការយល់ដឹងច្បាស់អំពី Git។

    វិធីសាស្ត្រទូទៅមួយគឺការរៀបចំ repository ថ្មីជាមួយ Git LFS (និង ``.gitattributes`` ត្រឹមត្រូវ) បន្ទាប់មកចម្លងឯកសារពី repository ចាស់ទៅ repository ថ្មី។ តាមវិធីនេះ អ្នកអាចធានាថាឯកសារទាំងអស់ត្រូវបានតាមដានដោយ LFS តាំងពីដំបូង។

ដើម្បីប្រើ Git LFS ជាមួយ Godot អ្នកត្រូវដំឡើងផ្នែកបន្ថែម Git LFS ហើយកំណត់រចនាសម្ព័ន្ធវាឱ្យតាមដានប្រភេទឯកសារដែលអ្នកចង់គ្រប់គ្រង។ អ្នកអាចធ្វើបែបនេះបានដោយដំណើរការពាក្យបញ្ជាខាងក្រោមនៅក្នុង terminal របស់អ្នក៖
::

    git lfs install

នេះនឹងបង្កើតឯកសារ ``.gitattributes`` នៅក្នុង repository របស់អ្នកដែលប្រាប់ Git ឱ្យប្រើ LFS សម្រាប់ប្រភេទឯកសារដែលបានបញ្ជាក់។ អ្នកអាចបន្ថែមប្រភេទឯកសារបន្ថែមទៀតដោយកែប្រែឯកសារ ``.gitattributes``។ ឧទាហរណ៍ ដើម្បីតាមដានឯកសារ GLB ទាំងអស់ អ្នកអាចធ្វើបែបនេះដោយដំណើរការពាក្យបញ្ជាខាងក្រោមនៅក្នុង terminal របស់អ្នក៖
::

    git lfs track "*.glb"

នៅពេលអ្នកបន្ថែម ឬកែប្រែឯកសារដែលត្រូវបានតាមដានដោយ LFS នោះ Git នឹងរក្សាទុកពួកវានៅក្នុង LFS ដោយស្វ័យប្រវត្តិជំនួសឱ្យប្រវត្តិ Git ធម្មតា។ អ្នកអាច push និង pull ឯកសារ LFS ដូចឯកសារ Git ធម្មតាដែរ ប៉ុន្តែសូមចងចាំថាឯកសារ LFS ត្រូវបានរក្សាទុកដាច់ដោយឡែកពីប្រវត្តិ Git ដែលនៅសល់របស់អ្នក។ នេះមានន័យថាអ្នកអាចនឹងត្រូវដំឡើង Git LFS នៅលើម៉ាស៊ីនណាមួយដែលអ្នក clone repository ទៅ ដើម្បីចូលប្រើឯកសារ LFS។

ខាងក្រោមនេះគឺជាគំរូឯកសារ ``.gitattributes`` ដែលអ្នកអាចប្រើជាចំណុចចាប់ផ្តើមសម្រាប់ Git LFS។ ប្រភេទឯកសារទាំងនេះត្រូវបានជ្រើសរើសដោយសារតែវាត្រូវបានប្រើប្រាស់ជាទូទៅ ប៉ុន្តែអ្នកអាចកែប្រែបញ្ជីដើម្បីបញ្ចូលប្រភេទ binary ណាមួយដែលអ្នកអាចមាននៅក្នុងគម្រោងរបស់អ្នក។

.. code-block:: unixconfig

    # Normalize EOL for all files that Git considers text files.
    * text=auto eol=lf

    # Git LFS Tracking (Assets)

    # 3D Models
    *.fbx filter=lfs diff=lfs merge=lfs -text
    *.gltf filter=lfs diff=lfs merge=lfs -text
    *.glb filter=lfs diff=lfs merge=lfs -text
    *.blend filter=lfs diff=lfs merge=lfs -text
    *.obj filter=lfs diff=lfs merge=lfs -text

    # Images
    *.png filter=lfs diff=lfs merge=lfs -text
    *.svg filter=lfs diff=lfs merge=lfs -text
    *.jpg filter=lfs diff=lfs merge=lfs -text
    *.jpeg filter=lfs diff=lfs merge=lfs -text
    *.gif filter=lfs diff=lfs merge=lfs -text
    *.tga filter=lfs diff=lfs merge=lfs -text
    *.webp filter=lfs diff=lfs merge=lfs -text
    *.exr filter=lfs diff=lfs merge=lfs -text
    *.hdr filter=lfs diff=lfs merge=lfs -text
    *.dds filter=lfs diff=lfs merge=lfs -text

    # Audio
    *.mp3 filter=lfs diff=lfs merge=lfs -text
    *.wav filter=lfs diff=lfs merge=lfs -text
    *.ogg filter=lfs diff=lfs merge=lfs -text

    # Font & Icon
    *.ttf filter=lfs diff=lfs merge=lfs -text
    *.otf filter=lfs diff=lfs merge=lfs -text
    *.ico filter=lfs diff=lfs merge=lfs -text

    # Godot LFS Specific
    *.scn filter=lfs diff=lfs merge=lfs -text
    *.res filter=lfs diff=lfs merge=lfs -text
    *.material filter=lfs diff=lfs merge=lfs -text
    *.anim filter=lfs diff=lfs merge=lfs -text
    *.mesh filter=lfs diff=lfs merge=lfs -text
    *.lmbake filter=lfs diff=lfs merge=lfs -text

សម្រាប់ព័ត៌មានបន្ថែមអំពី Git LFS សូមពិនិត្យមើលឯកសារផ្លូវការ៖
https://git-lfs.github.com/ និង https://docs.github.com/en/repositories/working-with-files/managing-large-files ។
