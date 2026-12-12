.. _doc_2d_parallax:

2D Parallax
===========

សេចក្តីផ្តើម
------------

Parallax គឺជាបែបផែនដែលប្រើដើម្បីធ្វើត្រាប់តាមជម្រៅដោយឱ្យ textures ផ្លាស់ទីក្នុងល្បឿនខុសៗគ្នាធៀបនឹងកាមេរ៉ា។ Godot ផ្តល់ណូត :ref:`Parallax2D<class_parallax2d>` ដើម្បីសម្រេចបានបែបផែននេះ។ ទោះជាយ៉ាងណាក៏ដោយ វានៅតែងាយនឹងភាន់ច្រឡំ ដូច្នេះទំព័រនេះផ្តល់នូវការពិពណ៌នាស៊ីជម្រៅអំពីលក្ខណៈសម្បត្តិមួយចំនួន និងរបៀបជួសជុលកំហុសទូទៅមួយចំនួន។

.. note::

    ទំព័រនេះគ្របដណ្តប់លើរបៀបប្រើ :ref:`Parallax2D<class_parallax2d>` ដែលត្រូវបានណែនាំឱ្យប្រើជំនួសណូត :ref:`ParallaxLayer<class_parallaxlayer>` និង :ref:`ParallaxBackground<class_parallaxbackground>`។

ការចាប់ផ្តើម
------------

ណូត parallax គាំទ្រការបន្ថែមណូតដែលបង្ហាញរូបភាពជាកូន ដូច្នេះអ្នកអាចប្រើណូតមួយ ឬច្រើនដើម្បីបង្កើតស្រទាប់នីមួយៗ។ ដើម្បីចាប់ផ្តើម ដាក់ណូតនីមួយៗ ឬណូតទាំងឡាយដែលអ្នកចង់ឱ្យរមូរដោយឯករាជ្យជាកូននៃណូត parallax ផ្ទាល់ខ្លួនរបស់ពួកវា។
ត្រូវប្រាកដថាផ្នែកខាងលើខាងឆ្វេងនៃ textures ដែលប្រើស្ថិតនៅចំណុចប្រសព្វ ``(0, 0)`` ដូចនៅក្នុងរូបភាពខាងក្រោម។ សូមមើលផ្នែកអំពី :ref:`ការកំណត់ទីតាំង <doc_2d_parallax_positioning>` ដើម្បីដឹងថាហេតុអ្វីបានជារឿងនេះសំខាន់។

.. image:: img/2d_parallax_size_viewport.webp

ឈុតខាងលើប្រើ texture ដែលបានរៀបចំមួយសម្រាប់ពពកខ្ពស់នៅក្នុង :ref:`Sprite2D <class_sprite2d>` ប៉ុន្តែអ្នកក៏អាចប្រើណូតច្រើនដែលដាក់ឃ្លាពីគ្នាដើម្បីផ្សំជាស្រទាប់បានយ៉ាងងាយស្រួលផងដែរ។

មាត្រដ្ឋានរមូរ (Scroll scale)
-----------------------------

ឆ្អឹងខ្នងនៃបែបផែន parallax គឺលក្ខណៈសម្បត្តិ :ref:`scroll_scale <class_parallax2d_property_scroll_scale>`។
វាដំណើរការជាមេគុណល្បឿនរមូរ ដែលអនុញ្ញាតឱ្យស្រទាប់ផ្លាស់ទីក្នុងល្បឿនខុសពីកាមេរ៉ាសម្រាប់អ័ក្សនីមួយៗដែលបានកំណត់។
តម្លៃ 1 ធ្វើឱ្យណូត parallax រមូរក្នុងល្បឿនដូចគ្នានឹងកាមេរ៉ា។ ប្រសិនបើអ្នកចង់ឱ្យរូបភាពរបស់អ្នកមើលទៅនៅឆ្ងាយជាងមុននៅពេលរមូរ សូមប្រើតម្លៃទាបជាង 1 ដោយតម្លៃ 0 ធ្វើឱ្យវាឈប់ទាំងស្រុង។ ប្រសិនបើអ្នកចង់ឱ្យអ្វីមួយមើលទៅនៅជិតកាមេរ៉ាជាងមុន សូមប្រើតម្លៃខ្ពស់ជាង 1 ដែលធ្វើឱ្យវារមូរលឿនជាងមុន។

ឈុតខាងលើមានប្រាំស្រទាប់។ តម្លៃ :ref:`scroll_scale <class_parallax2d_property_scroll_scale>` ល្អមួយចំនួនអាចជា៖

- ``(0.7, 1)`` - ព្រៃឈើ (Forest)
- ``(0.5, 1)`` - ភ្នំ (Hills)
- ``(0.3, 1)`` - ពពកទាប (Lower Clouds)
- ``(0.2, 1)`` - ពពកខ្ពស់ (Higher Clouds)
- ``(0.1, 1)`` - មេឃ (Sky)

វីដេអូខាងក្រោមបង្ហាញពីរបៀបដែលតម្លៃទាំងនេះប៉ះពាល់ដល់ការរមូរខណៈពេលកំពុងលេងហ្គេម៖

.. video:: video/2d_parallax_scroll_scale.webm
   :alt: ឈុតមួយដែលមានប្រាំស្រទាប់រមូរក្នុងល្បឿនខុសៗគ្នា
   :autoplay:
   :loop:
   :muted:
   :align: default

ការធ្វើឡើងវិញឥតឈប់ឈរ (Infinite repeat)
---------------------------------------

:ref:`Parallax2D<class_parallax2d>` ផ្តល់នូវបែបផែនបន្ថែមដែលផ្តល់ឱ្យ textures នូវការបំភ័ន្តភ្នែកនៃការធ្វើឡើងវិញឥតឈប់ឈរ។
:ref:`repeat_size<class_parallax2d_property_repeat_size>` ប្រាប់ណូតឱ្យលោតទីតាំងរបស់វាទៅមុខ ឬថយក្រោយនៅពេលកាមេរ៉ារមូរតាមតម្លៃដែលបានកំណត់។ បែបផែននេះត្រូវបានសម្រេចដោយការបន្ថែមការធ្វើឡើងវិញតែមួយទៅកាន់ធាតុ canvas កូនទាំងអស់ដែលត្រូវបាន offset តាមតម្លៃនោះ។ ខណៈពេលដែលកាមេរ៉ារមូររវាងរូបភាព និងការធ្វើឡើងវិញរបស់វា វានឹងលោតត្រឡប់ក្រោយដោយមើលមិនឃើញ ដែលផ្តល់រូបរាងជារូបភាពវិលជុំ។

.. image:: img/2d_parallax_scroll.gif

ដោយសារវាជាបែបផែនដ៏ល្អិតល្អន់ វាងាយស្រួលសម្រាប់អ្នកប្រើប្រាស់ដែលមិនសូវស្គាល់ធ្វើខុសជាមួយនឹងការរៀបចំរបស់ពួកគេ។ ចូរយើងពិនិត្យមើល "របៀប" និង "មូលហេតុ" នៃបញ្ហាទូទៅមួយចំនួនដែលអ្នកប្រើប្រាស់ជួបប្រទះ។

ការកំណត់ទំហំមិនល្អ (Poor sizing)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

បែបផែន infinite repeat ងាយស្រួលធ្វើការជាមួយបំផុតនៅពេលអ្នកមានរូបភាពដែលត្រូវបានរចនាឡើងដើម្បីធ្វើឡើងវិញដោយគ្មានថ្នេរ ហើយមានទំហំដូចគ្នា ឬធំជាង viewport របស់អ្នក **មុនពេល** កំណត់ :ref:`repeat_size<class_parallax2d_property_repeat_size>`។ ប្រសិនបើអ្នកមិនអាចទទួលបានធនធានដែលត្រូវបានរចនាឡើងសម្រាប់កិច្ចការនេះទេ មានរឿងផ្សេងទៀតដែលអ្នកអាចធ្វើដើម្បីរៀបចំរូបភាពរបស់អ្នកឱ្យកាន់តែប្រសើរឡើងទាក់ទងនឹងទំហំ។

នេះគឺជាឧទាហរណ៍នៃ texture ដែលតូចពេកសម្រាប់ viewport របស់វា៖

.. image:: img/2d_parallax_size_bad.webp

យើងអាចឃើញថាទំហំ viewport គឺ 500x300 ប៉ុន្តែ texture គឺ 288x208។ ប្រសិនបើយើងកំណត់ :ref:`repeat_size<class_parallax2d_property_repeat_size>` ទៅទំហំនៃរូបភាពរបស់យើង បែបផែន infinite repeat មិនរមូរបានត្រឹមត្រូវទេ ព្រោះ texture ដើមមិនគ្របដណ្តប់លើ viewport។ ប្រសិនបើយើងកំណត់ :ref:`repeat_size<class_parallax2d_property_repeat_size>` ទៅទំហំនៃ viewport យើងមានគម្លាតធំមួយ។ តើយើងអាចធ្វើអ្វីបាន?

ធ្វើឱ្យ viewport តូចជាងមុន
^^^^^^^^^^^^^^^^^^^^^^^^^^^

ចម្លើយសាមញ្ញបំផុតគឺធ្វើឱ្យ viewport មានទំហំដូចគ្នា ឬតូចជាង textures របស់អ្នក។
នៅក្នុង **Project Settings > Display > Window** សូមផ្លាស់ប្តូរការកំណត់
:ref:`Viewport Width<class_ProjectSettings_property_display/window/size/viewport_width>`
និង :ref:`Viewport Height<class_ProjectSettings_property_display/window/size/viewport_height>`
ដើម្បីផ្គូផ្គងផ្ទៃខាងក្រោយរបស់អ្នក។

.. image:: img/2d_parallax_size_viewport.webp

ពង្រីក Parallax2D (Scale the Parallax2D)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ប្រសិនបើអ្នកមិនមានបំណងចង់បានរចនាបថ pixel-perfect ឬមិនប្រកាន់ភាពព្រិលបន្តិចបន្តួចទេ អ្នកអាចជ្រើសរើសពង្រីក textures ឱ្យធំជាងមុនដើម្បីឱ្យសមនឹងអេក្រង់របស់អ្នក។ កំណត់ :ref:`scale<class_node2d_property_scale>` នៃ :ref:`Parallax2D<class_parallax2d>`
នោះ textures កូនទាំងអស់នឹងពង្រីកតាមវា។

ពង្រីកណូតកូន (Scale the child nodes)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ស្រដៀងគ្នាទៅនឹងការពង្រីក :ref:`Parallax2D<class_parallax2d>` អ្នកអាចពង្រីកណូត :ref:`Sprite2D<class_sprite2d>` របស់អ្នកឱ្យធំល្មមដើម្បីគ្របដណ្តប់លើអេក្រង់។ សូមចងចាំថាការកំណត់មួយចំនួនដូចជា
:ref:`Parallax2D.repeat_size<class_parallax2d_property_repeat_size>` និង
:ref:`Sprite2D.region_rect<class_sprite2d_property_region_rect>` មិនគិតពីការពង្រីកបង្រួមទេ ដូច្នេះវាចាំបាច់ក្នុងការកែតម្រូវតម្លៃទាំងនេះដោយផ្អែកលើមាត្រដ្ឋាន។

.. image:: img/2d_parallax_size_scale.webp

ធ្វើឱ្យ textures កើតឡើងវិញ (Repeat the textures)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

អ្នកក៏អាចចាប់ផ្តើមដោយត្រឹមត្រូវដោយការរៀបចំណូតកូនជាមុននៅក្នុងដំណើរការ។ ប្រសិនបើអ្នកមាន :ref:`Sprite2D<class_sprite2d>` ដែលអ្នកចង់ធ្វើឱ្យកើតឡើងវិញ ប៉ុន្តែវាតូចពេក អ្នកអាចធ្វើដូចខាងក្រោមដើម្បីធ្វើឱ្យវាកើតឡើងវិញ៖

- កំណត់ :ref:`texture_repeat<class_canvasitem_property_texture_repeat>` ទៅ :ref:`CanvasItem.TEXTURE_REPEAT_ENABLED<class_canvasitem_constant_TEXTURE_REPEAT_ENABLED>`
- កំណត់ :ref:`region_enabled<class_sprite2d_property_region_enabled>` ទៅ ``true``
- កំណត់ :ref:`region_rect<class_sprite2d_property_region_rect>` ទៅជាពហុគុណនៃទំហំ texture របស់អ្នកដែលធំល្មមគ្របដណ្តប់លើ viewport។

ខាងក្រោម អ្នកអាចឃើញថាការធ្វើឱ្យរូបភាពកើតឡើងវិញពីរដងធ្វើឱ្យវាធំល្មមគ្របដណ្តប់លើអេក្រង់។

.. image:: img/2d_parallax_size_repeat.webp

.. _doc_2d_parallax_positioning:

ការកំណត់ទីតាំងមិនល្អ (Poor positioning)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ជារឿងធម្មតាទេដែលឃើញអ្នកប្រើប្រាស់កំណត់ textures ទាំងអស់របស់ពួកគេឱ្យនៅចំកណ្តាល ``(0,0)`` ដោយភាន់ច្រឡំ៖

.. image:: img/2d_parallax_single_centered.webp

នេះបង្កើតបញ្ហាជាមួយបែបផែន infinite repeat ហើយគួរតែជៀសវាង។ "infinite repeat canvas" ចាប់ផ្តើមនៅ ``(0,0)`` ហើយពង្រីកចុះក្រោម និងទៅខាងស្តាំទៅតាមទំហំនៃតម្លៃ :ref:`repeat_size<class_parallax2d_property_repeat_size>`។

.. image:: img/2d_parallax_single_expand.webp

ប្រសិនបើ textures ត្រូវបានដាក់នៅចំកណ្តាលចំណុចប្រសព្វ ``(0,0)`` infinite repeat canvas ត្រូវបានគ្របដណ្តប់តែមួយផ្នែកប៉ុណ្ណោះ ដូច្នេះវាធ្វើឡើងវិញតែមួយផ្នែកប៉ុណ្ណោះ។

តើការបង្កើន ``repeat_times`` នឹងដោះស្រាយបញ្ហានេះទេ?
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

តាមបច្ចេកទេស ការបង្កើន :ref:`repeat_times<class_parallax2d_property_repeat_times>` *អាច* ដំណើរការក្នុងស្ថានភាពមួយចំនួន ប៉ុន្តែវាជាដំណោះស្រាយដោយបង្ខំ និងមិនមែនជាបញ្ហាដែលវាត្រូវបានរចនាឡើងដើម្បីដោះស្រាយនោះទេ (យើងនឹងពិនិត្យមើលរឿងនេះបន្តិចទៀត)។ ដំណោះស្រាយល្អជាងនេះគឺត្រូវយល់ពីរបៀបដែលបែបផែន repeat ដំណើរការ ហើយរៀបចំ parallax textures ឱ្យបានត្រឹមត្រូវតាំងពីដំបូង។

ដំបូង សូមពិនិត្យមើលថាតើមាន textures ណាមួយកំពុងហៀរទៅលើផ្នែកអវិជ្ជមាននៃ canvas ដែរឬទេ។ ត្រូវប្រាកដថា textures ដែលប្រើក្នុងណូត parallax សមនៅខាងក្នុង "infinite repeat canvas" ដែលចាប់ផ្តើមនៅ ``(0,0)``។ តាមវិធីនោះ ប្រសិនបើ :ref:`Parallax2D.repeat_size<class_parallax2d_property_repeat_size>` ត្រូវបានកំណត់ត្រឹមត្រូវ វាគួរតែមើលទៅដូចនេះ ដោយមានរង្វិលជុំតែមួយនៃរូបភាពដែលមានទំហំដូចគ្នា ឬធំជាង viewport៖

.. image:: img/2d_parallax_repeat_good_norect.webp

ប្រសិនបើអ្នកគិតអំពីរបៀបដែលរូបភាពរមូរឆ្លងកាត់អេក្រង់ វាចាប់ផ្តើមដោយបង្ហាញអ្វីដែលនៅខាងក្នុងចតុកោណកែងពណ៌ក្រហម
(កំណត់ដោយ :ref:`repeat_size<class_parallax2d_property_repeat_size>`) ហើយនៅពេលវាទៅដល់អ្វីដែលនៅខាងក្នុងចតុកោណកែងពណ៌លឿង វារុញរូបភាពទៅមុខដើម្បីផ្តល់ការបំភ័ន្តភ្នែកនៃការរមូរជារៀងរហូត។

.. image:: img/2d_parallax_repeat_good.webp

ប្រសិនបើអ្នកដាក់រូបភាពនៅឆ្ងាយពី "infinite repeat canvas" នៅពេលកាមេរ៉ាទៅដល់ចតុកោណកែងពណ៌លឿង ពាក់កណ្តាលនៃរូបភាពត្រូវបានកាត់ចេញមុនពេលវាលោតទៅមុខដូចនៅក្នុងរូបភាពខាងក្រោម៖

.. image:: img/2d_parallax_repeat_bad.webp

Scroll offset
-------------

ប្រសិនបើ parallax textures របស់អ្នកកំពុងដំណើរការត្រឹមត្រូវរួចហើយ ប៉ុន្តែអ្នកចង់ឱ្យវាចាប់ផ្តើមនៅចំណុចផ្សេង
:ref:`Parallax2D<class_parallax2d>` ភ្ជាប់មកជាមួយលក្ខណៈសម្បត្តិ :ref:`scroll_offset<class_parallax2d_property_scroll_offset>`
ដែលប្រើដើម្បី offset កន្លែងដែល infinite repeat canvas ចាប់ផ្តើម។ ជាឧទាហរណ៍ ប្រសិនបើរូបភាពរបស់អ្នកមានទំហំ 288x208 ការកំណត់
:ref:`scroll_offset<class_parallax2d_property_scroll_offset>` ទៅ ``(-144,0)`` ឬ ``(144,0)`` អនុញ្ញាតឱ្យវាចាប់ផ្តើមនៅពាក់កណ្តាលរូបភាព។

ចំនួនដងនៃការធ្វើឡើងវិញ (Repeat times)
-------------------------------------

តាមឧត្តមគតិ ដោយអនុវត្តតាមការណែនាំនេះ parallax textures របស់អ្នកគឺធំល្មមដើម្បីគ្របដណ្តប់លើអេក្រង់សូម្បីតែនៅពេលពង្រួមចេញ (zoomed out) ក៏ដោយ។
រហូតមកដល់ពេលនេះ យើងមាន texture ទំហំ 288x208 ដែលសមឥតខ្ចោះនៅខាងក្នុង viewport ទំហំ 288x208។ ទោះជាយ៉ាងណាក៏ដោយ បញ្ហាកើតឡើងនៅពេលយើងពង្រួមចេញដោយកំណត់ :ref:`Camera2D.zoom<class_camera2d_property_zoom>` ទៅ ``(0.5, 0.5)``៖

.. image:: img/2d_parallax_zoom_single.webp

ទោះបីជាអ្វីៗគ្រប់យ៉ាងត្រូវបានកំណត់យ៉ាងត្រឹមត្រូវសម្រាប់ viewport នៅកម្រិត zoom លំនាំដើមក៏ដោយ ការពង្រួមចេញធ្វើឱ្យវាតូចជាង viewport ដែលធ្វើឱ្យខូចបែបផែន infinite repeat។ នេះគឺជាកន្លែងដែល
:ref:`repeat_times<class_parallax2d_property_repeat_times>` អាចជួយបាន។ ការកំណត់តម្លៃ ``3`` (ការធ្វើឡើងវិញបន្ថែមមួយនៅខាងក្រោយ និងខាងមុខ) ឥឡូវនេះវាធំល្មមដើម្បីសម្រួលដល់បែបផែន infinite repeat។

.. image:: img/2d_parallax_zoom_repeat_times.webp

ប្រសិនបើ textures ទាំងនេះត្រូវបានបម្រុងទុកឱ្យធ្វើឡើងវិញបញ្ឈរ យើងនឹងបញ្ជាក់តម្លៃ ``y`` សម្រាប់
:ref:`repeat_size<class_parallax2d_property_repeat_size>`។
:ref:`repeat_times<class_parallax2d_property_repeat_times>` នឹងបន្ថែមការធ្វើឡើងវិញនៅខាងលើ និងខាងក្រោមដោយស្វ័យប្រវត្តិផងដែរ។
នេះគឺជា parallax ផ្តេកប៉ុណ្ណោះ ដូច្នេះវាទុកប្លុកទទេមួយនៅខាងលើ និងខាងក្រោមរូបភាព។ តើយើងដោះស្រាយបញ្ហានេះដោយរបៀបណា? យើងត្រូវច្នៃប្រឌិត! នៅក្នុងឧទាហរណ៍នេះ យើងទាញពន្លាតមេឃឱ្យខ្ពស់ជាងមុន និង sprite ស្មៅឱ្យទាបជាងមុន។ ឥឡូវនេះ textures គាំទ្រកម្រិត zoom ធម្មតា និងការពង្រួមចេញដល់ពាក់កណ្តាលទំហំ។

.. image:: img/2d_parallax_zoom_repeat_adjusted.webp

អេក្រង់បំបែក (Split screen)
---------------------------

មេរៀនភាគច្រើនសម្រាប់ការបង្កើតហ្គេមអេក្រង់បំបែក (split screen) នៅក្នុង Godot ចាប់ផ្តើមដោយការសរសេរស្គ្រីបតូចមួយដើម្បីផ្តល់
:ref:`Viewport.world_2d<class_viewport_property_world_2d>` នៃ SubViewport ទីមួយទៅឱ្យ SubViewport ទីពីរ ដូច្នេះពួកវាមានការបង្ហាញរួមគ្នា។ សំណួរជារឿយៗកើតឡើងអំពីរបៀបចែករំលែកបែបផែន parallax រវាងអេក្រង់ទាំងពីរ។

បែបផែន parallax បង្កើតទស្សនវិស័យក្លែងក្លាយដោយផ្លាស់ទីទីតាំងនៃ textures ផ្សេងៗគ្នាទាក់ទងនឹងកាមេរ៉ា។ វាជាបញ្ហាដែលអាចយល់បានប្រសិនបើអ្នកមានកាមេរ៉ាច្រើន ព្រោះ textures របស់អ្នកមិនអាចស្ថិតនៅកន្លែងពីរក្នុងពេលតែមួយបានទេ!

នេះនៅតែអាចសម្រេចបានដោយការចម្លង (cloning) ណូត parallax ចូលទៅក្នុង
:ref:`SubViewport<class_subviewport>` ទីពីរ (ឬទីបី ឬទីបួន)។ នេះគឺជារបៀបដែលការរៀបចំមើលទៅសម្រាប់ហ្គេមអ្នកលេងពីរនាក់៖

.. image:: img/2d_parallax_splitscreen.webp

ជាការពិតណាស់ ឥឡូវនេះផ្ទៃខាងក្រោយទាំងពីរបង្ហាញនៅក្នុង SubViewports ទាំងពីរ។ អ្វីដែលយើងចង់បានគឺសម្រាប់ parallax នីមួយៗបង្ហាញតែនៅក្នុង viewport ដែលត្រូវគ្នារបស់វាប៉ុណ្ណោះ។ យើងអាចសម្រេចបានរឿងនេះដោយធ្វើដូចខាងក្រោម៖

- ទុកណូត parallax ទាំងអស់នៅ :ref:`visibility_layer<class_canvasitem_property_visibility_layer>` លំនាំដើមរបស់វាគឺ 1។
- កំណត់ :ref:`canvas_cull_mask<class_viewport_property_canvas_cull_mask>` របស់ SubViewport ទីមួយទៅស្រទាប់ 1 និង 2 ប៉ុណ្ណោះ។
- ធ្វើដូចគ្នាសម្រាប់ SubViewport ទីពីរ ប៉ុន្តែប្រើស្រទាប់ 1 និង 3។
- ផ្តល់ឱ្យណូត parallax របស់អ្នកនៅក្នុង SubViewport ទីមួយនូវមេរួមមួយ ហើយកំណត់ :ref:`visibility_layer<class_canvasitem_property_visibility_layer>` របស់វាទៅ 2។
- ធ្វើដូចគ្នាសម្រាប់ណូត parallax របស់ SubViewport ទីពីរ ប៉ុន្តែប្រើស្រទាប់ 3។

តើវាដំណើរការដោយរបៀបណា? ប្រសិនបើ canvas item មួយមាន :ref:`visibility_layer<class_canvasitem_property_visibility_layer>` ដែលមិនត្រូវគ្នានឹង :ref:`canvas_cull_mask<class_viewport_property_canvas_cull_mask>` របស់ SubViewport វានឹងលាក់កូនទាំងអស់ ទោះបីជាពួកវាត្រូវគ្នាក៏ដោយ។ យើងប្រើរឿងនេះជាប្រយោជន៍របស់យើង ដោយអនុញ្ញាតឱ្យ SubViewports កាត់ផ្តាច់ការបង្ហាញណូត parallax ដែលមេរបស់វាមិនមាន :ref:`visibility_layer<class_canvasitem_property_visibility_layer>` ដែលគាំទ្រ។

ការមើលជាមុននៅក្នុងកម្មវិធីកែសម្រួល
------------------------------------

មុនកំណែ 4.3 ការណែនាំគឺដាក់ស្រទាប់នីមួយៗនៅក្នុង :ref:`ParallaxBackground<class_parallaxbackground>` ផ្ទាល់ខ្លួនរបស់ពួកវា បើកលក្ខណៈសម្បត្តិ :ref:`follow_viewport_enabled<class_canvaslayer_property_follow_viewport_enabled>` ហើយពង្រីកបង្រួមស្រទាប់នីមួយៗ។ វិធីសាស្ត្រនេះតែងតែពិបាកក្នុងការធ្វើឱ្យត្រូវ ប៉ុន្តែនៅតែអាចសម្រេចបានដោយប្រើ :ref:`CanvasLayer<class_canvaslayer>` ជំនួសឱ្យ :ref:`ParallaxBackground<class_parallaxbackground>`។

.. note::
    ការណែនាំមួយទៀតគឺ `addon "Parallax2D Preview" របស់ KoBeWi <https://github.com/KoBeWi/Godot-Parallax2D-Preview>`_។
    វាផ្តល់នូវរបៀបមើលជាមុនផ្សេងៗគ្នាមួយចំនួន ហើយមានប្រយោជន៍ខ្លាំងណាស់!
