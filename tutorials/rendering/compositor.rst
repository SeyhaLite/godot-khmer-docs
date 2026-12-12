.. _doc_compositor:

Compositor
==========

Compositor គឺជាមុខងារថ្មីមួយនៅក្នុង Godot 4 ដែលអនុញ្ញាតឱ្យគ្រប់គ្រងលើ rendering pipeline នៅពេលបង្ហាញមាតិការបស់ :ref:`Viewport <class_Viewport>`។

វាអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធនៅលើ node :ref:`WorldEnvironment <class_WorldEnvironment>` ដែលវាអនុវត្តចំពោះ Viewports ទាំងអស់ ឬវាអាចត្រូវបានកំណត់រចនាសម្ព័ន្ធនៅលើ :ref:`Camera3D <class_Camera3D>` ហើយអនុវត្តតែចំពោះ Viewport ដែលប្រើកាមេរ៉ានោះប៉ុណ្ណោះ។

ធនធាន :ref:`Compositor <class_Compositor>` ត្រូវបានប្រើដើម្បីកំណត់រចនាសម្ព័ន្ធ compositor។ ដើម្បីចាប់ផ្តើម សូមបង្កើត compositor ថ្មីនៅលើ node ដែលសមស្រប៖

.. image:: img/new_compositor.webp

.. note::

    បច្ចុប្បន្ន compositor គឺជាមុខងារដែលត្រូវបានគាំទ្រតែដោយកម្មវិធីបង្ហាញរូបភាព Mobile និង Forward+ ប៉ុណ្ណោះ។

បែបផែន Compositor (Compositor effects)
-----------------------------------------

បែបផែន Compositor អនុញ្ញាតឱ្យអ្នកបញ្ចូលតក្កវិជ្ជាបន្ថែមទៅក្នុង rendering pipeline នៅដំណាក់កាលផ្សេងៗគ្នា។ នេះគឺជាមុខងារកម្រិតខ្ពស់ដែលតម្រូវឱ្យមានការយល់ដឹងកម្រិតខ្ពស់អំពី rendering pipeline ដើម្បីប្រើប្រាស់វាឱ្យអស់ពីសក្តានុភាព។

ដោយសារតក្កវិជ្ជាស្នូលនៃបែបផែន compositor ត្រូវបានហៅពី rendering pipeline វាជារឿងសំខាន់ក្នុងការកត់សម្គាល់ថាតក្កវិជ្ជានេះនឹងដំណើរការនៅក្នុង thread ដែលការបង្ហាញរូបភាពកើតឡើង។
ត្រូវតែយកចិត្តទុកដាក់ដើម្បីធានាថាយើងមិនជួបប្រទះបញ្ហា threading ឡើយ។

ដើម្បីបង្ហាញពីរបៀបប្រើប្រាស់បែបផែន compositor យើងនឹងបង្កើតបែបផែន post processing សាមញ្ញមួយដែលអនុញ្ញាតឱ្យអ្នកសរសេរកូដ shader ផ្ទាល់ខ្លួនរបស់អ្នក ហើយអនុវត្តវាពេញអេក្រង់តាមរយៈ compute shader។
អ្នកអាចស្វែងរកគម្រោងសាកល្បងដែលបានបញ្ចប់ `នៅទីនេះ <https://github.com/godotengine/godot-demo-projects/tree/master/compute/post_shader>`_។

យើងចាប់ផ្តើមដោយបង្កើតស្គ្រីបថ្មីមួយឈ្មោះថា ``post_process_shader.gd``។
យើងនឹងធ្វើឱ្យវាក្លាយជា tool script ដើម្បីឱ្យយើងអាចមើលឃើញបែបផែន compositor ដំណើរការនៅក្នុងកម្មវិធីកែសម្រួល។
យើងត្រូវពង្រីក node របស់យើងពី :ref:`CompositorEffect <class_CompositorEffect>`។
យើងក៏ត្រូវដាក់ឈ្មោះ class ឱ្យស្គ្រីបរបស់យើងផងដែរ។

.. tabs::
 .. code-tab:: gdscript GDScript

    @tool
    extends CompositorEffect
    class_name PostProcessShader

 .. code-tab:: csharp

    [GlobalClass, Tool]
    public partial class PostProcessShader : CompositorEffect

បន្ទាប់មក យើងនឹងកំណត់ថេរ (constant) មួយសម្រាប់កូដគំរូ shader របស់យើង។
នេះគឺជាកូដគ្រោង (boilerplate code) ដែលធ្វើឱ្យ compute shader របស់យើងដំណើរការ។

.. tabs::
 .. code-tab:: gdscript GDScript

    const template_shader: String = """
    #version 450

    // Invocations in the (x, y, z) dimension
    layout(local_size_x = 8, local_size_y = 8, local_size_z = 1) in;

    layout(rgba16f, set = 0, binding = 0) uniform image2D color_image;

    // Our push constant
    layout(push_constant, std430) uniform Params {
        vec2 raster_size;
        vec2 reserved;
    } params;

    // The code we want to execute in each invocation
    void main() {
        ivec2 uv = ivec2(gl_GlobalInvocationID.xy);
        ivec2 size = ivec2(params.raster_size);

        if (uv.x >= size.x || uv.y >= size.y) {
            return;
        }

        vec4 color = imageLoad(color_image, uv);

        #COMPUTE_CODE

        imageStore(color_image, uv, color);
    }
    """

 .. code-tab:: csharp

    private const string _templateShader = @"
    #version 450

    // Invocations in the (x, y, z) dimension
    layout(local_size_x = 8, local_size_y = 8, local_size_z = 1) in;

    layout(rgba16f, set = 0, binding = 0) uniform image2D color_image;

    // Our push constant
    layout(push_constant, std430) uniform Params {
	    vec2 raster_size;
	    vec2 reserved;
    } params;

    // The code we want to execute in each invocation
    void main() {
	    ivec2 uv = ivec2(gl_GlobalInvocationID.xy);
	    ivec2 size = ivec2(params.raster_size);

	    if (uv.x >= size.x || uv.y >= size.y) {
		    return;
	    }

	    vec4 color = imageLoad(color_image, uv);

	    #COMPUTE_CODE

	    imageStore(color_image, uv, color);
    }
    ";

សម្រាប់ព័ត៌មានបន្ថែមអំពីរបៀបដែល compute shaders ដំណើរការ សូមពិនិត្យមើល :ref:`ការប្រើប្រាស់ compute shaders <doc_compute_shaders>`។

ចំណុចសំខាន់នៅទីនេះគឺថាសម្រាប់រាល់ភីកសែលនៅលើអេក្រង់របស់យើង អនុគមន៍ ``main`` របស់យើងត្រូវបានប្រតិបត្តិ ហើយនៅខាងក្នុងនេះ យើងផ្ទុកតម្លៃពណ៌បច្ចុប្បន្ននៃភីកសែលរបស់យើង ប្រតិបត្តិកូដអ្នកប្រើប្រាស់របស់យើង និងសរសេរពណ៌ដែលបានកែប្រែរបស់យើងត្រឡប់ទៅកាន់ color image វិញ។

``#COMPUTE_CODE`` ត្រូវបានជំនួសដោយកូដអ្នកប្រើប្រាស់របស់យើង។

ដើម្បីកំណត់កូដអ្នកប្រើប្រាស់របស់យើង យើងត្រូវការអថេរ export មួយ។
យើងក៏នឹងកំណត់អថេរស្គ្រីបមួយចំនួនដែលយើងនឹងប្រើផងដែរ៖

.. tabs::
 .. code-tab:: gdscript GDScript

    @export_multiline var shader_code: String = "":
        set(value):
            mutex.lock()
            shader_code = value
            shader_is_dirty = true
            mutex.unlock()

    var rd: RenderingDevice
    var shader: RID
    var pipeline: RID

    var mutex: Mutex = Mutex.new()
    var shader_is_dirty: bool = true

 .. code-tab:: csharp

    private string _shaderCode = "";
    [Export(PropertyHint.MultilineText)]
    public string ShaderCode
    {
        get { return _shaderCode; }
        set
        {
            _mutex.Lock();
            _shaderCode = value;
            shaderIsDirty = true;
            _mutex.Unlock();
        }
    }

    private RenderingDevice _rd;
    private Rid _shader;
    private Rid _pipeline;

    private Godot.Mutex _mutex = new Godot.Mutex();
    private bool _shaderIsDirty = true;


សូមកត់សម្គាល់ការប្រើប្រាស់ :ref:`Mutex <class_Mutex>` នៅក្នុងកូដរបស់យើង។
ការអនុវត្តភាគច្រើនរបស់យើងត្រូវបានហៅពី rendering engine ហើយដូច្នេះដំណើរការនៅក្នុង render thread របស់យើង។

យើងត្រូវធានាថាយើងកំណត់កូដ shader ថ្មីរបស់យើង និងសម្គាល់កូដ shader របស់យើងថា dirty ដោយមិនឱ្យ render thread របស់យើងចូលប្រើទិន្នន័យនេះក្នុងពេលតែមួយឡើយ។

បន្ទាប់មក យើងចាប់ផ្តើម (initialize) បែបផែនរបស់យើង។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called when this resource is constructed.
    func _init():
        effect_callback_type = EFFECT_CALLBACK_TYPE_POST_TRANSPARENT
        rd = RenderingServer.get_rendering_device()

 .. code-tab:: csharp

    // Called when this resource is constructed.
    public PostProcessShader()
    {
        EffectCallbackType = EffectCallbackTypeEnum.PostTransparent;
        _rd = RenderingServer.GetRenderingDevice();
    }

រឿងសំខាន់នៅទីនេះគឺការកំណត់ ``effect_callback_type`` របស់យើង ដែលប្រាប់ rendering engine ថានៅដំណាក់កាលណានៃ render pipeline ដែលត្រូវហៅកូដរបស់យើង។

.. note::

    បច្ចុប្បន្នយើងមានសិទ្ធិចូលប្រើតែដំណាក់កាលនៃ 3D rendering pipeline ប៉ុណ្ណោះ!

យើងក៏ទទួលបានសេចក្តីយោងទៅកាន់ rendering device របស់យើងផងដែរ ដែលនឹងមានប្រយោជន៍ខ្លាំង។

យើងក៏ត្រូវសម្អាតបន្ទាប់ពីខ្លួនយើងផងដែរ សម្រាប់រឿងនេះ យើងឆ្លើយតបទៅនឹងការជូនដំណឹង ``NOTIFICATION_PREDELETE``៖

.. tabs::
 .. code-tab:: gdscript GDScript

    # System notifications, we want to react on the notification that
    # alerts us we are about to be destroyed.
    func _notification(what):
        if what == NOTIFICATION_PREDELETE:
            if shader.is_valid():
                # Freeing our shader will also free any dependents such as the pipeline!
                rd.free_rid(shader)

 .. code-tab:: csharp

    // System notifications, we want to react on the notification that
    // alerts us we are about to be destroyed.
    public override void _Notification(int what)
    {
        if (what == NotificationPredelete)
        {
            if (_shader.IsValid)
            {
                // Freeing our shader will also free any dependents such as the pipeline!
                _rd.FreeRid(_shader);
            }
        }
    }

សូមកត់សម្គាល់ថាយើងមិនប្រើ mutex របស់យើងនៅទីនេះទេ ទោះបីជាយើងបង្កើត shader របស់យើងនៅខាងក្នុង render thread របស់យើងក៏ដោយ។
វិធីសាស្ត្រនៅលើ rendering server របស់យើងគឺ thread safe ហើយ ``free_rid`` នឹងពន្យារពេលការសម្អាត shader រហូតដល់បន្ទាប់ពីស៊ុមណាមួយដែលកំពុងត្រូវបានបង្ហាញត្រូវបានបញ្ចប់។

សូមកត់សម្គាល់ផងដែរថាយើងមិនដោះលែង (free) pipeline របស់យើងទេ។ Rendering device ធ្វើការតាមដានភាពអាស្រ័យ (dependency tracking) ហើយដោយសារ pipeline អាស្រ័យលើ shader វានឹងត្រូវបានដោះលែងដោយស្វ័យប្រវត្តិនៅពេលដែល shader ត្រូវបានបំផ្លាញ។

ចាប់ពីចំណុចនេះតទៅ កូដរបស់យើងនឹងដំណើរការនៅលើ rendering thread។

ជំហានបន្ទាប់របស់យើងគឺអនុគមន៍ជំនួយដែលនឹងចងក្រង (recompile) shader ឡើងវិញ ប្រសិនបើកូដអ្នកប្រើប្រាស់ត្រូវបានផ្លាស់ប្តូរ។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Check if our shader has changed and needs to be recompiled.
    func _check_shader() -> bool:
        if not rd:
            return false

        var new_shader_code: String = ""

        # Check if our shader is dirty.
        mutex.lock()
        if shader_is_dirty:
            new_shader_code = shader_code
            shader_is_dirty = false
        mutex.unlock()

        # We don't have a (new) shader?
        if new_shader_code.is_empty():
            return pipeline.is_valid()

        # Apply template.
        new_shader_code = _templateShader.replace("#COMPUTE_CODE", new_shader_code);

        # Out with the old.
        if shader.is_valid():
            rd.free_rid(shader)
            shader = RID()
            pipeline = RID()

        # In with the new.
        var shader_source: RDShaderSource = RDShaderSource.new()
        shader_source.language = RenderingDevice.SHADER_LANGUAGE_GLSL
        shader_source.source_compute = new_shader_code
        var shader_spirv: RDShaderSPIRV = rd.shader_compile_spirv_from_source(shader_source)

        if shader_spirv.compile_error_compute != "":
            push_error(shader_spirv.compile_error_compute)
            push_error("In: " + new_shader_code)
            return false

        shader = rd.shader_create_from_spirv(shader_spirv)
        if not shader.is_valid():
            return false

        pipeline = rd.compute_pipeline_create(shader)
        return pipeline.is_valid()

 .. code-tab:: csharp

    // Check if our shader has changed and needs to be recompiled.
    public bool CheckShader()
    {
        if (_rd is null)
        {
            return false;
        }

        var newShaderCode = "";

        // Check if our shader is dirty.
        _mutex.Lock();
        if (_shaderIsDirty)
        {
            newShaderCode = _shaderCode;
            _shaderIsDirty = false;
        }
        _mutex.Unlock();

        // We don't have a (new) shader?
        if (newShaderCode == "")
        {
            return _pipeline.IsValid;
        }

        // Apply template.
        newShaderCode = _templateShader.Replace("#COMPUTE_CODE", newShaderCode);

        // Out with the old.
        if (_shader.IsValid)
        {
            _rd.FreeRid(_shader);
            _shader = new Rid();
            _pipeline = new Rid();
        }

        // In with the new.
        RDShaderSource shaderSource = new RDShaderSource();
        shaderSource.Language = RenderingDevice.ShaderLanguage.Glsl;
        shaderSource.SourceCompute = newShaderCode;
        RDShaderSpirV shaderSpirV = _rd.ShaderCompileSpirVFromSource(shaderSource);

        if (shaderSpirV.CompileErrorCompute != "")
        {
            GD.PushError(shaderSpirV.CompileErrorCompute);
            GD.PushError("In: " + newShaderCode);
            return false;
        }
        _shader = _rd.ShaderCreateFromSpirV(shaderSpirV);
        if (!_shader.IsValid)
        {
            return false;
        }

        _pipeline = _rd.ComputePipelineCreate(_shader);
        return _pipeline.IsValid;
    }

នៅផ្នែកខាងលើនៃវិធីសាស្ត្រនេះ យើងប្រើ mutex របស់យើងម្តងទៀតដើម្បីការពារការចូលប្រើកូដ shader អ្នកប្រើប្រាស់ និងទង់ (flag) is dirty របស់យើង។
យើងបង្កើតច្បាប់ចម្លងមូលដ្ឋាននៃកូដ shader អ្នកប្រើប្រាស់ ប្រសិនបើកូដ shader អ្នកប្រើប្រាស់របស់យើងគឺ dirty។

ប្រសិនបើយើងមិនមានបំណែកកូដថ្មីទេ យើងត្រឡប់ true ប្រសិនបើយើងមាន pipeline ដែលមានសុពលភាពរួចហើយ។

ប្រសិនបើយើងមានបំណែកកូដថ្មី យើងបង្កប់វានៅក្នុងកូដគំរូរបស់យើង ហើយបន្ទាប់មកចងក្រងវា។

.. warning::
    កូដដែលបង្ហាញនៅទីនេះចងក្រងកូដថ្មីរបស់យើងនៅពេលដំណើរការ (runtime)។
    នេះគឺល្អសម្រាប់ការបង្កើតគំរូដើម (prototyping) ព្រោះយើងអាចមើលឃើញភ្លាមៗនូវផលប៉ះពាល់នៃ shader ដែលបានផ្លាស់ប្តូរ។

    នេះរារាំងការចងក្រងជាមុន (precompiling) និងការរក្សាទុកក្នុងឃ្លាំងសម្ងាត់ (caching) shader នេះ ដែលអាចជាបញ្ហានៅលើវេទិកាមួយចំនួនដូចជាម៉ាស៊ីនហ្គេម (consoles)។
    សូមកត់សម្គាល់ថាគម្រោងសាកល្បងភ្ជាប់មកជាមួយឧទាហរណ៍ជំនួសមួយ ដែលឯកសារ ``glsl`` មាន compute shader ទាំងមូល ហើយវាត្រូវបានប្រើប្រាស់។
    Godot អាចចងក្រងជាមុន និងរក្សាទុក shader ក្នុងឃ្លាំងសម្ងាត់ជាមួយនឹងវិធីសាស្ត្រនេះ។

ចុងក្រោយ យើងត្រូវអនុវត្ត effect callback របស់យើង rendering engine នឹងហៅវានៅដំណាក់កាលត្រឹមត្រូវនៃការបង្ហាញរូបភាព។

.. tabs::
 .. code-tab:: gdscript GDScript

    # Called by the rendering thread every frame.
    func _render_callback(p_effect_callback_type, p_render_data):
        if rd and p_effect_callback_type == EFFECT_CALLBACK_TYPE_POST_TRANSPARENT and _check_shader():
            # Get our render scene buffers object, this gives us access to our render buffers.
            # Note that implementation differs per renderer hence the need for the cast.
            var render_scene_buffers: RenderSceneBuffersRD = p_render_data.get_render_scene_buffers()
            if render_scene_buffers:
                # Get our render size, this is the 3D render resolution!
                var size = render_scene_buffers.get_internal_size()
                if size.x == 0 and size.y == 0:
                    return

                # We can use a compute shader here.
                var x_groups = (size.x - 1) / 8 + 1
                var y_groups = (size.y - 1) / 8 + 1
                var z_groups = 1

                # Push constant.
                var push_constant: PackedFloat32Array = PackedFloat32Array()
                push_constant.push_back(size.x)
                push_constant.push_back(size.y)
                push_constant.push_back(0.0)
                push_constant.push_back(0.0)

                # Loop through views just in case we're doing stereo rendering. No extra cost if this is mono.
                var view_count = render_scene_buffers.get_view_count()
                for view in range(view_count):
                    # Get the RID for our color image, we will be reading from and writing to it.
                    var input_image = render_scene_buffers.get_color_layer(view)

                    # Create a uniform set.
                    # This will be cached; the cache will be cleared if our viewport's configuration is changed.
                    var uniform: RDUniform = RDUniform.new()
                    uniform.uniform_type = RenderingDevice.UNIFORM_TYPE_IMAGE
                    uniform.binding = 0
                    uniform.add_id(input_image)
                    var uniform_set = UniformSetCacheRD.get_cache(shader, 0, [ uniform ])

                    # Run our compute shader.
                    var compute_list:= rd.compute_list_begin()
                    rd.compute_list_bind_compute_pipeline(compute_list, pipeline)
                    rd.compute_list_bind_uniform_set(compute_list, uniform_set, 0)
                    rd.compute_list_set_push_constant(compute_list, push_constant.to_byte_array(), push_constant.size() * 4)
                    rd.compute_list_dispatch(compute_list, x_groups, y_groups, z_groups)
                    rd.compute_list_end()

 .. code-tab:: csharp

    // Called by the rendering thread every frame.
    public override void _RenderCallback(int effectCallbackType, RenderData renderData)
    {
        if (_rd is not null && effectCallbackType == (int)EffectCallbackTypeEnum.PostTransparent && CheckShader())
        {
            // Get our render scene buffers object, this gives us access to our render buffers.
            // Note that implementation differs per renderer hence the need for the cast.

            RenderSceneBuffersRD renderSceneBuffers = renderData.GetRenderSceneBuffers() as RenderSceneBuffersRD;
            if (renderSceneBuffers is not null)
            {
                // Get our render size, this is the 3D resolution!
                var size = renderSceneBuffers.GetInternalSize();
                if (size.X == 0 && size.Y == 0)
                {
                    return;
                }

                // We can use a compute shader here.
                uint xGroups = (uint)((size.X - 1) / 8 + 1);
                uint yGroups = (uint)((size.Y - 1) / 8 + 1);
                uint zGroups = 1;

                // Push Constant.
                float[] tempPushConstant = [size.X, size.Y, 0, 0];
                byte[] pushConstant = new byte[tempPushConstant.Length * sizeof(float)];
                Buffer.BlockCopy(tempPushConstant, 0, pushConstant, 0, pushConstant.Length);

                // Loop through views just in case we're doing stereo rendering. No extra cost if this is mono.
                var viewCount = renderSceneBuffers.GetViewCount();
                for (uint view = 0; view < viewCount; view++)
                {
                    // Get the RID for our color image, we will be reading from and writing to it.
                    var inputImage = renderSceneBuffers.GetColorLayer(view);

                    // Create a uniform set.
                    // This will be cached; the cache will be cleared if our viewport's configuration is changed.
                    RDUniform uniform = new RDUniform()
                    {
                        UniformType = RenderingDevice.UniformType.Image,
                        Binding = 0,
                    };
                    uniform.AddId(inputImage);
                    var uniformSet = UniformSetCacheRD.GetCache(_shader, 0, [uniform]);

                    // Run our compute shader.
                    var computeList = _rd.ComputeListBegin();
                    _rd.ComputeListBindComputePipeline(computeList, _pipeline);
                    _rd.ComputeListBindUniformSet(computeList, uniformSet, 0);
                    _rd.ComputeListSetPushConstant(computeList, pushConstant, (uint)pushConstant.Length);
                    _rd.ComputeListDispatch(computeList, xGroups, yGroups, zGroups);
                    _rd.ComputeListEnd();
            }
        }
    }

នៅដើមនៃវិធីសាស្ត្រនេះ យើងពិនិត្យមើលថាតើយើងមាន rendering device ឬអត់ ប្រសិនបើប្រភេទ callback របស់យើងត្រឹមត្រូវ ហើយពិនិត្យមើលថាតើយើងមាន shader របស់យើងឬអត់។

.. note::

    ការពិនិត្យមើលប្រភេទបែបផែនគឺគ្រាន់តែជាយន្តការសុវត្ថិភាពប៉ុណ្ណោះ។
    យើងបានកំណត់វានៅក្នុងអនុគមន៍ ``_init`` របស់យើង ទោះជាយ៉ាងណាក៏ដោយ វាអាចទៅរួចសម្រាប់អ្នកប្រើប្រាស់ក្នុងការផ្លាស់ប្តូរវានៅក្នុង UI។

ប៉ារ៉ាម៉ែត្រ ``p_render_data`` របស់យើងផ្តល់ឱ្យយើងនូវការចូលប្រើទៅកាន់វត្ថុមួយដែលផ្ទុកទិន្នន័យជាក់លាក់ចំពោះស៊ុមដែលយើងកំពុងបង្ហាញបច្ចុប្បន្ន។ បច្ចុប្បន្នយើងចាប់អារម្មណ៍តែលើ render scene buffers របស់យើងប៉ុណ្ណោះ ដែលផ្តល់ឱ្យយើងនូវការចូលប្រើទៅកាន់ buffers ខាងក្នុងទាំងអស់ដែលប្រើដោយ rendering engine។
សូមកត់សម្គាល់ថាយើង cast វាទៅជា :ref:`RenderSceneBuffersRD <class_RenderSceneBuffersRD>` ដើម្បីបង្ហាញ API ពេញលេញចំពោះទិន្នន័យនេះ។

បន្ទាប់មក យើងទទួលបាន ``internal size`` របស់យើង ដែលជាគុណភាពបង្ហាញនៃ 3D render buffers របស់យើងមុនពេលពួកវាត្រូវបានបង្កើនទំហំ (upscaled) (ប្រសិនបើអាចអនុវត្តបាន) ការ upscaling កើតឡើងបន្ទាប់ពី post processes របស់យើងបានដំណើរការ។

ពី internal size របស់យើង យើងគណនាទំហំក្រុម (group size) របស់យើង សូមមើល local size នៅក្នុង template shader របស់យើង។

.. UPDATE: Not supported yet. When structs are supported here, update this
.. paragraph.

យើងក៏បំពេញ push constant របស់យើងផងដែរ ដើម្បីឱ្យ shader របស់យើងដឹងពីទំហំរបស់យើង។
Godot មិនទាន់គាំទ្រ structs នៅទីនេះ **នៅឡើយទេ** ដូច្នេះយើងប្រើ ``PackedFloat32Array`` ដើម្បីរក្សាទុកទិន្នន័យនេះ។ សូមកត់សម្គាល់ថាយើងត្រូវបំពេញ (pad) អារេនេះជាមួយនឹងការតម្រឹម 16 byte។ ម្យ៉ាងវិញទៀត ប្រវែងនៃអារេរបស់យើងត្រូវតែជាពហុគុណនៃ 4។

ឥឡូវនេះយើងរង្វិលជុំ (loop) តាមរយៈ views របស់យើង នេះគឺក្នុងករណីដែលយើងកំពុងប្រើ multiview rendering ដែលអាចអនុវត្តបានសម្រាប់ការបង្ហាញ stereo (XR)។ ក្នុងករណីភាគច្រើន យើងនឹងមាន view តែមួយប៉ុណ្ណោះ។

.. note::

    មិនមានអត្ថប្រយោជន៍ប្រសិទ្ធភាពក្នុងការប្រើ multiview សម្រាប់ post processing នៅទីនេះទេ ការដោះស្រាយ views ដាច់ដោយឡែកបែបនេះនឹងនៅតែអនុញ្ញាតឱ្យ GPU ប្រើប្រាស់ parallelism ប្រសិនបើមានប្រយោជន៍។

បន្ទាប់មក យើងទទួលបាន color buffer សម្រាប់ view នេះ។ នេះគឺជា buffer ដែលឈុត 3D របស់យើងត្រូវបានបង្ហាញទៅក្នុង។

បន្ទាប់មក យើងរៀបចំ uniform set ដើម្បីឱ្យយើងអាចទំនាក់ទំនង color buffer ទៅកាន់ shader របស់យើង។

សូមកត់សម្គាល់ការប្រើប្រាស់ឃ្លាំងសម្ងាត់ :ref:`UniformSetCacheRD <class_UniformSetCacheRD>` របស់យើង ដែលធានាថាយើងអាចពិនិត្យមើល uniform set របស់យើងរាល់ស៊ុម។
ដោយសារ color buffer របស់យើងអាចផ្លាស់ប្តូរពីស៊ុមមួយទៅស៊ុមមួយ ហើយ uniform cache របស់យើងនឹងសម្អាត uniform sets ដោយស្វ័យប្រវត្តិនៅពេលដែល buffers ត្រូវបានដោះលែង នេះគឺជាវិធីសុវត្ថិភាពដើម្បីធានាថាយើងមិនលេចធ្លាយអង្គចងចាំ ឬប្រើ set ដែលហួសសម័យឡើយ។

ចុងក្រោយ យើងបង្កើត compute list របស់យើងដោយភ្ជាប់ pipeline របស់យើង ភ្ជាប់ uniform set របស់យើង បញ្ជូនទិន្នន័យ push constant របស់យើង និងហៅ dispatch សម្រាប់ក្រុមរបស់យើង។

ជាមួយនឹងបែបផែន compositor របស់យើងដែលបានបញ្ចប់ ឥឡូវនេះយើងត្រូវបន្ថែមវាទៅក្នុង compositor របស់យើង។

នៅលើ compositor របស់យើង យើងពង្រីកលក្ខណៈសម្បត្តិ compositor effects ហើយចុច ``Add Element``។

ឥឡូវនេះយើងអាចបន្ថែមបែបផែន compositor របស់យើង៖

.. image:: img/add_compositor_effect.webp

បន្ទាប់ពីជ្រើសរើស ``PostProcessShader`` របស់យើង យើងត្រូវកំណត់កូដ shader អ្នកប្រើប្រាស់របស់យើង៖

.. code-block:: glsl

    float gray = color.r * 0.2125 + color.g * 0.7154 + color.b * 0.0721;
    color.rgb = vec3(gray);

ជាមួយនឹងអ្វីៗទាំងអស់នោះបានរួចរាល់ លទ្ធផលរបស់យើងគឺជាពណ៌ប្រផេះ (grayscale)។

.. image:: img/post_process_shader.webp

.. note::

    សម្រាប់ឧទាហរណ៍កម្រិតខ្ពស់បន្ថែមទៀតនៃ post effects សូមពិនិត្យមើលគម្រោងឧទាហរណ៍ `Radial blur based sky rays <https://github.com/BastiaanOlij/RERadialSunRays>`_ ដែលបង្កើតឡើងដោយ Bastiaan Olij។
