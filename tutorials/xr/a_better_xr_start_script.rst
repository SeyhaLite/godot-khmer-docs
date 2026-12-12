.. _doc_a_better_xr_start_script:

ស្គ្រីបចាប់ផ្តើម XR ដែលប្រសើរជាងមុន (A better XR start script)
================================================================

នៅក្នុង :ref:`doc_setting_up_xr` យើងបានណែនាំស្គ្រីបចាប់ផ្តើមមួយដែលចាប់ផ្តើមការរៀបចំរបស់យើង ដែលយើងបានប្រើជាស្គ្រីបនៅលើ main node របស់យើង។
ស្គ្រីបនេះអនុវត្តជំហានអប្បបរមាដែលត្រូវការសម្រាប់ចំណុចប្រទាក់ណាមួយដែលបានផ្តល់ឱ្យ។

នៅពេលប្រើ OpenXR មានការកែលម្អមួយចំនួនដែលយើងគួរធ្វើនៅទីនេះ។
សម្រាប់រឿងនេះ យើងបានបង្កើតស្គ្រីបចាប់ផ្តើមដែលលម្អិតជាងមុន។
អ្នកនឹងឃើញស្គ្រីបទាំងនេះត្រូវបានប្រើនៅក្នុងគម្រោងសាកល្បងរបស់យើង។

ជាជម្រើសមួយទៀត ប្រសិនបើអ្នកកំពុងប្រើ XR Tools (សូមមើល :ref:`doc_introducing_xr_tools`) វាមានកំណែនៃស្គ្រីបនេះដែលបានធ្វើបច្ចុប្បន្នភាពជាមួយមុខងារមួយចំនួនដែលទាក់ទងនឹង XR tools។

ខាងក្រោមនេះ យើងនឹងរៀបរាប់លម្អិតអំពីស្គ្រីបដែលបានប្រើនៅក្នុងគម្រោងសាកល្បងរបស់យើង និងពន្យល់ពីផ្នែកដែលត្រូវបានបន្ថែម។

Signals សម្រាប់ស្គ្រីបរបស់យើង
------------------------------

យើងកំពុងណែនាំ signals ចំនួន 3 ទៅក្នុងស្គ្រីបរបស់យើង ដើម្បីឱ្យហ្គេមរបស់យើងអាចបន្ថែមតក្កវិជ្ជាបន្ថែមទៀត៖

- ``focus_lost`` ត្រូវបានបញ្ចេញនៅពេលអ្នកលេងដោះកាសរបស់ពួកគេចេញ ឬនៅពេលអ្នកលេងចូលទៅក្នុងប្រព័ន្ធម៉ឺនុយនៃកាស។
- ``focus_gained`` ត្រូវបានបញ្ចេញនៅពេលអ្នកលេងពាក់កាសរបស់ពួកគេវិញ ឬចេញពីប្រព័ន្ធម៉ឺនុយ ហើយត្រឡប់ទៅហ្គេមវិញ។
- ``pose_recentered`` ត្រូវបានបញ្ចេញនៅពេលកាសស្នើសុំឱ្យកំណត់ទីតាំងរបស់អ្នកលេងឡើងវិញ។

ហ្គេមរបស់យើងគួរតែឆ្លើយតបឱ្យបានសមស្របទៅនឹង signals ទាំងនេះ។

.. tabs::
  .. code-tab:: gdscript GDScript

    extends Node3D

    signal focus_lost
    signal focus_gained
    signal pose_recentered

    ...

  .. code-tab:: csharp

    using Godot;

    public partial class MyNode3D : Node3D
    {
        [Signal]
        public delegate void FocusLostEventHandler();

        [Signal]
        public delegate void FocusGainedEventHandler();

        [Signal]
        public delegate void PoseRecenteredEventHandler();

    ...


អថេរសម្រាប់ស្គ្រីបរបស់យើង (Variables for our script)
-------------------------------------------------------

យើងណែនាំអថេរថ្មីមួយចំនួនទៅក្នុងស្គ្រីបរបស់យើងផងដែរ៖

- ``maximum_refresh_rate`` នឹងគ្រប់គ្រងអត្រា refresh rate របស់កាស ប្រសិនបើវាត្រូវបានគាំទ្រដោយកាស។
- ``xr_interface`` រក្សាទុកសេចក្តីយោងទៅកាន់ចំណុចប្រទាក់ XR របស់យើង វាមានរួចហើយ ប៉ុន្តែឥឡូវនេះយើងកំណត់ប្រភេទ (type) ឱ្យវាដើម្បីទទួលបានសិទ្ធិចូលប្រើ :ref:`XRInterface <class_xrinterface>` API ពេញលេញ។
- ``xr_is_focussed`` នឹងត្រូវបានកំណត់ទៅ true នៅពេលណាដែលហ្គេមរបស់យើងមាន focus។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    @export var maximum_refresh_rate : int = 90

    var xr_interface : OpenXRInterface
    var xr_is_focussed = false

    ...

  .. code-tab:: csharp

    ...

        [Export]
        public int MaximumRefreshRate { get; set; } = 90;

        private OpenXRInterface _xrInterface;

        private bool _xrIsFocused;

    ...

អនុគមន៍ ready ដែលបានធ្វើបច្ចុប្បន្នភាពរបស់យើង
------------------------------------------------

យើងបន្ថែមអ្វីៗមួយចំនួនទៅក្នុងអនុគមន៍ ``_ready``។

ប្រសិនបើយើងកំពុងប្រើ mobile ឬ forward+ renderer យើងកំណត់ ``vrs_mode`` របស់ viewport ទៅជា ``VRS_XR``។
នៅលើវេទិកាដែលគាំទ្ររឿងនេះ វានឹងបើកដំណើរការ foveated rendering។

ប្រសិនបើយើងកំពុងប្រើ compatibility renderer យើងពិនិត្យមើលថាតើការកំណត់ OpenXR foveated rendering
ត្រូវបានកំណត់រចនាសម្ព័ន្ធឬអត់ ហើយប្រសិនបើមិនបានទេ យើងបញ្ចេញសារព្រមាន។
សូមមើល :ref:`ការកំណត់ OpenXR <doc_openxr_settings>` សម្រាប់ព័ត៌មានលម្អិតបន្ថែម។

យើងភ្ជាប់ signals មួយចំនួនដែលនឹងត្រូវបានបញ្ចេញដោយ :ref:`XRInterface <class_xrinterface>`។
យើងនឹងផ្តល់ព័ត៌មានលម្អិតបន្ថែមអំពី signals ទាំងនេះនៅពេលយើងអនុវត្តពួកវា។

យើងក៏បិទកម្មវិធីរបស់យើងផងដែរ ប្រសិនបើយើងមិនអាចចាប់ផ្តើម OpenXR បានដោយជោគជ័យ។
ឥឡូវនេះវាអាចជាជម្រើសមួយ។
ប្រសិនបើអ្នកកំពុងបង្កើតហ្គេមរបៀបចម្រុះ (mixed mode game) អ្នករៀបចំរបៀប VR នៃហ្គេមរបស់អ្នកនៅពេលជោគជ័យ
ហើយរៀបចំរបៀបមិនមែន VR នៃហ្គេមរបស់អ្នកនៅពេលបរាជ័យ។
ទោះជាយ៉ាងណាក៏ដោយ នៅពេលដំណើរការកម្មវិធី VR តែប៉ុណ្ណោះនៅលើកាសឯករាជ្យ
វាជាការប្រសើរក្នុងការចាកចេញនៅពេលបរាជ័យជាជាងធ្វើឱ្យប្រព័ន្ធជាប់គាំង។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Called when the node enters the scene tree for the first time.
    func _ready():
        xr_interface = XRServer.find_interface("OpenXR")
        if xr_interface and xr_interface.is_initialized():
            print("OpenXR instantiated successfully.")
            var vp : Viewport = get_viewport()

            # Enable XR on our viewport
            vp.use_xr = true

            # Make sure v-sync is off, v-sync is handled by OpenXR
            DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)

            # Enable VRS
            if RenderingServer.get_rendering_device():
                vp.vrs_mode = Viewport.VRS_XR
            elif int(ProjectSettings.get_setting("xr/openxr/foveation_level")) == 0:
                push_warning("OpenXR: Recommend setting Foveation level to High in Project Settings")

            # Connect the OpenXR events
            xr_interface.session_begun.connect(_on_openxr_session_begun)
            xr_interface.session_visible.connect(_on_openxr_visible_state)
            xr_interface.session_focussed.connect(_on_openxr_focused_state)
            xr_interface.session_stopping.connect(_on_openxr_stopping)
            xr_interface.pose_recentered.connect(_on_openxr_pose_recentered)
        else:
            # We couldn't start OpenXR.
            print("OpenXR not instantiated!")
            get_tree().quit()

    ...

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Called when the node enters the scene tree for the first time.
        /// </summary>
        public override void _Ready()
        {
            _xrInterface = (OpenXRInterface)XRServer.FindInterface("OpenXR");
            if (_xrInterface != null && _xrInterface.IsInitialized())
            {
                GD.Print("OpenXR instantiated successfully.");
                var vp = GetViewport();

                // Enable XR on our viewport
                vp.UseXR = true;

                // Make sure v-sync is off, v-sync is handled by OpenXR
                DisplayServer.WindowSetVsyncMode(DisplayServer.VSyncMode.Disabled);

                // Enable VRS
                if (RenderingServer.GetRenderingDevice() != null)
                {
                    vp.VrsMode = Viewport.VrsModeEnum.XR;
                }
                else if ((int)ProjectSettings.GetSetting("xr/openxr/foveation_level") == 0)
                {
                    GD.PushWarning("OpenXR: Recommend setting Foveation level to High in Project Settings");
                }

                // Connect the OpenXR events
                _xrInterface.SessionBegun += OnOpenXRSessionBegun;
                _xrInterface.SessionVisible += OnOpenXRVisibleState;
                _xrInterface.SessionFocussed += OnOpenXRFocusedState;
                _xrInterface.SessionStopping += OnOpenXRStopping;
                _xrInterface.PoseRecentered += OnOpenXRPoseRecentered;
            }
            else
            {
                // We couldn't start OpenXR.
                GD.Print("OpenXR not instantiated!");
                GetTree().Quit();
            }
        }

    ...


នៅពេល session ចាប់ផ្តើម (On session begun)
------------------------------------------

Signal នេះត្រូវបានបញ្ចេញដោយ OpenXR នៅពេល session របស់យើងត្រូវបានរៀបចំ។
នេះមានន័យថាកាសបានដំណើរការការរៀបចំអ្វីៗគ្រប់យ៉ាងរួចរាល់ ហើយត្រៀមខ្លួនជាស្រេចដើម្បីចាប់ផ្តើមទទួលមាតិកាពីយើង។
មានតែនៅពេលនេះទេដែលព័ត៌មានផ្សេងៗអាចប្រើបានយ៉ាងត្រឹមត្រូវ។

រឿងចម្បងដែលយើងធ្វើនៅទីនេះគឺពិនិត្យមើល refresh rate នៃកាសរបស់យើង។
យើងក៏ពិនិត្យមើល refresh rates ដែលមានដែលរាយការណ៍ដោយ XR runtime ដើម្បីកំណត់ថាតើយើងចង់កំណត់កាសរបស់យើងទៅជា refresh rate ខ្ពស់ជាងឬអត់។

ជាចុងក្រោយ យើងផ្គូផ្គងអត្រាធ្វើបច្ចុប្បន្នភាពរូបវិទ្យា (physics update rate) របស់យើងទៅនឹងអត្រាធ្វើបច្ចុប្បន្នភាពកាសរបស់យើង។
Godot ដំណើរការក្នុងអត្រាធ្វើបច្ចុប្បន្នភាពរូបវិទ្យា 60 ដងក្នុងមួយវិនាទីតាមលំនាំដើម ខណៈពេលដែលកាសដំណើរការយ៉ាងតិច 72
ហើយសម្រាប់កាសទំនើបៗជារឿយៗរហូតដល់ 144 frames ក្នុងមួយវិនាទី។
ការមិនផ្គូផ្គងអត្រាធ្វើបច្ចុប្បន្នភាពរូបវិទ្យានឹងបណ្តាលឱ្យមានការរអាក់រអួល ព្រោះ frames ត្រូវបាន render ដោយគ្មានវត្ថុផ្លាស់ទី។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Handle OpenXR session ready
    func _on_openxr_session_begun() -> void:
        # Get the reported refresh rate
        var current_refresh_rate = xr_interface.get_display_refresh_rate()
        if current_refresh_rate > 0:
            print("OpenXR: Refresh rate reported as ", str(current_refresh_rate))
        else:
            print("OpenXR: No refresh rate given by XR runtime")

        # See if we have a better refresh rate available
        var new_rate = current_refresh_rate
        var available_rates : Array = xr_interface.get_available_display_refresh_rates()
        if available_rates.size() == 0:
            print("OpenXR: Target does not support refresh rate extension")
        elif available_rates.size() == 1:
            # Only one available, so use it
            new_rate = available_rates[0]
        else:
            for rate in available_rates:
                if rate > new_rate and rate <= maximum_refresh_rate:
                    new_rate = rate

        # Did we find a better rate?
        if current_refresh_rate != new_rate:
            print("OpenXR: Setting refresh rate to ", str(new_rate))
            xr_interface.set_display_refresh_rate(new_rate)
            current_refresh_rate = new_rate

        # Now match our physics rate
        Engine.physics_ticks_per_second = current_refresh_rate

    ...

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Handle OpenXR session ready
        /// </summary>
        private void OnOpenXRSessionBegun()
        {
            // Get the reported refresh rate
            var currentRefreshRate = _xrInterface.DisplayRefreshRate;
            GD.Print(currentRefreshRate > 0.0F
                ? $"OpenXR: Refresh rate reported as {currentRefreshRate}"
                : "OpenXR: No refresh rate given by XR runtime");

            // See if we have a better refresh rate available
            var newRate = currentRefreshRate;
            var availableRates = _xrInterface.GetAvailableDisplayRefreshRates();
            if (availableRates.Count == 0)
            {
                GD.Print("OpenXR: Target does not support refresh rate extension");
            }
            else if (availableRates.Count == 1)
            {
                // Only one available, so use it
                newRate = (float)availableRates[0];
            }
            else
            {
                GD.Print("OpenXR: Available refresh rates: ", availableRates);
                foreach (float rate in availableRates)
                {
                    if (rate > newRate && rate <= MaximumRefreshRate)
                    {
                        newRate = rate;
                    }
                }
            }

            // Did we find a better rate?
            if (currentRefreshRate != newRate)
            {
                GD.Print($"OpenXR: Setting refresh rate to {newRate}");
                _xrInterface.DisplayRefreshRate = newRate;
                currentRefreshRate = newRate;
            }

            // Now match our physics rate
            Engine.PhysicsTicksPerSecond = (int)currentRefreshRate;
        }

    ...

នៅពេលស្ថានភាព visible (On visible state)
------------------------------------------

Signal នេះត្រូវបានបញ្ចេញដោយ OpenXR នៅពេលហ្គេមរបស់យើងក្លាយជា visible ប៉ុន្តែមិនមែន focused។
នេះគឺជាការពិពណ៌នាចម្លែកបន្តិចនៅក្នុង OpenXR ប៉ុន្តែជាមូលដ្ឋានវាមានន័យថាហ្គេមរបស់យើងទើបតែចាប់ផ្តើម
ហើយយើងជិតនឹងប្តូរទៅស្ថានភាព focused បន្ទាប់
ថាអ្នកប្រើប្រាស់បានបើកម៉ឺនុយប្រព័ន្ធ ឬអ្នកប្រើប្រាស់ទើបតែដោះកាសរបស់ពួកគេចេញ។

នៅពេលទទួលបាន signal នេះ យើងនឹងធ្វើបច្ចុប្បន្នភាពស្ថានភាព focused របស់យើង
យើងនឹងផ្លាស់ប្តូរ process mode នៃណូដរបស់យើងទៅ disabled ដែលនឹងផ្អាកដំណើរការលើណូដនេះ និងកូនរបស់វា
ហើយបញ្ចេញ signal ``focus_lost`` របស់យើង។

ប្រសិនបើអ្នកបានបន្ថែមស្គ្រីបនេះទៅ root node របស់អ្នក
នេះមានន័យថាហ្គេមរបស់អ្នកនឹងផ្អាកដោយស្វ័យប្រវត្តិនៅពេលចាំបាច់។
ប្រសិនបើអ្នកមិនបានបន្ថែមទេ អ្នកអាចភ្ជាប់វិធីសាស្ត្រមួយទៅ signal ដែលអនុវត្តការផ្លាស់ប្តូរបន្ថែមទៀត។

.. note::

  ខណៈពេលដែលហ្គេមរបស់អ្នកស្ថិតនៅក្នុងស្ថានភាព visible ដោយសារអ្នកប្រើប្រាស់បានបើកម៉ឺនុយប្រព័ន្ធ
  Godot នឹងបន្ត render frames ហើយការតាមដានក្បាលនឹងនៅតែសកម្ម ដូច្នេះហ្គេមរបស់អ្នកនឹងនៅតែអាចមើលឃើញនៅផ្ទៃខាងក្រោយ។
  ទោះជាយ៉ាងណាក៏ដោយ ការតាមដានឧបករណ៍បញ្ជា និងដៃនឹងត្រូវបានបិទរហូតដល់អ្នកប្រើប្រាស់ចាកចេញពីម៉ឺនុយប្រព័ន្ធ។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Handle OpenXR visible state
    func _on_openxr_visible_state() -> void:
        # We always pass this state at startup,
        # but the second time we get this it means our player took off their headset
        if xr_is_focussed:
            print("OpenXR lost focus")

            xr_is_focussed = false

            # pause our game
            get_tree().paused = true

            emit_signal("focus_lost")

    ...

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Handle OpenXR visible state
        /// </summary>
        private void OnOpenXRVisibleState()
        {
            // We always pass this state at startup,
            // but the second time we get this it means our player took off their headset
            if (_xrIsFocused)
            {
                GD.Print("OpenXR lost focus");

                _xrIsFocused = false;

                // Pause our game
                GetTree().Paused = true;

                EmitSignal(SignalName.FocusLost);
            }
        }

    ...

នៅពេលស្ថានភាព focused (On focused state)
------------------------------------------

Signal នេះត្រូវបានបញ្ចេញដោយ OpenXR នៅពេលហ្គេមរបស់យើងទទួលបាន focus។
វាត្រូវបានធ្វើនៅពេលបញ្ចប់ការចាប់ផ្តើមរបស់យើង
ប៉ុន្តែវាក៏អាចត្រូវបានបញ្ចេញផងដែរនៅពេលអ្នកប្រើប្រាស់ចាកចេញពីម៉ឺនុយប្រព័ន្ធ ឬពាក់កាសរបស់ពួកគេវិញ។

សូមកត់សម្គាល់ផងដែរថានៅពេលហ្គេមរបស់អ្នកចាប់ផ្តើមខណៈពេលដែលអ្នកប្រើប្រាស់មិនបានពាក់កាសរបស់ពួកគេ
ហ្គេមស្ថិតនៅក្នុងស្ថានភាព 'visible' រហូតដល់អ្នកប្រើប្រាស់ពាក់កាសរបស់ពួកគេ។

.. warning::

  ដូច្នេះវាជាការសំខាន់ក្នុងការរក្សាហ្គេមរបស់អ្នកឱ្យផ្អាកខណៈពេលស្ថិតនៅក្នុងរបៀប visible។
  ប្រសិនបើអ្នកមិនធ្វើដូច្នេះទេ ហ្គេមនឹងបន្តដំណើរការខណៈពេលដែលអ្នកប្រើប្រាស់របស់អ្នកមិនកំពុងធ្វើអន្តរកម្មជាមួយហ្គេមរបស់អ្នក។
  ម្យ៉ាងទៀត នៅពេលហ្គេមត្រឡប់ទៅរបៀប focused វិញ
  ភ្លាមៗនោះការតាមដានឧបករណ៍បញ្ជា និងដៃទាំងអស់ត្រូវបានបើកដំណើរការឡើងវិញ ហើយអាចមានផលវិបាកដែលធ្វើឱ្យខូចដល់ការលេងហ្គេម
  ប្រសិនបើអ្នកមិនឆ្លើយតបទៅនឹងរឿងនេះឱ្យបានសមស្រប។
  សូមប្រាកដថាអ្នកសាកល្បងឥរិយាបថនេះនៅក្នុងហ្គេមរបស់អ្នក!

ខណៈពេលគ្រប់គ្រង signal របស់យើង យើងនឹងធ្វើបច្ចុប្បន្នភាពស្ថានភាព focused ដកការផ្អាកណូដរបស់យើង ហើយបញ្ចេញ signal ``focus_gained`` របស់យើង។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Handle OpenXR focused state
    func _on_openxr_focused_state() -> void:
        print("OpenXR gained focus")
        xr_is_focussed = true

        # unpause our game
        get_tree().paused = false

        emit_signal("focus_gained")

    ...

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Handle OpenXR focused state
        /// </summary>
        private void OnOpenXRFocusedState()
        {
            GD.Print("OpenXR gained focus");
            _xrIsFocused = true;

            // Un-pause our game
            GetTree().Paused = false;

            EmitSignal(SignalName.FocusGained);
        }

    ...

នៅពេលស្ថានភាព stopping (On stopping state)
--------------------------------------------

Signal នេះត្រូវបានបញ្ចេញដោយ OpenXR នៅពេលយើងចូលទៅក្នុងស្ថានភាព stop របស់យើង។
មានភាពខុសគ្នាមួយចំនួនរវាងវេទិកានៅពេលរឿងនេះកើតឡើង។
នៅលើវេទិកាមួយចំនួន វាត្រូវបានបញ្ចេញតែនៅពេលហ្គេមកំពុងត្រូវបានបិទប៉ុណ្ណោះ។
ប៉ុន្តែនៅលើវេទិកាផ្សេងទៀត វាក៏នឹងត្រូវបានបញ្ចេញរាល់ពេលដែលអ្នកលេងដោះកាសរបស់ពួកគេចេញផងដែរ។

សម្រាប់ពេលនេះ វិធីសាស្ត្រនេះគ្រាន់តែជា place holder ប៉ុណ្ណោះ។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Handle OpenXR stopping state
    func _on_openxr_stopping() -> void:
        # Our session is being stopped.
        print("OpenXR is stopping")

    ...

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Handle OpenXR stopping state
        /// </summary>
        private void OnOpenXRStopping()
        {
            // Our session is being stopped.
            GD.Print("OpenXR is stopping");
        }

    ...


នៅពេល pose recentered (On pose recentered)
-------------------------------------------

Signal នេះត្រូវបានបញ្ចេញដោយ OpenXR នៅពេលអ្នកប្រើប្រាស់ស្នើសុំឱ្យទិដ្ឋភាពរបស់ពួកគេត្រូវបាន recentered។
ជាមូលដ្ឋាន វាទាក់ទងទៅហ្គេមរបស់អ្នកថាអ្នកប្រើប្រាស់ឥឡូវនេះកំពុងបែរមុខទៅមុខ
ហើយអ្នកគួរតែតម្រង់ទិសអ្នកលេងឡើងវិញដើម្បីឱ្យពួកគេបែរមុខទៅមុខនៅក្នុងពិភពនិម្មិត។

ដោយសារការធ្វើដូច្នេះអាស្រ័យលើហ្គេមរបស់អ្នក ហ្គេមរបស់អ្នកត្រូវតែឆ្លើយតបឱ្យបានសមស្រប។

អ្វីទាំងអស់ដែលយើងធ្វើនៅទីនេះគឺបញ្ចេញ signal ``pose_recentered``។
អ្នកអាចភ្ជាប់ទៅ signal នេះហើយអនុវត្តកូដ recenter ពិតប្រាកដ។
ជារឿយៗវាគ្រប់គ្រាន់ហើយក្នុងការហៅ :ref:`center_on_hmd() <class_XRServer_method_center_on_hmd>`។

.. tabs::
  .. code-tab:: gdscript GDScript

    ...

    # Handle OpenXR pose recentered signal
    func _on_openxr_pose_recentered() -> void:
        # User recentered view, we have to react to this by recentering the view.
        # This is game implementation dependent.
        emit_signal("pose_recentered")

  .. code-tab:: csharp

    ...

        /// <summary>
        /// Handle OpenXR pose recentered signal
        /// </summary>
        private void OnOpenXRPoseRecentered()
        {
            // User recentered view, we have to react to this by recentering the view.
            // This is game implementation dependent.
            EmitSignal(SignalName.PoseRecentered);
        }
    }

ហើយនោះបានបញ្ចប់ស្គ្រីបរបស់យើង។ វាត្រូវបានសរសេរដើម្បីឱ្យអាចប្រើឡើងវិញបានលើគម្រោងច្រើន។
គ្រាន់តែបន្ថែមវាជាស្គ្រីបនៅលើ main node របស់អ្នក (ហើយ extend វាប្រសិនបើចាំបាច់)
ឬបន្ថែមវានៅលើណូដកូនជាក់លាក់សម្រាប់ស្គ្រីបនេះ។
