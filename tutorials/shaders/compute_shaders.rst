.. _doc_compute_shaders:

ការប្រើប្រាស់ compute shaders
=============================

មេរៀននេះនឹងណែនាំអ្នកអំពីដំណើរការបង្កើត compute shader ដ៏សាមញ្ញបំផុតមួយ។ ប៉ុន្តែជាដំបូង សូមស្វែងយល់បន្តិចអំពី compute shaders និងរបៀបដែលពួកវាដំណើរការជាមួយ Godot។

.. note::

   មេរៀននេះសន្មត់ថាអ្នកធ្លាប់ស្គាល់ shaders ជាទូទៅរួចហើយ។ ប្រសិនបើអ្នកថ្មីស្រឡាងជាមួយ shaders សូមអាន :ref:`doc_introduction_to_shaders` និង :ref:`shader ដំបូងរបស់អ្នក <toc-your-first-shader>` មុនពេលបន្តមេរៀននេះ។

compute shader គឺជាប្រភេទកម្មវិធី shader ពិសេសមួយដែលផ្តោតលើការសរសេរកម្មវិធីទូទៅ (general purpose programming)។ ម្យ៉ាងវិញទៀត ពួកវាមានភាពបត់បែនជាង vertex shaders និង fragment shaders ព្រោះពួកវាមិនមានគោលបំណងថេរទេ (ពោលគឺការបំប្លែង vertices ឬការសរសេរពណ៌ទៅកាន់រូបភាព)។ មិនដូច fragment shaders និង vertex shaders ទេ compute shaders មានដំណើរការតិចតួចណាស់នៅពីក្រោយឆាក។ កូដដែលអ្នកសរសេរគឺជាអ្វីដែល GPU ដំណើរការ ដោយគ្មានអ្វីច្រើនទៀតឡើយ។ នេះអាចធ្វើឱ្យពួកវាក្លាយជាឧបករណ៍ដ៏មានប្រយោជន៍បំផុតដើម្បីផ្ទេរការគណនាធ្ងន់ៗទៅកាន់ GPU។

ឥឡូវនេះចូរយើងចាប់ផ្តើមដោយបង្កើត compute shader ខ្លីមួយ។

ជាដំបូង នៅក្នុងកម្មវិធីកែសម្រួលអត្ថបទ **ខាងក្រៅ** (external text editor) ដែលអ្នកចូលចិត្ត សូមបង្កើតឯកសារថ្មីមួយដែលមានឈ្មោះថា ``compute_example.glsl`` នៅក្នុងថតគម្រោងរបស់អ្នក។ នៅពេលអ្នកសរសេរ compute shaders នៅក្នុង Godot អ្នកសរសេរពួកវានៅក្នុង GLSL ដោយផ្ទាល់។ ភាសា shader របស់ Godot គឺផ្អែកលើ GLSL។ ប្រសិនបើអ្នកស៊ាំនឹង shaders ធម្មតានៅក្នុង Godot នោះវាក្យសម្ព័ន្ធខាងក្រោមនឹងមើលទៅដូចជាធ្លាប់ស្គាល់។

.. note::

   Compute shaders អាចត្រូវបានប្រើតែពី RenderingDevice-based renderers ប៉ុណ្ណោះ (Forward+ ឬ Mobile renderer)។ ដើម្បីអនុវត្តតាមមេរៀននេះ សូមប្រាកដថាអ្នកកំពុងប្រើ Forward+ ឬ Mobile renderer។ ការកំណត់សម្រាប់រឿងនេះស្ថិតនៅជ្រុងខាងលើខាងស្តាំនៃ editor។

   សូមកត់សម្គាល់ថាការគាំទ្រ compute shader ជាទូទៅមានកម្រិតខ្សោយនៅលើឧបករណ៍ចល័ត (ដោយសារបញ្ហា driver) ទោះបីជាពួកវាត្រូវបានគាំទ្រតាមបច្ចេកទេសក៏ដោយ។

ចូរយើងមើលកូដ compute shader នេះ៖

.. code-block:: glsl

    #[compute]
    #version 450

    // Invocations in the (x, y, z) dimension
    layout(local_size_x = 2, local_size_y = 1, local_size_z = 1) in;

    // A binding to the buffer we create in our script
    layout(set = 0, binding = 0, std430) restrict buffer MyDataBuffer {
        float data[];
    }
    my_data_buffer;

    // The code we want to execute in each invocation
    void main() {
        // gl_GlobalInvocationID.x uniquely identifies this invocation across all work groups
        my_data_buffer.data[gl_GlobalInvocationID.x] *= 2.0;
    }

កូដនេះយក array នៃ floats គុណធាតុនីមួយៗនឹង 2 ហើយរក្សាទុកលទ្ធផលត្រឡប់ទៅក្នុង buffer array វិញ។ ឥឡូវនេះចូរយើងពិនិត្យមើលវាមួយបន្ទាត់ម្តងៗ។

.. code-block:: glsl

    #[compute]
    #version 450

បន្ទាត់ទាំងពីរនេះប្រាប់ពីរឿងពីរយ៉ាង៖

 1. កូដខាងក្រោមគឺជា compute shader។ នេះគឺជា hint ជាក់លាក់របស់ Godot ដែលចាំបាច់សម្រាប់ editor ដើម្បីនាំចូលឯកសារ shader បានត្រឹមត្រូវ។
 2. កូដកំពុងប្រើ GLSL កំណែ 450។

អ្នកមិនគួរត្រូវការផ្លាស់ប្តូរបន្ទាត់ទាំងពីរនេះសម្រាប់ compute shaders ផ្ទាល់ខ្លួនរបស់អ្នកឡើយ។

.. code-block:: glsl

    // Invocations in the (x, y, z) dimension
    layout(local_size_x = 2, local_size_y = 1, local_size_z = 1) in;

បន្ទាប់មក យើងប្រាប់ពីចំនួន invocations ដែលត្រូវប្រើនៅក្នុង workgroup នីមួយៗ។ Invocations គឺជា instances នៃ shader ដែលកំពុងដំណើរការនៅក្នុង workgroup ដូចគ្នា។ នៅពេលយើងចាប់ផ្តើម compute shader ពី CPU យើងប្រាប់វាថាតើត្រូវដំណើរការ workgroups ចំនួនប៉ុន្មាន។ Workgroups ដំណើរការស្របគ្នា។ ខណៈពេលកំពុងដំណើរការ workgroup មួយ អ្នកមិនអាចចូលប្រើព័ត៌មាននៅក្នុង workgroup ផ្សេងទៀតបានទេ។ ទោះជាយ៉ាងណាក៏ដោយ invocations នៅក្នុង workgroup ដូចគ្នាអាចមានការចូលប្រើមានកំណត់ទៅកាន់ invocations ផ្សេងទៀត។

គិតអំពី workgroups និង invocations ដូចជារង្វិលជុំ ``for`` ត្រួតគ្នាដ៏ធំមួយ។

.. code-block:: glsl

    for (int x = 0; x < workgroup_size_x; x++) {
      for (int y = 0; y < workgroup_size_y; y++) {
         for (int z = 0; z < workgroup_size_z; z++) {
            // Each workgroup runs independently and in parallel.
            for (int local_x = 0; local_x < invocation_size_x; local_x++) {
               for (int local_y = 0; local_y < invocation_size_y; local_y++) {
                  for (int local_z = 0; local_z < invocation_size_z; local_z++) {
                     // Compute shader runs here.
                  }
               }
            }
         }
      }
    }


Workgroups និង invocations គឺជាប្រធានបទកម្រិតខ្ពស់។ សម្រាប់ពេលនេះ សូមចងចាំថាយើងនឹងដំណើរការ invocations ចំនួនពីរក្នុងមួយ workgroup។

.. code-block:: glsl

    // A binding to the buffer we create in our script
    layout(set = 0, binding = 0, std430) restrict buffer MyDataBuffer {
        float data[];
    }
    my_data_buffer;

នៅទីនេះយើងផ្តល់ព័ត៌មានអំពីអង្គចងចាំ (memory) ដែល compute shader នឹងអាចចូលប្រើបាន។ លក្ខណៈសម្បត្តិ ``layout`` អនុញ្ញាតឱ្យយើងប្រាប់ shader ពីកន្លែងដែលត្រូវរកមើល buffer យើងនឹងត្រូវផ្គូផ្គងទីតាំង ``set`` និង ``binding`` ទាំងនេះពីផ្នែក CPU នៅពេលក្រោយ។

ពាក្យគន្លឹះ ``restrict`` ប្រាប់ shader ថា buffer នេះនឹងត្រូវបានចូលប្រើពីកន្លែងតែមួយប៉ុណ្ណោះនៅក្នុង shader នេះ។ ម្យ៉ាងវិញទៀត យើងនឹងមិន bind buffer នេះនៅក្នុង index ``set`` ឬ ``binding`` ផ្សេងទៀតទេ។ នេះមានសារៈសំខាន់ព្រោះវាអនុញ្ញាតឱ្យ shader compiler ធ្វើឱ្យកូដ shader កាន់តែប្រសើរឡើង (optimize)។ តែងតែប្រើ ``restrict`` នៅពេលដែលអ្នកអាចធ្វើបាន។

នេះគឺជា buffer ដែល *មិនមានទំហំកំណត់* (unsized) ដែលមានន័យថាវាអាចមានទំហំប៉ុន្មានក៏បាន។ ដូច្នេះយើងត្រូវប្រុងប្រយ័ត្នកុំអានពី index ដែលធំជាងទំហំនៃ buffer។

.. code-block:: glsl

    // The code we want to execute in each invocation
    void main() {
        // gl_GlobalInvocationID.x uniquely identifies this invocation across all work groups
        my_data_buffer.data[gl_GlobalInvocationID.x] *= 2.0;
    }

ជាចុងក្រោយ យើងសរសេរអនុគមន៍ ``main`` ដែលជាកន្លែងតក្កវិជ្ជាទាំងអស់កើតឡើង។ យើងចូលប្រើទីតាំងមួយនៅក្នុង storage buffer ដោយប្រើអថេរភ្ជាប់មកជាមួយ ``gl_GlobalInvocationID``។ ``gl_GlobalInvocationID`` ផ្តល់ឱ្យអ្នកនូវ ID ពិសេសសកលសម្រាប់ invocation បច្ចុប្បន្ន។

ដើម្បីបន្ត សូមសរសេរកូដខាងលើទៅក្នុងឯកសារ ``compute_example.glsl`` ដែលអ្នកទើបតែបង្កើត។

បង្កើត RenderingDevice មូលដ្ឋាន (local)
---------------------------------------

ដើម្បីធ្វើអន្តរកម្មជាមួយ និងដំណើរការ compute shader យើងត្រូវការស្គ្រីបមួយ។ បង្កើតស្គ្រីបថ្មីមួយជាភាសាដែលអ្នកចូលចិត្ត ហើយភ្ជាប់វាទៅនឹង Node ណាមួយនៅក្នុងឈុតឆាករបស់អ្នក។

ឥឡូវនេះដើម្បីដំណើរការ shader របស់យើង យើងត្រូវការ :ref:`class_RenderingDevice` មូលដ្ឋានមួយ ដែលអាចបង្កើតបានដោយប្រើ :ref:`class_RenderingServer`៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Create a local rendering device.
    var rd := RenderingServer.create_local_rendering_device()

 .. code-tab:: csharp

    // Create a local rendering device.
    var rd = RenderingServer.CreateLocalRenderingDevice();

បន្ទាប់ពីនោះ យើងអាចផ្ទុកឯកសារ shader ដែលទើបបង្កើតថ្មី ``compute_example.glsl`` ហើយបង្កើតកំណែ precompiled របស់វាដោយប្រើកូដនេះ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Load GLSL shader
    var shader_file := load("res://compute_example.glsl")
    var shader_spirv: RDShaderSPIRV = shader_file.get_spirv()
    var shader := rd.shader_create_from_spirv(shader_spirv)

 .. code-tab:: csharp

    // Load GLSL shader
    var shaderFile = GD.Load<RDShaderFile>("res://compute_example.glsl");
    var shaderBytecode = shaderFile.GetSpirV();
    var shader = rd.ShaderCreateFromSpirV(shaderBytecode);

.. warning::

    Local RenderingDevices មិនអាច debug ដោយប្រើឧបករណ៍ដូចជា `RenderDoc <https://renderdoc.org/>`__ បានទេ។

ផ្តល់ទិន្នន័យ input
--------------------

ដូចដែលអ្នកប្រហែលជានៅចាំ យើងចង់បញ្ជូន input array ទៅកាន់ shader របស់យើង គុណធាតុនីមួយៗនឹង 2 ហើយទទួលបានលទ្ធផល។

យើងត្រូវបង្កើត buffer មួយដើម្បីបញ្ជូនតម្លៃទៅកាន់ compute shader។ យើងកំពុងដោះស្រាយជាមួយ array នៃ floats ដូច្នេះយើងនឹងប្រើ storage buffer សម្រាប់ឧទាហរណ៍នេះ។ storage buffer យក array នៃ bytes ហើយអនុញ្ញាតឱ្យ CPU ផ្ទេរទិន្នន័យទៅ និងមកពី GPU។

ដូច្នេះចូរយើងចាប់ផ្តើម array នៃ floats ហើយបង្កើត storage buffer៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Prepare our data. We use floats in the shader, so we need 32 bit.
    var input := PackedFloat32Array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    var input_bytes := input.to_byte_array()

    # Create a storage buffer that can hold our float values.
    # Each float has 4 bytes (32 bit) so 10 x 4 = 40 bytes
    var buffer := rd.storage_buffer_create(input_bytes.size(), input_bytes)

 .. code-tab:: csharp

    // Prepare our data. We use floats in the shader, so we need 32 bit.
    float[] input = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
    var inputBytes = new byte[input.Length * sizeof(float)];
    Buffer.BlockCopy(input, 0, inputBytes, 0, inputBytes.Length);

    // Create a storage buffer that can hold our float values.
    // Each float has 4 bytes (32 bit) so 10 x 4 = 40 bytes
    var buffer = rd.StorageBufferCreate((uint)inputBytes.Length, inputBytes);

ជាមួយនឹង buffer នៅនឹងកន្លែង យើងត្រូវប្រាប់ rendering device ឱ្យប្រើ buffer នេះ។ ដើម្បីធ្វើដូច្នេះ យើងនឹងត្រូវបង្កើត uniform (ដូចនៅក្នុង shaders ធម្មតា) ហើយភ្ជាប់វាទៅ uniform set ដែលយើងអាចបញ្ជូនទៅកាន់ shader របស់យើងនៅពេលក្រោយ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Create a uniform to assign the buffer to the rendering device
    var uniform := RDUniform.new()
    uniform.uniform_type = RenderingDevice.UNIFORM_TYPE_STORAGE_BUFFER
    uniform.binding = 0 # this needs to match the "binding" in our shader file
    uniform.add_id(buffer)
    var uniform_set := rd.uniform_set_create([uniform], shader, 0) # the last parameter (the 0) needs to match the "set" in our shader file

 .. code-tab:: csharp

    // Create a uniform to assign the buffer to the rendering device
    var uniform = new RDUniform
    {
        UniformType = RenderingDevice.UniformType.StorageBuffer,
        Binding = 0
    };
    uniform.AddId(buffer);
    var uniformSet = rd.UniformSetCreate([uniform], shader, 0);


ការកំណត់ compute pipeline
---------------------------

ជំហានបន្ទាប់គឺបង្កើតសំណុំនៃពាក្យបញ្ជាដែល GPU របស់យើងអាចដំណើរការបាន។ យើងត្រូវការ pipeline និង compute list សម្រាប់រឿងនោះ។

ជំហានដែលយើងត្រូវធ្វើដើម្បីគណនាលទ្ធផលរបស់យើងគឺ៖

1. បង្កើត pipeline ថ្មី។
2. ចាប់ផ្តើមបញ្ជីពាក្យបញ្ជាសម្រាប់ GPU របស់យើងដំណើរការ។
3. ភ្ជាប់ compute list របស់យើងទៅនឹង pipeline របស់យើង
4. ភ្ជាប់ buffer uniform របស់យើងទៅនឹង pipeline របស់យើង
5. បញ្ជាក់ថាតើត្រូវប្រើ workgroups ចំនួនប៉ុន្មាន
6. បញ្ចប់បញ្ជីពាក្យបញ្ជា

.. tabs::
 .. code-tab:: gdscript GDScript

    # Create a compute pipeline
    var pipeline := rd.compute_pipeline_create(shader)
    var compute_list := rd.compute_list_begin()
    rd.compute_list_bind_compute_pipeline(compute_list, pipeline)
    rd.compute_list_bind_uniform_set(compute_list, uniform_set, 0)
    rd.compute_list_dispatch(compute_list, 5, 1, 1)
    rd.compute_list_end()

 .. code-tab:: csharp

    // Create a compute pipeline
    var pipeline = rd.ComputePipelineCreate(shader);
    var computeList = rd.ComputeListBegin();
    rd.ComputeListBindComputePipeline(computeList, pipeline);
    rd.ComputeListBindUniformSet(computeList, uniformSet, 0);
    rd.ComputeListDispatch(computeList, xGroups: 5, yGroups: 1, zGroups: 1);
    rd.ComputeListEnd();

សូមកត់សម្គាល់ថាយើងកំពុងបញ្ជូន compute shader ជាមួយ 5 work groups នៅក្នុងអ័ក្ស X និងមួយនៅក្នុងអ័ក្សផ្សេងទៀត។ ដោយសារយើងមាន 2 local invocations នៅក្នុងអ័ក្ស X (បានបញ្ជាក់នៅក្នុង shader របស់យើង) compute shader invocations ចំនួន 10 នឹងត្រូវបានចាប់ផ្តើមសរុប។ ប្រសិនបើអ្នកអាន ឬសរសេរទៅកាន់ indices នៅខាងក្រៅជួរនៃ buffer របស់អ្នក អ្នកអាចចូលប្រើអង្គចងចាំនៅខាងក្រៅការគ្រប់គ្រងនៃ shader របស់អ្នក ឬផ្នែកនៃអថេរផ្សេងទៀត ដែលអាចបង្កបញ្ហានៅលើ hardware មួយចំនួន។

ដំណើរការ compute shader
------------------------

បន្ទាប់ពីរឿងទាំងអស់នេះ យើងជិតរួចរាល់ហើយ ប៉ុន្តែយើងនៅតែត្រូវដំណើរការ pipeline របស់យើង។ រហូតមកដល់ពេលនេះ យើងគ្រាន់តែបានកត់ត្រាអ្វីដែលយើងចង់ឱ្យ GPU ធ្វើប៉ុណ្ណោះ; យើងមិនទាន់បានដំណើរការកម្មវិធី shader ពិតប្រាកដនៅឡើយទេ។

ដើម្បីដំណើរការ compute shader របស់យើង យើងត្រូវបញ្ជូន pipeline ទៅ GPU ហើយរង់ចាំការដំណើរការបញ្ចប់៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # Submit to GPU and wait for sync
    rd.submit()
    rd.sync()

 .. code-tab:: csharp

    // Submit to GPU and wait for sync
    rd.Submit();
    rd.Sync();

តាមឧត្តមគតិ អ្នកមិនគួរហៅ ``sync()`` ដើម្បីធ្វើសមកាលកម្ម RenderingDevice ភ្លាមៗនោះទេ ព្រោះវានឹងធ្វើឱ្យ CPU រង់ចាំ GPU បញ្ចប់ការងារ។ នៅក្នុងឧទាហរណ៍របស់យើង យើងធ្វើសមកាលកម្មភ្លាមៗ ព្រោះយើងចង់ឱ្យទិន្នន័យរបស់យើងអាចអានបានភ្លាមៗ។ ជាទូទៅ អ្នកនឹងចង់រង់ចាំ *យ៉ាងហោចណាស់* 2 ឬ 3 frames មុនពេលធ្វើសមកាលកម្ម ដើម្បីឱ្យ GPU អាចដំណើរការស្របគ្នាជាមួយ CPU។

.. warning::

    ការគណនារយៈពេលយូរអាចធ្វើឱ្យ drivers ក្រាហ្វិករបស់ Windows "crash" ដោយសារ :abbr:`TDR (Timeout Detection and Recovery)` ត្រូវបានកេះដោយ Windows។ នេះគឺជាយន្តការដែលចាប់ផ្តើម graphics driver ឡើងវិញបន្ទាប់ពីរយៈពេលជាក់លាក់មួយបានកន្លងផុតទៅដោយគ្មានសកម្មភាពណាមួយពី graphics driver (ជាធម្មតា 5 ទៅ 10 វិនាទី)។

    អាស្រ័យលើរយៈពេលដែល compute shader របស់អ្នកចំណាយដើម្បីដំណើរការ អ្នកប្រហែលជាត្រូវបំបែកវាជា dispatches ច្រើន ដើម្បីកាត់បន្ថយពេលវេលាដែល dispatch នីមួយៗចំណាយ និងកាត់បន្ថយឱកាសនៃការកេះ TDR។ ដោយសារ TDR អាស្រ័យលើពេលវេលា GPUs ដែលយឺតជាងអាចងាយនឹងជួប TDRs ជាងនៅពេលដំណើរការ compute shader ដែលបានផ្តល់ឱ្យ បើប្រៀបធៀបទៅនឹង GPU ដែលលឿនជាង។

ការទាញយកលទ្ធផល
----------------

អ្នកប្រហែលជាបានកត់សម្គាល់ឃើញថានៅក្នុងឧទាហរណ៍ shader យើងបានកែប្រែខ្លឹមសារនៃ storage buffer។ ម្យ៉ាងវិញទៀត shader បានអានពី array របស់យើង ហើយរក្សាទុកទិន្នន័យនៅក្នុង array ដដែលម្តងទៀត ដូច្នេះលទ្ធផលរបស់យើងនៅទីនោះរួចហើយ។ ចូរយើងទាញយកទិន្នន័យ ហើយបោះពុម្ពលទ្ធផលទៅកាន់ console របស់យើង។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Read back the data from the buffer
    var output_bytes := rd.buffer_get_data(buffer)
    var output := output_bytes.to_float32_array()
    print("Input: ", input)
    print("Output: ", output)

 .. code-tab:: csharp

    // Read back the data from the buffers
    var outputBytes = rd.BufferGetData(buffer);
    var output = new float[input.Length];
    Buffer.BlockCopy(outputBytes, 0, output, 0, outputBytes.Length);
    GD.Print("Input: ", string.Join(", ", input));
    GD.Print("Output: ", string.Join(", ", output));

ការរំដោះអង្គចងចាំ (Freeing memory)
----------------------------------

អថេរ ``buffer``, ``pipeline``, និង ``uniform_set`` ដែលយើងបានប្រើ គឺជានីមួយៗជា :ref:`class_RID`។ ដោយសារ RenderingDevice ត្រូវបានបង្កើតឡើងដើម្បីជា API កម្រិតទាបជាង RIDs មិនត្រូវបានរំដោះដោយស្វ័យប្រវត្តិទេ។ នេះមានន័យថានៅពេលដែលអ្នកប្រើ ``buffer`` ឬ RID ផ្សេងទៀតរួចរាល់ អ្នកត្រូវទទួលខុសត្រូវក្នុងការរំដោះអង្គចងចាំរបស់វាដោយដៃ ដោយប្រើវិធីសាស្ត្រ :ref:`free_rid()<class_RenderingDevice_method_free_rid>` របស់ RenderingDevice។

ជាមួយនោះ អ្នកមានអ្វីៗគ្រប់យ៉ាងដែលអ្នកត្រូវការដើម្បីចាប់ផ្តើមធ្វើការជាមួយ compute shaders។

.. seealso::

   ឃ្លាំងគម្រោងបង្ហាញមាន `Compute Shader Heightmap demo <https://github.com/godotengine/godot-demo-projects/tree/master/compute/heightmap>`__។ គម្រោងនេះធ្វើការបង្កើតរូបភាព heightmap នៅលើ CPU និង GPU ដាច់ដោយឡែកពីគ្នា ដែលអនុញ្ញាតឱ្យអ្នកប្រៀបធៀបពីរបៀបដែលក្បួនដោះស្រាយស្រដៀងគ្នាអាចត្រូវបានអនុវត្តតាមពីរវិធីផ្សេងគ្នា (ជាមួយនឹងការអនុវត្តនៅលើ GPU លឿនជាងនៅក្នុងករណីភាគច្រើន)។
