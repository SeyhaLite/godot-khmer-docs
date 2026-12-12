.. _doc_upgrading_to_godot_4.5:

ការដំឡើងកំណែពី Godot 4.4 ទៅ Godot 4.5
=====================================

សម្រាប់ហ្គេម និងកម្មវិធីភាគច្រើនដែលបង្កើតឡើងដោយ 4.4 ការប្តូរទៅកាន់ 4.5 គួរតែមានសុវត្ថិភាពខ្ពស់។
ទំព័រនេះមានបំណងគ្របដណ្តប់លើអ្វីគ្រប់យ៉ាងដែលអ្នកត្រូវយកចិត្តទុកដាក់នៅពេលប្តូរគម្រោងរបស់អ្នក។

ការផ្លាស់ប្តូរដែលប៉ះពាល់ភាពឆបគ្នា
---------------------------------

ប្រសិនបើអ្នកកំពុងប្តូរពី 4.4 ទៅ 4.5 ការផ្លាស់ប្តូរដែលប៉ះពាល់ភាពឆបគ្នាដែលបានរាយនៅទីនេះអាចប៉ះពាល់ដល់អ្នក។
ការផ្លាស់ប្តូរត្រូវបានដាក់ជាក្រុមតាមផ្នែក/ប្រព័ន្ធ។

.. warning::

    ដើម្បីគាំទ្រ `តម្រូវការថ្មីរបស់ Google Play`_ Android ឥឡូវនេះតម្រូវឱ្យកំណត់គោលដៅ .NET 9
    នៅពេលនាំចេញគម្រោង C# ទៅកាន់ Android ចំណែកវេទិកាផ្សេងទៀតបន្តប្រើ .NET 8 ជាកំណែអប្បបរមាដែលត្រូវការ
    ប៉ុន្តែកំណែថ្មីជាងនេះត្រូវបានគាំទ្រ និងលើកទឹកចិត្ត។

    ប្រសិនបើអ្នកកំពុងប្រើ C# នៅក្នុងគម្រោងរបស់អ្នក ហើយចង់នាំចេញទៅកាន់ Android អ្នកនឹងត្រូវ
    ដំឡើងកំណែគម្រោងរបស់អ្នកទៅ .NET 9 (សូមមើល `ការដំឡើងកំណែទៅ .NET ជំនាន់ថ្មី`_
    សម្រាប់ការណែនាំ)។

អត្ថបទនេះបង្ហាញថាតើការផ្លាស់ប្តូរដែលប៉ះពាល់ភាពឆបគ្នានីមួយៗប៉ះពាល់ដល់ GDScript ឬទេ
និងថាតើការផ្លាស់ប្តូរនៅក្នុង C# *ឆបគ្នាផ្នែក Binary* ឬ *ឆបគ្នាផ្នែកកូដប្រភព*៖

- **ឆបគ្នាផ្នែក Binary** - ឯកសារ Binary ដែលមានស្រាប់នឹងផ្ទុក និងដំណើរការដោយជោគជ័យដោយមិនចាំបាច់
  compile ឡើងវិញទេ ហើយឥរិយាបថនៅពេលដំណើរការ (run-time) នឹងមិនផ្លាស់ប្តូរឡើយ។
- **ឆបគ្នាផ្នែកកូដប្រភព** - កូដប្រភពនឹង compile ដោយជោគជ័យដោយមិនចាំបាច់កែប្រែនៅពេល
  ដំឡើងកំណែ Godot។

ស្នូល (Core)
~~~~~~~~~~~~

=========================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                             ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
=========================================================================================  ====================  ===========================  ===========================  =============
**JSONRPC**
មេតូដ ``set_scope`` ត្រូវបានជំនួសដោយ ``set_method``                                        |❌|                   |❌ with stub|                |❌ with stub|                `GH-104890`_
**Node**
មេតូដ ``get_rpc_config`` ត្រូវបានប្តូរឈ្មោះទៅ ``get_node_rpc_config``                      |❌|                   |✔️ with compat|             |✔️ with compat|             `GH-106848`_
មេតូដ ``set_name`` ផ្លាស់ប្តូរប្រភេទប៉ារ៉ាម៉ែត្រ ``name`` ពី ``String`` ទៅ ``StringName``  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-76560`_
=========================================================================================  ====================  ===========================  ===========================  =============

ការបង្ហាញរូបភាព (Rendering)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

=============================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                                 ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
=============================================================================================  ====================  ===========================  ===========================  =============
**DisplayServer**
មេតូដ ``file_dialog_show`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``parent_window_id``               |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-98194`_
មេតូដ ``file_dialog_with_options_show`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``parent_window_id``  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-98194`_
**RenderingDevice**
មេតូដ ``texture_create_from_extension`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``mipmaps``           |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-105570`_
**RenderingServer**
មេតូដ ``instance_reset_physics_interpolation`` ត្រូវបានដកចេញ                                   |❌|                   |✔️ with compat|             |✔️ with compat|             `GH-104269`_
មេតូដ ``instance_set_interpolated`` ត្រូវបានដកចេញ                                              |❌|                   |✔️ with compat|             |✔️ with compat|             `GH-104269`_
=============================================================================================  ====================  ===========================  ===========================  =============

.. note::

    នៅក្នុង C# enum ``RenderingDevice.Features`` ធ្វើឱ្យបាត់បង់ភាពឆបគ្នាដោយសាររបៀបដែលកម្មវិធីបង្កើត
    bindings រកឃើញបុព្វបទ enum។ សមាជិកថ្មីត្រូវបានបន្ថែមទៅក្នុង enum ក្នុង `GH-103941`_ ដែលបណ្តាលឱ្យសមាជិក enum
    ``Address`` ត្រូវបានប្តូរឈ្មោះទៅជា ``BufferDeviceAddress``។

GLTF
~~~~

===================================================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                                                       ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
===================================================================================================================  ====================  ===========================  ===========================  =============
**GLTFAccessor**
លក្ខណៈសម្បត្តិ ``byte_offset`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                                |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``component_type`` ផ្លាស់ប្តូរប្រភេទពី ``int`` ទៅ ``GLTFAccessor::GLTFComponentType``                 |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``count`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                                      |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``sparse_count`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                               |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``sparse_indices_byte_offset`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                 |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``sparse_indices_component_type`` ផ្លាស់ប្តូរប្រភេទពី ``int`` ទៅ ``GLTFAccessor::GLTFComponentType``  |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``sparse_values_byte_offset`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                  |✔️|                  |❌|                          |❌|                          `GH-106220`_
**GLTFBufferView**
លក្ខណៈសម្បត្តិ ``byte_length`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                                |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``byte_offset`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                                |✔️|                  |❌|                          |❌|                          `GH-106220`_
លក្ខណៈសម្បត្តិ ``byte_stride`` ផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទពី ``int32`` ទៅ ``int64``                                |✔️|                  |❌|                          |❌|                          `GH-106220`_
===================================================================================================================  ====================  ===========================  ===========================  =============

.. note::

    ជាលទ្ធផលនៃការផ្លាស់ប្តូរទិន្នន័យមេតាប្រភេទ (type metadata) C# bindings បានផ្លាស់ប្តូរប្រភេទពី ``int`` (32-bytes) ទៅជា ``long`` (64-bytes)។

អត្ថបទ (Text)
~~~~~~~~~~~~~

===============================================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                                                   ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
===============================================================================================================  ====================  ===========================  ===========================  =============
**CanvasItem**
មេតូដ ``draw_char`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                            |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_char_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_multiline_string`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_multiline_string_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                        |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_string`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                          |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_string_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
**Font**
មេតូដ ``draw_char`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                            |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_char_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_multiline_string`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_multiline_string_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                        |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_string`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                          |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_string_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
**RichTextLabel**
មេតូដ ``add_image`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``alt_text``                                                |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-76829`_
មេតូដ ``add_image`` ជំនួសប៉ារ៉ាម៉ែត្រ ``size_in_percent`` ដោយ ``width_in_percent`` និង ``height_in_percent``     |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-107347`_
មេតូដ ``push_strikethrough`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្ត ``color``                                              |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-106300`_
មេតូដ ``push_table`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``name``                                                   |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-76829`_
មេតូដ ``push_underline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្ត ``color``                                                  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-106300`_
មេតូដ ``update_image`` ជំនួសប៉ារ៉ាម៉ែត្រ ``size_in_percent`` ដោយ ``width_in_percent`` និង ``height_in_percent``  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-107347`_
**TextLine**
មេតូដ ``draw`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                                 |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                         |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
**TextParagraph**
មេតូដ ``draw`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                                 |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_dropcap`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                         |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_dropcap_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                 |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_line`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                            |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_line_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``draw_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                         |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
**TextServer**
មេតូដ ``font_draw_glyph`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                      |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``font_draw_glyph_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                              |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``shaped_text_draw`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                     |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
មេតូដ ``shaped_text_draw_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                             |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104872`_
**TreeItem**
មេតូដ ``add_button`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``alt_text``                                               |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-76829`_
**TextServerExtension**
មេតូដ ``_font_draw_glyph`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                     |❌|                   |❌|                          |❌|                          `GH-104872`_
មេតូដ ``_font_draw_glyph_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                             |❌|                   |❌|                          |❌|                          `GH-104872`_
មេតូដ ``_shaped_text_draw`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                                    |❌|                   |❌|                          |❌|                          `GH-104872`_
មេតូដ ``_shaped_text_draw_outline`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``oversampling``                            |❌|                   |❌|                          |❌|                          `GH-104872`_
===============================================================================================================  ====================  ===========================  ===========================  =============

XR
~~

================================================================================================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                                                                                                    ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
================================================================================================================================================================  ====================  ===========================  ===========================  =============
**OpenXRAPIExtension**
មេតូដ ``register_composition_layer_provider`` ផ្លាស់ប្តូរប្រភេទប៉ារ៉ាម៉ែត្រ ``extension`` ពី ``OpenXRExtensionWrapperExtension`` ទៅ ``OpenXRExtensionWrapper``    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104087`_
មេតូដ ``register_projection_views_extension`` ផ្លាស់ប្តូរប្រភេទប៉ារ៉ាម៉ែត្រ ``extension`` ពី ``OpenXRExtensionWrapperExtension`` ទៅ ``OpenXRExtensionWrapper``    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104087`_
មេតូដ ``unregister_composition_layer_provider`` ផ្លាស់ប្តូរប្រភេទប៉ារ៉ាម៉ែត្រ ``extension`` ពី ``OpenXRExtensionWrapperExtension`` ទៅ ``OpenXRExtensionWrapper``  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104087`_
មេតូដ ``unregister_projection_views_extension`` ផ្លាស់ប្តូរប្រភេទប៉ារ៉ាម៉ែត្រ ``extension`` ពី ``OpenXRExtensionWrapperExtension`` ទៅ ``OpenXRExtensionWrapper``  |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-104087`_
**OpenXRBindingModifierEditor**
ប្រភេទ ``OpenXRBindingModifierEditor`` បានផ្លាស់ប្តូរប្រភេទ API ពី Core ទៅ Editor                                                                                 |❌|                   |❌|                          |❌|                          `GH-103869`_
**OpenXRInteractionProfileEditor**
ប្រភេទ ``OpenXRInteractionProfileEditor`` បានផ្លាស់ប្តូរប្រភេទ API ពី Core ទៅ Editor                                                                              |❌|                   |❌|                          |❌|                          `GH-103869`_
**OpenXRInteractionProfileEditorBase**
ប្រភេទ ``OpenXRInteractionProfileEditorBase`` បានផ្លាស់ប្តូរប្រភេទ API ពី Core ទៅ Editor                                                                          |❌|                   |❌|                          |❌|                          `GH-103869`_
================================================================================================================================================================  ====================  ===========================  ===========================  =============

.. note::

    ថ្នាក់ ``OpenXRBindingModifierEditor``, ``OpenXRInteractionProfileEditor`` និង ``OpenXRInteractionProfileEditorBase``
    មាននៅក្នុងកម្មវិធីកែសម្រួល (editor) តែប៉ុណ្ណោះ។ ការប្រើប្រាស់ពួកវានៅក្រៅកម្មវិធីកែសម្រួលនឹងបង្កឱ្យមានកំហុស compilation។

    នៅក្នុង C# នេះមានន័យថាប្រភេទទាំងនេះត្រូវបានផ្លាស់ទីពី assembly ``GodotSharp`` ទៅ assembly ``GodotSharpEditor``។
    សូមប្រាកដថាអ្នកបានរុំកូដដែលប្រើប្រភេទទាំងនេះនៅក្នុងប្លុក ``#if TOOLS`` ដើម្បីធានាថាពួកវាមិនត្រូវបានបញ្ចូលក្នុងហ្គេមដែលបាននាំចេញឡើយ។

    **ការផ្លាស់ប្តូរនេះក៏ត្រូវបានបញ្ចូលត្រឡប់ទៅកាន់ 4.4.1 ផងដែរ (backported)។**

កម្មវិធីជំនួយកម្មវិធីកែសម្រួល (Editor plugins)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

===========================================================================================  ====================  ===========================  ===========================  =============
ការផ្លាស់ប្តូរ                                                                               ឆបគ្នាជាមួយ GDScript  ឆបគ្នាផ្នែក Binary ក្នុង C#  ឆបគ្នាផ្នែកកូដប្រភពក្នុង C#  បានណែនាំក្នុង
===========================================================================================  ====================  ===========================  ===========================  =============
**EditorExportPlatform**
មេតូដ ``get_forced_export_files`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``preset``                |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-71542`_
**EditorUndoRedoManager**
មេតូដ ``create_action`` បន្ថែមប៉ារ៉ាម៉ែត្រស្រេចចិត្តថ្មី ``mark_unsaved``                    |✔️|                  |✔️ with compat|             |✔️ with compat|             `GH-106121`_
**EditorExportPlatformExtension**
មេតូដ ``_get_option_icon`` ផ្លាស់ប្តូរប្រភេទតម្លៃត្រឡប់ពី ``ImageTexture`` ទៅ ``Texture2D``  |✔️|                  |❌|                          |❌|                          `GH-108825`_
===========================================================================================  ====================  ===========================  ===========================  =============

ការផ្លាស់ប្តូរឥរិយាបថ
----------------------

នៅក្នុង 4.5 ការផ្លាស់ប្តូរឥរិយាបថមួយចំនួនត្រូវបានណែនាំ ដែលអាចតម្រូវឱ្យអ្នកកែសម្រួលគម្រោងរបស់អ្នក។

TileMapLayer
~~~~~~~~~~~~

:ref:`TileMapLayer.get_coords_for_body_rid() <class_TileMapLayer_method_get_coords_for_body_rid>`
នឹងត្រឡប់តម្លៃខុសគ្នានៅក្នុង 4.5 បើធៀបនឹង 4.4
ដោយសារ TileMapLayer physics chunking ត្រូវបានបើកតាមលំនាំដើម។ តម្លៃកាន់តែខ្ពស់នៃ
:ref:`TileMapLayer.physics_quadrant_size <class_TileMapLayer_property_physics_quadrant_size>`
នឹងធ្វើឱ្យមុខងារនេះមិនសូវជាក់លាក់។ ដើម្បីទទួលបានកូអរដោនេក្រឡា (cell coordinates) ពិតប្រាកដដូចនៅក្នុង 4.4 និងកំណែមុនៗ
អ្នកត្រូវកំណត់
:ref:`TileMapLayer.physics_quadrant_size <class_TileMapLayer_property_physics_quadrant_size>`
ទៅ ``1`` ដែលជាការបិទ physics chunking។

ការនាំចូលគំរូ 3D
~~~~~~~~~~~~~~~~

ការកែសម្រួលមួយត្រូវបានធ្វើឡើងចំពោះកម្មវិធីនាំចូលគំរូ 3D ដើម្បីគ្រប់គ្រងណូដដែលមិនមែនជាសន្លាក់ (non-joint nodes) នៅក្នុងឋានានុក្រមគ្រោងឆ្អឹង (skeleton hierarchy) ឱ្យបានត្រឹមត្រូវ (`GH-104184`_)។
ដើម្បីរក្សាភាពឆបគ្នា ឥរិយាបថលំនាំដើមគឺនាំចូលឯកសារដែលមានស្រាប់ដោយប្រើឥរិយាបថដូចមុន (`GH-107352`_)។
ឯកសារ ``.gltf``, ``.glb``, ``.blend`` និង ``.fbx`` ថ្មី (ដែលគ្មានឯកសារ ``.import`` ត្រូវគ្នា)
នឹងត្រូវបាននាំចូលដោយប្រើឥរិយាបថថ្មី។ ទោះជាយ៉ាងណា សម្រាប់ឯកសារដែលមានស្រាប់ ប្រសិនបើអ្នកចង់ប្រើ
ឥរិយាបថថ្មី អ្នកត្រូវតែផ្លាស់ប្តូរជម្រើស "Naming Version" នៅផ្នែកខាងក្រោមនៃផ្ទាំង Import៖

.. image:: img/gltf_naming_version.webp

ស្នូល (Core)
~~~~~~~~~~~~

.. note::

    :ref:`Resource.duplicate(true) <class_Resource_method_duplicate>` (ដែលអនុវត្ត
    ការចម្លងជ្រៅ / deep duplication) ឥឡូវនេះចម្លងតែធនធានដែលនៅខាងក្នុងឯកសារធនធាន
    ដែលវាត្រូវបានហៅប៉ុណ្ណោះ។ នៅក្នុង 4.4 មុខងារនេះចម្លងអ្វីៗគ្រប់យ៉ាង រួមទាំងធនធានខាងក្រៅផងដែរ។
    ប្រសិនបើអ្នកបានចម្លងជ្រៅនូវធនធានដែលមានសេចក្តីយោងទៅកាន់ធនធានខាងក្រៅផ្សេងទៀត
    ធនធានខាងក្រៅទាំងនោះលែងត្រូវបានចម្លងទៀតហើយ។ អ្នកត្រូវតែហៅ
    :ref:`Resource.duplicate_deep(DEEP_DUPLICATE_ALL) <class_Resource_method_duplicate_deep>`
    ជំនួសវិញ ដើម្បីរក្សាឥរិយាបថចាស់។

.. note::

    :ref:`ProjectSettings.add_property_info() <class_ProjectSettings_method_add_property_info>`
    ឥឡូវនេះបោះពុម្ពការព្រមាននៅពេលប៉ារ៉ាម៉ែត្រវចនានុក្រម (dictionary) មានកូនសោបាត់ ឬកូនសោមិនត្រឹមត្រូវ។
    សំខាន់បំផុត វានឹងព្រមាននៅពេលកូនសោ ``usage`` ត្រូវបានបញ្ជូន ព្រោះកូនសោនេះមិនត្រូវបានប្រើប្រាស់ទេ។
    ករណីនេះក៏ដូចគ្នាដែរមុនកំណែ 4.5 ប៉ុន្តែវាត្រូវបានមិនអើពើដោយស្ងៀមស្ងាត់។
    ជាការរំលឹក ដើម្បីកំណត់ព័ត៌មានការប្រើប្រាស់លក្ខណៈសម្បត្តិឱ្យបានត្រឹមត្រូវ អ្នកត្រូវប្រើ
    :ref:`ProjectSettings.set_as_basic() <class_ProjectSettings_method_set_as_basic>`,
    :ref:`ProjectSettings.set_restart_if_changed() <class_ProjectSettings_method_set_restart_if_changed>`,
    ឬ :ref:`ProjectSettings.set_as_internal() <class_ProjectSettings_method_set_as_internal>` ជំនួសវិញ។

.. note::

    នៅក្នុង C# ``StringExtensions.PathJoin`` ឥឡូវនេះជៀសវាងការបន្ថែមសញ្ញាបំបែកផ្លូវ (path separator) បន្ថែម
    នៅពេលខ្សែអក្សរដើមទទេ ឬនៅពេលផ្លូវដែលបានភ្ជាប់បន្ថែមចាប់ផ្តើមដោយសញ្ញាបំបែកផ្លូវ (`GH-105281`_)។

.. note::

    នៅក្នុង C# ``StringExtensions.GetExtension`` ឥឡូវនេះត្រឡប់ខ្សែអក្សរទទេជំនួសឱ្យខ្សែអក្សរដើម
    នៅពេលខ្សែអក្សរដើមមិនមានកន្ទុយឯកសារ (extension) (`GH-108041`_)។

.. note::

    នៅក្នុង C# កម្មវិធីសាងសង់ ``Quaternion(Vector3, Vector3)`` ឥឡូវនេះបង្កើត quaternion យ៉ាងត្រឹមត្រូវ
    ដែលតំណាងឱ្យធ្នូខ្លីបំផុតរវាងវ៉ិចទ័របញ្ចូលទាំងពីរ។ ពីមុន វាត្រឡប់តម្លៃមិនត្រឹមត្រូវសម្រាប់ការបញ្ចូលមួយចំនួន
    (`GH-107618`_)។

ការរុករកផ្លូវ (Navigation)
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. note::

    តាមលំនាំដើម តំបន់ (regions) នៅក្នុងផែនទី NavigationServer ធ្វើបច្ចុប្បន្នភាពដោយអសមកាល (asynchronously) ដោយប្រើ threads
    ដើម្បីបង្កើនប្រសិទ្ធភាព។ នេះអាចបង្កការពន្យារពេលបន្ថែមនៅក្នុងការធ្វើបច្ចុប្បន្នភាពដោយសារការធ្វើសមកាលកម្ម thread។
    ការធ្វើបច្ចុប្បន្នភាពតំបន់ដោយអសមកាលអាចត្រូវបានបិទ/បើកជាមួយការកំណត់គម្រោង ``navigation/world/region_use_async_iterations``។

.. note::

    ការរួមបញ្ចូល navmeshes នៅក្នុង NavigationServer បានផ្លាស់ប្តូរលំដាប់ដំណើរការ។ តំបន់នានាឥឡូវនេះរួមបញ្ចូល និង cache
    navmeshes ខាងក្នុងជាមុនសិន បន្ទាប់មកគែមសេរីដែលនៅសល់ត្រូវបានរួមបញ្ចូលដោយផែនទីរុករកផ្លូវ។
    ប្រសិនបើគម្រោងធ្លាប់មានកំហុសធ្វើសមកាលកម្មផែនទីរុករកផ្លូវពីមុន វាអាចផ្លាស់ប្តូរគែមដែលរងផលប៉ះពាល់
    ដែលធ្វើឱ្យកំហុសដែលមានស្រាប់នៅក្នុងប្លង់កាន់តែងាយកត់សម្គាល់នៅក្នុងការស្វែងរកផ្លូវ (pathfinding)។
    ការកំណត់គម្រោង ``navigation/2d_or_3d/merge_rasterizer_cell_scale`` អាចត្រូវបានកំណត់ទៅតម្លៃទាបជាងមុន
    ដើម្បីបង្កើនភាពលម្អិតនៃក្រឡាចត្រង្គ rasterization (ដោយ ``0.01`` ជាទំហំក្រឡាតូចបំផុតដែលអាចធ្វើបាន)។
    ប្រសិនបើកំហុសរួមបញ្ចូលគែមនៅតែកើតមានជាមួយតម្លៃមាត្រដ្ឋាន rasterization ទាបបំផុត
    កំហុសនោះអាចបណ្តាលមកពីការត្រួតលើគ្នា៖ navmeshes ពីរត្រូវបានដាក់ជាន់លើគ្នា បង្កឱ្យមានជម្លោះធរណីមាត្រ។

រូបវិទ្យា (Physics)
~~~~~~~~~~~~~~~~~~~

.. note::

    នៅពេលម៉ាស៊ីនរូបវិទ្យា 3D ត្រូវបានកំណត់ទៅ Jolt Physics ឥឡូវនេះអ្នកនឹងទទួលបានរបាយការណ៍ត្រួតលើគ្នារវាង ``Area3D``
    និងតួរឹងនឹងថ្កល់ (static bodies) ជានិច្ចតាមលំនាំដើម ដោយសារការកំណត់គម្រោង ``physics/jolt_physics_3d/simulation/areas_detect_static_bodies``
    ត្រូវបានដកចេញ (`GH-105746`_)។ ប្រសិនបើអ្នកនៅតែចង់មិនអើពើការត្រួតលើគ្នាបែបនេះ អ្នកត្រូវផ្លាស់ប្តូរ collision mask
    ឬ layer របស់ ``Area3D`` ឬ static body ជំនួសវិញ។

អត្ថបទ (Text)
~~~~~~~~~~~~~

.. note::

    នៅក្នុង GDScript ការហៅមុខងារ ``RichTextLabel::add_image`` និង ``RichTextLabel::update_image`` នឹងបន្តដំណើរការ
    ប៉ុន្តែអាគុយម៉ង់ ``size_in_percent`` ឥឡូវនេះនឹងត្រូវបានប្រើជាតម្លៃសម្រាប់ ``width_in_percent`` ហើយ ``height_in_percent``
    នឹងកំណត់លំនាំដើមទៅ ``false`` (`GH-107347`_)។ ដើម្បីស្ដារឥរិយាបថមុនឡើងវិញ អ្នកអាចកំណត់ ``height_in_percent`` ដោយច្បាស់លាស់
    ទៅតម្លៃដូចគ្នានឹងអ្វីដែលអ្នកធ្លាប់បញ្ជូនជា ``size_in_percent``។

.. |❌| replace:: :abbr:`❌ (API នេះធ្វើឱ្យបាត់បង់ភាពឆបគ្នា។)`
.. |❌ with stub| replace:: :abbr:`❌ (មេតូដភាពឆបគ្នាគំរូ (stub) ត្រូវបានបន្ថែមដើម្បីការពារការគាំង។ ទោះជាយ៉ាងណា API នេះមិនដំណើរការទៀតទេ។)`
.. |✔️| replace:: :abbr:`✔️ (API នេះមិនធ្វើឱ្យបាត់បង់ភាពឆបគ្នាទេ។)`
.. |✔️ with compat| replace:: :abbr:`✔️ (API នេះមិនធ្វើឱ្យបាត់បង់ភាពឆបគ្នាទេ។ មេតូដភាពឆបគ្នាមួយត្រូវបានបន្ថែម។)`

.. _GH-71542: https://github.com/godotengine/godot/pull/71542
.. _GH-76560: https://github.com/godotengine/godot/pull/76560
.. _GH-76829: https://github.com/godotengine/godot/pull/76829
.. _GH-98194: https://github.com/godotengine/godot/pull/98194
.. _GH-103869: https://github.com/godotengine/godot/pull/103869
.. _GH-103941: https://github.com/godotengine/godot/pull/103941
.. _GH-104087: https://github.com/godotengine/godot/pull/104087
.. _GH-104184: https://github.com/godotengine/godot/pull/104184
.. _GH-104269: https://github.com/godotengine/godot/pull/104269
.. _GH-104872: https://github.com/godotengine/godot/pull/104872
.. _GH-104890: https://github.com/godotengine/godot/pull/104890
.. _GH-105281: https://github.com/godotengine/godot/pull/105281
.. _GH-105570: https://github.com/godotengine/godot/pull/105570
.. _GH-105746: https://github.com/godotengine/godot/pull/105746
.. _GH-106121: https://github.com/godotengine/godot/pull/106121
.. _GH-106220: https://github.com/godotengine/godot/pull/106220
.. _GH-106300: https://github.com/godotengine/godot/pull/106300
.. _GH-106848: https://github.com/godotengine/godot/pull/106848
.. _GH-107347: https://github.com/godotengine/godot/pull/107347
.. _GH-107352: https://github.com/godotengine/godot/pull/107352
.. _GH-107618: https://github.com/godotengine/godot/pull/107618
.. _GH-108041: https://github.com/godotengine/godot/pull/108041
.. _GH-108825: https://github.com/godotengine/godot/pull/108825

.. _តម្រូវការថ្មីរបស់ Google Play: https://android-developers.googleblog.com/2025/05/prepare-play-apps-for-devices-with-16kb-page-size.html
.. _ការដំឡើងកំណែទៅ .NET ជំនាន់ថ្មី: https://learn.microsoft.com/en-us/dotnet/core/install/upgrade
