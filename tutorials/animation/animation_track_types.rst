.. _doc_animation_track_types:

ប្រភេទនៃត្រេកចលនា (Animation Track types)
=========================================

ទំព័រនេះផ្តល់នូវទិដ្ឋភាពទូទៅនៃប្រភេទត្រេក (track) ដែលមានសម្រាប់ Node អ្នកលេងចលនា (AnimationPlayer) របស់ Godot បន្ថែមពីលើត្រេកលក្ខណៈសម្បត្តិលំនាំដើម។

.. seealso::

   យើងសន្មត់ថាអ្នកបានអាន :ref:`doc_introduction_animation` រួចហើយ ដែលគ្របដណ្តប់លើមូលដ្ឋានគ្រឹះ រួមទាំងត្រេកលក្ខណៈសម្បត្តិ (property tracks) ផងដែរ។

.. image:: img/track_types.webp

ត្រេកលក្ខណៈសម្បត្តិ (Property Track)
------------------------------------

ប្រភេទត្រេកដែលមូលដ្ឋានបំផុត។ សូមមើល :ref:`doc_introduction_animation`។

ត្រេក Position 3D / Rotation 3D / Scale 3D
------------------------------------------

ត្រេកបំលែង 3D (3D transform tracks) ទាំងនេះគ្រប់គ្រងទីតាំង ការបង្វិល និងមាត្រដ្ឋាននៃវត្ថុ 3D។ ពួកវាធ្វើឱ្យការធ្វើចលនា transform របស់វត្ថុ 3D កាន់តែងាយស្រួលបើធៀបនឹងការប្រើត្រេកលក្ខណៈសម្បត្តិធម្មតា។

វាត្រូវបានរចនាឡើងសម្រាប់ចលនាដែលនាំចូលពីម៉ូដែល 3D ខាងក្រៅ និងអាចកាត់បន្ថយទំហំធនធានតាមរយៈការបង្ហាប់ (compression)។

ត្រេក Blend Shape
------------------

ត្រេក blend shape ត្រូវបានបង្កើនប្រសិទ្ធភាពសម្រាប់ការធ្វើចលនា blend shape នៅក្នុង :ref:`MeshInstance3D <class_MeshInstance3D>`។

វាត្រូវបានរចនាឡើងសម្រាប់ចលនាដែលនាំចូលពីម៉ូដែល 3D ខាងក្រៅ និងអាចកាត់បន្ថយទំហំធនធានតាមរយៈការបង្ហាប់។

ត្រេកហៅ Method (Call Method Track)
----------------------------------

ត្រេកហៅ method អនុញ្ញាតឱ្យអ្នកហៅអនុគមន៍ (function) នៅពេលវេលាជាក់លាក់មួយពីក្នុងចលនា។ ឧទាហរណ៍ អ្នកអាចហៅ ``queue_free()`` ដើម្បីលុប Node នៅចុងបញ្ចប់នៃចលនាស្លាប់។

.. note:: ព្រឹត្តិការណ៍ដែលដាក់នៅលើត្រេកហៅ method មិនត្រូវបានប្រតិបត្តិនៅពេលមើលចលនាជាមុន (preview) ក្នុងកម្មវិធីកែសម្រួលដើម្បីសុវត្ថិភាពនោះទេ។

ដើម្បីបង្កើតត្រេកបែបនេះក្នុងកម្មវិធីកែសម្រួល ចុច "Add Track -> Call Method Track."។ បន្ទាប់មក បង្អួចមួយនឹងបើកឡើង ហើយអនុញ្ញាតឱ្យអ្នកជ្រើសរើស Node ដើម្បីភ្ជាប់ជាមួយត្រេក។ ដើម្បីហៅ method មួយរបស់ Node សូមចុចកណ្តុរស្តាំលើបន្ទាត់ពេលវេលា (timeline) ហើយជ្រើសរើស "Insert Key"។ បង្អួចមួយនឹងបើកឡើងជាមួយបញ្ជីនៃ method ដែលមាន។ ចុចពីរដងលើមួយណាដើម្បីបញ្ចប់ការបង្កើត keyframe។

.. image:: img/node_methods.webp

ដើម្បីផ្លាស់ប្តូរការហៅ method ឬ argument របស់វា ចុចលើ key ហើយចូលទៅកាន់ផ្ទាំង inspector។ នៅទីនោះ អ្នកអាចផ្លាស់ប្តូរ method ដែលត្រូវហៅ។ ប្រសិនបើអ្នកពន្លាផ្នែក "Args" អ្នកនឹងឃើញបញ្ជីនៃ argument ដែលអ្នកអាចកែសម្រួលបាន។

.. image:: img/node_method_args.webp

ដើម្បីបង្កើតត្រេកបែបនេះតាមរយៈកូដ សូមបញ្ជូន dictionary ដែលមានឈ្មោះ method គោលដៅ និងប៉ារ៉ាម៉ែត្រជា Variant សម្រាប់ ``key`` នៅក្នុង ``Animation.track_insert_key()``។ Key និងតម្លៃរំពឹងទុករបស់វាមានដូចខាងក្រោម៖

+---------------------------------------+-----------------------------------------------------------------------------+
| **Key**                               | **តម្លៃ (Value)**                                                           |
+=======================================+=============================================================================+
| ``"method"``                          | ឈ្មោះនៃ method ជា ``String``                                                |
+---------------------------------------+-----------------------------------------------------------------------------+
| ``"args"``                            | Argument ដែលត្រូវបញ្ជូនទៅកាន់អនុគមន៍ជា ``Array``                            |
+---------------------------------------+-----------------------------------------------------------------------------+

.. tabs::
 .. code-tab:: gdscript GDScript

    # Create a call method track.
    func create_method_animation_track():
        # Get or create the animation the target method will be called from.
        var animation = $AnimationPlayer.get_animation("idle")
        # Get or create the target method's animation track.
        var track_index = animation.add_track(Animation.TYPE_METHOD)
        # Make the arguments for the target method jump().
        var jump_velocity = -400.0
        var multiplier = randf_range(.8, 1.2)
        # Get or create a dictionary with the target method's name and arguments.
        var method_dictionary = {
            "method": "jump",
            "args": [jump_velocity, multiplier],
        }

        # Set scene-tree path to node with target method.
        animation.track_set_path(track_index, ".")
        # Add the dictionary as the animation method track's key.
        animation.track_insert_key(track_index, 0.6, method_dictionary, 0)


    # The target method that will be called from the animation.
    func jump(jump_velocity, multiplier):
        velocity.y = jump_velocity * multiplier

 .. code-tab:: csharp

    // Create a call method track.
    public void CreateAnimationTrack()
    {
        // Get reference to the AnimationPlayer.
        var animationPlayer = GetNode<AnimationPlayer>("AnimationPlayer");
        // Get or create the animation the target method will be called from.
        var animation = animationPlayer.GetAnimation("idle");
        // Get or create the target method's animation track.
        var trackIndex = animation.AddTrack(Animation.TrackType.Method);
        // Make the arguments for the target method Jump().
        var jumpVelocity = -400.0;
        var multiplier = GD.RandRange(.8, 1.2);
        // Get or create a dictionary with the target method's name and arguments.
        var methodDictionary = new Godot.Collections.Dictionary
        {
            { "method", MethodName.Jump },
            { "args", new Godot.Collections.Array { jumpVelocity, multiplier } }
        };

        // Set scene-tree path to node with target method.
        animation.TrackSetPath(trackIndex, ".");
        // Add the dictionary as the animation method track's key.
        animation.TrackInsertKey(trackIndex, 0.6, methodDictionary, 0);
    }


    // The target method that will be called from the animation.
    private void Jump(float jumpVelocity, float multiplier)
    {
        Velocity = new Vector2(Velocity.X, jumpVelocity * multiplier);
    }

ត្រេកខ្សែកោង Bezier (Bezier Curve Track)
----------------------------------------

ត្រេកខ្សែកោង bezier គឺស្រដៀងនឹងត្រេកលក្ខណៈសម្បត្តិដែរ លើកលែងតែវាអនុញ្ញាតឱ្យអ្នកធ្វើចលនាតម្លៃនៃលក្ខណៈសម្បត្តិដោយប្រើខ្សែកោង bezier។

.. note::

    ត្រេកខ្សែកោង Bezier និងត្រេកលក្ខណៈសម្បត្តិមិនអាចត្រូវបានលាយបញ្ចូលគ្នា (blended) នៅក្នុង :ref:`AnimationPlayer <class_AnimationPlayer>` និង :ref:`AnimationTree <class_AnimationTree>` ទេ។

ដើម្បីបង្កើតមួយ ចុច "Add Track -> Bezier Curve Track"។ ដូចគ្នានឹងត្រេកលក្ខណៈសម្បត្តិដែរ អ្នកត្រូវជ្រើសរើស Node និងលក្ខណៈសម្បត្តិដើម្បីធ្វើចលនា។ ដើម្បីបើកកម្មវិធីកែសម្រួលខ្សែកោង bezier ចុចលើរូបតំណាងខ្សែកោងនៅខាងស្តាំនៃត្រេកចលនា។

.. image:: img/bezier_curve_icon.webp

នៅក្នុងកម្មវិធីកែសម្រួល key ត្រូវបានតំណាងដោយរាងពេជ្រពេញ ហើយរាងពេជ្រមានតែគែមដែលភ្ជាប់ទៅពួកវាដោយបន្ទាត់គឺជាអ្នកគ្រប់គ្រងរូបរាងខ្សែកោង។

.. tip::

    ដើម្បីភាពជាក់លាក់កាន់តែប្រសើរខណៈពេលធ្វើការដោយដៃជាមួយខ្សែកោង អ្នកប្រហែលជាចង់ផ្លាស់ប្តូរកម្រិតពង្រីក (zoom) នៃកម្មវិធីកែសម្រួល។ របាររំកិលនៅផ្នែកខាងក្រោមខាងស្តាំនៃកម្មវិធីកែសម្រួលអាចត្រូវបានប្រើដើម្បីពង្រីក និងបង្រួមនៅលើអ័ក្សពេលវេលា អ្នកក៏អាចធ្វើវាបានជាមួយ :kbd:`Ctrl + Shift + Mouse wheel`។ ការប្រើ :kbd:`Ctrl + Alt + Mouse wheel` នឹងពង្រីក និងបង្រួមនៅលើអ័ក្ស Y។

.. image:: img/bezier_curves.webp

ខណៈពេលដែល keyframe មួយត្រូវបានជ្រើសរើស (មិនមែនដៃកាន់ទេ) នៅក្នុងបន្ទះចុចកណ្តុរស្តាំនៃកម្មវិធីកែសម្រួល អ្នកអាចជ្រើសរើសមុខងារដៃកាន់ (handle mode)៖

- Free៖ អនុញ្ញាតឱ្យអ្នកតម្រង់ទិសដៃកាន់មួយទៅទិសដៅណាក៏បានដោយមិនប៉ះពាល់ដល់ទីតាំងរបស់ដៃកាន់មួយទៀត។
- Linear៖ មិនអនុញ្ញាតឱ្យបង្វិលដៃកាន់ ហើយគូរក្រាហ្វបន្ទាត់ត្រង់។
- Balanced៖ ធ្វើឱ្យដៃកាន់ទាំងពីរបង្វិលជាមួយគ្នា ប៉ុន្តែចម្ងាយរវាង key និងដៃកាន់មិនឆ្លុះគ្នា (mirrored) ទេ។
- Mirrored៖ ធ្វើឱ្យទីតាំងនៃដៃកាន់មួយឆ្លុះគ្នាយ៉ាងល្អឥតខ្ចោះទៅនឹងដៃកាន់មួយទៀត រួមទាំងចម្ងាយរបស់ពួកវាទៅ key ផងដែរ។

.. image:: img/manipulator_modes.webp

ត្រេកចាក់សំឡេង (Audio Playback Track)
-------------------------------------

ប្រសិនបើអ្នកចង់បង្កើតចលនាជាមួយសំឡេង អ្នកត្រូវបង្កើតត្រេកចាក់សំឡេង។ ដើម្បីបង្កើតមួយ ឈុតរបស់អ្នកត្រូវតែមាន Node AudioStreamPlayer, AudioStreamPlayer2D ឬ AudioStreamPlayer3D។ នៅពេលបង្កើតត្រេក អ្នកត្រូវជ្រើសរើស Node មួយក្នុងចំណោមនោះ។

ដើម្បីចាក់សំឡេងនៅក្នុងចលនារបស់អ្នក អូស និងទម្លាក់ឯកសារសំឡេងពីផ្ទាំងប្រព័ន្ធឯកសារ (file system dock) ទៅលើត្រេកចលនា។ អ្នកគួរតែឃើញទម្រង់រលក (waveform) នៃឯកសារសំឡេងរបស់អ្នកនៅក្នុងត្រេក។

.. image:: img/audio_track.webp

ដើម្បីលុបសំឡេងចេញពីចលនា អ្នកអាចចុចកណ្តុរស្តាំលើវា ហើយជ្រើសរើស "Delete Key(s)" ឬចុចលើវា ហើយចុចគ្រាប់ចុច :kbd:`Del`។

មុខងារលាយបញ្ចូលគ្នា (blend mode) អនុញ្ញាតឱ្យអ្នកជ្រើសរើសថាតើត្រូវកែសម្រួលកម្រិតសំឡេងឬអត់នៅពេលលាយបញ្ចូលគ្នានៅក្នុង :ref:`AnimationTree <class_AnimationTree>`។

.. image:: img/blend_mode.webp

ត្រេកចាក់ចលនា (Animation Playback Track)
-----------------------------------------

ត្រេកចាក់ចលនាអនុញ្ញាតឱ្យអ្នករៀបចំលំដាប់នៃចលនារបស់ Node អ្នកលេងចលនាផ្សេងទៀតនៅក្នុងឈុតមួយ។ ឧទាហរណ៍ អ្នកអាចប្រើវាដើម្បីធ្វើចលនាតួអង្គជាច្រើននៅក្នុងឈុតកាត់ (cut-scene)។

ដើម្បីបង្កើតត្រេកចាក់ចលនា សូមជ្រើសរើស "New Track -> Animation Playback Track."។

បន្ទាប់មក ជ្រើសរើសអ្នកលេងចលនាដែលអ្នកចង់ភ្ជាប់ជាមួយត្រេកនោះ។

ដើម្បីបន្ថែមចលនាទៅក្នុងត្រេក ចុចកណ្តុរស្តាំលើវា ហើយបញ្ចូល key។ ជ្រើសរើស key ដែលអ្នកទើបបង្កើត ដើម្បីជ្រើសរើសចលនាមួយនៅក្នុងផ្ទាំង inspector។

.. image:: img/animation_player_animation.webp

ប្រសិនបើចលនាកំពុងចាក់រួចហើយ ហើយអ្នកចង់បញ្ឈប់វាមុនពេលកំណត់ អ្នកអាចបង្កើត key មួយ ហើយកំណត់វាទៅជា ``[STOP]`` នៅក្នុង inspector។

.. note:: ប្រសិនបើអ្នកបង្កើត instance នៃឈុតដែលមានអ្នកលេងចលនាទៅក្នុងឈុតរបស់អ្នក អ្នកត្រូវបើក "Editable Children" នៅក្នុង scene tree ដើម្បីចូលប្រើអ្នកលេងចលនារបស់វា។ ម្យ៉ាងទៀត អ្នកលេងចលនាមិនអាចយោងទៅខ្លួនឯងបានទេ។
