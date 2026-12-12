:allow_comments: False

ឯកសារ Godot – សាខា *master*
=============================

.. only:: not i18n

  .. note:: ឯកសាររបស់ Godot មានជាច្រើនភាសា និងច្រើនកំណែ។
            សូមពង្រីកផ្ទាំង "Read the Docs" នៅផ្នែកខាងក្រោមនៃរបារចំហៀង ដើម្បីមើលបញ្ជី។

.. only:: i18n

  .. note:: ឯកសារនេះត្រូវបានបកប្រែពី `ឯកសារដើមជាភាសាអង់គ្លេស
            <https://docs.godotengine.org/en/stable>`_ ដោយសមាជិកសហគមន៍
            នៅលើ `Weblate <https://hosted.weblate.org/projects/godot-engine/godot-docs>`_។

            អាស្រ័យលើកម្រិតនៃការបញ្ចប់ការបកប្រែ អ្នកអាចនឹងឃើញកថាខណ្ឌ
            ឬទំព័រទាំងមូលដែលនៅជាភាសាអង់គ្លេសនៅឡើយ។ អ្នកអាចជួយសហគមន៍បាន
            ដោយផ្តល់ការបកប្រែថ្មី ឬពិនិត្យមើលការបកប្រែដែលមានស្រាប់នៅលើ Weblate។

            សម្រាប់ពេលបច្ចុប្បន្ន ការបកប្រែតាមភាសាមានសម្រាប់តែសាខា "stable" ប៉ុណ្ណោះ។
            អ្នកនៅតែអាចមើលឯកសារជាភាសាអង់គ្លេសសម្រាប់កំណែម៉ាស៊ីនផ្សេងទៀតបាន
            ដោយប្រើផ្ទាំង "Read the Docs" នៅផ្នែកខាងក្រោមនៃរបារចំហៀង។

សូមស្វាគមន៍មកកាន់ឯកសារផ្លូវការរបស់ `Godot Engine <https://godotengine.org>`__
ដែលជាម៉ាស៊ីនបង្កើតហ្គេម 2D និង 3D ឥតគិតថ្លៃ និងបើកចំហកូដដែលដឹកនាំដោយសហគមន៍!
ប្រសិនបើអ្នកជាអ្នកថ្មីសម្រាប់ឯកសារនេះ យើងសូមណែនាំឱ្យអ្នកអាន
:ref:`ទំព័រណែនាំ <doc_about_intro>` ដើម្បីទទួលបានទិដ្ឋភាពទូទៅនៃអ្វីដែលឯកសារនេះមានផ្តល់ជូន។

ដើម្បីចាប់ផ្តើមអានឯកសារដែលពាក់ព័ន្ធ សូមជ្រើសរើសប្រអប់ដែលត្រូវនឹងកម្រិតរបស់អ្នក៖

.. raw:: html

    <style>
        .grid-container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            grid-template-rows: 1fr 1fr;
            gap: 0.375rem;
            grid-auto-flow: row;
            grid-template-areas:
            "new-to-game know-game-learn-godot"
            "know-godot-learn-godot contribute-to-godot";
        }

        .grid-item {
            padding: 1rem;
            border-radius: 0.375rem;
            text-align: center;
        }

        .grid-item,
        .grid-item:visited {
            color: hsla(0, 0%, 100%, 0.9);
        }

        .grid-item:hover,
        .grid-item:focus {
            text-decoration: none;
            filter: brightness(120%);
        }

        .grid-item:active {
            filter: brightness(80%);
        }

        .new-to-game {
            grid-area: new-to-game;
            background-color: #166534;
        }

        .know-game-learn-godot {
            grid-area: know-game-learn-godot;
            background-color: #115e59;
        }

        .know-godot-learn-godot {
            grid-area: know-godot-learn-godot;
            background-color: #1e3a8a;
        }

        .contribute-to-godot {
            grid-area: contribute-to-godot;
            background-color: #831843;
        }
    </style>
    <div class="grid-container">
        <a class="grid-item new-to-game" href="about/introduction.html">
            ខ្ញុំមិនធ្លាប់បង្កើតហ្គេមពីមុនមកទេ,<br>
            <strong>ខ្ញុំចង់បង្កើតហ្គេម។</strong>
        </a>
        <a class="grid-item know-game-learn-godot" href="getting_started/step_by_step/index.html">
            ខ្ញុំចេះបង្កើតហ្គេម,<br>
            <strong>ខ្ញុំចង់រៀនពីរបៀបប្រើ Godot។</strong>
            </a>
        <a class="grid-item know-godot-learn-godot" href="tutorials/index.html">
            ខ្ញុំចេះប្រើ Godot,<br>
            <strong>ខ្ញុំចង់រៀនប្រធានបទ Godot កម្រិតខ្ពស់បន្ថែមទៀត។</strong>
        </a>
        <a class="grid-item contribute-to-godot" href="https://contributing.godotengine.org/en/latest/index.html">
            ខ្ញុំចេះប្រើ Godot,<br>
            <strong>ខ្ញុំចង់រួមចំណែកដល់ Godot។</strong>
        </a>
    </div>
    <br>

អ្នកក៏អាចប្រើតារាងមាតិកានៅក្នុងរបារចំហៀង ដើម្បីចូលទៅកាន់ផ្នែកណាមួយនៃឯកសារ
សម្រាប់ប្រធានបទដែលអ្នកចាប់អារម្មណ៍បានយ៉ាងងាយស្រួលផងដែរ។ អ្នកក៏អាចប្រើមុខងារស្វែងរក
នៅជ្រុងខាងលើផ្នែកខាងឆ្វេងបានដែរ។

ចូលរួមចំណែក
------------

Godot Engine គឺជាគម្រោងបើកចំហកូដដែលបង្កើតឡើងដោយសហគមន៍អ្នកស្ម័គ្រចិត្ត។
ក្រុមការងារឯកសារតែងតែត្រូវការមតិកែលម្អ និងជំនួយរបស់អ្នក ដើម្បីកែលម្អមេរៀន
និងឯកសារយោងថ្នាក់ (class reference) ឱ្យកាន់តែប្រសើរឡើង។ ប្រសិនបើអ្នកមិនយល់ចំណុចណាមួយ
ឬមិនអាចរកឃើញអ្វីដែលអ្នកកំពុងស្វែងរកនៅក្នុងឯកសារទេ សូមជួយពួកយើងធ្វើឱ្យឯកសារកាន់តែប្រសើរ
ដោយប្រាប់ឱ្យពួកយើងដឹង!

សូមដាក់ស្នើបញ្ហា (issue) ឬ pull request នៅលើ `ឃ្លាំង GitHub <https://github.com/godotengine/godot-docs/issues>`_,
ជួយពួកយើង `បកប្រែឯកសារ <https://hosted.weblate.org/engage/godot-engine/>`_
ជាភាសារបស់អ្នក ឬជជែកជាមួយពួកយើងនៅលើឆានែល ``#documentation`` ក្នុង
`Godot Contributors Chat <https://chat.godotengine.org/>`_!

.. centered:: |weblate_widget|

ឯកសារសម្រាប់ប្រើក្រៅបណ្តាញ
---------------------------

ដើម្បីមើលឯកសារដោយគ្មានអ៊ីនធឺណិត អ្នកអាចទាញយកច្បាប់ចម្លង HTML (ធ្វើបច្ចុប្បន្នភាពរៀងរាល់ថ្ងៃចន្ទ)៖ `stable <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-html-stable.zip>`__, `latest <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-html-master.zip>`__, `3.6 <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-html-3.6.zip>`__។ សូមពន្លាបណ្ណសារ ZIP រួចបើកឯកសារ ``index.html`` នៅថ្នាក់លើបំផុតក្នុងកម្មវិធីរុករកគេហទំព័រ។

សម្រាប់ឧបករណ៍ចល័ត ឬកម្មវិធីអានសៀវភៅអេឡិចត្រូនិក អ្នកក៏អាចទាញយកច្បាប់ចម្លង ePub (ធ្វើបច្ចុប្បន្នភាពរៀងរាល់ថ្ងៃចន្ទ)៖ `stable <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-epub-stable.zip>`__, `latest <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-epub-master.zip>`__, `3.6 <https://nightly.link/godotengine/godot-docs/workflows/build_offline_docs/master/godot-docs-epub-3.6.zip>`__។ សូមពន្លាបណ្ណសារ ZIP រួចបើកឯកសារ ``GodotEngine.epub`` ក្នុងកម្មវិធីអានសៀវភៅអេឡិចត្រូនិក។

.. Below is the main table-of-content tree of the documentation website.
   It is hidden on the page itself, but it makes up the sidebar for navigation.

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: អំពី
   :name: sec-general

   about/introduction
   about/list_of_features
   about/system_requirements
   about/faq
   about/complying_with_licenses
   about/release_policy
   about/docs_changelog

.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: ចាប់ផ្តើមដំបូង
   :name: sec-learn

   getting_started/introduction/index
   getting_started/step_by_step/index
   getting_started/first_2d_game/index
   getting_started/first_3d_game/index


.. Sections below are split into two groups. First come meta sections, covering
   general matters. Below that different areas of the engine are listed.
   These sections are sorted alphabetically. Please keep them that way.
.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: សៀវភៅណែនាំ
   :name: sec-tutorials

   tutorials/best_practices/index
   tutorials/troubleshooting
   tutorials/editor/index
   tutorials/migrating/index

   tutorials/2d/index
   tutorials/3d/index
   tutorials/animation/index
   tutorials/assets_pipeline/index
   tutorials/audio/index
   tutorials/export/index
   tutorials/io/index
   tutorials/i18n/index
   tutorials/inputs/index
   tutorials/math/index
   tutorials/navigation/index
   tutorials/networking/index
   tutorials/performance/index
   tutorials/physics/index
   tutorials/platform/index
   tutorials/plugins/index
   tutorials/rendering/index
   tutorials/scripting/index
   tutorials/shaders/index
   tutorials/ui/index
   tutorials/xr/index


.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: ព័ត៌មានលម្អិតអំពីម៉ាស៊ីន
   :name: sec-engine-details

   engine_details/architecture/index
   engine_details/engine_api/index
   engine_details/development/index
   engine_details/editor/index
   engine_details/class_reference/index
   engine_details/file_formats/index


.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: សហគមន៍
   :name: sec-community

   community/asset_library/index
   community/asset_store/index
   community/channels
   community/tutorials


.. toctree::
   :hidden:
   :maxdepth: 1
   :caption: ឯកសារយោងថ្នាក់
   :name: sec-class-ref

   classes/index
