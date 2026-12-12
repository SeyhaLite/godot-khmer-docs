.. _doc_exporting_for_visionos:

ការនាំចេញសម្រាប់ visionOS
=========================

.. seealso::

    ទំព័រនេះពិពណ៌នាអំពីរបៀបនាំចេញគម្រោង Godot ទៅកាន់ visionOS។
    ប្រសិនបើអ្នកកំពុងស្វែងរកការចងក្រងឯកសារគោលពីរនៃពុម្ពនាំចេញ (export template binaries) ពីកូដប្រភពវិញ
    សូមមើល :ref:`doc_compiling_for_visionos`។

ការណែនាំអំពីការនាំចេញសម្រាប់ visionOS គឺស្រដៀងគ្នាខ្លាំងទៅនឹង :ref:`doc_exporting_for_ios`។
អ្នកអាចយោងទៅលើទំព័រនោះសម្រាប់ព័ត៌មានលម្អិតបន្ថែមអំពីដំណើរការការងាររបស់ Xcode។

តម្រូវការ
---------

-  `Xcode <https://developer.apple.com/xcode/>`_ (ពី macOS App Store)។
-  គណនី Apple សម្រាប់ការចុះហត្ថលេខាលើកូដ (`ឥតគិតថ្លៃសម្រាប់ការសាកល្បងនៅលើឧបករណ៍ <https://developer.apple.com/support/compare-memberships/>`_)។

.. attention::

    គម្រោងដែលសរសេរជា C# បច្ចុប្បន្នមិនត្រូវបានគាំទ្រនៅលើ visionOS ទេ ដោយសារ
    :ref:`កម្មវិធីដំណើរការ .NET <doc_c_sharp_platforms>` មិនគាំទ្រ visionOS ឡើយ។

តួនាទីកម្មវិធី (App Role)
-------------------------

.. image:: img/visionos_app_role.webp

-  របៀប **Window** (លំនាំដើម) បង្ហាញហ្គេមរបស់អ្នកនៅក្នុងបង្អួចរាបស្មើ ស្រដៀងនឹងកម្មវិធី iOS។
-  របៀប **Immersive** បង្ហាញហ្គេមរបស់អ្នកជាកម្មវិធី XR។

សម្រាប់ព័ត៌មានបន្ថែមអំពីរបៀប immersive សូមមើល :ref:`doc_visionos_intro`។

របៀបជ្រមុជ (Immersion Mode)
----------------------------

.. image:: img/visionos_immersion_style.webp

រចនាប័ទ្មជ្រមុជ **Mixed** បង្ហាញហ្គេម Godot របស់អ្នកនៅពីលើបរិស្ថានឆ្លងកាត់ (passthrough environment)។
រចនាប័ទ្មជ្រមុជ **Full** និង **Progressive** បង្ហាញហ្គេមរបស់អ្នកនៅពីលើផ្ទៃខាងក្រោយស្រអាប់
និងកំណត់ព្រំដែន 1.5 ម៉ែត្រជុំវិញអ្នកលេង។

សូមមើល `Human Interface Guidelines របស់ Apple <https://developer.apple.com/design/human-interface-guidelines/immersive-experiences#Immersion-styles>`_
សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។
