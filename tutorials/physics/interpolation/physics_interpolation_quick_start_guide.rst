.. _doc_physics_interpolation_quick_start_guide:

មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័ស
==========================

- បើកអន្តរប៉ូលកម្មរូបវិទ្យា៖ :ref:`Project Settings > Physics > Common > Physics Interpolation<class_ProjectSettings_property_physics/common/physics_interpolation>`
- ត្រូវប្រាកដថាអ្នកផ្លាស់ទីវត្ថុ និងដំណើរការតក្កវិជ្ជាហ្គេមរបស់អ្នកនៅក្នុង ``_physics_process()``
  ជំនួសឱ្យ ``_process()``។ នេះរួមបញ្ចូលទាំងការផ្លាស់ទីវត្ថុដោយផ្ទាល់ *និងដោយប្រយោល*
  (ឧទាហរណ៍ ដោយការផ្លាស់ទី node មេ ឬប្រើប្រាស់យន្តការផ្សេងទៀតដើម្បីផ្លាស់ទី nodes ដោយស្វ័យប្រវត្តិ)។
- ត្រូវប្រាកដថាហៅ :ref:`Node.reset_physics_interpolation<class_Node_method_reset_physics_interpolation>`
  លើ nodes *បន្ទាប់ពី* អ្នកដាក់ទីតាំងដំបូង ឬផ្លាស់ទីពួកវាភ្លាមៗ (teleport) ដើម្បីការពារការលេចចេញ "ឆ្នូតអូស" (streaking)។
- សាកល្បងកំណត់ជាបណ្តោះអាសន្ននូវ :ref:`Project Settings > Physics > Common > Physics Ticks per Second<class_ProjectSettings_property_physics/common/physics_ticks_per_second>`
  ទៅ 10 ដើម្បីមើលភាពខុសគ្នារវាងការមាន និងមិនមានអន្តរប៉ូលកម្ម។
