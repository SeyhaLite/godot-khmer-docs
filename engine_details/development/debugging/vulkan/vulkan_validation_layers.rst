.. _doc_vulkan_validation_layers:

ស្រទាប់ផ្ទៀងផ្ទាត់ (Validation layers)
======================================

ស្រទាប់ផ្ទៀងផ្ទាត់ (Validation layers) អនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍ផ្ទៀងផ្ទាត់ការប្រើប្រាស់ Vulkan API ឱ្យបានត្រឹមត្រូវរបស់កម្មវិធីពួកគេ។ ស្រទាប់ផ្ទៀងផ្ទាត់អាចត្រូវបានបើកដំណើរការទាំងនៅក្នុងការបង្កើត debug និង release
រួមទាំងនៅក្នុងគម្រោងដែលបាននាំចេញផងដែរ។

.. note::

    ការបើកដំណើរការស្រទាប់ផ្ទៀងផ្ទាត់មានផលប៉ះពាល់ដល់ដំណើរការ ដូច្នេះសូមបើកដំណើរការវា
    តែនៅពេលអ្នកពិតជាត្រូវការលទ្ធផលដើម្បីបំបាត់កំហុសកម្មវិធីប៉ុណ្ណោះ។

Windows
-------

ដំឡើង Vulkan SDK `<https://vulkan.lunarg.com/sdk/home>`__ ដែលមាន
ស្រទាប់ផ្ទៀងផ្ទាត់ជាផ្នែកមួយនៃការដំឡើងលំនាំដើមរបស់វា។ មិនចាំបាច់បើកដំណើរការ
មុខងារជម្រើសណាមួយនៅក្នុងកម្មវិធីដំឡើងទេ; ការដំឡើង core Vulkan SDK គឺគ្រប់គ្រាន់ហើយ។ អ្នក
មិនចាំបាច់ចាប់ផ្ដើមកុំព្យូទ័រឡើងវិញបន្ទាប់ពីដំឡើង SDK ទេ ប៉ុន្តែអ្នកអាចនឹងត្រូវបិទ ហើយ
បើក terminal បច្ចុប្បន្នរបស់អ្នកឡើងវិញ។

បន្ទាប់ពីដំឡើង Vulkan SDK សូមដំណើរការ Godot ជាមួយ ``--gpu-validation``
:ref:`អាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>`។ អ្នកក៏អាចបញ្ជាក់
``--gpu-abort`` ដែលនឹងធ្វើឱ្យ Godot បិទភ្លាមៗនៅពេលកំហុសផ្ទៀងផ្ទាត់កើតឡើង។
នេះអាចការពារប្រព័ន្ធរបស់អ្នកពីការគាំង ប្រសិនបើកំហុសផ្ទៀងផ្ទាត់កើតឡើង។

macOS
-----

.. warning::

    កំណែ macOS ផ្លូវការរបស់ Godot **មិន** គាំទ្រស្រទាប់ផ្ទៀងផ្ទាត់ទេ ព្រោះវា
    ត្រូវបានភ្ជាប់ដោយឋិតិវន្ត (statically linked) ជាមួយ Vulkan SDK។ ការភ្ជាប់ថាមវន្ត (dynamic linking) ត្រូវតែប្រើ
    ជំនួសវិញ។

    ក្នុងការអនុវត្តជាក់ស្តែង នេះមានន័យថាការប្រើប្រាស់ស្រទាប់ផ្ទៀងផ្ទាត់នៅលើ macOS **តម្រូវឱ្យ**
    អ្នកប្រើកំណែ Godot ដែលចងក្រងជាមួយជម្រើស SCons ``use_volk=yes``។
    :ref:`doc_compiling_for_macos`។ ប្រសិនបើសាកល្បងស្រទាប់ផ្ទៀងផ្ទាត់លើគម្រោងដែលបាននាំចេញ
    អ្នកត្រូវចងក្រងគំរូនាំចេញឡើងវិញ ហើយបញ្ជាក់វាជា custom
    export template នៅក្នុង macOS export preset នៃគម្រោងរបស់អ្នក។

ដំឡើង Vulkan SDK `<https://vulkan.lunarg.com/sdk/home>`__ ដែលមាន
ស្រទាប់ផ្ទៀងផ្ទាត់ជាផ្នែកមួយនៃការដំឡើងលំនាំដើមរបស់វា។ មិនចាំបាច់បើកដំណើរការ
មុខងារជម្រើសណាមួយនៅក្នុងកម្មវិធីដំឡើងទេ; ការដំឡើង core Vulkan SDK គឺគ្រប់គ្រាន់ហើយ។ អ្នក
មិនចាំបាច់ចាប់ផ្ដើមកុំព្យូទ័រឡើងវិញបន្ទាប់ពីដំឡើង SDK ទេ ប៉ុន្តែអ្នកអាចនឹងត្រូវបិទ ហើយ
បើក terminal បច្ចុប្បន្នរបស់អ្នកឡើងវិញ។

បន្ទាប់ពីដំឡើង Vulkan SDK សូមដំណើរការ Godot binary ដែលត្រូវបានចងក្រងជាមួយ
ជម្រើស SCons ``use_volk=yes``។ បញ្ជាក់ ``--gpu-validation``
:ref:`អាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>`។
អ្នកក៏អាចបញ្ជាក់ ``--gpu-abort`` ដែលនឹងធ្វើឱ្យ Godot បិទភ្លាមៗនៅពេល
កំហុសផ្ទៀងផ្ទាត់កើតឡើង។ នេះអាចការពារប្រព័ន្ធរបស់អ្នកពីការគាំង
ប្រសិនបើកំហុសផ្ទៀងផ្ទាត់កើតឡើង។

Linux, \*BSD
------------

ដំឡើងស្រទាប់ផ្ទៀងផ្ទាត់ Vulkan ពីឃ្លាំង (repositories) នៃចែកចាយរបស់អ្នក៖

.. tabs::

    .. tab:: Alpine Linux

        ::

            vulkan-validation-layers

    .. tab:: Arch Linux

        ::

            pacman -S vulkan-validation-layers

    .. tab:: Debian/Ubuntu

        ::

            apt install vulkan-validationlayers

    .. tab:: Fedora

        ::

            dnf install vulkan-validation-layers

    .. tab:: FreeBSD

        ::

            pkg install graphics/vulkan-validation-layers

    .. tab:: Gentoo

        ::

            emerge -an media-libs/vulkan-layers

    .. tab:: Mageia

        ::

            urpmi vulkan-validation-layers

    .. tab:: OpenBSD

        ::

            pkg_add graphics/vulkan-validation-layers

    .. tab:: openSUSE

        ::

            zypper install vulkan-validationlayers

    .. tab:: Solus

        ::

            eopkg install -c vulkan-validation-layers

អ្នកមិនចាំបាច់ចាប់ផ្ដើមកុំព្យូទ័រឡើងវិញបន្ទាប់ពីដំឡើងស្រទាប់ផ្ទៀងផ្ទាត់ទេ ប៉ុន្តែអ្នកអាចនឹង
ត្រូវបិទ ហើយបើក terminal បច្ចុប្បន្នរបស់អ្នកឡើងវិញ។

បន្ទាប់ពីដំឡើងកញ្ចប់ សូមដំណើរការ Godot ជាមួយ ``--gpu-validation``
:ref:`អាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា <doc_command_line_tutorial>`។ អ្នកក៏អាចបញ្ជាក់
``--gpu-abort`` ដែលនឹងធ្វើឱ្យ Godot បិទភ្លាមៗនៅពេលកំហុសផ្ទៀងផ្ទាត់កើតឡើង។
នេះអាចការពារប្រព័ន្ធរបស់អ្នកពីការគាំង ប្រសិនបើកំហុសផ្ទៀងផ្ទាត់កើតឡើង។

iOS
---

បច្ចុប្បន្ន ស្រទាប់ផ្ទៀងផ្ទាត់ **មិន** ត្រូវបានគាំទ្រនៅលើ iOS ទេ។

Web
---

ស្រទាប់ផ្ទៀងផ្ទាត់ **មិន** ត្រូវបានគាំទ្រនៅលើវេទិកា web ទេ ព្រោះមិនមានការគាំទ្រ
សម្រាប់ Vulkan នៅទីនោះឡើយ។

.. _doc_vulkan_validation_layers_android:

Android
-------

បន្ទាប់ពីបើកដំណើរការស្រទាប់ផ្ទៀងផ្ទាត់នៅលើ Android អ្នកអភិវឌ្ឍន៍អាចមើលឃើញកំហុស និង
សារព្រមាននៅក្នុងលទ្ធផល ``adb logcat``។

ការបើកដំណើរការស្រទាប់ផ្ទៀងផ្ទាត់
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បង្កើតស្រទាប់ផ្ទៀងផ្ទាត់ពីប្រភពផ្លូវការ
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ដើម្បីបង្កើតបណ្ណាល័យ Android សូមអនុវត្តតាមការណែនាំនៅលើ
`ឃ្លាំងរបស់ Khronos <https://github.com/KhronosGroup/Vulkan-ValidationLayers/blob/master/BUILD.md#building-on-android>`__។
បន្ទាប់ពីការបង្កើតបានជោគជ័យ បណ្ណាល័យនឹងស្ថិតនៅក្នុង ``Vulkan-ValidationLayers/build-android/libs``។

ចម្លងបណ្ណាល័យ
^^^^^^^^^^^^^^

ចម្លងបណ្ណាល័យពី ``Vulkan-ValidationLayers/build-android/libs`` ទៅកាន់
``godot/platform/android/java/app/libs/debug/vulkan_validation_layers``។

រចនាសម្ព័ន្ធថតប្រភព Godot របស់អ្នកគួរតែមើលទៅដូចឧទាហរណ៍ខាងក្រោម៖

::

    godot
    |-- platform
        |-- android
            |-- java
                |-- app
                    |-- libs
                        |-- debug
                            |-- vulkan_validation_layers
                                |-- arm64-v8a
                                |-- armeabi-v7a
                                |-- x86
                                |-- x86_64

ប្រសិនបើថតរង ``libs/debug/vulkan_validation_layers`` មិនទាន់មានទេ សូមបង្កើតវា។

ចងក្រង និងដំណើរការកម្មវិធី Android
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ស្រទាប់ផ្ទៀងផ្ទាត់ដែលបានភ្ជាប់ត្រូវបានផ្ទុក និងបើកដំណើរការដោយស្វ័យប្រវត្តិនៅក្នុងការបង្កើត debug របស់ Android។
អ្នកអាចប្រើមុខងារ :ref:`doc_one-click_deploy` របស់ Godot ដើម្បីសាកល្បងគម្រោងរបស់អ្នកយ៉ាងរហ័សជាមួយនឹងស្រទាប់ផ្ទៀងផ្ទាត់ដែលបានបើកដំណើរការ។
