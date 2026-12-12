.. _doc_runtime_loading_and_saving:

ការផ្ទុក និងការរក្សាទុកឯកសារក្នុងពេលដំណើរការ (Runtime)
========================================================

.. seealso::

    សូមមើល :ref:`doc_saving_games` សម្រាប់ព័ត៌មានស្តីពីការរក្សាទុក និងការផ្ទុកវឌ្ឍនភាពហ្គេម។

ជួនកាល :ref:`ការនាំចេញកញ្ចប់ បំណះ និង mods <doc_exporting_pcks>` មិនមែនជាជម្រើសល្អបំផុតទេ
នៅពេលអ្នកចង់ឲ្យអ្នកលេងអាចផ្ទុកមាតិកាដែលបង្កើតដោយអ្នកប្រើប្រាស់ (user-generated content) នៅក្នុង
គម្រោងរបស់អ្នក។ វាតម្រូវឲ្យអ្នកប្រើប្រាស់បង្កើតឯកសារ PCK ឬ ZIP តាមរយៈកម្មវិធីកែសម្រួល
Godot ដែលមានផ្ទុកធនធានដែលបាននាំចូលដោយ Godot។

ឧទាហរណ៍ករណីប្រើប្រាស់សម្រាប់ការផ្ទុក និងការរក្សាទុកឯកសារក្នុងពេលដំណើរការរួមមាន៖

- ការផ្ទុកកញ្ចប់វាយនភាព (texture packs) ដែលរចនាឡើងសម្រាប់ហ្គេម។
- ការផ្ទុកបទចម្រៀងអូឌីយ៉ូដែលផ្តល់ដោយអ្នកប្រើប្រាស់ ហើយចាក់វាឡើងវិញនៅក្នុងស្ថានីយ៍វិទ្យុក្នុងហ្គេម។
- ការផ្ទុកកម្រិតផ្ទាល់ខ្លួន ឬម៉ូដែល 3D ដែលអាចរចនាជាមួយកម្មវិធី 3D DCC ណាមួយ
  ដែលអាចនាំចេញទៅជា glTF ឬ FBX (រួមទាំងឈុតឆាក glTF ដែលរក្សាទុកដោយ Godot ក្នុងពេលដំណើរការ)។
- ការប្រើប្រាស់ពុម្ពអក្សរ (fonts) ដែលផ្តល់ដោយអ្នកប្រើប្រាស់សម្រាប់ម៉ឺនុយ និង HUD។
- ការរក្សាទុក/ការផ្ទុកទម្រង់ឯកសារដែលអាចមានផ្ទុកឯកសារច្រើន ប៉ុន្តែនៅតែអាច
  អានបានយ៉ាងងាយស្រួលដោយកម្មវិធីផ្សេងទៀត (ZIP)។
- ការផ្ទុកឯកសារដែលបង្កើតដោយហ្គេម ឬកម្មវិធីផ្សេងទៀត ឬសូម្បីតែឯកសារទិន្នន័យហ្គេមពី
  ហ្គេមផ្សេងទៀតដែលមិនបានបង្កើតដោយ Godot។

ការផ្ទុកឯកសារក្នុងពេលដំណើរការអាចត្រូវបានរួមបញ្ចូលជាមួយ :ref:`សំណើ HTTP <doc_http_request_class>`
ដើម្បីផ្ទុកធនធានពីអ៊ីនធឺណិតដោយផ្ទាល់។

.. warning::

    **កុំ** ប្រើវិធីសាស្ត្រផ្ទុកក្នុងពេលដំណើរការនេះដើម្បីផ្ទុកធនធានដែលជាផ្នែកមួយនៃ
    គម្រោងឡើយ ព្រោះវាមានប្រសិទ្ធភាពតិចជាង និងមិនអនុញ្ញាតឲ្យទទួលបានអត្ថប្រយោជន៍ពី
    មុខងារគ្រប់គ្រងធនធានរបស់ Godot (ដូចជាការប្តូរការបកប្រែ ឬ translation remaps)។ សូមមើល
    :ref:`doc_import_process` សម្រាប់ព័ត៌មានលម្អិត។

.. seealso::

    អ្នកអាចមើលពីរបៀបដែលការរក្សាទុក និងការផ្ទុកដំណើរការជាក់ស្តែងដោយប្រើ
    `គម្រោងគំរូ Run-time File Saving and Loading (Serialization) <https://github.com/godotengine/godot-demo-projects/blob/master/loading/runtime_save_load>`__។

ឯកសារអត្ថបទធម្មតា និងឯកសារប្រព័ន្ធគោលពីរ (Plain text and binary files)
--------------------------------------------------------------------------

ថ្នាក់ :ref:`class_FileAccess` របស់ Godot ផ្តល់ជូននូវវិធីសាស្ត្រដើម្បីចូលប្រើឯកសារនៅលើ
ប្រព័ន្ធឯកសារសម្រាប់ការអាន និងការសរសេរ៖

.. tabs::
 .. code-tab:: gdscript

    func save_file(content):
        var file = FileAccess.open("/path/to/file.txt", FileAccess.WRITE)
        file.store_string(content)

    func load_file():
        var file = FileAccess.open("/path/to/file.txt", FileAccess.READ)
        var content = file.get_as_text()
        return content

 .. code-tab:: csharp

    private void SaveFile(string content)
    {
        using var file = FileAccess.Open("/Path/To/File.txt", FileAccess.ModeFlags.Write);
        file.StoreString(content);
    }

    private string LoadFile()
    {
        using var file = FileAccess.Open("/Path/To/File.txt", FileAccess.ModeFlags.Read);
        string content = file.GetAsText();
        return content;
    }

ដើម្បីគ្រប់គ្រងទម្រង់ប្រព័ន្ធគោលពីរផ្ទាល់ខ្លួន (ដូចជាការផ្ទុកទម្រង់ឯកសារដែលមិនត្រូវបានគាំទ្រដោយ
Godot) ថ្នាក់ :ref:`class_FileAccess` ផ្តល់ជូននូវវិធីសាស្ត្រជាច្រើនដើម្បីអាន/សរសេរលេខគត់ (integers)
លេខទសភាគ (floats) ខ្សែអក្សរ (strings) និងច្រើនទៀត។ វិធីសាស្ត្រ FileAccess ទាំងនេះមានឈ្មោះដែលចាប់ផ្តើមដោយ
``get_`` និង ``store_``។

ប្រសិនបើអ្នកត្រូវការការគ្រប់គ្រងបន្ថែមលើការអានឯកសារប្រព័ន្ធគោលពីរ ឬត្រូវការអានស្ទ្រីមប្រព័ន្ធគោលពីរ
ដែលមិនមែនជាផ្នែកនៃឯកសារ ថ្នាក់ :ref:`class_PackedByteArray` ផ្តល់ជូន
វិធីសាស្ត្រជំនួយជាច្រើនដើម្បីឌីកូដ/អ៊ិនកូដស៊េរីនៃបៃទៅជាលេខគត់ លេខទសភាគ
ខ្សែអក្សរ និងច្រើនទៀត។ វិធីសាស្ត្រ PackedByteArray ទាំងនេះមានឈ្មោះដែលចាប់ផ្តើមដោយ
``decode_`` និង ``encode_``។ សូមមើលផងដែរ :ref:`doc_binary_serialization_api`។

.. _doc_runtime_file_loading_and_saving_images:

រូបភាព (Images)
----------------

វិធីសាស្ត្រស្ទាទិក :ref:`Image.load_from_file <class_Image_method_load_from_file>` របស់ Image
គ្រប់គ្រងអ្វីៗគ្រប់យ៉ាង ចាប់ពីការរកឃើញទម្រង់ដោយផ្អែកលើកន្ទុយឯកសារ រហូតដល់ការអាន
ឯកសារពីថាស។

ប្រសិនបើអ្នកត្រូវការការដោះស្រាយកំហុស ឬការគ្រប់គ្រងបន្ថែម (ដូចជាការផ្លាស់ប្តូរមាត្រដ្ឋានដែល SVG ត្រូវបាន
ផ្ទុក) សូមប្រើវិធីសាស្ត្រមួយក្នុងចំណោមវិធីសាស្ត្រខាងក្រោមអាស្រ័យលើទម្រង់ឯកសារ៖

- :ref:`Image.load_jpg_from_buffer <class_Image_method_load_jpg_from_buffer>`
- :ref:`Image.load_ktx_from_buffer <class_Image_method_load_ktx_from_buffer>`
- :ref:`Image.load_png_from_buffer <class_Image_method_load_png_from_buffer>`
- :ref:`Image.load_svg_from_buffer <class_Image_method_load_svg_from_buffer>`
  ឬ :ref:`Image.load_svg_from_string <class_Image_method_load_svg_from_string>`
- :ref:`Image.load_tga_from_buffer <class_Image_method_load_tga_from_buffer>`
- :ref:`Image.load_webp_from_buffer <class_Image_method_load_webp_from_buffer>`
- :ref:`Image.load_exr_from_buffer <class_Image_method_load_exr_from_buffer>`

ទម្រង់រូបភាពជាច្រើនក៏អាចត្រូវបានរក្សាទុកដោយ Godot ក្នុងពេលដំណើរការដោយប្រើវិធីសាស្ត្រ
ខាងក្រោម៖

- :ref:`Image.save_png <class_Image_method_save_png>`
  ឬ :ref:`Image.save_png_to_buffer <class_Image_method_save_png_to_buffer>`
- :ref:`Image.save_webp <class_Image_method_save_webp>`
  ឬ :ref:`Image.save_webp_to_buffer <class_Image_method_save_webp_to_buffer>`
- :ref:`Image.save_jpg <class_Image_method_save_jpg>`
  ឬ :ref:`Image.save_jpg_to_buffer <class_Image_method_save_jpg_to_buffer>`
- :ref:`Image.save_exr <class_Image_method_save_exr>`
  ឬ :ref:`Image.save_exr_to_buffer <class_Image_method_save_exr_to_buffer>`

វិធីសាស្ត្រដែលមានបច្ច័យ ``to_buffer`` រក្សាទុករូបភាពទៅក្នុង PackedByteArray
ជំនួសឲ្យប្រព័ន្ធឯកសារ។ នេះមានប្រយោជន៍ក្នុងការផ្ញើរូបភាពតាមបណ្តាញ ឬ
ចូលទៅក្នុងប័ណ្ណសារ ZIP ដោយមិនចាំបាច់សរសេរវានៅលើប្រព័ន្ធឯកសារ។ នេះអាច
បង្កើនប្រសិទ្ធភាពដោយកាត់បន្ថយការប្រើប្រាស់ I/O។

.. note::

    ប្រសិនបើបង្ហាញរូបភាពដែលបានផ្ទុកនៅលើផ្ទៃ 3D សូមប្រាកដថាត្រូវហៅ
    :ref:`Image.generate_mipmaps <class_Image_method_generate_mipmaps>`
    ដើម្បីកុំឲ្យវាយនភាពមើលទៅគ្រើម (grainy) នៅពេលមើលពីចម្ងាយ។
    នេះក៏មានប្រយោជន៍ផងដែរនៅក្នុង 2D នៅពេលធ្វើតាមការណែនាំអំពី
    :ref:`ការកាត់បន្ថយ aliasing នៅពេលបង្រួមទំហំ <doc_multiple_resolutions_reducing_aliasing_on_downsampling>`។

ឧទាហរណ៍នៃការផ្ទុករូបភាព និងការបង្ហាញវានៅក្នុង node :ref:`class_TextureRect`
(ដែលតម្រូវឲ្យបម្លែងទៅជា :ref:`class_ImageTexture`)៖

.. tabs::
 .. code-tab:: gdscript

    # Load an image of any format supported by Godot from the filesystem.
    var image = Image.load_from_file(path)
    # Optionally, generate mipmaps if displaying the texture on a 3D surface
    # so that the texture doesn't look grainy when viewed at a distance.
    #image.generate_mipmaps()
    $TextureRect.texture = ImageTexture.create_from_image(image)

    # Save the loaded Image to a PNG image.
    image.save_png("/path/to/file.png")

    # Save the converted ImageTexture to a PNG image.
    $TextureRect.texture.get_image().save_png("/path/to/file.png")

 .. code-tab:: csharp

    // Load an image of any format supported by Godot from the filesystem.
    var image = Image.LoadFromFile(path);
    // Optionally, generate mipmaps if displaying the texture on a 3D surface
    // so that the texture doesn't look grainy when viewed at a distance.
    // image.GenerateMipmaps();
    GetNode<TextureRect>("TextureRect").Texture = ImageTexture.CreateFromImage(image);

    // Save the loaded Image to a PNG image.
    image.SavePng("/Path/To/File.png");

    // Save the converted ImageTexture to a PNG image.
    GetNode<TextureRect>("TextureRect").Texture.GetImage().SavePng("/Path/To/File.png");

.. _doc_runtime_file_loading_and_saving_audio_video_files:

ឯកសារអូឌីយ៉ូ/វីដេអូ
--------------------

Godot គាំទ្រការផ្ទុកអូឌីយ៉ូ Ogg Vorbis, MP3, និង WAV ក្នុងពេលដំណើរការ។ សូមចំណាំថាមិនមែន *គ្រប់*
ឯកសារដែលមានកន្ទុយ ``.ogg`` សុទ្ធតែជាឯកសារ Ogg Vorbis នោះទេ។ ឯកសារខ្លះអាចជាវីដេអូ Ogg Theora
ឬមានផ្ទុកអូឌីយ៉ូ Opus នៅក្នុង container Ogg។ ឯកសារទាំងនេះនឹង **មិន**
ផ្ទុកបានត្រឹមត្រូវជាឯកសារអូឌីយ៉ូនៅក្នុង Godot ឡើយ។

ឧទាហរណ៍នៃការផ្ទុកឯកសារអូឌីយ៉ូ Ogg Vorbis នៅក្នុង node :ref:`class_AudioStreamPlayer`៖

.. tabs::
 .. code-tab:: gdscript

    $AudioStreamPlayer.stream = AudioStreamOggVorbis.load_from_file(path)

 .. code-tab:: csharp

    GetNode<AudioStreamPlayer>("AudioStreamPlayer").Stream = AudioStreamOggVorbis.LoadFromFile(path);

ឧទាហរណ៍នៃការផ្ទុកឯកសារវីដេអូ Ogg Theora នៅក្នុង node :ref:`class_VideoStreamPlayer`៖

.. tabs::
 .. code-tab:: gdscript

    var video_stream_theora = VideoStreamTheora.new()
    # File extension is ignored, so it is possible to load Ogg Theora videos
    # that have a `.ogg` extension this way.
    video_stream_theora.file = "/path/to/file.ogv"
    $VideoStreamPlayer.stream = video_stream_theora

    # VideoStreamPlayer's Autoplay property won't work if the stream is empty
    # before this property is set, so call `play()` after setting `stream`.
    $VideoStreamPlayer.play()

 .. code-tab:: csharp

    var videoStreamTheora = new VideoStreamTheora();
    // File extension is ignored, so it is possible to load Ogg Theora videos
    // that have a `.ogg` extension this way.
    videoStreamTheora.File = "/Path/To/File.ogv";
    GetNode<VideoStreamPlayer>("VideoStreamPlayer").Stream = videoStreamTheora;

    // VideoStreamPlayer's Autoplay property won't work if the stream is empty
    // before this property is set, so call `Play()` after setting `Stream`.
    GetNode<VideoStreamPlayer>("VideoStreamPlayer").Play();

.. _doc_runtime_file_loading_and_saving_3d_scenes:

ឈុតឆាក 3D (3D scenes)
----------------------

Godot មានការគាំទ្រលំដាប់ខ្ពស់សម្រាប់ glTF 2.0 ទាំងនៅក្នុងកម្មវិធីកែសម្រួល និងនៅក្នុង
គម្រោងដែលបាននាំចេញ។ ដោយប្រើ :ref:`class_gltfdocument` និង :ref:`class_gltfstate` រួមគ្នា
Godot អាចផ្ទុក និងរក្សាទុកឯកសារ glTF នៅក្នុងគម្រោងដែលបាននាំចេញ ទាំងជាទម្រង់អត្ថបទ
(``.gltf``) និងទម្រង់ប្រព័ន្ធគោលពីរ (``.glb``)។ ទម្រង់ប្រព័ន្ធគោលពីរគួរតែត្រូវបានជ្រើសរើសជាអាទិភាព
ព្រោះវាលឿនជាងក្នុងការសរសេរ និងមានទំហំតូចជាង ប៉ុន្តែទម្រង់អត្ថបទងាយស្រួលជាងក្នុងការស្វែងរកកំហុស (debug)។

ចាប់តាំងពី Godot 4.3 មក ឈុតឆាក FBX ក៏អាចត្រូវបានផ្ទុក (ប៉ុន្តែមិនអាចរក្សាទុកបានទេ) ក្នុងពេលដំណើរការដោយប្រើ
ថ្នាក់ :ref:`class_fbxdocument` និង :ref:`class_fbxstate`។ កូដដើម្បីធ្វើដូច្នេះ
គឺដូចគ្នានឹង glTF ដែរ ប៉ុន្តែអ្នកនឹងត្រូវជំនួសរាល់ពាក្យ
``GLTFDocument`` និង ``GLTFState`` ជាមួយ ``FBXDocument`` និង ``FBXState`` នៅក្នុង
កូដគំរូខាងក្រោម។

ឧទាហរណ៍នៃការផ្ទុកឈុតឆាក glTF និងបន្ថែម root node របស់វាទៅក្នុងឈុតឆាក៖

.. tabs::
 .. code-tab:: gdscript

    # Load an existing glTF scene.
    # GLTFState is used by GLTFDocument to store the loaded scene's state.
    # GLTFDocument is the class that handles actually loading glTF data into a Godot node tree,
    # which means it supports glTF features such as lights and cameras.
    var gltf_document_load = GLTFDocument.new()
    var gltf_state_load = GLTFState.new()
    var error = gltf_document_load.append_from_file("/path/to/file.gltf", gltf_state_load)
    if error == OK:
        var gltf_scene_root_node = gltf_document_load.generate_scene(gltf_state_load)
        add_child(gltf_scene_root_node)
    else:
        show_error("Couldn't load glTF scene (error code: %s)." % error_string(error))

    # Save a new glTF scene.
    var gltf_document_save := GLTFDocument.new()
    var gltf_state_save := GLTFState.new()
    gltf_document_save.append_from_scene(gltf_scene_root_node, gltf_state_save)
    # The file extension in the output `path` (`.gltf` or `.glb`) determines
    # whether the output uses text or binary format.
    # `GLTFDocument.generate_buffer()` is also available for saving to memory.
    gltf_document_save.write_to_filesystem(gltf_state_save, path)

 .. code-tab:: csharp

    // Load an existing glTF scene.
    // GLTFState is used by GLTFDocument to store the loaded scene's state.
    // GLTFDocument is the class that handles actually loading glTF data into a Godot node tree,
    // which means it supports glTF features such as lights and cameras.
    var gltfDocumentLoad = new GltfDocument();
    var gltfStateLoad = new GltfState();
    var error = gltfDocumentLoad.AppendFromFile("/Path/To/File.gltf", gltfStateLoad);
    if (error == Error.Ok)
    {
        var gltfSceneRootNode = gltfDocumentLoad.GenerateScene(gltfStateLoad);
        AddChild(gltfSceneRootNode);
    }
    else
    {
        GD.PrintErr($"Couldn't load glTF scene (error code: {error}).");
    }

    // Save a new glTF scene.
    var gltfDocumentSave = new GltfDocument();
    var gltfStateSave = new GltfState();
    gltfDocumentSave.AppendFromScene(gltfSceneRootNode, gltfStateSave);
    // The file extension in the output `path` (`.gltf` or `.glb`) determines
    // whether the output uses text or binary format.
    // `GltfDocument.GenerateBuffer()` is also available for saving to memory.
    gltfDocumentSave.WriteToFilesystem(gltfStateSave, path);

.. note::

    នៅពេលផ្ទុកឈុតឆាក glTF *ផ្លូវមូលដ្ឋាន (base path)* ត្រូវតែត្រូវបានកំណត់ ដើម្បីឲ្យធនធានខាងក្រៅ
    ដូចជាវាយនភាពអាចត្រូវបានផ្ទុកយ៉ាងត្រឹមត្រូវ។ នៅពេលផ្ទុកពីឯកសារ ផ្លូវមូលដ្ឋាន
    ត្រូវបានកំណត់ដោយស្វ័យប្រវត្តិទៅថតដែលមានឯកសារនោះ។ នៅពេល
    ផ្ទុកពី buffer ផ្លូវមូលដ្ឋាននេះត្រូវតែកំណត់ដោយដៃ ព្រោះគ្មានវិធីណា
    សម្រាប់ Godot ក្នុងការទស្សន៍ទាយផ្លូវនេះឡើយ។

    ដើម្បីកំណត់ផ្លូវមូលដ្ឋាន សូមកំណត់
    :ref:`GLTFState.base_path <class_GLTFState_property_base_path>` នៅលើ
    instance GLTFState របស់អ្នក *មុនពេល* ហៅ
    :ref:`GLTFDocument.append_from_buffer <class_GLTFDocument_method_append_from_buffer>`
    ឬ :ref:`GLTFDocument.append_from_file <class_GLTFDocument_method_append_from_file>`។

.. _doc_runtime_file_loading_and_saving_fonts:

ពុម្ពអក្សរ (Fonts)
------------------

:ref:`FontFile.load_dynamic_font <class_FontFile_method_load_bitmap_font>` គាំទ្រទម្រង់ឯកសារ
ពុម្ពអក្សរដូចខាងក្រោម៖ TTF, OTF, WOFF, WOFF2, PFB, PFM

ម្យ៉ាងវិញទៀត :ref:`FontFile.load_bitmap_font <class_FontFile_method_load_bitmap_font>` គាំទ្រ
ទម្រង់ `BMFont <https://www.angelcode.com/products/bmfont/>`__ (``.fnt`` ឬ ``.font``)។

បន្ថែមពីនេះ វាអាចផ្ទុកពុម្ពអក្សរណាមួយដែលបានដំឡើងនៅលើប្រព័ន្ធដោយប្រើ
ការគាំទ្ររបស់ Godot សម្រាប់ :ref:`doc_using_fonts_system_fonts`។

ឧទាហរណ៍នៃការផ្ទុកឯកសារពុម្ពអក្សរដោយស្វ័យប្រវត្តិយោងតាមកន្ទុយឯកសាររបស់វា
បន្ទាប់មកបន្ថែមវាជា theme override ទៅកាន់ node :ref:`class_Label`៖

.. tabs::
 .. code-tab:: gdscript

    var path = "/path/to/font.ttf"
    var path_lower = path.to_lower()
    var font_file = FontFile.new()
    if (
            path_lower.ends_with(".ttf")
            or path_lower.ends_with(".otf")
            or path_lower.ends_with(".woff")
            or path_lower.ends_with(".woff2")
            or path_lower.ends_with(".pfb")
            or path_lower.ends_with(".pfm")
    ):
        font_file.load_dynamic_font(path)
    elif path_lower.ends_with(".fnt") or path_lower.ends_with(".font"):
        font_file.load_bitmap_font(path)
    else:
        push_error("Invalid font file format.")

    if not font_file.data.is_empty():
        # If font was loaded successfully, add it as a theme override.
        $Label.add_theme_font_override("font", font_file)

 .. code-tab:: csharp

    string path = "/Path/To/Font.ttf";
    var fontFile = new FontFile();

    if (
        path.EndsWith(".ttf", StringComparison.OrdinalIgnoreCase)
        || path.EndsWith(".otf", StringComparison.OrdinalIgnoreCase)
        || path.EndsWith(".woff", StringComparison.OrdinalIgnoreCase)
        || path.EndsWith(".woff2", StringComparison.OrdinalIgnoreCase)
        || path.EndsWith(".pfb", StringComparison.OrdinalIgnoreCase)
        || path.EndsWith(".pfm", StringComparison.OrdinalIgnoreCase)
    )
    {
        fontFile.LoadDynamicFont(path);
    }
    else if (path.EndsWith(".fnt", StringComparison.OrdinalIgnoreCase) || path.EndsWith(".font", StringComparison.OrdinalIgnoreCase))
    {
        fontFile.LoadBitmapFont(path);
    }
    else
    {
        GD.PrintErr("Invalid font file format.");
    }

    if (!fontFile.Data.IsEmpty())
    {
        // If font was loaded successfully, add it as a theme override.
        GetNode<Label>("Label").AddThemeFontOverride("font", fontFile);
    }

ប័ណ្ណសារ ZIP (ZIP archives)
---------------------------

Godot គាំទ្រការអាន និងការសរសេរប័ណ្ណសារ ZIP ដោយប្រើថ្នាក់ :ref:`class_zipreader`
និង :ref:`class_zippacker`។ វាគាំទ្រឯកសារ ZIP ណាមួយ រួមទាំងឯកសារ
ដែលបង្កើតដោយមុខងារ "Export PCK/ZIP" របស់ Godot (ទោះបីជាឯកសារទាំងនេះនឹងមានផ្ទុក
ធនធាន Godot ដែលបាននាំចូល ជាជាងឯកសារគម្រោងដើមក៏ដោយ)។

.. note::

    ប្រើ :ref:`ProjectSettings.load_resource_pack <class_ProjectSettings_method_load_resource_pack>`
    ដើម្បីផ្ទុកឯកសារ PCK ឬ ZIP ដែលបាននាំចេញដោយ Godot ជា
    :ref:`កញ្ចប់ទិន្នន័យបន្ថែម <doc_exporting_pcks>`។ វិធីសាស្ត្រនោះត្រូវបានណែនាំជាអាទិភាព
    សម្រាប់ DLCs ព្រោះវាធ្វើឲ្យអន្តរកម្មជាមួយកញ្ចប់ទិន្នន័យបន្ថែមមានភាពរលូន (ប្រព័ន្ធឯកសារនិម្មិត)។

ការគាំទ្រប័ណ្ណសារ ZIP នេះអាចត្រូវបានរួមបញ្ចូលជាមួយការផ្ទុករូបភាព ឈុតឆាក 3D និងអូឌីយ៉ូក្នុងពេលដំណើរការ
ដើម្បីផ្តល់នូវបទពិសោធន៍ modding ដ៏រលូន ដោយមិនតម្រូវឲ្យអ្នកប្រើប្រាស់ឆ្លងកាត់
កម្មវិធីកែសម្រួល Godot ដើម្បីបង្កើតឯកសារ PCK/ZIP ឡើយ។

ឧទាហរណ៍ដែលរាយបញ្ជីឯកសារនៅក្នុងប័ណ្ណសារ ZIP នៅក្នុង node :ref:`class_ItemList`
បន្ទាប់មកសរសេរមាតិកាដែលអានពីវាទៅក្នុងប័ណ្ណសារ ZIP ថ្មី (ជាមូលដ្ឋានគឺការចម្លងប័ណ្ណសារ)៖

.. tabs::
 .. code-tab:: gdscript

    # Load an existing ZIP archive.
    var zip_reader = ZIPReader.new()
    zip_reader.open(path)
    var files = zip_reader.get_files()
    # The list of files isn't sorted by default. Sort it for more consistent processing.
    files.sort()
    for file in files:
        $ItemList.add_item(file, null)
        # Make folders disabled in the list.
        $ItemList.set_item_disabled(-1, file.ends_with("/"))

    # Save a new ZIP archive.
    var zip_packer = ZIPPacker.new()
    var error = zip_packer.open(path)
    if error != OK:
        push_error("Couldn't open path for saving ZIP archive (error code: %s)." % error_string(error))
        return

    # Reuse the above ZIPReader instance to read files from an existing ZIP archive.
    for file in zip_reader.get_files():
        zip_packer.start_file(file)
        zip_packer.write_file(zip_reader.read_file(file))
        zip_packer.close_file()

    zip_packer.close()

 .. code-tab:: csharp

    // Load an existing ZIP archive.
    var zipReader = new ZipReader();
    zipReader.Open(path);
    string[] files = zipReader.GetFiles();
    // The list of files isn't sorted by default. Sort it for more consistent processing.
    Array.Sort(files);
    foreach (string file in files)
    {
        GetNode<ItemList>("ItemList").AddItem(file);
        // Make folders disabled in the list.
        GetNode<ItemList>("ItemList").SetItemDisabled(-1, file.EndsWith('/'));
    }

    // Save a new ZIP archive.
    var zipPacker = new ZipPacker();
    var error = zipPacker.Open(path);
    if (error != Error.Ok)
    {
        GD.PrintErr($"Couldn't open path for saving ZIP archive (error code: {error}).");
        return;
    }

    // Reuse the above ZIPReader instance to read files from an existing ZIP archive.
    foreach (string file in zipReader.GetFiles())
    {
        zipPacker.StartFile(file);
        zipPacker.WriteFile(zipReader.ReadFile(file));
        zipPacker.CloseFile();
    }

    zipPacker.Close();
