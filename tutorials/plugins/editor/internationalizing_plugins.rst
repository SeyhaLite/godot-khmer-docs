.. _doc_internationalizing_plugins:

ការធ្វើអន្តរជាតូបនីយកម្មសម្រាប់កម្មវិធីបន្ថែម (Internationalizing plugins)
==========================================================================

ដូចគ្នាទៅនឹងរបៀបដែល :ref:`doc_internationalizing_games` ដំណើរការដែរ អ្នកអាចបង្កើតការបកប្រែ
សម្រាប់កម្មវិធីបន្ថែមរបស់កម្មវិធីកែសម្រួល (editor plugins)។ អ្វីៗគ្រប់យ៉ាងដែលអនុវត្តចំពោះហ្គេម ក៏អនុវត្តចំពោះកម្មវិធីបន្ថែមផងដែរ
ប៉ុន្តែដំណើរការនៃការបើកដំណើរការការបកប្រែសម្រាប់កម្មវិធីបន្ថែមមានភាពខុសគ្នាបន្តិចបន្តួច។

បន្ទាប់ពីបង្កើតឯកសារ CSV ឬ POT និងបង្កើតការបកប្រែរួច អ្នកមិនអាចគ្រាន់តែផ្ទុកការបកប្រែនៅក្នុងការកំណត់គម្រោង (project settings) នោះទេ។
ផ្ទុយទៅវិញ អ្នកត្រូវតែឆ្លងកាត់ :ref:`class_TranslationServer` ដើម្បីបន្ថែម :ref:`class_TranslationDomain` ថ្មីមួយ។

::

    func _enter_tree():
        var domain = TranslationServer.get_or_add_domain("addons/my_plugin")
        var dir = "res://addons/my_plugin/locale"
        for file in DirAccess.get_files_at(dir):
            var translation = ResourceLoader.load(dir.path_join(file)) as Translation
            if translation:
                domain.add_translation(translation)

        # Existing plugin initialization...

កូដខាងលើនឹងផ្ទុកការបកប្រែទាំងអស់ដែលមានសម្រាប់កម្មវិធីបន្ថែមរបស់អ្នក ដោយសន្មតថាការបកប្រែទាំងនោះ
ស្ថិតនៅក្នុងថត ``addons/my_plugin/locale``។ អ្នកក៏គួរតែជ្រើសរើសឈ្មោះ translation domain តែមួយគត់
ដើម្បីជៀសវាងការប៉ះទង្គិចជាមួយ domain ផ្សេងទៀត។ ការប្រើប្រាស់ផ្លូវ (path) របស់កម្មវិធីបន្ថែមរបស់អ្នក
ជាឈ្មោះ domain ធានាបាននូវចំណុចនេះ។

ប្រសិនបើយើងពិចារណាអំពី dock ពី :ref:`doc_making_plugins_custom_dock` ឥឡូវនេះអ្នកត្រូវប្រាប់ dock នោះ
ឱ្យប្រើប្រាស់ translation domain នេះ៖

::

    dock.set_translation_domain("addons/my_plugin")

រឿងចុងក្រោយដែលអ្នកត្រូវធ្វើ គឺលុប translation domain ចេញនៅពេលកម្មវិធីបន្ថែមត្រូវបានបិទ៖

::

    func _exit_tree():
        # Existing plugin cleanup...
        TranslationServer.remove_domain("addons/my_plugin")

បន្ទាប់ពីធ្វើរឿងទាំងអស់នេះរួច អ្នកអាចផ្លាស់ប្តូរភាសារបស់កម្មវិធីកែសម្រួលដើម្បីពិនិត្យមើលការបកប្រែរបស់អ្នក។

.. note::

    អ្នកនឹងត្រូវបិទ ហើយបើកកម្មវិធីបន្ថែមរបស់អ្នកឡើងវិញម្តង ព្រោះវាត្រូវហៅ
    :ref:`_enter_tree() <class_Node_private_method__enter_tree>` ដើម្បីផ្ទុកការបកប្រែ។
