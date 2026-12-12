.. _doc_godot_cpp_docs_system:

ការបន្ថែមឯកសារ (Adding documentation)
======================================

.. note::

    ការបន្ថែមឯកសារសម្រាប់ GDExtensions អាចធ្វើទៅបានតែជាមួយ Godot 4.3 និងកំណែក្រោយៗប៉ុណ្ណោះ។

ប្រព័ន្ធឯកសាររបស់ GDExtension ដំណើរការស្រដៀងគ្នាទៅនឹងឯកសារដែលមានស្រាប់នៅក្នុង engine ដែរ៖ វាប្រើ
:ref:`ឯកសារ XML <doc_class_reference_primer>` (មួយសម្រាប់ថ្នាក់នីមួយៗ) ដើម្បីចងក្រងឯកសារអំពី constructors, properties, methods,
constants, signals និងអ្វីៗជាច្រើនទៀតដែលបានបង្ហាញ។

ដើម្បីចាប់ផ្តើម សូមកំណត់ថតឯកសារគម្រោងសាកល្បង (test project folder) នៃគម្រោងរបស់អ្នក ដែលគួរតែមានគម្រោង Godot
ដែលបានដំឡើង extension របស់អ្នករួចរាល់ និងដំណើរការបាន។ ប្រសិនបើអ្នកកំពុងប្រើ `godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__
គម្រោង GDExtension របស់អ្នកមានថត ``project`` រួចជាស្រេច។ ម្យ៉ាងវិញទៀត អ្នកអាចបន្ថែមវាដោយធ្វើតាមជំហាន
ដែលបានពិពណ៌នានៅក្នុង :ref:`doc_godot_cpp_getting_started`។
នៅខាងក្នុងថត ``project`` សូមដំណើរការពាក្យបញ្ជា terminal ខាងក្រោម៖

.. code-block:: shell

    # Replace "godot" with the full path to a Godot editor binary
    # if Godot is not installed in your `PATH`.
    godot --doctool ../ --gdextension-docs

ពាក្យបញ្ជានេះណែនាំ Godot ឱ្យបង្កើតឯកសារតាមរយៈពាក្យបញ្ជា ``--doctool`` និង ``--gdextension-docs``។
Argument ``../`` បញ្ជាក់ពីផ្លូវមូលដ្ឋាន (base path) នៃ GDExtension របស់អ្នក។

បន្ទាប់ពីដំណើរការពាក្យបញ្ជានេះ អ្នកគួរតែឃើញឯកសារ XML សម្រាប់ថ្នាក់ GDExtension ដែលបានចុះឈ្មោះរបស់អ្នក
នៅខាងក្នុងថត ``doc_classes`` ក្នុងគម្រោង GDExtension របស់អ្នក។ អ្នកអាចកែសម្រួលពួកវាឥឡូវនេះបាន
ប៉ុន្តែសម្រាប់មេរៀននេះ ឯកសារទទេគឺគ្រប់គ្រាន់ហើយ។

ឥឡូវនេះដែលអ្នកមានឯកសារ XML ដែលផ្ទុកឯកសាររបស់អ្នកហើយ ជំហានបន្ទាប់គឺបញ្ចូលពួកវាទៅក្នុង GDExtension binary របស់អ្នក។
ដោយសន្មតថាអ្នកកំពុងប្រើ SCons ជាប្រព័ន្ធស្ថាបនារបស់អ្នក អ្នកអាចបន្ថែមបន្ទាត់ខាងក្រោមទៅក្នុងឯកសារ ``SConstruct`` របស់អ្នក។
ប្រសិនបើអ្នកកំពុងប្រើ `godot-cpp-template <https://github.com/godotengine/godot-cpp-template>`__ ឯកសាររបស់អ្នកមានកូដសម្រាប់រឿងនេះរួចហើយ។

.. code-block:: py

    if env["target"] in ["editor", "template_debug"]:
        doc_data = env.GodotCPPDocData("src/gen/doc_data.gen.cpp", source=Glob("doc_classes/*.xml"))
        sources.append(doc_data)

លក្ខខណ្ឌ ``if`` ជៀសវាងការបន្ថែមឯកសារទៅក្នុង release builds នៃ GDExtension របស់អ្នក ដែលជាកន្លែងដែលវាមិនចាំបាច់។
បន្ទាប់មក SCons ផ្ទុកឯកសារ XML ទាំងអស់នៅក្នុងថត ``doc_classes`` ហើយបន្ថែមលទ្ធផល targets
ទៅក្នុង ``sources`` array ដើម្បីបញ្ចូលទៅក្នុង GDExtension build របស់អ្នក។

បន្ទាប់ពី build រួច សូមបើកគម្រោង Godot របស់អ្នកម្តងទៀត។ អ្នកអាចបើកឯកសារនៃថ្នាក់ extension ណាមួយរបស់អ្នក
ដោយប្រើ :kbd:`Ctrl + Click` លើឈ្មោះថ្នាក់នៅក្នុង script editor ឬនៅខាងក្នុងដោយស្វែងរកវានៅក្នុងប្រអប់ជំនួយ Editor
(Editor help dialog)។ ប្រសិនបើអ្វីៗដំណើរការទៅដោយរលូន អ្នកគួរតែឃើញអ្វីមួយដូចនេះ៖

.. image:: img/gdextension_docs_generation.webp

ការសរសេរ និងការតុបតែងឯកសារ
------------------------------

ទម្រង់នៃឯកសារ XML សម្រាប់យោងថ្នាក់ (class reference) គឺដូចគ្នាទៅនឹងទម្រង់ដែលប្រើដោយ Godot ដែរ។ វាត្រូវបានចងក្រងជាឯកសារនៅក្នុង
:ref:`doc_class_reference_primer`។

ប្រសិនបើអ្នកកំពុងស្វែងរកគន្លឹះដើម្បីសរសេរឯកសារដែលមានគុណភាពខ្ពស់ សូមមើល
`គោលការណ៍ណែនាំឯកសារ <https://contributing.godotengine.org/en/latest/development/documentation/index.html>`__ របស់ Godot។

ការបោះពុម្ពផ្សាយឯកសារតាមអ៊ីនធឺណិត
------------------------------------

អ្នកប្រហែលជាចង់បោះពុម្ពផ្សាយឯកសារយោងតាមអ៊ីនធឺណិតសម្រាប់ GDExtension របស់អ្នក ស្រដៀងនឹងគេហទំព័រនេះដែរ។
ជំហានសំខាន់បំផុតគឺការបង្កើតឯកសារ reStructuredText (``.rst``) ចេញពីឯកសារ XML យោងថ្នាក់របស់អ្នក៖

.. code-block:: shell

    # You need a version.py file, so download it first.
    curl -sSLO https://raw.githubusercontent.com/godotengine/godot/refs/heads/master/version.py

    # Edit version.py according to your project before proceeding.
    # Then, run the rst generator. You'll need to have Python installed for this command to work.
    curl -sSL https://raw.githubusercontent.com/godotengine/godot/master/doc/tools/make_rst.py | python3 - -o "docs/classes" -l "en" doc_classes

ឯកសារ ``.rst`` របស់អ្នកឥឡូវនេះនឹងមាននៅក្នុង ``docs/classes/``។ ចាប់ពីទីនេះ អ្នកអាចប្រើ
កម្មវិធីបង្កើតឯកសារណាមួយដែលគាំទ្រវាក្យសម្ព័ន្ធ reStructuredText ដើម្បីបង្កើតគេហទំព័រចេញពីពួកវា។

`godot-docs <https://github.com/godotengine/godot-docs>`_ ប្រើប្រាស់ `Sphinx <https://www.sphinx-doc.org/en/master/>`_។
អ្នកអាចប្រើឃ្លាំងនេះជាមូលដ្ឋានដើម្បីបង្កើតប្រព័ន្ធឯកសារផ្ទាល់ខ្លួនរបស់អ្នក។
មគ្គុទ្ទេសក៍ខាងក្រោមពិពណ៌នាអំពីជំហានមូលដ្ឋាន ប៉ុន្តែពួកវាមិនទាន់គ្រប់ជ្រុងជ្រោយទេ៖
អ្នកនឹងត្រូវការការយល់ដឹងផ្ទាល់ខ្លួនបន្តិចបន្តួចដើម្បីធ្វើឱ្យវាដំណើរការ។

1. បន្ថែម `godot-docs <https://github.com/godotengine/godot-docs>`_ ជា submodule ទៅក្នុងថត ``docs/`` របស់អ្នក។
2. ចម្លងឯកសារ ``conf.py``, ``index.rst``, ``.readthedocs.yaml`` របស់វាទៅក្នុង ``/docs/``។ ក្រោយមក អ្នកអាចសម្រេចចិត្តចម្លង និងកែសម្រួលឯកសារជាច្រើនទៀតរបស់ godot-docs ដូចជា ``_templates/layout.html``។
3. កែប្រែឯកសារទាំងនេះទៅតាមគម្រោងរបស់អ្នក។ នេះភាគច្រើនពាក់ព័ន្ធនឹងការកែតម្រូវផ្លូវ (paths) ដើម្បីចង្អុលទៅថតរង ``godot-docs`` ក៏ដូចជាអក្សរ (strings) ដើម្បីឆ្លុះបញ្ចាំងថាវាជាគម្រោងរបស់អ្នក ជាជាង Godot ដែលអ្នកកំពុងបង្កើតឯកសារសម្រាប់។
4. បង្កើតគណនីនៅលើ `readthedocs.org <http://readthedocs.org>`_។ នាំចូលគម្រោងរបស់អ្នក ហើយកែប្រែផ្លូវឯកសារមូលដ្ឋាន ``.readthedocs.yaml`` របស់វាទៅជា ``/docs/.readthedocs.yaml``។

នៅពេលដែលអ្នកបានបញ្ចប់ជំហានទាំងអស់នេះហើយ ឯកសាររបស់អ្នកគួរតែអាចចូលមើលបាននៅ ``<repository-name>.readthedocs.io``។
