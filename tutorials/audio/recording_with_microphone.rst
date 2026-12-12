:article_outdated: True

.. _doc_recording_with_microphone:

ការថតសំឡេងដោយប្រើមីក្រូហ្វូន
=============================

Godot គាំទ្រការថតសំឡេងនៅក្នុងហ្គេមសម្រាប់ Windows, macOS, Linux, Android និង
iOS។

គម្រោងសាកល្បង (demo) សាមញ្ញមួយត្រូវបានរួមបញ្ចូលនៅក្នុងគម្រោងសាកល្បងផ្លូវការ ហើយនឹងត្រូវបានប្រើជា
ជំនួយសម្រាប់មេរៀនណែនាំនេះ៖
`<https://github.com/godotengine/godot-demo-projects/tree/master/audio/mic_record>`_។

អ្នកនឹងត្រូវបើកការបញ្ចូលសំឡេង (audio input) នៅក្នុងការកំណត់គម្រោង :ref:`Audio > Driver > Enable Input<class_ProjectSettings_property_audio/driver/enable_input>` បើមិនដូច្នោះទេអ្នកនឹងទទួលបានតែឯកសារសំឡេងទទេប៉ុណ្ណោះ។

នៅលើ iOS និង iPadOS វាក៏សំខាន់ផងដែរក្នុងការកំណត់ការកំណត់កម្រិតខ្ពស់ **Audio > General > iOS > Session Category** ឱ្យរួមបញ្ចូល **Record** ឬ **Play and Record**។

រចនាសម្ព័ន្ធនៃគម្រោងសាកល្បង
----------------------------

គម្រោងសាកល្បងមានឈុត (scene) តែមួយប៉ុណ្ណោះ។ ឈុតនេះរួមបញ្ចូលផ្នែកសំខាន់ពីរគឺ៖
GUI និងសំឡេង។

យើងនឹងផ្តោតលើផ្នែកសំឡេង។ នៅក្នុងគម្រោងសាកល្បងនេះ bus មួយឈ្មោះថា ``Record`` ដែលមាន
បែបផែន ``Record`` ត្រូវបានបង្កើតឡើងដើម្បីដោះស្រាយការថតសំឡេង។
``AudioStreamPlayer`` មួយឈ្មោះថា ``AudioStreamRecord`` ត្រូវបានប្រើសម្រាប់ថតសំឡេង។

.. image:: img/record_bus.png

.. image:: img/record_stream_player.png

.. tabs::
 .. code-tab:: gdscript GDScript

    var effect
    var recording


    func _ready():
        # We get the index of the "Record" bus.
        var idx = AudioServer.get_bus_index("Record")
        # And use it to retrieve its first effect, which has been defined
        # as an "AudioEffectRecord" resource.
        effect = AudioServer.get_bus_effect(idx, 0)

 .. code-tab:: csharp

    private AudioEffectRecord _effect;
    private AudioStreamSample _recording;

    public override void _Ready()
    {
        // We get the index of the "Record" bus.
        int idx = AudioServer.GetBusIndex("Record");
        // And use it to retrieve its first effect, which has been defined
        // as an "AudioEffectRecord" resource.
        _effect = (AudioEffectRecord)AudioServer.GetBusEffect(idx, 0);
    }

ការថតសំឡេងត្រូវបានដោះស្រាយដោយធនធាន :ref:`class_AudioEffectRecord`
ដែលមានវិធីសាស្ត្រចំនួនបី៖
:ref:`get_recording() <class_AudioEffectRecord_method_get_recording>`,
:ref:`is_recording_active() <class_AudioEffectRecord_method_is_recording_active>`,
និង :ref:`set_recording_active() <class_AudioEffectRecord_method_set_recording_active>`។

.. tabs::
  .. code-tab:: gdscript GDScript

    func _on_record_button_pressed():
        if effect.is_recording_active():
            recording = effect.get_recording()
            $PlayButton.disabled = false
            $SaveButton.disabled = false
            effect.set_recording_active(false)
            $RecordButton.text = "Record"
            $Status.text = ""
        else:
            $PlayButton.disabled = true
            $SaveButton.disabled = true
            effect.set_recording_active(true)
            $RecordButton.text = "Stop"
            $Status.text = "Recording..."

  .. code-tab:: csharp

    private void OnRecordButtonPressed()
    {
        if (_effect.IsRecordingActive())
        {
            _recording = _effect.GetRecording();
            GetNode<Button>("PlayButton").Disabled = false;
            GetNode<Button>("SaveButton").Disabled = false;
            _effect.SetRecordingActive(false);
            GetNode<Button>("RecordButton").Text = "Record";
            GetNode<Label>("Status").Text = "";
        }
        else
        {
            GetNode<Button>("PlayButton").Disabled = true;
            GetNode<Button>("SaveButton").Disabled = true;
            _effect.SetRecordingActive(true);
            GetNode<Button>("RecordButton").Text = "Stop";
            GetNode<Label>("Status").Text = "Recording...";
        }
    }

នៅពេលចាប់ផ្តើមគម្រោងសាកល្បង បែបផែនថតសំឡេងមិនសកម្មទេ។ នៅពេលអ្នកប្រើប្រាស់
ចុច ``RecordButton`` បែបផែនត្រូវបានបើកដោយប្រើ
``set_recording_active(true)``។

នៅពេលចុចប៊ូតុងបន្ទាប់ ដោយសារ ``effect.is_recording_active()`` គឺ ``true``
ស្ទ្រីមដែលបានថតអាចត្រូវបានរក្សាទុកទៅក្នុងអថេរ ``recording`` ដោយហៅ
``effect.get_recording()``។

.. tabs::
  .. code-tab:: gdscript GDScript

    func _on_play_button_pressed():
        print(recording)
        print(recording.format)
        print(recording.mix_rate)
        print(recording.stereo)
        var data = recording.get_data()
        print(data.size())
        $AudioStreamPlayer.stream = recording
        $AudioStreamPlayer.play()

  .. code-tab:: csharp

    private void OnPlayButtonPressed()
    {
        GD.Print(_recording);
        GD.Print(_recording.Format);
        GD.Print(_recording.MixRate);
        GD.Print(_recording.Stereo);
        byte[] data = _recording.Data;
        GD.Print(data.Length);
        var audioStreamPlayer = GetNode<AudioStreamPlayer>("AudioStreamPlayer");
        audioStreamPlayer.Stream = _recording;
        audioStreamPlayer.Play();
    }

ដើម្បីចាក់សំឡេងដែលបានថតឡើងវិញ អ្នកកំណត់ការថតនោះជា stream របស់
``AudioStreamPlayer`` ហើយហៅ ``play()``។

.. tabs::
  .. code-tab:: gdscript GDScript

    func _on_save_button_pressed():
        var save_path = $SaveButton/Filename.text
        recording.save_to_wav(save_path)
        $Status.text = "Saved WAV file to: %s\n(%s)" % [save_path, ProjectSettings.globalize_path(save_path)]

  .. code-tab:: csharp

    private void OnSaveButtonPressed()
    {
        string savePath = GetNode<LineEdit>("SaveButton/Filename").Text;
        _recording.SaveToWav(savePath);
        GetNode<Label>("Status").Text = string.Format("Saved WAV file to: {0}\n({1})", savePath, ProjectSettings.GlobalizePath(savePath));
    }

ដើម្បីរក្សាទុកការថតសំឡេង អ្នកហៅ ``save_to_wav()`` ជាមួយនឹងផ្លូវទៅកាន់ឯកសារ។
នៅក្នុងគម្រោងសាកល្បងនេះ ផ្លូវត្រូវបានកំណត់ដោយអ្នកប្រើប្រាស់តាមរយៈប្រអប់បញ្ចូល ``LineEdit``។
