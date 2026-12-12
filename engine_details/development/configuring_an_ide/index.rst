:allow_comments: False

.. _doc_configuring_an_ide:

ការកំណត់រចនាសម្ព័ន្ធ IDE
========================

យើងសន្មត់ថាអ្នកបាន `ក្លូន <https://github.com/godotengine/godot>`_
និង :ref:`ចងក្រង <toc-devel-compiling>` Godot រួចរាល់ហើយ។

អ្នកអាចអភិវឌ្ឍ Godot យ៉ាងងាយស្រួលជាមួយកម្មវិធីកែសម្រួលអត្ថបទណាមួយ និងដោយការហៅ ``scons``
នៅលើបន្ទាត់ពាក្យបញ្ជា ប៉ុន្តែប្រសិនបើអ្នកចង់ធ្វើការជាមួយ IDE (បរិស្ថានអភិវឌ្ឍន៍រួមបញ្ចូលគ្នា)
ខាងក្រោមនេះជាការណែនាំអំពីការដំឡើងសម្រាប់កម្មវិធីពេញនិយមមួយចំនួន៖

.. toctree::
   :maxdepth: 1
   :name: toc-devel-configuring_an_ide

   android_studio
   clion
   code_blocks
   kdevelop
   qt_creator
   rider
   visual_studio
   visual_studio_code
   xcode

អ្នកក៏អាចប្រើ IDE ផ្សេងទៀតបានដែរ ប៉ុន្តែការដំឡើងសម្រាប់កម្មវិធីទាំងនោះមិនទាន់មានឯកសារណែនាំនៅឡើយទេ។

ប្រសិនបើកម្មវិធីកែសម្រួលរបស់អ្នកគាំទ្រ `language server protocol <https://microsoft.github.io/language-server-protocol/>`__
អ្នកអាចប្រើ `clangd <https://clangd.llvm.org>`__ សម្រាប់ការបំពេញកូដដោយស្វ័យប្រវត្តិ ការវិនិច្ឆ័យកំហុស និងមុខងារជាច្រើនទៀត។
អ្នកអាចបង្កើតមូលដ្ឋានទិន្នន័យចងក្រងសម្រាប់ប្រើជាមួយ clangd តាមវិធីមួយក្នុងចំណោមវិធីទាំងពីរខាងក្រោម៖

.. code-block:: shell

   # Generate compile_commands.json while compiling
   scons compiledb=yes

   # Generate compile_commands.json without compiling
   scons compiledb=yes compile_commands.json
