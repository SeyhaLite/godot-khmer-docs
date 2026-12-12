
.. _doc_size_and_anchors:

ទំហំ និង Anchor
================

ប្រសិនបើហ្គេមមួយតែងតែត្រូវបានដំណើរការលើឧបករណ៍តែមួយ និងនៅកម្រិតបង្ហាញ (resolution) ដដែល ការដាក់ទីតាំង control នឹងក្លាយជារឿងសាមញ្ញដោយគ្រាន់តែកំណត់ទីតាំង និងទំហំរបស់វានីមួយៗ។ ជាអកុសល រឿងនោះកម្រនឹងកើតឡើងណាស់។

ខណៈពេលដែលការកំណត់រចនាសម្ព័ន្ធខ្លះអាចជារឿងទូទៅជាងគេ ឧបករណ៍ដូចជាទូរសព្ទ ថេប្លេត និងម៉ាស៊ីនហ្គេមចល័តអាចមានភាពខុសគ្នាយ៉ាងខ្លាំង។ ដូច្នេះ ជារឿយៗយើងត្រូវគិតគូរពីសមាមាត្រអេក្រង់ (aspect ratio) កម្រិតបង្ហាញ និងការពង្រីកបង្រួមរបស់អ្នកប្រើប្រាស់ផ្សេងៗគ្នា។

មានវិធីជាច្រើនដើម្បីដោះស្រាយបញ្ហានេះ ប៉ុន្តែសម្រាប់ពេលនេះ ចូរស្រមៃថាកម្រិតបង្ហាញអេក្រង់បានផ្លាស់ប្តូរ ហើយ control ត្រូវការដាក់ទីតាំងឡើងវិញ។ ខ្លះនឹងត្រូវដើរតាមផ្នែកខាងក្រោមនៃអេក្រង់ ខ្លះទៀតនៅផ្នែកខាងលើនៃអេក្រង់ ឬប្រហែលជាគែមខាងស្តាំ ឬខាងឆ្វេង។

.. image:: img/anchors.png

នេះត្រូវបានធ្វើឡើងដោយការកែសម្រួល *anchor offset* នៃ control ដែលមានដំណើរការស្រដៀងគ្នាទៅនឹងរឹម (margin)។ ដើម្បីចូលប្រើការកំណត់ទាំងនេះ ដំបូងអ្នកត្រូវជ្រើសរើស anchor preset ជា *Custom*។

Control នីមួយៗមាន anchor offset ចំនួនបួនគឺ៖ ឆ្វេង (left) ស្តាំ (right) ក្រោម (bottom) និងលើ (top) ដែលត្រូវគ្នានឹងគែមរៀងៗខ្លួននៃ control។ តាមលំនាំដើម ពួកវាទាំងអស់តំណាងឱ្យចម្ងាយគិតជាភីកសែលធៀបនឹងជ្រុងខាងលើ-ឆ្វេងនៃ control មេ (parent control) ឬ (ក្នុងករណីគ្មាន control មេ) viewport។

.. image:: img/offset.webp

ដូច្នេះដើម្បីធ្វើឱ្យ control កាន់តែទូលាយ អ្នកអាចធ្វើឱ្យ offset ខាងស្តាំកាន់តែធំ និង/ឬធ្វើឱ្យ offset ខាងឆ្វេងកាន់តែតូច។ នេះអនុញ្ញាតឱ្យអ្នកកំណត់ទីតាំង និងរូបរាងពិតប្រាកដនៃ control។

លក្ខណៈសម្បត្តិ *anchor* កែសម្រួលកន្លែងដែល offset ត្រូវធៀប *ទៅនឹង*។ Offset នីមួយៗមាន anchor ផ្ទាល់ខ្លួនដែលអាចកែសម្រួលពីដើមដល់ចុងនៃ control មេ។ ដូច្នេះ anchor បញ្ឈរ (top, bottom) កែសម្រួលពី ``0.0`` (ផ្នែកខាងលើនៃ control មេ) ដល់ ``1.0`` (ផ្នែកខាងក្រោមនៃ control មេ) ដោយ ``0.5`` គឺជាចំណុចកណ្តាល ហើយ offset របស់ control នឹងត្រូវបានដាក់ធៀបនឹងចំណុចនោះ។ Anchor ផ្ដេក (left, right) ក៏កែសម្រួលស្រដៀងគ្នាពីឆ្វេងទៅស្តាំនៃ control មេដែរ។

សូមចំណាំថា នៅពេលអ្នកចង់ឱ្យគែមនៃ control ស្ថិតនៅខាងលើ ឬខាងឆ្វេងនៃចំណុច anchor អ្នកត្រូវផ្លាស់ប្តូរតម្លៃ offset ទៅជាអវិជ្ជមាន។

ឧទាហរណ៍៖ នៅពេលដែល anchor ផ្ដេកត្រូវបានផ្លាស់ប្តូរទៅ ``1.0`` តម្លៃ offset ក្លាយជាធៀបនឹងជ្រុងខាងលើ-ស្តាំនៃ control មេ ឬ viewport។

.. image:: img/offset_end.webp

ការកែសម្រួល anchor ផ្ដេកទាំងពីរ ឬ anchor បញ្ឈរទាំងពីរទៅតម្លៃខុសគ្នា នឹងធ្វើឱ្យ control ផ្លាស់ប្តូរទំហំនៅពេលដែល control មេផ្លាស់ប្តូរទំហំ។ នៅទីនេះ control ត្រូវបានកំណត់ឱ្យ anchor ជ្រុងខាងក្រោម-ស្តាំរបស់វាទៅនឹងជ្រុងខាងក្រោម-ស្តាំនៃ control មេ ខណៈដែល offset នៃ control ខាងលើ-ឆ្វេងនៅតែត្រូវបាន anchor ទៅផ្នែកខាងលើ-ឆ្វេងនៃ control មេ ដូច្នេះនៅពេលប្តូរទំហំ control មេ control នេះនឹងគ្របដណ្តប់វាជានិច្ច ដោយទុកចន្លោះ offset ២០ ភីកសែល៖

.. image:: img/offset_around.webp

ការដាក់ control នៅចំកណ្តាល
------------------------------

ដើម្បីដាក់ control នៅចំកណ្តាលនៃ control មេរបស់វា ចូរកំណត់ anchor របស់វាទៅ ``0.5`` និង offset នីមួយៗទៅពាក់កណ្តាលនៃវិមាត្រពាក់ព័ន្ធរបស់វា។ ឧទាហរណ៍ កូដខាងក្រោមបង្ហាញពីរបៀបដែល TextureRect អាចត្រូវបានដាក់នៅចំកណ្តាលនៃ control មេរបស់វា៖

.. tabs::
 .. code-tab:: gdscript GDScript

    var rect = TextureRect.new()
    rect.texture = load("res://icon.svg")
    rect.anchor_left = 0.5
    rect.anchor_right = 0.5
    rect.anchor_top = 0.5
    rect.anchor_bottom = 0.5
    var texture_size = rect.texture.get_size()
    rect.offset_left = -texture_size.x / 2
    rect.offset_right = texture_size.x / 2
    rect.offset_top = -texture_size.y / 2
    rect.offset_bottom = texture_size.y / 2
    add_child(rect)

 .. code-tab:: csharp

    var rect = new TextureRect();

    rect.Texture = ResourceLoader.Load<Texture>("res://icon.svg");
    rect.AnchorLeft = 0.5f;
    rect.AnchorRight = 0.5f;
    rect.AnchorTop = 0.5f;
    rect.AnchorBottom = 0.5f;

    var textureSize = rect.Texture.GetSize();

    rect.OffsetLeft = -textureSize.X / 2;
    rect.OffsetRight = textureSize.X / 2;
    rect.OffsetTop = -textureSize.Y / 2;
    rect.OffsetBottom = textureSize.Y / 2;
    AddChild(rect);

ការកំណត់ anchor នីមួយៗទៅ ``0.5`` រំកិលចំណុចយោងសម្រាប់ offset ទៅចំកណ្តាលនៃ control មេរបស់វា។ ពីទីនោះ យើងកំណត់ offset អវិជ្ជមានដើម្បីឱ្យ control ទទួលបានទំហំធម្មជាតិរបស់វា។

Anchor Presets
--------------

ជំនួសឱ្យការកែសម្រួលតម្លៃ offset និង anchor ដោយដៃ អ្នកអាចប្រើម៉ឺនុយ Anchor របស់របារឧបករណ៍ (toolbar) នៅខាងលើ viewport។ ក្រៅពីការដាក់នៅចំកណ្តាល វាផ្តល់ឱ្យអ្នកនូវជម្រើសជាច្រើនដើម្បីតម្រឹម និងប្តូរទំហំ control node។

.. image:: img/anchor_presets.webp
