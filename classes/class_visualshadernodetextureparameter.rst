:github_url: hide

.. កុំកែសម្រួលឯកសារនេះ!!!
.. បង្កើតដោយស្វ័យប្រវត្តិពីកូដប្រភពរបស់ម៉ាស៊ីន Godot។
.. Generator: https://github.com/godotengine/godot/tree/master/doc/tools/make_rst.py.
.. XML source: https://github.com/godotengine/godot/tree/master/modules/visual_shader/doc_classes/VisualShaderNodeTextureParameter.xml.

.. _class_VisualShaderNodeTextureParameter:

VisualShaderNodeTextureParameter
================================

**ទទួលមរតកពី៖** :ref:`VisualShaderNodeParameter<class_VisualShaderNodeParameter>` **<** :ref:`VisualShaderNode<class_VisualShaderNode>` **<** :ref:`Resource<class_Resource>` **<** :ref:`RefCounted<class_RefCounted>` **<** :ref:`Object<class_Object>`

**ត្រូវបានទទួលមរតកដោយ៖** :ref:`VisualShaderNodeCubemapParameter<class_VisualShaderNodeCubemapParameter>`, :ref:`VisualShaderNodeTexture2DArrayParameter<class_VisualShaderNodeTexture2DArrayParameter>`, :ref:`VisualShaderNodeTexture2DParameter<class_VisualShaderNodeTexture2DParameter>`, :ref:`VisualShaderNodeTexture3DParameter<class_VisualShaderNodeTexture3DParameter>`, :ref:`VisualShaderNodeTextureParameterTriplanar<class_VisualShaderNodeTextureParameterTriplanar>`

អនុវត្តការរកមើល uniform texture នៅក្នុងក្រាហ្វិក visual shader។

.. rst-class:: classref-introduction-group

ការពិពណ៌នា
-----------

អនុវត្តប្រតិបត្តិការរកមើលនៅលើ texture ដែលបានផ្តល់ឱ្យជា uniform សម្រាប់ shader។

.. rst-class:: classref-reftable-group

លក្ខណសម្បត្តិ
-------------

.. table::
   :widths: auto

   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
   | :ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>`   | :ref:`color_default<class_VisualShaderNodeTextureParameter_property_color_default>`   | ``0`` |
   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
   | :ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` | :ref:`texture_filter<class_VisualShaderNodeTextureParameter_property_texture_filter>` | ``0`` |
   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
   | :ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` | :ref:`texture_repeat<class_VisualShaderNodeTextureParameter_property_texture_repeat>` | ``0`` |
   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
   | :ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` | :ref:`texture_source<class_VisualShaderNodeTextureParameter_property_texture_source>` | ``0`` |
   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+
   | :ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>`     | :ref:`texture_type<class_VisualShaderNodeTextureParameter_property_texture_type>`     | ``0`` |
   +---------------------------------------------------------------------------+---------------------------------------------------------------------------------------+-------+

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

បញ្ជីតម្លៃ
----------

.. _enum_VisualShaderNodeTextureParameter_TextureType:

.. rst-class:: classref-enumeration

enum **TextureType**: :ref:`🔗<enum_VisualShaderNodeTextureParameter_TextureType>`

.. _class_VisualShaderNodeTextureParameter_constant_TYPE_DATA:

.. rst-class:: classref-enumeration-constant

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **TYPE_DATA** = ``0``

គ្មានព័ត៌មានជំនួយ (hints) ត្រូវបានបន្ថែមទៅក្នុងការប្រកាស uniform ទេ។

.. _class_VisualShaderNodeTextureParameter_constant_TYPE_COLOR:

.. rst-class:: classref-enumeration-constant

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **TYPE_COLOR** = ``1``

បន្ថែម ``source_color`` ជាព័ត៌មានជំនួយទៅក្នុងការប្រកាស uniform សម្រាប់ការបម្លែងត្រឹមត្រូវពីការអ៊ិនកូដ sRGB មិនមែនលីនេអ៊ែរទៅជាការអ៊ិនកូដ linear។

.. _class_VisualShaderNodeTextureParameter_constant_TYPE_NORMAL_MAP:

.. rst-class:: classref-enumeration-constant

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **TYPE_NORMAL_MAP** = ``2``

បន្ថែម ``hint_normal`` ជាព័ត៌មានជំនួយទៅក្នុងការប្រកាស uniform ដែលបម្លែង texture នៅខាងក្នុងសម្រាប់ការប្រើប្រាស់ត្រឹមត្រូវជា normal map។

.. _class_VisualShaderNodeTextureParameter_constant_TYPE_ANISOTROPY:

.. rst-class:: classref-enumeration-constant

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **TYPE_ANISOTROPY** = ``3``

បន្ថែម ``hint_anisotropy`` ជាព័ត៌មានជំនួយទៅក្នុងការប្រកាស uniform ដើម្បីប្រើសម្រាប់ flowmap។

.. _class_VisualShaderNodeTextureParameter_constant_TYPE_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **TYPE_MAX** = ``4``

តំណាងឱ្យទំហំនៃ enum :ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>`។

.. rst-class:: classref-item-separator

----

.. _enum_VisualShaderNodeTextureParameter_ColorDefault:

.. rst-class:: classref-enumeration

enum **ColorDefault**: :ref:`🔗<enum_VisualShaderNodeTextureParameter_ColorDefault>`

.. _class_VisualShaderNodeTextureParameter_constant_COLOR_DEFAULT_WHITE:

.. rst-class:: classref-enumeration-constant

:ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **COLOR_DEFAULT_WHITE** = ``0``

លំនាំដើមទៅជាពណ៌សស្រអាប់ទាំងស្រុង (fully opaque white)។

.. _class_VisualShaderNodeTextureParameter_constant_COLOR_DEFAULT_BLACK:

.. rst-class:: classref-enumeration-constant

:ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **COLOR_DEFAULT_BLACK** = ``1``

លំនាំដើមទៅជាពណ៌ខ្មៅស្រអាប់ទាំងស្រុង (fully opaque black)។

.. _class_VisualShaderNodeTextureParameter_constant_COLOR_DEFAULT_TRANSPARENT:

.. rst-class:: classref-enumeration-constant

:ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **COLOR_DEFAULT_TRANSPARENT** = ``2``

លំនាំដើមទៅជាពណ៌ខ្មៅថ្លាទាំងស្រុង (fully transparent black)។

.. _class_VisualShaderNodeTextureParameter_constant_COLOR_DEFAULT_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **COLOR_DEFAULT_MAX** = ``3``

តំណាងឱ្យទំហំនៃ enum :ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>`។

.. rst-class:: classref-item-separator

----

.. _enum_VisualShaderNodeTextureParameter_TextureFilter:

.. rst-class:: classref-enumeration

enum **TextureFilter**: :ref:`🔗<enum_VisualShaderNodeTextureParameter_TextureFilter>`

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_DEFAULT:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_DEFAULT** = ``0``

យកគំរូ (sample) texture ដោយប្រើតម្រងដែលកំណត់ដោយណូតដែល shader នេះត្រូវបានភ្ជាប់ទៅ។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_NEAREST:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_NEAREST** = ``1``

តម្រង texture អានពីភីកសែលដែលនៅជិតបំផុតតែប៉ុណ្ណោះ។ វាធ្វើឱ្យ texture មើលទៅជាក្រឡាភីកសែល (pixelated) ពីចម្ងាយជិត និងគ្រើម (grainy) ពីចម្ងាយឆ្ងាយ (ដោយសារ mipmap មិនត្រូវបានយកគំរូ)។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_LINEAR:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_LINEAR** = ``2``

តម្រង texture លាយបញ្ចូលគ្នារវាងភីកសែល 4 ដែលនៅជិតបំផុត។ វាធ្វើឱ្យ texture មើលទៅរលោងពីចម្ងាយជិត និងគ្រើមពីចម្ងាយឆ្ងាយ (ដោយសារ mipmap មិនត្រូវបានយកគំរូ)។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_NEAREST_MIPMAP:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_NEAREST_MIPMAP** = ``3``

តម្រង texture អានពីភីកសែលដែលនៅជិតបំផុត ហើយលាយបញ្ចូលគ្នារវាង mipmap 2 ដែលនៅជិតបំផុត (ឬប្រើ mipmap ដែលនៅជិតបំផុត ប្រសិនបើ :ref:`ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter<class_ProjectSettings_property_rendering/textures/default_filters/use_nearest_mipmap_filter>` គឺ ``true``)។ វាធ្វើឱ្យ texture មើលទៅជាក្រឡាភីកសែលពីចម្ងាយជិត និងរលោងពីចម្ងាយឆ្ងាយ។

ប្រើជម្រើសនេះសម្រាប់ texture ដែលមិនមែនជា pixel art ដែលអាចត្រូវបានមើលក្នុងមាត្រដ្ឋានតូច (ឧទាហរណ៍ ដោយសារការពង្រីក/បង្រួម :ref:`Camera2D<class_Camera2D>` ឬការកែមាត្រដ្ឋាន sprite) ព្រោះ mipmap មានសារៈសំខាន់ដើម្បីធ្វើឱ្យភីកសែលដែលតូចជាងភីកសែលនៅលើអេក្រង់មើលទៅរលោង។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_LINEAR_MIPMAP:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_LINEAR_MIPMAP** = ``4``

តម្រង texture លាយបញ្ចូលគ្នារវាងភីកសែល 4 ដែលនៅជិតបំផុត និងរវាង mipmap 2 ដែលនៅជិតបំផុត (ឬប្រើ mipmap ដែលនៅជិតបំផុត ប្រសិនបើ :ref:`ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter<class_ProjectSettings_property_rendering/textures/default_filters/use_nearest_mipmap_filter>` គឺ ``true``)។ វាធ្វើឱ្យ texture មើលទៅរលោងពីចម្ងាយជិត និងរលោងពីចម្ងាយឆ្ងាយ។

ប្រើជម្រើសនេះសម្រាប់ texture ដែលមិនមែនជា pixel art ដែលអាចត្រូវបានមើលក្នុងមាត្រដ្ឋានតូច (ឧទាហរណ៍ ដោយសារការពង្រីក/បង្រួម :ref:`Camera2D<class_Camera2D>` ឬការកែមាត្រដ្ឋាន sprite) ព្រោះ mipmap មានសារៈសំខាន់ដើម្បីធ្វើឱ្យភីកសែលដែលតូចជាងភីកសែលនៅលើអេក្រង់មើលទៅរលោង។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_NEAREST_MIPMAP_ANISOTROPIC:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_NEAREST_MIPMAP_ANISOTROPIC** = ``5``

តម្រង texture អានពីភីកសែលដែលនៅជិតបំផុត ហើយលាយបញ្ចូលគ្នារវាង mipmap 2 (ឬប្រើ mipmap ដែលនៅជិតបំផុត ប្រសិនបើ :ref:`ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter<class_ProjectSettings_property_rendering/textures/default_filters/use_nearest_mipmap_filter>` គឺ ``true``) ដោយផ្អែកលើមុំរវាងផ្ទៃ និងទិដ្ឋភាពកាមេរ៉ា។ វាធ្វើឱ្យ texture មើលទៅជាក្រឡាភីកសែលពីចម្ងាយជិត និងរលោងពីចម្ងាយឆ្ងាយ។ ការច្រោះ anisotropic ជួយកែលម្អគុណភាព texture នៅលើផ្ទៃដែលស្ទើរតែស្របនឹងកាមេរ៉ា ប៉ុន្តែយឺតជាងបន្តិច។ កម្រិតនៃការច្រោះ anisotropic អាចត្រូវបានផ្លាស់ប្តូរដោយកែតម្រូវ :ref:`ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level<class_ProjectSettings_property_rendering/textures/default_filters/anisotropic_filtering_level>`។

\ **ចំណាំ៖** តម្រង texture នេះកម្រមានប្រយោជន៍នៅក្នុងគម្រោង 2D ណាស់។ :ref:`FILTER_NEAREST_MIPMAP<class_VisualShaderNodeTextureParameter_constant_FILTER_NEAREST_MIPMAP>` ជាធម្មតាសមស្របជាងក្នុងករណីនេះ។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_LINEAR_MIPMAP_ANISOTROPIC:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_LINEAR_MIPMAP_ANISOTROPIC** = ``6``

តម្រង texture លាយបញ្ចូលគ្នារវាងភីកសែល 4 ដែលនៅជិតបំផុត និងលាយបញ្ចូលគ្នារវាង mipmap 2 (ឬប្រើ mipmap ដែលនៅជិតបំផុត ប្រសិនបើ :ref:`ProjectSettings.rendering/textures/default_filters/use_nearest_mipmap_filter<class_ProjectSettings_property_rendering/textures/default_filters/use_nearest_mipmap_filter>` គឺ ``true``) ដោយផ្អែកលើមុំរវាងផ្ទៃ និងទិដ្ឋភាពកាមេរ៉ា។ វាធ្វើឱ្យ texture មើលទៅរលោងពីចម្ងាយជិត និងរលោងពីចម្ងាយឆ្ងាយ។ ការច្រោះ anisotropic ជួយកែលម្អគុណភាព texture នៅលើផ្ទៃដែលស្ទើរតែស្របនឹងកាមេរ៉ា ប៉ុន្តែយឺតជាងបន្តិច។ កម្រិតនៃការច្រោះ anisotropic អាចត្រូវបានផ្លាស់ប្តូរដោយកែតម្រូវ :ref:`ProjectSettings.rendering/textures/default_filters/anisotropic_filtering_level<class_ProjectSettings_property_rendering/textures/default_filters/anisotropic_filtering_level>`។

\ **ចំណាំ៖** តម្រង texture នេះកម្រមានប្រយោជន៍នៅក្នុងគម្រោង 2D ណាស់។ :ref:`FILTER_LINEAR_MIPMAP<class_VisualShaderNodeTextureParameter_constant_FILTER_LINEAR_MIPMAP>` ជាធម្មតាសមស្របជាងក្នុងករណីនេះ។

.. _class_VisualShaderNodeTextureParameter_constant_FILTER_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **FILTER_MAX** = ``7``

តំណាងឱ្យទំហំនៃ enum :ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>`។

.. rst-class:: classref-item-separator

----

.. _enum_VisualShaderNodeTextureParameter_TextureRepeat:

.. rst-class:: classref-enumeration

enum **TextureRepeat**: :ref:`🔗<enum_VisualShaderNodeTextureParameter_TextureRepeat>`

.. _class_VisualShaderNodeTextureParameter_constant_REPEAT_DEFAULT:

.. rst-class:: classref-enumeration-constant

:ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **REPEAT_DEFAULT** = ``0``

យកគំរូ texture ដោយប្រើរបៀបធ្វើឡើងវិញ (repeat mode) ដែលកំណត់ដោយណូតដែល shader នេះត្រូវបានភ្ជាប់ទៅ។

.. _class_VisualShaderNodeTextureParameter_constant_REPEAT_ENABLED:

.. rst-class:: classref-enumeration-constant

:ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **REPEAT_ENABLED** = ``1``

Texture នឹងធ្វើឡើងវិញ (repeat) ជាធម្មតា។

.. _class_VisualShaderNodeTextureParameter_constant_REPEAT_DISABLED:

.. rst-class:: classref-enumeration-constant

:ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **REPEAT_DISABLED** = ``2``

Texture នឹងមិនធ្វើឡើងវិញទេ។

.. _class_VisualShaderNodeTextureParameter_constant_REPEAT_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **REPEAT_MAX** = ``3``

តំណាងឱ្យទំហំនៃ enum :ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>`។

.. rst-class:: classref-item-separator

----

.. _enum_VisualShaderNodeTextureParameter_TextureSource:

.. rst-class:: classref-enumeration

enum **TextureSource**: :ref:`🔗<enum_VisualShaderNodeTextureParameter_TextureSource>`

.. _class_VisualShaderNodeTextureParameter_constant_SOURCE_NONE:

.. rst-class:: classref-enumeration-constant

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **SOURCE_NONE** = ``0``

ប្រភព texture មិនត្រូវបានបញ្ជាក់នៅក្នុង shader ទេ។

.. _class_VisualShaderNodeTextureParameter_constant_SOURCE_SCREEN:

.. rst-class:: classref-enumeration-constant

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **SOURCE_SCREEN** = ``1``

ប្រភព texture គឺជា screen texture ដែលចាប់យកវត្ថុស្រអាប់ទាំងអស់ដែលបានគូរក្នុង frame នេះ។

.. _class_VisualShaderNodeTextureParameter_constant_SOURCE_DEPTH:

.. rst-class:: classref-enumeration-constant

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **SOURCE_DEPTH** = ``2``

ប្រភព texture គឺជា depth texture ពី depth prepass។

.. _class_VisualShaderNodeTextureParameter_constant_SOURCE_NORMAL_ROUGHNESS:

.. rst-class:: classref-enumeration-constant

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **SOURCE_NORMAL_ROUGHNESS** = ``3``

ប្រភព texture គឺជា normal-roughness buffer ពី depth prepass។

.. _class_VisualShaderNodeTextureParameter_constant_SOURCE_MAX:

.. rst-class:: classref-enumeration-constant

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **SOURCE_MAX** = ``4``

តំណាងឱ្យទំហំនៃ enum :ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>`។

.. rst-class:: classref-section-separator

----

.. rst-class:: classref-descriptions-group

ការពិពណ៌នាលក្ខណសម្បត្តិ
-----------------------

.. _class_VisualShaderNodeTextureParameter_property_color_default:

.. rst-class:: classref-property

:ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **color_default** = ``0`` :ref:`🔗<class_VisualShaderNodeTextureParameter_property_color_default>`

.. rst-class:: classref-property-setget

- |void| **set_color_default**\ (\ value\: :ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>`\ )
- :ref:`ColorDefault<enum_VisualShaderNodeTextureParameter_ColorDefault>` **get_color_default**\ (\ )

កំណត់ពណ៌លំនាំដើម ប្រសិនបើគ្មាន texture ត្រូវបានកំណត់ទៅឱ្យ uniform ទេ។

.. rst-class:: classref-item-separator

----

.. _class_VisualShaderNodeTextureParameter_property_texture_filter:

.. rst-class:: classref-property

:ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **texture_filter** = ``0`` :ref:`🔗<class_VisualShaderNodeTextureParameter_property_texture_filter>`

.. rst-class:: classref-property-setget

- |void| **set_texture_filter**\ (\ value\: :ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>`\ )
- :ref:`TextureFilter<enum_VisualShaderNodeTextureParameter_TextureFilter>` **get_texture_filter**\ (\ )

កំណត់របៀបច្រោះ texture (texture filtering mode)។

.. rst-class:: classref-item-separator

----

.. _class_VisualShaderNodeTextureParameter_property_texture_repeat:

.. rst-class:: classref-property

:ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **texture_repeat** = ``0`` :ref:`🔗<class_VisualShaderNodeTextureParameter_property_texture_repeat>`

.. rst-class:: classref-property-setget

- |void| **set_texture_repeat**\ (\ value\: :ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>`\ )
- :ref:`TextureRepeat<enum_VisualShaderNodeTextureParameter_TextureRepeat>` **get_texture_repeat**\ (\ )

កំណត់របៀបធ្វើឡើងវិញរបស់ texture (texture repeating mode)។

.. rst-class:: classref-item-separator

----

.. _class_VisualShaderNodeTextureParameter_property_texture_source:

.. rst-class:: classref-property

:ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **texture_source** = ``0`` :ref:`🔗<class_VisualShaderNodeTextureParameter_property_texture_source>`

.. rst-class:: classref-property-setget

- |void| **set_texture_source**\ (\ value\: :ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>`\ )
- :ref:`TextureSource<enum_VisualShaderNodeTextureParameter_TextureSource>` **get_texture_source**\ (\ )

កំណត់របៀបប្រភព texture។ ប្រើសម្រាប់អានពី screen, depth ឬ normal_roughness texture។

.. rst-class:: classref-item-separator

----

.. _class_VisualShaderNodeTextureParameter_property_texture_type:

.. rst-class:: classref-property

:ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **texture_type** = ``0`` :ref:`🔗<class_VisualShaderNodeTextureParameter_property_texture_type>`

.. rst-class:: classref-property-setget

- |void| **set_texture_type**\ (\ value\: :ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>`\ )
- :ref:`TextureType<enum_VisualShaderNodeTextureParameter_TextureType>` **get_texture_type**\ (\ )

កំណត់ប្រភេទទិន្នន័យដែលផ្តល់ដោយ texture ប្រភព។

.. |virtual| replace:: :abbr:`virtual (វិធីសាស្ត្រនេះជាធម្មតាគួរតែត្រូវបាន override ដោយអ្នកប្រើប្រាស់ ដើម្បីឱ្យមានប្រសិទ្ធភាព។)`
.. |required| replace:: :abbr:`required (វិធីសាស្ត្រនេះតម្រូវឱ្យ override នៅពេលពង្រីកថ្នាក់មូលដ្ឋានរបស់វា។)`
.. |const| replace:: :abbr:`const (វិធីសាស្ត្រនេះមិនមានផលប៉ះពាល់បន្ទាប់បន្សំទេ។ វាមិនកែប្រែអថេរសមាជិកណាមួយរបស់ instance ឡើយ។)`
.. |vararg| replace:: :abbr:`vararg (វិធីសាស្ត្រនេះទទួលយកចំនួន argument ណាមួយបន្ទាប់ពីអ្វីដែលបានពិពណ៌នានៅទីនេះ។)`
.. |constructor| replace:: :abbr:`constructor (វិធីសាស្ត្រនេះត្រូវបានប្រើដើម្បីបង្កើតប្រភេទទិន្នន័យ។)`
.. |static| replace:: :abbr:`static (វិធីសាស្ត្រនេះមិនត្រូវការ instance ដើម្បីហៅប្រើទេ ដូច្នេះវាអាចត្រូវបានហៅដោយផ្ទាល់ដោយប្រើឈ្មោះថ្នាក់។)`
.. |operator| replace:: :abbr:`operator (វិធីសាស្ត្រនេះពិពណ៌នាអំពីសញ្ញាប្រមាណវិធីត្រឹមត្រូវដែលត្រូវប្រើជាមួយប្រភេទនេះជា operand ខាងឆ្វេង។)`
.. |bitfield| replace:: :abbr:`BitField (តម្លៃនេះគឺជាចំនួនគត់ដែលផ្សំឡើងជា bitmask នៃទង់ខាងក្រោម។)`
.. |void| replace:: :abbr:`void (គ្មានតម្លៃត្រឡប់មកវិញទេ។)`
