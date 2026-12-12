:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/modules/visionos_xr/doc_classes/VisionOSXRInterface.xml.

.. _class_VisionOSXRInterface:

VisionOSXRInterface
===================

**ទទួលមរតកពី៖** :ref:`XRInterface<class_XRInterface>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

ការអនុវត្ត visionOS XR សម្រាប់ការបង្ហាញក្នុងរបៀប immersive ការតាមដានដៃ និងការតាមដានឧបករណ៍បញ្ជា។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

នេះគឺជាការអនុវត្ត visionOS XR។ វាមានម៉ូឌុលចំនួនបី៖

- ម៉ូឌុល CompositorServices សម្រាប់បង្ហាញជាមួយ Godot ក្នុងរបៀប immersive

- ម៉ូឌុលតាមដានដៃ (hand tracking) ដោយប្រើ ARKit របស់ Apple

- ម៉ូឌុលឧបករណ៍បញ្ជាក្នុងលំហ (spatial controller) ដោយប្រើ ARKit និង GCController របស់ Apple។

ម៉ូឌុលទាំងនោះអាចត្រូវបានបើក/បិទដោយឯករាជ្យ។ ម៉ូឌុលបង្ហាញប្រើប្រាស់ framework CompositorServices ដើម្បីបង្ហាញ scene បែប Immersive។ វាគាំទ្ររបៀប full immersion និង mixed immersion។ ដើម្បីប្រើម៉ូឌុលនេះ អ្នកត្រូវតែកំណត់ការកំណត់នាំចេញ :ref:`EditorExportPlatformVisionOS.application/app_role<class_EditorExportPlatformVisionOS_property_application/app_role>` ទៅ ``Immersive``។ អ្នកអាចជ្រើសរើសរចនាប័ទ្ម immersion ដោយប្រើការកំណត់នាំចេញ :ref:`EditorExportPlatformVisionOS.application/immersion_style<class_EditorExportPlatformVisionOS_property_application/immersion_style>`។ អ្នកត្រូវតែប្រើ Metal rendering driver ហើយបច្ចុប្បន្នមានតែ Mobile renderer ប៉ុណ្ណោះដែលត្រូវបានគាំទ្រ។ អ្នកអាចចាប់ផ្តើម interface នេះនៅក្នុងវិធីសាស្ត្រ :ref:`Node._ready()<class_Node_private_method__ready>` នៃណូតណាមួយរបស់អ្នកដូចខាងក្រោម៖

::

    func _ready() -> void:
        var interface = XRServer.find_interface("visionOS")
        if interface and interface.initialize():
            var viewport : Viewport = get_viewport()
            viewport.use_xr = true
            viewport.vrs_mode = Viewport.VRS_XR
            viewport.use_hdr_2d = true

កុំចាប់ផ្តើម XR interface នៅក្នុងវិធីសាស្ត្រ :ref:`Node._process()<class_Node_private_method__process>` ព្រោះវានឹងចាប់ផ្តើមវានៅចំណុចមិនច្បាស់លាស់ណាមួយនៅកណ្តាលនៃការបង្ហាញ frame ដែលអាចបណ្តាលឱ្យការប្រើប្រាស់ visionOS API មិនត្រឹមត្រូវ។

បើកដំណើរការម៉ូឌុលតាមដានដៃជាមួយនឹងការកំណត់គម្រោង :ref:`ProjectSettings.xr/visionos/enable_hand_tracking<class_ProjectSettings_property_xr/visionos/enable_hand_tracking>`។ វានឹងបំពេញ XRHandTrackers ``"/user/hand_tracker/left"`` និង ``"/user/hand_tracker/right"``។

បើកដំណើរការម៉ូឌុលឧបករណ៍បញ្ជាក្នុងលំហដោយប្រើការកំណត់គម្រោង :ref:`ProjectSettings.xr/visionos/enable_controller_tracking<class_ProjectSettings_property_xr/visionos/enable_controller_tracking>`។ វានឹងបំពេញកម្មវិធីតាមដាន XRController ដែលបានបម្រុងទុក ``"left_hand"`` និង ``"right_hand"``។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
-------------

.. table::
   :widths: auto

   +----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------+
   | :ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` | :ref:`immersion_style<class_VisionOSXRInterface_property_immersion_style>`                       | ``0``                                                                             |
   +----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------+
   | :ref:`Visibility<enum_VisionOSXRInterface_Visibility>`         | :ref:`persistent_system_overlays<class_VisionOSXRInterface_property_persistent_system_overlays>` | ``0``                                                                             |
   +----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------+
   | :ref:`Visibility<enum_VisionOSXRInterface_Visibility>`         | :ref:`upper_limb_visibility<class_VisionOSXRInterface_property_upper_limb_visibility>`           | ``0``                                                                             |
   +----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------+
   | :ref:`PlayAreaMode<enum_XRInterface_PlayAreaMode>`             | xr_play_area_mode                                                                                | ``3`` (override :ref:`XRInterface<class_XRInterface_property_xr_play_area_mode>`) |
   +----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------------------------------------------------------------------------------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

បញ្ជីតម្លៃ
----------

.. _enum_VisionOSXRInterface_ImmersionStyle:

.. rst-class:: classref-enumeration

enum **ImmersionStyle**: :ref:`🔗<enum_VisionOSXRInterface_ImmersionStyle>`

.. _class_VisionOSXRInterface_constant_IMMERSION_STYLE_FULL:

.. rst-class:: classref-enumeration-constant

:ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` **IMMERSION_STYLE_FULL** = ``0``

ខ្លឹមសារដែលបានបង្ហាញជំនួសទិដ្ឋភាព passthrough នៃបរិយាកាសពិត។

.. _class_VisionOSXRInterface_constant_IMMERSION_STYLE_MIXED:

.. rst-class:: classref-enumeration-constant

:ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` **IMMERSION_STYLE_MIXED** = ``1``

ខ្លឹមសារដែលបានបង្ហាញត្រូវបានបង្ហាញរួមជាមួយនឹងទិដ្ឋភាព passthrough នៃបរិយាកាសពិត។

.. _class_VisionOSXRInterface_constant_IMMERSION_STYLE_PROGRESSIVE:

.. rst-class:: classref-enumeration-constant

:ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` **IMMERSION_STYLE_PROGRESSIVE** = ``2``

ខ្លឹមសារដែលបានបង្ហាញត្រូវបានបង្ហាញនៅក្នុង portal ដែលកម្រិត immersion របស់វាត្រូវបានអ្នកប្រើប្រាស់គ្រប់គ្រងដោយប្រើ Digital Crown។

.. rst-class:: classref-item-separator

----

.. _enum_VisionOSXRInterface_Visibility:

.. rst-class:: classref-enumeration

enum **Visibility**: :ref:`🔗<enum_VisionOSXRInterface_Visibility>`

.. _class_VisionOSXRInterface_constant_VISIBILITY_AUTOMATIC:

.. rst-class:: classref-enumeration-constant

:ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **VISIBILITY_AUTOMATIC** = ``0``

ប្រព័ន្ធជាអ្នកសម្រេចចិត្តថាតើធាតុនេះអាចមើលឃើញឬអត់។

.. _class_VisionOSXRInterface_constant_VISIBILITY_VISIBLE:

.. rst-class:: classref-enumeration-constant

:ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **VISIBILITY_VISIBLE** = ``1``

ធាតុនេះអាចមើលឃើញ។

.. _class_VisionOSXRInterface_constant_VISIBILITY_HIDDEN:

.. rst-class:: classref-enumeration-constant

:ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **VISIBILITY_HIDDEN** = ``2``

ធាតុនេះត្រូវបានលាក់។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisionOSXRInterface_property_immersion_style:

.. rst-class:: classref-property

:ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` **immersion_style** = ``0`` :ref:`🔗<class_VisionOSXRInterface_property_immersion_style>`

.. rst-class:: classref-property-setget

- |void| **set_immersion_style**\ (\ value\: :ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>`\ )
- :ref:`ImmersionStyle<enum_VisionOSXRInterface_ImmersionStyle>` **get_immersion_style**\ (\ )

រចនាប័ទ្ម immersion នៃ scene បែប immersive។ តម្លៃដំបូងរបស់វាមកពីការកំណត់នាំចេញ :ref:`EditorExportPlatformVisionOS.application/immersion_style<class_EditorExportPlatformVisionOS_property_application/immersion_style>`។

.. rst-class:: classref-item-separator

----

.. _class_VisionOSXRInterface_property_persistent_system_overlays:

.. rst-class:: classref-property

:ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **persistent_system_overlays** = ``0`` :ref:`🔗<class_VisionOSXRInterface_property_persistent_system_overlays>`

.. rst-class:: classref-property-setget

- |void| **set_persistent_system_overlays**\ (\ value\: :ref:`Visibility<enum_VisionOSXRInterface_Visibility>`\ )
- :ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **get_persistent_system_overlays**\ (\ )

ភាពមើលឃើញនៃ system overlays ដូចជា Home indicator ជាដើម។ តម្លៃដំបូងរបស់វាមកពីការកំណត់គម្រោង :ref:`ProjectSettings.xr/visionos/persistent_system_overlays<class_ProjectSettings_property_xr/visionos/persistent_system_overlays>`។ សូមមើល `persistentSystemOverlays(_:) <https://developer.apple.com/documentation/swiftui/view/persistentsystemoverlays(_:)>`__។

.. rst-class:: classref-item-separator

----

.. _class_VisionOSXRInterface_property_upper_limb_visibility:

.. rst-class:: classref-property

:ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **upper_limb_visibility** = ``0`` :ref:`🔗<class_VisionOSXRInterface_property_upper_limb_visibility>`

.. rst-class:: classref-property-setget

- |void| **set_upper_limb_visibility**\ (\ value\: :ref:`Visibility<enum_VisionOSXRInterface_Visibility>`\ )
- :ref:`Visibility<enum_VisionOSXRInterface_Visibility>` **get_upper_limb_visibility**\ (\ )

ភាពមើលឃើញនៃអវយវៈខាងលើ (upper limbs) របស់អ្នកប្រើប្រាស់។ តម្លៃដំបូងរបស់វាមកពីការកំណត់គម្រោង :ref:`ProjectSettings.xr/visionos/upper_limb_visibility<class_ProjectSettings_property_xr/visionos/upper_limb_visibility>`។ សូមមើល `upperLimbVisibility(_:) <https://developer.apple.com/documentation/swiftui/scene/upperlimbvisibility(_:)>`__។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
