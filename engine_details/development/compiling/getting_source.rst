.. _doc_getting_source:

ការទទួលយកកូដប្រភព
==================

.. highlight:: shell

ការទាញយកកូដប្រភពរបស់ Godot
---------------------------

មុនពេល :ref:`ចូលទៅក្នុងប្រព័ន្ធបង្កើត SCons <doc_introduction_to_the_buildsystem>`
និងចងក្រង Godot អ្នកត្រូវទាញយកកូដប្រភពរបស់ Godot ជាមុនសិន។

កូដប្រភពមាននៅលើ `GitHub <https://github.com/godotengine/godot>`__
ហើយទោះបីជាអ្នកអាចទាញយកវាដោយដៃតាមរយៈគេហទំព័រក៏ដោយ ជាទូទៅអ្នកគួរតែ
ទាញយកវាតាមរយៈប្រព័ន្ធគ្រប់គ្រងកំណែ ``git``។

ប្រសិនបើអ្នកកំពុងចងក្រងដើម្បីធ្វើការចូលរួមចំណែក ឬបញ្ជូន pull request អ្នកគួរតែ
អនុវត្តតាមការណែនាំពីទំព័រ `Pull request workflow <https://contributing.godotengine.org/en/latest/development/workflows/creating_pull_requests.html>`__។

ប្រសិនបើអ្នកមិនទាន់ដឹងច្រើនអំពី ``git`` នៅឡើយទេ មាន `មេរៀនណែនាំ <https://git-scm.com/book>`__
ជាច្រើននៅលើគេហទំព័រផ្សេងៗ។

ជាទូទៅ អ្នកត្រូវដំឡើង ``git`` និង/ឬកម្មវិធី GUI ណាមួយសម្រាប់ប្រើប្រាស់វា។

បន្ទាប់មក ដើម្បីទទួលបានកំណែអភិវឌ្ឍន៍ចុងក្រោយបំផុតនៃកូដប្រភព Godot
(មែកធាង ``master`` ដែលមិនទាន់មានស្ថិរភាព) អ្នកអាចប្រើ ``git clone``។

ប្រសិនបើអ្នកកំពុងប្រើកម្មវិធីបន្ទាត់ពាក្យបញ្ជា ``git`` អ្នកអាចធ្វើដូចនេះបានដោយបញ្ចូល
ពាក្យបញ្ជាខាងក្រោមក្នុង terminal៖

::

    git clone https://github.com/godotengine/godot.git
    # You can add the --depth 1 argument to omit the commit history (shallow clone).
    # A shallow clone is faster, but not all Git operations (like blame) will work.

សម្រាប់ការចេញផ្សាយដែលមានស្ថិរភាពណាមួយ សូមចូលទៅកាន់ `ទំព័រចេញផ្សាយ <https://github.com/godotengine/godot/releases>`__
ហើយចុចលើតំណភ្ជាប់សម្រាប់កំណែដែលអ្នកចង់បាន។
បន្ទាប់មក អ្នកអាចទាញយក និងពន្លាកូដប្រភពចេញពីតំណទាញយកនៅលើទំព័រនោះ។

ជាមួយនឹង ``git`` អ្នកក៏អាច clone កំណែដែលមានស្ថិរភាពបានដែរ ដោយបញ្ជាក់មែកធាង (branch) ឬស្លាក (tag) របស់វា
បន្ទាប់ពីអាគុយម៉ង់ ``--branch`` (ឬ ``-b``)៖

::

    # Clone the continuously maintained stable branch (`4.7` as of writing).
    git clone https://github.com/godotengine/godot.git -b 4.7

    # Clone the `4.7-stable` tag. This is a fixed revision that will never change.
    git clone https://github.com/godotengine/godot.git -b 4.7-stable

    # After cloning, optionally go to a specific commit.
    # This can be used to access the source code at a specific point in time,
    # e.g. for development snapshots, betas and release candidates.
    cd godot
    git checkout f4af8201bac157b9d47e336203d3e8a8ef729de2

`មែកធាងថែទាំ (maintenance branches) <https://github.com/godotengine/godot/branches/all>`__
ត្រូវបានប្រើដើម្បីចេញផ្សាយបំណះកែតម្រូវបន្ថែមលើកំណែ minor នីមួយៗ។

អ្នកអាចទទួលបានកូដប្រភពសម្រាប់ការចេញផ្សាយ និងការចេញផ្សាយមុននីមួយៗជាទម្រង់ ``.tar.xz`` ពី
`godotengine/godot-builds នៅលើ GitHub <https://github.com/godotengine/godot-builds/releases>`__។
ឯកសារនេះមិនមានព័ត៌មានគ្រប់គ្រងកំណែទេ ប៉ុន្តែមានទំហំទាញយកតូចជាងបន្តិច។

បន្ទាប់ពីទាញយកកូដប្រភពរបស់ Godot រួចរាល់
អ្នកអាច :ref:`បន្តទៅការចងក្រង Godot <doc_introduction_to_the_buildsystem>`។
